"""Managed file transfer."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class MFT:
    """Managed file transfer."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def upload(self, filename: str, content: bytes, *, ttl_days: int | None = None) -> dict[str, Any]:
        """Store a file, encrypted."""
        resp = self._transport.request_raw(
            "POST",
            "/api/v2/mft/upload",
            files={"file": (filename, content)},
            data=compact({"ttl_days": ttl_days}),
        )
        return resp.json()["data"]

    def list_files(
        self
    ) -> dict[str, Any]:
        """Stored files."""
        resp = self._transport.request("GET", "/api/v2/mft/files")
        return resp.data or {}

    def download(
        self, file_id: str
    ) -> bytes:
        """The decrypted file."""
        resp = self._transport.request_raw("GET", f"/api/v2/mft/files/{file_id}/download")
        return resp.content

    def receipt(
        self, file_id: str
    ) -> dict[str, Any]:
        """The signed delivery receipt."""
        resp = self._transport.request("GET", f"/api/v2/mft/files/{file_id}/receipt")
        return resp.data or {}


class AsyncMFT:
    """Managed file transfer."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def upload(self, filename: str, content: bytes, *, ttl_days: int | None = None) -> dict[str, Any]:
        """Store a file, encrypted."""
        resp = await self._transport.request_raw(
            "POST",
            "/api/v2/mft/upload",
            files={"file": (filename, content)},
            data=compact({"ttl_days": ttl_days}),
        )
        return resp.json()["data"]

    async def list_files(
        self
    ) -> dict[str, Any]:
        """Stored files."""
        resp = await self._transport.request("GET", "/api/v2/mft/files")
        return resp.data or {}

    async def download(
        self, file_id: str
    ) -> bytes:
        """The decrypted file."""
        resp = await self._transport.request_raw("GET", f"/api/v2/mft/files/{file_id}/download")
        return resp.content

    async def receipt(
        self, file_id: str
    ) -> dict[str, Any]:
        """The signed delivery receipt."""
        resp = await self._transport.request("GET", f"/api/v2/mft/files/{file_id}/receipt")
        return resp.data or {}
