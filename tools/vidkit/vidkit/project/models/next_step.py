"""The answer of `video-next`: where a project stands and what to do."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["NextStep"]


@dataclass(frozen=True)
class NextStep:
    """`state` is one word for the stage (`script`, `scenes`, `voice`, `subtitles`, `inputs`, `build`, `review`); `message` says what to do in one sentence; `command` is the
    `vidkit` command to run next, or `None` when the next step is a person's (write, record, listen).

    >>> NextStep("voice", "record the clips", None).command is None
    True
    """
    state: str
    message: str
    command: str | None = None
