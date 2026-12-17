"""The security event log."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Security:
    """The security event log."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def list_events(
        self, *, page: int | None = None, page_size: int | None = None, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None, search: str | None = None, actor_id: str | None = None
    ) -> dict[str, Any]:
        """A page of events: ``events`` and ``pagination``."""
        resp = self._transport.request("GET", "/api/v2/security/events", params=compact({"page": page, "page_size": page_size, "event_type": event_type, "outcome": outcome, "time_range": time_range, "search": search, "actor_id": actor_id}))
        return resp.data or {}

    def get_event(
        self, event_id: str
    ) -> dict[str, Any]:
        """One event."""
        resp = self._transport.request("GET", f"/api/v2/security/events/{event_id}")
        return resp.data or {}

    def export_events_json(
        self, *, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None
    ) -> dict[str, Any]:
        """Every matching event as JSON."""
        resp = self._transport.request_raw("GET", "/api/v2/security/export/json", params=compact({"event_type": event_type, "outcome": outcome, "time_range": time_range}))
        return resp.json()

    def export_events_csv(
        self, *, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None
    ) -> str:
        """Every matching event as CSV text."""
        resp = self._transport.request_raw("GET", "/api/v2/security/export/csv", params=compact({"event_type": event_type, "outcome": outcome, "time_range": time_range}))
        return resp.text


class AsyncSecurity:
    """The security event log."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def list_events(
        self, *, page: int | None = None, page_size: int | None = None, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None, search: str | None = None, actor_id: str | None = None
    ) -> dict[str, Any]:
        """A page of events: ``events`` and ``pagination``."""
        resp = await self._transport.request("GET", "/api/v2/security/events", params=compact({"page": page, "page_size": page_size, "event_type": event_type, "outcome": outcome, "time_range": time_range, "search": search, "actor_id": actor_id}))
        return resp.data or {}

    async def get_event(
        self, event_id: str
    ) -> dict[str, Any]:
        """One event."""
        resp = await self._transport.request("GET", f"/api/v2/security/events/{event_id}")
        return resp.data or {}

    async def export_events_json(
        self, *, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None
    ) -> dict[str, Any]:
        """Every matching event as JSON."""
        resp = await self._transport.request_raw("GET", "/api/v2/security/export/json", params=compact({"event_type": event_type, "outcome": outcome, "time_range": time_range}))
        return resp.json()

    async def export_events_csv(
        self, *, event_type: str | None = None, outcome: str | None = None, time_range: str | None = None
    ) -> str:
        """Every matching event as CSV text."""
        resp = await self._transport.request_raw("GET", "/api/v2/security/export/csv", params=compact({"event_type": event_type, "outcome": outcome, "time_range": time_range}))
        return resp.text
