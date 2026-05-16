"""
Uses Gemini 1.5 Flash to generate draft documentation markdown
for high-confidence undocumented symbols.
"""
import re
import time
from typing import Dict, List, Tuple

import faiss
from google import genai
from rich.console import Console

from src.agent.gap_detector import GapResult
from src.config import settings
from src.indexer import store

console = Console()

_client = genai.Client(api_key=settings.gemini_api_key)
_MODEL = "gemini-3.1-flash-lite"

DRAFT_PROMPT = """You are a technical writer for the OpenKruise project — a Kubernetes workload management ecosystem.

Write a documentation section for the following undocumented feature. Follow the style of the reference page provided.

## Feature to document
- Symbol name: {symbol}
- Kind: {kind}
- Repo: {repo}
- Source file: {file}
- Source doc comment: "{comment}"
- Constant value (if applicable): "{value}"
- Gap description: {gap}

## Style reference (closest existing doc page)
Page: {ref_title}
Content excerpt:
{ref_content}

## Instructions
Write ONLY the markdown documentation section. Include:
1. A short paragraph explaining what this feature is and why a user would care about it
2. If it is a label/annotation constant: show an example YAML snippet of how to apply it
3. If it is a type/struct: show the relevant CRD fields as a markdown table (Field | Type | Description)
4. One "Note" callout for any important constraint or common mistake
5. Do NOT include H1 headings — start from H2 (##) downward
6. Keep it concise — 150 to 300 words
"""


def generate_drafts(
    gap_results: List[GapResult],
    index: faiss.Index,
    doc_chunks: List[Dict],
) -> List[GapResult]:
    """
    For each high-confidence gap, call Gemini to generate a draft doc section.
    Mutates each GapResult in place, setting .draft_doc.
    Returns the same list.
    """
    targets = [r for r in gap_results if r.is_high_confidence_gap()]
    console.print(f"[cyan]Generating draft docs for {len(targets)} high-confidence gaps…[/cyan]")

    for result in targets:
        query = f"{result.symbol} {result.comment} {result.value}"
        matches = store.search(query, index, doc_chunks, k=1)
        ref_title = matches[0][0]["title"] if matches else "no reference found"
        ref_content = matches[0][0]["content"][:600] if matches else ""

        prompt = DRAFT_PROMPT.format(
            symbol=result.symbol,
            kind=result.kind,
            repo=result.repo,
            file=result.file,
            comment=result.comment,
            value=result.value,
            gap=result.gap,
            ref_title=ref_title,
            ref_content=ref_content,
        )

        try:
            time.sleep(3)  # stay under free-tier RPM limit
            response = _client.models.generate_content(model=_MODEL, contents=prompt)
            result.draft_doc = response.text.strip()
            console.print(f"  [green]✓ Draft generated for {result.symbol}[/green]")
        except Exception as e:
            console.print(f"  [yellow]Gemini error for {result.symbol}: {e}[/yellow]")
            result.draft_doc = ""

    return gap_results
