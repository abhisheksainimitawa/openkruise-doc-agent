"""
Uses Gemini to evaluate whether Go symbols are documented.
Batches 8 symbols per API call to stay well within free-tier daily quotas.
"""
import json
import math
import re
import time
from dataclasses import dataclass, field
from typing import Dict, List, Tuple

import faiss
from google import genai
from rich.console import Console

from src.config import settings
from src.indexer import store

console = Console()

_client = genai.Client(api_key=settings.gemini_api_key)
_MODEL = "gemini-3.1-flash-lite"

BATCH_SIZE = 8  # symbols per Gemini call — keeps total calls low
FAST_PATH_SCORE = 0.30   # above this → documented, skip Gemini (8 batches vs 55)
SKIP_SCORE = 0.10        # below this AND no doc comment → likely internal, skip Gemini

BATCH_PROMPT = """You are a documentation auditor for the OpenKruise project (a Kubernetes workload management ecosystem).

Evaluate each of the following Go source symbols and determine if they are adequately documented for end users on the openkruise.io website.

{symbol_blocks}

Rules:
- "documented" is true only if the symbol's purpose and usage are clearly explained in the docs
- Labels, annotations, and constants that users set on workloads are HIGH-VALUE doc targets
- Internal implementation types with no user-facing doc comment are LOW-VALUE — be lenient
- Similarity score < 0.40 strongly suggests the symbol is undocumented

Respond ONLY with a valid JSON array — one object per symbol, in the same order:
[
  {{
    "symbol": "<name>",
    "documented": <true|false>,
    "confidence": <0-100>,
    "gap": "<what is missing, or empty string if documented>",
    "best_doc_page": "<closest doc page title or 'none'>"
  }},
  ...
]
No markdown fences, no explanation — raw JSON array only.
"""

SYMBOL_BLOCK_TEMPLATE = """--- Symbol {idx} ---
Name: {symbol}
Kind: {kind}
Repo: {repo}
File: {file}
Doc comment: "{comment}"
Value (if const): "{value}"
Best similarity score against docs: {score:.2f}
Closest doc match: {doc_title} — "{doc_excerpt}"
"""


@dataclass
class GapResult:
    symbol: str
    kind: str
    repo: str
    file: str
    line: int
    comment: str
    value: str
    similarity_score: float
    best_doc_page: str
    documented: bool
    gap: str
    confidence: int
    draft_doc: str = field(default="")

    def is_high_confidence_gap(self, threshold: int = None) -> bool:
        t = threshold or settings.confidence_threshold
        return not self.documented and self.confidence >= t


def _parse_json_array(text: str) -> List[dict]:
    text = re.sub(r"```(?:json)?\n?", "", text).strip().rstrip("`").strip()
    return json.loads(text)


def _build_symbol_block(idx: int, sym: Dict, matches: List[Tuple[Dict, float]]) -> str:
    best_chunk, best_score = matches[0] if matches else ({}, 0.0)
    return SYMBOL_BLOCK_TEMPLATE.format(
        idx=idx,
        symbol=sym["symbol"],
        kind=sym.get("kind", "unknown"),
        repo=sym["repo"],
        file=sym["file"],
        comment=sym.get("comment", ""),
        value=sym.get("value", ""),
        score=best_score,
        doc_title=best_chunk.get("title", "none") if best_chunk else "none",
        doc_excerpt=best_chunk.get("content", "")[:200] if best_chunk else "",
    )


def detect_gaps(
    symbols: List[Dict],
    index: faiss.Index,
    doc_chunks: List[Dict],
) -> List[GapResult]:
    """
    Detect documentation gaps across all symbols.
    Uses batched Gemini calls (BATCH_SIZE symbols per call) to minimise API quota usage.
    """
    results: List[GapResult] = []

    # --- Step 1: vector search for every symbol (local, free) ---
    console.print(f"[cyan]Vector searching {len(symbols)} symbols…[/cyan]")
    sym_matches: List[Tuple[Dict, List[Tuple[Dict, float]]]] = []
    for sym in symbols:
        query = f"{sym['symbol']} {sym.get('comment', '')} {sym.get('value', '')}"
        matches = store.search(query, index, doc_chunks, k=3)
        sym_matches.append((sym, matches))

    # --- Step 2: fast-path decisions (no Gemini needed) ---
    needs_gemini: List[Tuple[Dict, List[Tuple[Dict, float]]]] = []
    for sym, matches in sym_matches:
        best_score = matches[0][1] if matches else 0.0
        has_comment = bool(sym.get("comment", "").strip())

        if best_score >= FAST_PATH_SCORE:
            # Clearly documented
            results.append(GapResult(
                symbol=sym["symbol"], kind=sym.get("kind", ""),
                repo=sym["repo"], file=sym["file"], line=sym.get("line", 0),
                comment=sym.get("comment", ""), value=sym.get("value", ""),
                similarity_score=best_score,
                best_doc_page=matches[0][0]["title"] if matches else "none",
                documented=True, gap="", confidence=95,
            ))
        elif best_score < SKIP_SCORE and not has_comment:
            # Very low score + no comment → almost certainly internal
            results.append(GapResult(
                symbol=sym["symbol"], kind=sym.get("kind", ""),
                repo=sym["repo"], file=sym["file"], line=sym.get("line", 0),
                comment="", value=sym.get("value", ""),
                similarity_score=best_score,
                best_doc_page="none",
                documented=True, gap="", confidence=80,
            ))
        else:
            needs_gemini.append((sym, matches))

    console.print(
        f"[cyan]{len(needs_gemini)} symbols need Gemini evaluation "
        f"({len(results)} resolved via fast-path)[/cyan]"
    )

    # --- Step 3: batched Gemini calls ---
    total_batches = math.ceil(len(needs_gemini) / BATCH_SIZE)
    console.print(f"[cyan]Sending {total_batches} batched Gemini requests…[/cyan]")

    for batch_num, batch_start in enumerate(range(0, len(needs_gemini), BATCH_SIZE)):
        batch = needs_gemini[batch_start: batch_start + BATCH_SIZE]

        blocks = "\n".join(
            _build_symbol_block(i + 1, sym, matches)
            for i, (sym, matches) in enumerate(batch)
        )
        prompt = BATCH_PROMPT.format(symbol_blocks=blocks)

        try:
            if batch_num > 0:
                time.sleep(4)  # ~15 RPM — safely under free-tier limit

            console.print(f"  Batch {batch_num + 1}/{total_batches} ({len(batch)} symbols)…")
            response = _client.models.generate_content(model=_MODEL, contents=prompt)
            parsed_list = _parse_json_array(response.text)

            for (sym, matches), parsed in zip(batch, parsed_list):
                best_score = matches[0][1] if matches else 0.0
                results.append(GapResult(
                    symbol=sym["symbol"], kind=sym.get("kind", ""),
                    repo=sym["repo"], file=sym["file"], line=sym.get("line", 0),
                    comment=sym.get("comment", ""), value=sym.get("value", ""),
                    similarity_score=best_score,
                    best_doc_page=parsed.get("best_doc_page", "none"),
                    documented=parsed.get("documented", False),
                    gap=parsed.get("gap", ""),
                    confidence=int(parsed.get("confidence", 50)),
                ))

        except Exception as e:
            console.print(f"  [yellow]Batch {batch_num + 1} error: {e}[/yellow]")
            # On error, mark batch as undecided (documented=False, low confidence)
            for sym, matches in batch:
                best_score = matches[0][1] if matches else 0.0
                results.append(GapResult(
                    symbol=sym["symbol"], kind=sym.get("kind", ""),
                    repo=sym["repo"], file=sym["file"], line=sym.get("line", 0),
                    comment=sym.get("comment", ""), value=sym.get("value", ""),
                    similarity_score=best_score,
                    best_doc_page="none",
                    documented=False, gap="Evaluation failed — manual review needed",
                    confidence=0,
                ))

    gaps = [r for r in results if not r.documented]
    high = [r for r in gaps if r.is_high_confidence_gap()]
    console.print(f"[green]Done — {len(gaps)} gaps, {len(high)} high-confidence[/green]")
    return results
