"""
OpenKruise Doc Agent — CLI entrypoint.

Commands:
  index        Fetch Go symbols + doc pages from GitHub, build FAISS index
  detect       Run gap detection (requires index)
  draft        Generate draft docs for high-confidence gaps (requires detect)
  report       Write gap_report.md (requires detect)
  open-issues  Create GitHub issues for high-confidence gaps (requires detect + draft)
  run          Run the full pipeline end-to-end
"""
import json
import pickle
from pathlib import Path

import typer
from rich.console import Console

app = typer.Typer(help="OpenKruise Doc Agent — finds undocumented features and drafts docs.")
console = Console()

RESULTS_PATH = Path("store/gap_results.pkl")


# ── helpers ──────────────────────────────────────────────────────────────────

def _load_results():
    if not RESULTS_PATH.exists():
        console.print("[red]No gap results found — run `detect` first[/red]")
        raise typer.Exit(1)
    return pickle.loads(RESULTS_PATH.read_bytes())


def _save_results(results):
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_bytes(pickle.dumps(results))


# ── commands ──────────────────────────────────────────────────────────────────

@app.command()
def index():
    """Fetch Go symbols and documentation pages, then build FAISS vector index."""
    from src.indexer import source, docs, store

    console.rule("[bold cyan]Step 1 — Indexing Source Code[/bold cyan]")
    symbols = source.fetch_symbols(save=True)

    console.rule("[bold cyan]Step 2 — Indexing Documentation[/bold cyan]")
    doc_chunks = docs.fetch_docs(save=True)

    console.rule("[bold cyan]Step 3 — Building Vector Index[/bold cyan]")
    store.build(doc_chunks, save=True)

    console.print(f"\n[bold green]Index complete.[/bold green]")
    console.print(f"  Symbols : {len(symbols)}")
    console.print(f"  Doc chunks : {len(doc_chunks)}")


@app.command()
def detect():
    """Run gap detection against the indexed data using Gemini 1.5 Flash."""
    from src.indexer import source, store
    from src.agent import gap_detector

    console.rule("[bold cyan]Loading Index[/bold cyan]")
    symbols = source.load_symbols()
    faiss_index, doc_chunks = store.load()

    console.rule("[bold cyan]Detecting Gaps[/bold cyan]")
    results = gap_detector.detect_gaps(symbols, faiss_index, doc_chunks)
    _save_results(results)

    gaps = [r for r in results if not r.documented]
    high = [r for r in gaps if r.is_high_confidence_gap()]
    console.print(f"\n[bold green]Detection complete.[/bold green]")
    console.print(f"  Total gaps : {len(gaps)}")
    console.print(f"  High-confidence : {len(high)}")
    console.print(f"  Run `draft` to generate documentation for high-confidence gaps.")


@app.command()
def draft():
    """Generate draft markdown documentation for high-confidence gaps."""
    from src.indexer import store
    from src.agent import drafter

    console.rule("[bold cyan]Loading Index + Results[/bold cyan]")
    faiss_index, doc_chunks = store.load()
    results = _load_results()

    console.rule("[bold cyan]Generating Drafts[/bold cyan]")
    results = drafter.generate_drafts(results, faiss_index, doc_chunks)
    _save_results(results)

    drafted = [r for r in results if r.draft_doc]
    console.print(f"\n[bold green]Drafts generated for {len(drafted)} symbols.[/bold green]")
    console.print("Run `report` to write the gap report.")


@app.command()
def report():
    """Write the gap report markdown file to sample_output/gap_report.md."""
    from src.output import report as report_mod

    console.rule("[bold cyan]Generating Report[/bold cyan]")
    results = _load_results()
    md = report_mod.generate(results, save=True)

    gaps = [r for r in results if not r.documented]
    console.print(f"\n[bold green]Report written → sample_output/gap_report.md[/bold green]")
    console.print(f"  {len(gaps)} gaps documented")


@app.command(name="open-issues")
def open_issues(
    dry_run: bool = typer.Option(False, "--dry-run", help="Print what would be created without actually creating issues"),
):
    """Create GitHub issues in openkruise/openkruise.io for high-confidence gaps."""
    from src.output import github_issues

    console.rule("[bold cyan]Opening GitHub Issues[/bold cyan]")
    results = _load_results()
    github_issues.open_issues(results, dry_run=dry_run)


@app.command()
def run(
    open_issues_flag: bool = typer.Option(False, "--open-issues", help="Also create GitHub issues"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Dry-run issue creation"),
):
    """Run the full pipeline: index → detect → draft → report [→ open-issues]."""
    from src.indexer import source, docs, store as store_mod
    from src.agent import gap_detector, drafter
    from src.output import report as report_mod, github_issues

    console.rule("[bold cyan]OpenKruise Doc Agent — Full Pipeline[/bold cyan]")

    console.rule("1 / 5  Source Indexer")
    symbols = source.fetch_symbols(save=True)

    console.rule("2 / 5  Docs Crawler")
    doc_chunks = docs.fetch_docs(save=True)

    console.rule("3 / 5  Vector Store")
    faiss_index, doc_chunks = store_mod.build(doc_chunks, save=True)

    console.rule("4 / 5  Gap Detector")
    results = gap_detector.detect_gaps(symbols, faiss_index, doc_chunks)

    console.rule("4.5 / 5  Draft Generator")
    results = drafter.generate_drafts(results, faiss_index, doc_chunks)
    _save_results(results)

    console.rule("5 / 5  Report")
    report_mod.generate(results, save=True)

    if open_issues_flag:
        console.rule("5.5 / 5  GitHub Issues")
        github_issues.open_issues(results, dry_run=dry_run)

    gaps = [r for r in results if not r.documented]
    high = [r for r in gaps if r.is_high_confidence_gap()]
    console.print("\n[bold green]Pipeline complete.[/bold green]")
    console.print(f"  Symbols scanned  : {len(symbols)}")
    console.print(f"  Gaps found       : {len(gaps)}")
    console.print(f"  High-confidence  : {len(high)}")
    console.print(f"  Report           : sample_output/gap_report.md")


if __name__ == "__main__":
    app()
