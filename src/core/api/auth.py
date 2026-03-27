from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BearerTokenAuth:
    token: str

    def as_headers(self) -> dict[str, str]:
        if not self.token.strip():
            return {}
        return {"Authorization": f"Bearer {self.token.strip()}"}
