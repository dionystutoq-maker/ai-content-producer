"""Deterministic metric math. The LLM never does arithmetic here."""

from __future__ import annotations

from core.schemas import Metrics


def compute_metrics(
    views: int,
    likes: int,
    comments: int,
    saves: int,
    shares: int,
) -> Metrics:
    views = max(0, int(views or 0))
    likes = max(0, int(likes or 0))
    comments = max(0, int(comments or 0))
    saves = max(0, int(saves or 0))
    shares = max(0, int(shares or 0))

    engagement = None
    save_rate = None
    share_rate = None
    if views > 0:
        engagement = round((likes + comments + saves + shares) / views * 100, 2)
        save_rate = round(saves / views * 100, 2)
        share_rate = round(shares / views * 100, 2)

    return Metrics(
        views=views,
        likes=likes,
        comments=comments,
        saves=saves,
        shares=shares,
        engagement_rate=engagement,
        save_rate=save_rate,
        share_rate=share_rate,
    )


def format_pct(value: float | None) -> str:
    if value is None:
        return "—"
    return f"{value:.2f}%"
