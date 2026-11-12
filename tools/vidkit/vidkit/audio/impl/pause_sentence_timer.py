"""Matches the sentences of a script to the pauses of a voice."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.voice import SentenceTimer
from ..models.errors import AudioError
from ..models.voice import Pauses

__all__ = ["PauseSentenceTimer"]



class PauseSentenceTimer(SentenceTimer):
    """Each sentence end is a pause of the voice. The first sentence starts after the silence at the start of the file and the last ends where the closing silence
    begins; each of the other ends is the pause that best fits where the sentence should end by its share of the characters (`spread` of the speech wide), longer
    pauses preferred (up to `longest` seconds); the pauses chosen are in order. This is the method of the old `make_srt.py`.

    >>> PauseSentenceTimer().time.__name__
    'time'
    """

    def __init__(self, spread: float = 0.04, longest: float = 1.5, reward: float = 3.0) -> None:
        self._spread, self._longest, self._reward = spread, longest, reward

    def time(self, sentences: Sequence[str], pauses: Pauses) -> list[tuple[float, float]]:
        n, total = len(sentences), pauses.total
        if n < 2:
            raise AudioError("fewer than two sentences: nothing to match to the pauses", fix="give the script at least two sentences")
        gaps = [(g.start, g.end) for g in pauses.gaps]
        lead = gaps[0][1] if gaps and gaps[0][0] < 0.05 else 0.0         # 0.05 s: a silence this close to 0 is the start of the file (the old tool)
        tail = gaps[-1][0] if gaps and gaps[-1][1] >= total - 0.05 else total
        inner = [g for g in gaps if g[0] > lead + 0.05 and g[1] < tail - 0.05]
        if len(inner) < n - 1:
            raise AudioError(f"found {len(inner)} pauses for {n} sentences", fix="lower the shortest pause or raise the noise level, or check that the voice reads the script")
        chars = [len(s) for s in sentences]
        expected = [lead + (tail - lead) * sum(chars[:i + 1]) / sum(chars) for i in range(n - 1)]
        pick = self._best(expected, inner, tail - lead)
        edges = [lead] + [x for j in pick for x in inner[j]] + [tail]
        return [(edges[2 * i], edges[2 * i + 1]) for i in range(n)]

    def _cost(self, expected: float, gap: tuple[float, float], span: float) -> float:
        return (((gap[0] + gap[1]) / 2 - expected) / (self._spread * span)) ** 2 - self._reward * min(gap[1] - gap[0], self._longest)

    def _best(self, expected: Sequence[float], inner: Sequence[tuple[float, float]], span: float) -> list[int]:
        """The index of the pause for each sentence end: the cheapest increasing choice (dynamic programming over sentences and pauses)."""
        n, m, INF = len(expected), len(inner), float("inf")
        best = [[INF] * m for _ in range(n)]
        back = [[-1] * m for _ in range(n)]
        for j in range(m):
            best[0][j] = self._cost(expected[0], inner[j], span)
        for i in range(1, n):
            run, arg = INF, -1
            for j in range(m):
                if j >= 1 and best[i - 1][j - 1] < run:
                    run, arg = best[i - 1][j - 1], j - 1
                if run < INF:
                    best[i][j], back[i][j] = run + self._cost(expected[i], inner[j], span), arg
        j = min(range(m), key=lambda k: best[n - 1][k])
        pick = [j]
        for i in range(n - 1, 0, -1):
            j = back[i][j]
            pick.append(j)
        return pick[::-1]
