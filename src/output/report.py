"""
Generates a structured markdown gap report from a list of GapResult objects.
"""
from datetime import datetime
from pathlib import Path
from typing import List

from src.agent.gap_detector import GapResult
from src.config import settings

REPORT_PATH = Path("sample_output/gap_report.md")


def generate(results: List[GapResult], save: bool = True) -> str:
    gaps = [r for r in results if not r.documented]
    high = [r for r in gaps if r.is_high_confidence_gap()]
    low = [r for r in gaps if not r.is_high_confidence_gap()]

    lines = [
        "# OpenKruise Documentation Gap Report",
        f"Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "---",
        "",
        "## Summary",
        "",
        f"| Metric | Count |",
        f"|--------|-------|",
        f"| Repos scanned | {len(set(r.repo for r in results))} |",
        f"| Symbols analyzed | {len(results)} |",
        f"| Total gaps found | {len(gaps)} |",
        f"| High-confidence gaps (≥{settings.confidence_threshold}%) | {len(high)} |",
        f"| Low-confidence gaps | {len(low)} |",
        "",
        "---",
        "",
    ]

    if high:
        lines += [
            "## High-Confidence Gaps",
            "",
            "These symbols are very likely undocumented. Draft documentation has been generated for each.",
            "",
            "| Symbol | Kind | Repo | File | Confidence | Gap Description |",
            "|--------|------|------|------|------------|-----------------|",
        ]
        for r in sorted(high, key=lambda x: x.confidence, reverse=True):
            file_link = f"[{r.file}](https://github.com/{r.repo}/blob/main/{r.file}#L{r.line})"
            lines.append(
                f"| `{r.symbol}` | {r.kind} | {r.repo} | {file_link} | {r.confidence}% | {r.gap} |"
            )
        lines.append("")

        lines.append("### Draft Documentation")
        lines.append("")
        for r in sorted(high, key=lambda x: x.confidence, reverse=True):
            if r.draft_doc:
                lines += [
                    f"#### `{r.symbol}` ({r.repo})",
                    "",
                    f"> **Source:** [{r.file}](https://github.com/{r.repo}/blob/main/{r.file}#L{r.line})",
                    f"> **Confidence:** {r.confidence}%  |  **Gap:** {r.gap}",
                    "",
                    r.draft_doc,
                    "",
                    "---",
                    "",
                ]

    if low:
        lines += [
            "## Low-Confidence Gaps",
            "",
            "These may need manual review.",
            "",
            "| Symbol | Kind | Repo | File | Confidence | Gap Description |",
            "|--------|------|------|------|------------|-----------------|",
        ]
        for r in sorted(low, key=lambda x: x.confidence, reverse=True):
            file_link = f"[{r.file}](https://github.com/{r.repo}/blob/main/{r.file}#L{r.line})"
            lines.append(
                f"| `{r.symbol}` | {r.kind} | {r.repo} | {file_link} | {r.confidence}% | {r.gap} |"
            )
        lines.append("")

    documented_count = len(results) - len(gaps)
    lines += [
        "---",
        "",
        "## Already Documented",
        "",
        f"{documented_count} symbols ({documented_count * 100 // max(len(results), 1)}%) "
        "were found to be documented or had a high similarity match in the docs site.",
        "",
    ]

    report = "\n".join(lines)

    if save:
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(report)

    return report
