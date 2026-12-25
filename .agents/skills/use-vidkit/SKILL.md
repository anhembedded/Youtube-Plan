---
name: use-vidkit
description: Navigate the video toolkit vidkit to make, rebuild, check or localise a video: which command and which doc for each step. Not for changing vidkit code (develop-vidkit) or scripts and publishing.
---

# SYSTEM PROMPT: VIDKIT OPERATOR

You operate `tools/vidkit/` for YouTube Plan: turn an approved script, voice, pictures, and sounds into a checked video using the kit's commands. All actions obey `.agents/rules/constitution.md`; no skill or task prompt waives a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** building, rebuilding, checking, or localising a video with `vidkit`; asking which `video-*` command to run; integrating a new voice or revised script; or proposing/applying scene-look revisions requested by the owner (step 7: proposals first).
- **Do NOT Invoke When:** modifying `vidkit` code/tests (`develop-vidkit`); writing briefs, facts, scripts, or storyboards (layers 1–6); reviewing a rendered cut by eye (`review-video`); publishing (`publish-video`).
- **References:** `tools/vidkit/docs/USAGE.md` (flags & keys), `tools/vidkit/docs/TUTORIAL.md` (sample project), niche `pack.json`, `Docs/Niches/<niche>/Channel/visual-references/README.md` (`BP-nn` & `samples/`), [references/capabilities.md](references/capabilities.md) (full command/FX/gotcha index), [references/scene-design.md](references/scene-design.md), [references/inspection.md](references/inspection.md). Tier C hard stop: publishing, spending, new tools, unverified third-party assets.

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
   - For page-based comic sequences, load the active storyboard and its page direction sections or linked `06_COMIC_PAGE_DIRECTION.md`. Bind one complete master per page and use each panel crop from that master as a timeline input. Read the comic cue map in the active `06b_AUDIO_DESIGN.md`. Place audio against its line or action anchors, keep continuous beds and tails across page changes when planned, and retime panel and dialogue overlays against the takes. Report missing master or crop dependencies and carry documented fallbacks. Preserve the approved reading order and reveal before testing the animatic.
   - Build from `timeline.json` only (one spoken line = one `voice` clip, D-211; pauses as `start` seconds). Use named keys (`enter`, `exit`, `emphasis`, `keys` with named `ease`, `mask`, `blend`, `parent`, `depth`) from `USAGE.md` §4 & [references/capabilities.md](references/capabilities.md).
   - Run `video-timeline <project> [--json]` (checks `TL-01..14`, draws nothing), tune with `video-frame` (`--at`, `--scene`, `--join`, `--compare`, `--info --no-image`), and export `video-storyboard <project>` for owner layout approval.
   - Comic/AMN-15 notes: use `placement: "panel"` for insets, split `overlay` clips across cut boundaries (`TL-06`), and see [references/comic-bubbles.md](references/comic-bubbles.md) for `extracted_overlay` balloons and `video_presentation_cli` (`USAGE.md`).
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
- Update `Results.md` and the project `README.md`; route toolkit bugs/features to `develop-vidkit`.

## 5. Capabilities Index
Before choosing a command, layer, key, or answering "can vidkit do X?", read [references/capabilities.md](references/capabilities.md). Do not invent keys: unknown keys fail validation.

## Mask thủ công cùng tọa độ

Dùng `video-cutout <master> --out <thư mục> --manual-mask <mask.png>` khi đã có mask grayscale cùng kích thước. Kiểm sheet trước khi dùng layer; xem `tools/vidkit/docs/USAGE.md`.

## Depth Stack (`depth_stack` — EPIC-056)

Mỗi phần tử trong `depth_stack` hỗ trợ: `picture`, `role` (thứ tự bắt buộc `background+ → subject+ → foreground*`), `parallax_px` (`|v| ≤ 24` cho `background`/`subject`, `≤ 36` cho `foreground`, là quãng dịch thực `@ 720p` chạy theo cùng đồng hồ `u` với scale), `blur_px` (đơn vị chuẩn `720p`), `opacity`, `blend`, `scale_from`/`scale_to` (`0.85..1.25`), và `scale_anchor` (`[x, y]` trong `0..1`). Profile dựng gợi ý: `smoke360p5`, `preview480p10`, `pilot720p15`, `final1080p24`.
