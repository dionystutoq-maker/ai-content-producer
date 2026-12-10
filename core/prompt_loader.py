"""Prompt templates loaded from Markdown files."""

from __future__ import annotations

from pathlib import Path

from jinja2 import StrictUndefined, Template

PROMPTS_DIR = Path(__file__).parent / "prompts"


def render_prompt(name: str, **context) -> str:
    path = PROMPTS_DIR / name
    template = Template(path.read_text(encoding="utf-8"), undefined=StrictUndefined)
    return template.render(**context)
