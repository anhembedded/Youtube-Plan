"""Splits a sentence into captions timed by their share of the characters."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.voice import CaptionSplitter
from ..models.cue import Cue
from ..models.voice import Pause

__all__ = ["CharShareCaptionSplitter"]


class CharShareCaptionSplitter(CaptionSplitter):
    """A caption holds at most `max_chars` characters and ends early at a word that ends with `.,:;?"` once it holds `punctuation_min`; a caption that would show for
    less than `min_seconds` (by its share of the characters) is merged with its neighbour, or the two are rebalanced when merging would pass `merge_max`. The time of
    the sentence is shared out by characters over the time the voice speaks (the pauses inside the sentence are not shared out); a boundary that falls in a pause, or
    within `reach` seconds of one (`punctuation_reach` when the caption before it ends with punctuation, where the voice most often stops), moves to the end of the pause, where the voice speaks again, so a caption does not show before its words begin (VK-61). The numbers are those of the old `render_lib.subs` (TX-2, TX-3).

    >>> [c.text for c in CharShareCaptionSplitter().split("Look at the handle, not the blade.", 0.0, 4.0)]
    ['Look at the handle, not the blade.']
    """

    APART = 0.2        # two edges are at least this far apart: moving an edge to the end of a pause must not leave a caption with no time (VK-61)

    def __init__(self, max_chars: int = 44, punctuation_min: int = 20, min_seconds: float = 0.8, merge_max: int = 68, reach: float = 0.4, punctuation_reach: float = 1.0) -> None:
        self._max, self._punct, self._min, self._merge = max_chars, punctuation_min, min_seconds, merge_max
        self._reach, self._punct_reach = reach, punctuation_reach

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

    def split(self, sentence: str, start: float, end: float, pauses: Sequence[Pause] = ()) -> list[Cue]:
        chunks = self._fix_short(self._chunks(sentence), end - start)
        total, inner = sum(len(c) for c in chunks) or 1, sorted((p.start, p.end) for p in pauses if start < p.start and p.end < end)
        if not inner:
            cursor, out = start, []
            for chunk in chunks:
                nxt = cursor + (end - start) * len(chunk) / total
                out.append(Cue(cursor, nxt, chunk))
                cursor = nxt
            return out
        speech, done, edges = (end - start) - sum(b - a for a, b in inner), 0, [start]
        for i, chunk in enumerate(chunks[:-1], 1):
            done += len(chunk)
            raw = self._at_speech_time(start, done / total * speech, inner)
            moved = self._move_past_pauses(raw, inner, chunk[-1] in ".,:;?\"")
            room = end - self.APART * (len(chunks) - i)                 # the captions still to come need this much of the sentence
            edges.append(moved if edges[-1] + self.APART <= moved <= room else min(max(raw, edges[-1] + self.APART), room))
        edges.append(end)
        return [Cue(a, b, c) for a, b, c in zip(edges, edges[1:], chunks)]

    @staticmethod
    def _at_speech_time(start: float, spoken: float, inner: list[tuple[float, float]]) -> float:
        """The second at which `spoken` seconds of speech have gone by, counting from `start` and skipping the pauses."""
        t = start
        for a, b in inner:
            if spoken <= a - t:
                return t + spoken
            spoken -= a - t
            t = b
        return t + spoken

    def _move_past_pauses(self, edge: float, inner: list[tuple[float, float]], at_punctuation: bool) -> float:
        """`edge`, or the end of the pause it falls in or comes near (the share of the characters is only an estimate of where a caption begins): within `reach` seconds,
        or `punctuation_reach` when the caption before it ends with punctuation."""
        reach = self._punct_reach if at_punctuation else self._reach
        return next((b for a, b in inner if a - reach <= edge <= b + reach), edge)
