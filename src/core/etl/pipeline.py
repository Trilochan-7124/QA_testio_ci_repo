from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from src.core.etl.validators import load_json


class ExtractSource(Protocol):
    def read(self) -> list[dict[str, Any]]:
        ...


@dataclass
class JsonFileSource:
    path: Path

    def read(self) -> list[dict[str, Any]]:
        return load_json(self.path)


@dataclass
class UsersTransformer:
    source: ExtractSource

    def extract(self) -> list[dict[str, Any]]:
        return self.source.read()

    def transform(self) -> list[dict[str, Any]]:
        rows = self.extract()
        return [
            {
                "id": row["id"],
                "full_name": f"{row['first_name']} {row['last_name']}",
                "email": row["email"].lower(),
                "is_active": row["status"] == "ACTIVE",
            }
            for row in rows
        ]
