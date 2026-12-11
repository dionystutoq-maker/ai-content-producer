"""AI producer and in-app guide: context, chat, speech-to-text and text-to-speech."""

from __future__ import annotations

import asyncio
import mimetypes
from dataclasses import dataclass
from typing import Any

import edge_tts
from google import genai
from google.genai import types
from openai import OpenAI

from core.config import load_settings
from core.demo_assistant import demo_assistant_reply
from core.llm.base import ConfigError, LLMError
from core.llm.factory import get_provider
from core.options import language_name
from core.prompt_loader import render_prompt
from core.services.brand_voice_service import load_brand_voice
from core.services.history_service import latest_entry
from core.utils.text import speech_text

HISTORY_LIMIT = 12
HISTORY_CHARS = 7000


class AudioNotSupportedError(LLMError):
    """The selected provider cannot transcribe audio."""


class AudioTranscriptionError(LLMError):
    """Speech recognition failed."""


class SpeechSynthesisError(LLMError):
    """Text-to-speech failed."""


@dataclass(frozen=True)
class SpeechResult:
    data: bytes
    mime: str
    source: str


def load_context() -> dict[str, Any]:
    """Load the personal context the assistant is allowed to use."""
    loaded_voice = load_brand_voice()
    return {
        "voice": loaded_voice[0].model_dump() if loaded_voice else None,
        "voice_meta": loaded_voice[1] if loaded_voice else {},
        "content": latest_entry("content"),
        "analysis": latest_entry("analysis"),
    }


def _format_voice(context: dict[str, Any]) -> str:
    voice = context.get("voice")
    if not voice:
        return "No brand voice profile is saved yet. Recommend building one before writing content."
    meta = context.get("voice_meta") or {}
    return (
        f"Tone: {', '.join(voice.get('tone_keywords', []))}\n"
        f"Tone description: {voice.get('tone_description', '')}\n"
        f"Syntax: {voice.get('syntax', '')}\n"
        f"Lexicon: {', '.join(voice.get('lexicon', []))}\n"
        f"Avoid: {', '.join(voice.get('avoid', []))}\n"
        f"Hook patterns: {' | '.join(voice.get('hook_patterns', []))}\n"
        f"CTA style: {voice.get('cta_style', '')}\n"
        f"Last updated: {meta.get('updated_at', 'unknown')}\n"
        f"Style card:\n{voice.get('style_card', '')}"
    )[:3000]


def _format_content(context: dict[str, Any]) -> str:
    entry = context.get("content")
    if not entry:
        return "No content pack has been generated yet."
    output = entry.get("output") or {}
    hooks = output.get("hooks") or []
    reels = output.get("reels") or {}
    post = output.get("post") or {}
    carousel = output.get("carousel") or {}
    scenes = reels.get("scenes") or []
    slides = carousel.get("slides") or []
    parts = [
        f"Created: {entry.get('created_at', 'unknown')}",
        f"Topic: {entry.get('title', '')}",
        f"Angle: {output.get('angle', '')}",
        "Hooks:\n" + "\n".join(f"- {hook.get('text', '')}" for hook in hooks),
        f"Reels: {reels.get('title', '')} ({reels.get('duration_sec', '?')} sec)",
        "Scenes:\n"
        + "\n".join(
            f"- {scene.get('time', '')}: {scene.get('visual', '')} | VO: {scene.get('voiceover', '')}"
            for scene in scenes
        ),
        f"Instagram post:\n{post.get('instagram', '')}",
        f"Telegram post:\n{post.get('telegram', '')}",
        "Carousel:\n"
        + "\n".join(
            f"- {slide.get('number', '')}. {slide.get('title', '')}: {slide.get('text', '')}"
            for slide in slides
        ),
    ]
    return "\n\n".join(part for part in parts if part.strip())[:5000]


def _format_analysis(context: dict[str, Any]) -> str:
    entry = context.get("analysis")
    if not entry:
        return "No post analysis has been saved yet."
    output = entry.get("output") or {}
    triggers = output.get("triggers") or []
    ideas = output.get("adaptation_ideas") or []
    parts = [
        f"Created: {entry.get('created_at', 'unknown')}",
        f"Post: {entry.get('title', '')}",
        f"Verdict: {output.get('verdict', '')}",
        "Why it worked:\n" + "\n".join(f"- {item}" for item in output.get("why_it_worked", [])),
        "Triggers:\n"
        + "\n".join(
            f"- {trigger.get('name', '')} ({trigger.get('strength', '?')}/5): {trigger.get('evidence', '')}"
            for trigger in triggers
        ),
        f"Metrics reading: {output.get('metrics_reading', '')}",
        f"Structure: {output.get('structure_breakdown', '')}",
        "Adaptation ideas:\n"
        + "\n".join(
            f"- {idea.get('title', '')} [{idea.get('format', '')}]: {idea.get('hook', '')}"
            for idea in ideas
        ),
    ]
    return "\n\n".join(part for part in parts if part.strip())[:4000]


def _history_text(history: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for message in history[-HISTORY_LIMIT:]:
        role = "User" if message.get("role") == "user" else "Assistant"
        content = str(message.get("content", "")).strip()
        if content:
            lines.append(f"{role}: {content}")
    text = "\n\n".join(lines)
    return text[:HISTORY_CHARS] or "(no previous messages)"


def answer_question(question: str, history: list[dict[str, Any]], language: str) -> str:
    """Answer as a marketing producer and an in-app guide, using saved context."""
    cleaned = (question or "").strip()
    if not cleaned:
        raise LLMError("The question is empty.")
    context = load_context()
    settings = load_settings()
    if settings.demo_mode:
        return demo_assistant_reply(cleaned, language, context)

    system = render_prompt(
        "assistant_system.md",
        language_name=language_name(language),
        app_language=language,
        voice_context=_format_voice(context),
        content_context=_format_content(context),
        analysis_context=_format_analysis(context),
    )
    user = render_prompt(
        "assistant_user.md",
        history=_history_text(history),
        question=cleaned,
    )
    provider = get_provider(settings)
    answer = provider.complete(
        system=system,
        user=user,
        json_mode=False,
        temperature=0.55,
        max_tokens=1800,
    ).strip()
    if not answer:
        raise LLMError("The assistant returned an empty answer.")
    return answer


def _audio_mime(filename: str, mime: str) -> str:
    return mime or mimetypes.guess_type(filename)[0] or "audio/wav"


def _transcribe_openai(data: bytes, filename: str, mime: str, language: str) -> str:
    settings = load_settings()
    if not settings.openai_api_key:
        raise ConfigError("No OpenAI API key for Whisper.")
    client = OpenAI(api_key=settings.openai_api_key, timeout=120.0, max_retries=0)
    response = client.audio.transcriptions.create(
        model="whisper-1",
        file=(filename, data, mime),
        language=language if language in ("ru", "en") else None,
        response_format="text",
    )
    text = response if isinstance(response, str) else getattr(response, "text", "")
    return str(text or "").strip()


def _transcribe_gemini(data: bytes, mime: str, language: str) -> str:
    settings = load_settings()
    if not settings.gemini_api_key:
        raise ConfigError("No Gemini API key for audio transcription.")
    client = genai.Client(api_key=settings.gemini_api_key)
    part = types.Part.from_bytes(data=data, mime_type=mime)
    prompt = (
        "Transcribe the user's speech verbatim in the language they speak "
        f"({language_name(language)}). Return only the transcript, without commentary, "
        "speaker labels or quotation marks. If the audio is empty, return an empty string."
    )
    try:
        response = client.models.generate_content(
            model=settings.model_id,
            contents=[prompt, part],
        )
    except Exception as exc:  # noqa: BLE001 - converted into a friendly error
        raise AudioTranscriptionError(f"Gemini transcription failed: {str(exc)[:300]}") from exc
    text = (response.text or "").strip()
    if text.lower().startswith("transcript:"):
        text = text.split(":", 1)[1].strip()
    return text.strip('"').strip()


def transcribe_audio(data: bytes, filename: str, mime: str, language: str) -> str:
    """Transcribe a recorded question with Whisper or multimodal Gemini."""
    if not data:
        raise AudioTranscriptionError("The recording is empty.")
    settings = load_settings()
    if settings.demo_mode:
        raise AudioNotSupportedError("Demo mode does not call speech recognition APIs.")
    safe_mime = _audio_mime(filename or "voice.wav", mime)
    safe_name = filename or "voice.wav"
    try:
        if settings.provider == "openai":
            text = _transcribe_openai(data, safe_name, safe_mime, language)
        elif settings.provider == "gemini":
            text = _transcribe_gemini(data, safe_mime, language)
        else:
            raise AudioNotSupportedError(
                "Voice input is available with OpenAI Whisper or Gemini. "
                "Switch the provider or type your question."
            )
    except AudioNotSupportedError:
        raise
    except ConfigError:
        raise
    except AudioTranscriptionError:
        raise
    except Exception as exc:  # noqa: BLE001 - converted into a friendly error
        raise AudioTranscriptionError(f"Speech recognition failed: {str(exc)[:300]}") from exc
    if not text:
        raise AudioTranscriptionError("No speech was recognized in the recording.")
    return text


def _openai_tts(text: str) -> bytes:
    settings = load_settings()
    if not settings.openai_api_key:
        raise ConfigError("No OpenAI API key for TTS.")
    client = OpenAI(api_key=settings.openai_api_key, timeout=120.0, max_retries=0)
    response = client.audio.speech.create(
        model="tts-1",
        voice="nova",
        input=text,
        response_format="mp3",
    )
    return bytes(response.content)


def _edge_voice(language: str) -> str:
    return "ru-RU-SvetlanaNeural" if language == "ru" else "en-US-AriaNeural"


def _edge_tts(text: str, language: str) -> bytes:
    async def collect() -> bytes:
        communicate = edge_tts.Communicate(text, _edge_voice(language))
        buffer = bytearray()
        async for chunk in communicate.stream():
            if chunk.get("type") == "audio":
                buffer.extend(chunk.get("data", b""))
        return bytes(buffer)

    return asyncio.run(collect())


def synthesize_speech(text: str, language: str) -> SpeechResult:
    """Create MP3 audio with OpenAI TTS, falling back to edge-tts."""
    cleaned = speech_text(text)
    if not cleaned:
        raise SpeechSynthesisError("There is no text to synthesize.")
    settings = load_settings()
    if settings.provider == "openai" and settings.openai_api_key:
        try:
            return SpeechResult(_openai_tts(cleaned), "audio/mpeg", "openai")
        except Exception:  # noqa: BLE001 - fall back to the free engine
            pass
    try:
        audio = _edge_tts(cleaned, language)
    except Exception as exc:  # noqa: BLE001 - converted into a friendly error
        raise SpeechSynthesisError(f"Text-to-speech failed: {str(exc)[:300]}") from exc
    if not audio:
        raise SpeechSynthesisError("The speech engine returned empty audio.")
    return SpeechResult(audio, "audio/mpeg", "edge")
