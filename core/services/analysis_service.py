"""Post and competitor analysis."""

from __future__ import annotations

from core.demo_fixtures import demo_analysis
from core.llm.runner import run_structured
from core.options import PROMPT_LABELS, language_name
from core.prompt_loader import render_prompt
from core.schemas import AnalysisRequest, PostAnalysis
from core.utils.metrics import format_pct


def analyze_post(request: AnalysisRequest) -> PostAnalysis:
    metrics = request.metrics
    language = language_name(request.content_language)
    system = render_prompt("system_base.md", content_language_name=language)
    user = render_prompt(
        "post_analysis.md",
        author=PROMPT_LABELS["author"].get(request.author_type, request.author_type),
        platform=PROMPT_LABELS["platform"].get(request.platform, request.platform),
        post_text=request.post_text.strip(),
        views=metrics.views,
        likes=metrics.likes,
        comments=metrics.comments,
        saves=metrics.saves,
        shares=metrics.shares,
        engagement_rate=format_pct(metrics.engagement_rate),
        save_rate=format_pct(metrics.save_rate),
        share_rate=format_pct(metrics.share_rate),
        language_name=language,
    )
    return run_structured(
        schema=PostAnalysis,
        system=system,
        user=user,
        demo_payload=lambda: demo_analysis(request),
        temperature=0.5,
        max_tokens=4000,
    )
