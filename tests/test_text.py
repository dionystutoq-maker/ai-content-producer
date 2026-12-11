import pytest

from core.utils.text import parse_json_object, shorten, speech_text


def test_parse_plain_json():
    assert parse_json_object('{"a": 1}') == {"a": 1}


def test_parse_fenced_json():
    raw = '```json\n{"a": [1, 2], "b": "текст"}\n```'
    assert parse_json_object(raw) == {"a": [1, 2], "b": "текст"}


def test_parse_json_with_chatter():
    raw = 'Here is the result: {"ok": true} — done.'
    assert parse_json_object(raw) == {"ok": True}


def test_parse_invalid_raises():
    with pytest.raises(ValueError):
        parse_json_object("no json here")


def test_shorten_keeps_limit():
    assert len(shorten("a " * 100, 20)) <= 20
    assert shorten("short", 20) == "short"


def test_shorten_cuts_at_word_boundary():
    text = "Почему экспертам выгодно писать для узкой аудитории"
    result = shorten(text, 32)
    assert result.endswith("…")
    assert text[len(result) - 1] == " "
    assert len(result) <= 32


def test_speech_text_strips_markdown():
    result = speech_text("## Заголовок\n\n**Жирный** и [ссылка](https://example.com)\n- пункт")
    assert "Заголовок" in result
    assert "Жирный" in result
    assert "ссылка" in result
    assert "##" not in result
    assert "**" not in result
    assert "https://" not in result


def test_speech_text_respects_limit():
    result = speech_text("слово " * 2000, limit=100)
    assert len(result) <= 100
    assert result.endswith("…")
