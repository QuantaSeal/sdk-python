"""Shared helpers for resources."""

from __future__ import annotations

from typing import Any


def compact(values: dict[str, Any]) -> dict[str, Any]:
    """Drop unset (``None``) values so the server applies its own defaults."""
    return {key: value for key, value in values.items() if value is not None}
