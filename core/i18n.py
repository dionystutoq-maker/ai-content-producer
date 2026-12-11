"""Tiny two-language UI layer (RU / EN) without extra dependencies."""

from __future__ import annotations

import streamlit as st

from core.storage.json_store import read_json, write_json
from core.storage.paths import APP_SETTINGS_PATH

TEXTS: dict[str, tuple[str, str]] = {
    # App / navigation
    "app.name": ("AI Content & Reels Producer", "AI Content & Reels Producer"),
    "app.tagline": (
        "Студия контента, которая звучит как ты",
        "A content studio that sounds like you",
    ),
    "nav.home": ("Главная", "Home"),
    "nav.brand_voice": ("Голос бренда", "Brand voice"),
    "nav.content_factory": ("Контент-завод", "Content factory"),
    "nav.analyzer": ("Анализатор", "Analyzer"),
    "nav.assistant": ("AI-ассистент", "AI assistant"),
    "nav.settings": ("Настройки", "Settings"),
    # Sidebar
    "sidebar.language": ("Язык интерфейса", "Interface language"),
    "sidebar.status": ("Статус", "Status"),
    "sidebar.demo": ("Демо-режим", "Demo mode"),
    "sidebar.voice": ("Голос бренда", "Brand voice"),
    "sidebar.voice_saved": ("Профиль сохранён", "Profile saved"),
    "sidebar.voice_missing": ("Профиль не создан", "No profile yet"),
    "sidebar.quick_title": ("Быстрые вопросы", "Quick questions"),
    "sidebar.settings": ("Настройки API", "API settings"),
    # Common
    "common.demo_note": (
        "Демо-режим: API-ключ не нужен. Ответы собираются локально и показывают, как работает инструмент.",
        "Demo mode: no API key needed. Responses are generated locally to show how the tool works.",
    ),
    "common.demo_output": (
        "Это демо-пример. Подключи ключ в настройках, чтобы получить генерацию под твой контекст.",
        "This is a demo sample. Add an API key in settings to generate content for your real context.",
    ),
    "common.open_settings": ("Открыть настройки", "Open settings"),
    "common.download_md": ("Скачать .md", "Download .md"),
    "common.error": ("Ошибка", "Error"),
    "common.language_of_content": ("Язык контента", "Content language"),
    "common.saved_history": ("Сохранено в историю", "Saved to history"),
    "common.open": ("Открыть", "Open"),
    "common.optional": ("необязательно", "optional"),
    "common.cancel": ("Отмена", "Cancel"),
    # Home
    "home.hero_eyebrow": ("AI CONTENT STUDIO", "AI CONTENT STUDIO"),
    "home.hero_title": (
        "Студия контента, которая звучит как ты",
        "A content studio that sounds like you",
    ),
    "home.hero_subtitle": (
        "От сырой мысли до Reels, поста и карусели — в твоём стиле, с AI-продюсером рядом.",
        "From a raw idea to a Reels script, post and carousel — in your voice, with an AI producer by your side.",
    ),
    "home.chips_title": ("Идеи для старта", "Ideas to start"),
    "home.chip_1_label": ("Узкая аудитория", "Narrow audience"),
    "home.chip_1_text": ("Почему экспертам выгодно писать для немногих", "Why experts should write for the few"),
    "home.chip_1_idea": (
        "Почему экспертам выгодно писать для узкой аудитории, а не для всех сразу",
        "Why experts should write for a narrow audience instead of everyone",
    ),
    "home.chip_2_label": ("Охваты vs глубина", "Reach vs depth"),
    "home.chip_2_text": ("История про отказ от погони за цифрами", "A story about stopping the chase for numbers"),
    "home.chip_2_idea": (
        "Почему я перестал гнаться за охватами и начал писать для ста человек",
        "Why I stopped chasing reach and started writing for a hundred people",
    ),
    "home.chip_3_label": ("Система контента", "Content system"),
    "home.chip_3_text": ("Как выпускать регулярно без выгорания", "How to publish consistently without burnout"),
    "home.chip_3_idea": (
        "Три шага, которые помогают регулярно выпускать контент без выгорания",
        "Three steps that help you publish consistently without burnout",
    ),
    "home.title": (
        "Студия контента, которая звучит как ты",
        "A content studio that sounds like you",
    ),
    "home.subtitle": (
        "От сырой мысли до готового Reels, поста и карусели — в твоём стиле.",
        "From a raw idea to a finished Reels script, post and carousel — in your voice.",
    ),
    "home.card_voice_title": ("1. Голос бренда", "1. Brand voice"),
    "home.card_voice_text": (
        "Загрузи 3–5 лучших постов. ИИ извлечёт тон, лексику и подачу в переиспользуемый профиль.",
        "Load 3–5 of your best posts. AI extracts tone, vocabulary and delivery into a reusable profile.",
    ),
    "home.card_factory_title": ("2. Контент-завод", "2. Content factory"),
    "home.card_factory_text": (
        "Одна идея — три хука, сценарий Reels, пост для Instagram/Telegram и карусель.",
        "One idea — three hooks, a Reels script, an Instagram/Telegram post and a carousel.",
    ),
    "home.card_analyzer_title": ("3. Анализатор", "3. Analyzer"),
    "home.card_analyzer_text": (
        "Вставь удачный пост и цифры. Получи разбор триггеров и три идеи адаптации.",
        "Paste a successful post and its metrics. Get a trigger breakdown and three adaptation ideas.",
    ),
    "home.card_assistant_title": ("4. AI-ассистент", "4. AI assistant"),
    "home.card_assistant_text": (
        "Чат с AI-продюсером: навигация по сайту, стратегия, голосовые вопросы и озвучка ответов.",
        "Chat with an AI producer: app navigation, strategy, voice questions and spoken answers.",
    ),
    "home.card_settings_title": ("5. Подключение", "5. Connection"),
    "home.card_settings_text": (
        "OpenAI, OpenRouter или Gemini. Ключ хранится локально в .env, демо-режим работает без ключа.",
        "OpenAI, OpenRouter or Gemini. The key is stored locally in .env; demo mode works without one.",
    ),
    "home.recent_title": ("Последние генерации", "Recent generations"),
    "home.recent_empty": (
        "Пока пусто. Сгенерируй первый контент-пак — история появится здесь.",
        "Nothing yet. Generate your first content pack and history will appear here.",
    ),
    "home.kind.content": ("Контент-пак", "Content pack"),
    "home.kind.analysis": ("Разбор поста", "Post analysis"),
    "home.kind.brand_voice": ("Голос бренда", "Brand voice"),
    "home.how_title": ("Как это работает", "How it works"),
    "home.step1": (
        "Собери профиль бренда — один раз.",
        "Build your brand profile once.",
    ),
    "home.step2": (
        "Приноси сырые идеи и получай готовые форматы.",
        "Bring raw ideas and get ready-to-publish formats.",
    ),
    "home.step3": (
        "Разбирай успешные посты и забирай их механику.",
        "Analyze successful posts and reuse their mechanics.",
    ),
    # Brand voice
    "bv.title": ("Профиль бренда", "Brand voice profile"),
    "bv.subtitle": (
        "Загрузи 3–5 своих лучших постов — ИИ извлечёт стиль, лексику и подачу.",
        "Load 3–5 of your best posts — AI extracts your style, vocabulary and delivery.",
    ),
    "bv.samples_title": ("Примеры постов", "Post samples"),
    "bv.sample_label": ("Пост {n}", "Post {n}"),
    "bv.sample_placeholder": ("Вставь текст поста целиком…", "Paste the full post text…"),
    "bv.extract": ("Извлечь голос бренда", "Extract brand voice"),
    "bv.extracting": ("Анализирую стиль…", "Analyzing your style…"),
    "bv.need_three": (
        "Нужно минимум 3 непустых поста (сейчас {count}).",
        "At least 3 non-empty posts are required (now {count}).",
    ),
    "bv.too_short": (
        "Посты №{nums} слишком короткие — нужно хотя бы 60 символов.",
        "Posts #{nums} are too short — at least 60 characters each.",
    ),
    "bv.result_title": ("Карточка стиля", "Style card"),
    "bv.style_card": ("Инструкция для копирайтера (можно править)", "Writer instructions (editable)"),
    "bv.style_card_help": (
        "Этот текст вставляется в каждый запрос. Правь смело: чем конкретнее, тем лучше.",
        "This text is injected into every request. Edit freely: the more specific, the better.",
    ),
    "bv.save": ("Сохранить профиль", "Save profile"),
    "bv.saved": ("Голос бренда сохранён", "Brand voice saved"),
    "bv.current_title": ("Сохранённый профиль", "Saved profile"),
    "bv.updated": ("Обновлён", "Updated"),
    "bv.samples_count": ("Постов в основе", "Source posts"),
    "bv.source": ("Источник", "Source"),
    "bv.new_analysis": ("Извлечь новый профиль", "Extract a new profile"),
    "bv.clear": ("Удалить профиль", "Delete profile"),
    "bv.clear_confirm": (
        "Точно удалить? Нажми ещё раз для подтверждения.",
        "Delete for sure? Click again to confirm.",
    ),
    "bv.cleared": ("Профиль удалён", "Profile deleted"),
    "bv.field_tone": ("Тон", "Tone"),
    "bv.field_syntax": ("Синтаксис и ритм", "Syntax and rhythm"),
    "bv.field_lexicon": ("Лексика", "Vocabulary"),
    "bv.field_avoid": ("Чего избегать", "What to avoid"),
    "bv.field_humor": ("Юмор", "Humor"),
    "bv.field_emoji": ("Эмодзи", "Emoji"),
    "bv.field_hooks": ("Типовые зацепки", "Hook patterns"),
    "bv.field_cta": ("Призыв к действию", "Call to action"),
    "bv.field_structure": ("Структура", "Structure"),
    "bv.field_exemplars": ("Фрагменты-образцы", "Exemplar fragments"),
    "bv.no_profile": (
        "Профиль ещё не создан. Все тексты пока будут звучать нейтрально.",
        "No profile yet. All generated texts will sound neutral for now.",
    ),
    "bv.download_json": ("Скачать JSON", "Download JSON"),
    "bv.tips": (
        "Совет: бери посты, которые реально принесли отклик — так стиль будет честным.",
        "Tip: use posts that actually performed well — that keeps the voice honest.",
    ),
    # Content factory
    "cf.title": ("Контент-завод", "Content factory"),
    "cf.subtitle": (
        "Одна сырая мысль → хуки, сценарий Reels, пост и карусель.",
        "One raw idea → hooks, a Reels script, a post and a carousel.",
    ),
    "cf.idea": ("Идея или расшифровка голосового", "Idea or voice-message transcript"),
    "cf.idea_placeholder": (
        "Например: почему я перестал гнаться за охватами и начал писать для 100 человек…",
        "For example: why I stopped chasing reach and started writing for 100 people…",
    ),
    "cf.audience": ("Аудитория", "Audience"),
    "cf.audience_placeholder": (
        "Кому это: начинающие эксперты, мамы в декрете…",
        "Who it is for: beginner experts, new parents…",
    ),
    "cf.platform": ("Платформа", "Platform"),
    "cf.goal": ("Цель", "Goal"),
    "cf.cta": ("Тип призыва", "CTA type"),
    "cf.use_voice": ("Использовать голос бренда", "Use brand voice"),
    "cf.use_voice_help": (
        "Профиль не создан — тексты будут нейтральными.",
        "No profile yet — texts will stay neutral.",
    ),
    "cf.generate": ("Сгенерировать пак", "Generate pack"),
    "cf.regenerate": ("Перегенерировать всё", "Regenerate everything"),
    "cf.regenerate_hooks": ("Другие хуки", "Different hooks"),
    "cf.generating": ("Собираю контент-пак…", "Building your content pack…"),
    "cf.need_idea": ("Опиши идею хотя бы в 10 символах.", "Describe the idea in at least 10 characters."),
    "cf.result_title": ("Результат", "Result"),
    "cf.angle": ("Угол подачи", "Angle"),
    "cf.tab_hooks": ("Хуки", "Hooks"),
    "cf.tab_reels": ("Reels", "Reels"),
    "cf.tab_post": ("Пост", "Post"),
    "cf.tab_carousel": ("Карусель", "Carousel"),
    "cf.mechanic": ("Механика", "Mechanic"),
    "cf.why": ("Почему работает", "Why it works"),
    "cf.duration": ("Длительность", "Duration"),
    "cf.seconds": ("{n} сек", "{n} sec"),
    "cf.music": ("Музыка", "Music"),
    "cf.cta_label": ("Призыв к действию", "Call to action"),
    "cf.scene_visual": ("Визуал", "Visual"),
    "cf.scene_voice": ("Озвучка", "Voiceover"),
    "cf.scene_text": ("Текст на экране", "On-screen text"),
    "cf.instagram": ("Instagram", "Instagram"),
    "cf.telegram": ("Telegram", "Telegram"),
    "cf.hashtags": ("Хэштеги", "Hashtags"),
    "cf.slide": ("Слайд {n}", "Slide {n}"),
    "cf.slide_visual": ("Визуал слайда", "Slide visual"),
    "cf.download": ("Скачать пак .md", "Download pack .md"),
    "cf.no_voice": (
        "Сначала собери профиль бренда — тогда контент зазвучит как ты.",
        "Build your brand profile first so the content sounds like you.",
    ),
    "cf.regenerated": ("Хуки обновлены", "Hooks refreshed"),
    "cf.demo_note": (
        "Демо-пак собран локально. Подключи API-ключ, чтобы получить уникальные тексты.",
        "This demo pack was built locally. Add an API key to get unique texts.",
    ),
    "cf.preview_title": ("Что получится", "What you get"),
    "cf.preview_text": (
        "3 хука, сценарий Reels по сценам, два поста и карусель на 6 слайдов.",
        "3 hooks, a scene-by-scene Reels script, two posts and a 6-slide carousel.",
    ),
    # Analyzer
    "an.title": ("Анализатор постов", "Post analyzer"),
    "an.subtitle": (
        "Разбери, почему пост сработал, и забери механику в свой блог.",
        "Understand why a post worked and bring the mechanic into your own blog.",
    ),
    "an.post": ("Текст поста", "Post text"),
    "an.post_placeholder": ("Вставь пост целиком…", "Paste the full post…"),
    "an.platform": ("Платформа", "Platform"),
    "an.author": ("Чей пост", "Whose post"),
    "an.mine": ("Мой", "Mine"),
    "an.competitor": ("Конкурента", "Competitor's"),
    "an.metrics": ("Показатели", "Metrics"),
    "an.views": ("Просмотры / охват", "Views / reach"),
    "an.likes": ("Лайки", "Likes"),
    "an.comments": ("Комментарии", "Comments"),
    "an.saves": ("Сохранения", "Saves"),
    "an.shares": ("Репосты", "Shares"),
    "an.er": ("Вовлечённость", "Engagement"),
    "an.save_rate": ("Сохранения", "Save rate"),
    "an.share_rate": ("Репосты", "Share rate"),
    "an.metrics_hint": (
        "Проценты считаются автоматически от просмотров.",
        "Percentages are calculated automatically from views.",
    ),
    "an.analyze": ("Разобрать пост", "Analyze post"),
    "an.analyzing": ("Разбираю механику…", "Analyzing the mechanics…"),
    "an.need_post": ("Вставь текст поста (минимум 50 символов).", "Paste the post text (at least 50 characters)."),
    "an.result_title": ("Разбор", "Analysis"),
    "an.verdict": ("Вердикт", "Verdict"),
    "an.why": ("Почему сработало", "Why it worked"),
    "an.triggers": ("Психологические триггеры", "Psychological triggers"),
    "an.strength": ("Сила", "Strength"),
    "an.metrics_reading": ("Что говорят цифры", "What the numbers say"),
    "an.structure": ("Структура", "Structure"),
    "an.ideas": ("3 идеи адаптации", "3 adaptation ideas"),
    "an.idea_format": ("Формат", "Format"),
    "an.idea_why": ("Почему зайдёт", "Why it fits"),
    "an.avoid": ("Чего не копировать", "What not to copy"),
    "an.download": ("Скачать разбор .md", "Download analysis .md"),
    "an.history_saved": ("Разбор сохранён в историю", "Analysis saved to history"),
    "an.demo_note": (
        "Демо-разбор построен на твоём тексте и цифрах локальным шаблоном.",
        "This demo analysis is built from your text and numbers with a local template.",
    ),
    # AI assistant
    "as.title": ("AI-ассистент", "AI assistant"),
    "as.subtitle": (
        "AI-продюсер и гид по приложению: персональные советы, навигация и голос.",
        "AI producer and app guide: personal advice, navigation and voice.",
    ),
    "as.chat_placeholder": (
        "Спроси про контент, стратегию или приложение…",
        "Ask about content, strategy or the app…",
    ),
    "as.record": ("Голосовой вопрос", "Voice question"),
    "as.record_help": (
        "Запиши вопрос — распознаем через Whisper или Gemini.",
        "Record a question — transcribed with Whisper or Gemini.",
    ),
    "as.tts": ("Озвучивать ответы голосом", "Speak answers aloud"),
    "as.tts_help": (
        "OpenAI TTS, при недоступности — edge-tts.",
        "OpenAI TTS, with an edge-tts fallback.",
    ),
    "as.clear": ("Очистить диалог", "Clear chat"),
    "as.cleared": ("История диалога очищена", "Chat history cleared"),
    "as.thinking": ("AI-продюсер думает…", "The AI producer is thinking…"),
    "as.transcribing": ("Распознаю запись…", "Transcribing the recording…"),
    "as.demo_voice": (
        "В демо-режиме голосовой ввод недоступен: для распознавания нужен OpenAI или Gemini. "
        "Напиши вопрос текстом.",
        "Voice input is unavailable in demo mode: transcription needs OpenAI or Gemini. "
        "Type your question.",
    ),
    "as.stt_unavailable": (
        "Голосовой ввод недоступен для выбранного провайдера. Переключись на OpenAI или Gemini.",
        "Voice input is unavailable for the selected provider. Switch to OpenAI or Gemini.",
    ),
    "as.stt_failed": (
        "Не удалось распознать запись: {detail}",
        "Could not transcribe the recording: {detail}",
    ),
    "as.tts_generating": ("Озвучиваю ответ…", "Generating spoken audio…"),
    "as.tts_failed": (
        "Не удалось озвучить ответ: {detail}",
        "Could not generate speech: {detail}",
    ),
    "as.tts_source": ("Озвучка: {source}", "Audio: {source}"),
    "as.tts_source_openai": ("OpenAI TTS", "OpenAI TTS"),
    "as.tts_source_edge": ("edge-tts", "edge-tts"),
    "as.error_reply": (
        "Не удалось получить ответ. Проверь ключ и подключение — или включи демо-режим.",
        "Could not get an answer. Check the key and connection — or switch demo mode on.",
    ),
    "as.empty_title": ("С чего начать", "Where to start"),
    "as.empty_text": (
        "Спроси про навигацию, последний контент-пак или план на неделю. "
        "Я вижу твой профиль стиля и последние генерации.",
        "Ask about navigation, your latest content pack or a weekly plan. "
        "I can see your brand voice and recent generations.",
    ),
    "as.context_title": ("Контекст агента", "Agent context"),
    "as.context_voice": ("Голос бренда", "Brand voice"),
    "as.context_content": ("Последний пак", "Latest pack"),
    "as.context_analysis": ("Последний разбор", "Latest analysis"),
    "as.context_yes": ("есть", "ready"),
    "as.context_no": ("нет", "none"),
    "as.quick_hooks": ("Идеи хуков для Reels", "Reels hook ideas"),
    "as.quick_plan": ("План на неделю", "Plan my week"),
    "as.quick_voice": ("Усилить голос бренда", "Sharpen my brand voice"),
    "as.quick_nav": ("Где что находится?", "Where is everything?"),
    "as.quick_last": ("Что улучшить в последнем паке?", "Improve the latest pack"),
    "as.prompt_hooks": (
        "Дай 5 идей хуков для Reels по моей теме",
        "Give me 5 Reels hook ideas for my topic",
    ),
    "as.prompt_plan": (
        "Собери план контента на неделю",
        "Build my content plan for the week",
    ),
    "as.prompt_voice": (
        "Как усилить голос бренда?",
        "How can I sharpen my brand voice?",
    ),
    "as.prompt_nav": (
        "Где что находится в приложении?",
        "Where is everything in the app?",
    ),
    "as.prompt_last": (
        "Что улучшить в последнем паке?",
        "What should I improve in the latest pack?",
    ),
    # Settings
    "set.title": ("Настройки", "Settings"),
    "set.subtitle": (
        "Подключи модель или работай в демо-режиме без ключа.",
        "Connect a model or work in demo mode without a key.",
    ),
    "set.demo": ("Демо-режим", "Demo mode"),
    "set.demo_help": (
        "Без API-ключа. Ответы собираются локально и подходят для знакомства с интерфейсом.",
        "No API key. Responses are generated locally and are great for exploring the interface.",
    ),
    "set.provider": ("Провайдер", "Provider"),
    "set.key": ("API-ключ", "API key"),
    "set.key_saved": ("Сохранён: {masked}", "Saved: {masked}"),
    "set.key_missing": ("Ключ не сохранён", "No key saved"),
    "set.key_placeholder": ("Вставь новый ключ, чтобы заменить сохранённый", "Paste a new key to replace the saved one"),
    "set.key_kept": (
        "Оставь поле пустым, чтобы не менять сохранённый ключ.",
        "Leave the field empty to keep the saved key.",
    ),
    "set.model": ("Модель", "Model"),
    "set.model_help": ("Оставь пустым для дефолтной модели провайдера.", "Leave empty to use the provider default."),
    "set.temperature": ("Температура", "Temperature"),
    "set.temperature_help": ("Ниже — стабильнее, выше — креативнее.", "Lower is steadier, higher is more creative."),
    "set.test": ("Проверить подключение", "Test connection"),
    "set.testing": ("Проверяю…", "Testing…"),
    "set.test_ok": ("Подключение работает", "Connection works"),
    "set.test_fail": ("Не удалось подключиться: {detail}", "Connection failed: {detail}"),
    "set.save": ("Сохранить в .env", "Save to .env"),
    "set.saved": ("Настройки сохранены в .env", "Settings saved to .env"),
    "set.env_path": ("Файл настроек", "Settings file"),
    "set.security": (
        "Ключ хранится только локально в .env. Файл исключён из git и никуда не отправляется.",
        "The key is stored locally in .env only. The file is git-ignored and never sent anywhere else.",
    ),
    "set.status": ("Текущий статус", "Current status"),
    "set.active": ("Активно", "Active"),
    "set.inactive": ("Не настроено", "Not configured"),
    "set.demo_active": ("Демо-режим включён", "Demo mode is on"),
    "set.live_active": ("{provider} · {model}", "{provider} · {model}"),
    "set.provider_keys_hint": (
        "Ключи разных провайдеров хранятся отдельно — можно переключаться без потери.",
        "Keys for different providers are stored separately, so you can switch without losing them.",
    ),
    # Options
    "opt.platform.instagram": ("Instagram", "Instagram"),
    "opt.platform.telegram": ("Telegram", "Telegram"),
    "opt.platform.tiktok": ("TikTok", "TikTok"),
    "opt.platform.youtube_shorts": ("YouTube Shorts", "YouTube Shorts"),
    "opt.goal.reach": ("Охват", "Reach"),
    "opt.goal.saves": ("Сохранения", "Saves"),
    "opt.goal.sales": ("Продажи", "Sales"),
    "opt.goal.authority": ("Экспертность", "Authority"),
    "opt.cta.soft": ("Мягкий", "Soft"),
    "opt.cta.direct": ("Прямой", "Direct"),
    "opt.cta.question": ("Вопрос", "Question"),
    "opt.cta.link_in_bio": ("Ссылка / директ", "Link / DM"),
    "opt.lang.ru": ("Русский", "Russian"),
    "opt.lang.en": ("English", "English"),
    "opt.author.mine": ("Мой", "Mine"),
    "opt.author.competitor": ("Конкурента", "Competitor's"),
    # Providers
    "provider.openai": ("OpenAI", "OpenAI"),
    "provider.openrouter": ("OpenRouter", "OpenRouter"),
    "provider.gemini": ("Google Gemini", "Google Gemini"),
    # Errors
    "err.title": ("Ошибка генерации", "Generation error"),
    "err.no_key": (
        "Для провайдера {provider} не найден API-ключ. Добавь ключ в настройках или включи демо-режим.",
        "No API key found for {provider}. Add a key in settings or switch demo mode on.",
    ),
    "err.generic": (
        "Не удалось получить ответ. Проверь ключ, название модели и подключение.",
        "Could not get a response. Check the key, model name and connection.",
    ),
}


def _load_lang() -> str:
    data = read_json(APP_SETTINGS_PATH, {}) or {}
    lang = data.get("language", "ru")
    return lang if lang in ("ru", "en") else "ru"


def init_lang() -> None:
    if "lang" not in st.session_state:
        st.session_state["lang"] = _load_lang()


def get_lang() -> str:
    return st.session_state.get("lang", "ru")


def set_lang(lang: str) -> None:
    if lang not in ("ru", "en"):
        return
    st.session_state["lang"] = lang
    data = read_json(APP_SETTINGS_PATH, {}) or {}
    data["language"] = lang
    write_json(APP_SETTINGS_PATH, data)


def t(key: str, **kwargs) -> str:
    entry = TEXTS.get(key)
    if entry is None:
        return key
    text = entry[0] if get_lang() == "ru" else entry[1]
    return text.format(**kwargs) if kwargs else text


def option_label(group: str, value: str) -> str:
    key = f"opt.{group}.{value}"
    return t(key)
