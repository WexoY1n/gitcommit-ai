from __future__ import annotations

import os
import re
from typing import Any, Dict

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from src.commit_engine import CommitAIEngine


load_dotenv()

CONVENTIONAL_PATTERN = re.compile(
    r"^(feat|fix|docs|style|refactor|test|chore)(\([a-z0-9_-]+\))?: .+"
)
MAX_DIFF_CHARS = 12000


def _error(message: str, status_code: int = 400):
    return jsonify({"error": message, "status": "failed"}), status_code


def create_app() -> Flask:
    app = Flask(__name__)
    engine = CommitAIEngine(allow_llm=True)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify({
            "status": "ok",
            "service": "GitCommit AI",
            "version": "2.0-api-ready",
            "llm_configured": engine.llm_configured,
            "llm_mode": "online API available" if engine.llm_configured else "local fallback",
            "max_diff_chars": MAX_DIFF_CHARS,
        })

    @app.get("/api/sample-diff")
    def sample_diff():
        return jsonify({
            "sample": """diff --git a/app.py b/app.py\n+++ b/app.py\n+@app.post('/api/commit')\n+def commit():\n+    return jsonify(engine.generate(request.json['diff']))\n"""
        })

    @app.post("/api/commit")
    def commit():
        if not request.is_json:
            return _error("Request body must be JSON with a 'diff' field.")

        payload: Dict[str, Any] = request.get_json(silent=True) or {}
        diff = payload.get("diff", "")
        ticket = payload.get("ticket")

        if not isinstance(diff, str):
            return _error("The 'diff' field must be a string.")
        if len(diff) > MAX_DIFF_CHARS:
            return _error(f"The diff is too long. Maximum length is {MAX_DIFF_CHARS} characters.", 413)
        if ticket is not None and not isinstance(ticket, str):
            return _error("The optional 'ticket' field must be a string.")

        result = engine.generate(diff, ticket=ticket)
        result["valid_conventional_format"] = bool(
            CONVENTIONAL_PATTERN.match(result.get("message", ""))
        )
        return jsonify(result)

    return app


app = create_app()


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=debug_mode)
