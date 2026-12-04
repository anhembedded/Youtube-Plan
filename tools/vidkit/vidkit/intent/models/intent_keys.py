"""Typed key names for intent scenes (D-196)."""
from __future__ import annotations

__all__ = ["CLIP_INTENT_KEYS", "INTENT_SCENE_KEYS", "MAP_INTENT_KEYS", "PICTURE_INTENT_KEYS", "SHOT_KEYS"]

INTENT_SCENE_KEYS = ("name", "shots", "sfx", "music", "title", "subtitle", "subtitles", "source", "comment")
SHOT_KEYS = ("until", "picture", "over", "mood", "clip", "map", "card", "credit", "transition", "comic")
PICTURE_INTENT_KEYS = ("id", "focus", "move", "frame", "keys", "ease", "through", "units", "backdrop", "source")
MAP_INTENT_KEYS = ("window", "places", "route", "zone", "footer", "span", "descend_from", "trace")
CLIP_INTENT_KEYS = ("id", "from")
