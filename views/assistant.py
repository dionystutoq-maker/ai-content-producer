from __future__ import annotations

import hashlib

import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import get_lang, t
from core.llm.base import ConfigError
from core.services import assistant_service
from core.services.assistant_service import (
    AudioNotSupportedError,
    AudioTranscriptionError,
    SpeechSynthesisError,
)
from core.utils.text import shorten
from ui.components import demo_banner, page_header

SUGGESTIONS = [
    ("hooks", "as.quick_hooks", "as.prompt_hooks"),
    ("plan", "as.quick_plan", "as.prompt_plan"),
    ("voice", "as.quick_voice", "as.prompt_voice"),
    ("nav", "as.quick_nav", "as.prompt_nav"),
    ("last", "as.quick_last", "as.prompt_last"),
]


def _messages() -> list[dict]:
    return st.session_state.setdefault("assistant_messages", [])


def _init_state() -> None:
    _messages()
    st.session_state.setdefault("assistant_tts", False)
    st.session_state.setdefault("assistant_audio_digest", "")
    st.session_state.setdefault("assistant_pending", False)


def _friendly_error(exc: Exception) -> str:
    if isinstance(exc, ConfigError):
        settings = load_settings()
        return t("err.no_key", provider=PROVIDER_LABELS.get(settings.provider, settings.provider))
    if isinstance(exc, AudioNotSupportedError):
        return t("as.stt_unavailable")
    if isinstance(exc, AudioTranscriptionError):
        return t("as.stt_failed", detail=str(exc)[:300])
    if isinstance(exc, SpeechSynthesisError):
        return t("as.tts_failed", detail=str(exc)[:300])
    return str(exc)[:300]


def _append(role: str, content: str, **extra) -> None:
    _messages().append({"role": role, "content": content, **extra})


def _context_strip() -> None:
    context = assistant_service.load_context()
    voice = context.get("voice")
    content = context.get("content")
    analysis = context.get("analysis")
    left, middle, right = st.columns(3)
    with left:
        st.caption(
            f"**{t('as.context_voice')}:** "
            f"{t('as.context_yes') if voice else t('as.context_no')}"
        )
    with middle:
        title = shorten(str((content or {}).get("title", "")), 34) if content else ""
        st.caption(
            f"**{t('as.context_content')}:** "
            f"{title or t('as.context_no')}"
        )
    with right:
        title = shorten(str((analysis or {}).get("title", "")), 34) if analysis else ""
        st.caption(
            f"**{t('as.context_analysis')}:** "
            f"{title or t('as.context_no')}"
        )


def _consume_pending_prompt() -> None:
    pending = st.session_state.pop("assistant_pending_prompt", None)
    if pending:
        _append("user", str(pending))
        st.session_state["assistant_pending"] = True


def _handle_audio(audio_value) -> None:
    if audio_value is None:
        return
    data = audio_value.getvalue()
    digest = hashlib.sha256(data).hexdigest()
    if digest == st.session_state.get("assistant_audio_digest"):
        return
    st.session_state["assistant_audio_digest"] = digest

    if load_settings().demo_mode:
        st.info(t("as.demo_voice"))
        return
    try:
        with st.spinner(t("as.transcribing")):
            text = assistant_service.transcribe_audio(
                data,
                audio_value.name,
                audio_value.type,
                get_lang(),
            )
    except Exception as exc:  # noqa: BLE001 - friendly UI error
        st.error(_friendly_error(exc))
        return
    if not text.strip():
        st.warning(t("as.stt_failed", detail=""))
        return
    _append("user", text.strip())
    st.session_state["assistant_pending"] = True


def _answer_pending() -> None:
    if not st.session_state.get("assistant_pending"):
        return
    st.session_state["assistant_pending"] = False

    messages = _messages()
    if not messages or messages[-1].get("role") != "user":
        return
    question = str(messages[-1].get("content", "")).strip()
    previous = messages[:-1]

    try:
        with st.spinner(t("as.thinking")):
            answer = assistant_service.answer_question(question, previous, get_lang())
    except Exception as exc:  # noqa: BLE001 - friendly UI error
        _append("assistant", t("as.error_reply"), error=_friendly_error(exc))
        st.session_state["assistant_autoplay"] = -1
        return

    message: dict = {"role": "assistant", "content": answer}
    autoplay = -1
    if st.session_state.get("assistant_tts"):
        try:
            with st.spinner(t("as.tts_generating")):
                speech = assistant_service.synthesize_speech(answer, get_lang())
        except Exception as exc:  # noqa: BLE001 - keep the text answer if TTS fails
            message["tts_error"] = _friendly_error(exc)
        else:
            message["audio"] = speech.data
            message["audio_mime"] = speech.mime
            message["audio_source"] = speech.source
            autoplay = len(messages)

    messages.append(message)
    st.session_state["assistant_autoplay"] = autoplay


def _render_messages() -> None:
    messages = _messages()
    autoplay_index = st.session_state.pop("assistant_autoplay", -1)
    for index, message in enumerate(messages):
        with st.chat_message(message.get("role", "assistant")):
            st.markdown(str(message.get("content", "")))
            if message.get("error"):
                st.caption(str(message["error"]))
            if message.get("tts_error"):
                st.caption(str(message["tts_error"]))
            if message.get("audio"):
                st.audio(
                    message["audio"],
                    format=message.get("audio_mime", "audio/mpeg"),
                    autoplay=index == autoplay_index,
                )
                source_key = (
                    "as.tts_source_openai"
                    if message.get("audio_source") == "openai"
                    else "as.tts_source_edge"
                )
                st.caption(t("as.tts_source", source=t(source_key)))


def _render_suggestions() -> None:
    if _messages():
        return
    st.markdown(f"**{t('as.empty_title')}**")
    st.caption(t("as.empty_text"))
    columns = st.columns(len(SUGGESTIONS))
    for column, (_, label_key, prompt_key) in zip(columns, SUGGESTIONS, strict=False):
        with column:
            if st.button(t(label_key), use_container_width=True, key=f"assistant_suggest_{label_key}"):
                _append("user", t(prompt_key))
                st.session_state["assistant_pending"] = True
                st.rerun()


def _clear_chat() -> None:
    if st.button(t("as.clear")):
        st.session_state["assistant_messages"] = []
        st.session_state["assistant_pending"] = False
        st.session_state["assistant_autoplay"] = -1
        st.toast(t("as.cleared"))
        st.rerun()


page_header(t("as.title"), t("as.subtitle"), "🤖")
demo_banner()
_init_state()

with st.container(border=True):
    st.markdown(f"**{t('as.context_title')}**")
    _context_strip()
    audio_col, toggle_col, clear_col = st.columns([2, 1, 1])
    with audio_col:
        audio_value = st.audio_input(t("as.record"), help=t("as.record_help"), key="assistant_audio")
    with toggle_col:
        st.toggle(t("as.tts"), key="assistant_tts", help=t("as.tts_help"))
    with clear_col:
        _clear_chat()

_consume_pending_prompt()
_handle_audio(audio_value)
_answer_pending()
_render_messages()
_render_suggestions()

prompt = st.chat_input(t("as.chat_placeholder"), key="assistant_chat_input")
if prompt:
    _append("user", prompt.strip())
    st.session_state["assistant_pending"] = True
    st.rerun()
