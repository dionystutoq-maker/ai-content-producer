"""Provider factory with a small in-process cache."""

from __future__ import annotations

from functools import lru_cache

from core.config import Settings, load_settings
from core.llm.base import ConfigError, LLMProvider
from core.llm.gemini_provider import GeminiProvider
from core.llm.openai_provider import OpenAIProvider, OpenRouterProvider


def build_provider(provider: str, api_key: str, model: str) -> LLMProvider:
    name = (provider or "openai").strip().lower()
    if not api_key:
        raise ConfigError(f"No API key for {name}")
    if name == "openrouter":
        return OpenRouterProvider(api_key=api_key, model=model)
    if name == "gemini":
        return GeminiProvider(api_key=api_key, model=model)
    return OpenAIProvider(api_key=api_key, model=model)


@lru_cache(maxsize=8)
def _cached_provider(provider: str, api_key: str, model: str) -> LLMProvider:
    return build_provider(provider, api_key, model)


def get_provider(settings: Settings | None = None) -> LLMProvider:
    active = settings or load_settings()
    if not active.api_key:
        raise ConfigError(f"No API key for {active.provider}")
    return _cached_provider(active.provider, active.api_key, active.model_id)


def clear_provider_cache() -> None:
    _cached_provider.cache_clear()
