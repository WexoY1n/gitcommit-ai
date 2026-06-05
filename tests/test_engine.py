from src.commit_engine import CommitAIEngine


class FakeLLMClient:
    configured = True

    def __init__(self, payload):
        self.payload = payload

    def generate_commit_json(self, diff_text, ticket=None):
        return self.payload


def test_engine_accepts_valid_llm_output():
    fake = FakeLLMClient({
        "commit_type": "feat",
        "scope": "api",
        "summary": "add commit endpoint",
        "message": "feat(api): add commit endpoint",
        "confidence": 0.91,
        "rationale": "The diff adds a new Flask route."
    })
    engine = CommitAIEngine(allow_llm=True, llm_client=fake)
    result = engine.generate("diff --git a/app.py b/app.py\n+++ b/app.py\n+@app.post('/api/commit')")
    assert result["ai_mode"] == "llm-api-openai-compatible"
    assert result["message"] == "feat(api): add commit endpoint"
    assert result["confidence"] == 0.91


def test_engine_falls_back_when_llm_output_invalid():
    fake = FakeLLMClient({"message": "this is not a conventional commit"})
    engine = CommitAIEngine(allow_llm=True, llm_client=fake)
    result = engine.generate("diff --git a/static/styles.css b/static/styles.css\n+++ b/static/styles.css\n+.card { padding: 12px; }")
    assert result["ai_mode"] == "deterministic-fallback"
    assert result["message"].startswith("style(ui):")


def test_docs_diff_is_classified_as_docs():
    engine = CommitAIEngine(allow_llm=False)
    result = engine.generate("diff --git a/docs/requirements.md b/docs/requirements.md\n+++ b/docs/requirements.md\n+New requirement")
    assert result["commit_type"] == "docs"
    assert result["scope"] == "docs"
