"""
Fetches all markdown documentation files from openkruise/openkruise.io
and chunks them into segments suitable for vector embedding.
"""
import json
import re
from pathlib import Path
from typing import Dict, List

import yaml
from github import Github, GithubException
from rich.console import Console

from src.config import settings

console = Console()

DOCS_REPO = "openkruise/openkruise.io"
DOCS_DIRS = ("docs/", "rollouts/", "kruise-game/", "kruiseagents/")
CHUNK_SIZE = 400  # approximate tokens per chunk (1 token ≈ 4 chars)

STORE_PATH = Path("store/docs.json")


def _parse_frontmatter(content: str) -> tuple[dict, str]:
    """Split YAML front-matter from markdown body. Returns (metadata, body)."""
    if not content.startswith("---"):
        return {}, content
    end = content.find("---", 3)
    if end == -1:
        return {}, content
    try:
        meta = yaml.safe_load(content[3:end]) or {}
    except yaml.YAMLError:
        meta = {}
    return meta, content[end + 3:].strip()


def _chunk_text(text: str, page_path: str, title: str, chunk_size: int = CHUNK_SIZE) -> List[Dict]:
    """Split a doc page body into overlapping chunks for vector search."""
    # Split on double newlines (paragraph boundaries)
    paragraphs = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    chunks: List[Dict] = []
    current: List[str] = []
    current_len = 0
    chunk_idx = 0

    for para in paragraphs:
        para_len = len(para) // 4  # rough token estimate
        if current_len + para_len > chunk_size and current:
            chunks.append({
                "page": page_path,
                "title": title,
                "chunk_index": chunk_idx,
                "content": "\n\n".join(current),
            })
            chunk_idx += 1
            # Overlap: keep last paragraph for context
            current = [current[-1]] if current else []
            current_len = len(current[0]) // 4 if current else 0

        current.append(para)
        current_len += para_len

    if current:
        chunks.append({
            "page": page_path,
            "title": title,
            "chunk_index": chunk_idx,
            "content": "\n\n".join(current),
        })

    return chunks


def fetch_docs(save: bool = True) -> List[Dict]:
    """Fetch all markdown docs from openkruise.io repo and return as chunks."""
    g = Github(settings.github_token)
    all_chunks: List[Dict] = []

    console.print(f"[cyan]→ Fetching docs from {DOCS_REPO}[/cyan]")
    try:
        repo = g.get_repo(DOCS_REPO)
        tree = repo.get_git_tree(repo.default_branch, recursive=True)

        md_files = [
            item for item in tree.tree
            if item.type == "blob"
            and item.path.endswith(".md")
            and any(item.path.startswith(d) for d in DOCS_DIRS)
        ]
        console.print(f"  Found {len(md_files)} markdown files")

        for item in md_files:
            try:
                cf = repo.get_contents(item.path)
                raw = cf.decoded_content.decode("utf-8", errors="ignore")
                meta, body = _parse_frontmatter(raw)
                title = meta.get("title") or item.path.rsplit("/", 1)[-1].replace(".md", "")
                chunks = _chunk_text(body, item.path, title)
                all_chunks.extend(chunks)
            except GithubException as e:
                console.print(f"  [yellow]Skip {item.path}: {e.status}[/yellow]")

    except GithubException as e:
        console.print(f"[red]Failed to access {DOCS_REPO}: {e}[/red]")

    console.print(f"[green]Created {len(all_chunks)} doc chunks[/green]")

    if save:
        STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        STORE_PATH.write_text(json.dumps(all_chunks, indent=2))
        console.print(f"[green]Saved → {STORE_PATH}[/green]")

    return all_chunks


def load_docs() -> List[Dict]:
    if not STORE_PATH.exists():
        raise FileNotFoundError("store/docs.json not found — run `index` first")
    return json.loads(STORE_PATH.read_text())
