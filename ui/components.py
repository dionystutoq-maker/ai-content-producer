"""Reusable Streamlit UI helpers."""

from __future__ import annotations

import json

import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import t
from core.llm.base import ConfigError


def page_header(title: str, subtitle: str, icon: str | None = None) -> None:
    st.title(f"{icon} {title}" if icon else title)
    st.caption(subtitle)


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
