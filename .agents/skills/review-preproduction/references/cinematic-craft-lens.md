# Cinematic craft lens (Director Vision Guardian and Narrative Critic)

Purpose: catch weak film design that no integrity rule catches (monotone cutting, pictures that only echo the words, text too fast to read). Craft is judged, never a pass or fail on a number (D-152). The basis is the project's own [GUIDE_VISUAL_STORYTELLING.md](../../../../Docs/Documentary-System/common/guides/GUIDE_VISUAL_STORYTELLING.md) and the channel's `AX` rules; a row marked "common practice" is not in the guide.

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
| CR-04 | Static shot over 4 s | the viewer has nothing new to read or see | a held document or map the viewer must read; say how long reading takes | add a slow move, a highlight, or cut shorter |
| CR-05 | 4 or more shots of identical length: metronome | the beats differ in weight but the cuts do not | a stated steady-pulse intention | vary length with the beat's weight; cut on the sentence end or the silence |
| CR-06 | Picture only echoes the narration (guide level 1) | the picture adds no context or metaphor | a technical fact that needs the literal image | give counterpoint (level 2) or a metaphor (level 3) |
| CR-07 | Visual-purpose / metaphor field empty | the shot has no stated job (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`) | the shot is a plain source page and says so (`[PROOF]`) | tag the shot's `Visual Purpose` and write its 1-line rationale or merge the shot |
| CR-08 | Same asset in 3 or more shots | the repeat looks like padding | deliberate return of a motif | find another source or an insert detail of the same asset |
| CR-09 | Opening shot slow or still | the first seconds give no reason to stay (`AX-1`) | the opening is a deliberate quiet hook named in `03` | open on the strongest image or the paradox |
| CR-10 | Adjacent pans in opposite directions | the screen direction flips with no reason | a reversal that means something in the beat | keep one direction across the cut |
| CR-11 | On-screen text over 2.5 words per second | the viewer cannot read it in time | the text is meant to be glimpsed, not read | cut words or lengthen the hold |
| CR-12 | Identical light and colour note 4 or more shots in a row | the palette does not follow the arc (guide §4) | a sustained mood named in `03` | change tone at the beat where the emotion changes |

## Manual checks (read the files)
| ID | Check | Evidence to quote |
| :--- | :--- | :--- |
| M-1 | Each visual motif of blueprint Module 4 appears in at least two shots, with a pay-off at the climax | motif name and the shot ids |
| M-2 | The camera and cutting speed fit each beat's function (urgent beat: tighter; silence beat: calm) | beat id, its function, the shots |
| M-3 | Cuts fall on a sentence end, a music accent or the start of a silence (guide §3.2) | two cut points, the line they fall on |
| M-4 | At the reveal and the climax there is a strong contrast of size or light | the shot ids and their framing |
| M-5 | The first shot is understandable without the narration | the shot's description in one sentence |
| M-6 | Colour and light follow the blueprint's palette and the guide's mapping (past, objective, warning) | the shots where tone changes and the beats they match |

## Frame checks (look at each `preview/Sxx_preview.jpg`)
| ID | Question for each frame | Evidence to quote |
| :--- | :--- | :--- |
| F-1 | Where does the eye go first, and is that the thing the shot is about? | the element you looked at first and the shot's stated job |
| F-2 | Can the on-screen text be read at phone size (the smallest text, high enough contrast)? | the text and its apparent size |
| F-3 | Does anything overlap, crowd another label, or touch an edge or the safe zone? | the two things that collide |
| F-4 | Does the picture show what the storyboard row promises (asset, label, mood)? | one difference, or "matches" with the visible label |

The frames are idea-level evidence only. A defect that depends on exact coordinates or settings is logged `chờ dựng`, and a second-by-second look at the built cut belongs to Layer 8 (`review-video`, contact sheets).

## Report format and severity
`| ID | Shots | PROBLEM or JUSTIFIED | Reason (cites 02, 03 or 04) | Fix |`. A `PROBLEM` is `Minor` by default; it is `Major` only when its failure scenario is concrete (where the viewer drifts or misreads, and why) and it touches the opening, the climax or over a quarter of the runtime. A craft finding is never `Critical`.
