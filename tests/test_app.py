import re

from app import MAX_DIFF_CHARS, create_app


def clear_api_env(monkeypatch):
    for name in ["LLM_API_KEY", "XIPUAI_API_KEY", "DEEPSEEK_API_KEY", "OPENAI_API_KEY"]:
        monkeypatch.delenv(name, raising=False)


def test_health_endpoint_without_api_key(monkeypatch):
    clear_api_env(monkeypatch)
    app = create_app()
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["llm_mode"] == "local fallback"
    assert data["max_diff_chars"] == MAX_DIFF_CHARS


def test_commit_generation_endpoint_returns_conventional_commit(monkeypatch):
    clear_api_env(monkeypatch)
    app = create_app()
    client = app.test_client()
    diff = """diff --git a/app.py b/app.py
+++ b/app.py
+@app.post('/api/commit')
+def commit():
+    return jsonify({'message': 'ok'})
"""
    response = client.post("/api/commit", json={"diff": diff, "ticket": "DTS114-01"})
    assert response.status_code == 200
    data = response.get_json()
    assert data["valid_conventional_format"] is True
    assert re.match(r"^(feat|fix|docs|style|refactor|test|chore)\([a-z0-9_-]+\): .+", data["message"])
    assert data["ai_mode"] == "deterministic-fallback"
    assert data["changed_files"] == ["app.py"]
    assert data["additions"] >= 1


def test_empty_diff_uses_safe_fallback(monkeypatch):
    clear_api_env(monkeypatch)
    app = create_app()
    client = app.test_client()
    response = client.post("/api/commit", json={"diff": ""})
    data = response.get_json()
    assert response.status_code == 200
    assert data["ai_mode"] == "fallback-empty-input"
    assert data["message"].startswith("chore(repo):")


def test_invalid_payload_returns_400(monkeypatch):
    clear_api_env(monkeypatch)
    app = create_app()
    client = app.test_client()
    response = client.post("/api/commit", data="not json", content_type="text/plain")
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_large_diff_returns_413(monkeypatch):
    clear_api_env(monkeypatch)
    app = create_app()
    client = app.test_client()
    response = client.post("/api/commit", json={"diff": "+" * (MAX_DIFF_CHARS + 1)})
    assert response.status_code == 413
