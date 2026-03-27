from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_json(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def normalize_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(records, key=lambda item: item["id"])


def compare_datasets(actual: list[dict[str, Any]], expected: list[dict[str, Any]]) -> None:
    assert normalize_records(actual) == normalize_records(expected)


def validate_record_count(actual: list[dict[str, Any]], expected_count: int) -> None:
    assert len(actual) == expected_count
