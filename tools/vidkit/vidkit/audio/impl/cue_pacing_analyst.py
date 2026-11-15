"""Measures the pace of a voice from the cues of its subtitles."""
from __future__ import annotations

from collections.abc import Sequence

from ..contracts.pacing import PacingAnalyst
from ..models.cue import Cue
from ..models.pacing import PacingFinding, PacingReport, PacingRules, PauseMark, SceneStats

__all__ = ["CuePacingAnalyst"]


class CuePacingAnalyst(PacingAnalyst):
    """A pause is the gap between one cue and the next (the subtitles are cut at the pauses of the voice, VK-24); a stretch of speech is a run of cues with gaps shorter than
    `rules.run_break`. The words of the cues and of the script are counted together to know which cue holds the word a mark follows.

    >>> CuePacingAnalyst().analyse([("SC-1", "a b")], [], [Cue(0.0, 1.0, "a b")], PacingRules()).stats[0].scene
    'SC-1'
    """

    def analyse(self, texts: Sequence[tuple[str, str]], marks: Sequence[PauseMark], cues: Sequence[Cue], rules: PacingRules) -> PacingReport:
        ends, total = [], 0                                        # cumulative word count at the end of each cue
        for c in cues:
            total += len(c.text.split())
            ends.append(total)
        offsets, scene_ends, run = {}, [], 0
        for name, text in texts:
            offsets[name] = run
            run += len(text.split())
            scene_ends.append((name, run))
        findings = [f for mark in marks if (f := self._check_mark(mark, offsets, ends, cues, rules)) is not None]
        findings += self._runs(cues, ends, scene_ends, rules)
        return PacingReport(self._stats(cues, ends, scene_ends, rules), tuple(sorted(findings, key=lambda f: f.second)))

    @staticmethod
    def _scene_of(word: int, scene_ends: list[tuple[str, int]]) -> str:
        return next((name for name, end in scene_ends if word <= end), scene_ends[-1][0] if scene_ends else "")

    def _check_mark(self, mark: PauseMark, offsets: dict[str, int], ends: list[int], cues: Sequence[Cue], rules: PacingRules) -> PacingFinding | None:
        word = offsets.get(mark.scene, 0) + mark.after_word
        if word not in ends:
            at = next((i for i, e in enumerate(ends) if e >= word), len(cues) - 1)
            return PacingFinding("PACE-MARK", mark.scene, cues[at].start,
                                 f"the pause `{mark.kind}` after word {mark.after_word} is inside a sentence, so the voice has no gap there to measure: put the mark at the end of a sentence")
        i = ends.index(word)
        if i + 1 >= len(cues):
            return None
        gap, (low, high) = cues[i + 1].start - cues[i].end, rules.range_of(mark.kind)
        if gap < low:
            return PacingFinding("PACE-SHORT", mark.scene, cues[i].end, f"the pause `{mark.kind}` after \"{self._tail(cues[i])}\" is {gap:.2f} s, shorter than the {low:g} to {high:g} s asked for: leave a longer pause")
        if gap > high:
            return PacingFinding("PACE-LONG", mark.scene, cues[i].end, f"the pause `{mark.kind}` after \"{self._tail(cues[i])}\" is {gap:.2f} s, longer than the {low:g} to {high:g} s asked for: shorten the pause")
        return None

    @staticmethod
    def _tail(cue: Cue) -> str:
        return " ".join(cue.text.split()[-4:])

    @staticmethod
    def _stretches(cues: Sequence[Cue], rules: PacingRules) -> list[tuple[int, int]]:
        """`(first cue, last cue)` of each stretch of speech."""
        out, first = [], 0
        for i in range(1, len(cues) + 1):
            if i == len(cues) or cues[i].start - cues[i - 1].end >= rules.run_break:
                out.append((first, i - 1))
                first = i
        return out if cues else []

    def _runs(self, cues: Sequence[Cue], ends: list[int], scene_ends: list[tuple[str, int]], rules: PacingRules) -> list[PacingFinding]:
        found = []
        for a, b in self._stretches(cues, rules):
            length = cues[b].end - cues[a].start
            if length > rules.longest_speech:
                found.append(PacingFinding("PACE-RUN", self._scene_of(ends[a], scene_ends), cues[a].start,
                                           f"{length:.0f} s of speech with no breath of {rules.run_break:g} s or more (the limit is {rules.longest_speech:g} s): add a pause or split the paragraph"))
        return found

    def _stats(self, cues: Sequence[Cue], ends: list[int], scene_ends: list[tuple[str, int]], rules: PacingRules) -> tuple[SceneStats, ...]:
        stretches, out, first_word = self._stretches(cues, rules), [], 0
        for name, last_word in scene_ends:
            idx = [i for i, e in enumerate(ends) if e > first_word and (i == 0 or ends[i - 1] < last_word)]
            first_word = last_word
            if not idx:
                out.append(SceneStats(name, 0.0, 0, 0.0, 0.0))
                continue
            a, b = idx[0], idx[-1]
            seconds = cues[b].end - cues[a].start
            breaths = sum(1 for i in range(a + 1, b + 1) if cues[i].start - cues[i - 1].end >= rules.run_break)
            longest = max((cues[y].end - cues[x].start for x, y in stretches if x <= b and y >= a), default=0.0)
            out.append(SceneStats(name, seconds, breaths, breaths / (seconds / 60) if seconds > 0 else 0.0, longest))
        return tuple(out)
