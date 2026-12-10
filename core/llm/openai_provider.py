"""OpenAI and OpenRouter providers (OpenAI-compatible API)."""

from __future__ import annotations

from typing import Any

from openai import OpenAI

from core.llm.base import LLMError, LLMProvider, retry_api, wrap_provider_error


class OpenAIProvider(LLMProvider):
    provider_name = "openai"
    base_url: str | None = None
    extra_headers: dict[str, str] | None = None

    def __init__(self, api_key: str, model: str) -> None:
        super().__init__(api_key, model)
        options: dict[str, Any] = {"timeout": 90.0, "max_retries": 0}
        if self.base_url:
            options["base_url"] = self.base_url
        if self.extra_headers:
            options["default_headers"] = self.extra_headers
        self._client = OpenAI(api_key=api_key, **options)

    @retry_api
    def complete(
        self,
        *,
        system: str,
        user: str,
        json_mode: bool = True,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": temperature,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        if max_tokens:
            payload["max_tokens"] = max_tokens
        try:
            response = self._client.chat.completions.create(**payload)
        except Exception as exc:  # noqa: BLE001 - converted into a friendly error
            raise wrap_provider_error(exc, self.provider_name) from exc

        if not response.choices:
            raise LLMError(f"{self.provider_name}: empty response")
        content = response.choices[0].message.content
        if not content or not content.strip():
            raise LLMError(f"{self.provider_name}: empty response")
        return content

    def test_connection(self) -> tuple[bool, str]:
        try:
            self.complete(
                system="You are a connectivity test. Answer with one word.",
                user="Reply with: ok",
                json_mode=False,
                temperature=0.0,
                max_tokens=16,
            )
            return True, self.model
        except Exception as exc:  # noqa: BLE001 - shown to the user
            return False, str(exc)


class OpenRouterProvider(OpenAIProvider):
    provider_name = "openrouter"
    base_url = "https://openrouter.ai/api/v1"
    extra_headers = {
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "AI Content & Reels Producer",
    }
