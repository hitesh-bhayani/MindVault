# MindVault

Autonomous Neural Knowledge Vault — a local, AI-powered bookmark manager and knowledge graph.

## Stack

- **FastHTML** — Python HTML framework
- **SQLite** (via `fastlite`) — persistent storage
- **Tailwind CSS** — utility-first styling (CDN)
- **Ollama + Qwen 2.5 Coder 14B** — local LLM auto-tagging
- **Playwright** — E2E browser testing

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fasthtml fastlite requests playwright uvicorn
playwright install chromium
```

## Run

```bash
source .venv/bin/activate
python app.py
```

Opens at `http://127.0.0.1:5001`.

## Usage

1. Enter a **Title** and **URL** for a resource.
2. Click **Analyze & Inject Node** — the app calls a local Ollama model to auto-tag the entry.
3. The node appears in the **Knowledge Fabric** panel with its AI-assigned tag.
4. All data persists in `mindvault_storage.db`.

## Test

```bash
source .venv/bin/activate
# Start the server first, then in another terminal:
python test_ui.py
```

## Pipeline

`build_pipeline.py` is an autonomous build script that:
- Generates app code
- Runs Playwright E2E validations
- Pushes to GitHub (requires `GITHUB_TOKEN` and `GITHUB_USERNAME`)
