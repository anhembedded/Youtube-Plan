# Cinematic craft lens (Director Vision Guardian and Narrative Critic)

Purpose: catch weak film design that no integrity rule catches (monotone cutting, whether pictures clarify the words, text too fast to read). Craft is judged, never a pass or fail on a number (D-152). The basis is the project's own [GUIDE_VISUAL_STORYTELLING.md](../../../../Docs/Documentary-System/common/guides/GUIDE_VISUAL_STORYTELLING.md) and the channel's `AX` rules; a row marked "common practice" is not in the guide.

## How an agent runs it
1. Run `python3 .agents/skills/write-storyboard/scripts/craft_signals.py <video folder> --format <f> --lang <l>`. It prints the 12 signals below with the shots that trigger each.
2. Answer **every** flagged row (`TO ANSWER`) with `PROBLEM` or `JUSTIFIED`, one reason, and for a problem one fix. An unanswered flagged row is a reviewer error.
3. `JUSTIFIED` must cite a cause that exists in the package: a beat's psychological function in `04`, a blueprint module in `03`, or a source limit in `02`. "Artistic choice" alone is not accepted.
4. Then do the manual checks M-1 to M-6 (not countable). Put all answers in the report section of the role Director Vision Guardian.

## Signals counted by the script
| ID | What the pattern may mean | `PROBLEM` when | `JUSTIFIED` when | Fix direction |
| :--- | :--- | :--- | :--- | :--- |
| CR-01 | Same framing class 3 or more shots in a row: flat rhythm | no beat function explains the repeat | a deliberate build (for example a slow approach) named in `04` or `03` | alternate with a contrasting size (wide to macro) at the next cut |
| CR-02 | Over half the shots are mid shots: nothing stands out | the mid shots carry no key detail | a dialogue or document sequence that needs them | give the key moments a macro or a wide |
| CR-03 | Same camera move 3 or more shots in a row | the move does not serve each shot's meaning | a moving "search" motif named in the blueprint | change the move to match each shot's job (push to enter, pull to reveal) |
| CR-04 | Static shot over 4 s | the hold offers too little time or too little to observe for its stated purpose | a purposeful pause, document, object, diagram or map | change the hold, composition or timing to serve the shot |
| CR-05 | 4 or more shots of identical length: metronome | the beats differ in weight but the cuts do not | a stated steady-pulse intention | vary length with the beat's weight; cut on the sentence end or the silence |
| CR-06 | Picture closely matches the words | a weak duplicate obscures context or wastes screen time | direct confirmation improves trust, comprehension or orientation | clarify the shot's visual job |
| CR-07 | Visual Purpose rationale missing | no function is stated | the shot's function is documented and the row needs syncing | record one line and the existing tag |
| CR-08 | Same asset in 3 or more shots | the repeat looks like padding | deliberate return of a motif | find another source or an insert detail of the same asset |
| CR-09 | Opening shot slow or still | the first seconds give no reason to stay (`AX-1`) | the opening is a deliberate quiet hook named in `03` | open on the strongest image or the paradox |
| CR-10 | Adjacent pans in opposite directions | the screen direction flips with no reason | a reversal that means something in the beat | keep one direction across the cut |
| CR-11 | Reading load or consecutive text cards | text is hard to read or the run obscures the evidence or sequence | adequate reading time and clear roles for each card | simplify, hold, change placement or re-stage as needed |
| CR-12 | Identical light and colour note 4 or more shots in a row | the palette does not follow the arc (guide §4) | a sustained mood named in `03` | change tone at the beat where the emotion changes |
| CR-13 | Single camera-move family > 45% of moving shots | monotonous motion (e.g. zoom-in slideshow) not motivated by beats | a deliberate signature progression named in `03`/`04` | alternate `PAN_LR`, `PAN_RL`, `TILT_UP`, `TILT_DN`, `ZOOM_OUT`, `SLOW_OUT`, `SLOW_IN`, `ZOOM_IN`, `STILLNESS` |
| CR-14 | Unused `VF-*` archival video clip(s) on disk | idle `VF-*` footage left in `clips/` while static stills/black slides carry eligible action or bed shots | unusable framing, wrong era/subject, or wrong aspect confirmed in `02` | swap eligible stills/backdrops to `VF-*` footage or darkened `VIDEO CONTEXT` beds |
| CR-15 | Same canonical `VA`/`VF` asset held consecutively (`> 7 s` Short / `> 16 s` Long) | same source photo wrapped under different `PL-*` crops or consecutive shots stalls visual progression (`>= 15%` of Short) | deliberate multi-stage progressive diagram/reveal on a single reference plate named in `03`/`04` | swap 1–2 shots to distinct cleared PD/CC archival scenes (`BP-08`) |
| CR-16 | Short `9:16` single photo/static shot `> 6.5 s` | viewer stares at a single photo too long inside a `< 60 s` Short (`03_STYLE_GUIDE.md` `3–5 s` cadence) | progressive animation or real footage motion (`VF-*`) with clear beat shift | cut to a second angle/photo or replace with `VF-*` clip |

## Manual checks (read the files)
| ID | Check | Evidence to quote |
| :--- | :--- | :--- |
| M-1 | Follow approved motifs through the sequence and check any return in meaning | motif, function and shot IDs where applicable |
| M-2 | Camera, composition and cutting support each beat's function, including still observation | beat, shot IDs and purpose |
| M-3 | Cuts and sound connect beats. Source labels preserve place and time across archival cuts. | sample cut points from static and moving evidence. State what was actually checked. |
| M-4 | Opening, central payoff and ending serve their approved purpose | shots, page and relevant available motion evidence |
| M-5 | The first shot is understandable without the narration | the shot's description in one sentence |
| M-6 | Palette and light follow the approved niche and material | examples from the sequence |

## Frame checks (look at each `preview/Sxx_preview.jpg`)
| ID | Question for each frame | Evidence to quote |
| :--- | :--- | :--- |
| F-1 | Where does the eye go first, and is that the thing the shot is about? | the element you looked at first and the shot's stated job |
| F-2 | Can the on-screen text be read at phone size (the smallest text, high enough contrast)? | the text and its apparent size |
| F-3 | Does anything overlap, crowd another label, or touch an edge or the safe zone? | the two things that collide |
| F-4 | Does the picture show what the storyboard row promises (asset, label, mood), use the niche's current visual standard (`BP-06` Natural Earth dark tactical map instead of legacy `FX-08`), and keep text/badges separated from zoomed media? | one difference, legacy map/baked text on animated plate, or "matches" with the visible label |

Frames show composition and legibility at the inspected size. Motion, synchronization and listening require appropriate playback evidence. A defect that depends on exact coordinates or settings is logged `chờ dựng`, and a second-by-second look at the built cut belongs to Layer 8 (`review-video`, contact sheets).

## Report format and severity
`| ID | Shots | PROBLEM or JUSTIFIED | Reason (cites 02, 03 or 04) | Fix |`. A `PROBLEM` is `Minor` by default; it is `Major` only when its failure scenario is concrete (where the viewer drifts or misreads, and why) and its impact on the viewer or approved direction is material. A craft finding is never `Critical`.
