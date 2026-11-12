"""Splits a sentence into captions timed by their share of the characters."""
from __future__ import annotations

from ..contracts.voice import CaptionSplitter
from ..models.cue import Cue

__all__ = ["CharShareCaptionSplitter"]


class CharShareCaptionSplitter(CaptionSplitter):
    """A caption holds at most `max_chars` characters and ends early at a word that ends with `.,:;?"` once it holds `punctuation_min`; a caption that would show for
    less than `min_seconds` (by its share of the characters) is merged with its neighbour, or the two are rebalanced when merging would pass `merge_max`. The time of
    the sentence is shared out by characters. The numbers are those of the old `render_lib.subs` (TX-2, TX-3).

    >>> [c.text for c in CharShareCaptionSplitter().split("Look at the handle, not the blade.", 0.0, 4.0)]
    ['Look at the handle, not the blade.']
    """

    def __init__(self, max_chars: int = 44, punctuation_min: int = 20, min_seconds: float = 0.8, merge_max: int = 68) -> None:
        self._max, self._punct, self._min, self._merge = max_chars, punctuation_min, min_seconds, merge_max

    def _chunks(self, sentence: str) -> list[str]:
        out, current = [], ""
        for word in sentence.split():
            joined = (current + " " + word).strip()
            if len(joined) > self._max and current:
                out.append(current)
                current = word
                continue
            current = joined
            if word[-1] in ".,:;?\"" and len(current) >= self._punct:
                out.append(current)
                current = ""
        return out + ([current] if current else [])

    def _fix_short(self, chunks: list[str], seconds: float) -> list[str]:
        while len(chunks) >= 2:
            total = sum(len(c) for c in chunks) or 1
            bad = next((i for i, c in enumerate(chunks) if seconds * len(c) / total < self._min), None)
            if bad is None:
                break
            j = bad - 1 if bad > 0 else 0
            merged = chunks[j] + " " + chunks[j + 1]
            words = merged.split()
            half = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:])))) if len(words) > 1 else 0
            parts = [" ".join(words[:half]), " ".join(words[half:])] if half else [merged]
            if len(merged) <= self._merge or min(len(p) for p in parts) * seconds / total < self._min:
                parts = [merged]
            chunks[j:j + 2] = parts
        return chunks

    def split(self, sentence: str, start: float, end: float) -> list[Cue]:
        chunks = self._fix_short(self._chunks(sentence), end - start)
        total, cursor, out = sum(len(c) for c in chunks) or 1, start, []
        for chunk in chunks:
            nxt = cursor + (end - start) * len(chunk) / total
            out.append(Cue(cursor, nxt, chunk))
            cursor = nxt
        return out
