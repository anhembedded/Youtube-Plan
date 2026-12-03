"""Finds when each scene is said by matching the words of the script with the words of the subtitles."""
from __future__ import annotations

import re
from bisect import bisect_left
from collections.abc import Sequence

from ..contracts.speech import SceneAligner
from ..models.cue import Cue, SceneSpan
from ..models.errors import AudioError

__all__ = ["WordSceneAligner"]


def _norm(word: str) -> str:
    return re.sub(r"[^\w']", "", word.replace("’", "'").lower())


_BREAKS = r"[\s—–]+"


def _tokens(text: str) -> list[str]:
    """The words of a text: split at spaces and at a long dash (an em or en dash glued to its words, as in `topknot—the`, joined two words into one and a phrase could not be found).

    >>> _tokens("a coiled topknot—the Great One")
    ['a', 'coiled', 'topknot', 'the', 'Great', 'One']
    """
    return [t for t in re.split(_BREAKS, text) if t]


def _times(cues: Sequence[Cue]) -> list[tuple[str, float]]:
    """Every word of the cues with the second it starts, spread evenly through its cue."""
    out = []
    for cue in cues:
        words = _tokens(cue.text)
        out.extend((_norm(w), cue.start + (cue.end - cue.start) * k / len(words)) for k, w in enumerate(words))
    return out


def _ends(cues: Sequence[Cue]) -> list[float]:
    """The second each word of the cues is done: the start of its neighbour in the cue, or the end of the cue for the last word."""
    out = []
    for cue in cues:
        n = len(_tokens(cue.text))
        out.extend(cue.start + (cue.end - cue.start) * (k + 1) / n for k in range(n))
    return out


class WordSceneAligner(SceneAligner):
    """The subtitles are a transcript of the script, so the words match one for one; a mismatch is an error naming the word. A scene starts at the second its
    first word is said (the first scene starts at 0) and ends where the next begins.

    >>> WordSceneAligner().align.__name__
    'align'
    """

    def align(self, scenes: Sequence[tuple[str, str]], cues: Sequence[Cue], tail: float = 0.0) -> list[SceneSpan]:
        spoken = _times(cues)
        script = [(name, _norm(w)) for name, text in scenes for w in _tokens(text)]
        if [w for w, _ in spoken] != [w for _, w in script]:
            bad = next((i for i, (a, b) in enumerate(zip([w for w, _ in spoken], [w for _, w in script])) if a != b), min(len(spoken), len(script)))
            where = script[bad][0] if bad < len(script) else scenes[-1][0]
            second = spoken[bad][1] if bad < len(spoken) else cues[-1].end
            raise AudioError(f"the subtitle words differ from the script at word {bad} ({[w for w, _ in spoken][bad:bad + 3]} against {[w for _, w in script][bad:bad + 3]})",
                             scene=where, second=second, fix="make the subtitles from the script again")
        names = [n for n, _ in scenes]
        if len(set(names)) != len(names):
            raise AudioError("two scenes of the script have the same name", scene=next(n for n in names if names.count(n) > 1), fix="give every scene its own name")
        first: dict[str, float] = {}
        for (name, _), (_, t) in zip(script, spoken):
            first.setdefault(name, t)
        empty = next((n for i, n in enumerate(names) if i and n not in first), None)
        if empty is not None:
            raise AudioError("a scene has no voice-over words, so its time cannot be found", scene=empty, fix="write its voice-over in the script table or remove the scene")
        starts = [0.0 if i == 0 else first[n] for i, n in enumerate(names)]
        ends = starts[1:] + [cues[-1].end + tail]
        return [SceneSpan(n, s, e) for n, s, e in zip(names, starts, ends)]

    def time_of(self, phrase: str, scene_text: str, span: SceneSpan, cues: Sequence[Cue], end: bool = False) -> float:
        words, target = _tokens(scene_text), _tokens(phrase)
        norm = [_norm(w) for w in words]
        want = [_norm(w) for w in target]
        k = next((i for i in range(len(norm) - len(want) + 1) if norm[i:i + len(want)] == want), None)
        if k is None:
            raise AudioError(f"the phrase {phrase!r} is not in the scene text", scene=span.name, fix="use words that appear in the voice-over of that scene")
        spoken = _times(cues)
        first = bisect_left([t for _, t in spoken], span.start - 1e-9)
        return _ends(cues)[first + k + len(want) - 1] if end else spoken[first + k][1]
