import json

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
