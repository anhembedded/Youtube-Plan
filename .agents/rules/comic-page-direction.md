# Comic Page Direction — Direct the Scene, Do Not Illustrate the Dialogue

Apply this rule to sequences with an approved page-based motion-comic treatment. Follow the [Constitution](constitution.md), the active channel's editorial and evidence rules, and the art direction bound to the episode.

**Core principle (owner direction 2026-12-22):** the director does not draw what the dialogue says. Dialogue is one layer of information; the image must carry what the dialogue does not say, hides, or contradicts. A page that merely illustrates each line is a failed page, however beautiful.

## 1. Analyse the scene before any layout

Never start from panels, grids, or a master prompt. First answer, in writing, for the dialogue segment:

- **Dramatic question:** what is really at stake in this scene, beneath the spoken topic?
- **Want and concealment:** what does each character want, and what is each hiding, avoiding, or unable to say?
- **Knowledge shift:** what does the audience know or feel before the scene, and what must change by its end?
- **Emotional turn:** where exactly does the feeling turn, and on which word or silence?
- **Redundancy ban:** what the dialogue already states clearly, the image must not repeat. List those facts; they are forbidden as panel subjects unless the image reframes them.

If these five answers are vague, the scene is not ready to direct. Return to the script.

## 2. Choose the visual strategy

Decide how image and dialogue relate, per scene and per beat:

- **Supplement:** the image shows what words cannot — distance between bodies, an averted gaze, hands that stop working, a room that judges its occupants.
- **Counterpoint:** the image quietly contradicts the dialogue — polite words over a cruel composition, a festive room staged like a tribunal.
- **Withhold:** the decisive face, object, or fact is hidden until the exact cue that earns it. Hearing a name before seeing the person is direction; showing everything at once is illustration.

**Show, do not tell:** prefer action, evidence, and spatial relationships over depicting nouns from the dialogue. A needle freezing mid-stitch and scissors cutting thread instead of answering is a scene; two people sitting and sewing while dialogue mentions sewing is an illustration. Every panel must pass the mute test: with sound off, the panel sequence still changes what the viewer understands.

## 3. Decide pages and grids from the analysis

- **Page count** follows emotional turns and knowledge shifts, not scene count or line count. One scene may need several pages; a short scene may share the rhythm of its neighbours.
- **Grid count per page** follows dramatic jobs. Each grid has exactly one job: establish, turn, react, evidence, withhold, or hold in silence. A grid with no job, or a job already done by dialogue, is cut. Never allocate one grid per dialogue line.
- Panels are unequal. The emotional panel is largest; evidence and reaction panels are smaller and timed.
- Reading order is directed by eyelines, light direction, and diagonal composition. The next panel answers the previous one. Light stays continuous within a page; color temperature shifts gradually with emotion across scenes.
- Recurring props carry transitions and change meaning over time. Reveal a prop panel only at the cue that names or earns it.

## 4. Scene rhythm: establishing slide, then page

- Every scene change opens with a full-frame **establishing slide** (no people, or people very distant) held about 2–4 seconds with a slow pan or push-in. The place itself tells part of the story before anyone enters. Reuse an approved location reference when it fits.
- Standard beat: establishing slide → dominant panel → reaction panel → evidence panel → quiet hold → transition to the next establishing by prop, color, or eyeline match. Deviate when the analysis demands it; the beat serves the scene, not the reverse.
- **Reveal timing is direction.** Decide what the viewer sees before the line, what opens only after it, and what is held in silence after dialogue ends. Freeze-frame, negative space, foreground occlusion, cast shadows, and frame-in-frame are tools for withholding and emphasis, chosen from the analysis.

## 5. Director's review — blind spots

Review the page as a first-time viewer, muted first, then with dialogue:

| Blind spot | Test and revision |
| :--- | :--- |
| The pictures echo the words | Describe the change using panels alone. If a panel repeats what dialogue already says, cut it, merge it, or replace it with reaction, consequence, or contradiction. |
| The page has a look but no performance | Name whose intention drives each panel. If nobody wants or hides anything in the frame, restage; a camera push is not acting. |
| The reveal is early, late, or unearned | Freeze the frame just before and after each cue. Check that layout, caption, and peek do not spoil the answer, and that the reveal holds long enough to land. |
| Screen order changes the meaning | Trace the eye from the last panel of the previous page through the first of the next. Side-by-side reads as simultaneous; top-to-bottom as sequential. Fix eyelines, props, scale, and time cues when order implies the wrong relation. |
| Every page speaks at the same volume | Compare neighbouring pages for identical grids, reveals, and movement. Vary panel count, size hierarchy, and silence so emphasis remains possible. |
| Beauty without restraint | The heroine may be idealized per channel art direction, but composed dignity is the default: dry eyes, quiet gaze, sadness carried by silence and evidence. Tears are reserved for rare peaks. |
| The strongest idea breaks in production | Trace each key cue back to its master crop, version, reveal timing, and available Vidkit operation or fallback. Check risky overlaps and states before handing off; label storyboard reads separately from animatic checks. |

## 6. Assets and motion

- Give every scene an establishing slide plus one complete page master per directed page, in delivery aspect ratio. Supply a clean directing brief (panel map, static acting, safe crop, art direction, continuity) — plus one copy-paste prompt per image when the chosen image tool needs it. Keep masters clean: no text, letters, numbers, speech bubbles, UI, badges, tape, or watermarks. Frames, captions, and badges belong to the edit.
- Reserve the subtitle band in the master per the active format/niche subtitle rule (top vs. bottom, soft `.srt` vs. burned-in). Faces, hands, and key props stay out of it.
- Cut every panel from its approved master. Record master file/version, measured crop or polygon on the actual artwork, and derived filename. Planned geometry is provisional until measured on the returned master. If a crop blurs, spills, or exposes a reveal, revise the master and regenerate affected crops.
- For slanted or overlapping layouts, cut the visible silhouette with a polygon or alpha mask. Record stacking order, what each overlap covers, and which regions the master never shows. Verify the angled edge just before, during, and after the cue; the next panel must leak no pixels.
- Animate panels as a whole: reveal, cut, entry, expansion, crop, or hold. Artwork inside a panel stays static. Set cue, starting state, settled state, hold, and outgoing transition for every panel, grounded in [documented Vidkit operations](../../tools/vidkit/docs/modules/comic.md). For a capability gap, state the intended effect and a fallback that preserves the same story information.
- Inspect at output size: reading order, continuity, legibility, cue timing, and the start/middle/settled frames of risky moves.

See the [Pilot 01 layout and editing reference](../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#1-quy-ước-comic-first--chống-split-attention-bp-20-d-207).
