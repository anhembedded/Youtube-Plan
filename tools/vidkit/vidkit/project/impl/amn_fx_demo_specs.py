"""The effect demos of the AMN-8 look: a bronze sword, a second sword and a map, with the channel's sound effects."""
from __future__ import annotations

from pathlib import Path

from vidkit.assets import AssetError
from vidkit.core import (CameraBox, CameraFactory, CameraKey, Composition, FocusCropPlanner, FrameBlender, ImageSampler, Picture, SmoothStep, SoundCue)
from vidkit.fx import (ArtilleryFlash, DetailGrid, DocumentHighlight, GridCell, HighlightMark, ImageLayer, InfoCard, Loupe, MapJourney, MicroPush, PanTiltReveal, QuestionCard, ScaleBracket, SoftOpen, SourceLineLayer, SplitCompare,
                       Spotlight, TextLayer, TwoLayerCard, Wipe)
from vidkit.niche import ImageSource
from vidkit.scene import Crossfade, Join, Layer, LayeredScene, Scene, SequentialScene, Slot, Transition

from ..contracts.fx_demos import FxDemoSpecs
from ..models.fx_demo import DemoArt, FxDemo

__all__ = ["AmnFxDemoSpecs"]

# (sound ID, level against the voice in dB, mean volume of the file in dB measured with ffmpeg volumedetect on 2026-11-12), from the channel's sound list.
SOUNDS = (("SFX-01", -19, -41.1), ("SFX-02", -20, -24.6), ("SFX-03", -27, -39.6), ("SFX-04", -22, -53.2), ("SFX-05", -16, -30.2),
          ("SFX-06", -18, -52.3), ("SFX-07", -16, -40.2), ("SFX-08", -22, -39.7))
VOICE_MEAN_DB = -22.0        # mean volume of the narration the channel levels are relative to
DEMO_BOOST_DB = 10.0         # the demos have no voice, so every sound is lifted by this much to be heard on its own
SWORD, OTHER, MAP = "VA-01_dong-son-short-sword-2000.139-1.jpg", "VA-06_chinese-sword-met-25653-1.jpg", "VA-03_map-thanh-hoa.jpg"
HANDLE, BLADE, LENGTH = (200, 1250, 1560, 1640), (1560, 1280, 3860, 1620), (200, 1250, 3860, 1640)


class AmnFxDemoSpecs(FxDemoSpecs):
    """One 5-second demo per effect FX-01 to FX-13 at the given frame size, built from repo pictures; the labels, boxes and sound times are demo data.

    >>> AmnFxDemoSpecs.demos.__name__
    'demos'
    """

    def __init__(self, images: ImageSource, sampler: ImageSampler, blender: FrameBlender, cameras: CameraFactory, size: tuple[int, int], fps: int = 30) -> None:
        self._images, self._sampler, self._blender, self._cameras, self._size, self._fps = images, sampler, blender, cameras, size, fps
        self._planner = FocusCropPlanner(0.5, size[1])

    def demos(self, images: Path, sounds: Path) -> list[FxDemo]:
        art = DemoArt(*(self._images.load(Path(images) / n) for n in (SWORD, OTHER, MAP)), Path(sounds))
        makers = (self._push, self._pan, self._spot, self._bracket, self._loupe, self._split, self._info, self._journey, self._question, self._closing,
                  self._crossfade, self._soft_open, self._wipe, self._doc_highlight, self._artillery_flash)
        return [make(art) for make in makers]

    # --- helpers -------------------------------------------------------------------------------------------------------------------------------
    def _cue(self, art: DemoArt, sound: str, at: float) -> SoundCue:
        _, offset, mean = next(s for s in SOUNDS if s[0] == sound)
        files = sorted(art.sounds.glob(f"{sound}_*.mp3"))
        if not files:
            raise AssetError(f"sound file {sound} not found", file=str(art.sounds), fix="point the sounds folder at Docs/Resources/Audio/SFX")
        return SoundCue(files[0], at, VOICE_MEAN_DB + offset + DEMO_BOOST_DB - mean)

    def _box(self, cx: float, cy: float, width: float) -> CameraBox:
        return CameraBox(cx, cy, width * self._size[1] / self._size[0])

    def _camera(self, picture: Picture, keys: list[tuple[float, CameraBox]]):
        return self._cameras.build([CameraKey(t, b) for t, b in keys], picture.image.size, self._size)

    def _scene(self, fx_id: str, title: str, layers: list[Layer], seconds: float = 5.0) -> Scene:
        span = (0.0, seconds)
        frame = [TextLayer(f"{fx_id}  {title}", span, 0.4, 56), SourceLineLayer("Metropolitan Museum of Art", span)]
        return LayeredScene(fx_id, Composition(*self._size, self._fps, seconds), (*layers, *frame))

    def _base(self, picture: Picture, camera, seconds: float = 5.0) -> Layer:
        return PanTiltReveal(picture, camera, self._sampler, "Metropolitan Museum of Art", (0.0, seconds))

    # --- one demo per effect -------------------------------------------------------------------------------------------------------------------
    def _push(self, art: DemoArt) -> FxDemo:
        layers = [ImageLayer(art.sword, (0.0, 5.0), "Metropolitan Museum of Art", MicroPush(0.06))]
        return FxDemo("FX-01", "Micro push", self._scene("FX-01", "Micro push", layers), (self._cue(art, "SFX-01", 0.2),), "a slow, steady push-in on the whole object")

    def _pan(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(900, 1440, 1700)), (4.6, self._box(3000, 1440, 1700))])
        return FxDemo("FX-02", "Pan and tilt reveal", self._scene("FX-02", "Pan and tilt reveal", [self._base(art.sword, cam)]),
                      (self._cue(art, "SFX-01", 0.1), self._cue(art, "SFX-08", 0.6)), "the camera travels from the hilt to the blade tip")

    def _spot(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3300)), (5.0, self._box(1250, 1440, 2300))])
        layers = [self._base(art.sword, cam), Spotlight(cam, HANDLE, (1.2, 4.4))]
        return FxDemo("FX-03", "Spotlight", self._scene("FX-03", "Spotlight", layers), (self._cue(art, "SFX-02", 1.0),), "everything but the green handle is dimmed")

    def _bracket(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(2030, 1500, 4500)), (5.0, self._box(2030, 1500, 4300))])
        layers = [self._base(art.sword, cam), ScaleBracket(cam, LENGTH, "00 cm (demo)", (1.0, 4.4))]
        return FxDemo("FX-04", "Scale bracket", self._scene("FX-04", "Scale bracket", layers), (self._cue(art, "SFX-04", 1.0), self._cue(art, "SFX-04", 1.7)),
                      "a bracket grows along the sword and a size label appears")

    def _loupe(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (5.0, self._box(1700, 1440, 3300))])
        layers = [self._base(art.sword, cam), Loupe(art.sword, cam, self._sampler, (200, 1330, 1000, 1570), (1.0, 4.4))]
        return FxDemo("FX-05", "Loupe inset", self._scene("FX-05", "Loupe inset", layers), (self._cue(art, "SFX-04", 1.0),), "a magnified circle shows the carved handle")

    def _split(self, art: DemoArt) -> FxDemo:
        layer = SplitCompare(art.sword, art.other, HANDLE, (160, 920, 1600, 1320), self._sampler, "Metropolitan Museum of Art", (0.0, 5.0))
        return FxDemo("FX-06", "Split compare", self._scene("FX-06", "Split compare", [layer]), (self._cue(art, "SFX-01", 0.1), self._cue(art, "SFX-02", 0.8)),
                      "two objects, two halves, each on its own detail")

    def _info(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (5.0, self._box(1900, 1440, 3200))])
        layers = [self._base(art.sword, cam), InfoCard(["Thanh Hoa, Vietnam", "c. 500 BCE (demo text)"], (1.0, 4.2), y=0.36)]
        return FxDemo("FX-07", "Info card", self._scene("FX-07", "Info card", layers), (self._cue(art, "SFX-05", 0.9), self._cue(art, "SFX-04", 1.0)), "a context card slides in")

    def _journey(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.route_map, [(0.0, CameraBox(540, 960, 1920)), (2.4, CameraBox(600, 800, 1500)), (5.0, CameraBox(590, 1060, 1400))])
        route = [(637, 453), (500, 700), (611, 968), (560, 1200), (620, 1480)]
        layers = [self._base(art.route_map, cam), MapJourney(cam, route, (0.8, 4.6), draw_seconds=3.2)]
        return FxDemo("FX-08", "Map journey", self._scene("FX-08", "Map journey", layers),
                      (self._cue(art, "SFX-03", 0.2), self._cue(art, "SFX-04", 0.9), self._cue(art, "SFX-04", 1.7), self._cue(art, "SFX-04", 2.5), self._cue(art, "SFX-04", 3.2)),
                      "a curved route is drawn from Hanoi through Thanh Hoa and on along the coast while the camera follows, a tick at each stop")

    def _question(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (5.0, self._box(2600, 1440, 2400))])
        layers = [self._base(art.sword, cam), QuestionCard(["Why was a weapon", "buried with its owner?"], (1.0, 4.4))]
        return FxDemo("FX-09", "Question card", self._scene("FX-09", "Question card", layers), (self._cue(art, "SFX-08", 1.0), self._cue(art, "SFX-02", 1.0)),
                      "the climax question card with a pulsing ring")

    def _closing(self, art: DemoArt) -> FxDemo:
        layers = [ImageLayer(art.sword, (0.0, 6.0), "Metropolitan Museum of Art", MicroPush(0.02)), TwoLayerCard(["Dong Son short sword", "The Met, 2000.139"], (1.0, 5.6))]
        return FxDemo("FX-10", "Two-layer card", self._scene("FX-10", "Two-layer card", layers, 6.0),
                      (self._cue(art, "SFX-05", 1.0), self._cue(art, "SFX-07", 1.6)), "the closing museum card, then the long wistful sound")

    def _joined(self, art: DemoArt, fx_id: str, title: str, join: Join, cues: tuple[SoundCue, ...], note: str) -> FxDemo:
        cam_a = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (3.0, self._box(1700, 1440, 3300))])
        cam_b = self._camera(art.other, [(0.0, self._box(1900, 1120, 3600)), (3.0, self._box(1700, 1120, 3300))])
        scenes = [self._scene(fx_id, title, [self._base(art.sword, cam_a, 3.0)], 3.0), self._scene(fx_id, title, [self._base(art.other, cam_b, 3.0)], 3.0)]
        half = round(2.5 * self._fps)
        seq = SequentialScene(fx_id, Composition(*self._size, self._fps, 5.0), scenes, [Slot(0, half), Slot(half, half)], [join], SmoothStep())
        return FxDemo(fx_id, title, seq, cues, note)

    def _transition(self, transition: Transition, seconds: float) -> Join:
        return Join(round(seconds * self._fps), transition)

    def _crossfade(self, art: DemoArt) -> FxDemo:
        return self._joined(art, "FX-11", "Crossfade", self._transition(Crossfade(self._blender), 0.4), (self._cue(art, "SFX-01", 2.2),), "one object melts into the next")

    def _soft_open(self, art: DemoArt) -> FxDemo:
        return self._joined(art, "FX-12", "Soft open", self._transition(SoftOpen(self._blender), 1.0), (self._cue(art, "SFX-01", 2.0), self._cue(art, "SFX-02", 2.6)),
                            "the picture dims to a dark floor (never black) and the next one rises from it")

    def _wipe(self, art: DemoArt) -> FxDemo:
        return self._joined(art, "FX-13", "Wipe", self._transition(Wipe(), 0.67), (self._cue(art, "SFX-01", 2.1),), "the next object is swept in from the left behind a soft edge")

    def _doc_highlight(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (5.0, self._box(1700, 1440, 3300))])
        layers = [self._base(art.sword, cam), DocumentHighlight(cam, [HighlightMark(HANDLE, start=1.0, kind="underline")], (0.5, 4.5), dim=0.3)]
        return FxDemo("FX-24", "Document highlight", self._scene("FX-24", "Document highlight", layers), (self._cue(art, "SFX-04", 1.0),), "timed underline and highlight marks on a document")

    def _artillery_flash(self, art: DemoArt) -> FxDemo:
        cam = self._camera(art.sword, [(0.0, self._box(1900, 1440, 3600)), (5.0, self._box(1900, 1440, 3400))])
        layers = [self._base(art.sword, cam), ArtilleryFlash([1.2, 2.8], (0.0, 5.0), peak=0.65, decay=0.45)]
        return FxDemo("FX-25", "Artillery flash", self._scene("FX-25", "Artillery flash", layers), (self._cue(art, "SFX-02", 1.2),), "radial muzzle flashes timed to gunfire")
