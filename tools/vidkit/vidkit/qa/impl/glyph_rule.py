"""VK-108: every character of a text exists in a font of the project."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from PIL import ImageFont

from vidkit.core import Ctx
from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["GlyphRule", "missing_chars"]

NOT_A_CHARACTER = "\U0010FFFD"     # a private-use code point no font has: its bitmap is the font's own "missing" box


def _bitmap(font: ImageFont.FreeTypeFont, ch: str) -> tuple:
    mask = font.getmask(ch)
    return mask.size, bytes(mask)


def missing_chars(text: str, faces: Sequence) -> tuple[set[str], int]:
    """`(characters that no face has, number of faces that could not be checked)`. A character is missing from a face when its bitmap equals the bitmap of U+10FFFD; a face that is not a
    FreeType font, or whose missing box is empty, cannot be checked.

    >>> missing_chars("a", ())
    (set(), 0)
    """
    checked, blind = [], 0
    for face in faces:
        if not isinstance(face, ImageFont.FreeTypeFont) or _bitmap(face, NOT_A_CHARACTER)[0][0] == 0:
            blind += 1
        else:
            checked.append((face, _bitmap(face, NOT_A_CHARACTER)))
    chars = {c for c in text if not c.isspace() and c.isprintable()}
    if not checked:
        return set(), blind
    return {c for c in chars if all(_bitmap(face, c) == notdef for face, notdef in checked)}, blind


class GlyphRule(LintRule):
    """Reports a character of a layer's text, or of a `motions` text, that none of the faces of the font source has: it would be drawn as an empty box. Only a character missing from **every** face is
    reported, because a layer does not say which face it draws with, so a role font that lacks a diacritic does not raise a false alarm; a character present in some face but missing from the one a
    layer really uses is not caught. A face that cannot be checked is mentioned once in the messages. `motion_texts` is `(VA id, text)` of the strings in the `props` of the `motions`.

    >>> GlyphRule(None).code
    'LINT-GLYPH'
    """

    def __init__(self, ctx: Ctx, motion_texts: Sequence[tuple[str, str]] = (), pointers: Mapping[int, str] | None = None) -> None:
        self._ctx, self._motion, self._pointers = ctx, tuple(motion_texts), pointers or {}

    @property
    def code(self) -> str:
        return "LINT-GLYPH"

    @staticmethod
    def _describe(chars: set[str]) -> str:
        return ", ".join(f"{c!r} (U+{ord(c):04X})" for c in sorted(chars))

    def check(self, scene: Scene) -> list[Finding]:
        if self._ctx is None or self._ctx.fonts is None:
            return []
        faces = self._ctx.fonts.faces()
        found, noted = [], False
        for i in items(scene):
            gone, blind = missing_chars(i.layer.text, faces)
            if blind and not noted and self._ctx.reporter is not None:
                self._ctx.reporter.info(f"LINT-GLYPH: {blind} of {len(faces)} faces cannot be checked for missing characters (not a FreeType font, or an empty missing box)")
                noted = True
            if gone:
                found.append(Finding(self.code, f"the text has characters no font of the project has: {self._describe(gone)}", i.scene, i.start, severity="warning",
                                     pointer=self._pointers.get(id(i.layer)), fix="use a font that has the characters (a `fonts` entry of the niche pack) or change the text"))
        for va, text in self._motion:
            gone, _ = missing_chars(text, faces)
            if gone:
                found.append(Finding(self.code, f"the text {text!r} of `motions[{va!r}]` has characters no font of the project has: {self._describe(gone)}", severity="warning",
                                     fix="use a font that has the characters or change the text in `props` of the motion"))
        return found
