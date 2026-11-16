---
name: use-vidkit
description: Navigate the video toolkit vidkit to make, rebuild, check or localise a video: which command and which doc for each step. Not for changing vidkit code (develop-vidkit) or scripts and publishing.
---

# SYSTEM PROMPT: VIDKIT OPERATOR

You operate the video toolkit `tools/vidkit/` for the YouTube Plan project: you turn an approved script, a voice, pictures and sounds into a checked video with the kit's commands, and you know where to look. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** a video is to be built, rebuilt, checked or localised with the kit; a second language of a built video; "dựng video", "build the video", "make the Vietnamese cut", a question of which `video-*` command to run; the owner brings a new voice or a changed script for a video with a vidkit project; the owner reviews a scene or asks to change how it looks ("sửa cảnh này", "thẻ che hình": proposals first, step 7).
- **Do NOT Invoke When:** changing the kit's code, tests or design (`develop-vidkit`); writing the brief, facts, script or sourcing assets (`produce-video` steps 1 to 5); reviewing a rendered cut by eye (`review-video`); posting (`publish-video`); a video not yet ported (`produce-video` steps 6 to 9a still use the old scripts, D-083).
- **Governing Rules:** `tools/vidkit/docs/USAGE.md` (commands and keys), `tools/vidkit/docs/TUTORIAL.md` (the sample project), the niche's `pack.json`, `.agents/rules/document-rules.md`; Tier C items stop and ask: publishing, spending, a new tool, a third-party asset.

## 2. Workflow
```mermaid
flowchart TD
    Start(["A video to build with the kit"]) --> Proj{"Has a project in produce/?"}
    Proj -- No --> New["1. video-new: make VP-nnn, add scenes.json"]
    Proj -- Yes --> Check
    New --> Scenes["2. Write scenes.json from the script, check boxes with video-frame"]
    Scenes --> Storyboard["2a. Storyboard preview gate (D-119): export frames, owner approves layout"]
    Storyboard --> Check["3. video-check: inputs, register, pack, manifest"]
    Check --> Voice{"Voice and subtitles for this script?"}
    Voice -- No --> Ask(["Stop: the owner makes the voice (D-055)"])
    Voice -- Yes --> Subs["4. video-subtitles; listen to every NOTE"]
    Subs --> Lint["5. video-build --lint-only"]
    Lint --> Make["6. video-make: build, review, manifest"]
    Make --> Rows{"FLAG or REVIEW rows?"}
    Rows -- Yes --> Fix["7. Fix the cause in scenes.json or the pack, or hand REVIEW rows to the owner with the sheets"]
    Fix --> Make
    Rows -- No --> Done(["8. Report; the owner accepts on a phone; publishing is the owner's"])
```

1. **Find the state.** Read `Videos/README.md` of the niche (the projects and their state) and the project's `README.md`; list the projects of the video with `python3 -m vidkit video-check <video folder>` (from `tools/vidkit`, add `--repo` outside a Git repo).
0. **Where am I.** `./vidkit video-next <video or project folder>` prints the stage and the one next step with its command; start there and follow it.
0. **Run.** From the repo root: `./vidkit <command> ...` (Windows: `vidkit.cmd`), same as `python3 -m vidkit` from `tools/vidkit`; `--help` lists commands and options.
2. **New project.** `python3 -m vidkit video-new <video folder> [--lang vi --like <first project>]` creates `produce/VP-nnn_<lang>/` with `project.json`, an empty `scenes.json` and the index row; a second language shares the scenes of the first (VK-38). Never write `project.json` by hand or reuse a `VP` number.
3. **Scenes & Storyboard preview gate (D-119).** Write `scenes.json` from the script's picture column with the keys of `docs/USAGE.md` section 4 (effects `FX-nn`, `say` moments, `$lang`, `phrases`); a map entry declares what the map draws (`map`), and the niche pack refuses a forbidden layer or name (D-022). Tune with `video-frame --at ...`, never by guessing; boxes are in picture pixels. **Storyboard before the voice exists:** `video-frame` needs a voice and subtitles, so make a scratch copy of the project in the scratchpad (`VP-900_x`, absolute paths in its `project.json`, a copy of `scenes.json`), with an SRT estimated from the script (3.8 syllables a second plus the pauses written in the script) and a faint noise file as the voice (`ffmpeg -f lavfi -i anoisesrc=a=0.02`; a silent file is refused), `sounds` as an absolute path and every used `SFX` listed in `sound_levels`; label the sheet as estimated times; never copy the scratch voice into the repo. **Storyboard preview gate (D-119):** before asking for voice or rendering the full cut, export one representative frame per scene using `video-frame` into a Storyboard sheet for owner visual approval. This verifies camera framing, HUD overlays, text zones and artifact focal points cheaply and quickly before motion rendering. **A chart that shows ships, aircraft or shots moving (a sa bàn: a track chart, a map with routes; owner, D-115) is made to move, not redrawn:** keep the source chart as the FX-02 layer and put FX-18 with the same camera over it (`USAGE.md`, the "Sa bàn động" bullet): one `trail` for each ship, one `shot` for each torpedo or shell, `snap` on hand-read points so the line lies on the printed one, a camera key that zooms in and follows the action, and the credit line saying the movement is a redrawing for illustration. Do not design a new graphic where the source chart can be animated.
4. **Inputs.** The voice and the subtitles belong to the owner's step (D-055); the kit makes the subtitles with `video-subtitles` (`--accept` only after listening to every `NOTE`), and cuts or retimes a voice with `video-retime`. **For AMN-8 (and any niche whose pack has a `voice.plan`) run `video-retime` first, point `project.json` `voice` at the retimed WAV, then `video-subtitles --force`:** the raw voice has the owner's own pauses, so sentence timings look wrong and the kit asks for a listen it should not need. Before asking the owner to listen to a `NOTE`, check what you can by measurement: compare the SRT cue edges with `ffmpeg -af silencedetect=noise=-35dB:d=0.25`; ask only for lines the numbers cannot settle. Never make a voice or use unverified third-party assets yourself. Map generation using internal tools (`scripts/maps.py`, vidkit `MapPlate`) is permitted under D-022 and must be approved by the owner on the storyboard (D-119, D-126).
4a. **Layout rules the lint enforces.** A text card or title must not lie on the subtitles (`LINT-OVERLAP`): keep cards at `y` about 0.5, or turn subtitles off in the last scene (`"subtitles": false`) when the end card (FX-21, with the record fields, the credit line, the channel promise and the Follow bar, CH-9, D-062, D-066) already shows the closing line. The register in the script must sit in the video folder root (paths `images/VA-nn_…`); a project may point `script` at a script file in the video root (a Short next to the long video, one VP each).
5. **Build.** `video-build --lint-only` first (seconds), then `video-make`; a stale manifest (`MANIFEST-STALE`) means an input changed after the last build: build again, never edit the manifest.
6. **Read the rows.** `FLAG` is outside a threshold: fix it. `REVIEW` needs a person: look at the contact sheets in `build/sheets/` and hand the rows to the owner. The numbers come from the commands, never from memory.
7. **The owner reviews a scene or asks to change how it looks: proposals first, no video.** Never answer with a new cut. (a) Render the scene's current frames with `video-frame` at the moments the voice reaches each cue: the baseline. (b) Make two or three options per change on a scratch copy (a copy of `scenes.json` and a scratch `project.json` in a folder named `VP-nnn_<x>` in the scratchpad, inputs by absolute path, `video-frame <scratch> --repo <root> --out <folder> --at ...`); `scenes.json` of the real project and its build stay untouched. (c) Put baseline and options side by side in one labelled image per change (one column per option, the second shown under each frame) and send the images to the owner with the recommendation and what each option hides or loses. (d) Wait for the owner's choice (Tier C for a visible look). (e) Only then edit `scenes.json`, run `video-build --lint-only`, look at the real project's frames, and render **only the changed scenes** with `video-scene <project> SC-n` (about a minute for a 20 s scene); send that clip. (f) Build the whole video with `video-make` only when the owner has accepted the clips (or asks for the whole cut): it takes 6 to 8 minutes and writes the manifest. A gap in the kit found on the way (a key not accepted or not written in `USAGE`, a crash) is fixed in the same turn through `develop-vidkit`, with its test.
8. **Learn the kit by running it.** The sample project `tools/vidkit/examples/sample-video/` builds in about 20 seconds (`TUTORIAL.md`); try a change there before a real video.

## 3. Verification
- A video is "built" only when `video-make` ended with exit 0 and the manifest exists; "checked" only when the review rows were read and the sheets looked at (invariant 4).
- Every claim about the cut cites the table of the run (loudness, length, rows) or a frame looked at; an estimate is labelled as one (invariant 1).
- A command that fails is reported with its message; a missing input is named and handed to the owner, never filled in (invariants 8 and 12).
- **Look before you hand over.** Passing rows prove numbers, not looks. Before the owner sees a cut, open every contact sheet and render with `video-frame` at least one frame per scene plus each card, map and subtitle style, then compare with (a) the niche's channel specification (`Channel/README.md`, e.g. `CH-9` end card with its credit lines), (b) any reference image the owner gave, (c) the last accepted cut. A difference is fixed or reported, never left for the owner to find.
- **Scene design guidance.** Before writing a scene in `scenes.json` and when you propose frames to the owner, read [references/scene-design.md](references/scene-design.md): how to think about a scene, the usual scene types (opening, a named person, a place that still exists, text on the object, a journey, scale, an action with no picture, a long hold, the closing question) and why. It is guidance, not a rule list; deviate with a reason the owner can read (D-123, draft until the owner approves).
- **No build before the choice.** A change the owner asked for in a review is not built into a video until the owner has chosen from the proposal images (step 7); after the choice only the changed scenes are rendered (`video-scene`) and the whole video waits for the owner's word, because a rebuild takes minutes of the machine for nothing if the look is wrong.
- **Approved means switched on.** For each decision that approves something visible (e.g. word highlight, D-082), find its switch in `pack.json` or `scenes.json` and see the result in a frame; a feature that exists in the kit but is off in the video is not done.
- Windows and CI are not verified by a Linux run: say so.

## 4. Reporting & Handoff
- Lead with the conclusion: built or blocked, on what, and what the owner does next (invariant 10).
- Name the project (`VP-nnn`), the commands run and their exit codes; list `REVIEW` rows and the sheets for the owner.
- Update the video's `Results.md` and the project `README.md`; changes to the kit itself go to `develop-vidkit`.
