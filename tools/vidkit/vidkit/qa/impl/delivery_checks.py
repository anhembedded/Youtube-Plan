"""The delivery rows of a video: container, subtitle track and what only a person can check (VK-105, D-186)."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from vidkit.core import DeliveryPlan, MediaFacts, VidkitError

from ..contracts.checks import DeliveryChecker, SubtitleExtractor
from ..models.review import CheckRow, SubtitleLine

__all__ = ["DeliveryChecks"]

PEOPLE = (("DL-4", "In a player: long video clean with the track off and back on; short video no doubled words, burned words readable and in the safe zone"),
          ("DL-5", "Subtitle words against the script, times against the real voice, Vietnamese glyphs shown right"),
          ("VO-1", "Voice and exported mix against the approved script: not checked by this tool; record take, hash, reviewer, differences, verdict"))


def _verdict(id_: str, check: str, value: str, ok: bool) -> CheckRow:
    return CheckRow(id_, check, value, "PASS" if ok else "FLAG")


def _timed(lines: Sequence[SubtitleLine]) -> list[tuple[int, int, tuple[str, ...]]]:
    return [(round(c.start * 1000), round(c.end * 1000), tuple(t.strip() for t in c.lines if t.strip())) for c in lines]


class DeliveryChecks(DeliveryChecker):
    """`DL-1` to `DL-3` are measured; `DL-4`, `DL-5` and `VO-1` are never `PASS` while somebody speaks. A track that matches its file proves nothing about the voice.

    >>> DeliveryChecks(None).rows(Path("a.mkv"), MediaFacts(90, 160, 10.0, 1.0, 1, 1, "matroska,webm"))[0].verdict
    'PASS'
    """

    def __init__(self, extractor: SubtitleExtractor) -> None:
        self._extractor = extractor

    def rows(self, path: Path, facts: MediaFacts, plan: DeliveryPlan | None = None, expected: Sequence[SubtitleLine] | None = None) -> list[CheckRow]:
        out = [_verdict("DL-1", "The container is Matroska", facts.container or "unknown", "matroska" in facts.container)]
        if plan is None:
            return out
        if not plan.speech:
            out.append(_verdict("DL-2", "No speech: no subtitle track", f"N/A - no speech, tracks={len(facts.subtitles)}", not facts.subtitles))
            return out + [CheckRow(i, c, "N/A - no speech", "INFO") for i, c in (("DL-3", "Track text and times"), *PEOPLE)]
        out.append(self._track(facts, plan))
        out.append(self._words(path, facts, plan, expected))
        return out + [CheckRow(i, c, "needs a person", "REVIEW") for i, c in PEOPLE]

    @staticmethod
    def _track(facts: MediaFacts, plan: DeliveryPlan) -> CheckRow:
        found = "; ".join(f"{s.codec} {s.language} default={int(s.default)} forced={int(s.forced)}" for s in facts.subtitles) or "no track"
        if plan.burned:
            return _verdict("DL-2", "Burned-in short: no embedded subtitle track", found, not facts.subtitles)
        check = f"One SubRip track, language {plan.language}, default={int(plan.track_default)}, forced=0"
        ok = len(facts.subtitles) == 1 and (s := facts.subtitles[0]).codec in ("subrip", "srt") and s.language == plan.language and s.default == plan.track_default and not s.forced
        return _verdict("DL-2", check, found, bool(ok))

    def _words(self, path: Path, facts: MediaFacts, plan: DeliveryPlan, expected: Sequence[SubtitleLine] | None) -> CheckRow:
        if plan.burned:
            return CheckRow("DL-3", "Track text and times", "N/A - burned-in short (_CC_youtube.srt sidecar)", "INFO")
        check = "The track holds the cues of the delivery SRT (times in ms and words)"
        if expected is None:
            return CheckRow("DL-3", check, "no delivery SRT given", "REVIEW")
        if not facts.subtitles:
            return _verdict("DL-3", check, "no track", False)
        try:
            got = _timed(self._extractor.extract(path))
        except VidkitError as e:
            return _verdict("DL-3", check, str(e), False)
        want = _timed(expected)
        first = next((k for k, (a, b) in enumerate(zip(got, want), 1) if a != b), None)
        value = f"cues={len(got)} of {len(want)}" + (f", first difference at cue {first}" if first else "")
        return _verdict("DL-3", check, value, got == want)
