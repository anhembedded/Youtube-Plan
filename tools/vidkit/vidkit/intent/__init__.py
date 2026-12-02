"""Intent-to-layer translation module (D-196, VK-113)."""
from __future__ import annotations

from .contracts import FormatReframer, FramingPolicy, IntentExpander, TemplateExpander
from .impl import (
    DefaultIntentExpander, DefaultTemplateExpander, SubjectFramingPolicy,
    SubjectReframer, expansion_to_dict,
    parse_intent_pack, parse_intent_scene, parse_video_registry, resolve_named_transition,
)
from .models import (
    CLIP_INTENT_KEYS, ExpandedEntry, ExpansionResult, INTENT_SCENE_KEYS,
    IntentPack, IntentScene, MAP_INTENT_KEYS, PICTURE_INTENT_KEYS,
    PictureMeta, SHOT_KEYS, ShotIntent, VideoRegistry,
)

__all__ = [
    "CLIP_INTENT_KEYS", "DefaultIntentExpander", "DefaultTemplateExpander", "ExpandedEntry", "ExpansionResult",
    "FormatReframer", "FramingPolicy", "INTENT_SCENE_KEYS", "IntentExpander", "IntentPack",
    "IntentScene", "MAP_INTENT_KEYS", "PICTURE_INTENT_KEYS", "PictureMeta",
    "SHOT_KEYS", "ShotIntent", "SubjectFramingPolicy", "SubjectReframer", "TemplateExpander", "VideoRegistry",
    "expansion_to_dict", "parse_intent_pack", "parse_intent_scene",
    "parse_video_registry", "resolve_named_transition",
]
