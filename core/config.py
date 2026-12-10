"""Typed application settings loaded from ``.env``."""

from __future__ import annotations

import os
from functools import lru_cache

from dotenv import set_key
from pydantic_settings import BaseSettings, SettingsConfigDict

from core.storage.paths import ENV_PATH

DEFAULT_MODELS: dict[str, str] = {
    "openai": "gpt-4.1-mini",
    "openrouter": "openai/gpt-4.1-mini",
    "gemini": "gemini-2.5-flash",
}

PROVIDER_LABELS: dict[str, str] = {
    "openai": "OpenAI",
    "openrouter": "OpenRouter",
    "gemini": "Google Gemini",
}

API_KEY_FIELDS: dict[str, str] = {
    "openai": "OPENAI_API_KEY",
    "openrouter": "OPENROUTER_API_KEY",
    "gemini": "GEMINI_API_KEY",
}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ENV_PATH),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    demo_mode: bool = True
    llm_provider: str = "openai"
    openai_api_key: str = ""
    openrouter_api_key: str = ""
    gemini_api_key: str = ""
    default_model: str = ""
    temperature: float = 0.7

    @property
    def provider(self) -> str:
        name = (self.llm_provider or "openai").strip().lower()
        return name if name in DEFAULT_MODELS else "openai"

    @property
    def api_key(self) -> str:
        if self.provider == "openai":
            return self.openai_api_key.strip()
        if self.provider == "openrouter":
            return self.openrouter_api_key.strip()
        return self.gemini_api_key.strip()

    @property
    def model_id(self) -> str:
        custom = (self.default_model or "").strip()
        return custom or DEFAULT_MODELS[self.provider]

    @property
    def is_ready(self) -> bool:
        return self.demo_mode or bool(self.api_key)


@lru_cache(maxsize=1)
def load_settings() -> Settings:
    return Settings()


def reload_settings() -> Settings:
    load_settings.cache_clear()
    return load_settings()


def save_env(values: dict[str, str]) -> None:
    """Persist settings to ``.env`` and apply them to the current process."""
    ENV_PATH.touch(exist_ok=True)
    for key, value in values.items():
        if value is None:
            continue
        set_key(str(ENV_PATH), key, str(value))
        os.environ[key] = str(value)
    reload_settings()


def mask_key(key: str) -> str:
    cleaned = (key or "").strip()
    if not cleaned:
        return ""
    if len(cleaned) <= 8:
        return "••••"
    return f"••••{cleaned[-4:]}"


def current_key() -> str:
    return load_settings().api_key
