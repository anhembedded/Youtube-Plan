"""Wires the timeline path of a project: the one place that picks the parts of `TimelineVideoBuilder` (VK-168)."""
from __future__ import annotations

from vidkit.assets import ImageStore, MarkdownAssetRegister
from vidkit.audio import CharShareCaptionSplitter, SrtWriter
from vidkit.core import Reporter
from vidkit.media import FfprobeAudioProbe
from vidkit.timeline import EditDefaults, GeometryEditChecker, GraphEditResolver, JsonEditParser, RatioFrameFitter, SceneEditCompiler

from ..contracts.audio_planner import AudioPlanner
from ..contracts.timeline_analyst import TimelineAnalyst
from ..models.niche_pack import NichePack
from .hashed_voice_joiner import HashedVoiceJoiner
from .image_picture_sizer import ImagePictureSizer
from .project_scene_builder import ProjectSceneBuilder
from .scene_file_reader import SceneFileReader
from .scene_key_catalogue import SceneKeyCatalogue
from .sound_mixer_wiring import make_sound_mixer
from .splitter_caption_planner import SplitterCaptionPlanner
from .standard_timeline_analyst import StandardTimelineAnalyst
from .timeline_video_builder import TimelineVideoBuilder

__all__ = ["edit_defaults", "timeline_analyst", "timeline_builder"]


def edit_defaults(pack: NichePack) -> EditDefaults:
    """What the niche pack decides for a timeline: the join between clips, the one named transition `default`, the camera curve and the bed range (code rules 9).

    >>> edit_defaults(NichePack("N")).join_fx.startswith("FX")
    True
    """
    join = pack.join
    return EditDefaults(join.fx, join.seconds, (("default", (join.fx, join.seconds)),), "smooth", pack.bed_below_db, pack.bed_default_db)


def timeline_analyst(pack: NichePack) -> TimelineAnalyst:
    """The analyst of a project's timeline for the niche of `pack`; it draws nothing (`video-timeline`).

    >>> timeline_analyst(NichePack("N")).analyse.__name__
    'analyse'
    """
    fitter = RatioFrameFitter()
    return StandardTimelineAnalyst(ImagePictureSizer(ImageStore(pack.assets.max_image_bytes)), FfprobeAudioProbe(), MarkdownAssetRegister(dropped=pack.script.dropped), JsonEditParser(),
                                   GraphEditResolver(), SceneKeyCatalogue(), edit_defaults(pack), lambda size: GeometryEditChecker(fitter, size))


def timeline_builder(scenes: ProjectSceneBuilder, audio: AudioPlanner, pack: NichePack, dry: bool = False, portrait: bool = False, reporter: Reporter | None = None) -> TimelineVideoBuilder:
    """The builder of a project whose `inputs` name a timeline; the scene builder and the audio planner are the ones every other path uses.

    >>> timeline_builder.__name__
    'timeline_builder'
    """
    style = pack.subtitles_portrait if (portrait and pack.subtitles_portrait is not None) else pack.subtitles
    captions = SplitterCaptionPlanner(CharShareCaptionSplitter(style.max_chars, style.punctuation_min, style.min_seconds, style.merge_max))
    return TimelineVideoBuilder(timeline_analyst(pack), SceneEditCompiler(RatioFrameFitter()), scenes, audio, SceneFileReader(pack.particle_presets, pack.looks, pack.easings, pack.defaults),
                                HashedVoiceJoiner(make_sound_mixer(reporter=reporter), reporter=reporter), captions, SrtWriter(), edit_defaults(pack), dry, reporter=reporter)
