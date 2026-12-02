"""WarpFactory: the `warp` layer, a wave, bend or pin warp over what is below (VK-136)."""
from __future__ import annotations

from vidkit.core import StandardEasingResolver, VidkitError
from vidkit.fx import BendField, PinField, WarpLayer, WarpPin, WaveField
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, span_of

__all__ = ["WarpFactory"]


class WarpFactory(LayerFactory):
    """Makes a `WarpLayer` from `{"fx": "warp", "wave": {"amplitude": 0.02, "wavelength": 0.3, "speed": 1}}`, `"bend": 0.05` or `"pins": [{"at": [x, y], "to": [x, y]}]`.

    >>> WarpFactory.make.__name__
    'make'
    """

    @checked_make
    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        e = spec.extra
        asked = [k for k in ("wave", "bend", "pins") if k in e]
        if len(asked) != 1:
            raise VidkitError("the `warp` layer needs exactly one of `wave`, `bend` or `pins`", scene=scope.name, fix='write `"bend": 0.05`, `"wave": {"amplitude": 0.02}` or `"pins": [{"at": [0.5, 0.5], "to": [0.6, 0.5]}]`')
        if "wave" in e:
            w = e["wave"] if isinstance(e["wave"], dict) else {}
            wavelength = float(w.get("wavelength", 0.3))
            if wavelength <= 0:
                raise VidkitError("`wave.wavelength` must be above 0", scene=scope.name, fix="write a wavelength such as 0.3 (a share of the frame height)")
            field = WaveField(float(w.get("amplitude", 0.02)), wavelength, float(w.get("speed", 1.0)))
        elif "bend" in e:
            field = BendField(float(e["bend"]))
        else:
            field = PinField([WarpPin(tuple(float(v) for v in p["at"]), tuple(float(v) for v in p["to"])) for p in e["pins"]])
        return WarpLayer(span_of(spec, scope), field, int(e.get("grid", 8)), StandardEasingResolver().resolve(str(e.get("ease", "linear")), f"{scope.name}/warp/ease"))
