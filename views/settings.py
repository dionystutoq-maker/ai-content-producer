import streamlit as st

from core.config import (
    API_KEY_FIELDS,
    DEFAULT_MODELS,
    PROVIDER_LABELS,
    load_settings,
    mask_key,
    save_env,
)
from core.i18n import t
from core.llm.factory import build_provider, clear_provider_cache
from core.storage.paths import ENV_PATH
from ui.components import page_header


def _key_for(settings, provider: str) -> str:
    return {
        "openai": settings.openai_api_key,
        "openrouter": settings.openrouter_api_key,
        "gemini": settings.gemini_api_key,
    }.get(provider, "")


page_header(t("set.title"), t("set.subtitle"), "⚙️")
settings = load_settings()

with st.container(border=True):
    st.markdown(f"**{t('set.status')}**")
    if settings.demo_mode:
        st.info(t("set.demo_active"))
    elif settings.api_key:
        st.success(
            t(
                "set.live_active",
                provider=PROVIDER_LABELS.get(settings.provider, settings.provider),
                model=settings.model_id,
            )
        )
    else:
        st.warning(t("set.inactive"))

if "settings_provider" not in st.session_state:
    st.session_state["settings_provider"] = settings.provider
provider = st.selectbox(
    t("set.provider"),
    options=["openai", "openrouter", "gemini"],
    format_func=lambda name: t(f"provider.{name}"),
    key="settings_provider",
)
saved_key = _key_for(settings, provider)
st.caption(t("set.key_saved", masked=mask_key(saved_key)) if saved_key else t("set.key_missing"))

with st.form("settings_form"):
    demo_mode = st.toggle(t("set.demo"), value=settings.demo_mode, help=t("set.demo_help"))
    api_key = st.text_input(
        t("set.key"),
        type="password",
        value="",
        placeholder=t("set.key_placeholder"),
        help=t("set.key_kept"),
    )
    model = st.text_input(
        t("set.model"),
        value=settings.default_model,
        placeholder=DEFAULT_MODELS[provider],
        help=t("set.model_help"),
    )
    temperature = st.slider(
        t("set.temperature"),
        min_value=0.0,
        max_value=1.0,
        value=max(0.0, min(1.0, float(settings.temperature))),
        step=0.05,
        help=t("set.temperature_help"),
    )

    button_col1, button_col2 = st.columns(2)
    save_clicked = button_col1.form_submit_button(t("set.save"), type="primary")
    test_clicked = button_col2.form_submit_button(t("set.test"))

    active_key = api_key.strip() or saved_key
    provider_label = PROVIDER_LABELS.get(provider, provider)

    if test_clicked:
        if demo_mode:
            st.success(t("set.test_ok"))
        elif not active_key:
            st.error(t("err.no_key", provider=provider_label))
        else:
            with st.spinner(t("set.testing")):
                probe = build_provider(provider, active_key, model.strip() or DEFAULT_MODELS[provider])
                ok, detail = probe.test_connection()
            if ok:
                st.success(t("set.test_ok"))
            else:
                st.error(t("set.test_fail", detail=detail))

    if save_clicked:
        if not demo_mode and not active_key:
            st.error(t("err.no_key", provider=provider_label))
        else:
            values = {
                "DEMO_MODE": "true" if demo_mode else "false",
                "LLM_PROVIDER": provider,
                "DEFAULT_MODEL": model.strip(),
                "TEMPERATURE": f"{temperature:.2f}",
            }
            if api_key.strip():
                values[API_KEY_FIELDS[provider]] = api_key.strip()
            save_env(values)
            clear_provider_cache()
            st.toast(t("set.saved"))
            st.rerun()

st.divider()
st.caption(f"{t('set.env_path')}:")
st.code(str(ENV_PATH), language=None)
st.caption(t("set.security"))
st.caption(t("set.provider_keys_hint"))
