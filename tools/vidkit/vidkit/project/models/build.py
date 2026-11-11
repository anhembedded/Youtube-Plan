"""Plain data of the build."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from vidkit.core import Composition, MediaFacts
from vidkit.qa import Finding

__all__ = ["BuildRequest", "BuildResult"]


@dataclass(frozen=True)
class BuildRequest:
    """What the user asked for.

    >>> from pathlib import Path
    >>> BuildRequest(Path("a.png"), "Hi", "The Met", Path("out"), Composition(1080, 1920, 30, 2.0)).caption
    'Hi'
    """
    image: Path
    caption: str
    source: str
    out_dir: Path
    composition: Composition


@dataclass(frozen=True)
class BuildResult:
    """What the build produced.

    >>> BuildResult(Path("a.mp4"), Path("m.json"), MediaFacts(1080, 1920, 30.0, 2.0, 1, 1), ()).video.name
    'a.mp4'
    """
    video: Path
    manifest: Path
    facts: MediaFacts
    findings: tuple[Finding, ...]
