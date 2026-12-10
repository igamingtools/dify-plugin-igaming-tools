"""A small client for the iGaming Tools REST API (https://i-gaming.tools/docs/).

Every request carries the user's API key as `Authorization: Token <key>`. List endpoints are cursor-paginated:
they answer `{next, previous, results}`, where `next` is a full URL whose `cursor` parameter continues the list.
"""

from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlparse

import httpx

API_BASE = "https://i-gaming.tools/api/v1"
VERSION = "0.0.1"
USER_AGENT = f"igaming-tools-dify/{VERSION}"
TIMEOUT = httpx.Timeout(30.0, connect=10.0)


class ApiError(Exception):
    """An error answer from the API, or a transport failure, worded for the person or model that made the call."""


class IGamingToolsClient:
    def __init__(self, api_key: str) -> None:
        self.api_key = api_key.strip()

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        if not self.api_key:
            raise ApiError("No iGaming Tools API key is set. Authorize the plugin with your key first.")
        headers = {"Authorization": f"Token {self.api_key}", "Accept": "application/json", "User-Agent": USER_AGENT}
        try:
            response = httpx.get(f"{API_BASE}{path}", params=params or {}, headers=headers, timeout=TIMEOUT)
        except httpx.HTTPError as exc:
            raise ApiError(f"Could not reach the iGaming Tools API: {type(exc).__name__}.") from None
        if response.status_code >= 400:
            raise ApiError(f"iGaming Tools API answered HTTP {response.status_code}: {_detail(response)}")
        try:
            return response.json()
        except ValueError:
            raise ApiError("iGaming Tools API answered with something that is not JSON.") from None

    def list_page(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        page = self.get(path, params)
        if not isinstance(page, dict) or not isinstance(page.get("results"), list):
            raise ApiError(f"Unexpected list answer from {path}.")
        return {"results": page["results"], "next_cursor": _cursor(page.get("next"))}


def _cursor(next_url: Any) -> str | None:
    if not next_url:
        return None
    values = parse_qs(urlparse(str(next_url)).query).get("cursor")
    return values[0] if values else None


def _detail(response: httpx.Response) -> str:
    # DRF-style errors carry `detail`; field errors come as {field: [messages]}. The key is never echoed.
    try:
        body = response.json()
    except ValueError:
        return response.reason_phrase or "error"
    if isinstance(body, dict):
        if "detail" in body:
            return str(body["detail"])
        return "; ".join(f"{k}: {' '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in body.items())
    return str(body)[:300]
