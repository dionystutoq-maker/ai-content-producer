"""Local demo payloads so the app is fully usable without an API key."""

from __future__ import annotations

import re
from collections import Counter
from statistics import mean

from core.schemas import AnalysisRequest, ContentRequest, Metrics
from core.utils.text import shorten

STOP_WORDS = {
    "этот", "эта", "это", "эти", "который", "которая", "которые", "чтобы", "потому", "когда",
    "только", "очень", "просто", "может", "можно", "нужно", "есть", "было", "были", "будет",
    "себя", "свой", "свои", "меня", "тебя", "него", "нее", "них", "наш", "ваш", "как", "что",
    "для", "или", "при", "без", "над", "под", "про", "через", "после", "перед", "между",
    "this", "that", "these", "those", "with", "have", "will", "your", "from", "they", "them",
    "what", "when", "where", "which", "about", "just", "very", "into", "more", "than", "then",
}


def _emoji_count(text: str) -> int:
    return len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text))


def _stats(samples: list[str]) -> tuple[float, int, list[str]]:
    text = "\n".join(samples)
    sentences = [part.strip() for part in re.split(r"[.!?…\n]+", text) if len(part.strip()) > 3]
    lengths = [len(sentence.split()) for sentence in sentences] or [12]
    words = re.findall(r"[A-Za-zА-Яа-яЁё]{4,}", text.lower())
    top = [
        word
        for word, _ in Counter(word for word in words if word not in STOP_WORDS).most_common(8)
    ]
    return round(mean(lengths), 1), _emoji_count(text), top


def _pct(value: float | None) -> str:
    return "—" if value is None else f"{value:.2f}%"


# ---------------------------------------------------------------------------
# Brand voice
# ---------------------------------------------------------------------------


def demo_brand_voice(samples: list[str], language: str) -> dict:
    avg, emoji, top = _stats(samples)
    lexicon = top[:6] or (["опыт", "практика", "результат", "шаг", "пример"] if language == "ru"
                          else ["practical", "example", "result", "step", "process"])
    exemplars = [shorten(sample.replace("\n", " "), 200) for sample in samples[:2]]

    if language == "en":
        tone = ["conversational", "direct", "practical", "no fluff"]
        description = (
            f"A direct, practical voice that gets to the point. Average sentence length is "
            f"{avg:.0f} words; the whole sample set uses {emoji} emoji."
        )
        style_card = (
            "Write in a direct, conversational way. Skip the warm-up and go straight to the point.\n"
            f"- Average sentence length: {avg:.0f} words; alternate short and medium sentences.\n"
            "- Paragraphs of 1-3 sentences, with a blank line between blocks.\n"
            f"- Preferred vocabulary: {', '.join(lexicon)}. Use a concrete example before an abstraction.\n"
            "- Open with an observation, a mistake or a number. Never with \"In today's world\".\n"
            "- Use emoji sparingly and only when they carry meaning.\n"
            "- End with a calm CTA: save, comment, try."
        )
        return {
            "tone_keywords": tone,
            "tone_description": description,
            "syntax": (
                f"Average sentence: {avg:.0f} words. Short paragraphs, one idea per paragraph. "
                "Lists and line breaks instead of long walls of text."
            ),
            "lexicon": lexicon,
            "avoid": ["corporate jargon", "vague promises without proof", "emoji spam", "AI clichés"],
            "humor": "Light self-irony, never clownish; jokes only when they support the point.",
            "emoji_policy": f"Moderate: about {emoji} emoji across the whole set, always meaningful.",
            "hook_patterns": [
                "personal mistake or observation",
                "a concrete number or detail",
                "a question aimed at a real pain",
            ],
            "cta_style": "A calm invitation: save this, comment, try it — no pressure.",
            "structure": "Hook → personal context → insight → 2-3 practical steps → conclusion and CTA.",
            "exemplars": exemplars,
            "style_card": style_card,
        }

    tone = ["живой", "прямой", "практичный", "без пафоса"]
    description = (
        f"Живой и прямой голос: мысль сразу, без разогрева. Средняя длина предложения — "
        f"{avg:.0f} слов, на весь набор текстов приходится {emoji} эмодзи."
    )
    style_card = (
        "Пиши живо и прямо, без разогрева и пафоса.\n"
        f"- Средняя длина предложения — {avg:.0f} слов; чередуй короткие и средние.\n"
        "- Абзацы по 1–3 предложения, между смысловыми блоками — пустая строка.\n"
        f"- Используй слова: {', '.join(lexicon)}. Сначала конкретный пример, потом вывод.\n"
        "- Начинай с наблюдения, ошибки или цифры. Не начинай с «В современном мире».\n"
        "- Эмодзи — умеренно и только по смыслу.\n"
        "- Заканчивай спокойным CTA: «сохрани», «напиши», «попробуй»."
    )
    return {
        "tone_keywords": tone,
        "tone_description": description,
        "syntax": (
            f"Средняя длина предложения — {avg:.0f} слов. Короткие абзацы, одна мысль на абзац. "
            "Списки и переносы строк вместо длинных простыней."
        ),
        "lexicon": lexicon,
        "avoid": ["канцелярит", "общие обещания без доказательств", "эмодзи-гирлянды", "клише «в современном мире»"],
        "humor": "Лёгкая самоирония без клоунады; шутки только по делу.",
        "emoji_policy": f"Умеренно: около {emoji} эмодзи на весь набор, всегда по смыслу.",
        "hook_patterns": [
            "личная ошибка или наблюдение",
            "конкретная цифра или деталь",
            "вопрос, который бьёт в реальную боль",
        ],
        "cta_style": "Спокойное приглашение: «сохрани», «напиши», «попробуй», без давления.",
        "structure": "Крючок → личный контекст → инсайт → 2–3 практических шага → вывод и CTA.",
        "exemplars": exemplars,
        "style_card": style_card,
    }


# ---------------------------------------------------------------------------
# Hooks
# ---------------------------------------------------------------------------


def _ru_hooks(short: str) -> list[dict]:
    return [
        {
            "text": f"Если ты делаешь «{short}» как все, результат будет как у всех.",
            "mechanic": "Контринтуитивное заявление",
            "why_it_works": "Оспаривает привычный подход и создаёт разрыв любопытства.",
        },
        {
            "text": f"Три шага, после которых «{short}» начнёт работать на тебя.",
            "mechanic": "Конкретное обещание",
            "why_it_works": "Понятная выгода и число шагов удерживают до конца.",
        },
        {
            "text": f"Самое неочевидное в «{short}» — не то, о чём говорят в курсах.",
            "mechanic": "Интрига и экспертность",
            "why_it_works": "Обещает инсайд, которого нет в массовых источниках.",
        },
        {
            "text": f"Стоп. Прежде чем снова браться за «{short}», посмотри на это.",
            "mechanic": "Прямое прерывание",
            "why_it_works": "Команда «стоп» останавливает палец и обещает важное уточнение.",
        },
        {
            "text": f"«{short}» требует не больше времени, а другой последовательности.",
            "mechanic": "Переопределение проблемы",
            "why_it_works": "Снимает вину за нехватку времени и обещает более простое решение.",
        },
        {
            "text": f"Одна ошибка в «{short}» съедает больше времени, чем весь процесс.",
            "mechanic": "Скрытая угроза",
            "why_it_works": "Показывает цену бездействия и вызывает желание проверить себя.",
        },
    ]


def _en_hooks(short: str) -> list[dict]:
    return [
        {
            "text": f"If you do “{short}” like everyone else, expect everyone else's results.",
            "mechanic": "Contrarian claim",
            "why_it_works": "Challenges the default approach and creates curiosity.",
        },
        {
            "text": f"Three steps that make “{short}” actually work for you.",
            "mechanic": "Concrete promise",
            "why_it_works": "A clear benefit and a specific number keep viewers watching.",
        },
        {
            "text": f"The least obvious part of “{short}” is not what courses teach.",
            "mechanic": "Insider insight",
            "why_it_works": "Promises knowledge that feels exclusive and practical.",
        },
        {
            "text": f"Stop. Before you touch “{short}” again, watch this.",
            "mechanic": "Direct interruption",
            "why_it_works": "A pattern interrupt that promises an important correction.",
        },
        {
            "text": f"“{short}” does not need more time. It needs a different sequence.",
            "mechanic": "Problem reframe",
            "why_it_works": "Removes guilt about time and offers a simpler path.",
        },
        {
            "text": f"One mistake in “{short}” wastes more time than the whole process.",
            "mechanic": "Hidden threat",
            "why_it_works": "Shows the cost of inaction and makes viewers check themselves.",
        },
    ]


# ---------------------------------------------------------------------------
# Content pack
# ---------------------------------------------------------------------------


def demo_content_pack(request: ContentRequest) -> dict:
    short = shorten(request.idea, 80)
    if request.content_language == "en":
        return _en_content_pack(short, request)
    return _ru_content_pack(short, request)


def _ru_content_pack(short: str, request: ContentRequest) -> dict:
    hooks = _ru_hooks(short)[:3]
    return {
        "angle": (
            f"Практический разбор: как «{short}» выглядит в реальной жизни и что менять первым делом, "
            "если нет времени на идеальную подготовку."
        ),
        "hooks": hooks,
        "reels": {
            "title": f"«{short}»: что работает на самом деле",
            "duration_sec": 36,
            "music_mood": "Спокойный lo-fi с лёгким нарастанием к финалу",
            "scenes": [
                {
                    "time": "0-3 сек",
                    "visual": "Крупный план: смотришь в камеру, резкий зум",
                    "voiceover": hooks[0]["text"],
                    "on_screen_text": "СТОП: это важно",
                },
                {
                    "time": "3-8 сек",
                    "visual": "Перебивка: рабочий стол, заметки, экран ноутбука",
                    "voiceover": "Сначала кажется, что дело в инструментах и количестве часов. Потом понимаешь: дело в последовательности.",
                    "on_screen_text": "Дело не в инструментах",
                },
                {
                    "time": "8-14 сек",
                    "visual": "Съёмка сверху: три карточки с шагами",
                    "voiceover": "Первый шаг — убрать лишнее и оставить одну цель. Второй — собрать простой процесс из трёх действий. Третий — проверить на маленькой выборке.",
                    "on_screen_text": "1 → 2 → 3",
                },
                {
                    "time": "14-20 сек",
                    "visual": "B-roll: пример до/после на экране",
                    "voiceover": "Когда убираешь лишнее, сразу видно, где на самом деле теряется время и внимание.",
                    "on_screen_text": "Меньше шума",
                },
                {
                    "time": "20-27 сек",
                    "visual": "Говорящая голова, спокойный средний план",
                    "voiceover": "Не пытайся сделать идеально. Сделай достаточно хорошо, посмотри на цифры и поправь один элемент.",
                    "on_screen_text": "Сначала черновик",
                },
                {
                    "time": "27-33 сек",
                    "visual": "Текст на экране и жест в камеру",
                    "voiceover": "Главное — не копировать чужую механику целиком, а забрать принцип и переложить на свою тему.",
                    "on_screen_text": "Принцип, не копия",
                },
                {
                    "time": "33-36 сек",
                    "visual": "Финальный кадр, CTA на экране",
                    "voiceover": "Сохрани это видео и напиши в комментариях, где у тебя сейчас затык.",
                    "on_screen_text": "Сохрани → попробуй",
                },
            ],
            "cta": "Сохрани видео и напиши в комментариях, какой шаг зайдёт в твою рутину.",
        },
        "post": {
            "instagram": (
                f"«{short}» — тема, где легко утонуть в советах и ничего не сделать.\n\n"
                "Я заметил простую вещь: результат даёт не количество инструментов, а последовательность.\n\n"
                "Вот что помогает мне:\n"
                "— сначала одна цель, а не пять;\n"
                "— простой процесс из трёх шагов;\n"
                "— проверка на маленькой выборке;\n"
                "— правка одного элемента за раз.\n\n"
                "Самое сложное — не найти информацию, а перестать усложнять.\n\n"
                "Попробуй сегодня: выбери один шаг и сделай его на черновом уровне. "
                "Если хочешь разбор своей ситуации — напиши в комментариях."
            ),
            "telegram": (
                f"«{short}» — короткая версия.\n\n"
                "Что реально работает:\n"
                "1. Одна цель.\n"
                "2. Простой процесс из трёх шагов.\n"
                "3. Проверка на 5–10 людях.\n"
                "4. Одна правка за раз.\n\n"
                "Что не работает: собирать инструменты и ждать идеального момента.\n\n"
                "Сохрани и попробуй один шаг сегодня."
            ),
            "hashtags": ["#контент", "#личныйбренд", "#блог", "#reels", "#практика", "#маркетинг"],
        },
        "carousel": {
            "title": f"«{short}»: 6 слайдов",
            "slides": [
                {
                    "number": 1,
                    "title": f"«{short}» работает не так, как кажется",
                    "text": "Короткий разбор без воды: что менять первым делом.",
                    "visual": "Крупный заголовок на контрастном фоне",
                },
                {
                    "number": 2,
                    "title": "Проблема",
                    "text": "Мы собираем инструменты, но не выстраиваем последовательность.",
                    "visual": "Стопка иконок и один запутанный маршрут",
                },
                {
                    "number": 3,
                    "title": "Принцип",
                    "text": "Одна цель → простой процесс → проверка на малых данных.",
                    "visual": "Три блока со стрелками",
                },
                {
                    "number": 4,
                    "title": "Шаг 1",
                    "text": "Убери лишнее: оставь одну метрику и один формат на неделю.",
                    "visual": "Чек-лист с одним пунктом",
                },
                {
                    "number": 5,
                    "title": "Шаг 2",
                    "text": "Сделай черновик и покажи 5–10 людям. Реакция важнее идеальности.",
                    "visual": "Экран с черновиком и комментариями",
                },
                {
                    "number": 6,
                    "title": "Что дальше",
                    "text": "Сохрани карусель и напиши, какой шаг заберёшь в работу.",
                    "visual": "Кнопка «сохранить» и стрелка в профиль",
                },
            ],
        },
    }


def _en_content_pack(short: str, request: ContentRequest) -> dict:
    hooks = _en_hooks(short)[:3]
    return {
        "angle": (
            f"A practical breakdown of “{short}”: what it looks like in real life and what to change first "
            "when there is no time for perfect preparation."
        ),
        "hooks": hooks,
        "reels": {
            "title": f"“{short}”: what actually works",
            "duration_sec": 36,
            "music_mood": "Calm lo-fi with a gentle lift towards the end",
            "scenes": [
                {
                    "time": "0-3 sec",
                    "visual": "Close-up: you look into the camera, quick zoom",
                    "voiceover": hooks[0]["text"],
                    "on_screen_text": "STOP: this matters",
                },
                {
                    "time": "3-8 sec",
                    "visual": "Cut to desk, notes, laptop screen",
                    "voiceover": "At first it feels like a tool problem or an hours problem. Then you realize it is a sequence problem.",
                    "on_screen_text": "Not a tool problem",
                },
                {
                    "time": "8-14 sec",
                    "visual": "Top-down shot: three cards with steps",
                    "voiceover": "Step one: remove the extras and keep one goal. Step two: build a simple three-action process. Step three: test it on a small sample.",
                    "on_screen_text": "1 → 2 → 3",
                },
                {
                    "time": "14-20 sec",
                    "visual": "B-roll: before/after example on screen",
                    "voiceover": "Once you remove the extras, you immediately see where time and attention actually leak.",
                    "on_screen_text": "Less noise",
                },
                {
                    "time": "20-27 sec",
                    "visual": "Talking head, calm medium shot",
                    "voiceover": "Do not aim for perfect. Make it good enough, look at the numbers and fix one element.",
                    "on_screen_text": "Draft first",
                },
                {
                    "time": "27-33 sec",
                    "visual": "Text on screen, gesture to camera",
                    "voiceover": "The point is not to copy someone's format. Take the principle and translate it to your topic.",
                    "on_screen_text": "Principle, not copy",
                },
                {
                    "time": "33-36 sec",
                    "visual": "Final frame with CTA",
                    "voiceover": "Save this video and tell me in the comments where you are stuck right now.",
                    "on_screen_text": "Save → try it",
                },
            ],
            "cta": "Save this video and comment with the one step you will try first.",
        },
        "post": {
            "instagram": (
                f"“{short}” is one of those topics where it is easy to collect advice and still do nothing.\n\n"
                "I noticed a simple pattern: results come from sequence, not from more tools.\n\n"
                "What helps me:\n"
                "— one goal instead of five;\n"
                "— a three-step process;\n"
                "— a test on a small sample;\n"
                "— fixing one element at a time.\n\n"
                "The hard part is not finding information. It is refusing to overcomplicate it.\n\n"
                "Try this today: pick one step and do a rough version. If you want a breakdown of your situation, comment below."
            ),
            "telegram": (
                f"“{short}” — the short version.\n\n"
                "What actually works:\n"
                "1. One goal.\n"
                "2. A simple three-step process.\n"
                "3. A test on 5–10 people.\n"
                "4. One fix at a time.\n\n"
                "What does not: collecting tools and waiting for the perfect moment.\n\n"
                "Save this and try one step today."
            ),
            "hashtags": ["#content", "#personalbrand", "#blogging", "#reels", "#practice", "#marketing"],
        },
        "carousel": {
            "title": f"“{short}”: 6 slides",
            "slides": [
                {
                    "number": 1,
                    "title": f"“{short}” does not work the way it seems",
                    "text": "A short, no-fluff breakdown of what to change first.",
                    "visual": "Large headline on a high-contrast background",
                },
                {
                    "number": 2,
                    "title": "The problem",
                    "text": "We collect tools but never build a sequence.",
                    "visual": "A pile of icons and one tangled route",
                },
                {
                    "number": 3,
                    "title": "The principle",
                    "text": "One goal → a simple process → a test on small data.",
                    "visual": "Three blocks with arrows",
                },
                {
                    "number": 4,
                    "title": "Step 1",
                    "text": "Remove the extras: keep one metric and one format for a week.",
                    "visual": "A checklist with a single item",
                },
                {
                    "number": 5,
                    "title": "Step 2",
                    "text": "Make a draft and show it to 5–10 people. Reaction beats perfection.",
                    "visual": "A draft on screen with comments",
                },
                {
                    "number": 6,
                    "title": "What next",
                    "text": "Save this carousel and comment with the step you will use.",
                    "visual": "A save button and an arrow to the profile",
                },
            ],
        },
    }


def demo_hooks(request: ContentRequest) -> dict:
    """Second set of hooks, different from the first generation."""
    short = shorten(request.idea, 80)
    hooks = _en_hooks(short)[3:] if request.content_language == "en" else _ru_hooks(short)[3:]
    return {"hooks": hooks}


# ---------------------------------------------------------------------------
# Post analysis
# ---------------------------------------------------------------------------


def demo_analysis(request: AnalysisRequest) -> dict:
    if request.content_language == "en":
        return _en_analysis(request)
    return _ru_analysis(request)


def _quote(post_text: str) -> str:
    first_line = next((line.strip() for line in post_text.split("\n") if line.strip()), post_text)
    return shorten(first_line, 95)


def _ru_analysis(request: AnalysisRequest) -> dict:
    metrics: Metrics = request.metrics
    quote = _quote(request.post_text)
    ending = shorten(request.post_text[-140:], 90)
    er = _pct(metrics.engagement_rate)
    save_rate = _pct(metrics.save_rate)
    share_rate = _pct(metrics.share_rate)
    saves_note = (
        "Сохранения выше, чем у развлекательного контента: люди восприняли пост как рабочий материал."
        if (metrics.save_rate or 0) >= 2
        else "Сохранений немного: пост скорее прочитали, чем забрали в закладки."
    )
    comments_note = (
        "Комментариев достаточно, чтобы считать тему обсуждаемой."
        if metrics.comments >= max(3, metrics.likes // 20)
        else "Комментариев мало: текст не даёт повода ответить."
    )
    return {
        "verdict": (
            f"Пост сработал за счёт конкретного открытия и понятной пользы. "
            f"Вовлечённость {er}, сохранения {save_rate} — {saves_note.lower()}"
        ),
        "why_it_worked": [
            f"Первая строка сразу задаёт конкретику: «{quote}».",
            f"Текст обещает практическую пользу, поэтому сохранения составляют {save_rate}.",
            "Структура ведёт от проблемы к действию: читатель понимает, что делать после прочтения.",
            f"Финал провоцирует реакцию: «{ending}».",
        ],
        "triggers": [
            {
                "name": "Конкретика в открытии",
                "evidence": quote,
                "strength": 5,
            },
            {
                "name": "Обещание практической пользы",
                "evidence": f"Сохранения: {save_rate} от просмотров",
                "strength": 4,
            },
            {
                "name": "Незавершённость и вопрос",
                "evidence": ending,
                "strength": 3,
            },
        ],
        "metrics_reading": (
            f"{metrics.views} просмотров, {metrics.likes} лайков, {metrics.comments} комментариев, "
            f"{metrics.saves} сохранений, {metrics.shares} репостов. Вовлечённость {er}, "
            f"сохранения {save_rate}, репосты {share_rate}. {saves_note} {comments_note}"
        ),
        "structure_breakdown": (
            "Хук → личный контекст → основная мысль → доказательство или пример → CTA. "
            "Самая сильная часть — открытие, самая слабая — переход к призыву."
        ),
        "adaptation_ideas": [
            {
                "title": "Разбор собственной ошибки",
                "hook": "Я делал это неправильно, пока не заметил одну деталь.",
                "format": "Reels 30–40 секунд",
                "why": "Личная ошибка снижает защиту и обещает конкретное исправление.",
            },
            {
                "title": "Мини-чек-лист",
                "hook": "Три шага, которые заменяют месяц проб и ошибок.",
                "format": "Карусель на 6 слайдов",
                "why": "Сохранения растут, когда пользу можно забрать и применить сразу.",
            },
            {
                "title": "Провокация без хамства",
                "hook": "Если ты делаешь это как все, результат будет как у всех.",
                "format": "Текстовый пост",
                "why": "Оспаривание привычного подхода вызывает желание ответить в комментариях.",
            },
        ],
        "avoid": [
            "Не копируй формулировки дословно: механика работает, чужие слова — нет.",
            "Не переноси чужой кейс без своего контекста и своих цифр.",
            "Не обещай результат, которого у тебя не было.",
        ],
    }


def _en_analysis(request: AnalysisRequest) -> dict:
    metrics: Metrics = request.metrics
    quote = _quote(request.post_text)
    ending = shorten(request.post_text[-140:], 90)
    er = _pct(metrics.engagement_rate)
    save_rate = _pct(metrics.save_rate)
    share_rate = _pct(metrics.share_rate)
    saves_note = (
        "Saves are stronger than typical entertainment content: people treated it as working material."
        if (metrics.save_rate or 0) >= 2
        else "Saves are modest: people read it but did not keep it."
    )
    comments_note = (
        "Comments are strong enough to call the topic discussable."
        if metrics.comments >= max(3, metrics.likes // 20)
        else "Comments are low: the text gives no reason to reply."
    )
    return {
        "verdict": (
            f"The post worked because of a concrete opening and a clear payoff. "
            f"Engagement is {er}, saves are {save_rate} — {saves_note.lower()}"
        ),
        "why_it_worked": [
            f"The first line is concrete: “{quote}”.",
            f"The post promises practical value, which explains the {save_rate} save rate.",
            "The structure moves from problem to action: the reader knows what to do next.",
            f"The ending invites a reaction: “{ending}”.",
        ],
        "triggers": [
            {"name": "Concrete opening", "evidence": quote, "strength": 5},
            {"name": "Practical payoff", "evidence": f"Saves: {save_rate} of views", "strength": 4},
            {"name": "Open loop / question", "evidence": ending, "strength": 3},
        ],
        "metrics_reading": (
            f"{metrics.views} views, {metrics.likes} likes, {metrics.comments} comments, "
            f"{metrics.saves} saves, {metrics.shares} shares. Engagement {er}, saves {save_rate}, "
            f"shares {share_rate}. {saves_note} {comments_note}"
        ),
        "structure_breakdown": (
            "Hook → personal context → core idea → proof or example → CTA. "
            "The opening is the strongest part; the transition into the CTA is the weakest."
        ),
        "adaptation_ideas": [
            {
                "title": "Personal mistake breakdown",
                "hook": "I was doing this wrong until I noticed one detail.",
                "format": "Reels, 30–40 seconds",
                "why": "Admitting a mistake lowers defenses and promises a concrete fix.",
            },
            {
                "title": "Mini checklist",
                "hook": "Three steps that replace a month of trial and error.",
                "format": "6-slide carousel",
                "why": "Saves grow when the value is immediately usable.",
            },
            {
                "title": "Polite provocation",
                "hook": "If you do this like everyone else, expect everyone else's results.",
                "format": "Text post",
                "why": "Challenging the default approach invites comments.",
            },
        ],
        "avoid": [
            "Do not copy the wording: the mechanic travels, the words do not.",
            "Do not reuse someone else's case without your own context and numbers.",
            "Do not promise a result you have not achieved.",
        ],
    }
