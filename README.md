# MindVault

A local bookmark manager. You save a link, and a language model running on your own machine (through Ollama) gives it a one-word category. Nothing is sent to an outside service.

![MindVault screenshot](docs/screenshot.png)

## Stack

- **FastHTML**: Python web framework
- **SQLite** (via `fastlite`): storage in a local file
- **Tailwind CSS**: styling, loaded from the CDN
- **Ollama with `qwen2.5-coder:14b`**: local tagging model
- **Playwright**: end-to-end UI check

## Requirements

- Python 3 and a virtual environment (see Setup)
- [Ollama](https://ollama.com) running locally on port 11434, with the model pulled: `ollama pull qwen2.5-coder:14b`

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

## How it works

1. Enter a **Title** and **URL** and click **Analyze & Inject Node**.
2. The app asks the local model for one category word (for example AI, Dev, Design, Finance).
3. The entry appears in the **Knowledge Fabric** list with its tag, and is saved to `mindvault_storage.db`.

## Limits

- If Ollama is not running, or the model takes longer than 15 seconds (a cold start can), the entry is saved with the tag `General`. Nothing is retried.
- There is no login: anyone who can reach the port can add or read entries, so keep it on localhost.
- Tags are one word and not validated against a fixed list.
- Tests are a single end-to-end smoke check (`test_ui.py`); there are no unit tests or CI yet.

## Test

```bash
source .venv/bin/activate
# Start the server first, then in another terminal:
python test_ui.py
```

## License

MIT. See [LICENSE](LICENSE).
