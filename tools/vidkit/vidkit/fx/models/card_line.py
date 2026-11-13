"""One line of a text card with the role it plays."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["CARD_STYLES", "CardLine"]

CARD_STYLES = ("title", "strong", "body", "accent", "rule")


@dataclass(frozen=True)
class CardLine:
    """`style` is one of `title` (accent colour, bold, larger), `strong` (text colour, bold: what a plain line is), `body` (text colour, regular, smaller), `accent` (accent colour,
    regular, smallest) or `rule` (a thin divider; its text is ignored).

    >>> CardLine("DUC PHO, 1967", "title").style
    'title'
    """
    text: str = ""
    style: str = "strong"

    def __post_init__(self) -> None:
        if self.style not in CARD_STYLES:
            raise VidkitError(f"card line style `{self.style}` is not one of {', '.join(CARD_STYLES)}", fix="use title, strong, body, accent or rule")
