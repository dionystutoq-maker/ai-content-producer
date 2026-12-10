"""Google Gemini provider."""

from __future__ import annotations

from typing import Any

from google import genai
from google.genai import types

from core.llm.base import LLMError, LLMProvider, retry_api, wrap_provider_error


class GeminiProvider(LLMProvider):
    provider_name = "gemini"

    def __init__(self, api_key: str, model: str) -> None:
        super().__init__(api_key, model)
        self._client = genai.Client(api_key=api_key)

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
        config_kwargs: dict[str, Any] = {
            "system_instruction": system,
            "temperature": temperature,
            "response_mime_type": "application/json" if json_mode else "text/plain",
        }
        if max_tokens:
            config_kwargs["max_output_tokens"] = max_tokens
        try:
            response = self._client.models.generate_content(
                model=self.model,
                contents=user,
                config=types.GenerateContentConfig(**config_kwargs),
            )
        except Exception as exc:  # noqa: BLE001 - converted into a friendly error
            raise wrap_provider_error(exc, self.provider_name) from exc

        try:
            text = response.text
        except Exception as exc:  # noqa: BLE001 - safety block or empty candidates
            raise LLMError(f"gemini: no text returned ({exc})") from exc
        if not text or not text.strip():
            raise LLMError("gemini: empty response")
        return text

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
