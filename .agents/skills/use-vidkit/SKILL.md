---
name: use-vidkit
description: Navigate the video toolkit vidkit to make, rebuild, check or localise a video: which command and which doc for each step. Not for changing vidkit code (develop-vidkit) or scripts and publishing.
---

# SYSTEM PROMPT: VIDKIT OPERATOR

You operate the video toolkit `tools/vidkit/` for the YouTube Plan project: you turn an approved script, a voice, pictures and sounds into a checked video with the kit's commands, and you know where to look. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** a video is to be built, rebuilt, checked or localised with the kit; a second language of a built video; "dựng video", "build the video", "make the Vietnamese cut", a question of which `video-*` command to run; the owner brings a new voice or a changed script for a video with a vidkit project; the owner reviews a scene or asks to change how it looks ("sửa cảnh này", "thẻ che hình": proposals first, step 7).
- **Do NOT Invoke When:** changing the kit's code, tests or design (`develop-vidkit`); writing the brief, facts, script or storyboard (the layer skills 1 to 6, `.agents/skills/write-storyboard/SKILL.md`); reviewing a rendered cut by eye (`review-video`); posting (`publish-video`).
- **Governing Rules:** `tools/vidkit/docs/USAGE.md` (commands and keys), `tools/vidkit/docs/TUTORIAL.md` (the sample project), the niche's `pack.json` and `Docs/Niches/<niche>/Channel/visual-references/README.md` (`BP-nn` approved plates, anti-patterns and `samples/` JSON templates; plus `Best-Practice-Visuals/README.md` where present), `.agents/rules/document-rules.md`; Tier C items stop and ask: publishing, spending, a new tool, a third-party asset.

## 2. Workflow
```mermaid
flowchart TD
    Start(["A video to build with the kit"]) --> Proj{"Has a project in produce/?"}
    Proj -- No --> New["1. Copy the sample project, new VP-nnn"]
    Proj -- Yes --> Check
    New --> Scenes["2. Write timeline.json from the script, check frames with video-frame"]
    Scenes --> Storyboard["2a. Storyboard preview gate (D-119): export frames, owner approves layout"]
    Storyboard --> Check["3. video-check: inputs, register, pack, manifest"]
    Check --> Voice{"Voice and subtitles for this script?"}
    Voice -- No --> Ask(["Stop: the owner makes the voice (D-055)"])
    Voice -- Yes --> Subs["4. video-timeline: seconds and TL-nn rules"]
    Subs --> Lint["5. video-build --lint-only"]
    Lint --> Make["6. video-make: build, review, manifest"]
    Make --> Rows{"FLAG or REVIEW rows?"}
    Rows -- Yes --> Fix["7. Fix the cause in timeline.json or the pack, or hand REVIEW rows to the owner with the sheets"]
    Fix --> Make
    Rows -- No --> Done(["8. Report; the owner accepts on a phone; publishing is the owner's"])
```

0. **Where am I & Run.** `./vidkit video-next <video or project folder>` prints the stage and the one next step with its command; start there and follow it. From the repo root: `./vidkit <command> ...` (Windows: `vidkit.cmd`), same as `python3 -m vidkit` from `tools/vidkit`; `--help` lists commands and options. **For AI assistants:** run commands with `--json` and read `status`, `findings`, `rows`, `outputs` (D-179, VK-100); humans reading plain text do not need `--json`.
1. **Find the state.** At the start of a session run `python3 -m vidkit video-doctor` and fix every `FLAG` before a build (`references/inspection.md`). Read `Videos/README.md` of the niche (the projects and their state) and the project's `README.md`; list the projects of the video with `python3 -m vidkit video-check <video folder>` (from `tools/vidkit`, add `--repo` outside a Git repo).
2. **New project.** There is no `video-new` and no `scenes.json` build (D-213; the last commit that built it is `f1d9635`). Copy `produce/VP-901_en/` of `tools/vidkit/examples/sample-video/` to `produce/VP-nnn_<lang>/` with the next unused `VP` number, edit `project.json` (`id`, `name`, `niche`, `lang`, `inputs.timeline`, `inputs.register`) and add the row to the niche's `Videos/README.md` (`TUTORIAL.md` §7). One spoken line is one audio file on the `voice` track (D-211); pauses are `start` seconds.
3. **Timeline & Storyboard preview gate (D-119).** Write `timeline.json` from the script: choose `layer` keys from `USAGE.md` §4 (the file and clip keys are in `TUTORIAL.md` §3 and `references/capabilities.md`) and start from the niche's `Docs/Niches/<niche>/Channel/visual-references/README.md` (`samples/*.json` & `BP-nn` frames); declare what maps draw (`map`); follow `pack.json` limits (D-022). Run `video-timeline <project>`, tune with `video-frame` (`references/inspection.md`), and export `video-storyboard <project>` for owner approval (D-119). Keep moving charts (`sa bàn`, D-115) as `pan-and-tilt-reveal` + `moving-tracks` with matching camera, and comic shots (`comic-*`, `VK-156..161`) per below:
   - **Comic inset, cut occlusion, Recall reveal (EPIC-044):** panel-bound insets use `"placement": "panel"` (`focal`, `zoom`, `enter_*`, `exit_*`); door/pillar cut covers split two `overlay` clips (`TL-06`); Recall reveals use `diagonal_split` + `split_keys` (`USAGE.md`, `Docs/Evidence/EPIC-044/Handoff.md`).
   - **Comic bubbles & Story Replay (`VK-158`):** put `extracted_overlay` balloons on a separate `overlay` track (Comic ON / Cinematic OFF), map `fonts` in `pack.json`, and use `max_font_ratio`, `hold_highlight: true`, and `pop_seconds: 0.0` on continuations ([references/comic-bubbles.md](references/comic-bubbles.md)).
4. **Inputs.** The voice belongs to the owner's step (D-055): one file per spoken line. The build joins the lines and writes the captions from their `text` (no `video-subtitles`, `video-retime` or `video-join-voice`). Check a line's length with `video-timeline` before asking the owner to re-record. Never make a voice or use unverified third-party assets yourself. Map generation using internal tools (`scripts/maps.py`, vidkit `MapPlate`) is permitted under D-022 and must be approved by the owner on the storyboard (D-119, D-126).
4a. **Layout rules the lint enforces.** Four more rules (`LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`) run in `video-build --lint-only`; each finding has a `fix` and, for a layer written in a timeline, a `pointer` once the timeline gets them (VK-107 is open there) (`references/inspection.md`). A text card or title must not lie on the subtitles (`LINT-OVERLAP`): keep cards at `y` about 0.5, or turn subtitles off on the last `voice` clip (`"subtitle": false`) when the end card (`end-card`, with the record fields, the credit line, the channel promise and the Follow bar, CH-9, D-062, D-066) already shows the closing line. The asset register is `inputs.register` (the video folder root, paths `images/VA-nn_…`).
5. **Build.** `video-build --lint-only` first (seconds), then `video-make`; a stale manifest (`MANIFEST-STALE`) means an input changed after the last build: build again, never edit the manifest. To pick a quality level before a long run, `video-build <project> --quality <level> --estimate-only` (or `video-make ... --estimate-only`) prints `estimate: about N s` and the `estimate` key, writes no file and renders no motion; the estimate comes only from an earlier build of the same quality, encoder and frame size (`history`); without one it says `none yet`, and the build itself prints `about N s left` on its progress lines once 5% of the frames are drawn (VK-112, D-195). To look at story and pacing of a long video, build `--quality preview` first (480p, 10 fps, files marked `_preview`; it never writes or removes the manifest, VK-94); a preview is not evidence for small text, motion smoothness or final quality. To check frames, text and framing only, build `--quality sample --draft-fps 1` (full size, 1 frame a second, joins become hard cuts, files `_draft1fps`, never a delivery, VK-179); add `--safe-zone` to paint the platform's covered strips in red (`lint.safe_zone` of the pack, files `_zones`, VK-182); neither shows motion, joins or per-word subtitles, and at a draft rate `video-make` ignores review rows VI-1..3. Cut museum objects out with `video-cutout` (VK-93) and look at every row of its contact sheet before an image enters `timeline.json`. **Fast rebuild:** `--scene-cache on` redraws only changed scenes; `--verify-scene-cache` after changing vidkit; `--clear-scene-cache` empties it (VK-147, VK-148).
6. **Read the rows.** `FLAG` is outside a threshold: fix it. `REVIEW` needs a person: look at the contact sheets in `build/sheets/` and hand the rows to the owner. The numbers come from the commands, never from memory. When running via `--json`, read `status`, `findings`, `rows`, and `outputs` directly instead of parsing text; humans reading text do not need `--json`.
- **The owner reviews a scene or requests look changes: proposals first, no video.** (a) Render baseline cue frames with `video-frame`. (b) Copy the project to scratchpad and render 2–3 `timeline.json` variants with `video-frame <copy> --at ...` (keep the real project untouched). (c) Combine baseline and options into labelled side-by-side comparison PNGs and wait for the owner's Tier C choice. (d) Only then update `timeline.json`, run `video-build --lint-only`, render **changed scenes only** (`video-scene <project> SC-n`), and send those clips; build the full cut (`video-make`) only after approval. Fix any vidkit gap via `develop-vidkit` with tests.
8. **Learn the kit by running it.** The sample project `tools/vidkit/examples/sample-video/` builds in about 20 seconds (`TUTORIAL.md`); try a change there before a real video.

### Presentation integration plates (`VK-172..174`)

For AMN-15 presentation plates, run `python -m vidkit.project.impl.video_presentation_cli <input.json> --assets-root <Channel> --out-dir <output>` from `tools/vidkit` using canonical art bindings, strict production mode, measured audio cues, and `visual-references` (`USAGE.md`; `--debug-fallback` is for fixtures only). Inspect changed plates, audio previews, and all 6 PDF pages. Human phone/Studio acceptance stays open.

## 3. Verification
- A video is "built" only when `video-make` ended with exit 0 and the manifest exists; "checked" only when the review rows were read and the sheets looked at (invariant 4).
- Every claim about the cut cites the table of the run (loudness, length, rows) or a frame looked at; an estimate is labelled as one (invariant 1).
- A command that fails is reported with its message; a missing input is named and handed to the owner, never filled in (invariants 8 and 12).
- **Look before you hand over.** Run `python3 -m vidkit video-sound <project>` and check `voice_over_music_db` against `SOUND-UNDER` & `SOUND-QUIET` (BGM must stay audible above phone noise); it never replaces `VO-1` (`references/inspection.md`). Passing rows prove numbers, not looks. Since `--quality preview` is `480p @ 10 fps` and hides tiny overlays or text drift, inspect `1080p` `video-frame` renders (`t_start/t_mid/t_end` of animated shots + `--info`) to verify `0 px` text shift on moving beds and `0` literal `"none"` source lines, confirm all cleared `VF-*` clips (`BP-08`) and `BP-06` maps are applied with varied camera moves and transitions (`wipe`/`soft-open`/`cut`/`crossfade`), and compare with the niche spec (`Channel/README.md`, `visual-references/README.md`, `Best-Practice-Visuals/README.md`), reference images, and the last accepted cut. Fix or report every difference.
- **Scene design guidance.** Before writing a clip's layers in `timeline.json` and when you propose frames to the owner, read [references/scene-design.md](references/scene-design.md): how to think about a scene, the usual scene types (opening, a named person, a place that still exists, text on the object, a journey, scale, an action with no picture, a long hold, the closing question) and why. It is guidance, not a rule list; deviate with a reason the owner can read (D-123, draft until the owner approves).
- **No build before the choice.** A change the owner asked for in a review is not built into a video until the owner has chosen from the proposal images (step 7); after the choice only the changed scenes are rendered (`video-scene`) and the whole video waits for the owner's word, because a rebuild takes minutes of the machine for nothing if the look is wrong.
- **Approved means switched on.** For each decision that approves something visible (e.g. word highlight, D-082), find its switch in `pack.json` or `timeline.json` and see the result in a frame; a feature that exists in the kit but is off in the video is not done.
- Windows and CI are not verified by a Linux run: say so.

## 4. Reporting & Handoff
- Lead with the conclusion: built or blocked, on what, and what the owner does next (invariant 10).
- Name the project (`VP-nnn`), the commands run and their exit codes; list `REVIEW` rows and the sheets for the owner.
- Update the video's `Results.md` and the project `README.md`; changes to the kit itself go to `develop-vidkit`.

## Container, subtitles and voice verification

Follow [WORKFLOW08 delivery policy](../../../Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md#delivery-container-and-subtitle-policy) (D-185). Verify the muxed output and subtitle display; never infer spoken-word correctness from SRT or sheets; record the audio-to-script review separately. Never rename an MP4 to claim compliance (legacy support: TASK-020).

## AI-first authoring & numerical inspection (`D-196`, `D-197`)
- Prefer the named per-layer keys (`enter`, `exit`, `emphasis`, `keys` with named `ease`, `mask`, `blend`, `parent`, `depth`) over raw coordinates. `shots`, `pack` and `registry` belong to the removed `scenes.json` path and are not read from `timeline.json` (`docs/modules/timeline.md` §4.8). Compositing and motion options (VK-128..140) are in `tools/vidkit/docs/USAGE.md`.
- From `timeline.json` (`inputs.timeline` + `inputs.register`, D-211): `video-timeline <project> [--json]` first (seconds, `TL-nn`, nothing drawn), then `video-make`; voice and captions come from the clips (`VK-167..169`, `docs/modules/timeline.md`).
- Inspect motion numerically with `video-motion <project> --json` (`VK-125`) and the layers on a frame with `video-frame --info --no-image --json`.

## 5. What the kit can do
When asked "can vidkit do X?", or before choosing a layer, a key or a command, read [references/capabilities.md](references/capabilities.md): every command by step, every layer name with its `FX-nn` code, the keys all layers accept, the lint and review codes, and what the kit does not do. Do not invent a key: an unknown key is an error.
