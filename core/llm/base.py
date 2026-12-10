"""Provider-agnostic LLM contract and error types."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential_jitter


class LLMError(RuntimeError):
    """User-facing generation error."""


class RetryableLLMError(LLMError):
    """Temporary provider error: rate limit, timeout or 5xx."""


class ConfigError(LLMError):
    """Missing key or invalid local configuration."""


def _status_code(exc: Exception) -> int | None:
    for attr in ("status_code", "code", "http_status"):
        value = getattr(exc, attr, None)
        if isinstance(value, int):
            return value
    response = getattr(exc, "response", None)
    value = getattr(response, "status_code", None)
    return value if isinstance(value, int) else None


def wrap_provider_error(exc: Exception, provider: str) -> LLMError:
    status = _status_code(exc)
    message = str(exc).strip() or exc.__class__.__name__
    if status in (408, 409, 429) or (status is not None and status >= 500):
        return RetryableLLMError(f"{provider}: temporary error ({status}). {message[:240]}")
    return LLMError(f"{provider}: {message[:400]}")


retry_api = retry(
    reraise=True,
    stop=stop_after_attempt(3),
    wait=wait_exponential_jitter(initial=1, max=8),
    retry=retry_if_exception_type(RetryableLLMError),
)


class LLMProvider(ABC):
    provider_name: str = "provider"

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    @abstractmethod
    def complete(
        self,
        *,
        system: str,
        user: str,
        json_mode: bool = True,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        """Return raw model text."""

    @abstractmethod
    def test_connection(self) -> tuple[bool, str]:
        """Run a cheap call and return (ok, detail)."""


def _client_options() -> dict[str, Any]:
    return {"timeout": 90.0, "max_retries": 0}
