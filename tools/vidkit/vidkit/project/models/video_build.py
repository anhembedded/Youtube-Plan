"""Values of a video build."""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING

from vidkit.core import Camera, CameraFactory, FootageSource, FrameBlender, ImageSampler, Loudness, MotionCache, Picture, PictureReference, SoundCue
from vidkit.scene import Scene

from .frame_info import LayerOrigin

if TYPE_CHECKING:
    from ..contracts.video_builder import MomentResolver

__all__ = ["BuiltVideo", "SceneScope"]


@dataclass(frozen=True)
class BuiltVideo:
    """What the builder gives the renderer: the whole scene, the sound cues (the voice first, then the sound effects, in video seconds), the voice file and the loudness the track is set to (None: left as mixed).

    >>> BuiltVideo(None, (), Path("v.mp3"), 10.0).seconds
    10.0
    """
    scene: Scene
    cues: tuple[SoundCue, ...]
    voice: Path
    seconds: float
    loudness: Loudness | None = None
    motion_cache: MotionCache | None = None
    scene_spans: tuple = ()
    intent_reports: tuple[tuple[str, tuple[tuple[int, str, str, str], ...]], ...] = ()
    subtitle_setup: tuple = ()
    motion_texts: tuple[tuple[str, str], ...] = ()    # `(VA id, text)` of every string in the `props` of the `motions`, for the missing-character lint (VK-108)
    scene_file: object | None = None    # the `SceneFileSpec` a timeline build was made from, so `video-sound` need not read a `scenes.json` (EPIC-041G)
    origins: Mapping[int, LayerOrigin] = field(default_factory=dict)    # `id()` of each layer made from the scene file -> where it was written (VK-107)
    plan: tuple | None = None    # `(timeline, placed clips, picture sizes)` the timeline build analysed, kept so the timeline lint does not analyse it again (VK-178)


@dataclass(frozen=True)
class SceneScope:
    """What an effect factory may use while it makes the layers of one scene: the scene's name, source line text and length, the pictures of the video by VA ID,
    the cameras of the scene by name, the video files of the clips by VA ID (`clips`, with the `footage` source that cuts them at `fps`), and the tools the effects are made with. `moment` turns a time written in the scene file into scene seconds (`scope.at(x)` is `moment.at(scope.name, x)`).

    >>> "moment" in SceneScope.__dataclass_fields__
    True
    """
    name: str
    source: str
    seconds: float
    size: tuple[int, int]
    pictures: Mapping[str, Picture | PictureReference]
    cameras: Mapping[str, Camera]
    sampler: ImageSampler
    blender: FrameBlender
    camera_factory: CameraFactory
    moment: MomentResolver
    clips: Mapping[str, Path] = field(default_factory=dict)
    footage: FootageSource | None = None
    fps: int | None = None
    source_size: int = 30
    motions: Mapping[str, dict] = field(default_factory=dict)
    motion_cache: MotionCache | None = None
    envelopes: Mapping[str, object] = field(default_factory=dict)  # sound name (`voice`, `music`) -> object with `get()` giving its `EnvelopeSamples` (VK-139)
    folder: Path | None = None                                      # the project folder: where files named in a layer (a track file) are read from
    sound_start: float = 0.0                                        # second of the sound at which this scene starts
    subjects: Mapping[str, tuple] = field(default_factory=dict)    # VA id -> boxes `(x0, y0, x1, y1)` of the main subject in picture pixels (VK-108)
    origin: tuple[str, str, bool] | None = None

    render_seconds: float | None = None
    slot_seconds: float | None = None

    def at(self, moment: object) -> float:
        """Scene seconds of a time written in the scene file."""
        return self.moment.at(self.name, moment)
