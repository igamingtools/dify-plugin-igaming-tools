"""The base class of every tool: one read-only API call, then a short text summary and the answer as JSON."""

from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from .client import ApiError, IGamingToolsClient


class IGamingToolsError(Exception):
    """What a tool call failed on."""


def clean(params: dict[str, Any], names: tuple[str, ...]) -> dict[str, Any]:
    """Keep only the named, filled-in parameters. Dify passes empty optional inputs as None or ''."""
    out: dict[str, Any] = {}
    for name in names:
        value = params.get(name)
        if value is None or value == "":
            continue
        if isinstance(value, bool):
            value = "true" if value else "false"
        elif isinstance(value, float) and value.is_integer() and name == "page_size":
            value = int(value)
        out[name] = value
    return out


def slug_of(params: dict[str, Any]) -> str:
    slug = str(params.get("slug") or "").strip().strip("/")
    if not slug or slug in {".", ".."} or "/" in slug:
        raise IGamingToolsError("Give one slug, such as the one returned by the search or list tool.")
    return slug


class IGamingToolsTool(Tool):
    def client(self) -> IGamingToolsClient:
        return IGamingToolsClient(self.runtime.credentials.get("api_key", ""))

    def fetch(self, params: dict[str, Any]) -> tuple[str, dict[str, Any]]:
        """Subclasses make the call and return (summary, result)."""
        raise NotImplementedError

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            summary, result = self.fetch(tool_parameters)
        except ApiError as exc:
            raise IGamingToolsError(str(exc)) from None
        yield self.create_text_message(summary)
        yield self.create_json_message(result)


class ListTool(IGamingToolsTool):
    path = ""
    params: tuple[str, ...] = ()
    label = "results"

    def fetch(self, params: dict[str, Any]) -> tuple[str, dict[str, Any]]:
        page = self.client().list_page(self.path, clean(params, self.params))
        more = " More are available: pass next_cursor with the same filters." if page["next_cursor"] else ""
        return f"{len(page['results'])} {self.label} on this page.{more}", page
