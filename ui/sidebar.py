"""Sidebar with language switch, status and compact quick controls."""

from __future__ import annotations

import html

import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import get_lang, set_lang, t
from core.services.brand_voice_service import load_brand_voice
from ui.settings_controls import render_settings_form


def _status_badge(settings) -> str:
    if settings.demo_mode:
        return f'<span class="studio-status">{html.escape(t("sidebar.demo"))}</span>'
    if settings.api_key:
        provider = PROVIDER_LABELS.get(settings.provider, settings.provider)
        return f'<span class="studio-status is-live">{html.escape(provider)} · {html.escape(settings.model_id)}</span>'
    return f'<span class="studio-status">{html.escape(t("set.inactive"))}</span>'


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown(
            '<div class="studio-brand">'
            '<span class="studio-brand__mark">AI</span>'
            f'<span class="studio-brand__name">{html.escape(t("app.name"))}</span>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.caption(t("app.tagline"))

        st.markdown(f'<div class="studio-meta">{_status_badge(load_settings())}</div>', unsafe_allow_html=True)

        st.divider()
        current = get_lang()
        choice = st.radio(
            t("sidebar.language"),
            options=["ru", "en"],
            index=0 if current == "ru" else 1,
            format_func=lambda code: "Русский" if code == "ru" else "English",
            horizontal=True,
            key="lang_radio",
        )
        if choice != current:
            set_lang(choice)
            st.rerun()

        st.caption(f"{t('sidebar.voice')}: {t('sidebar.voice_saved') if load_brand_voice() else t('sidebar.voice_missing')}")

        with st.expander(t("sidebar.quick_title")):
            quick_prompts = [
                ("hooks", "as.quick_hooks", "as.prompt_hooks"),
                ("plan", "as.quick_plan", "as.prompt_plan"),
                ("nav", "as.quick_nav", "as.prompt_nav"),
            ]
            for key, label_key, prompt_key in quick_prompts:
                if st.button(t(label_key), key=f"sidebar_quick_{key}", use_container_width=True):
                    st.session_state["assistant_pending_prompt"] = t(prompt_key)
                    st.switch_page("views/assistant.py")

        st.page_link("views/assistant.py", label=t("nav.assistant"), icon="🤖")

        st.divider()
        with st.expander(t("sidebar.settings")):
            st.caption(t("set.subtitle"))
            render_settings_form("sidebar")
            st.page_link("views/settings.py", label=t("nav.settings"), icon="⚙️")

        st.caption("v0.3.0 · local")
