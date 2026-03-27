from __future__ import annotations

from typing import Any
from urllib.parse import urljoin

import requests


class APIClient:
    def __init__(
        self,
        base_url: str,
        session: requests.Session | None = None,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        url = urljoin(f"{self.base_url}/", endpoint.lstrip("/"))
        return self.session.request(method=method, url=url, timeout=30, **kwargs)

    def get(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("POST", endpoint, **kwargs)
