"""Encrypt and decrypt whole files. File contents travel base64 encoded."""

from __future__ import annotations

import base64
from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Files:
    """Encrypt and decrypt whole files. File contents travel base64 encoded."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def encrypt(
        self, filename: str, data: bytes
    ) -> dict[str, Any]:
        """Encrypt a file; keep ``encrypted_data`` to decrypt it later."""
        resp = self._transport.request_raw("POST", "/api/v2/files/encrypt", json=compact({"filename": filename, "data": base64.b64encode(data).decode("ascii")}))
        return resp.json()

    def decrypt(
        self, encrypted_data: str
    ) -> dict[str, Any]:
        """Decrypt; ``data`` in the answer is base64."""
        resp = self._transport.request_raw("POST", "/api/v2/files/decrypt", json=compact({"encrypted_data": encrypted_data}))
        return resp.json()


class AsyncFiles:
    """Encrypt and decrypt whole files. File contents travel base64 encoded."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def encrypt(
        self, filename: str, data: bytes
    ) -> dict[str, Any]:
        """Encrypt a file; keep ``encrypted_data`` to decrypt it later."""
        resp = await self._transport.request_raw("POST", "/api/v2/files/encrypt", json=compact({"filename": filename, "data": base64.b64encode(data).decode("ascii")}))
        return resp.json()

    async def decrypt(
        self, encrypted_data: str
    ) -> dict[str, Any]:
        """Decrypt; ``data`` in the answer is base64."""
        resp = await self._transport.request_raw("POST", "/api/v2/files/decrypt", json=compact({"encrypted_data": encrypted_data}))
        return resp.json()
