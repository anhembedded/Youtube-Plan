"""Prop validator for shared Remotion components (VK-127)."""
from __future__ import annotations

from vidkit.core import VidkitError

from ..contracts.remotion_prop_checker import RemotionPropChecker

__all__ = ["JsonSchemaRemotionPropChecker"]


class JsonSchemaRemotionPropChecker(RemotionPropChecker):
    """Checks required props and basic JSON types against `remotion_components.json`.

    >>> reg = {"LowerThird": {"required": ["title"], "props": {"title": "string"}}}
    >>> JsonSchemaRemotionPropChecker().check("LowerThird", {"title": "Hi"}, reg)
    """

    def check(self, component: str, props: dict, registry: dict,
              pointer: str = "", scene: str = "", file: str = "") -> None:
        type_map = {"string": str, "number": (int, float), "integer": int, "boolean": bool, "object": dict, "array": list}
        if component not in registry:
            raise VidkitError(
                f"unknown shared Remotion component {component!r}",
                file=file or None, scene=scene or None, pointer=pointer or None,
                fix=f"choose one of {sorted(registry) or ['LowerThird']}",
            )
        spec = registry[component]
        for req in spec.get("required", ()):
            if req not in props:
                raise VidkitError(
                    f"missing required prop {req!r} for {component}",
                    file=file or None, scene=scene or None, pointer=f"{pointer}/props/{req}" if pointer else None,
                    fix=f"add {req!r} to props",
                )
        for k, v in props.items():
            expected = spec.get("props", {}).get(k)
            if expected in type_map and not isinstance(v, type_map[expected]):
                raise VidkitError(
                    f"prop {k!r} of {component} must be {expected}",
                    file=file or None, scene=scene or None, pointer=f"{pointer}/props/{k}" if pointer else None,
                    fix=f"pass a {expected} for {k!r}",
                )
