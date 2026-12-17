"""Sign outgoing webhooks and check incoming ones."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Webhooks:
    """Sign outgoing webhooks and check incoming ones."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def sign(
        self, integration_id: str, payload: dict[str, Any], target_system: str, *, include_pqc_signature: bool | None = None
    ) -> dict[str, Any]:
        """Signature headers for a payload."""
        resp = self._transport.request("POST", "/api/v2/webhooks/sign", json=compact({"integration_id": integration_id, "payload": payload, "target_system": target_system, "include_pqc_signature": include_pqc_signature}))
        return resp.data or {}

    def verify(
        self, integration_id: str, payload: str, headers: dict[str, Any], source_system: str, *, require_pqc_signature: bool | None = None
    ) -> dict[str, Any]:
        """Check a received webhook. ``payload`` is the raw request body."""
        resp = self._transport.request("POST", "/api/v2/webhooks/verify", json=compact({"integration_id": integration_id, "payload": payload, "headers": headers, "source_system": source_system, "require_pqc_signature": require_pqc_signature}))
        return resp.data or {}


class AsyncWebhooks:
    """Sign outgoing webhooks and check incoming ones."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def sign(
        self, integration_id: str, payload: dict[str, Any], target_system: str, *, include_pqc_signature: bool | None = None
    ) -> dict[str, Any]:
        """Signature headers for a payload."""
        resp = await self._transport.request("POST", "/api/v2/webhooks/sign", json=compact({"integration_id": integration_id, "payload": payload, "target_system": target_system, "include_pqc_signature": include_pqc_signature}))
        return resp.data or {}

    async def verify(
        self, integration_id: str, payload: str, headers: dict[str, Any], source_system: str, *, require_pqc_signature: bool | None = None
    ) -> dict[str, Any]:
        """Check a received webhook. ``payload`` is the raw request body."""
        resp = await self._transport.request("POST", "/api/v2/webhooks/verify", json=compact({"integration_id": integration_id, "payload": payload, "headers": headers, "source_system": source_system, "require_pqc_signature": require_pqc_signature}))
        return resp.data or {}
