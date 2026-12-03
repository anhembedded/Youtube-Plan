"""The injected context of one render: no global state (VK-44)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from .types import Theme

if TYPE_CHECKING:
    from ..contracts.canvas_factory import CanvasFactory
    from ..contracts.fonts import FontSource
    from ..contracts.image_warper import ImageWarper
    from ..contracts.reporter import Reporter
    from ..contracts.text import TextRenderer

__all__ = ["Ctx"]


@dataclass(frozen=True)
class Ctx:
    """Theme plus the abstractions of `core` that a layer needs; `project` builds it.

    >>> ctx = Ctx(Theme(), fonts=None, reporter=None, text=None)
    >>> ctx.theme.title_y
    400
    """
    theme: Theme
    fonts: "FontSource"
    reporter: "Reporter"
    text: "TextRenderer"
    canvas_factory: "CanvasFactory | None" = None
    warper: "ImageWarper | None" = None
