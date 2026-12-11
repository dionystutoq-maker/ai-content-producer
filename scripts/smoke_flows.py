"""Headless interaction smoke test for the three demo scenarios."""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

os.environ["CONTENT_PRODUCER_DATA_DIR"] = tempfile.mkdtemp(prefix="content-producer-flows-")

from streamlit.testing.v1 import AppTest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
APP = str(ROOT / "app.py")

SAMPLES = [
    "Сегодня разобрал, почему большинство советов по контенту не работают. "
    "Проблема не в инструментах, а в последовательности. Сначала цель, потом процесс. "
    "Сохрани этот пост и попробуй один шаг сегодня.",
    "Я перестал гнаться за охватами и начал писать для ста человек. "
    "Оказалось, что глубина важнее ширины. Люди отвечают, когда чувствуют конкретику.",
    "Три вещи, которые я делаю каждую неделю: разбираю один успешный пост, "
    "пишу черновик без редактуры и показываю его пяти людям. Это скучно, но работает.",
]

POST = (
    "Почему я перестал гнаться за охватами. Три года я смотрел на цифры, "
    "которые ничего не значили. Потом оставил одну метрику и начал писать "
    "для ста человек. Сохрани этот пост, если узнал себя."
)


def new_page(page: str) -> AppTest:
    app = AppTest.from_file(APP, default_timeout=120)
    app.run()
    if page != "views/home.py":
        app.switch_page(page)
        app.run()
    return app


def fail(page: str, app: AppTest, label: str) -> bool:
    errors = [str(item.value) for item in app.exception]
    if errors:
        print(f"[FAIL] {page} / {label}")
        for error in errors:
            print(f"  {error}")
        return True
    print(f"[ OK ] {page} / {label}")
    return False


def test_brand_voice() -> bool:
    page = "views/brand_voice.py"
    app = new_page(page)
    for index, sample in enumerate(SAMPLES):
        app.text_area[index].set_value(sample)
    app.button[0].click().run()
    if fail(page, app, "extract"):
        return True
    if not app.session_state["bv_draft"]:
        print("[FAIL] brand voice draft was not created")
        return True
    style_card = app.text_area[-1].value
    app.text_area[-1].set_value(style_card + "\nПроверка правки.")
    app.button[0].click().run()
    if fail(page, app, "save"):
        return True
    if "bv_style_edit" in app.session_state:
        print("[FAIL] draft was not cleared after save")
        return True
    print(f"[ OK ] {page} / saved profile rendered ({len(app.markdown)} blocks)")
    return False


def test_content_factory() -> bool:
    page = "views/content_factory.py"
    app = new_page(page)
    app.text_area[0].set_value("Почему экспертам стоит писать для узкой аудитории")
    app.text_input[0].set_value("начинающие эксперты")
    app.button[0].click().run()
    if fail(page, app, "generate"):
        return True
    if "cf_pack" not in app.session_state:
        print("[FAIL] content pack was not stored")
        return True
    if len(app.tabs) != 4:
        print(f"[FAIL] expected 4 tabs, got {len(app.tabs)}")
        return True
    print(f"[ OK ] content pack generated, tabs: {[tab.label for tab in app.tabs]}")
    return False


def test_analyzer() -> bool:
    page = "views/analyzer.py"
    app = new_page(page)
    app.text_area[0].set_value(POST)
    for index, value in enumerate([12000, 540, 87, 310, 65]):
        app.number_input[index].set_value(value)
    app.button[0].click().run()
    if fail(page, app, "analyze"):
        return True
    if "an_result" not in app.session_state:
        print("[FAIL] analysis result was not stored")
        return True
    print(f"[ OK ] analysis stored ({len(app.markdown)} blocks)")
    return False


def test_assistant() -> bool:
    page = "views/assistant.py"
    app = new_page(page)
    app.chat_input[0].set_value("Где настройки?").run()
    if fail(page, app, "chat"):
        return True
    messages = app.session_state["assistant_messages"]
    if len(messages) < 2:
        print("[FAIL] assistant did not answer")
        return True
    if "Настройки" not in messages[-1]["content"]:
        print("[FAIL] assistant answer did not use the navigation scenario")
        return True

    app.audio_input[0].set_value(("voice.wav", b"RIFF-demo", "audio/wav")).run()
    if fail(page, app, "demo voice"):
        return True
    print(f"[ OK ] {page} / demo chat answered ({len(messages)} messages)")
    return False


def main() -> int:
    failed = False
    failed |= test_brand_voice()
    failed |= test_content_factory()
    failed |= test_analyzer()
    failed |= test_assistant()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
