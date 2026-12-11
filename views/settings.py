import streamlit as st

from core.config import PROVIDER_LABELS, load_settings
from core.i18n import t
from core.storage.paths import ENV_PATH
from ui.components import page_header
from ui.settings_controls import render_settings_form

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

with st.container(border=True):
    render_settings_form("settings")

st.divider()
st.caption(f"{t('set.env_path')}:")
st.code(str(ENV_PATH), language=None)
st.caption(t("set.security"))
st.caption(t("set.provider_keys_hint"))
