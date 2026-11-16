"""Matches the sentences of a script to the longest pauses of a voice."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.voice import SentenceTimer
from ..models.errors import AudioError
from ..models.voice import Pauses

__all__ = ["LongestPauseSentenceTimer"]

EDGE = 0.05      # a silence this close to the start or the end of the file is the silence at its edge (as in `PauseSentenceTimer`)


class LongestPauseSentenceTimer(SentenceTimer):
    """For a voice that stops longer at the end of a sentence than at a comma: the `n - 1` longest pauses between the first and the last sound are the ends of the `n`
    sentences, whatever the length of the words (`PauseSentenceTimer` weighs the length of the words and can take a comma for the end of a short sentence). The first sentence
    starts after the silence at the start of the file and the last ends where the closing silence begins.

    >>> LongestPauseSentenceTimer().time.__name__
    'time'
    """

    def time(self, sentences: Sequence[str], pauses: Pauses) -> list[tuple[float, float]]:
        n, total = len(sentences), pauses.total
        if n < 2:
            raise AudioError("fewer than two sentences: nothing to match to the pauses", fix="give the script at least two sentences")
        gaps = [(g.start, g.end) for g in pauses.gaps]
        lead = gaps[0][1] if gaps and gaps[0][0] < EDGE else 0.0
        tail = gaps[-1][0] if gaps and gaps[-1][1] >= total - EDGE else total
        inner = [g for g in gaps if g[0] > lead + EDGE and g[1] < tail - EDGE]
        if len(inner) < n - 1:
            raise AudioError(f"found {len(inner)} pauses for {n} sentences", fix="lower the shortest pause or raise the noise level, or check that the voice reads the script")
        chosen = sorted(sorted(inner, key=lambda g: g[0] - g[1])[:n - 1])          # the longest n - 1, back in order
        edges = [lead] + [x for g in chosen for x in g] + [tail]
        return [(edges[2 * i], edges[2 * i + 1]) for i in range(n)]
