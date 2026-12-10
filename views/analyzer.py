import streamlit as st
from pydantic import ValidationError

from core.config import load_settings
from core.export import analysis_md
from core.i18n import get_lang, t
from core.options import AUTHOR_TYPES, PLATFORMS
from core.schemas import AnalysisRequest, PostAnalysis
from core.services.analysis_service import analyze_post
from core.services.history_service import save_entry
from core.utils.metrics import compute_metrics, format_pct
from core.utils.text import shorten
from ui.components import demo_banner, download_text, handle_generation_error, page_header


def _render_result(analysis: PostAnalysis, request: AnalysisRequest) -> None:
    st.divider()
    st.subheader(t("an.result_title"))
    metrics = request.metrics
    st.caption(
        f"{t('an.er')}: {format_pct(metrics.engagement_rate)} · "
        f"{t('an.save_rate')}: {format_pct(metrics.save_rate)} · "
        f"{t('an.share_rate')}: {format_pct(metrics.share_rate)}"
    )

    with st.container(border=True):
        st.markdown(f"**{t('an.verdict')}**")
        st.write(analysis.verdict)

    st.markdown(f"### {t('an.why')}")
    for reason in analysis.why_it_worked:
        st.markdown(f"- {reason}")

    st.markdown(f"### {t('an.triggers')}")
    for trigger in analysis.triggers:
        with st.container(border=True):
            name_col, strength_col = st.columns([4, 1])
            name_col.markdown(f"**{trigger.name}**")
            strength_col.caption(f"{t('an.strength')} {trigger.strength}/5")
            st.markdown(f"> {trigger.evidence}")

    left, right = st.columns(2)
    with left:
        st.markdown(f"### {t('an.metrics_reading')}")
        st.write(analysis.metrics_reading)
    with right:
        st.markdown(f"### {t('an.structure')}")
        st.write(analysis.structure_breakdown)

    st.markdown(f"### {t('an.ideas')}")
    for idea in analysis.adaptation_ideas:
        with st.container(border=True):
            st.markdown(f"**{idea.title}**")
            st.code(idea.hook, language=None)
            st.caption(f"{t('an.idea_format')}: {idea.format}")
            st.write(idea.why)

    st.markdown(f"### {t('an.avoid')}")
    for item in analysis.avoid:
        st.markdown(f"- {item}")

    download_text(
        t("an.download"),
        analysis_md(analysis, request, request.content_language),
        "post_analysis.md",
        key="an_download",
    )
    if load_settings().demo_mode:
        st.caption(t("an.demo_note"))


page_header(t("an.title"), t("an.subtitle"), "🔍")
demo_banner()

post_text = st.text_area(t("an.post"), height=240, placeholder=t("an.post_placeholder"))
col1, col2 = st.columns([2, 1])
platform = col1.selectbox(
    t("an.platform"),
    options=PLATFORMS,
    format_func=lambda key: t(f"opt.platform.{key}"),
)
author_type = col2.radio(
    t("an.author"),
    options=AUTHOR_TYPES,
    format_func=lambda key: t(f"opt.author.{key}"),
    horizontal=True,
)

st.subheader(t("an.metrics"))
metric_cols = st.columns(5)
views = metric_cols[0].number_input(t("an.views"), min_value=0, value=0, step=100)
likes = metric_cols[1].number_input(t("an.likes"), min_value=0, value=0, step=10)
comments = metric_cols[2].number_input(t("an.comments"), min_value=0, value=0, step=1)
saves = metric_cols[3].number_input(t("an.saves"), min_value=0, value=0, step=10)
shares = metric_cols[4].number_input(t("an.shares"), min_value=0, value=0, step=10)

metrics = compute_metrics(views, likes, comments, saves, shares)
rate_cols = st.columns(3)
rate_cols[0].metric(t("an.er"), format_pct(metrics.engagement_rate))
rate_cols[1].metric(t("an.save_rate"), format_pct(metrics.save_rate))
rate_cols[2].metric(t("an.share_rate"), format_pct(metrics.share_rate))
st.caption(t("an.metrics_hint"))

if st.button(t("an.analyze"), type="primary"):
    if len(post_text.strip()) < 50:
        st.error(t("an.need_post"))
    else:
        request = AnalysisRequest(
            post_text=post_text.strip(),
            platform=platform,
            author_type=author_type,
            content_language=get_lang(),
            metrics=metrics,
        )
        with st.spinner(t("an.analyzing")):
            try:
                analysis = analyze_post(request)
            except Exception as exc:  # noqa: BLE001 - friendly UI error
                handle_generation_error(exc)
            else:
                st.session_state["an_result"] = analysis.model_dump()
                st.session_state["an_request"] = request.model_dump()
                settings = load_settings()
                save_entry(
                    kind="analysis",
                    title=shorten(post_text, 70),
                    inputs=request.model_dump(),
                    output=analysis.model_dump(),
                    meta={
                        "provider": "demo" if settings.demo_mode else settings.provider,
                        "model": "demo" if settings.demo_mode else settings.model_id,
                    },
                    markdown=analysis_md(analysis, request, request.content_language),
                )
                st.toast(t("an.history_saved"))

result_state = st.session_state.get("an_result")
request_state = st.session_state.get("an_request")
if result_state and request_state:
    try:
        current_analysis = PostAnalysis.model_validate(result_state)
        current_request = AnalysisRequest.model_validate(request_state)
    except ValidationError:
        st.session_state.pop("an_result", None)
        st.session_state.pop("an_request", None)
    else:
        _render_result(current_analysis, current_request)
