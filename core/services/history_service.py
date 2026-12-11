"""Generation history stored as JSON plus Markdown."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from core.storage.json_store import read_json, write_json
from core.storage.paths import HISTORY_DIR


def save_entry(
    *,
    kind: str,
    title: str,
    inputs: dict[str, Any],
    output: dict[str, Any],
    meta: dict[str, Any],
    markdown: str,
) -> Path:
    now = datetime.now()
    stem = f"{now.strftime('%Y%m%d_%H%M%S_%f')}_{kind}"
    payload: dict[str, Any] = {
        "created_at": now.isoformat(timespec="seconds"),
        "kind": kind,
        "title": title,
        "inputs": inputs,
        "output": output,
        "meta": meta,
    }
    json_path = HISTORY_DIR / f"{stem}.json"
    write_json(json_path, payload)
    (HISTORY_DIR / f"{stem}.md").write_text(markdown, encoding="utf-8")
    return json_path


def list_recent(limit: int = 5) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for path in sorted(HISTORY_DIR.glob("*.json"), reverse=True)[:limit]:
        data = read_json(path)
        if isinstance(data, dict):
            entries.append(data)
    return entries


def latest_entry(kind: str) -> dict[str, Any] | None:
    """Return the newest saved entry of one kind: ``content`` or ``analysis``."""
    for path in sorted(HISTORY_DIR.glob(f"*_{kind}.json"), reverse=True):
        data = read_json(path)
        if isinstance(data, dict) and data.get("kind") == kind:
            return data
    return None
