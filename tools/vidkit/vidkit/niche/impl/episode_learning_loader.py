"""Loader and structural validator for AMN-15 episode-learning.json (VK-172)."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from vidkit.core import VidkitError
from ..contracts.presentation import EpisodeLearningLoader

_REQUIRED_BLOCKS = (
    "publication",
    "story_recap",
    "learning_items",
    "your_turn",
    "passive_listening",
    "closure",
)
_ALLOWED_VARIANTS = (
    "visual_meaning",
    "before_after",
    "mini_dialogue",
    "context_comparison",
    "sentence_pattern",
    "usage_note",
)
_INTERNAL_ID_PATTERN = r"(AMN-15|CK-\d+|MF-\d+|PRO-\d+)"


def _find_internal_ids(node: Any, prefix: str, errors: list[str]) -> None:
    if isinstance(node, dict):
        for key, val in node.items():
            if key not in ("image", "audio_ref", "default_sprite") and not str(key).endswith(("_path", "_image", "_audio")):
                _find_internal_ids(val, f"{prefix}.{key}", errors)
    elif isinstance(node, list):
        for idx, val in enumerate(node):
            _find_internal_ids(val, f"{prefix}[{idx}]", errors)
    elif isinstance(node, str) and re.search(_INTERNAL_ID_PATTERN, node):
        errors.append(f"{prefix}: contains forbidden internal ID in public text: {node!r}")


def _validate_items(items: Any, errors: list[str]) -> None:
    if not isinstance(items, list) or len(items) < 1:
        errors.append("learning_items: must be a non-empty array (>= 1 item)")
        return
    for idx, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"learning_items[{idx}]: must be an object")
            continue
        for req in ("phrase", "meaning_en", "note_variant"):
            if not item.get(req):
                errors.append(f"learning_items[{idx}].{req}: required non-empty field")
        variant = item.get("note_variant")
        if variant and variant not in _ALLOWED_VARIANTS:
            errors.append(f"learning_items[{idx}].note_variant: invalid {variant!r}")


class JsonEpisodeLearningLoader(EpisodeLearningLoader):
    """Load and validate ``episode-learning.json`` against ``amn15-episode-learning/1``.

    >>> loader = JsonEpisodeLearningLoader()
    >>> errs = loader.validate({"schema": "wrong"})
    >>> len(errs) > 0
    True
    """

    def load(self, path: Path) -> dict[str, Any]:
        """Load JSON from ``path`` and raise ``VidkitError`` if invalid."""
        if not path.exists():
            raise VidkitError(f"episode-learning.json not found: {path}. Fix: generate episode-learning.json first.")
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise VidkitError(f"Invalid JSON in {path}: {exc}. Fix: check JSON syntax.") from exc
        errors = self.validate(payload)
        if errors:
            raise VidkitError(f"Invalid episode-learning contract in {path}: {'; '.join(errors)}. Fix: align with episode-learning.schema.json.")
        return payload

    def validate(self, payload: dict[str, Any]) -> list[str]:
        """Return validation errors for ``payload`` (empty list when valid)."""
        if not isinstance(payload, dict):
            return ["root: must be a JSON object"]
        errors: list[str] = []
        if payload.get("schema") != "amn15-episode-learning/1":
            errors.append("schema: must equal 'amn15-episode-learning/1'")
        for block in _REQUIRED_BLOCKS:
            if block not in payload:
                errors.append(f"{block}: missing required top-level block")
        _validate_items(payload.get("learning_items"), errors)
        for block in ("publication", "story_recap", "learning_items", "your_turn", "passive_listening", "closure"):
            if block in payload:
                _find_internal_ids(payload[block], block, errors)
        return errors


__all__ = ["JsonEpisodeLearningLoader"]
