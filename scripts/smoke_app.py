"""Headless smoke test: render every page and report exceptions."""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

os.environ["CONTENT_PRODUCER_DATA_DIR"] = tempfile.mkdtemp(prefix="content-producer-smoke-")

from streamlit.testing.v1 import AppTest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "views/home.py",
    "views/brand_voice.py",
    "views/content_factory.py",
    "views/analyzer.py",
    "views/assistant.py",
    "views/settings.py",
]


def main() -> int:
    failed = False
    for page in PAGES:
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)
        app.run()
        if page != "views/home.py":
            app.switch_page(page)
            app.run()

        errors = [str(item.value) for item in app.exception]
        if errors:
            failed = True
            print(f"[FAIL] {page}")
            for error in errors:
                print(f"  {error}")
        else:
            print(f"[ OK ] {page} (markdown blocks: {len(app.markdown)}, buttons: {len(app.button)})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
