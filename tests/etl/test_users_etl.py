from __future__ import annotations

from pathlib import Path

import pytest

from src.core.etl.validators import compare_datasets, load_json, validate_record_count


DATA_DIR = Path("data/etl")


@pytest.mark.etl
def test_transformed_users_match_expected_dataset(users_pipeline) -> None:
    expected = load_json(DATA_DIR / "expected_users.json")
    transformed = users_pipeline.transform()

    compare_datasets(transformed, expected)


@pytest.mark.etl
def test_transformed_users_record_count(users_pipeline) -> None:
    transformed = users_pipeline.transform()
    validate_record_count(transformed, expected_count=2)
