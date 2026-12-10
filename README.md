# AI Content & Reels Producer

Локальная студия контента для эксперта-блогера: превращает сырую мысль в хуки, сценарий Reels, пост и карусель — в вашем стиле. Написана на **Python + Streamlit**, работает без API-ключа в демо-режиме.

> A local AI content studio for personal blogging. RU/EN interface, demo mode without an API key, OpenAI / OpenRouter / Gemini support.

## Скриншоты

|  |  |
|---|---|
| [![Главная](docs/screenshots/home.png)](docs/screenshots/home.png) | [![Голос бренда](docs/screenshots/brand_voice.png)](docs/screenshots/brand_voice.png) |
| [![Контент-завод](docs/screenshots/content_factory.png)](docs/screenshots/content_factory.png) | [![Анализатор](docs/screenshots/analyzer.png)](docs/screenshots/analyzer.png) |

## Что умеет

1. **Профиль бренда (Tone of Voice).** Загружаете 3–5 своих постов — ИИ извлекает тон, ритм, лексику, эмодзи-политику, типовые зацепки и CTA. Результат сохраняется в `data/brand_voice.json` и вставляется в каждый следующий запрос. Карточку стиля можно отредактировать руками перед сохранением.
2. **Контент-завод.** Из одной идеи или расшифровки голосового собирает полный пак: 3 хука на первые 3 секунды, сценарий Reels по сценам (визуал + озвучка + текст на экране), посты для Instagram и Telegram и карусель на 6 слайдов. Любой пак можно перегенерировать целиком или заменить только хуки.
3. **Анализатор постов.** Вставляете текст успешного поста и метрики — получаете разбор механики, психологические триггеры с цитатами, интерпретацию цифр и 3 идеи адаптации под свой блог. Вовлечённость, save rate и share rate считает Python, а не модель.
4. **Подключение API.** Боковая панель и страница настроек: OpenAI, OpenRouter или Gemini, проверка ключа, сохранение в `.env`. Ключи разных провайдеров хранятся отдельно.

## Демо-режим

Демо включено по умолчанию (`DEMO_MODE=true`), ключ не нужен. Все четыре модуля работают на локальных шаблонах: можно пройти весь путь, посмотреть интерфейс и сохранить результаты в историю. Это удобно для портфолио и для первого знакомства.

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
| `OPENAI_API_KEY` | ключ OpenAI |
| `OPENROUTER_API_KEY` | ключ OpenRouter |
| `GEMINI_API_KEY` | ключ Google Gemini |
| `DEFAULT_MODEL` | своя модель; пусто — дефолт провайдера |
| `TEMPERATURE` | 0.0–1.0 |

Дефолтные модели заданы в `core/config.py` (`gpt-4.1-mini`, `openai/gpt-4.1-mini`, `gemini-2.5-flash`). Модель можно переопределить одной строкой.

## Архитектура

```
app.py                    st.navigation + сайдбар
views/                    страницы: home, brand_voice, content_factory, analyzer, settings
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
  services/               сценарии: голос, контент-пак, анализ, история
  storage/                атомарная запись JSON
  demo_fixtures.py        локальные ответы для демо
  export.py               экспорт в Markdown
ui/                       переиспользуемые компоненты и сайдбар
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
```

Ключевые решения:

- **Структурированный вывод.** Все ответы валидируются Pydantic-схемой. При ошибке JSON делается один repair-запрос. Никакого парсинга свободного текста регулярками.
- **Промпты отдельно от кода.** Файлы в `core/prompts/` рендерятся Jinja2, их можно править без изменения логики.
- **Детерминированная математика.** ER, save rate и share rate считаются в Python; модель только интерпретирует.
- **История.** Каждая генерация сохраняется в `data/history/` парой JSON + Markdown: вход, выход, модель, провайдер.
- **Ретраи.** 429, таймауты и 5xx повторяются с экспоненциальной задержкой (tenacity).
- **Кеш провайдера.** Клиент живёт в памяти процесса, сбрасывается после сохранения настроек.

## Данные и приватность

- Ключи лежат только в локальном `.env`, файл исключён из git.
- `data/brand_voice.json`, `data/app_settings.json` и `data/history/` тоже исключены из git.
- Приложение не отправляет телеметрию, `gatherUsageStats = false`.
- Тексты постов уходят только выбранному провайдеру при генерации.

## Тесты

```bash
uv run pytest -q
uv run ruff check .
uv run python scripts/smoke_app.py     # рендер всех страниц
uv run python scripts/smoke_flows.py   # демо-сценарии: голос, пак, анализ
```

Смоук-тесты используют Streamlit AppTest, не требуют браузера и работают во временной папке данных, поэтому не трогают ваш профиль и историю.

## Дальше

- Генерация обложек и визуалов к карусели.
- Приём голосовых сообщений (Whisper) вместо вставки расшифровки.
- Разбор поста по ссылке: парсинг текста и метрик.
- Несколько профилей бренда под разные проекты.
- Экспорт в PDF / DOCX и контент-план на неделю.
- Учёт токенов и стоимости по каждой генерации.

---

## English summary

**AI Content & Reels Producer** is a local Streamlit app for creators. It extracts a reusable brand voice from 3–5 posts, turns one raw idea into a full content pack (3 hooks, a scene-by-scene Reels script, Instagram/Telegram posts and a carousel), and reverse-engineers successful posts into adaptation ideas. OpenAI, OpenRouter and Gemini are supported. Demo mode works without any API key. All personal data and keys stay local.
