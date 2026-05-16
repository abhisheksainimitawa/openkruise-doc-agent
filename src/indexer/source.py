"""
Fetches Go source files from OpenKruise repos via GitHub API and extracts
exported symbols (types, constants, CRD fields) with their doc comments.
"""
import json
import re
from pathlib import Path
from typing import Dict, List

from github import Github, GithubException
from rich.console import Console

from src.config import settings

console = Console()

REPOS = [
    "openkruise/rollouts",
    "openkruise/agents",
    "openkruise/kruise-game",
]

# Only files that contain user-facing public API symbols
HIGH_VALUE_FILENAMES = {
    "constant.go", "consts.go", "types.go",
}

# Directory prefixes worth scanning
TARGET_DIRS = ("api/", "pkg/apis/")

STORE_PATH = Path("store/symbols.json")


def _should_index(path: str) -> bool:
    if not path.endswith(".go") or path.endswith("_test.go"):
        return False
    filename = path.rsplit("/", 1)[-1]
    if filename in HIGH_VALUE_FILENAMES:
        return True
    return any(path.startswith(d) or f"/{d}" in path for d in TARGET_DIRS)


def _extract_symbols(content: str, filepath: str, repo: str) -> List[Dict]:
    symbols: List[Dict] = []
    lines = content.split("\n")

    for i, line in enumerate(lines):
        # Collect the comment block immediately above this line
        comments: List[str] = []
        j = i - 1
        while j >= 0 and lines[j].strip().startswith("//"):
            comments.insert(0, lines[j].strip().lstrip("/").strip())
            j -= 1
        doc = " ".join(comments).strip()

        # Exported type: "type Foo struct" / "type Bar interface" / "type Baz string"
        m = re.match(r"^type\s+([A-Z][A-Za-z0-9_]*)\s+(struct|interface|\w+)", line)
        if m:
            symbols.append({
                "symbol": m.group(1),
                "kind": m.group(2),
                "file": filepath,
                "repo": repo,
                "comment": doc,
                "line": i + 1,
            })
            continue

        # Exported constant with string value (inside const block): "  FooBar SomeType = "value""
        m = re.match(r'^\s{1,}([A-Z][A-Za-z0-9_]*)\s+\S+\s*=\s*"([^"]*)"', line)
        if m:
            symbols.append({
                "symbol": m.group(1),
                "kind": "const",
                "value": m.group(2),
                "file": filepath,
                "repo": repo,
                "comment": doc,
                "line": i + 1,
            })
            continue

        # Top-level single const: "const FooBar = "value""
        m = re.match(r'^const\s+([A-Z][A-Za-z0-9_]*)\s*(?:\w+\s*)?=\s*"([^"]*)"', line)
        if m:
            symbols.append({
                "symbol": m.group(1),
                "kind": "const",
                "value": m.group(2),
                "file": filepath,
                "repo": repo,
                "comment": doc,
                "line": i + 1,
            })
            continue

        # kubebuilder marker on the next struct field → CRD field
        if re.match(r"^\s*//\s*\+kubebuilder:", line) and i + 1 < len(lines):
            field_m = re.match(r"^\s+([A-Za-z][A-Za-z0-9_]*)\s+", lines[i + 1])
            if field_m:
                symbols.append({
                    "symbol": field_m.group(1),
                    "kind": "crd_field",
                    "file": filepath,
                    "repo": repo,
                    "comment": doc,
                    "line": i + 2,
                })

    return symbols


def fetch_symbols(save: bool = True) -> List[Dict]:
    """Fetch symbols from all target repos and optionally persist to store/symbols.json."""
    g = Github(settings.github_token)
    all_symbols: List[Dict] = []

    for repo_name in REPOS:
        console.print(f"[cyan]→ Scanning {repo_name}[/cyan]")
        try:
            repo = g.get_repo(repo_name)
            try:
                default_branch = repo.default_branch
                tree = repo.get_git_tree(default_branch, recursive=True)
            except GithubException:
                tree = repo.get_git_tree("main", recursive=True)

            go_files = [
                item for item in tree.tree
                if item.type == "blob" and _should_index(item.path)
            ]
            console.print(f"  Found {len(go_files)} relevant Go files")

            for item in go_files:
                try:
                    cf = repo.get_contents(item.path)
                    text = cf.decoded_content.decode("utf-8", errors="ignore")
                    extracted = _extract_symbols(text, item.path, repo_name)
                    # Keep only symbols with a doc comment — those are user-facing
                    extracted = [s for s in extracted if s.get("comment") or s.get("value")]
                    all_symbols.extend(extracted)
                except GithubException as e:
                    console.print(f"  [yellow]Skip {item.path}: {e.status}[/yellow]")

        except GithubException as e:
            console.print(f"[red]Failed to access {repo_name}: {e}[/red]")

    console.print(f"[green]Extracted {len(all_symbols)} symbols total[/green]")

    if save:
        STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        STORE_PATH.write_text(json.dumps(all_symbols, indent=2))
        console.print(f"[green]Saved → {STORE_PATH}[/green]")

    return all_symbols


def load_symbols() -> List[Dict]:
    if not STORE_PATH.exists():
        raise FileNotFoundError("store/symbols.json not found — run `index` first")
    return json.loads(STORE_PATH.read_text())
