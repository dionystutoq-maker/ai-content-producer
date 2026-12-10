"""Content pack generation and hook regeneration."""

from __future__ import annotations

from core.demo_fixtures import demo_content_pack, demo_hooks
from core.llm.runner import run_structured
from core.options import PROMPT_LABELS, language_name
from core.prompt_loader import render_prompt
from core.schemas import BrandVoice, ContentPack, ContentRequest, Hook, HooksOnly


def _resolved_style(request: ContentRequest, voice: BrandVoice | None) -> str:
    if request.use_brand_voice and voice is not None:
        return voice.style_card
    return ""


def generate_pack(request: ContentRequest, voice: BrandVoice | None) -> ContentPack:
    style_card = _resolved_style(request, voice)
    language = language_name(request.content_language)
    system = render_prompt("system_base.md", content_language_name=language)
    user = render_prompt(
        "content_pack.md",
        idea=request.idea.strip(),
        platform=PROMPT_LABELS["platform"].get(request.platform, request.platform),
        goal=PROMPT_LABELS["goal"].get(request.goal, request.goal),
        audience=request.audience.strip() or "a broad audience interested in this topic",
        cta_type=PROMPT_LABELS["cta"].get(request.cta_type, request.cta_type),
        content_language_name=language,
        has_voice=bool(style_card),
        style_card=style_card,
    )
    return run_structured(
        schema=ContentPack,
        system=system,
        user=user,
        demo_payload=lambda: demo_content_pack(request),
        temperature=0.85,
        max_tokens=7000,
    )


def regenerate_hooks(
    request: ContentRequest,
    voice: BrandVoice | None,
    previous_hooks: list[Hook],
) -> HooksOnly:
    style_card = _resolved_style(request, voice)
    language = language_name(request.content_language)
    system = render_prompt("system_base.md", content_language_name=language)
    user = render_prompt(
        "hooks.md",
        idea=request.idea.strip(),
        platform=PROMPT_LABELS["platform"].get(request.platform, request.platform),
        audience=request.audience.strip() or "a broad audience interested in this topic",
        content_language_name=language,
        previous_hooks=[hook.text for hook in previous_hooks],
        has_voice=bool(style_card),
        style_card=style_card,
    )
    return run_structured(
        schema=HooksOnly,
        system=system,
        user=user,
        demo_payload=lambda: demo_hooks(request),
        temperature=0.9,
        max_tokens=1500,
    )
