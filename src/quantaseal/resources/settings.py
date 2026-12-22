"""Tenant settings (read only)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Settings:
    """Tenant settings (read only)."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def get_tenant(
        self
    ) -> dict[str, Any]:
        """The tenant."""
        resp = self._transport.request("GET", "/api/v2/settings/tenant")
        return resp.data or {}

    def get_keys(
        self
    ) -> builtins.list[Any]:
        """The tenant's public keys and their algorithms."""
        resp = self._transport.request("GET", "/api/v2/settings/keys")
        return resp.data or []


class AsyncSettings:
    """Tenant settings (read only)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get_tenant(
        self
    ) -> dict[str, Any]:
        """The tenant."""
        resp = await self._transport.request("GET", "/api/v2/settings/tenant")
        return resp.data or {}

    async def get_keys(
        self
    ) -> builtins.list[Any]:
        """The tenant's public keys and their algorithms."""
        resp = await self._transport.request("GET", "/api/v2/settings/keys")
        return resp.data or []
