"""The abstractions of working on a voice file: pauses, sentences, subtitles and cutting."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import SoundCue

from ..models.cue import Cue
from ..models.voice import Pause, PausePlan, Pauses, SentenceSpan, SubtitleDraft

__all__ = ["SceneVoiceJoiner", "AudioDecoder", "BedPlanner", "CaptionSplitter", "Freshness", "LevelMeter", "PauseDetector", "SentenceSplitter", "SentenceTimer", "SubtitleMaker", "VoiceRetimer", "VoiceTimeline"]


class PauseDetector(ABC):
    """Finds the silences of an audio file.

    >>> sorted(PauseDetector.__abstractmethods__)
    ['pauses']
    """

    @abstractmethod
    def pauses(self, path: Path, noise_db: float, min_seconds: float) -> Pauses:
        """Every silence at least `min_seconds` long below `noise_db`, and the length of the file; `AudioError` or a media error naming the file when it cannot be read."""


class AudioDecoder(ABC):
    """Turns any audio file into a mono 16-bit WAV that can be cut sample by sample.

    >>> sorted(AudioDecoder.__abstractmethods__)
    ['decode']
    """

    @abstractmethod
    def decode(self, source: Path, out: Path) -> Path:
        """Write `out` (mono, 16-bit PCM) from `source` and return it."""


class LevelMeter(ABC):
    """Reads the mean level of a sound file, as the `volumedetect` filter does.

    >>> sorted(LevelMeter.__abstractmethods__)
    ['mean_db']
    """

    @abstractmethod
    def mean_db(self, path: Path) -> float:
        """The mean volume in dB (below 0 for a file that is not at full scale)."""


class SentenceSplitter(ABC):
    """Splits the voice-over of a scene into sentences.

    >>> sorted(SentenceSplitter.__abstractmethods__)
    ['split']
    """

    @abstractmethod
    def split(self, text: str) -> list[str]:
        """The sentences in order, none empty; words are never lost or changed."""


class SentenceTimer(ABC):
    """Gives each sentence its seconds from the pauses of the voice.

    >>> sorted(SentenceTimer.__abstractmethods__)
    ['time']
    """

    @abstractmethod
    def time(self, sentences: Sequence[str], pauses: Pauses) -> list[tuple[float, float]]:
        """`(start, end)` for each sentence in order, contiguous around the pauses; `AudioError` when the voice has too few pauses for the sentences."""


class CaptionSplitter(ABC):
    """Splits a sentence into captions that can be read in the time given.

    >>> sorted(CaptionSplitter.__abstractmethods__)
    ['split']
    """

    @abstractmethod
    def split(self, sentence: str, start: float, end: float, pauses: Sequence[Pause] = ()) -> list[Cue]:
        """Cues that cover `start` to `end` without gap or overlap and hold every word of the sentence once. `pauses` are the silences inside the sentence: no cue may begin
        while the voice is silent before it, so a boundary that falls in or just before a pause moves to where the voice speaks again (VK-61)."""


class VoiceTimeline(ABC):
    """The sentences of a script placed in time on a voice file.

    >>> sorted(VoiceTimeline.__abstractmethods__)
    ['spans']
    """

    @abstractmethod
    def spans(self, scenes: Sequence[tuple[str, str]], voice: Path) -> list[SentenceSpan]:
        """One span per sentence of every scene in order; `AudioError` naming the voice file when the sentences and the pauses do not fit."""


class SubtitleMaker(ABC):
    """Makes subtitle cues from a voice file and its script.

    >>> sorted(SubtitleMaker.__abstractmethods__)
    ['make']
    """

    @abstractmethod
    def make(self, scenes: Sequence[tuple[str, str]], voice: Path) -> SubtitleDraft:
        """The cues, contiguous inside each sentence, and the notes asking for a listen."""


class VoiceRetimer(ABC):
    """Cuts a voice into sentences and joins them again with chosen pauses.

    >>> sorted(VoiceRetimer.__abstractmethods__)
    ['retime']
    """

    @abstractmethod
    def retime(self, scenes: Sequence[tuple[str, str]], voice: Path, plan: PausePlan, out: Path) -> Path:
        """Write `out` (mono WAV) with every kept sentence as spoken and only the silences changed; the input is never touched."""


class Freshness(ABC):
    """Says whether a made file is out of date with what it was made from.

    >>> sorted(Freshness.__abstractmethods__)
    ['is_stale']
    """

    @abstractmethod
    def is_stale(self, output: Path, inputs: Sequence[Path]) -> bool:
        """True when `output` does not exist or is older than any of `inputs`; `AudioError` naming the file when an input does not exist."""


class BedPlanner(ABC):
    """Chooses the sound cue of a music bed so it sits at the right level under the voice.

    >>> sorted(BedPlanner.__abstractmethods__)
    ['cue']
    """

    @abstractmethod
    def cue(self, path: Path, voice_mean_db: float, file_mean_db: float, below_db: float = 28.0) -> SoundCue:
        """The cue of the bed at 0 s, looped; `AudioError` naming the file when `below_db` is outside what the planner allows."""


class SceneVoiceJoiner(ABC):
    """Joins the voice clips of the scenes (one file for each scene) into the one voice file of a video.

    >>> sorted(SceneVoiceJoiner.__abstractmethods__)
    ['join', 'windows']
    """

    @abstractmethod
    def windows(self, clips: Sequence[Path], plan: PausePlan) -> list[tuple[float, float]]:
        """`(start, end)` in seconds of each clip in the file `join` writes for the same `clips` and `plan`; `AudioError` as `join` when `clips` is empty or a clip cannot be read."""

    @abstractmethod
    def join(self, clips: Sequence[Path], plan: PausePlan, out: Path) -> Path:
        """Write `out` (mono WAV): `plan.lead` of silence, the clips in the order given with `plan.scene_gap` between two scenes (`plan.before_last` before the last
        clip) and `plan.end` of silence; every clip as it is; `AudioError` naming the clip when it is not mono 16-bit after decoding or `clips` is empty."""
