"""Splits a voice-over into sentences."""
from __future__ import annotations

from collections.abc import Iterable

from ..contracts.voice import SentenceSplitter

__all__ = ["AbbreviationSentenceSplitter"]

ENGLISH_ABBREVIATIONS = ("Mr.", "Mrs.", "Ms.", "Dr.", "St.", "No.", "ca.", "vs.", "c.")     # the list of the old `render_lib.sentences`, case as written there (`no.` is a word); a niche passes its own


class AbbreviationSentenceSplitter(SentenceSplitter):
    """A sentence ends at a word that ends with `.`, `?` or `!` when the next word starts with a capital letter, a digit or a quote; a word that ends with one of those
    followed by a closing quote always ends it. An abbreviation (the list given, matched with the case it is written in, or a single capital letter and a dot) does not end it. Curly quotes are straightened.

    >>> AbbreviationSentenceSplitter().split("Dr. Who came. Did he? Yes.")
    ['Dr. Who came.', 'Did he?', 'Yes.']
    """

    def __init__(self, abbreviations: Iterable[str] = ENGLISH_ABBREVIATIONS) -> None:
        self._abbreviations = frozenset(abbreviations)

    def _abbreviation(self, word: str) -> bool:
        return word in self._abbreviations or (len(word) == 2 and word[0].isupper() and word[1] == ".")

    def _ends(self, word: str, following: str | None) -> bool:
        if following is None:
            return True
        if word[-2:] in (".\"", "?\"", "!\""):
            return True
        if word[-1] in ".?!" and not self._abbreviation(word):
            return following[0].isupper() or following[0].isdigit() or following[0] == "\""
        return False

    def split(self, text: str) -> list[str]:
        words = text.replace("“", "\"").replace("”", "\"").replace("’", "'").split()
        out, current = [], []
        for k, word in enumerate(words):
            current.append(word)
            if self._ends(word, words[k + 1] if k + 1 < len(words) else None):
                out.append(" ".join(current))
                current = []
        return out
