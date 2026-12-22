"""Swap sensitive values for tokens."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from quantaseal.resources._util import compact

if TYPE_CHECKING:
    from quantaseal._transport import AsyncTransport, SyncTransport


class Tokenize:
    """Swap sensitive values for tokens."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def tokenize(
        self, value: str, token_format: str, *, context_tag: str | None = None, deterministic: bool | None = None, preserve_last: int | None = None
    ) -> dict[str, Any]:
        """Get a token for a value. ``format`` is one of :meth:`list_formats`."""
        resp = self._transport.request("POST", "/api/v2/tokenize", json=compact({"value": value, "format": token_format, "context_tag": context_tag, "deterministic": deterministic, "preserve_last": preserve_last}))
        return resp.data or {}

    def detokenize(
        self, token: str
    ) -> dict[str, Any]:
        """Get the value back."""
        resp = self._transport.request("POST", "/api/v2/tokenize/detokenize", json=compact({"token": token}))
        return resp.data or {}

    def list_formats(
        self
    ) -> dict[str, Any]:
        """The token formats."""
        resp = self._transport.request("GET", "/api/v2/tokenize/formats")
        return resp.data or {}


class AsyncTokenize:
    """Swap sensitive values for tokens."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def tokenize(
        self, value: str, token_format: str, *, context_tag: str | None = None, deterministic: bool | None = None, preserve_last: int | None = None
    ) -> dict[str, Any]:
        """Get a token for a value. ``format`` is one of :meth:`list_formats`."""
        resp = await self._transport.request("POST", "/api/v2/tokenize", json=compact({"value": value, "format": token_format, "context_tag": context_tag, "deterministic": deterministic, "preserve_last": preserve_last}))
        return resp.data or {}

    async def detokenize(
        self, token: str
    ) -> dict[str, Any]:
        """Get the value back."""
        resp = await self._transport.request("POST", "/api/v2/tokenize/detokenize", json=compact({"token": token}))
        return resp.data or {}

    async def list_formats(
        self
    ) -> dict[str, Any]:
        """The token formats."""
        resp = await self._transport.request("GET", "/api/v2/tokenize/formats")
        return resp.data or {}
