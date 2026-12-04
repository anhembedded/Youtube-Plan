"""Fakes and builders for the timeline tests: a key catalogue that knows a table of keys, plain defaults, and a small file builder."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.timeline import EditDefaults, JsonEditParser, KeyCatalogue

DEFAULTS = EditDefaults("FX-11", 0.5, (("dissolve", ("FX-11", 0.5)), ("quick", ("FX-11", 0.25))), "smooth", (12.0, 30.0), 22.0)


class FakeKeyCatalogue(KeyCatalogue):
    """Knows the keys of the effects in `table` (`fx` -> keys); every other effect is not in the catalogue, so none of its keys is unknown."""

    def __init__(self, table: Mapping[str, tuple[str, ...]] | None = None) -> None:
        self._table = dict(table or {})

    def unknown(self, fx: str, layer: Mapping) -> tuple[str, ...]:
        known = self._table.get(fx)
        return () if known is None else tuple(k for k in layer if k not in known)


def video(cid: str, **keys) -> dict:
    """A `video` clip with a plain layer unless `picture` is given.

    >>> video("A", duration=1)["layer"]["fx"]
    'FX-22'
    """
    clip = {"id": cid, **keys}
    if "picture" not in keys and "layer" not in keys:
        clip["layer"] = {"fx": "FX-22"}
    return clip


def timeline(video_clips: list, **tracks) -> dict:
    """A timeline file: the video track and any further tracks as `name=(kind, [clips])`.

    >>> timeline([video("A", duration=1)])["schema"]
    'timeline/1'
    """
    extra = [{"name": n, "kind": k, "clips": c} for n, (k, c) in tracks.items()]
    return {"schema": "timeline/1", "tracks": [{"name": "video", "kind": "video", "clips": video_clips}, *extra]}


def parse(data: dict, keys: KeyCatalogue | None = None):
    """The parsed timeline of `data`."""
    return JsonEditParser().parse(data, "t.json", keys or FakeKeyCatalogue())
