"""Evidence coverage for a framework such as ``soc2``."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Compliance:
    """Evidence coverage for a framework such as ``soc2``."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def get_score(
        self, framework: str, *, days: int | None = None
    ) -> dict[str, Any]:
        """The current score."""
        resp = self._transport.request("GET", f"/api/v2/compliance/score/{framework}", params=compact({"days": days}))
        return resp.data or {}

    def get_history(
        self, framework: str, *, days: int | None = None
    ) -> builtins.list[Any]:
        """Past scores."""
        resp = self._transport.request("GET", f"/api/v2/compliance/history/{framework}", params=compact({"days": days}))
        return resp.data or []

    def get_recommendations(
        self, framework: str
    ) -> builtins.list[Any]:
        """What to fix first."""
        resp = self._transport.request("GET", f"/api/v2/compliance/recommendations/{framework}")
        return resp.data or []

    def get_evidence(
        self, framework: str, *, days: int | None = None
    ) -> dict[str, Any]:
        """The evidence behind the score."""
        resp = self._transport.request("GET", f"/api/v2/compliance/evidence/{framework}", params=compact({"days": days}))
        return resp.data or {}

    def generate_report(
        self, framework: str, *, days: int | None = None, report_format: str | None = None
    ) -> bytes:
        """The report file: PDF by default, or ``json``."""
        resp = self._transport.request_raw("POST", f"/api/v2/compliance/report/{framework}", params=compact({"days": days, "format": report_format}))
        return resp.content


class AsyncCompliance:
    """Evidence coverage for a framework such as ``soc2``."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def get_score(
        self, framework: str, *, days: int | None = None
    ) -> dict[str, Any]:
        """The current score."""
        resp = await self._transport.request("GET", f"/api/v2/compliance/score/{framework}", params=compact({"days": days}))
        return resp.data or {}

    async def get_history(
        self, framework: str, *, days: int | None = None
    ) -> builtins.list[Any]:
        """Past scores."""
        resp = await self._transport.request("GET", f"/api/v2/compliance/history/{framework}", params=compact({"days": days}))
        return resp.data or []

    async def get_recommendations(
        self, framework: str
    ) -> builtins.list[Any]:
        """What to fix first."""
        resp = await self._transport.request("GET", f"/api/v2/compliance/recommendations/{framework}")
        return resp.data or []

    async def get_evidence(
        self, framework: str, *, days: int | None = None
    ) -> dict[str, Any]:
        """The evidence behind the score."""
        resp = await self._transport.request("GET", f"/api/v2/compliance/evidence/{framework}", params=compact({"days": days}))
        return resp.data or {}

    async def generate_report(
        self, framework: str, *, days: int | None = None, report_format: str | None = None
    ) -> bytes:
        """The report file: PDF by default, or ``json``."""
        resp = await self._transport.request_raw("POST", f"/api/v2/compliance/report/{framework}", params=compact({"days": days, "format": report_format}))
        return resp.content
