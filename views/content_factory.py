import streamlit as st
from pydantic import ValidationError

from core.config import load_settings
from core.export import content_pack_md
from core.i18n import get_lang, t
from core.options import CONTENT_LANGUAGES, CTA_TYPES, GOALS, PLATFORMS
from core.schemas import ContentPack, ContentRequest
from core.services import content_service
from core.services.brand_voice_service import load_brand_voice
from core.services.history_service import save_entry
from core.utils.text import shorten
from ui.components import demo_banner, download_text, handle_generation_error, page_header, social_post_header


def _persist(pack: ContentPack, request: ContentRequest) -> None:
    st.session_state["cf_pack"] = pack.model_dump()
    st.session_state["cf_request"] = request.model_dump()
    settings = load_settings()
    meta = {
        "provider": "demo" if settings.demo_mode else settings.provider,
        "model": "demo" if settings.demo_mode else settings.model_id,
    }
    save_entry(
        kind="content",
        title=shorten(request.idea, 70),
        inputs=request.model_dump(),
        output=pack.model_dump(),
        meta=meta,
        markdown=content_pack_md(pack, request, request.content_language),
    )


def _render_result(pack: ContentPack, request: ContentRequest, voice) -> None:
    st.divider()
    st.subheader(t("cf.result_title"))
    st.info(f"**{t('cf.angle')}:** {pack.angle}")

    left, middle, right = st.columns(3)
    if left.button(t("cf.regenerate")):
        with st.spinner(t("cf.generating")):
            try:
                new_pack = content_service.generate_pack(request, voice)
            except Exception as exc:  # noqa: BLE001 - friendly UI error
                handle_generation_error(exc)
                return
        _persist(new_pack, request)
        st.rerun()

    if middle.button(t("cf.regenerate_hooks")):
        with st.spinner(t("cf.generating")):
            try:
                fresh = content_service.regenerate_hooks(request, voice, pack.hooks)
            except Exception as exc:  # noqa: BLE001 - friendly UI error
                handle_generation_error(exc)
                return
        pack.hooks = fresh.hooks
        _persist(pack, request)
        st.toast(t("cf.regenerated"))
        st.rerun()

    tabs = st.tabs([t("cf.tab_hooks"), t("cf.tab_reels"), t("cf.tab_post"), t("cf.tab_carousel")])

    with tabs[0]:
        for index, hook in enumerate(pack.hooks, start=1):
            with st.container(border=True):
                st.markdown(f"**{index}.**")
                st.code(hook.text, language=None)
                st.caption(f"{t('cf.mechanic')}: {hook.mechanic} · {t('cf.why')}: {hook.why_it_works}")

    with tabs[1]:
        st.markdown(f"**{pack.reels.title}**")
        duration_col, music_col = st.columns([1, 2])
        duration_col.metric(t("cf.duration"), t("cf.seconds", n=pack.reels.duration_sec))
        music_col.markdown(f"**{t('cf.music')}:** {pack.reels.music_mood}")
        for scene in pack.reels.scenes:
            with st.container(border=True):
                st.markdown(f"**{scene.time}**")
                visual_col, voice_col, text_col = st.columns(3)
                visual_col.markdown(f"**{t('cf.scene_visual')}**")
                visual_col.write(scene.visual)
                voice_col.markdown(f"**{t('cf.scene_voice')}**")
                voice_col.write(scene.voiceover)
                text_col.markdown(f"**{t('cf.scene_text')}**")
                text_col.write(scene.on_screen_text)
        st.markdown(f"**{t('cf.cta_label')}:** {pack.reels.cta}")

    with tabs[2]:
        social_post_header(t("cf.instagram"), "📸")
        st.code(pack.post.instagram, language=None)
        social_post_header(t("cf.telegram"), "✈️")
        st.code(pack.post.telegram, language=None)
        st.caption(f"{t('cf.hashtags')}: {' '.join(pack.post.hashtags)}")

    with tabs[3]:
        st.markdown(f"**{pack.carousel.title}**")
        for slide in pack.carousel.slides:
            with st.container(border=True):
                st.markdown(f"**{t('cf.slide', n=slide.number)} — {slide.title}**")
                st.write(slide.text)
                st.caption(f"{t('cf.slide_visual')}: {slide.visual}")

    download_text(
        t("cf.download"),
        content_pack_md(pack, request, request.content_language),
        "content_pack.md",
        key="cf_download",
    )
    if load_settings().demo_mode:
        st.caption(t("cf.demo_note"))
    right.caption(t("common.saved_history"))


page_header(t("cf.title"), t("cf.subtitle"), "🏭")
demo_banner()

loaded_voice = load_brand_voice()
voice = loaded_voice[0] if loaded_voice else None
if voice is None:
    st.caption(t("cf.no_voice"))

with st.form("content_factory_form"):
    idea = st.text_area(
        t("cf.idea"),
        value=st.query_params.get("idea", ""),
        height=160,
        placeholder=t("cf.idea_placeholder"),
    )
    audience = st.text_input(t("cf.audience"), placeholder=t("cf.audience_placeholder"))
    col1, col2, col3 = st.columns(3)
    platform = col1.selectbox(
        t("cf.platform"),
        options=PLATFORMS,
        format_func=lambda key: t(f"opt.platform.{key}"),
    )
    goal = col2.selectbox(
        t("cf.goal"),
        options=GOALS,
        format_func=lambda key: t(f"opt.goal.{key}"),
    )
    cta_type = col3.selectbox(
        t("cf.cta"),
        options=CTA_TYPES,
        format_func=lambda key: t(f"opt.cta.{key}"),
    )
    content_language = st.radio(
        t("common.language_of_content"),
        options=CONTENT_LANGUAGES,
        index=0 if get_lang() == "ru" else 1,
        format_func=lambda key: t(f"opt.lang.{key}"),
        horizontal=True,
    )
    use_voice = st.checkbox(
        t("cf.use_voice"),
        value=voice is not None,
        disabled=voice is None,
        help=None if voice is not None else t("cf.use_voice_help"),
    )
    submitted = st.form_submit_button(t("cf.generate"), type="primary")

if submitted:
    if len(idea.strip()) < 10:
        st.error(t("cf.need_idea"))
    else:
        request = ContentRequest(
            idea=idea.strip(),
            platform=platform,
            goal=goal,
            audience=audience.strip(),
            cta_type=cta_type,
            content_language=content_language,
            use_brand_voice=use_voice,
        )
        with st.spinner(t("cf.generating")):
            try:
                pack = content_service.generate_pack(request, voice)
            except Exception as exc:  # noqa: BLE001 - friendly UI error
                handle_generation_error(exc)
            else:
                _persist(pack, request)
                st.toast(t("common.saved_history"))

pack_state = st.session_state.get("cf_pack")
request_state = st.session_state.get("cf_request")
if pack_state and request_state:
    try:
        current_pack = ContentPack.model_validate(pack_state)
        current_request = ContentRequest.model_validate(request_state)
    except ValidationError:
        st.session_state.pop("cf_pack", None)
        st.session_state.pop("cf_request", None)
    else:
        _render_result(current_pack, current_request, voice)
