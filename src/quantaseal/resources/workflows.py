"""Multi-step workflows."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    import builtins

    from quantaseal._transport import AsyncTransport, SyncTransport


class Workflows:
    """Multi-step workflows."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def create(
        self, name: str, trigger_config: dict[str, Any], steps: builtins.list[Any], *, description: str | None = None
    ) -> dict[str, Any]:
        """Create a workflow."""
        resp = self._transport.request("POST", "/api/v2/workflows/", json=compact({"name": name, "trigger_config": trigger_config, "steps": steps, "description": description}))
        return resp.data or {}

    def list(
        self, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """A page of workflows: ``items`` and ``total``."""
        resp = self._transport.request("GET", "/api/v2/workflows/", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}

    def get(
        self, workflow_id: str
    ) -> dict[str, Any]:
        """One workflow."""
        resp = self._transport.request("GET", f"/api/v2/workflows/{workflow_id}")
        return resp.data or {}

    def update(
        self, workflow_id: str, *, name: str | None = None, description: str | None = None, trigger_config: dict[str, Any] | None = None, steps: builtins.list[Any] | None = None, is_active: bool | None = None
    ) -> dict[str, Any]:
        """Change a workflow."""
        resp = self._transport.request("PATCH", f"/api/v2/workflows/{workflow_id}", json=compact({"name": name, "description": description, "trigger_config": trigger_config, "steps": steps, "is_active": is_active}))
        return resp.data or {}

    def delete(
        self, workflow_id: str
    ) -> None:
        """Remove a workflow."""
        self._transport.request_raw("DELETE", f"/api/v2/workflows/{workflow_id}")

    def execute(
        self, workflow_id: str, *, payload: dict[str, Any] | None = None, context: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Run a workflow now and wait for the result."""
        resp = self._transport.request("POST", f"/api/v2/workflows/{workflow_id}/execute", json=compact({"payload": payload, "context": context}))
        return resp.data or {}

    def get_executions(
        self, workflow_id: str, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """Past runs."""
        resp = self._transport.request("GET", f"/api/v2/workflows/{workflow_id}/executions", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}


class AsyncWorkflows:
    """Multi-step workflows."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def create(
        self, name: str, trigger_config: dict[str, Any], steps: builtins.list[Any], *, description: str | None = None
    ) -> dict[str, Any]:
        """Create a workflow."""
        resp = await self._transport.request("POST", "/api/v2/workflows/", json=compact({"name": name, "trigger_config": trigger_config, "steps": steps, "description": description}))
        return resp.data or {}

    async def list(
        self, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """A page of workflows: ``items`` and ``total``."""
        resp = await self._transport.request("GET", "/api/v2/workflows/", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}

    async def get(
        self, workflow_id: str
    ) -> dict[str, Any]:
        """One workflow."""
        resp = await self._transport.request("GET", f"/api/v2/workflows/{workflow_id}")
        return resp.data or {}

    async def update(
        self, workflow_id: str, *, name: str | None = None, description: str | None = None, trigger_config: dict[str, Any] | None = None, steps: builtins.list[Any] | None = None, is_active: bool | None = None
    ) -> dict[str, Any]:
        """Change a workflow."""
        resp = await self._transport.request("PATCH", f"/api/v2/workflows/{workflow_id}", json=compact({"name": name, "description": description, "trigger_config": trigger_config, "steps": steps, "is_active": is_active}))
        return resp.data or {}

    async def delete(
        self, workflow_id: str
    ) -> None:
        """Remove a workflow."""
        await self._transport.request_raw("DELETE", f"/api/v2/workflows/{workflow_id}")

    async def execute(
        self, workflow_id: str, *, payload: dict[str, Any] | None = None, context: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        """Run a workflow now and wait for the result."""
        resp = await self._transport.request("POST", f"/api/v2/workflows/{workflow_id}/execute", json=compact({"payload": payload, "context": context}))
        return resp.data or {}

    async def get_executions(
        self, workflow_id: str, *, page: int | None = None, page_size: int | None = None
    ) -> dict[str, Any]:
        """Past runs."""
        resp = await self._transport.request("GET", f"/api/v2/workflows/{workflow_id}/executions", params=compact({"page": page, "page_size": page_size}))
        return resp.data or {}
