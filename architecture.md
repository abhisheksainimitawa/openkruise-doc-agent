# OpenKruise Doc Agent — Architecture

## Problem Statement

OpenKruise maintains 4+ active sub-project repos (kruise, rollouts, agents, kruise-game).
Features ship continuously but documentation lags behind — issues like #242 (rollouts) sit open
for months with no corresponding tutorial. Maintainers don't have time to manually audit every
PR for doc impact.

**The Doc Agent solves this by automatically detecting documentation gaps and generating draft
documentation, so maintainers only need to review and approve rather than write from scratch.**

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        OpenKruise Doc Agent                          │
│                                                                       │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────────┐   │
│  │   Ingestion  │    │  LLM Core    │    │  Output Layer        │   │
│  │   Layer      │───▶│  (Gemini)    │───▶│                      │   │
│  │              │    │              │    │  - Gap Report (.md)  │   │
│  │ - Go source  │    │ - Gap Detect │    │  - Draft Docs        │   │
│  │ - Changelog  │    │ - Doc Score  │    │  - GitHub Issues     │   │
│  │ - Docs site  │    │ - Draft Gen  │    │  - PR Comments       │   │
│  └──────────────┘    └──────────────┘    └──────────────────────┘   │
│         │                   │                                         │
│  ┌──────▼───────────────────▼──────────────────────────────────┐    │
│  │                    Vector Store (FAISS)                       │    │
│  │   - Indexed documentation chunks                             │    │
│  │   - Indexed source code symbols                              │    │
│  └──────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘

          Triggered by:
          ┌────────────────────────────────────┐
          │  GitHub Actions                     │
          │  - On PR merge to main              │
          │  - Weekly scheduled scan            │
          │  - Manual workflow dispatch         │
          └────────────────────────────────────┘
```

---

## Components

### 1. Ingestion Layer

Responsible for pulling raw data from two sources and normalising it.

#### 1a. Source Code Indexer (`src/indexer/source.py`)
- Clones/pulls target OpenKruise repos (kruise, rollouts, agents, kruise-game)
- Parses Go source files to extract:
  - Exported struct types and their fields (via `go/ast` or regex)
  - CRD spec definitions (`// +kubebuilder` marker comments)
  - API types under `pkg/apis/` and `api/`
  - Changelog entries per version
- Outputs structured JSON: `{ "symbol": "WorkloadTypeLabel", "file": "pkg/util/constant.go", "doc_comment": "...", "repo": "rollouts" }`

#### 1b. Documentation Crawler (`src/indexer/docs.py`)
- Fetches all markdown files from `openkruise/openkruise.io` repo
- Parses front-matter (title, slug, tags) and body text
- Chunks documents into ~512-token segments for vector search
- Outputs structured JSON: `{ "page": "rollouts/tutorials/custom_workload", "title": "...", "content": "..." }`

#### 1c. Vector Store (`src/indexer/store.py`)
- Embeds both source symbols and doc chunks using `sentence-transformers` (`all-MiniLM-L6-v2`) — runs locally, no API key needed
- Stores in FAISS index (local, no infra needed for PoC)
- Supports similarity search: "find docs related to this Go symbol"

---

### 2. LLM Core

The agent layer — orchestrated as a tool-calling loop using the **Gemini 1.5 Flash API** (free tier: 1,500 req/day, 1M tokens/min).

#### 2a. Gap Detector (`src/agent/gap_detector.py`)

**Input:** A Go symbol (struct, function, constant, CRD field) from the source indexer
**Process:**
1. Semantic search in the vector store for docs covering this symbol
2. If similarity score < threshold → likely undocumented
3. Send to Gemini with the prompt:
   > "Given this Go source symbol and its code comment, and the closest matching documentation page found, determine: (a) is this feature documented? (b) if partially, what is missing? (c) confidence score 0-100."
4. Gemini returns structured JSON: `{ "documented": false, "gap": "...", "confidence": 87 }`

**Output:** List of `GapResult` objects with symbol, gap description, and confidence score

#### 2b. Doc Scorer (`src/agent/scorer.py`)

**Input:** An existing documentation page
**Process:**
1. Extract all mentioned feature names, CRD fields, and CLI flags from the page
2. Cross-reference against source code to check if all current fields are covered
3. Gemini scores the page on: Completeness, Accuracy (matches source), Freshness (last code change vs. doc change)

**Output:** `DocScore { page, completeness: 72, accuracy: 91, freshness: 45, issues: [...] }`

#### 2c. Draft Generator (`src/agent/drafter.py`)

**Input:** A `GapResult` with undocumented symbol + relevant source code context
**Process:**
1. Fetches the actual source file section around the symbol
2. Finds the closest existing doc page as a style reference
3. Sends to Gemini:
   > "Write a documentation section for this feature following the style and structure of the provided reference page. Include: description, CRD fields table (if applicable), example YAML, and common pitfalls."
4. Returns raw markdown — ready to paste into the website repo

**Output:** Draft markdown string

---

### 3. Output Layer (`src/output/`)

#### 3a. Gap Report Generator (`report.py`)
Aggregates all `GapResult` objects into a structured markdown report:
```
# OpenKruise Documentation Gap Report
Generated: 2026-05-15

## Summary
- Repos scanned: 4
- Symbols analyzed: 312
- Gaps found: 18 (high confidence: 7)

## High-Confidence Gaps
| Symbol | Repo | File | Gap Description | Confidence |
|--------|------|------|-----------------|------------|
| WorkloadTypeLabel | rollouts | constant.go | No tutorial for custom StatefulSet workloads | 94% |
...
```

#### 3b. GitHub Issue Creator (`github_issues.py`)
For each high-confidence gap:
- Checks if an issue already exists (searches by symbol name + "documentation")
- If not, opens a GitHub issue in `openkruise/openkruise.io` with:
  - Which feature is undocumented
  - Link to the source file
  - Auto-generated draft doc (attached as issue comment)
  - Label: `documentation`, `doc-gap`

#### 3c. PR Comment Bot (`pr_comment.py`)
When triggered on a PR merge:
- Analyzes only the diff (changed/added Go files)
- Posts a comment on the PR: "This PR introduces X. No documentation found — consider adding a tutorial."

---

### 4. GitHub Actions Integration (`.github/workflows/`)

#### `doc-gap-scan.yml` — Weekly full scan
```yaml
on:
  schedule:
    - cron: '0 9 * * 1'   # Every Monday 9am UTC
  workflow_dispatch:        # Manual trigger
```
Steps: checkout → index → detect gaps → generate report → open issues

#### `pr-doc-check.yml` — Per-PR doc impact check
```yaml
on:
  pull_request:
    types: [closed]
    branches: [main]
```
Steps: get diff → analyze changed Go files → post PR comment if doc gap found

---

## Data Flow (End-to-End)

```
1. Trigger (schedule / PR merge / manual)
        │
        ▼
2. Source Indexer
   Fetch repos via GitHub API (PAT) → parse Go AST → extract symbols → JSON
        │
        ▼
3. Docs Crawler
   Fetch openkruise.io markdown via GitHub API (PAT) → chunk → JSON
        │
        ▼
4. Vector Store
   Embed both via sentence-transformers (local, no API) → FAISS index
        │
        ▼
5. Gap Detector (Gemini 1.5 Flash — free tier)
   For each symbol → semantic search → LLM evaluation → GapResult
        │
        ▼
6. Draft Generator (Gemini 1.5 Flash — free tier)  [only for high-confidence gaps]
   Source context + style reference → LLM → draft markdown
        │
        ▼
7. Output
   ├── Gap Report .md (always)
   ├── GitHub Issues via GitHub API (PAT) (if --open-issues flag)
   └── PR Comments via GitHub API (PAT) (if triggered by PR)
```

---

## Tech Stack

| Component | Technology | Cost | Why |
|---|---|---|---|
| Language | Python 3.11 | Free | Fast iteration, rich LLM ecosystem |
| LLM | Gemini 1.5 Flash (Google AI Studio) | Free tier | 1,500 req/day, 1M tokens/min — sufficient for PoC |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) | Free, local | No API key — runs on CPU, good enough for semantic search |
| Vector Store | FAISS (local) | Free | No infra needed for PoC; swap to Pinecone/Weaviate for prod |
| Go AST parsing | `tree-sitter-go` (Python bindings) | Free | Accurate symbol extraction without running Go toolchain |
| GitHub API | `PyGithub` + Personal Access Token | Free | 5,000 req/hour authenticated; needed for repo reads + issue/comment writes |
| CLI | `typer` | Free | Clean CLI for running individual pipeline stages |
| Config | `pydantic-settings` + `.env` | Free | Typed config with env var support |

### External Credentials Needed

| Credential | Where to Get | Why Needed |
|---|---|---|
| `GEMINI_API_KEY` | [aistudio.google.com](https://aistudio.google.com) → Get API key | Authenticates all LLM calls (gap detection, scoring, draft generation) |
| `GITHUB_TOKEN` | GitHub → Settings → Developer Settings → Personal Access Tokens → Fine-grained token with `Contents: Read` + `Issues: Write` + `Pull requests: Write` | Read repo files at 5K req/hr; write issues and PR comments |

---

## Directory Structure

```
doc-agent-poc/
├── architecture.md          ← this file
├── README.md
├── .env.example
├── requirements.txt
├── src/
│   ├── indexer/
│   │   ├── source.py        ← Go source parser
│   │   ├── docs.py          ← Docs site crawler
│   │   └── store.py         ← FAISS vector store
│   ├── agent/
│   │   ├── gap_detector.py  ← Gap detection via Claude
│   │   ├── scorer.py        ← Doc completeness scorer
│   │   └── drafter.py       ← Draft doc generator
│   ├── output/
│   │   ├── report.py        ← Markdown gap report
│   │   ├── github_issues.py ← GitHub issue creator
│   │   └── pr_comment.py    ← PR comment bot
│   └── main.py              ← CLI entrypoint (typer)
├── .github/
│   └── workflows/
│       ├── doc-gap-scan.yml
│       └── pr-doc-check.yml
├── tests/
│   ├── test_gap_detector.py
│   └── test_source_indexer.py
└── sample_output/
    └── gap_report_example.md
```

---

## What Makes This Differentiated

1. **Code-aware, not keyword-based** — uses semantic embeddings and Go AST parsing, not just grep
2. **Multi-repo** — scans all OpenKruise sub-projects in one run, not just the website repo
3. **Generates drafts, not just findings** — maintainers get ready-to-merge markdown, not just a list of problems
4. **PR-aware** — can comment on PRs at merge time, closing the doc feedback loop at the source
5. **Directly maps to LFX deliverables** — the mentorship asks for a Document Agent; this is a working implementation of exactly that

---

## Mapping to LFX Mentorship Deliverables

| LFX Deliverable | PoC Component |
|---|---|
| Identify documentation gaps across OpenKruise repos | Gap Detector + Doc Scorer |
| Generate draft documentation for undocumented features | Draft Generator |
| Integrate with OpenKruise website workflow | GitHub Issues + PR Comment Bot |
| Automate the doc review pipeline | GitHub Actions workflows |
| Refreshed documentation on openkruise.io | Output of Draft Generator → PRs to website repo |
