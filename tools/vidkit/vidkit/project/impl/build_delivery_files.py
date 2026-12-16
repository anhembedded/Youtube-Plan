"""The files that go with one built video (VK-103, VK-104, D-186)."""
from __future__ import annotations

import os
from pathlib import Path

from vidkit.audio import AudioError, CueClipper, SubtitleReader, SubtitleWriter
from vidkit.core import DeliveryPlan, SubtitleTrack, VidkitError
from vidkit.qa import SubtitleLine

from ..contracts.delivery import DeliveryPolicy
from ..contracts.delivery_files import DeliveryFiles
from ..contracts.delivery_record import DeliveryRecord
from ..models.video_project import VideoProject

__all__ = ["BuildDeliveryFiles"]


class BuildDeliveryFiles(DeliveryFiles):
    """One object serves one build: `prepare`, then `check_audio_only` for a new sound only, then `commit` after the video was made, and `discard` always.

    >>> BuildDeliveryFiles.prepare.__name__
    'prepare'
    """

    def __init__(self, policy: DeliveryPolicy, reader: SubtitleReader, writer: SubtitleWriter, clipper: CueClipper, record: DeliveryRecord) -> None:
        self._policy, self._reader, self._writer, self._clipper, self._record = policy, reader, writer, clipper, record
        self._plan: DeliveryPlan | None = None
        self._srt: Path | None = None
        self._expected: list[SubtitleLine] | None = None
        self.track: SubtitleTrack | None = None
        self._temp: Path | None = None
        self._pending: tuple = ()

    @property
    def plan(self) -> DeliveryPlan:
        return self._plan

    @property
    def srt(self) -> Path | None:
        return self._srt

    @property
    def expected(self) -> list[SubtitleLine] | None:
        return self._expected

    def invalidate(self) -> None:
        self._pending[1].unlink(missing_ok=True)

    def prepare(self, project: VideoProject, suffix: str, setup: tuple, seconds: float) -> None:
        self._plan = self._policy.plan(project)
        source = self._reader.read(project.subtitles)
        cues = self._clipper.clip(source, 0.0, seconds) if self.plan.speech else []
        if self.plan.speech and not cues:
            raise AudioError("no subtitle cue is inside the video", file=str(project.subtitles), fix="run video-subtitles, or check the times of the cues")
        base = Path(project.output)
        names = [base / f"{project.name}{suffix}.srt", base / f"{project.name}{suffix}_CC_youtube.srt"]
        self._srt = base / self._policy.srt_name(project.name, suffix, self.plan) if self.plan.speech else None
        stale = [p for p in names if p != self.srt and p.resolve() != Path(project.subtitles).resolve()]
        record = base / f"{project.name}{suffix}.delivery.json"
        fingerprint = self._record.fingerprint(self.plan, setup, cues if self.plan.speech else source)
        self._pending = (stale, record, fingerprint, cues)
        self._expected = [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in cues] if self.plan.speech else None

    def check_audio_only(self, video: Path) -> None:
        if not Path(video).exists():
            raise VidkitError(f"cannot use --audio-only: {video} does not exist", file=str(video),
                              fix="run a full build before --audio-only (an older .mp4 is not reused)")
        _, record, fingerprint, _ = self._pending
        kept = self._record.read(record)
        if kept != fingerprint:
            why = "there is no delivery record of that video" if kept is None else "the subtitles in the picture or their times changed"
            raise VidkitError(f"cannot use --audio-only: {why}", file=str(record), fix="run a full build")

    def open(self) -> SubtitleTrack | None:
        """Write the temporary subtitle file and return the track to mux (`None` when burned-in or without speech)."""
        if self.srt is None:
            return None
        self._temp = self.srt.with_name(f".{self.srt.stem}.tmp.srt")
        self._writer.write(self._pending[3], self._temp, keep_lines=True)
        self.track = None if self.plan.burned else SubtitleTrack(self._temp, self.plan.language, self.plan.title, self.plan.track_default)
        return self.track

    def discard(self) -> None:
        if self._temp is not None:
            self._temp.unlink(missing_ok=True)
        if self.track is not None:
            self.track.path.unlink(missing_ok=True)

    def commit(self) -> SubtitleTrack | None:
        stale, record, fingerprint, _ = self._pending
        self.invalidate()                      # first: if anything below fails, no record vouches for a picture it does not describe
        if self._temp is not None and self._temp.exists():
            os.replace(self._temp, self.srt)
        for path in stale:
            path.unlink(missing_ok=True)
        self._record.write(record, fingerprint)
        return self.track
