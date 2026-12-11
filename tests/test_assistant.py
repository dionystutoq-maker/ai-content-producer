from __future__ import annotations

import pytest

from core.config import Settings
from core.demo_assistant import demo_assistant_reply
from core.llm.base import ConfigError, LLMError
from core.services import assistant_service
from core.services.assistant_service import AudioNotSupportedError


def context(**overrides):
    base = {
        "voice": None,
        "voice_meta": {},
        "content": None,
        "analysis": None,
    }
    base.update(overrides)
    return base


def test_demo_navigation_mentions_all_pages():
    answer = demo_assistant_reply("Где что находится?", "ru", context())
    assert "Голос бренда" in answer
    assert "Контент-завод" in answer
    assert "Анализатор" in answer
    assert "AI-ассистент" in answer


def test_demo_navigation_in_english():
    answer = demo_assistant_reply("Where is everything?", "en", context())
    assert "Brand voice" in answer
    assert "Content factory" in answer


def test_demo_voice_uses_saved_profile():
    ctx = context(voice={"tone_keywords": ["смелый", "конкретный"], "hook_patterns": ["ошибка"]})
    answer = demo_assistant_reply("Как усилить голос бренда?", "ru", ctx)
    assert "смелый" in answer
    assert "Профиль уже работает" in answer


def test_demo_content_uses_latest_pack():
    ctx = context(
        content={
            "title": "Узкая аудитория",
            "output": {
                "angle": "Писать для ста человек",
                "hooks": [{"text": "Стоп, не пытайся нравиться всем"}],
            },
        }
    )
    answer = demo_assistant_reply("Дай идеи хуков", "ru", ctx)
    assert "Писать для ста человек" in answer
    assert "Стоп, не пытайся нравиться всем" in answer


def test_demo_analysis_uses_latest_verdict():
    ctx = context(analysis={"output": {"verdict": "Пост сработал на контрасте цифр."}})
    answer = demo_assistant_reply("Что говорят метрики?", "ru", ctx)
    assert "Пост сработал на контрасте цифр." in answer


def test_demo_plan_is_in_english_for_en():
    answer = demo_assistant_reply("Build my content plan for the week", "en", context())
    assert "7-day plan" in answer


def test_answer_question_empty_raises():
    with pytest.raises(LLMError):
        assistant_service.answer_question("   ", [], "ru")


def test_answer_question_demo_uses_scripted_reply(monkeypatch):
    monkeypatch.setattr(assistant_service, "load_settings", lambda: Settings(demo_mode=True))
    monkeypatch.setattr(assistant_service, "load_context", lambda: context())
    answer = assistant_service.answer_question("Где настройки?", [], "ru")
    assert "Настройки" in answer


def test_answer_question_live_renders_context_prompt(monkeypatch):
    class FakeProvider:
        def __init__(self) -> None:
            self.calls = []

        def complete(self, **kwargs):
            self.calls.append(kwargs)
            return "Готовый ответ"

    provider = FakeProvider()
    settings = Settings(demo_mode=False, openai_api_key="key")
    monkeypatch.setattr(assistant_service, "load_settings", lambda: settings)
    monkeypatch.setattr(assistant_service, "load_context", lambda: context(
        voice={"tone_keywords": ["смелый"], "style_card": "Пиши прямо"},
        content={"title": "Тема", "output": {"angle": "Угол", "hooks": [{"text": "Хук"}]}},
        analysis={"output": {"verdict": "Вердикт"}},
    ))
    monkeypatch.setattr(assistant_service, "get_provider", lambda _settings: provider)

    answer = assistant_service.answer_question("Что дальше?", [], "ru")

    assert answer == "Готовый ответ"
    system = provider.calls[0]["system"]
    assert "AI marketing strategist" in system
    assert "смелый" in system
    assert "Угол" in system
    assert "Вердикт" in system
    assert provider.calls[0]["json_mode"] is False


def test_edge_voice_selects_language():
    assert assistant_service._edge_voice("ru") == "ru-RU-SvetlanaNeural"
    assert assistant_service._edge_voice("en") == "en-US-AriaNeural"


def test_tts_falls_back_to_edge_for_gemini(monkeypatch):
    monkeypatch.setattr(
        assistant_service,
        "load_settings",
        lambda: Settings(demo_mode=False, llm_provider="gemini", gemini_api_key="key"),
    )
    monkeypatch.setattr(assistant_service, "_edge_tts", lambda text, language: b"mp3")
    result = assistant_service.synthesize_speech("**Привет!** Это тест.", "ru")
    assert result.data == b"mp3"
    assert result.source == "edge"


def test_tts_falls_back_to_edge_when_openai_fails(monkeypatch):
    monkeypatch.setattr(
        assistant_service,
        "load_settings",
        lambda: Settings(demo_mode=False, llm_provider="openai", openai_api_key="key"),
    )

    def fail(_text):
        raise RuntimeError("quota")

    monkeypatch.setattr(assistant_service, "_openai_tts", fail)
    monkeypatch.setattr(assistant_service, "_edge_tts", lambda text, language: b"mp3")
    result = assistant_service.synthesize_speech("Привет", "ru")
    assert result.source == "edge"


def test_stt_rejects_openrouter(monkeypatch):
    monkeypatch.setattr(
        assistant_service,
        "load_settings",
        lambda: Settings(demo_mode=False, llm_provider="openrouter", openrouter_api_key="key"),
    )
    with pytest.raises(AudioNotSupportedError):
        assistant_service.transcribe_audio(b"audio", "voice.wav", "audio/wav", "ru")


def test_stt_requires_openai_key(monkeypatch):
    monkeypatch.setattr(
        assistant_service,
        "load_settings",
        lambda: Settings(demo_mode=False, llm_provider="openai"),
    )
    with pytest.raises(ConfigError):
        assistant_service.transcribe_audio(b"audio", "voice.wav", "audio/wav", "ru")


def test_stt_demo_does_not_call_api(monkeypatch):
    monkeypatch.setattr(assistant_service, "load_settings", lambda: Settings(demo_mode=True))
    with pytest.raises(AudioNotSupportedError):
        assistant_service.transcribe_audio(b"audio", "voice.wav", "audio/wav", "ru")
