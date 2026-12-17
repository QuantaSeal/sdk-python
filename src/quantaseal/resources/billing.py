"""The subscription and its invoices (read only)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Billing:
    """The subscription and its invoices (read only)."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def get_subscription(
        self
    ) -> dict[str, Any]:
        """The current subscription."""
        resp = self._transport.request("GET", "/api/v2/billing/subscription")
        return resp.data or {}

    def get_status(
        self
    ) -> dict[str, Any]:
        """Whether the subscription is active."""
        resp = self._transport.request("GET", "/api/v2/billing/status")
        return resp.data or {}

    def list_plans(
        self
    ) -> builtins.list[Any]:
        """The plans on offer."""
        resp = self._transport.request("GET", "/api/v2/billing/plans")
        return resp.data or []

    def list_invoices(
        self, *, limit: int | None = None
    ) -> builtins.list[Any]:
        """Recent invoices."""
        resp = self._transport.request("GET", "/api/v2/billing/invoices", params=compact({"limit": limit}))
        return resp.data or []


class AsyncBilling:
    """The subscription and its invoices (read only)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get_subscription(
        self
    ) -> dict[str, Any]:
        """The current subscription."""
        resp = await self._transport.request("GET", "/api/v2/billing/subscription")
        return resp.data or {}

    async def get_status(
        self
    ) -> dict[str, Any]:
        """Whether the subscription is active."""
        resp = await self._transport.request("GET", "/api/v2/billing/status")
        return resp.data or {}

    async def list_plans(
        self
    ) -> builtins.list[Any]:
        """The plans on offer."""
        resp = await self._transport.request("GET", "/api/v2/billing/plans")
        return resp.data or []

    async def list_invoices(
        self, *, limit: int | None = None
    ) -> builtins.list[Any]:
        """Recent invoices."""
        resp = await self._transport.request("GET", "/api/v2/billing/invoices", params=compact({"limit": limit}))
        return resp.data or []
