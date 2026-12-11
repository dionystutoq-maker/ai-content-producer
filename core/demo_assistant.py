"""Local, context-aware answers for the assistant in demo mode."""

from __future__ import annotations

from typing import Any


def _has(question: str, *words: str) -> bool:
    text = (question or "").lower()
    return any(word in text for word in words)


def _first_hook(content: dict[str, Any] | None) -> str:
    if not content:
        return ""
    hooks = (content.get("output") or {}).get("hooks") or []
    return str(hooks[0].get("text", "")) if hooks else ""


def _content_angle(content: dict[str, Any] | None) -> str:
    if not content:
        return ""
    output = content.get("output") or {}
    return str(output.get("angle") or content.get("title") or "")


def _analysis_verdict(analysis: dict[str, Any] | None) -> str:
    if not analysis:
        return ""
    return str((analysis.get("output") or {}).get("verdict") or "")


def _voice_tone(voice: dict[str, Any] | None) -> str:
    if not voice:
        return ""
    keywords = voice.get("tone_keywords") or []
    return ", ".join(str(item) for item in keywords[:3])


def _context_line_ru(context: dict[str, Any]) -> str:
    parts: list[str] = []
    if context.get("voice"):
        parts.append("профиль бренда есть")
    else:
        parts.append("профиля бренда пока нет")
    if context.get("content"):
        parts.append("последний контент-пак загружен")
    if context.get("analysis"):
        parts.append("последний разбор загружен")
    return ", ".join(parts)


def _context_line_en(context: dict[str, Any]) -> str:
    parts: list[str] = []
    parts.append("brand voice is ready" if context.get("voice") else "no brand voice yet")
    if context.get("content"):
        parts.append("latest content pack loaded")
    if context.get("analysis"):
        parts.append("latest analysis loaded")
    return ", ".join(parts)


def _ru_voice(context: dict[str, Any]) -> str:
    voice = context.get("voice")
    if voice:
        tone = _voice_tone(voice) or "живой и конкретный"
        hook = (voice.get("hook_patterns") or ["наблюдение или ошибка"])[0]
        return (
            f"**Профиль уже работает.** Тон: {tone}. Типовой вход: «{hook}».\n\n"
            "**Что усилить:**\n"
            "- держи одну мысль на пост и один вывод в конце;\n"
            "- начинай с наблюдения или ошибки, а не с общего вступления;\n"
            "- проверь, что в тексте есть твои характерные слова, а не нейтральный язык.\n\n"
            "**Следующий шаг:** открой «Голос бренда», перечитай карточку стиля и добавь "
            "одну свежую фразу-образец из последнего удачного поста."
        )
    return (
        "**Профиль бренда пока не собран.** Без него тексты будут звучать нейтрально.\n\n"
        "**Сделай так:**\n"
        "1. Открой «Голос бренда».\n"
        "2. Вставь 3–5 своих лучших постов — не обязательно длинных, главное живых.\n"
        "3. Нажми «Извлечь голос бренда» и проверь карточку стиля.\n"
        "4. Сохрани профиль — он автоматически попадёт в контент-завод и в мои советы."
    )


def _en_voice(context: dict[str, Any]) -> str:
    voice = context.get("voice")
    if voice:
        tone = _voice_tone(voice) or "direct and specific"
        hook = (voice.get("hook_patterns") or ["an observation or a mistake"])[0]
        return (
            f"**Your profile is already working.** Tone: {tone}. Typical opening: “{hook}”.\n\n"
            "**What to sharpen:**\n"
            "- keep one idea per post and one clear takeaway at the end;\n"
            "- open with an observation or a mistake, not a generic introduction;\n"
            "- check that your characteristic words are present, not neutral filler.\n\n"
            "**Next step:** open **Brand voice**, reread the style card and add one fresh "
            "sample sentence from your latest strong post."
        )
    return (
        "**There is no brand voice profile yet.** Without it, every text stays neutral.\n\n"
        "**Do this:**\n"
        "1. Open **Brand voice**.\n"
        "2. Paste 3–5 of your best posts — they do not need to be long, just alive.\n"
        "3. Click **Extract brand voice** and review the style card.\n"
        "4. Save the profile — it will flow into the content factory and my advice."
    )


def _ru_content(context: dict[str, Any]) -> str:
    content = context.get("content")
    if content:
        angle = _content_angle(content)
        hook = _first_hook(content)
        return (
            f"**Твой последний пак уже есть.** Угол: {angle[:220]}\n\n"
            f"**Самый сильный хук:** «{hook[:180]}»\n\n"
            "**Что сделать дальше:**\n"
            "- сними Reels по первому сценарию, не переписывая его заново;\n"
            "- возьми один хук и продублируй его в карусели как первый слайд;\n"
            "- через 48 часов сравни сохранения и комментарии, затем перегенерируй только хуки."
        )
    return (
        "**Контент-завод собирает пак из одной мысли.**\n\n"
        "1. Открой «Контент-завод».\n"
        "2. Вставь идею или расшифровку голосового, укажи аудиторию.\n"
        "3. Выбери платформу, цель и тип призыва.\n"
        "4. Нажми «Сгенерировать пак» — получишь 3 хука, сценарий Reels, два поста и карусель.\n\n"
        "Сильнее всего работает идея, в которой есть конкретная ситуация, ошибка или цифра."
    )


def _en_content(context: dict[str, Any]) -> str:
    content = context.get("content")
    if content:
        angle = _content_angle(content)
        hook = _first_hook(content)
        return (
            f"**Your latest pack is ready.** Angle: {angle[:220]}\n\n"
            f"**Strongest hook:** “{hook[:180]}”\n\n"
            "**What to do next:**\n"
            "- film the Reels from the first script without rewriting it from scratch;\n"
            "- reuse one hook as the first carousel slide;\n"
            "- after 48 hours compare saves and comments, then regenerate only the hooks."
        )
    return (
        "**The content factory turns one thought into a full pack.**\n\n"
        "1. Open **Content factory**.\n"
        "2. Paste an idea or a voice transcript and describe the audience.\n"
        "3. Pick a platform, goal and CTA type.\n"
        "4. Click **Generate pack** to get 3 hooks, a Reels script, two posts and a carousel.\n\n"
        "The strongest ideas contain a concrete situation, a mistake or a number."
    )


def _ru_analysis(context: dict[str, Any]) -> str:
    analysis = context.get("analysis")
    if analysis:
        verdict = _analysis_verdict(analysis)
        return (
            f"**Последний разбор уже загружен.** {verdict[:320]}\n\n"
            "**Как использовать:**\n"
            "- возьми один триггер с силой 4–5 и перенеси его в свой следующий хук;\n"
            "- не копируй тему целиком — копируй механику: контраст, цифру, личный контекст;\n"
            "- проверь, что финал ведёт к одному действию, а не к трём сразу.\n\n"
            "Если хочешь, пришли текст нового поста и цифры — разберу, где он теряет внимание."
        )
    return (
        "**Анализатор объясняет, почему пост сработал.**\n\n"
        "1. Открой «Анализатор».\n"
        "2. Вставь текст поста и метрики: просмотры, лайки, комментарии, сохранения, репосты.\n"
        "3. Нажми «Разобрать пост».\n\n"
        "Вовлечённость, save rate и share rate считает Python. Модель не выдумывает цифры, "
        "а объясняет механику и предлагает 3 идеи адаптации."
    )


def _en_analysis(context: dict[str, Any]) -> str:
    analysis = context.get("analysis")
    if analysis:
        verdict = _analysis_verdict(analysis)
        return (
            f"**Your latest analysis is loaded.** {verdict[:320]}\n\n"
            "**How to use it:**\n"
            "- take one trigger rated 4–5 and move it into your next hook;\n"
            "- do not copy the topic — copy the mechanic: contrast, a number, personal context;\n"
            "- make the ending point to one action, not three.\n\n"
            "Send me a new post and its metrics if you want a focused review."
        )
    return (
        "**The analyzer explains why a post worked.**\n\n"
        "1. Open **Analyzer**.\n"
        "2. Paste the post text and metrics: views, likes, comments, saves, shares.\n"
        "3. Click **Analyze post**.\n\n"
        "Engagement, save rate and share rate are calculated in Python. The model does not "
        "invent numbers; it explains the mechanics and suggests 3 adaptation ideas."
    )


def _ru_navigation(context: dict[str, Any]) -> str:
    voice_step = (
        "профиль уже есть — сразу переходи к контент-заводу"
        if context.get("voice")
        else "начни с «Голоса бренда»"
    )
    return (
        "**Карта приложения:**\n"
        "- **Главная** — статус, последние генерации и быстрый вход в модули.\n"
        "- **Голос бренда** — 3–5 постов → профиль тона и лексики.\n"
        "- **Контент-завод** — идея → хуки, Reels, посты и карусель.\n"
        "- **Анализатор** — пост и цифры → разбор триггеров и идеи адаптации.\n"
        "- **AI-ассистент** — этот чат: навигация, стратегия и голосовые вопросы.\n"
        "- **Настройки** — провайдер, ключ, модель и демо-режим.\n\n"
        f"**Твой маршрут:** {voice_step}, затем собери пак и разбери один удачный пост конкурента."
    )


def _en_navigation(context: dict[str, Any]) -> str:
    voice_step = (
        "your profile is ready, so go straight to the content factory"
        if context.get("voice")
        else "start with **Brand voice**"
    )
    return (
        "**App map:**\n"
        "- **Home** — status, recent generations and quick access to every module.\n"
        "- **Brand voice** — 3–5 posts → a reusable tone and vocabulary profile.\n"
        "- **Content factory** — one idea → hooks, a Reels script, posts and a carousel.\n"
        "- **Analyzer** — a post plus metrics → trigger breakdown and adaptation ideas.\n"
        "- **AI assistant** — this chat: navigation, strategy and voice questions.\n"
        "- **Settings** — provider, key, model and demo mode.\n\n"
        f"**Your route:** {voice_step}, then build a pack and analyze one strong competitor post."
    )


def _ru_promotion(context: dict[str, Any]) -> str:
    content = context.get("content")
    anchor = _first_hook(content) if content else "одна конкретная ошибка или наблюдение"
    return (
        "**План на 7 дней без перегруза:**\n"
        "1. **Reels** — один сценарий по последнему паку. Первые 3 секунды: конкретная ошибка.\n"
        "2. **Пост** — личная история + один вывод. Не повторяй Reels дословно.\n"
        "3. **Карусель** — 5 слайдов: проблема, причина, 3 шага, вывод, призыв.\n"
        "4. **Разбор** — посмотри, что дало сохранения, и повтори механику.\n"
        "5. **Диалог** — задай один вопрос в сторис и собери темы для следующей недели.\n\n"
        f"**Точка старта:** «{anchor[:180]}»\n\n"
        "Не гонись за охватом на каждом посте. Один сильный материал в неделю даёт больше, "
        "чем пять нейтральных."
    )


def _en_promotion(context: dict[str, Any]) -> str:
    content = context.get("content")
    anchor = _first_hook(content) if content else "one concrete mistake or observation"
    return (
        "**A 7-day plan without overload:**\n"
        "1. **Reels** — one script from your latest pack. First 3 seconds: a concrete mistake.\n"
        "2. **Post** — a personal story + one takeaway. Do not repeat the Reels word for word.\n"
        "3. **Carousel** — 5 slides: problem, reason, 3 steps, takeaway, CTA.\n"
        "4. **Review** — see what drove saves and repeat that mechanic.\n"
        "5. **Conversation** — ask one question in stories and collect next week's topics.\n\n"
        f"**Starting point:** “{anchor[:180]}”\n\n"
        "Do not chase reach on every post. One strong piece a week beats five neutral ones."
    )


def _ru_settings(context: dict[str, Any]) -> str:
    return (
        "**Подключение модели:**\n"
        "1. Открой «Настройки».\n"
        "2. Выбери OpenAI, OpenRouter или Gemini.\n"
        "3. Вставь ключ и нажми «Проверить подключение».\n"
        "4. Выключи демо-режим и сохрани настройки в `.env`.\n\n"
        "**Про голос:** распознавание речи работает через Whisper у OpenAI или через "
        "мультимодальный Gemini. Для OpenRouter голосовой ввод недоступен, но озвучка "
        "ответов пойдёт через edge-tts. Ключ хранится только локально."
    )


def _en_settings(context: dict[str, Any]) -> str:
    return (
        "**Connecting a model:**\n"
        "1. Open **Settings**.\n"
        "2. Pick OpenAI, OpenRouter or Gemini.\n"
        "3. Paste the key and click **Test connection**.\n"
        "4. Turn demo mode off and save to `.env`.\n\n"
        "**About voice:** speech recognition uses OpenAI Whisper or multimodal Gemini. "
        "With OpenRouter voice input is unavailable, but spoken answers still work via "
        "edge-tts. Your key stays local."
    )


def _ru_voice_output(context: dict[str, Any]) -> str:
    return (
        "**Озвучка ответов.** Включи переключатель «Озвучивать ответы голосом» под полем "
        "чата. Сначала используется OpenAI TTS (`tts-1`, голос `nova`). Если выбран "
        "OpenRouter или Gemini, автоматически включается edge-tts с русским нейроголосом. "
        "Плеер появится под ответом и запустится сам.\n\n"
        "**Голосовой вопрос.** Нажми на микрофон, запиши вопрос и останови запись. "
        "В демо-режиме распознавание недоступно, потому что оно требует внешнего API."
    )


def _en_voice_output(context: dict[str, Any]) -> str:
    return (
        "**Spoken answers.** Turn on **Speak answers aloud** under the chat input. "
        "The app first uses OpenAI TTS (`tts-1`, voice `nova`). With OpenRouter or Gemini "
        "it falls back to edge-tts automatically. The player appears under the answer and "
        "starts playing.\n\n"
        "**Voice question.** Click the microphone, record your question and stop. "
        "Demo mode cannot transcribe audio because that requires an external API."
    )


def _ru_fallback(context: dict[str, Any]) -> str:
    return (
        f"Я вижу контекст: {_context_line_ru(context)}.\n\n"
        "**Могу помочь в трёх направлениях:**\n"
        "- **Навигация** — где что находится и в каком порядке проходить шаги.\n"
        "- **Контент** — хук, сценарий Reels, пост, карусель, план на неделю.\n"
        "- **Аналитика** — почему пост сработал и что перенести в свой блог.\n\n"
        "Напиши, что хочешь сделать: «собери план на неделю», «усиль последний хук» "
        "или «объясни, где посмотреть сохранения»."
    )


def _en_fallback(context: dict[str, Any]) -> str:
    return (
        f"Current context: {_context_line_en(context)}.\n\n"
        "**I can help in three directions:**\n"
        "- **Navigation** — what lives where and which order to use.\n"
        "- **Content** — a hook, Reels script, post, carousel or weekly plan.\n"
        "- **Analytics** — why a post worked and what to move into your blog.\n\n"
        "Tell me what you want to do: “plan my week”, “sharpen the latest hook” "
        "or “show me where saves are”."
    )


def demo_assistant_reply(question: str, language: str, context: dict[str, Any]) -> str:
    """Return a useful scripted answer with real app context, without any API call."""
    q = (question or "").strip()
    if language == "en":
        if _has(q, "hello", "hi ", "hey"):
            return (
                f"Hi! I am your AI producer and app guide. Current context: {_context_line_en(context)}.\n\n"
                "Ask me where to start, how to improve a hook, or what to do with your latest pack."
            )
        if _has(q, "tts", "speak", "voice answer", "audio answer", "microphone", "voice input"):
            return _en_voice_output(context)
        if _has(q, "navigate", "navigation", "where is", "where do", "where to start", "get started", "page", "button", "interface", "site"):
            return _en_navigation(context)
        if _has(q, "brand voice", "tone", "style", "voice profile"):
            return _en_voice(context)
        if _has(q, "carousel", "slide"):
            return _en_content(context)
        if _has(q, "hook", "reels", "script", "content pack", "pack", "content factory"):
            return _en_content(context)
        if _has(q, "analy", "metric", "engagement", "save rate", "reach", "views", "competitor", "latest post"):
            return _en_analysis(context)
        if _has(q, "setting", "api", "key", "openai", "gemini", "openrouter", "model"):
            return _en_settings(context)
        if _has(q, "promot", "grow", "audience", "plan", "strategy", "week", "sell"):
            return _en_promotion(context)
        return _en_fallback(context)

    if _has(q, "привет", "здравств", "добрый"):
        return (
            f"Привет! Я твой AI-продюсер и гид по приложению. Контекст: {_context_line_ru(context)}.\n\n"
            "Спроси, с чего начать, как усилить хук или что делать с последним паком."
        )
    if _has(q, "озвуч", "tts", "голосовой ответ", "аудио", "микрофон", "голосовой вопрос"):
        return _ru_voice_output(context)
    if _has(q, "навигац", "где", "как найти", "с чего начать", "страниц", "кнопк", "интерфейс", "сайт", "перейти"):
        return _ru_navigation(context)
    if _has(q, "голос бренда", "тон", "стил", "профиль бренда"):
        return _ru_voice(context)
    if _has(q, "карусел", "слайд"):
        return _ru_content(context)
    if _has(q, "хук", "reels", "рилс", "сценар", "контент-пак", "контент завод", "пак"):
        return _ru_content(context)
    if _has(q, "анализ", "метрик", "вовлеч", "сохран", "охват", "просмотр", "конкурент", "последний пост", "последнем посте"):
        return _ru_analysis(context)
    if _has(q, "настро", "api", "ключ", "openai", "gemini", "openrouter", "модель"):
        return _ru_settings(context)
    if _has(q, "продвиж", "рост", "аудитор", "план", "стратег", "недел", "продаж"):
        return _ru_promotion(context)
    return _ru_fallback(context)
