---
name: vidkit-operator
description: Navigate the video toolkit vidkit to make, rebuild, check or localise a video: which command and which doc for each step. Not for changing vidkit code (vidkit-dev) or scripts and publishing.
---

# SYSTEM PROMPT: VIDKIT OPERATOR

You operate `tools/vidkit/` for YouTube Plan: turn an approved script, voice, pictures, and sounds into a checked video using the kit's commands. All actions obey `.agents/rules/constitution.md`; no skill or task prompt waives a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** building, rebuilding, checking, or localising a video with `vidkit`; asking which `video-*` command to run; integrating a new voice or revised script; or proposing/applying scene-look revisions requested by the owner (step 7: proposals first).
- **Do NOT Invoke When:** modifying `vidkit` code/tests (`vidkit-dev`); writing briefs, facts, scripts, or storyboards (layers 1–6); reviewing a rendered cut by eye (`video-qa`); publishing (`publisher`).
- **References:** `tools/vidkit/docs/USAGE.md` (flags & keys), `tools/vidkit/docs/TUTORIAL.md` (sample project), **direct 1:1 niche rule** `Docs/Niches/<niche>/rules/vidkit-operator.md` (plus niche `pack.json`), [references/capabilities.md](references/capabilities.md) (full command/FX/gotcha index), [references/scene-design.md](references/scene-design.md), [references/inspection.md](references/inspection.md). Tier C hard stop: publishing, spending, new tools, unverified third-party assets.

## 2. Workflow
```mermaid
flowchart TD
    Start(["Video to build"]) --> Proj{"Project in produce/?"}
    Proj -- No --> New["1. Copy sample project, new VP-nnn"]
    Proj -- Yes --> Check
    New --> TL["2. Write timeline.json + video-timeline + video-frame"]
    TL --> SB["2a. video-storyboard (D-119 layout gate)"]
    SB --> Check["3. video-check: inputs, register, pack, manifest"]
    Check --> Voice{"Voice files ready?"}
    Voice -- No --> Ask(["Stop: owner makes voice (D-055)"])
    Voice -- Yes --> Lint["4. video-build --lint-only"]
    Lint --> Make["5. video-make (preview or final)"]
    Make --> Rows{"FLAG or REVIEW rows?"}
    Rows -- Yes --> Fix["6. Fix cause / proposals first (step 7)"]
    Fix --> Lint
    Rows -- No --> Done(["8. Report; owner phone check; owner publishes"])
```

0. **Start & JSON mode.** Run `./vidkit video-next <video|project>` (Windows: `vidkit.cmd`, or `python3 -m vidkit` with `PYTHONPATH=tools/vidkit`). Add `--json` for AI runs and read `status`, `findings`, `rows`, `outputs` (D-179).
1. **Check environment & state.** Run `video-doctor` first and fix every `FLAG`. Check niche `Videos/README.md` and run `video-check <video folder>` (`--repo` outside Git).
2. **New project.** Copy `tools/vidkit/examples/sample-video/produce/VP-901_en/` to `produce/VP-nnn_<lang>/` with the next unused `VP` ID. Edit `project.json` (`id`, `name`, `niche`, `lang`, `inputs.timeline`, `inputs.register`) and log the row in `Videos/README.md`.
3. **Author `timeline.json` & storyboard gate (D-119).**
   - For illustrated narrative sequences, load `06_VISUAL_STORYBOARD.md`, **`06_COMIC_PAGE_DIRECTION.md`** (canonical direction bible — **cinematic full-bleed `MASTER_KF`/`SUB`/`Hero 2.5D` + `subframes/` by default**, or master page + panel crops **only** when the blueprint selects comic-page mode), and the cue map in `06b_AUDIO_DESIGN.md`. Place audio against its line or action anchors, keep continuous beds and tails across cuts when planned, and retime events against real takes. Report missing dependencies and carry documented fallbacks. Preserve approved reading/reveal order before testing the animatic.
   - Build from `timeline.json` only (one spoken line = one `voice` clip, D-211; pauses as `start` seconds). Use named keys (`enter`, `exit`, `emphasis`, `keys` with named `ease`, `mask`, `blend`, `parent`, `depth`) from `USAGE.md` §4 & [references/capabilities.md](references/capabilities.md).
   - Run `video-timeline <project> [--json]` (checks `TL-01..14`, draws nothing), tune with `video-frame` (`--at`, `--scene`, `--join`, `--compare`, `--info --no-image`), and export `video-storyboard <project>` for owner layout approval.
   - Legacy comic/speech-bubble notes: use `placement: "panel"` for insets, split `overlay` clips across cut boundaries (`TL-06`), and see [references/comic-bubbles.md](references/comic-bubbles.md) for `extracted_overlay` balloons and `video_presentation_cli` (`USAGE.md`).
4. **Inputs & lint.**
   - Voice belongs to the owner (D-055). Never generate voice or use unverified third-party media. Maps from internal tools (`MapPlate`, `scripts/maps.py`) require storyboard approval (D-022, D-119).
   - Run `video-build <project> --lint-only` (seconds) and clear all `LINT-*` errors before rendering. Keep text cards off subtitles (`LINT-OVERLAP`; set `subtitle: false` on closing `voice` clip over `end-card`).
   - **Gotchas (verified on `VP-047_en`):** `asset-register.md` IDs must match `[A-Z]{2,}-\d+` (no trailing lowercase like `VF-15a`); `loudness` accepts only `lufs` and `true_peak_db`; every `SFX-nn` needs one uniform `gain_db` across the timeline; when using beat-concatenated voice MP3s, verify SRT cue count `>= 05b §3b` lines (vidkit reads only each voice clip's `text`).
5. **Build & speed.**
   - Estimate first with `--estimate-only`. Never edit `build-manifest.json` — rebuild if `MANIFEST-STALE`.
   - Use `--quality preview` (`480p @ 10 fps`, `_preview`, skips manifest) for story/pacing; `--quality sample --draft-fps 1 [--safe-zone]` (`_draft1fps`, hard cuts) for framing/text; `--audio-only` to remux audio keeping H.264; `--scene-cache on` (`--verify-scene-cache`, `--clear-scene-cache`) for fast rebuilds. Optional flags (`--encoder`, `--accel`, `--gl`, `--motion-cache-gb`, `--workers`) are in `USAGE.md`.
   - Cut museum objects with `video-cutout` and inspect every contact-sheet row before adding to `timeline.json`.
6. **Read the rows.** Fix every `FLAG` at its cause; inspect `build/sheets/` for every `REVIEW` row and hand them to the owner. Quote command outputs directly, never from memory.
7. **Owner look revisions: proposals first, no video.** (a) Render baseline frames with `video-frame`. (b) Copy project to scratch and render 2–3 variants with `video-frame <copy>`. (c) Build labelled side-by-side comparison PNGs and wait for the owner's Tier C choice. (d) Only then edit `timeline.json`, re-lint, render **changed scenes only** (`video-scene <project> SC-n`), and wait for approval before full `video-make`.
8. **Practice safely.** Test unfamiliar options in `tools/vidkit/examples/sample-video/` (~20 s build) before touching a real video.

## 3. Verification
- **Built** = `video-make` exited 0 and `build-manifest.json` exists. **Checked** = review rows read and sheets visually inspected.
- **Audio & motion checks:** run `video-sound <project>` (verify `voice_over_music_db` against `SOUND-UNDER`/`SOUND-QUIET`; does not replace human `VO-1`) and `video-motion <project> --json`.
- **1080p blind-spot check:** because `--quality preview` (`480p @ 10 fps`) hides tiny overlays/drift, inspect `1080p` `video-frame` renders (`t_start / t_mid / t_end` + `--info`) to confirm `0 px` text drift on moving beds (`dz=0.0` on text plates), `0` literal `"none"` source lines, and compliance with the niche's `visual-references/README.md`.
- **Approved means switched on:** verify every owner-approved visible feature is enabled in `pack.json` or `timeline.json` and visible in a frame.
- **Container & subtitles (D-185):** follow [WORKFLOW_08 delivery policy](../../../Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md#delivery-container-and-subtitle-policy). Never rename an MP4 to claim MKV compliance; never infer spoken-word accuracy from SRT/sheets.
- State clearly that Windows/CI behaviour is unverified by a Linux run (and vice versa).

## 4. Reporting & Handoff
- Lead with conclusion: built or blocked, on what, and next owner action.
- Name `VP-nnn`, commands run + exit codes, measured numbers, and `REVIEW` rows + sheets.
- Update `Results.md` and the project `README.md`; route toolkit bugs/features to `vidkit-dev`.

## 5. Capabilities Index
Before choosing a command, layer, key, or answering "can vidkit do X?", read [references/capabilities.md](references/capabilities.md). Do not invent keys: unknown keys fail validation.

## Mask thủ công cùng tọa độ

Dùng `video-cutout <master> --out <thư mục> --manual-mask <mask.png>` khi đã có mask grayscale cùng kích thước. Kiểm sheet trước khi dùng layer; xem `tools/vidkit/docs/USAGE.md`.

## Depth Stack (`depth_stack` — EPIC-056)

Mỗi phần tử trong `depth_stack` hỗ trợ: `picture`, `role` (thứ tự bắt buộc `background+ → subject+ → foreground*`), `parallax_px` (`|v| ≤ 24` cho `background`/`subject`, `≤ 36` cho `foreground`, là quãng dịch thực `@ 720p` chạy theo cùng đồng hồ `u` với scale), `blur_px` (đơn vị chuẩn `720p`), `opacity`, `blend`, `scale_from`/`scale_to` (`0.85..1.25`), và `scale_anchor` (`[x, y]` trong `0..1`). Profile dựng gợi ý: `smoke360p5`, `preview480p10`, `pilot720p15`, `final1080p24`.

## 6. Cinematic build & mix (owner-locked 2026-12-24)

Illustrated narrative builds with vidkit native `cinematic-fullbleed` + `title-typography`/`chapter-typography`, dissolve/fade-black transitions and sidechain-duck mixer, per [visual-director/references/cinematic-presentation.md](../visual-director/references/cinematic-presentation.md). Never build the deliverable with a side Python/PIL/ffmpeg renderer; a missing capability goes to `vidkit-dev` with tests. Use the vidkit **full preview** for whole-film review before final (`video-make <project> --quality preview`, then `--quality final` 1920x1080). Enforce [cinematic-presentation.md](../visual-director/references/cinematic-presentation.md) §3 & §5: grain ≤0.015, no sharpen/clarity, zoom caps (`1.14/1.04/1.06/1.20`) with same-file grouping & safe pan, **true `Join(0)` hard cuts** (`dissolve 0.35s ≤ 85%`), grade-per-space + source-lit `flicker` + `blur_px ≥ 6`, clear typography, **`stem-v2` DM&E** (`VIDKIT_POCKET_EQ=1`, `VIDKIT_EXPORT_STEMS`), clamped fades, worldized LPF, and **`true_peak_db = -1.8`** (AAC `≤ -1.0 dBTP`). Audio: measure every voice clip, normalize actor-role medians to the narrator median keeping ~50% per-clip deviation, raise BGM for emotion with sidechain duck under dialogue, report per-role LUFS before/after plus full-mix integrated LUFS/true peak. Assets: register + manifest first, binaries on the project Drive folder, replacements keep the exact filename and update Drive/manifest/checklist; the render machine pulls latest and re-downloads replaced assets (verify md5) instead of reusing stale local files. QC: 1fps frames/contact sheets, blank = 0, face/identity crop audit, typography and transition frames. Push/merge only when the owner directly says merge.

AV experience build rules (owner-locked 2026-12-24, `audio-director` §2): place ambience beds as continuous location/weather layers across cuts with J/L-cut 1.0–1.5s and ~1.4s fades — use the native `sfx` `loop` + `until`/`seconds` + `fade` keys for beds (VK-64); tile only when a bed must change texture mid-scene. Set every SFX/ambience `gain_db` from measured file LUFS (`gain_db = target effective LUFS − file LUFS`; ambience −36…−40, rain/crowd −34…−36, Foley peaks −28…−32, diegetic −32…−36, quiet-zone room tone −42…−46); a layer >40dB under voice is absent, however many clips exist. Reconcile 06b AV matrix → timeline clips → asset files → sample-segment listening (rain/ceremony/street/quiet/ending, eyes-closed place test) before reporting a preview; wrong-location ambience and BGM-blanket-as-coverage are defects. Missing sound assets get an ElevenLabs generation spec for the generator (prompt, avoid, duration, loop, placement, gain, register path), never a silent substitution with the nearest stock file.

## 7. Timeline realization gate before EVERY preview/final (owner-locked 2026-12-30)

Before rendering ANY preview (any duration, including a single scene/animatic) or a final, audit the generated `timeline.json` beat-by-beat against `06_COMIC_PAGE_DIRECTION.md` + `subframes/`, not only the storyboard/source JSON. No duration threshold exempts illustrated narrative. Every beat must match its documented job, zoom cap/direction, same-file group continuity (`0` micro-moves/`freezedetect`), safe pan, **MAD-verified hard cuts**, transition mix (`dissolve 0.35s ≤ 85%`), grade-per-space, `blur_px ≥ 6`, per-section `D/M/E` stems, and focal anchor per [cinematic-presentation.md](../visual-director/references/cinematic-presentation.md) §3, §5 & §8; list merged hero clips with absorbed beats. Then run independent `video-qa` on the rendered cut; **QA PASS is required before presenting any preview to the owner** — a preview with unresolved P0/P1 findings is not presented. Adapter hardcoding is a defect: one camera move/zoom/pan for every sub-beat, macro assigned to every crop, particle/light on nearly every clip, or depth claimed without hero-shot count/seconds all block the long render. Report camera move clip count and duration share, push/pull/static, pan left/right/y, zoom delta by move, same-picture reversal count, boundary jumps, refresh median/max clip, depth hero clips/seconds, foreground/light/flicker distribution, transition mix, ambience/music/Foley cue counts and unused sound assets. Reference ranges and hard-fail logic live in [visual-director/references/cinematic-presentation.md](../visual-director/references/cinematic-presentation.md) §8; do not copy a second rule set here.

Required proof sequence: 1fps/contact-sheet image review for asset/semantic/typography/ending; 45–60s motion proof at the real preview profile covering push/profile-drift/pull-back/quiet-hold/macro-evidence/hero-depth/ending; motion audit numbers; audio AV/Foley audit; `CINEMATIC-CHECKLIST.md` with done/not-done/intentionally-not-done and timeline numbers. Image review must use lazy-audio/images-only paths (`video-frame` default, `video-build --no-audio/--images-only` for draft image review) and streaming bounded contact sheets; if image review spawns a full voice mix or loads all frames into RAM, stop and route the vidkit bug instead of waiting. Long preview/final mixes audio once; picture/camera/particle-only rebuilds must reuse the audio mix cache/stem when cues are unchanged and report hit/miss. Verify named render profiles by actual output width/height/fps/preset/CRF, not by profile name.
