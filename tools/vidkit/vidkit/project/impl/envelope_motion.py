"""A layer that pulses with a sound: scale or opacity follows the loudness (VK-139, D-199 section 3.12)."""
from __future__ import annotations

from pathlib import Path

from vidkit.audio import EnvelopeAnalyst, EnvelopeSamples
from vidkit.core import Span, VidkitError
from vidkit.scene import LayerMotion

from ..contracts.envelope_source import EnvelopeSource

__all__ = ["EnvelopeMotion", "LazyEnvelope", "react_motion"]

PROPERTIES = ("scale", "opacity")


class LazyEnvelope(EnvelopeSource):
    """The loudness of one sound file, read the first time a layer asks and kept for the rest of the build.

    >>> LazyEnvelope.get.__name__
    'get'
    """

    def __init__(self, analyst: EnvelopeAnalyst, source: Path) -> None:
        self._analyst, self._source, self._value = analyst, source, None

    def get(self) -> EnvelopeSamples:
        if self._value is None:
            self._value = self._analyst.envelope(self._source)
        return self._value


class EnvelopeMotion(LayerMotion):
    """`scale = 1 + amount * loudness` or `opacity = 1 - amount + amount * loudness`, read at `start + t` of the sound.

    >>> from pathlib import Path

from vidkit.audio import EnvelopeAnalyst, EnvelopeSamples
    >>> from vidkit.core import Span
    >>> EnvelopeMotion(EnvelopeSamples(1.0, (0.0, 1.0)), 0.0, "scale", 0.2).sample(1.0, Span(0, 2))[2]
    1.2
    """

    def __init__(self, env: EnvelopeSamples, start: float, prop: str, amount: float) -> None:
        self._env, self._start, self._prop, self._amount = env, start, prop, amount

    def level(self, t: float) -> float:
        """The loudness 0..1 the layer reacts to at scene second `t`."""
        return self._env.at(self._start + t)

    def detail_at(self, t: float) -> str:
        """What `--info` shows: the driven property and the loudness it follows at `t`."""
        return f"react {self._prop} {self.level(t):.2f}"

    def sample(self, t: float, span: Span) -> tuple[float, float, float, float, float]:
        v = self.level(t)
        if self._prop == "scale":
            return (0.0, 0.0, 1.0 + self._amount * v, 1.0, 0.0)
        return (0.0, 0.0, 1.0, 1.0 - self._amount + self._amount * v, 0.0)


def react_motion(cfg: object, scope, pointer: str) -> EnvelopeMotion:
    """Make the motion of a `react` object `{"to": "voice"|"music", "amount": 0.1, "property": "scale"|"opacity"}`; a bad key names its pointer and the fix."""
    if not isinstance(cfg, dict):
        raise VidkitError(f"`react` {cfg!r} is not an object", pointer=pointer, fix='write "react": {"to": "voice", "amount": 0.1}')
    unknown = sorted(set(cfg) - {"to", "amount", "property"})
    if unknown:
        raise VidkitError(f"`react` has unknown keys {unknown}", pointer=pointer, fix="use only `to`, `amount` and `property`")
    source, prop, amount = str(cfg.get("to", "voice")), str(cfg.get("property", "scale")), cfg.get("amount", 0.1)
    if prop not in PROPERTIES or isinstance(amount, bool) or not isinstance(amount, (int, float)) or not 0.0 < float(amount) <= 1.0:
        raise VidkitError(f"`react` needs property scale|opacity and an amount above 0 up to 1, got {prop!r} and {amount!r}", pointer=pointer, fix='write "property": "scale" and "amount": 0.1')
    env = scope.envelopes.get(source)
    if env is None:
        raise VidkitError(f"`react.to` {source!r} has no sound in this video", pointer=pointer, fix=f"set the {source} file of the project or use another `to` ({', '.join(sorted(scope.envelopes)) or 'none available'})")
    return EnvelopeMotion(env.get(), scope.sound_start, prop, float(amount))
