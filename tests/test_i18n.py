from __future__ import annotations

import re
from pathlib import Path

from core.i18n import TEXTS
from core.options import AUTHOR_TYPES, CONTENT_LANGUAGES, CTA_TYPES, GOALS, PLATFORMS

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"\{([a-z_][a-z0-9_]*)\}")
CALL = re.compile(r"""(?<![A-Za-z0-9_.])t\(\s*["']([^"']+)["']""")


def ui_sources() -> list[Path]:
    files = [ROOT / "app.py"]
    files += sorted((ROOT / "views").glob("*.py"))
    files += sorted((ROOT / "ui").glob("*.py"))
    return files


def test_every_key_has_two_languages():
    for key, (ru, en) in TEXTS.items():
        assert ru.strip(), key
        assert en.strip(), key
        assert isinstance(key, str) and key


def test_placeholders_match_between_languages():
    for key, (ru, en) in TEXTS.items():
        assert set(PLACEHOLDER.findall(ru)) == set(PLACEHOLDER.findall(en)), key


def test_placeholders_are_formattable():
    for ru, en in TEXTS.values():
        for text in (ru, en):
            names = PLACEHOLDER.findall(text)
            if names:
                text.format(**{name: "x" for name in names})


def test_all_literal_ui_keys_exist():
    used: set[str] = set()
    for path in ui_sources():
        used |= set(CALL.findall(path.read_text(encoding="utf-8")))

    missing = sorted(key for key in used if key not in TEXTS)
    assert not missing, f"Missing translations: {missing}"


def test_dynamic_option_keys_exist():
    groups = {
        "platform": PLATFORMS,
        "goal": GOALS,
        "cta": CTA_TYPES,
        "lang": CONTENT_LANGUAGES,
        "author": AUTHOR_TYPES,
    }
    missing = [
        f"opt.{group}.{value}"
        for group, values in groups.items()
        for value in values
        if f"opt.{group}.{value}" not in TEXTS
    ]
    for provider in ("openai", "openrouter", "gemini"):
        if f"provider.{provider}" not in TEXTS:
            missing.append(f"provider.{provider}")

    assert not missing, f"Missing translations: {missing}"
