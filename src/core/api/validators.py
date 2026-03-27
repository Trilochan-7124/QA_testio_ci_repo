from __future__ import annotations

from typing import Any

from jsonschema import validate


def assert_status_code(actual: int, expected: int) -> None:
    assert actual == expected


def assert_json_schema(payload: dict[str, Any], schema: dict[str, Any]) -> None:
    validate(instance=payload, schema=schema)
