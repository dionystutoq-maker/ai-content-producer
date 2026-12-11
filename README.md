# AI Content & Reels Producer

Локальная студия контента для эксперта-блогера: превращает сырую мысль в хуки, сценарий Reels, пост и карусель — в вашем стиле. Встроенный AI-продюсер подсказывает по продвижению, ориентирует в приложении и отвечает голосом. Написана на **Python + Streamlit**, работает без API-ключа в демо-режиме.

> A local AI content studio for personal blogging. RU/EN interface, demo mode without an API key, OpenAI / OpenRouter / Gemini support, plus a voice-enabled AI producer and in-app guide.

## Скриншоты

|  |  |
|---|---|
| [![Главная](docs/screenshots/home.png)](docs/screenshots/home.png) | [![Голос бренда](docs/screenshots/brand_voice.png)](docs/screenshots/brand_voice.png) |
| [![Контент-завод](docs/screenshots/content_factory.png)](docs/screenshots/content_factory.png) | [![Анализатор](docs/screenshots/analyzer.png)](docs/screenshots/analyzer.png) |
| [![AI-ассистент](docs/screenshots/assistant.png)](docs/screenshots/assistant.png) |  |

## Что умеет

1. **Профиль бренда (Tone of Voice).** Загружаете 3–5 своих постов — ИИ извлекает тон, ритм, лексику, эмодзи-политику, типовые зацепки и CTA. Результат сохраняется в `data/brand_voice.json` и вставляется в каждый следующий запрос. Карточку стиля можно отредактировать руками перед сохранением.
2. **Контент-завод.** Из одной идеи или расшифровки голосового собирает полный пак: 3 хука на первые 3 секунды, сценарий Reels по сценам (визуал + озвучка + текст на экране), посты для Instagram и Telegram и карусель на 6 слайдов. Любой пак можно перегенерировать целиком или заменить только хуки.
3. **Анализатор постов.** Вставляете текст успешного поста и метрики — получаете разбор механики, психологические триггеры с цитатами, интерпретацию цифр и 3 идеи адаптации под свой блог. Вовлечённость, save rate и share rate считает Python, а не модель.
4. **AI-ассистент.** Чат с AI-продюсером и гидом по приложению: отвечает на вопросы по навигации и продвижению, учитывает сохранённый профиль стиля, последний контент-пак и последний разбор. Есть голосовые вопросы, озвучка ответов и компактные быстрые подсказки в сайдбаре.
5. **Подключение API.** Боковая панель и страница настроек: OpenAI, OpenRouter или Gemini, проверка ключа, сохранение в `.env`. Ключи разных провайдеров хранятся отдельно.

## Демо-режим

Демо включено по умолчанию (`DEMO_MODE=true`), ключ не нужен. Все пять модулей работают на локальных шаблонах: можно пройти весь путь, посмотреть интерфейс и сохранить результаты в историю. AI-ассистент в демо отвечает по заранее подготовленным сценариям с учётом вашего профиля и последних генераций — без обращения к LLM.

## Интерфейс

Визуальный язык — гибрид **Telegram Night Mode** и ленты **Instagram**:

- ночной фон `#0B111E`, карточки и сайдбар из полупрозрачного `#17212B` с матовым стеклом;
- акцентный голубой `#2AABEE`, мягкий белый текст `#F5F5F5`;
- главная кнопка — градиент Instagram (`#833AB4 → #FD1D1D → #F56040`), второстепенные — Telegram-кнопки `#242F3D`;
- сгенерированные посты оформлены как сообщения Telegram / карточки Instagram со встроенной кнопкой копирования;
- поверх интерфейса — интерактивная «AI-галактика» с орбитами, звёздной пылью и значками Telegram, Instagram, YouTube, TikTok и AI-искр. Галактика реагирует на движение мыши, а сверху идёт мягкий снегопад;
- в правом нижнем углу — векторный снеговик в шарфе, который приветственно машет правой рукой-веточкой;
- технические настройки API, модель и температура спрятаны в аккуратный expander в сайдбаре.

## AI-ассистент

Отдельная страница «AI-ассистент» и блок быстрых вопросов в сайдбаре. В чате сохраняется история диалога в `st.session_state`; можно очистить её одной кнопкой.

- **Контекст.** Агент автоматически получает карточку стиля из `data/brand_voice.json`, последний контент-пак и последний разбор из `data/history/`. Поэтому советы привязаны к вашему блогу, а не к абстрактному эксперту.
- **Системный промпт.** Две роли в одном: опытный AI-маркетолог/продюсер и гид по функционалу приложения. Промпт лежит в `core/prompts/assistant_system.md` и рендерится через Jinja2.
- **Голосовой ввод (STT).** Через OpenAI Whisper API, если выбран OpenAI, или через мультимодальный Gemini. Для OpenRouter голосовой ввод недоступен — используйте текст или переключите провайдера. В демо-режиме запись не отправляется в API.
- **Озвучка ответов (TTS).** Переключатель «Озвучивать ответы голосом». Сначала используется OpenAI TTS (`tts-1`, голос `nova`). Если выбран OpenRouter/Gemini или OpenAI TTS недоступен, включается edge-tts: `ru-RU-SvetlanaNeural` для русского и `en-US-AriaNeural` для английского. Плеер `st.audio(..., autoplay=True)` появляется под ответом.
- **Демо.** Ответы строятся локально по сценариям: навигация, хуки, план на неделю, голос бренда, анализ, настройки. Аудио в демо не распознаётся, но озвучка через edge-tts работает.

Аудиозаписи не сохраняются на диск: звук уходит в выбранный STT-провайдер, а озвучка генерируется на лету. edge-tts — бесплатный онлайн-сервис Microsoft, поэтому для него нужен интернет, но не нужен ключ.

## Быстрый старт

Нужен Python 3.12+ и [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run streamlit run app.py
```

Приложение откроется на `http://localhost:8501`.

Без uv:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
streamlit run app.py
```

Для Streamlit Community Cloud: репозиторий подключается целиком, главный файл — `app.py`, зависимости ставятся из `requirements.txt`. Демо-режим работает без секретов.

## Подключение модели

1. Откройте **Настройки**.
2. Выберите провайдера и модель.
3. Вставьте ключ, нажмите **Проверить подключение**, затем **Сохранить в .env**.
4. Выключите демо-режим.

| Переменная | Назначение |
|---|---|
| `DEMO_MODE` | `true` / `false` |
| `LLM_PROVIDER` | `openai`, `openrouter`, `gemini` |
| `OPENAI_API_KEY` | ключ OpenAI (LLM, Whisper STT и TTS) |
| `OPENROUTER_API_KEY` | ключ OpenRouter |
| `GEMINI_API_KEY` | ключ Google Gemini (LLM и мультимодальный STT) |
| `DEFAULT_MODEL` | своя модель; пусто — дефолт провайдера |
| `TEMPERATURE` | 0.0–1.0 |

Дефолтные модели заданы в `core/config.py` (`gpt-4.1-mini`, `openai/gpt-4.1-mini`, `gemini-2.5-flash`). Модель можно переопределить одной строкой. Для голосового ввода и TTS ключ OpenAI не обязателен: STT работает только с OpenAI/Gemini, а озвучка всегда имеет fallback на edge-tts.

## Архитектура

```
app.py                    st.navigation + сайдбар
views/                    страницы: home, brand_voice, content_factory, analyzer, assistant, settings
core/
  config.py               настройки из .env (pydantic-settings)
  schemas.py              Pydantic-схемы всех ответов
  llm/
    base.py               интерфейс провайдера, ошибки, ретраи
    openai_provider.py    OpenAI + OpenRouter
    gemini_provider.py    Gemini
    factory.py            выбор провайдера и кеш
    runner.py             JSON-парсинг, валидация, repair-повтор
  prompts/                промпты отдельными Markdown-файлами
  services/               сценарии: голос, контент-пак, анализ, история, AI-ассистент
  storage/                атомарная запись JSON
  demo_fixtures.py        локальные ответы для демо
  demo_assistant.py       сценарии ответов AI-ассистента в демо
  export.py               экспорт в Markdown
ui/                       переиспользуемые компоненты и сайдбар
  styles.py               ночной glass-интерфейс, галактика, снег и снеговик
  settings_controls.py    общая форма настроек для страницы и сайдбара
data/                     профиль, настройки, история (в git не попадает)
tests/                    unit-тесты без сети
scripts/                  headless smoke-тесты страниц и сценариев
docs/screenshots/         скриншоты интерфейса для README
requirements.txt          зависимости для Streamlit Community Cloud
```

Поток запроса:

```
view → service → prompt_loader → runner → provider → API
                     ↓
              Pydantic-валидация → data/history/*.json + *.md

assistant → brand_voice + latest history → assistant prompt → provider → text
                                                                 ↓
                                                    OpenAI TTS → edge-tts → st.audio
```

Ключевые решения:

- **Структурированный вывод.** Все ответы валидируются Pydantic-схемой. При ошибке JSON делается один repair-запрос. Никакого парсинга свободного текста регулярками.
- **Промпты отдельно от кода.** Файлы в `core/prompts/` рендерятся Jinja2, их можно править без изменения логики.
- **Детерминированная математика.** ER, save rate и share rate считаются в Python; модель только интерпретирует.
- **История.** Каждая генерация сохраняется в `data/history/` парой JSON + Markdown: вход, выход, модель, провайдер.
- **Персональный контекст ассистента.** AI-ассистент читает профиль стиля и последние записи истории, поэтому его советы опираются на ваш блог.
- **Ретраи.** 429, таймауты и 5xx повторяются с экспоненциальной задержкой (tenacity).
- **Кеш провайдера.** Клиент живёт в памяти процесса, сбрасывается после сохранения настроек.

## Данные и приватность

- Ключи лежат только в локальном `.env`, файл исключён из git.
- `data/brand_voice.json`, `data/app_settings.json` и `data/history/` тоже исключены из git.
- Приложение не отправляет телеметрию, `gatherUsageStats = false`.
- Тексты постов уходят только выбранному провайдеру при генерации.
- Голосовые вопросы отправляются в OpenAI Whisper или Gemini только после записи. Озвучка через edge-tts уходит в Microsoft; аудиофайлы на диск не сохраняются.

## Тесты

```bash
uv run pytest -q
uv run ruff check .
uv run python scripts/smoke_app.py     # рендер всех страниц
uv run python scripts/smoke_flows.py   # демо-сценарии: голос, пак, анализ, AI-ассистент
```

Смоук-тесты используют Streamlit AppTest, не требуют браузера и работают во временной папке данных, поэтому не трогают ваш профиль и историю.

## Дальше

- Генерация обложек и визуалов к карусели.
- Локальный офлайн-STT (whisper.cpp) для демо без сети.
- Разбор поста по ссылке: парсинг текста и метрик.
- Несколько профилей бренда под разные проекты.
- Экспорт в PDF / DOCX и контент-план на неделю.
- Учёт токенов и стоимости по каждой генерации.

---

## English summary

**AI Content & Reels Producer** is a local Streamlit app for creators. It extracts a reusable brand voice from 3–5 posts, turns one raw idea into a full content pack (3 hooks, a scene-by-scene Reels script, Instagram/Telegram posts and a carousel), and reverse-engineers successful posts into adaptation ideas. A built-in AI producer and app guide answers in text or voice, reads your brand voice and latest generations, and can speak replies aloud via OpenAI TTS or edge-tts. OpenAI, OpenRouter and Gemini are supported. Demo mode works without any API key. All personal data and keys stay local.
