"""Field mappings between two systems."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Mappings:
    """Field mappings between two systems."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def create(
        self, name: str, source_object: str, target_object: str, mapping_rules: builtins.list[Any], *, source_integration_id: str | None = None, target_integration_id: str | None = None
    ) -> dict[str, Any]:
        """Create a mapping."""
        resp = self._transport.request("POST", "/api/v2/mappings/", json=compact({"name": name, "source_object": source_object, "target_object": target_object, "mapping_rules": mapping_rules, "source_integration_id": source_integration_id, "target_integration_id": target_integration_id}))
        return resp.data or {}

    def list(
        self, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """A page of mappings: ``items`` and ``total``."""
        resp = self._transport.request("GET", "/api/v2/mappings/", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}

    def get(
        self, mapping_id: str
    ) -> dict[str, Any]:
        """One mapping."""
        resp = self._transport.request("GET", f"/api/v2/mappings/{mapping_id}")
        return resp.data or {}

    def update(
        self, mapping_id: str, *, name: str | None = None, source_object: str | None = None, target_object: str | None = None, mapping_rules: builtins.list[Any] | None = None, is_active: bool | None = None
    ) -> dict[str, Any]:
        """Change a mapping."""
        resp = self._transport.request("PATCH", f"/api/v2/mappings/{mapping_id}", json=compact({"name": name, "source_object": source_object, "target_object": target_object, "mapping_rules": mapping_rules, "is_active": is_active}))
        return resp.data or {}

    def delete(
        self, mapping_id: str
    ) -> None:
        """Remove a mapping."""
        self._transport.request_raw("DELETE", f"/api/v2/mappings/{mapping_id}")


class AsyncMappings:
    """Field mappings between two systems."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def create(
        self, name: str, source_object: str, target_object: str, mapping_rules: builtins.list[Any], *, source_integration_id: str | None = None, target_integration_id: str | None = None
    ) -> dict[str, Any]:
        """Create a mapping."""
        resp = await self._transport.request("POST", "/api/v2/mappings/", json=compact({"name": name, "source_object": source_object, "target_object": target_object, "mapping_rules": mapping_rules, "source_integration_id": source_integration_id, "target_integration_id": target_integration_id}))
        return resp.data or {}

    async def list(
        self, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """A page of mappings: ``items`` and ``total``."""
        resp = await self._transport.request("GET", "/api/v2/mappings/", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}

    async def get(
        self, mapping_id: str
    ) -> dict[str, Any]:
        """One mapping."""
        resp = await self._transport.request("GET", f"/api/v2/mappings/{mapping_id}")
        return resp.data or {}

    async def update(
        self, mapping_id: str, *, name: str | None = None, source_object: str | None = None, target_object: str | None = None, mapping_rules: builtins.list[Any] | None = None, is_active: bool | None = None
    ) -> dict[str, Any]:
        """Change a mapping."""
        resp = await self._transport.request("PATCH", f"/api/v2/mappings/{mapping_id}", json=compact({"name": name, "source_object": source_object, "target_object": target_object, "mapping_rules": mapping_rules, "is_active": is_active}))
        return resp.data or {}

    async def delete(
        self, mapping_id: str
    ) -> None:
        """Remove a mapping."""
        await self._transport.request_raw("DELETE", f"/api/v2/mappings/{mapping_id}")
