"""
Builds and queries a FAISS vector index over doc chunks using
sentence-transformers (all-MiniLM-L6-v2) — fully local, no API needed.
"""
import json
import pickle
from pathlib import Path
from typing import Dict, List, Tuple

import faiss
import numpy as np
from rich.console import Console
from sentence_transformers import SentenceTransformer

console = Console()

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
EMBEDDING_DIM = 384

FAISS_PATH = Path("store/faiss.index")
META_PATH = Path("store/faiss_meta.pkl")

_model: SentenceTransformer | None = None


def _get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        console.print("[cyan]Loading embedding model (first run downloads ~90MB)…[/cyan]")
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def _embed(texts: List[str]) -> np.ndarray:
    model = _get_model()
    embeddings = model.encode(texts, show_progress_bar=True, batch_size=64)
    embeddings = np.array(embeddings, dtype=np.float32)
    faiss.normalize_L2(embeddings)
    return embeddings


def build(doc_chunks: List[Dict], save: bool = True) -> Tuple[faiss.Index, List[Dict]]:
    """Embed all doc chunks and build a FAISS index."""
    texts = [
        f"{chunk['title']}\n\n{chunk['content']}"
        for chunk in doc_chunks
    ]
    console.print(f"[cyan]Embedding {len(texts)} doc chunks…[/cyan]")
    embeddings = _embed(texts)

    index = faiss.IndexFlatIP(EMBEDDING_DIM)
    index.add(embeddings)
    console.print(f"[green]FAISS index built — {index.ntotal} vectors[/green]")

    if save:
        FAISS_PATH.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(index, str(FAISS_PATH))
        META_PATH.write_bytes(pickle.dumps(doc_chunks))
        console.print(f"[green]Saved → {FAISS_PATH}, {META_PATH}[/green]")

    return index, doc_chunks


def load() -> Tuple[faiss.Index, List[Dict]]:
    if not FAISS_PATH.exists() or not META_PATH.exists():
        raise FileNotFoundError("FAISS index not found — run `index` first")
    index = faiss.read_index(str(FAISS_PATH))
    doc_chunks = pickle.loads(META_PATH.read_bytes())
    console.print(f"[green]Loaded FAISS index — {index.ntotal} vectors[/green]")
    return index, doc_chunks


def search(query: str, index: faiss.Index, doc_chunks: List[Dict], k: int = 3) -> List[Tuple[Dict, float]]:
    """Return top-k (chunk, score) pairs for a query string. Score is cosine similarity 0-1."""
    q_emb = _embed([query])
    scores, indices = index.search(q_emb, k)
    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx != -1:
            results.append((doc_chunks[idx], float(score)))
    return results
