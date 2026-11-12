"""Fakes of the abstract classes used by tests."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from vidkit.core import Canvas, Composition, Ctx, FontSource, MediaFacts, Picture, Reporter, Theme
from vidkit.core import PillowTextRenderer
from vidkit.niche import ImageSource
from vidkit.project import Clock
from vidkit.qa import MediaProbe
from vidkit.render import Encoder, Stopwatch
from vidkit.scene import Layer


class FakeFontSource(FontSource):
    """Pillow's built-in font at any size."""

    def load(self, size, bold=False):
        return ImageFont.load_default(size)


class RecordingReporter(Reporter):
    def __init__(self):
        self.infos, self.warns = [], []

    def info(self, message):
        self.infos.append(message)

    def warn(self, message):
        self.warns.append(message)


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
    kind = "text"
    source = ""
    text = "x"

    def __init__(self, span=(0.0, 2.0)):
        self._span = span

    @property
    def span(self):
        return self._span

    def draw(self, canvas: Canvas, t, ctx):
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        x = int(t * 10)
        ImageDraw.Draw(layer).rectangle((x, 2, x + 3, 5), fill=(255, 0, 0, 255))
        canvas.composite(layer)


class FlatLayer(Layer):
    """Fills the whole canvas with one colour, or with a grey that encodes the scene time when `colour` is None (grey = round(t x 100))."""
    kind = "image"
    source = "fake"
    text = ""

    def __init__(self, colour=None, span=(0.0, 100.0)):
        self._colour, self._span = colour, span

    @property
    def span(self):
        return self._span

    def draw(self, canvas: Canvas, t, ctx):
        g = round(t * 100)
        canvas.paste(Image.new("RGBA", canvas.size, (self._colour or (g, g, g)) + (255,)), (0, 0))


def make_picture(w=400, h=300, backdrop=(143, 140, 142), rect=(100, 120, 300, 180), colour=(60, 70, 60)) -> Picture:
    img = Image.new("RGBA", (w, h), backdrop + (255,))
    ImageDraw.Draw(img).rectangle(rect, fill=colour + (255,))
    return Picture(img, backdrop)


def make_ctx(theme=None) -> Ctx:
    return Ctx(theme or Theme(), FakeFontSource(), RecordingReporter(), PillowTextRenderer())


SMALL = Composition(270, 480, 30, 2.0)
FACTS_OK = MediaFacts(1080, 1920, 30.0, 2.0, 1, 1)
