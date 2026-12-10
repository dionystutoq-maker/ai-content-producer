"""Storage location helpers."""

from __future__ import annotations

import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("CONTENT_PRODUCER_DATA_DIR") or ROOT_DIR / "data")
HISTORY_DIR = DATA_DIR / "history"

BRAND_VOICE_PATH = DATA_DIR / "brand_voice.json"
BRAND_VOICE_BACKUP_PATH = DATA_DIR / "brand_voice.backup.json"
APP_SETTINGS_PATH = DATA_DIR / "app_settings.json"
ENV_PATH = ROOT_DIR / ".env"


def ensure_dirs() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)


ensure_dirs()
