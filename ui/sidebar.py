"""Sidebar with language switch and connection status."""

from __future__ import annotations

import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import get_lang, set_lang, t
from core.services.brand_voice_service import load_brand_voice


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown(f"### 🎬 {t('app.name')}")
        st.caption(t("app.tagline"))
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

        st.divider()
        settings = load_settings()
        st.caption(t("sidebar.status"))
        if settings.demo_mode:
            st.info(t("sidebar.demo"))
        elif settings.api_key:
            provider = PROVIDER_LABELS.get(settings.provider, settings.provider)
            st.success(f"{provider} · {settings.model_id}")
        else:
            st.warning(t("set.inactive"))

        st.caption(f"{t('sidebar.voice')}: {t('sidebar.voice_saved') if load_brand_voice() else t('sidebar.voice_missing')}")
        st.divider()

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
        st.page_link("views/settings.py", label=t("sidebar.settings"), icon="⚙️")
        st.caption("v0.2.0 · local")
