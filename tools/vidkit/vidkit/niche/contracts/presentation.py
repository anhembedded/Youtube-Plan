"""Contracts for AMN-15 episode learning data, presentation templates, and booklets."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class EpisodeLearningLoader(ABC):
    """Load and validate an ``episode-learning.json`` document (VK-172).

    >>> from pathlib import Path
    >>> EpisodeLearningLoader.__name__
    'EpisodeLearningLoader'
    """

    @abstractmethod
    def load(self, path: Path) -> dict[str, Any]:
        """Load and validate ``path``, raising ``VidkitError`` on schema errors."""

    @abstractmethod
    def validate(self, payload: dict[str, Any]) -> list[str]:
        """Return a list of human-readable validation errors (empty when valid)."""


class PresentationBuilder(ABC):
    """Build HTML/CSS/SVG presentation frames for ``TPL-01..08`` and ``PL-01`` (VK-173).

    >>> PresentationBuilder.__name__
    'PresentationBuilder'
    """

    @abstractmethod
    def build_frames(
        self,
        episode: dict[str, Any],
        assets_root: Path,
        width: int,
        height: int,
        strict_production: bool = True,
    ) -> list[dict[str, Any]]:
        """Return ordered frame specs ``{id, template, state, duration_sec, html}``."""


class BookletBuilder(ABC):
    """Build portrait booklet pages ``BK-01..06`` and static web reader HTML (VK-174).

    >>> BookletBuilder.__name__
    'BookletBuilder'
    """

    @abstractmethod
    def build_pages(
        self,
        episode: dict[str, Any],
        assets_root: Path,
        width: int,
        height: int,
        strict_production: bool = True,
    ) -> list[dict[str, Any]]:
        """Return ordered page specs ``{id, filename, html}`` for ``BK-01..06``."""

    @abstractmethod
    def build_index_html(
        self,
        episode: dict[str, Any],
        page_filenames: list[str],
        pdf_filename: str,
    ) -> str:
        """Return a responsive static ``index.html`` reader page."""


class HtmlRenderer(ABC):
    """Render an HTML document to a PNG image at exact pixel dimensions (VK-173, VK-174).

    >>> HtmlRenderer.__name__
    'HtmlRenderer'
    """

    @abstractmethod
    def render_png(self, html: str, out_png: Path, width: int, height: int) -> Path:
        """Render ``html`` to ``out_png`` at ``width x height`` and return ``out_png``."""


class PdfBookletWriter(ABC):
    """Merge rendered portrait PNG pages into a single PDF booklet (VK-174).

    >>> PdfBookletWriter.__name__
    'PdfBookletWriter'
    """

    @abstractmethod
    def write_pdf(self, png_paths: list[Path], out_pdf: Path) -> Path:
        """Write ``png_paths`` in order into ``out_pdf`` and return ``out_pdf``."""


__all__ = [
    "BookletBuilder",
    "EpisodeLearningLoader",
    "HtmlRenderer",
    "PdfBookletWriter",
    "PresentationBuilder",
]
