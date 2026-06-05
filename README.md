# GitCommit AI

GitCommit AI is an AI-powered meta-software development tool for DTS114TC CW2. It analyses a Git diff and generates a validated Conventional Commit message through a Flask website and API.

## Main features

- Flask API endpoint: `POST /api/commit`
- Website interface with an automatically generated SVG pipeline image
- Optional school-provided OpenAI-compatible LLM API
- Deterministic fallback mode for reproducible marking and deployment
- Generated SDLC documentation and UML diagrams under `docs/`
- Pytest test suite and GitHub Actions CI workflow
- Render deployment configuration through `Procfile`, `render.yaml`, and `runtime.txt`

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
python app.py
```

Open `http://127.0.0.1:5000`.

## School API setup

Copy `.env.example` to `.env` and fill in the values from the school free API account:

```text
LLM_API_KEY=...
LLM_BASE_URL=...
LLM_MODEL=...
```

If the API key is absent or the API call fails, the system automatically uses deterministic fallback mode. This makes the website reliable for markers and still demonstrates AI-specific design decisions.

## Deployment summary

1. Push this `generated_app` folder as the root of a GitHub repository.
2. Confirm GitHub Actions passes.
3. Create a Render Web Service.
4. Build command: `pip install -r requirements.txt`.
5. Start command: `gunicorn app:app`.
6. Add `LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL` as Render environment variables.
