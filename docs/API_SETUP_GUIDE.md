# API Setup Guide

The app supports school-provided free API accounts if they are OpenAI-compatible.

## Local setup

1. Copy `.env.example` to `.env`.
2. Fill in:

```text
LLM_API_KEY=your_key
LLM_BASE_URL=https://your-school-api-host/v1
LLM_MODEL=your_model
```

3. Run:

```bash
python app.py
```

Open `/api/health`. If configured correctly, `llm_mode` should be `online API available`.

## Deployment setup

On Render, add the same three values in Environment Variables. Do not upload `.env` to GitHub.
