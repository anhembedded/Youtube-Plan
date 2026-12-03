"""Pure parameterized scene template expander (VK-123, zero I/O)."""
from __future__ import annotations

import re

from vidkit.core import VidkitError

from ..contracts.template_expander import TemplateExpander

__all__ = ["DefaultTemplateExpander"]


def _subst(node: object, params: dict, name: str, scene_name: str, file: str) -> object:
    if isinstance(node, str):
        for m in re.findall(r"\{\{(\w+)\}\}", node):
            if m not in params:
                raise VidkitError(
                    f"missing template param {m!r} for template {name!r}",
                    file=file or None, scene=scene_name or None,
                    pointer=f"/scenes/{scene_name}/params/{m}" if scene_name else f"/params/{m}",
                    fix=f"add {m!r} to params",
                )
        exact = re.fullmatch(r"\{\{(\w+)\}\}", node)
        if exact:
            return params[exact.group(1)]
        return re.sub(r"\{\{(\w+)\}\}", lambda m: str(params[m.group(1)]), node)
    if isinstance(node, list):
        return [_subst(v, params, name, scene_name, file) for v in node]
    if isinstance(node, dict):
        return {k: _subst(v, params, name, scene_name, file) for k, v in node.items()}
    return node


class DefaultTemplateExpander(TemplateExpander):
    """Substitutes `{{param}}` placeholders in pre-loaded templates.

    >>> tpl = {"archive_reveal": {"shots": [{"until": "end", "picture": {"id": "{{pic}}"}}]}}
    >>> DefaultTemplateExpander().expand_template("archive_reveal", {"pic": "VA-01"}, tpl)["shots"][0]["picture"]["id"]
    'VA-01'
    """

    def expand_template(self, name: str, params: dict, templates: dict[str, dict],
                        scene_name: str = "", file: str = "") -> dict:
        if name not in templates:
            raise VidkitError(
                f"unknown template {name!r}", file=file or None, scene=scene_name or None,
                pointer=f"/scenes/{scene_name}/template" if scene_name else "/template",
                fix=f"choose one of {sorted(templates) or ['(none loaded)']}",
            )
        out = _subst(templates[name], params, name, scene_name, file)
        if not isinstance(out, dict):
            raise VidkitError(f"template {name!r} must be an object", file=file or None, scene=scene_name or None,
                              fix="define the template as a scene object")
        if scene_name:
            out["name"] = scene_name
        return out
