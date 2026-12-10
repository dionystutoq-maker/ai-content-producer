"""Markdown exports used by download buttons and the history folder."""

from __future__ import annotations

from typing import Any

from core.schemas import AnalysisRequest, BrandVoice, ContentPack, ContentRequest, PostAnalysis
from core.utils.metrics import format_pct

LABELS: dict[str, dict[str, str]] = {
    "ru": {
        "profile": "Профиль бренда",
        "updated": "Обновлён",
        "posts": "Постов в основе",
        "source": "Источник",
        "tone": "Тон",
        "keywords": "Ключевые слова",
        "syntax": "Синтаксис и ритм",
        "lexicon": "Лексика",
        "avoid": "Чего избегать",
        "humor": "Юмор",
        "emoji": "Эмодзи",
        "hooks": "Типовые зацепки",
        "cta": "Призыв к действию",
        "structure": "Структура",
        "exemplars": "Фрагменты-образцы",
        "writer": "Инструкция для копирайтера",
        "pack": "Контент-пак",
        "pack_hooks": "Хуки",
        "idea": "Идея",
        "angle": "Угол подачи",
        "mechanic": "Механика",
        "why": "Почему работает",
        "reels": "Сценарий Reels",
        "duration": "Длительность",
        "seconds": "сек",
        "music": "Музыка",
        "visual": "Визуал",
        "voiceover": "Озвучка",
        "on_screen": "Текст на экране",
        "instagram": "Пост для Instagram",
        "telegram": "Пост для Telegram",
        "hashtags": "Хэштеги",
        "carousel": "Карусель",
        "slide": "Слайд",
        "analysis": "Разбор поста",
        "platform": "Платформа",
        "author": "Автор",
        "verdict": "Вердикт",
        "why_worked": "Почему сработало",
        "triggers": "Психологические триггеры",
        "strength": "Сила",
        "numbers": "Что говорят цифры",
        "ideas": "Идеи адаптации",
        "format": "Формат",
        "not_copy": "Чего не копировать",
        "views": "Просмотры",
        "likes": "Лайки",
        "comments": "Комментарии",
        "saves": "Сохранения",
        "shares": "Репосты",
        "er": "Вовлечённость",
    },
    "en": {
        "profile": "Brand voice profile",
        "updated": "Updated",
        "posts": "Source posts",
        "source": "Source",
        "tone": "Tone",
        "keywords": "Keywords",
        "syntax": "Syntax and rhythm",
        "lexicon": "Vocabulary",
        "avoid": "What to avoid",
        "humor": "Humor",
        "emoji": "Emoji",
        "hooks": "Hook patterns",
        "cta": "Call to action",
        "structure": "Structure",
        "exemplars": "Exemplar fragments",
        "writer": "Writer instructions",
        "pack": "Content pack",
        "pack_hooks": "Hooks",
        "idea": "Idea",
        "angle": "Angle",
        "mechanic": "Mechanic",
        "why": "Why it works",
        "reels": "Reels script",
        "duration": "Duration",
        "seconds": "sec",
        "music": "Music",
        "visual": "Visual",
        "voiceover": "Voiceover",
        "on_screen": "On-screen text",
        "instagram": "Instagram post",
        "telegram": "Telegram post",
        "hashtags": "Hashtags",
        "carousel": "Carousel",
        "slide": "Slide",
        "analysis": "Post analysis",
        "platform": "Platform",
        "author": "Author",
        "verdict": "Verdict",
        "why_worked": "Why it worked",
        "triggers": "Psychological triggers",
        "strength": "Strength",
        "numbers": "What the numbers say",
        "ideas": "Adaptation ideas",
        "format": "Format",
        "not_copy": "What not to copy",
        "views": "Views",
        "likes": "Likes",
        "comments": "Comments",
        "saves": "Saves",
        "shares": "Shares",
        "er": "Engagement",
    },
}


def _labels(lang: str) -> dict[str, str]:
    return LABELS.get(lang, LABELS["ru"])


PLATFORM_NAMES = {
    "instagram": "Instagram",
    "telegram": "Telegram",
    "tiktok": "TikTok",
    "youtube_shorts": "YouTube Shorts",
}

AUTHOR_NAMES = {
    "ru": {"mine": "мой", "competitor": "конкурента"},
    "en": {"mine": "mine", "competitor": "competitor's"},
}


def brand_voice_md(voice: BrandVoice, meta: dict[str, Any], lang: str) -> str:
    lb = _labels(lang)
    lines = [
        f"# {lb['profile']}",
        "",
        f"**{lb['updated']}:** {meta.get('updated_at', '—')}  ",
        f"**{lb['posts']}:** {meta.get('samples_count', '—')}  ",
        f"**{lb['source']}:** {meta.get('provider', '—')} / {meta.get('model', '—')}",
        "",
        f"## {lb['tone']}",
        f"**{lb['keywords']}:** {', '.join(voice.tone_keywords)}",
        "",
        voice.tone_description,
        "",
        f"## {lb['syntax']}",
        voice.syntax,
        "",
        f"## {lb['lexicon']}",
        ", ".join(voice.lexicon) or "—",
        "",
        f"## {lb['avoid']}",
        "\n".join(f"- {item}" for item in voice.avoid),
        "",
        f"## {lb['humor']}",
        voice.humor,
        "",
        f"## {lb['emoji']}",
        voice.emoji_policy,
        "",
        f"## {lb['hooks']}",
        "\n".join(f"- {item}" for item in voice.hook_patterns),
        "",
        f"## {lb['cta']}",
        voice.cta_style,
        "",
        f"## {lb['structure']}",
        voice.structure,
        "",
        f"## {lb['exemplars']}",
        "\n\n".join(f"> {item}" for item in voice.exemplars),
        "",
        f"## {lb['writer']}",
        "```text",
        voice.style_card,
        "```",
        "",
    ]
    return "\n".join(lines)


def content_pack_md(pack: ContentPack, request: ContentRequest, lang: str) -> str:
    lb = _labels(lang)
    lines = [
        f"# {lb['pack']}",
        "",
        f"**{lb['idea']}:** {request.idea.strip()}",
        "",
        f"**{lb['angle']}:** {pack.angle}",
        "",
        f"## {lb['pack_hooks']}",
        "",
    ]
    for index, hook in enumerate(pack.hooks, start=1):
        lines.extend(
            [
                f"**{index}. {hook.text}**",
                f"*{lb['mechanic']}:* {hook.mechanic} · *{lb['why']}:* {hook.why_it_works}",
                "",
            ]
        )

    reels = pack.reels
    lines.extend(
        [
            f"## {lb['reels']}: {reels.title}",
            "",
            f"**{lb['duration']}:** {reels.duration_sec} {lb['seconds']}  ",
            f"**{lb['music']}:** {reels.music_mood}",
            "",
        ]
    )
    for scene in reels.scenes:
        lines.extend(
            [
                f"### {scene.time}",
                f"- **{lb['visual']}:** {scene.visual}",
                f"- **{lb['voiceover']}:** {scene.voiceover}",
                f"- **{lb['on_screen']}:** {scene.on_screen_text}",
                "",
            ]
        )
    lines.extend([f"**{lb['cta']}:** {reels.cta}", "", f"## {lb['instagram']}", "", pack.post.instagram, ""])
    lines.extend([f"## {lb['telegram']}", "", pack.post.telegram, ""])
    lines.extend([f"**{lb['hashtags']}:** {' '.join(pack.post.hashtags)}", "", f"## {lb['carousel']}", ""])
    for slide in pack.carousel.slides:
        lines.extend(
            [
                f"### {lb['slide']} {slide.number}: {slide.title}",
                slide.text,
                "",
                f"*{lb['visual']}:* {slide.visual}",
                "",
            ]
        )
    return "\n".join(lines)


def analysis_md(analysis: PostAnalysis, request: AnalysisRequest, lang: str) -> str:
    lb = _labels(lang)
    metrics = request.metrics
    author = AUTHOR_NAMES.get(lang, AUTHOR_NAMES["ru"]).get(request.author_type, request.author_type)
    platform = PLATFORM_NAMES.get(request.platform, request.platform)
    lines = [
        f"# {lb['analysis']}",
        "",
        f"**{lb['platform']}:** {platform}  ",
        f"**{lb['author']}:** {author}",
        "",
        f"## {lb['verdict']}",
        analysis.verdict,
        "",
        f"## {lb['why_worked']}",
        "\n".join(f"- {item}" for item in analysis.why_it_worked),
        "",
        f"## {lb['triggers']}",
    ]
    for trigger in analysis.triggers:
        lines.append(
            f"- **{trigger.name}** ({lb['strength']}: {trigger.strength}/5) — {trigger.evidence}"
        )
    lines.extend(
        [
            "",
            f"## {lb['numbers']}",
            (
                f"{lb['views']}: {metrics.views} · {lb['likes']}: {metrics.likes} · "
                f"{lb['comments']}: {metrics.comments} · {lb['saves']}: {metrics.saves} · "
                f"{lb['shares']}: {metrics.shares} · {lb['er']}: {format_pct(metrics.engagement_rate)}"
            ),
            "",
            analysis.metrics_reading,
            "",
            f"## {lb['structure']}",
            analysis.structure_breakdown,
            "",
            f"## {lb['ideas']}",
        ]
    )
    for idea in analysis.adaptation_ideas:
        lines.extend(
            [
                f"### {idea.title}",
                f"**Hook:** {idea.hook}  ",
                f"**{lb['format']}:** {idea.format}",
                "",
                idea.why,
                "",
            ]
        )
    lines.extend([f"## {lb['not_copy']}", "\n".join(f"- {item}" for item in analysis.avoid), ""])
    return "\n".join(lines)
