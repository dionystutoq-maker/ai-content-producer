"""Structured generation: JSON parsing, validation and one repair attempt."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from pydantic import BaseModel, ValidationError

from core.config import load_settings
from core.llm.base import LLMError
from core.llm.factory import get_provider
from core.utils.text import parse_json_object


def run_structured[SchemaT: BaseModel](
    *,
    schema: type[SchemaT],
    system: str,
    user: str,
    demo_payload: dict[str, Any] | Callable[[], dict[str, Any]] | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> SchemaT:
    """Generate a validated Pydantic object, or a demo payload in demo mode."""
    settings = load_settings()

    if settings.demo_mode:
        payload = demo_payload() if callable(demo_payload) else demo_payload
        if payload is None:
            raise LLMError("Demo payload is missing for this task.")
        return schema.model_validate(payload)

    provider = get_provider(settings)
    schema_json = json.dumps(schema.model_json_schema(), ensure_ascii=False)
    full_system = (
        f"{system}\n\n"
        "## Required JSON schema\n"
        "Return only a JSON object that validates against this JSON schema. "
        "Keep every required field and respect the constraints.\n"
        f"{schema_json}"
    )
    effective_temperature = settings.temperature if temperature is None else temperature

    raw = provider.complete(
        system=full_system,
        user=user,
        json_mode=True,
        temperature=effective_temperature,
        max_tokens=max_tokens,
    )
    try:
        return schema.model_validate(parse_json_object(raw))
    except (ValueError, ValidationError) as first_error:
        repair = (
            "Your previous answer was invalid.\n"
            f"Validation error:\n{first_error}\n\n"
            f"Previous answer:\n{raw}\n\n"
            "Fix the JSON and return ONLY the corrected JSON object."
        )
        try:
            repaired = provider.complete(
                system=full_system,
                user=repair,
                json_mode=True,
                temperature=0.0,
                max_tokens=max_tokens,
            )
            return schema.model_validate(parse_json_object(repaired))
        except (ValueError, ValidationError) as second_error:
            raise LLMError(
                "The model returned invalid JSON twice. Try another model or press generate again. "
                f"Details: {str(second_error)[:300]}"
            ) from second_error
