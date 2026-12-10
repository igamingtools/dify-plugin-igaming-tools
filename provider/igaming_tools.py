from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from igt.client import ApiError, IGamingToolsClient


class IGamingToolsProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # A one-row slot search proves the key works without fetching anything large.
        try:
            IGamingToolsClient(str(credentials.get("api_key") or "")).get("/slots/", {"page_size": 1})
        except ApiError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from None
