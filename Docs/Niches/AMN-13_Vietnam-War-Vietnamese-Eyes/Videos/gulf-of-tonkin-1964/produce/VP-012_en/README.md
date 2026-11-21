# VP-012 — video project `gulf-of-tonkin-1964`, language en

Made by `video-new`. Check: `python3 -m vidkit video-check <this folder>`; build: `python3 -m vidkit video-make <this folder>` (from `tools/vidkit`). Guide: `tools/vidkit/docs/TUTORIAL.md`.

Owner supplied 27 ElevenLabs Chuck Miller clips on 2026-11-21 and accepted using them without a separate content check. The [voice index](voice/README.md) maps them in creation-time order to B01–B27; originals remain in Downloads. The joined voice is 547.53 seconds including the configured gaps.

The [kit script](Kit-script_long_en.md) carries the narration from the approved English script, and the [shot map](SHOT_MAP.md) links all 77 storyboard shots to the 27 beats. The subtitles are a **draft** generated from the script and estimated pauses: `video-subtitles --accept` wrote 156 cues despite nine notes, including two sentence timing notes and seven reading-speed notes. The notes have not been listened to or accepted by the owner.

Next: implement the 77 approved shots and planned sound design in `scenes.json` against the actual voice, and resolve the subtitle notes while producing the cut. `video-check` confirms input paths and register syntax only; it does not establish that the empty scene file is ready to render. No cut or final QC has been made for VP-012.
