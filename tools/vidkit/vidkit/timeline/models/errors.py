"""The error of the timeline module: a `VidkitError` with a JSON pointer and, for a rule of section 4.3 of the design, its `TL-nn` code (VK-42, VK-165)."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["TimelineError"]


class TimelineError(VidkitError):
    """A fault in a `timeline.json`; always names the JSON pointer and how to fix it.

    >>> e = TimelineError("start is negative", code="TL-09", pointer="/tracks/0/clips/1/start", fix="write a start of 0 or more")
    >>> str(e)
    'TL-09: start is negative (pointer: /tracks/0/clips/1/start) - fix: write a start of 0 or more'
    >>> e.at("/tracks/2").pointer
    '/tracks/0/clips/1/start'
    """

    def __init__(self, message: str, *, code: str | None = None, file: str | None = None, pointer: str | None = None, fix: str | None = None) -> None:
        self.code, self.plain = code, message
        super().__init__(f"{code}: {message}" if code else message, file=file, pointer=pointer, fix=fix)

    def at(self, pointer: str, file: str | None = None) -> "TimelineError":
        """The same error located at `pointer` (and `file`), unless it already has its own pointer.

        >>> TimelineError("bad", fix="fix it").at("/tracks/2").pointer
        '/tracks/2'
        """
        if self.pointer and (self.file or file is None):
            return self
        return TimelineError(self.plain, code=self.code, file=self.file or file, pointer=self.pointer or pointer, fix=self.fix)
