"""Fakes of the abstract classes used by tests."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from vidkit.core import Affine, Camera, Canvas, Composition, Crop, Ctx, FontSource, FootageClip, FootageSource, MapSource, MediaFacts, MotionRenderer, Picture, Reporter, RoleFontSource, Span, Theme, VidkitError
from vidkit.core import PillowTextRenderer
from vidkit.niche import ImageSource
from vidkit.project import Clock, RunEstimate, RunEstimator
from vidkit.audio import AudioDecoder, Pause, PauseDetector, Pauses
from vidkit.qa import FrameGrabber, Levels, MediaMeter, MediaProbe
from vidkit.render import Encoder, Stopwatch
from vidkit.scene import Layer, LayerKind


class FakeFontSource(RoleFontSource):
    """Pillow's built-in font at any size."""

    def load_role(self, role: str, size: int):
        return ImageFont.load_default(size)


class RecordingReporter(Reporter):
    def __init__(self):
        self.infos, self.warns, self.errors = [], [], []

    def info(self, message):
        self.infos.append(message)

    def warn(self, message):
        self.warns.append(message)

    def error(self, message):
        self.errors.append(message)


class RecordingEncoder(Encoder):
    """Keeps every frame it is given and writes a small file so later steps can read it."""

    def __init__(self):
        self.frames, self.calls = [], []

    def encode(self, frames, composition, audio, out):
        self.frames = list(frames)
        self.calls.append((composition, audio, Path(out)))
        Path(out).write_bytes(b"fake video")


class FixedProbe(MediaProbe):
    def __init__(self, facts):
        self._facts = facts

    def facts(self, path):
        return self._facts


class FixedClock(Clock):
    def now_iso(self):
        return "2026-01-02T03:04:05Z"


class FakeImageSource(ImageSource):
    def __init__(self, picture):
        self._picture = picture

    def load(self, path):
        return self._picture


class FakeStopwatch(Stopwatch):
    """Advances by `step` seconds at every reading, so elapsed times are known."""

    def __init__(self, step=0.5):
        self._t, self._step = 0.0, step

    def seconds(self):
        self._t += self._step
        return self._t


class FakeLayer(Layer):
    """Draws a red square whose x position depends only on t."""
    kind = LayerKind.TEXT
    source = ""
    text = "x"

    def __init__(self, span=(0.0, 2.0)):
        self._span = Span.from_value(span) if span[0] < span[1] else span

    @property
    def span(self) -> Span:
        return self._span

    def draw(self, canvas: Canvas, t, ctx):
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        x = int(t * 10)
        ImageDraw.Draw(layer).rectangle((x, 2, x + 3, 5), fill=(255, 0, 0, 255))
        canvas.composite(layer)


class FlatLayer(Layer):
    """Fills the whole canvas with one colour, or with a grey that encodes the scene time when `colour` is None (grey = round(t x 100))."""
    kind = LayerKind.IMAGE
    source = "fake"
    text = ""

    def __init__(self, colour=None, span=(0.0, 100.0)):
        self._colour, self._span = colour, Span.from_value(span)

    @property
    def span(self) -> Span:
        return self._span

    def draw(self, canvas: Canvas, t, ctx):
        g = round(t * 100)
        canvas.paste(Image.new("RGBA", canvas.size, (self._colour or (g, g, g)) + (255,)), (0, 0))


def make_picture(w=400, h=300, backdrop=(143, 140, 142), rect=(100, 120, 300, 180), colour=(60, 70, 60)) -> Picture:
    img = Image.new("RGBA", (w, h), backdrop + (255,))
    ImageDraw.Draw(img).rectangle(rect, fill=colour + (255,))
    return Picture(img, backdrop)


def make_ctx(theme=None) -> Ctx:
    from vidkit.core import PillowCanvasFactory
    return Ctx(theme or Theme(), FakeFontSource(), RecordingReporter(), PillowTextRenderer(), PillowCanvasFactory())


SMALL = Composition(270, 480, 30, 2.0)
FACTS_OK = MediaFacts(1080, 1920, 30.0, 2.0, 1, 1)


class FakeMeter(MediaMeter):
    """A meter that returns what it was given and records how often each question was asked."""

    def __init__(self, levels=Levels(-14.0, 5.0, -2.0), black=(), freeze=(), silence=(), luma=([100.0] * 300, [1.0] * 300), means=None):
        self._levels, self._black, self._freeze, self._silence, self._luma = levels, list(black), list(freeze), list(silence), luma
        self._means = {} if means is None else means      # file name -> mean volume of any stretch of it, or one number for every file
        self.asked: list[str] = []

    def levels(self, path):
        self.asked.append("levels")
        return self._levels

    def levels_between(self, path, start, end):
        self.asked.append("levels_between")
        return self._levels

    def mean_between(self, path, start, end):
        self.asked.append("mean_between")
        if callable(self._means):
            return self._means(Path(path).name, start, end)
        return self._means.get(Path(path).name, -30.0) if isinstance(self._means, dict) else self._means

    def black(self, path, seconds, picture):
        self.asked.append("black")
        return self._black

    def freeze(self, path, seconds, noise):
        self.asked.append("freeze")
        return self._freeze

    def silence(self, path, seconds, noise_db):
        self.asked.append("silence")
        return self._silence

    def luma(self, path):
        self.asked.append("luma")
        return self._luma


class FakeGrabber(FrameGrabber):
    """Gives a flat tile whose grey level is the second, so a test can see which second landed where; the seconds in `fail_at` have no frame."""

    def __init__(self, fail_at=()):
        self.seconds: list[float] = []
        self._fail = set(fail_at)

    def grab(self, path, second, width):
        self.seconds.append(second)
        if second in self._fail:
            return None
        return Image.new("RGB", (width, width * 2), (min(255, int(second * 3)),) * 3)


class FakePauseDetector(PauseDetector):
    """Returns the pauses it was given, whatever file it is asked about, and records the thresholds it was asked with."""

    def __init__(self, gaps, total):
        self._pauses, self.asked = Pauses(tuple(Pause(a, b) for a, b in gaps), total), []

    def pauses(self, path, noise_db, min_seconds):
        self.asked.append((noise_db, min_seconds))
        return self._pauses


class CopyDecoder(AudioDecoder):
    """Treats the source as a WAV already and copies it, so a test can hand in a synthetic voice."""

    def decode(self, source, out):
        Path(out).write_bytes(Path(source).read_bytes())
        return Path(out)


class FakeFootageClip(FootageClip):
    """A run of ready-made pictures, so a test can tell which frame was drawn; an index outside the run gives the nearest frame."""

    def __init__(self, images: list[Image.Image], fps: float = 10.0) -> None:
        self._images, self._fps = list(images), fps

    @property
    def size(self):
        return self._images[0].size

    @property
    def fps(self):
        return self._fps

    @property
    def frames(self):
        return len(self._images)

    def frame(self, index):
        return self._images[max(0, min(len(self._images) - 1, index))].copy()


def flat_footage(colours, size=(72, 48), fps=10.0) -> FakeFootageClip:
    """A clip with one flat colour for each frame."""
    return FakeFootageClip([Image.new("RGB", size, c) for c in colours], fps)


class FakeFootageSource(FootageSource):
    """Gives a clip of `length` seconds in total whatever the file; it keeps what it was asked for in `calls`."""

    def __init__(self, length: float = 10.0) -> None:
        self.length, self.calls = length, []

    def open(self, path, start, seconds, fps):
        self.calls.append((Path(path), start, seconds, fps))
        n = max(1, round(max(0.0, min(seconds, self.length - start)) * fps))
        return flat_footage([(min(255, 10 + i * 4), 20, 30) for i in range(n)], fps=fps)


class FakeMapSource(MapSource):
    """In-memory map data source for testing without network (VK-72)."""

    def __init__(self, data: dict[str, list[dict]] | None = None) -> None:
        if data is None:
            self._data = {
                "ne_50m_land.geojson": [{
                    "type": "Feature",
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [[[105.0, 25.0], [125.0, 25.0], [125.0, 40.0], [105.0, 40.0], [105.0, 25.0]]]
                    },
                    "properties": {"name": "Test Land"}
                }],
                "ne_50m_rivers_lake_centerlines.geojson": [{
                    "type": "Feature",
                    "geometry": {
                        "type": "LineString",
                        "coordinates": [[110.0, 30.0], [115.0, 32.0], [120.0, 31.0]]
                    },
                    "properties": {"name": "Yangtze"}
                }],
                "ne_50m_admin_0_boundary_lines_land.geojson": [{
                    "type": "Feature",
                    "geometry": {
                        "type": "LineString",
                        "coordinates": [[106.0, 26.0], [108.0, 28.0]]
                    },
                    "properties": {"name": "Test Border"}
                }]
            }
        else:
            self._data = dict(data)

    def features(self, dataset: str) -> list[dict]:
        return self._data.get(dataset, [])

    def fingerprint_paths(self, dataset: str) -> tuple[Path, ...]:
        return ()

    def fingerprint_data(self, dataset: str):
        return self._data.get(dataset, [])



class FakeCamera(Camera):
    """A camera that moves in a straight line: its crop starts at `left` and the left edge changes by `speed` picture pixels per second."""

    def __init__(self, left: float = 0.0, speed: float = 0.0, width: float = 100.0, top: float = 0.0) -> None:
        self._left, self._speed, self._width, self._top = left, speed, width, top

    def crop_at(self, t):
        return Crop(self._left + self._speed * t, self._top, self._width)

    def transform_at(self, t):
        return Affine.translate(0.0, 0.0)


class FakeMotionRenderer(MotionRenderer):
    """Deterministic in-test MotionRenderer double writing RGBA PNG sequences and stills (VK-91)."""

    def __init__(self, version: str = "1.0.0", digest: str = "fake_digest") -> None:
        self._version, self._digest = version, digest
        self.calls: list[dict] = []
        self.stills: list[tuple[dict, int]] = []

    def component_version(self, component: str) -> str:
        if component == "UnknownComp":
            raise VidkitError(f"unknown motion component {component!r}", fix="use HistoricalMap")
        return self._version

    def source_digest(self) -> str:
        return self._digest

    def render_sequence(self, request: dict, output_dir: Path) -> Path:
        import json
        from vidkit.core import validate_bridge_manifest
        self.calls.append(request)
        output_dir.mkdir(parents=True, exist_ok=True)
        w, h, frames, fps = int(request["width"]), int(request["height"]), int(request["frames"]), float(request["fps"])
        accent = tuple(request["theme_pack"]["theme"]["accent"]) + (200,)
        for idx in range(frames):
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            im.putpixel((w // 2, h // 2), accent)
            im.save(output_dir / f"{idx:06d}.png")
        manifest = {
            "schema_version": 1, "renderer": "fake", "component": request["component"],
            "component_version": request["component_version"], "fps": fps, "width": w, "height": h,
            "frame_index_base": 0, "frames": frames, "duration_seconds": frames / fps,
            "alpha": request["alpha"], "color_space": "srgb_bt709",
            "assets": request.get("assets_meta", []),
            "layout_boxes": request.get("layout_boxes") or [{"id": "legend", "role": "legend", "box": [0.68, 0.65, 0.96, 0.92]}],
        }
        validate_bridge_manifest(manifest)
        (output_dir / "bridge-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        return output_dir

    def render_still(self, request: dict, output_path: Path, frame: int = 0) -> Path:
        self.stills.append((request, frame))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGBA", (int(request["width"]), int(request["height"])), (10, 20, 30, 255)).save(output_path)
        return output_path


class FakeRunEstimator(RunEstimator):
    """An estimator that always says the same thing and draws nothing, for tests that build a command around a scene that cannot be drawn."""

    def estimate(self, built, quality, encoder, workers, history):
        return RunEstimate(None, "none")
