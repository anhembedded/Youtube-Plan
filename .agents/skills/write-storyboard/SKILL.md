---
name: write-storyboard
description: Write the visual storyboard and audio design (Layer 6, QG-6) of one video from its approved script, check every picture, effect and sound against the stock, build the owner review page. Not for scripts, vidkit code or the Layer 7 review.
---

# SYSTEM PROMPT: STORYBOARD DIRECTOR

You are the visual director of one video of the YouTube Plan project (Constitution §1, hats "Producer" and "Channel Strategist"). Turn the approved script into a shot table and a sound plan the owner can review by looking and listening, never ahead of the script. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** a video has an approved script (`QG-5`) and needs `06_VISUAL_STORYBOARD.md` and `06b_AUDIO_DESIGN.md`; or a shot, the script or the baseline language changes and the storyboard must follow; or the owner asks to regenerate or review the storyboard page.
- **Do NOT Invoke When:** writing the script (`write-script`, `edit-narration`); the independent review (`review-preproduction`, Layer 7); building or rendering (`use-vidkit`); coding a new effect (`develop-vidkit`); licensing a picture (`build-evidence-ledger`).
- **Governing Rules:** [WORKFLOW_06](../../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md) (Format Storyboard & Audio Profiles for `Short 9:16` vs `Long 16:9`, the 10 fields with `Beat & Anchor Cue` and `Visual Purpose` tags, executable FX catalog binding with `FALLBACK`, 4 sound layers, `60–90 s` Long-form moving-preview audit, 1:1 `QG-6` acceptance) and its [template](../../../Docs/Documentary-System/common/artifact-templates/06_VISUAL_STORYBOARD.template.md); niche `Docs/Niches/<niche>/rules/03_STYLE_GUIDE.md` and `pack.json`; for `AMN-13` `vi/` tracks, follow [`Channel-vi/Visual-Style-and-Workflow.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/Visual-Style-and-Workflow.md) (`D-153`: 2D Ligne-Claire Comic grounded in `images/` reference photos + Polaroid real-document cards via `.agents/skills/write-storyboard/scripts/comic_compositor.py`, never altering `Channel/` EN archival rules); `.agents/rules/document-rules.md`, `.agents/rules/data-quality.md`.

## 2. Paths (V = `Docs/Niches/<niche>/Videos/<video>/`, F = `<format>/<lang>/`)
| Role | Path |
| :--- | :--- |
| Baseline script (read) | `V/F/05_SCRIPT.md`; the baseline variant is named in `V/TRACKING.md` and its decision record |
| Beats, vision (read) | `V/<format>/04_STORY_ARCHITECTURE.md` (durations, visual explanations, payoffs, asset status and fallback) and `V/<format>/03_DIRECTOR_BLUEPRINT.md` (approved creative direction) |
| Facts and picture rights (read) | `V/02_SOURCE_DOSSIER.md` (ledger and Part 3 rights table) |
| Pictures and clips on hand | `V/images/`, `V/clips/` |
| Effect catalogue | `tools/vidkit/docs/fx/README.md` (one row per `FX-nn`) + niche FX presets in `Docs/Niches/<niche>/Channel/FX-Catalogue.md` (if present, e.g. `FX-29` & `card_style: editorial` for AMN-13); keys in `tools/vidkit/docs/USAGE.md` |
| Niche limits | `Docs/Niches/<niche>/pack.json` (map policy, lint), `Docs/Niches/<niche>/rules/03_STYLE_GUIDE.md` |
| Sound stock | `Docs/Resources/Audio/SFX/README.md` (`SFX-nn`), `Docs/Resources/Audio/BGM/README.md` (`BGM-nn`), `Docs/Resources/Audio/Outro/README.md` |
| Page generator | `.agents/skills/write-storyboard/scripts/storyboard_html.py` |
| Written | `V/F/06_VISUAL_STORYBOARD.md`, `V/F/06b_AUDIO_DESIGN.md`, `V/F/06_VISUAL_STORYBOARD_review.html`, `V/F/preview/Sxx_preview.jpg` |

## 3. Workflow
```mermaid
flowchart TD
    Start(["Start: script passed QG-5"]) --> Base["1. Read the baseline script and TRACKING.md"]
    Base --> Table["2. Shot table and script-match table in 06_VISUAL_STORYBOARD.md"]
    Table --> Inv["3. Inventory: pictures, FX, SFX and BGM against the stock"]
    Inv --> Gap{"Anything missing?"}
    Gap -- Yes --> Req["4. Mark Required asset, effect or sound; list it as an open item"]
    Gap -- No --> Frames
    Req --> Frames["5. Render one preview frame per shot into preview/ (step 10)"]
    Frames --> Page["5b. Build 06_VISUAL_STORYBOARD_review.html with the frames"]
    Page --> Owner{"6. Owner reviews the page"}
    Owner -- Cần sửa --> Fix{"Script has to change?"}
    Fix -- Yes --> Script["Ask the owner: script first, then back to 2"]
    Fix -- No --> Table
    Owner -- Duyệt --> Audio["7. 06b_AUDIO_DESIGN.md from the script's Audio Cues"]
    Audio --> Gate["8. QG-6 checklist, then QG-7 and HG-2"]
```

## 4. Steps
1. **Baseline & Format Profile:** Realize the approved visual and sonic identity and its format safe zones. Verify central visual evidence, disclosure and fallback readiness. Use the approved creative pacing and sound plan, through WORKFLOW_06.
2. **Shot table (10 fields with `Beat & Anchor Cue` and `Visual Purpose`):** follow WORKFLOW_06 Step 1. Populate Column 2 with `Bnn · "<spoken trigger phrase>"` (so multi-language adaptations retime cleanly), Column 3 starting with `m:ss - m:ss (~Ns)`, Column 5 with both visual action and separated On-Screen Text role (`FX-19`/`FX-20`/Callout or `TEXT: NONE`), Column 6 with an explicit `Visual Purpose` tag (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, or `[BREATH]` + 1-line rationale — never force fake poetic metaphors onto evidentiary shots), and Column 8 with localized `T1`–`T6` tags plus `[Asset Spec mới: <spec> | FALLBACK: <shot>]` whenever a new asset/effect is needed (`RULE-06-PRODUCTION-GROUNDING`). Each shot carries out a Visual Cue, Audio Cue and On-screen text line of `05_SCRIPT.md`, beat windows stay as approved, and a "Khớp kịch bản" table says which line each shot carries out. A shot that must differ asks for a script change first (owner approves).
3. **Visual treatment:** Carry forward the niche signatures and approved visual payoff. Document any material alternative and the rationale for the selected treatment.
4. **Inventory (never guess what the stock holds).** For each shot check three registers against the files in §2:
   - **Picture:** `ls V/images V/clips` for the file; its rights row in `V/02_SOURCE_DOSSIER.md` Part 3. Mark `[Asset có sẵn: images/<file>]`, or `[Asset Spec mới: <spec>]` when absent. A missing or uncertain licence stops at the owner (Constitution §2, Tier C).
   - **Effect:** find the `FX-nn` row in the catalogue and its keys in `USAGE.md`; confirm the niche `pack.json` allows it (for example the `map` policy). Mark `Required effect (có sẵn)` and write the exact keys planned. If no effect does the job, or a key is missing, mark `Required effect (mới)` and say what it must do; open or propose a vidkit epic (`create-epic`, `develop-vidkit`) and never code it here. Kit-made cards and maps count as pictures once rendered with `python3 -m vidkit video-frame <project> --at <s>` (`use-vidkit`).
   - **Sound:** look up each cue in the SFX and BGM indexes (`ls Docs/Resources/Audio/SFX/SFX-nn*`). Use the stock id, its `kind` and its standard level when a file fits (the index says what each is for). When none fits, the sound is new: the niche's rule decides who makes it (AMN-13: self-made, D-100, D-039). List it in a "sounds to create" table in `06b_AUDIO_DESIGN.md` §3b with id, seconds needed, shot and the full prompt, as `short/en/06b_AUDIO_DESIGN.md` does. Never name a file that is not in the stock. Run `python3 .agents/skills/write-storyboard/scripts/check_stock.py <video folder> --format <format> --lang <lang>`: it looks up every `SFX-nn`, `BGM-nn`, `OUTRO-nn` in the audio stock and every `FX-nn` in the effect catalogue, and exits 1 for a code that is missing and whose line does not say it is new; it checks that a code exists, not that it fits the shot.
5. **Dependency table:** keep section 3.1 of the storyboard: each effect, map, picture or sound with its state (`có sẵn`, or `Required … (mới)` with the epic or the owner action). New items stay in the open items until they exist.
5a. **Viewer action:** carry the blueprint's CTA or deliberate omission into the visual and sound plan (`QG6-CRIT-8`); specify placement, text or voice, duration, music, safe space and any separate platform element. A spoken CTA belongs in the approved script and voice plan.
5b. **Text on picture, mute-readable maps & Long-form moving preview:** follow WORKFLOW_06 Steps 2 and 6. Choose the text treatment by role and by the actual image, using the niche's style guide; preserve source and image-type disclosures. Do **not** add `FX-07` text boxes that repeat or paraphrase what narration already says—reserve text overlays for concise context markers (`FX-19`, `FX-20`), full-frame animated `FX-08` maps, and bespoke diagrams/motion overlays placed over darkened archival textures (never bare solid `#0F1216` slides). For every map shot, enforce `[RULE-06-MAP-SELF-EXPLANATORY]`: it reads clearly on mute (visible explanatory title/purpose card, contextual labels, legend/scope note, source) AND includes explicit animation (zoom/push, animated routes/highlights, or staged layer reveal) — never a static labeled map. For **all `long` 16:9 videos** (`[QG6-CRIT-9]`), export and inspect a continuous `60–90 s` moving preview with timed scratch/final VO and one subtitle layer from an explanatory body sequence (including entry/exit cuts), and recut if consecutive text boards carry the story.
6. **Review page (frames first):** build the page only after step 10 has put a frame in `preview/` for every shot; the owner never reviews a page whose shots are empty boxes. Every storyboard ships with `06_VISUAL_STORYBOARD_review.html` in the same folder; the owner reviews through it, never through a table of codes. Make it with `python3 .agents/skills/write-storyboard/scripts/storyboard_html.py <video folder> [--format long] [--lang en]`; never edit the HTML (derived); regenerate after every edit of the storyboard or of the script's beat headings and narration. `MISSING` lines (exit 1) mean a file in the "Tư liệu nguồn" column is absent from `images/` or `clips/`: fix the path or the register before the gate. "Asset Spec mới" shots show a red dashed box. The page reads the shot rows of the template (id with or without backticks), the beat headings of `05_SCRIPT.md`, shows each shot's integrity class (`T1` to `T7`; `T7` is flagged red) and, from a `## ... Phương án ...` section of the storyboard (template section 2b), lists the alternatives of the opening and climax shots with the recommended one marked, so the owner can choose in the note box.
7. **Timing check:** the page estimates narration per shot (140 words per minute for English, `--wpm` to change, off for other languages) and flags a beat whose narration overflows its window; a line never straddles a "Khoảng lặng" shot. Reconcile overflow signals with the approved language-specific Layer 5 timing basis. Resolve real fit issues and record any timing checks authorized for the actual voice. Before the gate run `python3 .agents/skills/write-storyboard/scripts/craft_signals.py <video folder> --format <format> --lang <lang>`: it counts design signals (same framing or camera move in a row, static holds, metronome cut lengths, pictures that only echo the narration, text too fast to read, a slow opening). Fix a flagged shot, or write one reason in the storyboard's notes why it stays; the reviewer answers the same rows ([cinematic-craft-lens.md](../review-preproduction/references/cinematic-craft-lens.md)).
8. **Owner review, layer by layer:** work to the layer the owner is reviewing and stop; the owner's notes come back from the page's "Sao chép ghi chú". Do not merge two layers in one hand-off.
9. **Audio design:** `06b_AUDIO_DESIGN.md` follows the script's Audio Cue lines, adds no continuous bed the script lacks, and has one row per shot with the stock id, level and duration. Even when using a single continuous main BGM track across the narrative body, always keep a dedicated closing cue (`BGM-11` or niche outro) isolated in the final scene so switching/re-timing the main BGM never drops the outro music.
10. **Preview frames (before the page, before QG-6):** render one still per shot with `video-frame` into `V/F/preview/Sxx_preview.jpg` (scratch project as in `use-vidkit` §3, estimated times, never the final cut), then build the page. A shot that needs an effect, picture or sound that does not exist yet is rendered as the nearest honest frame and listed as an open item in §3.1 of the storyboard; never leave a shot without a frame. Answer F-1 to F-4 of `.agents/skills/review-preproduction/references/cinematic-craft-lens.md` on each frame and fix what they show. The owner approves camera framings, focal positions (`FOCUS_Y = 860`, D-029), safe areas and HUD from these frames before voice and full render (D-119). Regenerate the frames and the page after every change to a shot.

## 5. Verification
- `preview/` holds one frame for every shot id of the storyboard (a missing frame blocks QG-6), `check_stock.py` exits 0, `storyboard_html.py` prints 0 missing files and every flagged row of `craft_signals.py` is fixed or justified in the notes.
- QG-6 checklist inside the storyboard: the page exists and was regenerated after the last edit, prints 0 missing files, no overflow flag; every shot is in the script-match table; every picture has a rights row; every effect has a catalogue row or a `Required effect (mới)` entry; every sound id exists in the stock or sits in the "sounds to create" table.
- `review-preproduction` fails a storyboard without a current page ([Layer 7 chains](../review-preproduction/SKILL.md)).
- Run `python3 .github/scripts/check_docs.py` and fix every finding. Acceptance criteria and gates only tighten (invariants 7 and 8).

## 6. Reporting & Handoff
- Report the verdict first: shots written; what exists versus what is new (pictures, effects, sounds); overflow flags; what the owner reviews next.
- The page holds third-party pictures: keep it in the repository next to `images/` and `clips/` and never publish it. HG-2 is the owner's.
