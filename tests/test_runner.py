from __future__ import annotations

import pytest
from pydantic import BaseModel, Field

from core.config import Settings
from core.llm import runner
from core.llm.base import LLMError


class Sample(BaseModel):
    title: str
    score: int = Field(ge=0, le=5)


class FakeProvider:
    def __init__(self, answers: list[str]) -> None:
        self.answers = list(answers)
        self.calls: list[dict] = []

    def complete(self, **kwargs) -> str:
        self.calls.append(kwargs)
        return self.answers.pop(0)


def use_provider(monkeypatch, provider: FakeProvider, demo: bool = False) -> None:
    settings = Settings(demo_mode=demo, openai_api_key="test-key")
    monkeypatch.setattr(runner, "load_settings", lambda: settings)
    monkeypatch.setattr(runner, "get_provider", lambda _settings: provider)


def run(**kwargs):
    return runner.run_structured(
        schema=Sample,
        system="system",
        user="user",
        demo_payload={"title": "demo", "score": 1},
        **kwargs,
    )


def test_valid_json_is_validated(monkeypatch):
    provider = FakeProvider(['{"title": "ok", "score": 4}'])
    use_provider(monkeypatch, provider)

    result = run()

    assert result == Sample(title="ok", score=4)
    assert len(provider.calls) == 1
    assert "Required JSON schema" in provider.calls[0]["system"]


def test_invalid_json_is_repaired_once(monkeypatch):
    provider = FakeProvider(["not json", '```json\n{"title": "fixed", "score": 3}\n```'])
    use_provider(monkeypatch, provider)

    result = run()

    assert result.title == "fixed"
    assert len(provider.calls) == 2
    assert provider.calls[1]["user"].startswith("Your previous answer was invalid.")
    assert provider.calls[1]["temperature"] == 0.0


def test_schema_violation_is_repaired(monkeypatch):
    provider = FakeProvider(['{"title": "bad", "score": 9}', '{"title": "good", "score": 5}'])
    use_provider(monkeypatch, provider)

    result = run()

    assert result.score == 5
    assert len(provider.calls) == 2


def test_two_invalid_answers_raise_llm_error(monkeypatch):
    provider = FakeProvider(["nope", "still nope"])
    use_provider(monkeypatch, provider)

    with pytest.raises(LLMError):
        run()

    assert len(provider.calls) == 2


def test_demo_mode_skips_provider(monkeypatch):
    settings = Settings(demo_mode=True)
    monkeypatch.setattr(runner, "load_settings", lambda: settings)

    def fail(_settings):
        raise AssertionError("provider must not be built in demo mode")

    monkeypatch.setattr(runner, "get_provider", fail)

    result = run()

    assert result == Sample(title="demo", score=1)
