"""Intent-to-layer translation module (D-196, VK-113)."""
from __future__ import annotations

from .contracts import FramingPolicy, IntentExpander
from .impl import (
    DefaultIntentExpander, SubjectFramingPolicy, expansion_to_dict,
    parse_intent_pack, parse_intent_scene, parse_video_registry,
)
from .models import (
    CLIP_INTENT_KEYS, ExpandedEntry, ExpansionResult, INTENT_SCENE_KEYS,
    IntentPack, IntentScene, MAP_INTENT_KEYS, PICTURE_INTENT_KEYS,
    PictureMeta, SHOT_KEYS, ShotIntent, VideoRegistry,
)

__all__ = [
    "CLIP_INTENT_KEYS", "DefaultIntentExpander", "ExpandedEntry", "ExpansionResult",
    "FramingPolicy", "INTENT_SCENE_KEYS", "IntentExpander", "IntentPack",
    "IntentScene", "MAP_INTENT_KEYS", "PICTURE_INTENT_KEYS", "PictureMeta",
    "SHOT_KEYS", "ShotIntent", "SubjectFramingPolicy", "VideoRegistry",
    "expansion_to_dict", "parse_intent_pack", "parse_intent_scene",
    "parse_video_registry",
]
