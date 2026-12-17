"""Usage and performance figures."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Metrics:
    """Usage and performance figures."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def api_usage(
        self
    ) -> dict[str, Any]:
        """API calls."""
        resp = self._transport.request("GET", "/api/v2/metrics/api-usage")
        return resp.data or {}

    def latency(
        self
    ) -> dict[str, Any]:
        """Response times."""
        resp = self._transport.request("GET", "/api/v2/metrics/latency")
        return resp.data or {}

    def throughput(
        self
    ) -> dict[str, Any]:
        """Requests over time."""
        resp = self._transport.request("GET", "/api/v2/metrics/throughput")
        return resp.data or {}


class AsyncMetrics:
    """Usage and performance figures."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def api_usage(
        self
    ) -> dict[str, Any]:
        """API calls."""
        resp = await self._transport.request("GET", "/api/v2/metrics/api-usage")
        return resp.data or {}

    async def latency(
        self
    ) -> dict[str, Any]:
        """Response times."""
        resp = await self._transport.request("GET", "/api/v2/metrics/latency")
        return resp.data or {}

    async def throughput(
        self
    ) -> dict[str, Any]:
        """Requests over time."""
        resp = await self._transport.request("GET", "/api/v2/metrics/throughput")
        return resp.data or {}
