# System Design

GitCommit AI is designed as a small Flask-based meta-software development system.

```text
Browser UI -> Flask /api/commit -> CommitAIEngine -> LLM API or fallback -> validated commit JSON
```

The design separates the web layer from the AI engine. This makes it easier to test the commit generation logic independently from Flask routing.

## Main components

- `app.py`: Flask application factory and API routes.
- `src/commit_engine.py`: diff analysis, LLM validation, fallback rules, and Conventional Commit formatting.
- `src/llm_client.py`: OpenAI-compatible chat completion API client.
- `templates/index.html`: website structure.
- `static/`: generated SVG image, JavaScript, and CSS.
- `tests/`: API and engine tests.
