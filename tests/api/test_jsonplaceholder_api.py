from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.core.api.validators import assert_json_schema, assert_status_code


SCHEMA_PATH = Path("data/schemas/post_schema.json")


@pytest.mark.api
def test_get_post_by_id(api_client) -> None:
    response = api_client.get("/posts/1")

    assert_status_code(response.status_code, 200)
    payload = response.json()
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

    assert_json_schema(payload, schema)
    assert payload["id"] == 1
    assert payload["userId"] == 1
    assert payload["title"]


@pytest.mark.api
def test_create_post(api_client) -> None:
    response = api_client.post(
        "/posts",
        json={"userId": 1, "title": "framework smoke", "body": "created by automation"},
    )

    assert_status_code(response.status_code, 201)
    payload = response.json()
    assert payload["title"] == "framework smoke"
