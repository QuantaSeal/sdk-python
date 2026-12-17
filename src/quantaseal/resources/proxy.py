"""Integrations and the requests sent through them."""

from __future__ import annotations

import base64
from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Proxy:
    """Integrations and the requests sent through them."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def create_integration(
        self, name: str, system_type: str, *, endpoint_url: str | None = None, config: dict[str, Any] | None = None, allowed_operations: builtins.list[str] | None = None
    ) -> dict[str, Any]:
        """Register a system to send requests to."""
        resp = self._transport.request("POST", "/api/v2/proxy/integrations", json=compact({"name": name, "system_type": system_type, "endpoint_url": endpoint_url, "config": config, "allowed_operations": allowed_operations}))
        return resp.data or {}

    def list_integrations(
        self, *, page: int | None = None, page_size: int | None = None, system_type: str | None = None
    ) -> dict[str, Any]:
        """A page of integrations: ``integrations`` and ``total``."""
        resp = self._transport.request("GET", "/api/v2/proxy/integrations", params=compact({"page": page, "page_size": page_size, "system_type": system_type}))
        return resp.data or {}

    def get_integration(
        self, integration_id: str
    ) -> dict[str, Any]:
        """One integration."""
        resp = self._transport.request("GET", f"/api/v2/proxy/integrations/{integration_id}")
        return resp.data or {}

    def update_integration(
        self, integration_id: str, *, name: str | None = None, system_type: str | None = None, endpoint_url: str | None = None, config: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Change an integration."""
        resp = self._transport.request("PUT", f"/api/v2/proxy/integrations/{integration_id}", json=compact({"name": name, "system_type": system_type, "endpoint_url": endpoint_url, "config": config}))
        return resp.data or {}

    def delete_integration(
        self, integration_id: str
    ) -> None:
        """Remove an integration."""
        self._transport.request_raw("DELETE", f"/api/v2/proxy/integrations/{integration_id}")

    def test_connectivity(
        self, integration_id: str
    ) -> dict[str, Any]:
        """Check that the system answers."""
        resp = self._transport.request("POST", f"/api/v2/proxy/integrations/{integration_id}/test")
        return resp.data or {}

    def signing_certificate(
        self, integration_id: str
    ) -> dict[str, Any]:
        """The certificate to register with the system (certificate sign-in, e.g. Salesforce)."""
        resp = self._transport.request("GET", f"/api/v2/proxy/integrations/{integration_id}/signing-certificate")
        return resp.data or {}

    def execute(
        self, integration_id: str, operation: str, *, payload: dict[str, Any] | None = None, metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Run an allowed operation (read, create, ...) on an integration."""
        resp = self._transport.request("POST", "/api/v2/proxy/execute", json=compact({"integration_id": integration_id, "operation": operation, "payload": payload, "metadata": metadata}))
        return resp.data or {}

    def outbound(
        self, integration_id: str, method: str, endpoint: str, payload: bytes, *, headers: dict[str, Any] | None = None, metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Send one HTTP request through an integration."""
        resp = self._transport.request("POST", "/api/v2/proxy/outbound", json=compact({"integration_id": integration_id, "method": method, "endpoint": endpoint, "payload": base64.b64encode(payload).decode("ascii"), "headers": headers, "metadata": metadata}))
        return resp.data or {}


class AsyncProxy:
    """Integrations and the requests sent through them."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def create_integration(
        self, name: str, system_type: str, *, endpoint_url: str | None = None, config: dict[str, Any] | None = None, allowed_operations: builtins.list[str] | None = None
    ) -> dict[str, Any]:
        """Register a system to send requests to."""
        resp = await self._transport.request("POST", "/api/v2/proxy/integrations", json=compact({"name": name, "system_type": system_type, "endpoint_url": endpoint_url, "config": config, "allowed_operations": allowed_operations}))
        return resp.data or {}

    async def list_integrations(
        self, *, page: int | None = None, page_size: int | None = None, system_type: str | None = None
    ) -> dict[str, Any]:
        """A page of integrations: ``integrations`` and ``total``."""
        resp = await self._transport.request("GET", "/api/v2/proxy/integrations", params=compact({"page": page, "page_size": page_size, "system_type": system_type}))
        return resp.data or {}

    async def get_integration(
        self, integration_id: str
    ) -> dict[str, Any]:
        """One integration."""
        resp = await self._transport.request("GET", f"/api/v2/proxy/integrations/{integration_id}")
        return resp.data or {}

    async def update_integration(
        self, integration_id: str, *, name: str | None = None, system_type: str | None = None, endpoint_url: str | None = None, config: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Change an integration."""
        resp = await self._transport.request("PUT", f"/api/v2/proxy/integrations/{integration_id}", json=compact({"name": name, "system_type": system_type, "endpoint_url": endpoint_url, "config": config}))
        return resp.data or {}

    async def delete_integration(
        self, integration_id: str
    ) -> None:
        """Remove an integration."""
        await self._transport.request_raw("DELETE", f"/api/v2/proxy/integrations/{integration_id}")

    async def test_connectivity(
        self, integration_id: str
    ) -> dict[str, Any]:
        """Check that the system answers."""
        resp = await self._transport.request("POST", f"/api/v2/proxy/integrations/{integration_id}/test")
        return resp.data or {}

    async def signing_certificate(
        self, integration_id: str
    ) -> dict[str, Any]:
        """The certificate to register with the system (certificate sign-in, e.g. Salesforce)."""
        resp = await self._transport.request("GET", f"/api/v2/proxy/integrations/{integration_id}/signing-certificate")
        return resp.data or {}

    async def execute(
        self, integration_id: str, operation: str, *, payload: dict[str, Any] | None = None, metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Run an allowed operation (read, create, ...) on an integration."""
        resp = await self._transport.request("POST", "/api/v2/proxy/execute", json=compact({"integration_id": integration_id, "operation": operation, "payload": payload, "metadata": metadata}))
        return resp.data or {}

    async def outbound(
        self, integration_id: str, method: str, endpoint: str, payload: bytes, *, headers: dict[str, Any] | None = None, metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Send one HTTP request through an integration."""
        resp = await self._transport.request("POST", "/api/v2/proxy/outbound", json=compact({"integration_id": integration_id, "method": method, "endpoint": endpoint, "payload": base64.b64encode(payload).decode("ascii"), "headers": headers, "metadata": metadata}))
        return resp.data or {}
