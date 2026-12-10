"""Canonical option keys shared by the UI and the prompt layer."""

from __future__ import annotations

PLATFORMS = ["instagram", "telegram", "tiktok", "youtube_shorts"]
GOALS = ["reach", "saves", "sales", "authority"]
CTA_TYPES = ["soft", "direct", "question", "link_in_bio"]
CONTENT_LANGUAGES = ["ru", "en"]
AUTHOR_TYPES = ["mine", "competitor"]

PROMPT_LABELS: dict[str, dict[str, str]] = {
    "platform": {
        "instagram": "Instagram (Reels + feed)",
        "telegram": "Telegram",
        "tiktok": "TikTok",
        "youtube_shorts": "YouTube Shorts",
    },
    "goal": {
        "reach": "maximum reach and new audience",
        "saves": "saves, shares and repeat views",
        "sales": "conversion and sales",
        "authority": "expert authority and trust",
    },
    "cta": {
        "soft": "a soft invitation without pressure",
        "direct": "a direct call to action",
        "question": "a question that invites comments",
        "link_in_bio": "a link-in-bio / direct message call to action",
    },
    "language": {
        "ru": "Russian",
        "en": "English",
    },
    "author": {
        "mine": "the author's own post",
        "competitor": "a competitor's post",
    },
}


def language_name(code: str) -> str:
    return PROMPT_LABELS["language"].get(code, "Russian")
