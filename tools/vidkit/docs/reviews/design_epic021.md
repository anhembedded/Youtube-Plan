# D-070 Independent Design & Code Review — EPIC-021 (`VK-85..VK-88`)

- **Date:** 2026-11-24
- **Decision / Scope:** [D-154](../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md) · [SPEC](../SPEC.md) (`VK-85..VK-88`) · `EPIC-021B`, `EPIC-021C`, `EPIC-021F`
- **Reviewer:** Fresh-context `research` subagent (independent in context, same model family per `vidkit-code-rules.md` §7.2)
- **Verdict:** **PASS** (after fixing all 3 `Needs fixing` items below)

## 1. Summary of Verified Scope
- `VK-85` (`MediaRemuxer`, `FfmpegRemuxer`, `--audio-only` in `video-build` & `video-make`): copies H.264 stream (`-c:v copy`), encodes AAC, atomic temp-file in-place replacement with Windows `PermissionError` retry, duration guard (`±1 frame`). Measured `9.53 s` in-place remux on a temporary copy of `VP-016_en` (`426.77 s`, 160 MB MP4).
- `VK-86` (`SceneMusicSpec.continue_prev`, `ProjectAudioPlanner`): cross-scene `until: {"scene": "SC-n", "at": ...}` and `continue: true` without resetting or re-fading cues.
- `VK-87` (`ImageLayer` / `PanTiltReveal` `transparent: bool = False`): straight-alpha RGBA compositing onto existing `Canvas` frames (`footage-clip` + `micro-push`/`pan-and-tilt-reveal`), preserving opaque default (`transparent=False`).
- `VK-88` (`MapPlate` `border_colour`/`border_width`, `TextOverlapRule` HUD lint): optional dashed border overrides on `map-journey`, and `TextOverlapRule` checking animated `MapPlate` `text_rects`/`label_rects` against `source-tag`/`dateline` HUD bounds.

## 2. Findings & Resolution

| Severity | Item | Resolution |
| :--- | :--- | :--- |
| **Blocking** | None | — |
| **Needs fixing** | `SceneFileReader` `FX_FIELDS` omitted `"transparent"` (`micro-push`/`pan-and-tilt-reveal`) and `"border_colour"`, `"border_width"` (`map-journey`) | Added to `FX_FIELDS` in `scene_file_reader.py` |
| **Needs fixing** | `--audio-only` duration tolerance was `0.25 s` instead of `±1 frame` (`1.0 / fps`) | Updated to `1.0 / max(1, built.scene.composition.fps)` in `video_build_cli.py` |
| **Needs fixing** | Missing negative test for unknown `until.scene` raising `VidkitError` (`VK-86`) | Added `test_vk86_unknown_until_scene_raises_vidkit_error` in `test_audio_only_and_cross_scene_music.py` |
| **Nit** | `_BuildMockBridge.run` did not forward `audio_only`; `test_vk87_map_plate_accepts_border_colour_and_width` naming | Fixed both; `map_plate.py` (398 lines) and `CONTRACTS.md` port table noted for next refactor |

## 3. Verification
- `unit`, `module`, `integration` suites re-run after all fixes (see task completion record).
- Pre-existing `regression` Windows FreeType/Pillow subpixel golden byte diffs (16 cases in `test_source_tag_dateline_goldens.py` etc.) are unrelated to `EPIC-021`.
