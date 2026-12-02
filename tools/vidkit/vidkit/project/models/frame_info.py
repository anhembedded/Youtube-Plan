"""Values of `video-frame --info`: where a layer comes from in the scene file, and what a frame holds at one second (D-191 3.2, VK-107)."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["FrameInfo", "LayerInfo", "LayerOrigin"]


@dataclass(frozen=True)
class LayerOrigin:
    """Where a layer was written: the scene file (from the project folder, or absolute and with `/` when it lies outside), the JSON Pointer (RFC 6901) of the item in that file, and the scene.

    >>> LayerOrigin("scenes.json", "/scenes/0/layers/2", "SC-1").ref
    'scenes.json#/scenes/0/layers/2'
    """
    file: str
    pointer: str
    scene: str

    @property
    def ref(self) -> str:
        """The one form used everywhere: `"<file>#<pointer>"`."""
        return f"{self.file}#{self.pointer}"


@dataclass(frozen=True)
class LayerInfo:
    """One layer shown at a second: its effect, kind, text, box in frame pixels (`None` when the layer does not know it) and where it was written (`None` for the subtitle layer).

    >>> LayerInfo("FX-14", "overlay", "Hi", None, None).to_dict()["box"] is None
    True
    """
    fx: str
    kind: str
    text: str
    box: tuple[float, float, float, float] | None
    pointer: str | None
    transform: tuple[float, float, float, float, float] | None = None
    follows: str | None = None
    detail: str | None = None

    def to_dict(self) -> dict[str, object]:
        """The JSON form: `box` as `[x0, y0, x1, y1]`; `transform` `[dx, dy, scale, opacity, rotate]` and `follows` appear only for a moving layer (VK-128) and `detail` only for a layer that describes itself (VK-129)."""
        out: dict[str, object] = {"fx": self.fx, "kind": self.kind, "text": self.text, "box": None if self.box is None else [round(v, 1) for v in self.box], "pointer": self.pointer}
        if self.transform is not None:
            out["transform"] = [round(v, 2) for v in self.transform]
        if self.follows is not None:
            out["follows"] = self.follows
        if self.detail is not None:
            out["detail"] = self.detail
        return out


@dataclass(frozen=True)
class FrameInfo:
    """What the frame at one video second holds: the scene, the picture file (`None` with `--no-image`), the layers, and the subtitle (`text`, `box`, `burned`; `None` when the scene shows none).

    >>> FrameInfo(1.0, "SC-1", None, (), None).to_dict()["scene"]
    'SC-1'
    """
    second: float
    scene: str | None
    image: str | None
    layers: tuple[LayerInfo, ...]
    subtitle: dict[str, object] | None

    def to_dict(self) -> dict[str, object]:
        """The JSON form of D-191 3.2."""
        return {"second": self.second, "scene": self.scene, "image": self.image, "layers": [layer.to_dict() for layer in self.layers], "subtitle": self.subtitle}
