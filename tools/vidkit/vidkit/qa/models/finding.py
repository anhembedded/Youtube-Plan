"""What a check reports."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["CheckFailed", "Finding", "LintFailed", "QaError"]


@dataclass(frozen=True)
class Finding:
    """One problem found by lint or by a file check.

    >>> Finding("LINT-SOURCE-LINE", "image has no source line", scene="SC-1", second=0.0).severity
    'error'
    """
    code: str
    message: str
    scene: str | None = None
    second: float | None = None
    severity: str = "error"
    file: str | None = None
    pointer: str | None = None    # "<file>#<JSON Pointer>" of the scene-file entry at fault (D-191 3.3)
    fix: str | None = None        # what to change


class QaError(VidkitError):
    """Root of the errors of the qa module.

    >>> issubclass(QaError, VidkitError)
    True
    """


class CheckFailed(QaError):
    """Raised when a rendered file does not match its composition.

    >>> str(CheckFailed("wrong size", file="a.mp4"))
    'wrong size (file: a.mp4)'
    """


class LintFailed(QaError):
    """Raised when a build must stop on error findings.

    >>> str(LintFailed("1 finding", scene="SC-1"))
    '1 finding (scene: SC-1)'
    """
