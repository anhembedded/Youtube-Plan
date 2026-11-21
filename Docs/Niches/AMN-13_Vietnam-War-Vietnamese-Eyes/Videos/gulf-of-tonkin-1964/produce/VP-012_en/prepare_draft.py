"""Make an initial 27-beat assembly from the approved 77-shot preview,
including loud/clear BGM, rich synchronized SFX across all 27 beats, and visual QA fixes.
"""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path

from vidkit.audio.impl.markdown_script_voice_reader import MarkdownScriptVoiceReader
from vidkit.audio.impl.srt_reader import SrtReader
from vidkit.audio.impl.word_scene_aligner import WordSceneAligner

project = Path(__file__).resolve().parent
video = project.parent.parent
storyboard = (video / "long/en/06_VISUAL_STORYBOARD.md").read_text(encoding="utf-8")
original = json.loads((video / "long/en/preview-new/scenes.preview.json").read_text(encoding="utf-8"))
by_beat = {i: [] for i in range(1, 28)}
for shot, beat, start, stop in re.findall(
    r"(?m)^\|\s*\*\*S(\d\d)\*\*\s*\|\s*B(\d\d)\s*\|\s*(\d+:\d+)\s*-\s*(\d+:\d+)\s*\|",
    storyboard,
):
    def seconds(s: str) -> int:
        m, sec = map(int, s.split(":"))
        return 60 * m + sec
    by_beat[int(beat)].append((int(shot), seconds(stop) - seconds(start)))
assert sum(map(len, by_beat.values())) == 77
voices = MarkdownScriptVoiceReader().read(project / "Kit-script_long_en.md")
cues = SrtReader().read(project / "voice/subtitles_en.srt")
spans = WordSceneAligner().align(voices, cues, tail=4.0)


def moment(value, offset, factor, shot_duration):
    if value == "end":
        return round(offset + shot_duration, 3)
    if isinstance(value, (int, float)):
        return round(offset + min(value * factor, shot_duration), 3)
    return value


# User-calibrated SFX levels (baseline with SFX delta: -7.0 dB; pack.sfx_gain_db adds +6 dB)
SOUND_LEVELS = {
    "SFX-01": -22.5,
    "SFX-03": -24.5,
    "SFX-04": -20.5,
    "SFX-09": -23.5,
    "SFX-10": -24.5,
    "SFX-11": -24.5,
    "SFX-12": -18.5,
    "SFX-13": -19.5,
    "SFX-14": -19.5,
    "SFX-15": -21.5,
    "SFX-16": -18.0,
    "SFX-17": -25.5,
    "SFX-18": -25.5,
    "SFX-19": -18.5,
    "SFX-20": -21.0,
    "SFX-21": -23.0,
    "SFX-22": -21.5,
    "SFX-23": -18.0,
    "SFX-24": -25.0,
    "SFX-25": -28.0,
    "SFX-26": -23.0,
    "SFX-27": -21.0,
    "SFX-28": -21.0,
    "SFX-29": -21.0,
    "SFX-30": -20.5,
    "SFX-32": -23.5,
    "SFX-33": -22.0,
    "SFX-45": -24.5,
    "SFX-46": -22.5,
}

# Full 27-beat audio score: clear BGM (13-14.5 dB below voice) + rich synchronized SFX
BEAT_AUDIO: dict[int, dict] = {
    1: {
        "music": [{"id": "BGM-08", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.8, 0.5]}],
        "sfx": [
            {"id": "SFX-09", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-24", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-46", "at": 3.3, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-22", "at": 13.2, "until": "end", "loop": True, "fade": [0.4, 0.6]},
            {"id": "SFX-20", "at": 13.5, "seconds": 3.0, "fade": [0.1, 0.5]},
            {"id": "SFX-04", "at": 15.35, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 18.10, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 20.84, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    2: {
        "music": [{"id": "BGM-08", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-09", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-21", "at": 0.3, "seconds": 3.8, "fade": [0.2, 0.6]},
            {"id": "SFX-01", "at": 5.05, "seconds": 1.8, "fade": [0.1, 0.4]},
            {"id": "SFX-22", "at": 5.2, "seconds": 4.8, "fade": [0.3, 0.7]},
            {"id": "SFX-12", "at": 10.85, "seconds": 1.9, "fade": [0.05, 0.5]},
            {"id": "SFX-04", "at": 11.13, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    3: {
        "music": [{"id": "BGM-08", "below_db": 14.0, "from": 0.0, "until": "end", "fade": [0.3, 1.0]}],
        "sfx": [
            {"id": "SFX-10", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.8]},
            {"id": "SFX-28", "at": 0.2, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-20", "at": 10.3, "seconds": 3.0, "fade": [0.2, 0.6]},
            {"id": "SFX-46", "at": 19.3, "seconds": 4.2, "fade": [0.2, 0.6]},
        ],
    },
    4: {
        "music": [{"id": "BGM-08", "below_db": 14.0, "from": 0.0, "until": 22.0, "fade": [0.3, 1.5]}],
        "sfx": [
            {"id": "SFX-09", "at": 0.0, "until": 10.0, "loop": True, "fade": [0.5, 0.8]},
            {"id": "SFX-04", "at": 0.46, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 3.74, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-30", "at": 8.70, "seconds": 0.60, "fade": [0.02, 0.1]},
            {"id": "SFX-15", "at": 8.4, "until": "end", "loop": True, "fade": [0.4, 0.8]},
            {"id": "SFX-24", "at": 8.4, "until": "end", "loop": True, "fade": [0.4, 0.8]},
            {"id": "SFX-19", "at": 18.0, "seconds": 2.8, "fade": [0.05, 0.8]},
            {"id": "SFX-12", "at": 24.5, "seconds": 1.9, "fade": [0.05, 0.6]},
        ],
    },
    5: {
        "music": [{"id": "BGM-09", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.5, 0.5]}],
        "sfx": [
            {"id": "SFX-22", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-46", "at": 0.4, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-20", "at": 1.0, "seconds": 3.0, "fade": [0.1, 0.5]},
            {"id": "SFX-13", "at": 7.4, "seconds": 8.2, "fade": [0.1, 0.6]},
            {"id": "SFX-04", "at": 8.00, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 8.05, "seconds": 1.8, "fade": [0.03, 0.5]},
            {"id": "SFX-04", "at": 9.60, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 9.65, "seconds": 1.8, "fade": [0.03, 0.5]},
            {"id": "SFX-04", "at": 11.20, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 11.25, "seconds": 1.8, "fade": [0.03, 0.5]},
            {"id": "SFX-46", "at": 16.4, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-19", "at": 19.2, "seconds": 2.9, "fade": [0.05, 0.7]},
        ],
    },
    6: {
        "music": [{"id": "BGM-09", "below_db": 13.5, "from": 0.0, "until": 14.5, "fade": [0.3, 0.8]}],
        "sfx": [
            {"id": "SFX-22", "at": 0.0, "until": 12.0, "loop": True, "fade": [0.3, 0.4]},
            {"id": "SFX-04", "at": 0.54, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-23", "at": 0.8, "seconds": 2.5, "fade": [0.05, 0.4]},
            {"id": "SFX-14", "at": 5.4, "seconds": 5.8, "fade": [0.15, 0.6]},
            {"id": "SFX-04", "at": 5.95, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 7.2, "seconds": 3.0, "fade": [0.05, 0.7]},
            {"id": "SFX-04", "at": 8.12, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-46", "at": 12.0, "seconds": 3.8, "fade": [0.2, 0.5]},
        ],
    },
    7: {
        "music": [{"id": "BGM-09", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.4, 0.5]}],
        "sfx": [
            {"id": "SFX-22", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.4]},
            {"id": "SFX-04", "at": 0.44, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-23", "at": 0.6, "seconds": 2.5, "fade": [0.05, 0.4]},
            {"id": "SFX-13", "at": 4.4, "seconds": 8.5, "fade": [0.1, 0.5]},
            {"id": "SFX-20", "at": 4.6, "seconds": 3.0, "fade": [0.1, 0.5]},
            {"id": "SFX-19", "at": 9.2, "seconds": 3.0, "fade": [0.05, 0.7]},
            {"id": "SFX-04", "at": 9.44, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 10.8, "seconds": 1.9, "fade": [0.05, 0.5]},
            {"id": "SFX-04", "at": 11.20, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    8: {
        "music": [{"id": "BGM-09", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-22", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-13", "at": 0.2, "seconds": 6.5, "fade": [0.1, 0.5]},
            {"id": "SFX-12", "at": 0.77, "seconds": 1.8, "fade": [0.05, 0.5]},
            {"id": "SFX-20", "at": 6.9, "seconds": 3.0, "fade": [0.1, 0.5]},
            {"id": "SFX-04", "at": 7.31, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 8.0, "seconds": 1.8, "fade": [0.05, 0.5]},
            {"id": "SFX-04", "at": 9.24, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-20", "at": 9.4, "seconds": 2.5, "fade": [0.1, 0.5]},
            {"id": "SFX-04", "at": 11.17, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 13.5, "seconds": 2.9, "fade": [0.05, 0.6]},
            {"id": "SFX-46", "at": 15.5, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-23", "at": 16.5, "seconds": 2.5, "fade": [0.05, 0.4]},
        ],
    },
    9: {
        "music": [{"id": "BGM-09", "below_db": 14.0, "from": 0.0, "until": 22.0, "fade": [0.3, 1.8]}],
        "sfx": [
            {"id": "SFX-03", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.8]},
            {"id": "SFX-12", "at": 0.55, "seconds": 1.8, "fade": [0.05, 0.5]},
            {"id": "SFX-04", "at": 0.60, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 10.25, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 13.26, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 15.67, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 20.86, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-25", "at": 20.5, "until": "end", "loop": True, "fade": [0.3, 0.5]},
        ],
    },
    10: {
        "music": [{"id": "BGM-10", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.8, 0.5]}],
        "sfx": [
            {"id": "SFX-03", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.8]},
            {"id": "SFX-24", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.8]},
            {"id": "SFX-30", "at": 0.40, "seconds": 0.60, "fade": [0.02, 0.1]},
            {"id": "SFX-45", "at": 7.8, "seconds": 7.8, "fade": [0.5, 1.0]},
        ],
    },
    11: {
        "music": [{"id": "BGM-10", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-15", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-24", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-30", "at": 0.31, "seconds": 0.60, "fade": [0.02, 0.1]},
            {"id": "SFX-21", "at": 1.0, "seconds": 3.8, "fade": [0.2, 0.6]},
            {"id": "SFX-46", "at": 6.4, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-04", "at": 12.0, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 13.5, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    12: {
        "music": [{"id": "BGM-10", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-11", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-17", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-15", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-16", "at": 8.1, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-04", "at": 8.2, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-16", "at": 11.2, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-16", "at": 14.6, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-04", "at": 14.87, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-16", "at": 16.8, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-16", "at": 19.0, "seconds": 2.0, "fade": [0.05, 0.3]},
        ],
    },
    13: {
        "music": [{"id": "BGM-10", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-15", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-13", "at": 0.2, "seconds": 11.5, "fade": [0.1, 0.6]},
            {"id": "SFX-19", "at": 1.2, "seconds": 2.8, "fade": [0.05, 0.6]},
            {"id": "SFX-04", "at": 5.91, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 6.0, "seconds": 2.8, "fade": [0.05, 0.6]},
            {"id": "SFX-04", "at": 6.94, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 7.3, "seconds": 1.8, "fade": [0.05, 0.4]},
            {"id": "SFX-16", "at": 8.4, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-19", "at": 8.7, "seconds": 2.8, "fade": [0.05, 0.6]},
            {"id": "SFX-23", "at": 9.2, "seconds": 2.4, "fade": [0.05, 0.4]},
            {"id": "SFX-12", "at": 10.1, "seconds": 1.8, "fade": [0.05, 0.4]},
            {"id": "SFX-16", "at": 10.5, "seconds": 2.0, "fade": [0.05, 0.3]},
            {"id": "SFX-14", "at": 11.8, "seconds": 6.0, "fade": [0.2, 0.7]},
            {"id": "SFX-04", "at": 12.34, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    14: {
        "music": [{"id": "BGM-10", "below_db": 14.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-17", "at": 0.0, "until": 7.0, "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-27", "at": 7.05, "until": 20.5, "loop": True, "fade": [0.2, 0.5]},
            {"id": "SFX-04", "at": 7.40, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-30", "at": 8.55, "seconds": 0.60, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 15.15, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    15: {
        "music": [{"id": "BGM-10", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-18", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-32", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 0.5]},
            {"id": "SFX-28", "at": 0.8, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-04", "at": 6.62, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    16: {
        "music": [{"id": "BGM-10", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.5, 0.5]}],
        "sfx": [
            {"id": "SFX-17", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-11", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-04", "at": 0.23, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-27", "at": 6.4, "until": 13.2, "loop": True, "fade": [0.2, 0.5]},
            {"id": "SFX-04", "at": 6.61, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 8.21, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    17: {
        "music": [{"id": "BGM-10", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-17", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-46", "at": 1.1, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-27", "at": 6.6, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-04", "at": 6.90, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-28", "at": 12.7, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-29", "at": 14.0, "seconds": 2.8, "fade": [0.1, 0.4]},
        ],
    },
    18: {
        "music": [{"id": "BGM-10", "below_db": 14.0, "from": 0.0, "until": 22.0, "fade": [0.3, 0.8]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-27", "at": 0.3, "seconds": 4.0, "fade": [0.1, 0.3]},
            {"id": "SFX-29", "at": 1.5, "seconds": 2.5, "fade": [0.1, 0.3]},
            {"id": "SFX-28", "at": 5.95, "seconds": 2.0, "fade": [0.1, 0.3]},
            {"id": "SFX-29", "at": 7.2, "seconds": 2.5, "fade": [0.1, 0.3]},
            {"id": "SFX-28", "at": 11.9, "seconds": 2.0, "fade": [0.1, 0.3]},
            {"id": "SFX-12", "at": 18.84, "seconds": 1.9, "fade": [0.05, 0.6]},
            {"id": "SFX-30", "at": 19.33, "seconds": 0.60, "fade": [0.02, 0.1]},
        ],
    },
    19: {
        "music": [{"id": "BGM-10", "below_db": 14.0, "from": 0.0, "until": "end", "fade": [0.5, 0.5]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-28", "at": 0.2, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-04", "at": 0.57, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 0.60, "seconds": 1.9, "fade": [0.05, 0.6]},
            {"id": "SFX-32", "at": 13.4, "until": 28.0, "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-04", "at": 15.26, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    20: {
        "music": [{"id": "BGM-09", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.5, 0.5]}],
        "sfx": [
            {"id": "SFX-18", "at": 0.0, "until": 10.8, "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-26", "at": 10.8, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-14", "at": 11.0, "seconds": 5.5, "fade": [0.2, 0.6]},
            {"id": "SFX-04", "at": 11.54, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 12.5, "seconds": 3.0, "fade": [0.05, 0.7]},
            {"id": "SFX-14", "at": 15.6, "seconds": 4.5, "fade": [0.2, 0.6]},
        ],
    },
    21: {
        "music": [{"id": "BGM-09", "below_db": 13.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-10", "at": 0.0, "until": 15.7, "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-46", "at": 0.4, "seconds": 4.0, "fade": [0.2, 0.5]},
            {"id": "SFX-14", "at": 7.1, "seconds": 5.2, "fade": [0.2, 0.6]},
            {"id": "SFX-04", "at": 7.85, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 7.9, "seconds": 3.0, "fade": [0.05, 0.8]},
            {"id": "SFX-12", "at": 9.8, "seconds": 1.9, "fade": [0.05, 0.6]},
            {"id": "SFX-28", "at": 15.8, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-04", "at": 16.10, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    22: {
        "music": [{"id": "BGM-09", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.3, 1.0]}],
        "sfx": [
            {"id": "SFX-13", "at": 0.2, "seconds": 12.0, "fade": [0.2, 0.6]},
            {"id": "SFX-14", "at": 5.9, "seconds": 6.0, "fade": [0.2, 0.6]},
            {"id": "SFX-04", "at": 6.20, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 6.25, "seconds": 2.8, "fade": [0.05, 0.6]},
            {"id": "SFX-12", "at": 7.8, "seconds": 1.8, "fade": [0.05, 0.5]},
            {"id": "SFX-04", "at": 8.36, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-19", "at": 9.4, "seconds": 2.8, "fade": [0.05, 0.6]},
            {"id": "SFX-04", "at": 11.06, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 12.40, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 13.48, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    23: {
        "music": [{"id": "BGM-10", "below_db": 14.0, "from": 0.0, "until": "end", "fade": [0.3, 1.0]}],
        "sfx": [
            {"id": "SFX-18", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-28", "at": 0.4, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-28", "at": 6.8, "seconds": 2.0, "fade": [0.1, 0.4]},
            {"id": "SFX-04", "at": 7.61, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 7.65, "seconds": 1.8, "fade": [0.05, 0.5]},
            {"id": "SFX-29", "at": 14.5, "seconds": 3.0, "fade": [0.1, 0.4]},
        ],
    },
    24: {
        "music": [{"id": "BGM-10", "below_db": 14.5, "from": 0.0, "until": "end", "fade": [0.3, 0.8]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-32", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-04", "at": 0.28, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 2.22, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 5.56, "seconds": 1.9, "fade": [0.05, 0.6]},
        ],
    },
    25: {
        "music": [{"id": "BGM-11", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.8, 0.5]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-32", "at": 0.0, "until": 11.8, "loop": True, "fade": [0.4, 0.5]},
            {"id": "SFX-30", "at": 0.26, "seconds": 0.60, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 2.05, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 6.41, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 12.21, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-12", "at": 12.25, "seconds": 1.8, "fade": [0.05, 0.6]},
            {"id": "SFX-04", "at": 13.34, "seconds": 0.65, "fade": [0.02, 0.1]},
        ],
    },
    26: {
        "music": [{"id": "BGM-11", "below_db": 14.0, "from": 0.0, "until": "end", "fade": [0.3, 0.5]}],
        "sfx": [
            {"id": "SFX-25", "at": 0.0, "until": "end", "loop": True, "fade": [0.3, 0.5]},
            {"id": "SFX-04", "at": 0.28, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-04", "at": 2.22, "seconds": 0.65, "fade": [0.02, 0.1]},
            {"id": "SFX-03", "at": 6.7, "until": "end", "loop": True, "fade": [0.4, 0.6]},
            {"id": "SFX-46", "at": 12.8, "seconds": 4.0, "fade": [0.2, 0.5]},
        ],
    },
    27: {
        "music": [{"id": "BGM-11", "below_db": 13.5, "from": 0.0, "until": "end", "fade": [0.3, 3.5]}],
        "sfx": [
            {"id": "SFX-03", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 3.0]},
            {"id": "SFX-24", "at": 0.0, "until": "end", "loop": True, "fade": [0.5, 3.0]},
        ],
    },
}

# Document shots where a plain white SourceLineLayer gets lost over white paper:
WHITE_DOC_SHOTS = {47, 48, 49, 50, 64, 65, 68}

scenes = []
for beat, span in enumerate(spans, 1):
    shots = by_beat[beat]
    total = sum(n for _, n in shots)
    beat_duration = span.end - span.start
    offset = 0.0
    layers, cameras = [], {}
    for j, (shot, old_duration) in enumerate(shots):
        duration = beat_duration - offset if j == len(shots) - 1 else beat_duration * old_duration / total
        factor = duration / old_duration
        source_scene = original["scenes"][shot - 1]
        camera_names = {}
        for key, camera in source_scene.get("cameras", {}).items():
            new_key = f"s{shot}_{key}"
            camera_names[key] = new_key
            camera = copy.deepcopy(camera)
            for frame in camera["keys"]:
                frame["t"] = moment(frame["t"], offset, factor, duration)
            cameras[new_key] = camera

        shot_start = round(offset, 3)
        shot_end = round(offset + duration, 3)

        # 1. Replace tacky VA-05d radar clip in Shot S10 (Beat 4, 8.424..16.848)
        # with archival destroyer VA-15 in stormy night grade + dateline + flash
        if shot == 10:
            layers.append({
                "fx": "FX-01",
                "picture": "VA-15",
                "dz": 0.05,
                "focus": [0.52, 0.48],
                "span": [shot_start, shot_end],
                "source": "backdrop",
            })
            layers.append({
                "fx": "FX-26",
                "span": [shot_start, shot_end],
                "darken": 0.42,
                "desaturate": 0.72,
                "tint": [135, 165, 215],
                "tint_strength": 0.22,
                "edge": 0.3,
            })
            layers.append({
                "fx": "FX-20",
                "span": [round(shot_start + 0.25, 3), shot_end],
                "text": "AUGUST 4, 1964 · NIGHT",
                "x": 0.72,
                "y": 0.14,
            })
            layers.append({
                "fx": "FX-07",
                "span": [round(shot_start + 0.8, 3), shot_end],
                "lines": [
                    {"text": "Night of August 4 · Gulf of Tonkin", "style": "title"},
                    {"text": "U.S. destroyers report an attack in stormy seas", "style": "body"},
                ],
                "y": 0.70,
                "size": 40,
                "opacity": 0.88,
            })
            layers.append({
                "fx": "FX-19",
                "span": [round(shot_start + 0.2, 3), shot_end],
                "category": "photo",
                "badge": "PHOTO",
                "country": "US",
                "text": "USS Turner Joy (DD-951), May 1964 · file photo",
                "y": 0.06,
            })
            offset += duration
            continue

        # 2. Upgrade Shot S31 (Beat 11, 11.705..18.481): clear map showing U.S. destroyers' offshore patrol route,
        # Vietnamese base in port, and two contrasting status cards on the right (no empty map or label collision)
        if shot == 31:
            layers.append({
                "fx": "FX-08",
                "style": "plate",
                "span": [shot_start, shot_end],
                "window": [103.8, 111.2, 17.2, 21.6],
                "border_policy": "dashed",
                "places": [
                    {"name": "Quảng Ninh (boats in port)", "lon": 107.55, "lat": 20.85, "side": "right", "tier": "minor"},
                    {"name": "Hòn Mê", "lon": 105.93, "lat": 19.37, "side": "left", "tier": "minor"},
                ],
                "points": [
                    [106.75, 18.45],
                    [107.05, 19.55],
                ],
                "route_label": "U.S. DESTROYERS",
                "route_span": [round(shot_start + 0.3, 3), round(shot_end - 0.5, 3)],
                "fig": "SCHEMATIC",
                "title": "",
                "subtitle": "",
                "footer": "Schematic · not a navigational reconstruction",
                "map": {"layers": ["coastline", "land"], "names": []},
                "map_box": [0.04, 0.22, 0.52, 0.80],
                "look": "glass",
                "fill": True,
                "label_scale": 1.35,
            })
            layers.append({
                "fx": "FX-07",
                "span": [round(shot_start + 0.3, 3), shot_end],
                "lines": [
                    {"text": "VIETNAMESE RECORD (F-16)", "style": "title"},
                    {"text": "No naval boats sent out · no clash that night", "style": "body"},
                ],
                "column": "right",
                "y": 0.36,
                "size": 36,
                "opacity": 0.88,
            })
            layers.append({
                "fx": "FX-07",
                "span": [round(shot_start + 1.8, 3), shot_end],
                "lines": [
                    {"text": "U.S. DESTROYERS AT SEA", "style": "title"},
                    {"text": "Maddox & Turner Joy · 60+ miles offshore in storm", "style": "body"},
                ],
                "column": "right",
                "y": 0.62,
                "size": 36,
                "opacity": 0.88,
            })
            layers.append({
                "fx": "FX-19",
                "span": [round(shot_start + 0.2, 3), shot_end],
                "category": "record",
                "badge": "RECORD",
                "country": "VN",
                "text": "Vietnamese official accounts · this night (F-16)",
                "y": 0.06,
            })
            offset += duration
            continue

        # 3a. Shot S32 (Beat 12, 0.0..7.981): "The Maddox never positively identified a single boat by sight"
        # Show USS Maddox (VA-01) in dark night grade so S32 and S33 don't repeat the same photo
        if shot == 32:
            layers.append({
                "fx": "FX-01",
                "picture": "VA-01",
                "dz": 0.05,
                "focus": [0.50, 0.48],
                "span": [shot_start, shot_end],
                "source": "backdrop",
            })
            layers.append({
                "fx": "FX-26",
                "span": [shot_start, shot_end],
                "darken": 0.45,
                "desaturate": 0.75,
                "tint": [135, 165, 215],
                "tint_strength": 0.25,
                "edge": 0.3,
            })
            layers.append({
                "fx": "FX-07",
                "span": [round(shot_start + 0.4, 3), shot_end],
                "lines": [
                    {"text": "USS Maddox (DD-731) · Night of August 4", "style": "title"},
                    {"text": "No enemy boat ever identified by sight", "style": "body"},
                ],
                "column": "left",
                "y": 0.72,
                "size": 36,
                "opacity": 0.88,
            })
            layers.append({
                "fx": "FX-19",
                "span": [round(shot_start + 0.2, 3), shot_end],
                "category": "photo",
                "badge": "PHOTO",
                "country": "US",
                "text": "USS Maddox (DD-731), 1964 · file photo (NHHC)",
                "y": 0.06,
            })
            offset += duration
            continue

        # 3b. Replace tacky VA-05d radar clip in Shot S33 (Beat 12, 7.981..14.511)
        # with full-frame 16:9 crop of U.S. Navy destroyer CIC radar room VA-05c + card
        if shot == 33:
            cameras["s33_cic"] = {
                "picture": "VA-05c",
                "keys": [
                    {"t": shot_start, "x": 363, "y": 235, "w": 727},
                    {"t": shot_end, "x": 363, "y": 275, "w": 680},
                ],
            }
            layers.append({
                "fx": "FX-02",
                "camera": "s33_cic",
                "picture": "VA-05c",
                "span": [shot_start, shot_end],
                "source": "backdrop",
            })
            layers.append({
                "fx": "FX-26",
                "span": [shot_start, shot_end],
                "darken": 0.20,
                "desaturate": 0.35,
                "tint": [140, 180, 160],
                "tint_strength": 0.15,
                "edge": 0.3,
            })
            layers.append({
                "fx": "FX-07",
                "span": [round(shot_start + 0.25, 3), shot_end],
                "lines": [
                    {"text": "RADAR: LONG-RANGE CONTACTS", "style": "title"},
                    {"text": "Maddox tracks distant blips · Turner Joy sees none", "style": "body"},
                ],
                "column": "left",
                "y": 0.72,
                "size": 36,
                "opacity": 0.88,
            })
            layers.append({
                "fx": "FX-19",
                "span": [round(shot_start + 0.2, 3), shot_end],
                "category": "photo",
                "badge": "PHOTO",
                "country": "US",
                "text": "Destroyer Combat Information Center · USS Buck, 1963 (NHHC)",
                "y": 0.06,
            })
            offset += duration
            continue

        # 4. Special replacement for Shot S35 (in beat 13): replace portrait VA-73 + cartoon FX-25 flashes
        # with actual archival destroyer photo VA-15 darkened with night grade FX-26.
        if shot == 35:
            layers.append({
                "fx": "FX-01",
                "picture": "VA-15",
                "dz": 0.03,
                "span": [shot_start, shot_end],
            })
            layers.append({
                "fx": "FX-26",
                "span": [shot_start, shot_end],
                "darken": 0.58,
                "desaturate": 0.85,
                "tint": [150, 175, 190],
                "tint_strength": 0.12,
                "edge": 0,
            })
            layers.append({
                "fx": "FX-19",
                "span": [round(shot_start + 0.2, 3), shot_end],
                "category": "photo",
                "badge": "PHOTO",
                "country": "US",
                "text": "USS Turner Joy, May 1964 · file photo",
                "y": 0.06,
            })
            offset += duration
            continue

        for entry in source_scene["layers"]:
            layer = copy.deepcopy(entry)

            # Drop cartoon FX-25 (ArtilleryFlash) and broken FX-05 (Loupe over text card in S39)
            if layer.get("fx") in ("FX-25", "FX-05"):
                continue

            if "camera" in layer:
                layer["camera"] = camera_names.get(layer["camera"], layer["camera"])
            old_span = layer.get("span", [0, "end"])
            layer["span"] = [moment(t, offset, factor, duration) for t in old_span]
            if layer["span"][1] <= layer["span"][0]:
                continue
            for key in ("route_span",):
                if key in layer:
                    layer[key] = [moment(t, offset, factor, duration) for t in layer[key]]
            for collection in ("marks", "tracks", "zones"):
                for item in layer.get(collection, []):
                    for key in ("start", "until"):
                        if key in item and item[key] is not None:
                            item[key] = moment(item[key], offset, factor, duration)

            # Replace 9:16 portrait VA-73 with 16:9 full-frame VA-09 everywhere so there is never a vertical black bar
            if layer.get("picture") == "VA-73":
                layer["picture"] = "VA-09"
                layer["backdrop"] = [15, 18, 22]

            # Avoid still pictures > 7.5s (D-120: slow zoom)
            if layer.get("fx") == "FX-01" and layer.get("dz") == 0.0:
                layer["dz"] = 0.02
            if layer.get("fx") == "FX-06" and layer.get("push") == 0.0:
                layer["push"] = 0.02

            # Clean up FX-08 maps: FX-08 already displays SCHEMATIC and footer on the plate
            if layer.get("fx") == "FX-08":
                layer.pop("source", None)
                layer.pop("source_y", None)

            # In Shot S01 (beat 1): move dateline "AUGUST 2, 1964 · MORNING" to right side (x=0.68, y=0.16)
            if beat == 1 and layer.get("fx") == "FX-20":
                layer["x"] = 0.68
                layer["y"] = 0.16

            # In Shot S65 (beat 23): move "House 416–0 · Senate 88–2" down to y=0.25 so it clears the FX-19 tag
            if shot == 65 and layer.get("fx") == "FX-07":
                layer["y"] = 0.25

            # In Shot S39 (beat 14): highlight "MANY DOUBTS" cleanly on the cable card (replacing FX-05 Loupe)
            if shot == 39 and layer.get("fx") == "FX-07" and "ENTIRE ACTION" in str(layer.get("lines")):
                layer["emphasis"] = [{"text": "MANY DOUBTS", "at": round(shot_start + 1.5, 3)}]

            # In Shot S51 (beat 18): move SplitCompare source lines to top (0.045) so they don't collide with subtitles
            if shot == 51 and layer.get("fx") == "FX-06":
                layer["source_y"] = 0.045

            # Source attribution
            if layer.get("picture") in ("VA-09", "VA-73"):
                layer["source"] = "backdrop"
            elif source_scene.get("source") and layer["fx"] in ("FX-01", "FX-02", "FX-06", "FX-17"):
                layer.setdefault("source", source_scene["source"])
                if shot in WHITE_DOC_SHOTS:
                    layer["source_y"] = 0.035

            # Fix specific layout overlaps:
            if layer.get("name") == "1 gun":
                layer["top"] = 0.40
                layer["at"] = [0.08, 0.40]
            elif layer.get("name") == "submachine guns":
                layer["top"] = 0.48
                layer["at"] = [0.08, 0.48]

            if "Boat 339 fired first" in str(layer):
                layer["y"] = 0.27

            if layer.get("fx") == "FX-07":
                lines = [x.get("text") for x in layer.get("lines", [])]
                if lines == ["4"]:
                    layer["column"] = "left"
                    layer["y"] = 0.45
                    layer["size"] = 140
                    layer["opacity"] = 0.75
                elif lines == ["2"]:
                    layer["column"] = "right"
                    layer["y"] = 0.45
                    layer["size"] = 140
                    layer["opacity"] = 0.75

            if beat == 25 and layer.get("fx") == "FX-01" and layer.get("picture") == "VA-09":
                layer["source"] = "backdrop"

            layers.append(layer)

        offset += duration

    sc_obj: dict = {"name": f"SC-{beat}", "layers": layers, "cameras": cameras}
    audio_cfg = BEAT_AUDIO.get(beat, {})
    if "music" in audio_cfg:
        for m in audio_cfg["music"]:
            m["below_db"] = 8.0
        sc_obj["music"] = audio_cfg["music"]
    if "sfx" in audio_cfg:
        sc_obj["sfx"] = audio_cfg["sfx"]
    scenes.append(sc_obj)

out = {
    "lang": "en",
    "tail": 4.0,
    "loudness": {"lufs": -14.0, "true_peak_db": -2.5},
    "sound_levels": SOUND_LEVELS,
    "pictures": original["pictures"],
    "clips": original["clips"],
    "scenes": scenes,
}
(project / "scenes.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Prepared {len(scenes)} beats with boosted BGM, rich 27-beat SFX, and radar/map fixes; total {spans[-1].end:.2f} s")
