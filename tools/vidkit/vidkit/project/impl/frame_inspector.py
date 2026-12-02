"""What a frame holds at one second, as data: the scene, the layers shown with their boxes, text and place in the scene file, and the subtitle (D-191 3.2, VK-107)."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from vidkit.core import Ctx
from vidkit.fx import SubtitleLayer
from vidkit.qa import ink_rects, items

from ..models.frame_info import FrameInfo, LayerInfo, LayerOrigin
from .frame_times import scene_at

__all__ = ["frame_info", "frame_lines"]


def _detail(layer, local: float) -> str | None:
    """The one-line description a layer gives to `--info` at `local`: `detail_at(t)` when it has one, else `detail`."""
    at = getattr(layer, "detail_at", None)
    return at(local) if callable(at) else getattr(layer, "detail", None)


def _box(rect) -> tuple[float, float, float, float] | None:
    return None if rect is None else (rect.x0, rect.y0, rect.x1, rect.y1)


def _pointer(origins: Mapping[int, LayerOrigin], layer) -> str | None:
    origin = origins.get(id(layer))
    return None if origin is None else origin.ref


def _layer_infos(item, t: float, ctx: Ctx, size: tuple[int, int], origins: Mapping[int, LayerOrigin]) -> list[LayerInfo]:
    """The layer itself, then one entry for each piece of ink a map layer reports (`kind` `label`)."""
    layer, local = item.layer, t - item.origin
    fx = getattr(layer, "fx_id", None) or type(layer).__name__
    pointer = _pointer(origins, layer)
    out = [LayerInfo(fx, str(getattr(layer.kind, "value", layer.kind)), layer.text, _box(layer.bounds(local, ctx, size)), pointer, layer.transform_at(local), getattr(layer, "follows", None), _detail(layer, local))]
    out.extend(LayerInfo(fx, "label", name, _box(rect), pointer) for name, rect in ink_rects(layer, local, ctx, size))
    return out


def _subtitle(shown: Sequence, t: float, ctx: Ctx, size: tuple[int, int], cues: Sequence) -> dict[str, object] | None:
    """The subtitle at `t`: from the subtitle layer when the words are drawn into the picture (`burned`), else from the cues of the subtitle file with no box (a long video, D-186)."""
    for item in shown:
        if isinstance(item.layer, SubtitleLayer):
            text = item.layer.current(t - item.origin)
            if text is not None:
                box = _box(item.layer.bounds(t - item.origin, ctx, size))
                return {"text": text, "box": None if box is None else [round(v, 1) for v in box], "burned": True}
    for cue in cues:
        if cue.start <= t < cue.end:
            return {"text": cue.text, "box": None, "burned": False}
    return None


def frame_info(built, ctx: Ctx, t: float, image: str | None = None, cues: Sequence = ()) -> FrameInfo:
    """The data of the frame at video second `t`: the layers shown at that moment (also both scenes while a join dissolves one into the other).

    >>> frame_info.__name__
    'frame_info'
    """
    scene = built.scene
    size, fps = scene.composition.size, scene.composition.fps
    shown = [i for i in items(scene) if i.start <= t < i.end]
    layers = tuple(info for i in shown if not isinstance(i.layer, SubtitleLayer) for info in _layer_infos(i, t, ctx, size, built.origins))
    return FrameInfo(t, scene_at(scene, t, fps), image, layers, _subtitle(shown, t, ctx, size, cues))


def frame_lines(info: FrameInfo) -> list[str]:
    """The text form: a line for the second and one for each layer and the subtitle.

    >>> frame_lines(FrameInfo(1.0, "SC-1", None, (), None))
    ['1.000s SC-1']
    """
    lines = [f"{info.second:.3f}s {info.scene or '-'}" + (f"  {info.image}" if info.image else "")]
    for layer in info.layers:
        box = "no box" if layer.box is None else "[" + ", ".join(f"{v:.0f}" for v in layer.box) + "]"
        lines.append(f"  {layer.fx} {layer.kind} {box} {layer.text!r}" + (f"  {layer.pointer}" if layer.pointer else ""))
    if info.subtitle is not None:
        lines.append(f"  subtitle {'burned' if info.subtitle['burned'] else 'not burned'} {info.subtitle['box']} {info.subtitle['text']!r}")
    return lines
