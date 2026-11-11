"""The real clock."""
from __future__ import annotations

from datetime import datetime, timezone

from ..contracts.clock import Clock

__all__ = ["SystemClock"]


class SystemClock(Clock):
    """UTC now.

    >>> SystemClock().now_iso().endswith("Z")
    True
    """

    def now_iso(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
