"""The objects an integration holds."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Discovery:
    """The objects an integration holds."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def discover(
        self, integration_id: str, *, object_filter: builtins.list[str] | None = None, force_refresh: bool | None = None
    ) -> dict[str, Any]:
        """Read the integration's objects and fields."""
        resp = self._transport.request("POST", "/api/v2/discovery/discover", json=compact({"integration_id": integration_id, "object_filter": object_filter, "force_refresh": force_refresh}))
        return resp.data or {}

    def list_objects(
        self, integration_id: str
    ) -> builtins.list[Any]:
        """Object names."""
        resp = self._transport.request("GET", f"/api/v2/discovery/integrations/{integration_id}/objects")
        return resp.data or []


class AsyncDiscovery:
    """The objects an integration holds."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def discover(
        self, integration_id: str, *, object_filter: builtins.list[str] | None = None, force_refresh: bool | None = None
    ) -> dict[str, Any]:
        """Read the integration's objects and fields."""
        resp = await self._transport.request("POST", "/api/v2/discovery/discover", json=compact({"integration_id": integration_id, "object_filter": object_filter, "force_refresh": force_refresh}))
        return resp.data or {}

    async def list_objects(
        self, integration_id: str
    ) -> builtins.list[Any]:
        """Object names."""
        resp = await self._transport.request("GET", f"/api/v2/discovery/integrations/{integration_id}/objects")
        return resp.data or []
