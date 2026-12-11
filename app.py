import streamlit as st

st.set_page_config(
    page_title="AI Content & Reels Producer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

from core.i18n import init_lang, t  # noqa: E402
from ui.sidebar import render_sidebar  # noqa: E402
from ui.styles import inject_global_styles  # noqa: E402

init_lang()
inject_global_styles()

pages = [
    st.Page("views/home.py", title=t("nav.home"), icon="🏠", default=True),
    st.Page("views/brand_voice.py", title=t("nav.brand_voice"), icon="🗣️"),
    st.Page("views/content_factory.py", title=t("nav.content_factory"), icon="🏭"),
    st.Page("views/analyzer.py", title=t("nav.analyzer"), icon="🔍"),
    st.Page("views/assistant.py", title=t("nav.assistant"), icon="🤖"),
    st.Page("views/settings.py", title=t("nav.settings"), icon="⚙️"),
]

navigation = st.navigation(pages)
render_sidebar()
navigation.run()
