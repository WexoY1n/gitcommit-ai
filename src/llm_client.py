from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests
from dotenv import load_dotenv


@dataclass
class LLMConfig:
    """Runtime configuration for an OpenAI-compatible chat completion API."""

    api_key: str = ""
    base_url: str = ""
    model: str = ""
    timeout_seconds: int = 18

    @classmethod
    def from_environment(cls) -> "LLMConfig":
        load_dotenv()
        api_key = (
            os.getenv("LLM_API_KEY")
            or os.getenv("XIPUAI_API_KEY")
            or os.getenv("DEEPSEEK_API_KEY")
            or os.getenv("OPENAI_API_KEY")
            or ""
        ).strip()
        base_url = (
            os.getenv("LLM_BASE_URL")
            or os.getenv("LLM_API_BASE")
            or os.getenv("LLM_API_URL")
            or "https://api.deepseek.com/v1"
        ).strip()
        model = (os.getenv("LLM_MODEL") or "deepseek-chat").strip()
        return cls(api_key=api_key, base_url=base_url, model=model)

    @property
    def configured(self) -> bool:
        return bool(self.api_key and self.base_url and self.model)

    @property
    def chat_completions_url(self) -> str:
        url = self.base_url.rstrip("/")
        if url.endswith("/chat/completions"):
            return url
        if url.endswith("/v1"):
            return f"{url}/chat/completions"
        return f"{url}/v1/chat/completions"


class OpenAICompatibleClient:
    """Small client for school-provided or public OpenAI-compatible LLM APIs.

    API keys are read from environment variables, not hard-coded, so the project can
    be safely committed to GitHub and deployed with platform environment settings.
    """

    def __init__(self, config: Optional[LLMConfig] = None):
        self.config = config or LLMConfig.from_environment()

    @property
    def configured(self) -> bool:
        return self.config.configured

    def generate_commit_json(self, diff_text: str, ticket: Optional[str] = None) -> Optional[Dict[str, Any]]:
        if not self.configured:
            print("LLM DEBUG: client is not configured")
            return None

        system_prompt = (
            "You are an AI assistant inside a meta-software development tool. "
            "Convert a Git diff into exactly one Conventional Commit message. "
            "Return only valid JSON. Do not use Markdown. "
            "The JSON object must include commit_type, scope, summary, message, confidence, and rationale."
        )

        user_prompt = {
            "task": "Generate a conventional commit message from the git diff.",
            "allowed_types": ["feat", "fix", "docs", "style", "refactor", "test", "chore"],
            "required_json_keys": ["commit_type", "scope", "summary", "message", "confidence", "rationale"],
            "format_rule": "message must match type(scope): summary",
            "ticket": ticket or "",
            "git_diff": diff_text[:10000],
        }

        payload = {
            "model": self.config.model,
            "temperature": 0.2,
            "top_p": 1,
            "stream": False,
            "max_tokens": 512,
            "thinking.type": "enabled",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(user_prompt, ensure_ascii=False)},
            ],
        }

        headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json",
        }

        try:
            print("LLM DEBUG URL:", self.config.chat_completions_url)
            print("LLM DEBUG MODEL:", self.config.model)
            print("LLM DEBUG CONFIGURED:", self.config.configured)

            response = requests.post(
                self.config.chat_completions_url,
                headers=headers,
                json=payload,
                timeout=self.config.timeout_seconds,
            )

            print("LLM STATUS:", response.status_code)
            print("LLM RAW RESPONSE:", response.text[:1200])

            response.raise_for_status()

            data = response.json()
            content = data["choices"][0]["message"]["content"]

            print("LLM CONTENT:", content[:1200])

            parsed = self._parse_json_object(content)

            if parsed is None:
                print("LLM DEBUG: failed to parse JSON from model output")
                return None

            return parsed

        except Exception as exc:
            print("LLM API ERROR:", repr(exc))
            return None

    @staticmethod
    def _parse_json_object(text: str) -> Optional[Dict[str, Any]]:
        cleaned = text.strip()
        cleaned = re.sub(r"^```json\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"^```\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
            if not match:
                return None
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return None
