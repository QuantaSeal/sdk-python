"""Data sync jobs."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Sync:
    """Data sync jobs."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def create_job(
        self, source_integration_id: str, target_integration_id: str, source_object: str, target_object: str, *, field_mapping_id: str | None = None, mode: str | None = None, conflict_strategy: str | None = None, batch_size: int | None = None
    ) -> dict[str, Any]:
        """Create a job that copies records from one integration to another."""
        resp = self._transport.request("POST", "/api/v2/sync/jobs", json=compact({"source_integration_id": source_integration_id, "target_integration_id": target_integration_id, "source_object": source_object, "target_object": target_object, "field_mapping_id": field_mapping_id, "mode": mode, "conflict_strategy": conflict_strategy, "batch_size": batch_size}))
        return resp.data or {}

    def list_jobs(
        self, *, page: int | None = None, page_size: int | None = None, status: str | None = None
    ) -> dict[str, Any]:
        """A page of jobs."""
        resp = self._transport.request("GET", "/api/v2/sync/jobs", params=compact({"page": page, "page_size": page_size, "status": status}))
        return resp.data or {}

    def get_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """One job."""
        resp = self._transport.request("GET", f"/api/v2/sync/jobs/{job_id}")
        return resp.data or {}

    def get_job_status(
        self, job_id: str
    ) -> dict[str, Any]:
        """Progress of a job."""
        resp = self._transport.request("GET", f"/api/v2/sync/jobs/{job_id}/status")
        return resp.data or {}

    def start_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """Start a job."""
        resp = self._transport.request("POST", f"/api/v2/sync/jobs/{job_id}/start")
        return resp.data or {}

    def pause_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """Pause a running job."""
        resp = self._transport.request("POST", f"/api/v2/sync/jobs/{job_id}/pause")
        return resp.data or {}

    def cancel_job(
        self, job_id: str
    ) -> None:
        """Cancel a job."""
        self._transport.request_raw("POST", f"/api/v2/sync/jobs/{job_id}/cancel")


class AsyncSync:
    """Data sync jobs."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def create_job(
        self, source_integration_id: str, target_integration_id: str, source_object: str, target_object: str, *, field_mapping_id: str | None = None, mode: str | None = None, conflict_strategy: str | None = None, batch_size: int | None = None
    ) -> dict[str, Any]:
        """Create a job that copies records from one integration to another."""
        resp = await self._transport.request("POST", "/api/v2/sync/jobs", json=compact({"source_integration_id": source_integration_id, "target_integration_id": target_integration_id, "source_object": source_object, "target_object": target_object, "field_mapping_id": field_mapping_id, "mode": mode, "conflict_strategy": conflict_strategy, "batch_size": batch_size}))
        return resp.data or {}

    async def list_jobs(
        self, *, page: int | None = None, page_size: int | None = None, status: str | None = None
    ) -> dict[str, Any]:
        """A page of jobs."""
        resp = await self._transport.request("GET", "/api/v2/sync/jobs", params=compact({"page": page, "page_size": page_size, "status": status}))
        return resp.data or {}

    async def get_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """One job."""
        resp = await self._transport.request("GET", f"/api/v2/sync/jobs/{job_id}")
        return resp.data or {}

    async def get_job_status(
        self, job_id: str
    ) -> dict[str, Any]:
        """Progress of a job."""
        resp = await self._transport.request("GET", f"/api/v2/sync/jobs/{job_id}/status")
        return resp.data or {}

    async def start_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """Start a job."""
        resp = await self._transport.request("POST", f"/api/v2/sync/jobs/{job_id}/start")
        return resp.data or {}

    async def pause_job(
        self, job_id: str
    ) -> dict[str, Any]:
        """Pause a running job."""
        resp = await self._transport.request("POST", f"/api/v2/sync/jobs/{job_id}/pause")
        return resp.data or {}

    async def cancel_job(
        self, job_id: str
    ) -> None:
        """Cancel a job."""
        await self._transport.request_raw("POST", f"/api/v2/sync/jobs/{job_id}/cancel")
