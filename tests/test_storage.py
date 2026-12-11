import json

from core.services.history_service import latest_entry
from core.storage.json_store import read_json, write_json


def test_roundtrip_keeps_unicode(tmp_path):
    path = tmp_path / "nested" / "data.json"
    payload = {"ключ": "значение", "items": [1, 2, 3]}
    write_json(path, payload)
    assert read_json(path) == payload
    raw = path.read_text(encoding="utf-8")
    assert "значение" in raw


def test_missing_file_returns_default(tmp_path):
    assert read_json(tmp_path / "absent.json", {"ok": True}) == {"ok": True}


def test_corrupted_file_returns_default(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{not json", encoding="utf-8")
    assert read_json(path, []) == []


def test_overwrite_is_atomic(tmp_path):
    path = tmp_path / "data.json"
    write_json(path, {"version": 1})
    write_json(path, {"version": 2})
    assert json.loads(path.read_text(encoding="utf-8")) == {"version": 2}


def test_latest_entry_filters_by_kind(tmp_path, monkeypatch):
    from core.services import history_service

    monkeypatch.setattr(history_service, "HISTORY_DIR", tmp_path)
    write_json(tmp_path / "20260101_000001_000001_content.json", {"kind": "content", "title": "old"})
    write_json(tmp_path / "20260102_000001_000001_content.json", {"kind": "content", "title": "new"})
    write_json(tmp_path / "20260103_000001_000001_analysis.json", {"kind": "analysis", "title": "post"})

    assert latest_entry("content")["title"] == "new"
    assert latest_entry("analysis")["title"] == "post"
    assert latest_entry("missing") is None
