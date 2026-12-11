import streamlit as st

from core.i18n import t
from core.services.history_service import list_recent
from ui.components import demo_banner, page_header

page_header(t("home.title"), t("home.subtitle"), "🎬")
demo_banner()

cards = [
    ("🗣️", t("home.card_voice_title"), t("home.card_voice_text"), "views/brand_voice.py"),
    ("🏭", t("home.card_factory_title"), t("home.card_factory_text"), "views/content_factory.py"),
    ("🔍", t("home.card_analyzer_title"), t("home.card_analyzer_text"), "views/analyzer.py"),
    ("🤖", t("home.card_assistant_title"), t("home.card_assistant_text"), "views/assistant.py"),
    ("⚙️", t("home.card_settings_title"), t("home.card_settings_text"), "views/settings.py"),
]

for start in range(0, len(cards), 2):
    columns = st.columns(2)
    for column, (icon, title, text, path) in zip(columns, cards[start : start + 2], strict=False):
        with column:
            with st.container(border=True):
                st.subheader(f"{icon} {title}")
                st.write(text)
                st.page_link(path, label=f"{t('common.open')} →")

st.divider()
st.subheader(t("home.recent_title"))
entries = list_recent(6)
if not entries:
    st.caption(t("home.recent_empty"))
else:
    kind_labels = {
        "content": t("home.kind.content"),
        "analysis": t("home.kind.analysis"),
        "brand_voice": t("home.kind.brand_voice"),
    }
    for entry in entries:
        meta = entry.get("meta") or {}
        created = str(entry.get("created_at", "")).replace("T", " ")[:16]
        with st.container(border=True):
            left, right = st.columns([3, 1])
            left.markdown(f"**{entry.get('title', '—')}**")
            left.caption(f"{kind_labels.get(entry.get('kind'), entry.get('kind'))} · {created}")
            right.caption(f"{meta.get('provider', '—')} / {meta.get('model', '—')}")

st.divider()
st.subheader(t("home.how_title"))
st.markdown(f"1. {t('home.step1')}\n2. {t('home.step2')}\n3. {t('home.step3')}")
