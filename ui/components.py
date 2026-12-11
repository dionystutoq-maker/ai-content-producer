"""Reusable Streamlit UI helpers."""

from __future__ import annotations

import html
import json

import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import t
from core.llm.base import ConfigError


def page_header(title: str, subtitle: str, icon: str | None = None) -> None:
    st.title(f"{icon} {title}" if icon else title)
    st.caption(subtitle)


def social_post_header(title: str, icon: str = "→") -> None:
    """Compact Telegram/Instagram-style label above a copyable post block."""
    st.markdown(
        f'<div class="social-post-header"><span class="social-post-icon">{icon}</span>'
        f"{html.escape(title)}</div>",
        unsafe_allow_html=True,
    )


def demo_banner() -> None:
    if load_settings().demo_mode:
        st.info(t("common.demo_note"))


def download_text(label: str, content: str, filename: str, key: str) -> None:
    st.download_button(
        label,
        data=content.encode("utf-8"),
        file_name=filename,
        mime="text/markdown",
        key=key,
    )


def download_json(label: str, data: dict, filename: str, key: str) -> None:
    st.download_button(
        label,
        data=json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"),
        file_name=filename,
        mime="application/json",
        key=key,
    )


def handle_generation_error(exc: Exception) -> None:
    settings = load_settings()
    if isinstance(exc, ConfigError):
        provider = PROVIDER_LABELS.get(settings.provider, settings.provider)
        st.error(t("err.no_key", provider=provider))
        return
    st.error(t("err.generic"))
    detail = str(exc).strip()
    if detail:
        st.caption(detail[:600])


def tag_line(items: list[str]) -> None:
    if items:
        st.markdown(" · ".join(f"`{item}`" for item in items))
