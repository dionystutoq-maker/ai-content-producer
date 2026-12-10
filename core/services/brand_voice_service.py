"""Brand voice extraction and persistence."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import ValidationError

from core.config import load_settings
from core.demo_fixtures import demo_brand_voice
from core.llm.runner import run_structured
from core.options import language_name
from core.prompt_loader import render_prompt
from core.schemas import BrandVoice
from core.storage.json_store import read_json, write_json
from core.storage.paths import BRAND_VOICE_BACKUP_PATH, BRAND_VOICE_PATH
from core.utils.text import clean_post

MAX_SAMPLE_CHARS = 4000


def extract_brand_voice(samples: list[str], language: str) -> BrandVoice:
    cleaned = [clean_post(sample)[:MAX_SAMPLE_CHARS] for sample in samples if sample and sample.strip()]
    system = render_prompt("system_base.md", content_language_name=language_name(language))
    user = render_prompt(
        "brand_voice.md",
        language_name=language_name(language),
        sample_count=len(cleaned),
        samples=cleaned,
    )
    return run_structured(
        schema=BrandVoice,
        system=system,
        user=user,
        demo_payload=lambda: demo_brand_voice(cleaned, language),
        temperature=0.4,
        max_tokens=3000,
    )


def save_brand_voice(voice: BrandVoice, samples_count: int, language: str) -> dict[str, Any]:
    existing = read_json(BRAND_VOICE_PATH)
    if existing:
        write_json(BRAND_VOICE_BACKUP_PATH, existing)

    settings = load_settings()
    meta: dict[str, Any] = {
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "samples_count": samples_count,
        "language": language,
        "provider": "demo" if settings.demo_mode else settings.provider,
        "model": "demo" if settings.demo_mode else settings.model_id,
    }
    write_json(BRAND_VOICE_PATH, {"meta": meta, "voice": voice.model_dump()})
    return meta


def load_brand_voice() -> tuple[BrandVoice, dict[str, Any]] | None:
    data = read_json(BRAND_VOICE_PATH)
    if not isinstance(data, dict) or "voice" not in data:
        return None
    try:
        voice = BrandVoice.model_validate(data["voice"])
    except ValidationError:
        return None
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    return voice, meta


def style_card_from_profile() -> str:
    loaded = load_brand_voice()
    return loaded[0].style_card if loaded else ""


def clear_brand_voice() -> None:
    BRAND_VOICE_PATH.unlink(missing_ok=True)
    BRAND_VOICE_BACKUP_PATH.unlink(missing_ok=True)
