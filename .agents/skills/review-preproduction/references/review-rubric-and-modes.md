# Documentary Script Review — Diagnostic Questions, Rubric, Modes & Output Format

Reference companion to [`.agents/skills/review-preproduction/SKILL.md`](../SKILL.md). **Scope notice:** **`§2` (Two-Track Review, `16` Audience Experience Qs, `9` Chapter Audit Qs, `6` Toolkit Qs, `15` Review Passes, `7`-field Findings, `4` Verification States)** applies **globally across all niches**. Sections referencing `CH-6..CH-10`, `AX-1..AX-12`, `SFX-01..SFX-05` (`-15` to `-27 dB`), `D-054` (banning `"subscribe"`), and `D-064` apply **exclusively to `AMN-8_Museum-Object-Stories`** — never enforce them on `AMN-13`, `AMN-14`, `AMN-15`, or other niches. Data-quality levels (`L0`–`L3`) live in [`.agents/rules/data-quality.md`](../../../rules/data-quality.md).

---

## 1. Detailed Diagnostic Checks per Workflow Step

### Step 1 & 2 — Assignment & Promise Alignment
Write one sentence for each before touching any line of narration:
- **Subject:** What is the video about on the surface?
- **Central question:** What question makes the viewer want to continue?
- **Central insight:** What is the one idea the viewer should retain (`Pilot-Brief.md` `Insight` row)?
- **Viewer transformation:** After watching, what can the viewer understand, notice, or see differently that they probably could not before?
*If these four statements do not align, flag an upstream editorial mismatch before suggesting copy edits.*

### Step 3 — Strategic Fit
- Fits the niche's mission and audience promise (`Channel/Editorial-and-Trust.md` `CH-6`).
- Has a distinctive reason to exist beyond repeating museum label facts (`PB-1`, `PB-21`, `SRC-228` inauthentic-content guard).
- Do not infer "the channel has no philosophy" merely because a single script file omits the channel charter; check `Channel/` first or mark `"not visible in supplied file"`.

### Step 4 & 5 — Story Architecture, Hook & Retention Mechanics
Map each scene (`SC-n`) to its narrative function (*Hook / Invitation*, *Identification / Orientation*, *Context / Explanation*, *Discovery / Reversal*, *Development / Consequence*, *Hinge / Bridge*, *Payoff / Takeaway*) and check against `AX-1`..`AX-12`:
- **0–3 s (`AX-1`):** Visually actionable, specific reason to stop scrolling without prior specialist knowledge.
- **Early orientation (`AX-12`):** Gives visual and narrative orientation instead of withholding basic context artificially.
- **Beat progression (`AX-3`, `AX-5`):** One core idea per scene (~40 words or fewer); no catalogue recital; no unnecessary cognitive load from unexplained foreign terms or dates (`AX-10`).
- **False-ending guard (`AX-2`):** No beat before ~80% of runtime sounds like a wrap-up moral; mid-video transitions act as a hinge into the second half.
- **Payoff (`AX-7`, `AX-11`):** Ending resolves the opening question and returns to the central `Insight`.
- *Never claim a script will achieve a specific retention percentage or view count (`L3` judgement vs. `L2` measurement).*

### Step 6 — Surface, Context, Insight (`S / C / I`) Diagnostic Lens
Use `S / C / I` (`CH-7`) as a diagnostic filter, **never** as a rigid sequence that every video must follow:
- **S (Surface):** Visual recognition, object identity, observable detail, scale/orientation.
- **C (Context):** Historical, cultural, technical, or provenance context needed to understand the object.
- **I (Insight):** New interpretation, perspective shift, or transferable way of seeing.
- **Editorial Razor test (`D-036`):** Does every `C` beat serve the `Insight` or prevent a misleading reading? If a `C` fact competes with the `Insight` or bloats a scene, cut the fact rather than tacking on a forced bridging clause.

### Step 7 — Factual & Interpretive Claim Ledger
Classify material claims into six buckets:
1. **Supported:** Directly backed by a cited primary/curatorial source (`F-n` + `Docs/Evidence/SRC-n`).
2. **Partially supported:** Plausible from the source, but missing a qualifier (`"almost certainly"`, `"reportedly"`, `"believed to"`).
3. **Disputed / inconsistent:** Sources disagree on date, maker, ship, or event.
4. **Unsupported:** No adequate source in `F-n` or `Docs/Evidence/`.
5. **Interpretation:** Channel's reading — must be framed as an invitation or reading (`"often"`, `"invites us to see"`), never as an established historical fact.
6. **Unknown:** Source record is silent.

**Mandatory traps to scan:**
- **Date confusion:** Creation vs. excavation vs. acquisition vs. facsimile creation (`2024–2025`) vs. donation announcement (`7 March 2025`) vs. temporary exhibition window (`F-11`).
- **Terminology precision:** *Original* vs. *copy* / *facsimile* / *replica* / *reconstruction*; *gold* vs. *gold leaf* (`CS-008`); *firm* vs. *dealer*.
- **Attribution & Maker Intent (`CH-7`, `SRC-248`):** Do not attribute printing to craftspeople who only applied gold; **never ascribe personal intent, emotions, or conscious point of view to an unidentified/unnamed artist** when evidence only supports interpreting the artwork itself; never write `"a [nationality] painter"` in the description if `F-1` says the maker is unknown.

### Step 8, 9 & 10 — Voice, Visuals, Packaging & Production State Sync
*Stage first (SKILL §1a): before the build and before a voice file exists, check only the idea-level points (what is said and shown, sources, rights, on-screen words against spoken words, listener layers); words per minute, timing, subtitle or label position, safe zone, Motion Budget and similar belong to the build stage and are written `chờ dựng` or `chờ giọng`.*
- **Spoken language & Voice (`CH-8`, D-055, D-160), both versions:** use the approved language-specific unit and rate basis. Verify `AA-22` copy parity and pronunciation guidance where needed. Review only the model-supported voice tags (`.github/scripts/strip_voice_tags.py --check`). Screen the novice-listener **Audience Assumption Audit (`AA-01`..`AA-24`, [`GUIDE_VOICEOVER_WRITING.md §2b`](../../../../Docs/Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))** separately from niche `AX`, Retention, and Editorial lenses (and verify `AA-07` visual literacy demands directly on preview frames). Three listener layers, judged apart: (1) *written* — grammar, meaning, ambiguity; (2) *spoken* — natural aloud, clear doer, no dropped subject or translated order, listening load (names, dates, terms per sentence), comprehension on first hearing where playback was reviewed; (3) *narrative voice* — transitions with a purpose, rhythm across neighbouring sentences, no trailer fragments, parallel habits or formula lines, a narrator consistent with the approved niche. Input: `check_narration.py` output; anti-patterns in `.agents/skills/edit-narration/references/`. A line can pass layer 1 and fail layer 2; a passage can pass both and fail layer 3.
- **Visual function, Sound Effects & Restraint (`CH-8`, `CH-11`, `AX-6`, `AX-12`):** Every camera move (`R.move()`) or graphic (`VA-nn`) must serve a cognitive purpose (identify, orient, show scale, contrast, pay off). Spotlights (`R.spot()`) must remain subtle and museum-grade. Sound effects (`R.sound()`) must come from the shared channel library [`Channel/SFX/README.md`](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/README.md) (`SFX-01`..`SFX-05`, `D-039`) and stay calibrated below narration (`-15` to `-27 dB`). On-screen text must match spoken vocabulary (`COPY` when voice says `"copy"`).
- **Packaging (`Publish-Pack.md`, `CH-5`, `CH-9`):** Title matches `Insight` (`AX-1`, `AX-7`); TikTok/Reels Line 1 ≤ 90 chars before blank line (`D-029`); 2-paragraph Pinned Comment (`?` + `Sources:`); 5 trust signals (`D-033`) and `0` C2PA in final MP4.
- **Production State Sync (`SRC-248`):** Check that `Status`, `Next step`, `At a glance` duration, `§2` scene timecodes (from `VA-nn.srt`), `§7` asset manifest (`VA-nn` completion & check dates, exact file size in MB/MiB), `Results.md` (`§1` owner minutes, `§3a` retention table) and `Publish-Pack.md` all agree with one another.

### Step 11 & 12 — Systems Leverage & Stage-Aware Prioritization
- **Meadows Leverage Diagnosis:** Trace defects to the right level: (1) Paradigm/Philosophy, (2) System Goal, (3) Strategy, (4) Editorial Governance (`CH-6`..`CH-10`), (5) Production Workflow, (6) Feedback/KPI loop. Prefer a single decision rule in `Channel/Editorial-and-Trust.md` or a check in `check_docs.py` over creating new standalone framework files (`D-036`, `CS-009`).
- **Stage-Aware Prioritization (`SRC-248` Triple-Constraint Gate):**
  - **Before voice generation (`Status: chờ owner duyệt`):** `P0` covers factual/policy errors, broken story promises, and interpretive overreach in narration; `P1` covers high-impact line/pacing improvements.
  - **After owner script approval (`D-037`) and voice/video generation (`VA-03`, `final/*.mp4`):** Do **not** demand re-recording voice (`C2` credits, `C3` owner time, `KPI-7`) for non-factual stylistic nuances. Keep `P0` strictly to true factual errors, policy/copyright breaches, external metadata/description fixes, or visual/state-sync bugs; route interpretive/stylistic lessons to `CH-7` for the **next video**.

---

## 2. Two-Track Review & Qualitative Scoring Rubric (1–10)

Every review MUST separate **Track A — Production & Technical Review** (data integrity, schema, assets, script/storyboard/audio/timeline sync, rights, execution readiness) from **Track B — Audience Experience & Artistic Review** (standing in the shoes of a first-time viewer, NOT an engineer). A package that passes Track A can still **`FAIL` Track B**.

**Track B — 16 Mandatory Audience Experience Questions (cite concrete beats/scenes/lines/preview clips; never score up based on scene/asset/SFX/BGM/pause counts alone):**
1. Do I want to keep watching?
2. Is the video engaging beyond raw information?
3. Am I genuinely invited to discover things alongside the narrator?
4. Does the narrator have a distinct, consistent personality (preserving niche voice & humor)?
5. Are the jokes/observations natural and charming (setup, visual payoff, deadpan pause, callback — zero forced laughs or humor on tragedy)?
6. Does the video give me room to think and feel (*Silent Storytelling*: 8 pause types)?
7. Is the narrator talking too much?
8. Can the visuals tell the story on their own?
9. Do any passages feel like a slideshow illustrating narration?
10. Does the music shape an emotional journey (motif, reprise, energy shift, musical pause, silence)?
11. Do SFX create experience, or are they habitual decoration (`tick`/`whoosh`/`shutter`)?
12. Does energy vary meaningfully across the video?
13. Are there genuinely memorable moments?
14. Can a new viewer follow terms, geography, context, and cultural meanings (*Cultural Context Bridge*)?
15. Do any CTAs (**Early Soft CTA** / **Closing CTA**: timing, wording, delivery, visuals, music continuity) feel natural, reinforce channel identity, and avoid interrupting curiosity or emotion?
16. After watching, do I have a reason to come back to this channel?

**Chapter-Level Audit (`9` questions — evaluate each `SEQ-n` independently, then review full-video continuity; never PASS because fields look filled):**
- Why does the viewer want to enter this chapter?
- What experience does this chapter promise?
- Is there something fresh to sustain curiosity (*Chapter Hook / Micro Hook*)?
- Does the viewer earn a payoff worthy of their watch time?
- Does the chapter contain at least one memorable moment?
- Does the chapter truly **close** (*Chapter Closure*), or simply stop talking?
- What motivates moving into the next chapter (*motivated bridge*, not mechanical transition)?
- Do neighboring chapters repeat the same formula, emotion, or presentation style?
- Does the whole video fulfill the **Master Hook**'s promise?

**Creative Storytelling Toolkit Audit (`6` questions — reference [`GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md`](../../../../Docs/Documentary-System/common/guides/GUIDE_CREATIVE_STORYTELLING_TOOLKIT.md); reviewers MAY propose fresh approaches outside the toolkit):**
- Which storytelling/directing devices are actually used (beyond `Hook → Information → Payoff`)?
- Do they genuinely work for the viewer, or only exist on paper?
- What creative opportunities are being missed?
- Is any device overused or turning into a formula?
- Did the writer pick an easy-to-produce option instead of the strongest artistic choice?
- Does the video deliver varied experiences, or rely solely on questions and hooks to hold attention?

**15 Review Passes (may be merged to avoid duplication while preserving every goal):**
`1. Cold Audience` · `2. First-time Viewer` · `3. Knowledge Gap & Assumption` · `4. Narrative Progression` · `5. Persona & Spoken Language` · `6. Humor & Cultural Relevance` · `7. Creative Challenge` (challenge the brief & choices, not just compliance!) · `8. Subtraction Review` (cut/simplify/reorder is a valid fix) · `9. Anti-Template` · `10. Visual-only` · `11. Audio-only` · `12. Integrated Playback` · `13. Accessibility` (mobile text, contrast, captions preserved!) · `14. Authenticity & Evidence` · `15. Packaging-to-Content`.

**Anti-Overcorrection & Creative Regression Gate (per `QUALITY_GATES §2b.3`):**
- Separate `FACT`, `INTERPRETATION`, `OPINION`, `RHETORICAL DEVICE`, and `ARTISTIC EXPRESSION` before flagging a line — never flatten personality or jokes into academic disclaimer prose.
- Apply **Minimum Necessary Correction** (`real defect → creative value of original → least-destructive fix → before/after check → downstream impact`).
- After any revision, check for **Creative Regression**: lost memorable detail, broken joke/callback, weakened hook/reveal/payoff, flattened narrator voice, academicized phrasing, or over-explanation. Distinguish simulated AI review from real playback/audition/viewer data.

**Structured Finding Format (`7` fields) & `4` Verification States:**
- Every material finding logs: *(1) Location / timestamp · (2) Observed issue · (3) Impacted viewer lens · (4) Likely cause · (5) Severity · (6) Proposed fix (cut/simplify/reorder or revise) · (7) Post-fix evidence*.
- Tag every gate/criterion status honestly as **`Verified`** · **`Provisional`** · **`Pending Validation`** · **`Failed`**. Never mark unrendered/unlistened work `Verified` or `PASS`; label AI-only critiques clearly as *simulated audience judgement, not live viewer testing*.

Scores are **qualitative editorial judgements (`L3` in `data-quality.md`)**, never audience predictions or statistical measurements. Always label them as qualitative. Distinguish **design review scores** from **actual rendered/listened preview acceptance**; mark **`Not assessable (❔)`** rather than guessing.

| # | Dimension | What it evaluates |
| :--- | :--- | :--- |
| 1 | Strategic fit & audience promise | Alignment with `CH-6`, viewer transformation, distinctiveness (`PB-21`) |
| 2 | Central insight strength | Clarity, memorability, and defensibility of the `Insight` (`D-035`, `D-036`) |
| 3 | Story architecture & progression | Scene order, hinge transitions (`AX-2`), cognitive flow (`Whole → Scale → Detail → Meaning`) |
| 4 | Hook & retention design | 0–3 s stop power (`AX-1`), visual resets (`AX-3`), absence of false endings (`AX-2`) |
| 5 | Factual integrity & interpretive discipline | Primary-source grounding (`F-n`), qualifiers, maker-intent boundary (`CH-7`) |
| 6 | Spoken language & voice | Written, spoken and narrative-voice layers (`D-055`), conversational warmth (`D-034`), rhythm variety, first-hearing clarity, IPA & tag hygiene (`CH-8`) |
| 7 | Visual storytelling & sound | Purposeful camera moves (`AX-12`), promise-matching graphics (`AX-6`), restraint |
| 8 | Packaging & discoverability | Title, description, mobile-safe caption, pinned comment, tags (`Publish-Pack.md`) |
| 9 | Production feasibility & state sync | Rights (`CC0`), single-source-of-truth consistency across `§2`, `§7`, `Results.md` (`SRC-248`) |
| 10 | Measurement & learning readiness | Per-scene retention table (`Results.md §3a`), confounding-variable log (`§2a`, `§4`) |

**Anchors:** `1–3` Fundamental rework needed · `4–5` Workable premise, major flaws · `6–7` Solid, high-impact fixes needed · `8–9` Production-ready, targeted refinements only · `10` Exceptional (rare, justify explicitly). *Never let a high average mask a `P0` defect.*

---

## 3. Review Modes & Required Output Sections (`A–K`)

### 3.1. Seven Review Modes
1. **`comprehensive`** (default): Full Steps 1–12 and sections `A–K`.
2. **`fast`**: `A` (Executive verdict), Top 3 strengths, Top 3 risks, `I` (`P0/P1` actions), `J` (Final decision).
3. **`two-lens`** (the legacy S2 layout, `D-035`):
   - *Lens A (Facts & Policy):* `F` (Claim ledger vs. `F-n` & `Docs/Evidence/`, YouTube inauthentic/reused policy `SRC-228`, cultural respect `PB-8`, AI disclosure `D-031`/`D-033`, comparison with prior video `PB-21`).
   - *Lens B (Audience & Editor):* `D`, `E`, `G` (0–2 s hook, false endings, >1 idea or >40 words per scene, unfulfilled visual promises, specialist jargon, the three listener layers of Step 8 on both language versions with every `check_narration.py` REVIEW row answered, title & packaging against `AX-1`..`AX-12` and `D-036`).
4. **`retention`**: `B`, `D`, `E` focused on hook, curiosity gaps, cognitive load, visual resets, false endings, payoff.
5. **`fact-check`**: `F` (Claim ledger, sources, uncertainty, provenance, chronology, attribution) + `I` (`P0` corrections).
6. **`philosophy`**: `A`, `C`, `D` focused on mission, viewer transformation, `S/C/I` balance, and system leverage (`Step 11`).
7. **`acceptance`** (Pre-publish / Production readiness): Compare `Pilot-Brief.md`, `S2_facts-and-script.md` (`§2`, `§4`, `§7`, `§8`, `§10`), `Publish-Pack.md`, `Results.md`, `clips/VA-nn.srt`, and `final/*.mp4`.

### 3.2. Full Output Structure (`A–K`)
- **A. Executive Verdict:** Overall judgement, decision status (*Greenlight* / *Greenlight with conditions* / *Revise before production* / *Reconsider concept*), qualitative score table (labeled `L3 qualitative`), and stage boundary (pre-voice vs. post-voice).
- **B. What Works:** 3–5 specific strengths citing `SC-n` or exact lines and why they work.
- **C. Highest-Leverage Issue:** The single most important issue and its Meadows system level.
- **D. Story & Retention Diagnosis:** Narrative arc table (`SC-n`, seconds, layer `S/C/I`, function) and drop-off risks.
- **E. Scene-by-Scene Review:** Compact table (`≤ 5` columns if saved in `Docs/`: `SC & Giây | Chức năng & Tầng | Điểm mạnh / Rủi ro | Hành động đề xuất`).
- **F. Fact & Interpretation Audit:** Claim ledger separating verified facts, claims needing qualification, unsupported/conflicting claims, and over-asserted interpretations.
- **G. Visual, Voice & Packaging Review:** Distinguish inspected files (`.mp4`, `.mp3`, `.srt`, `Publish-Pack.md`) from unseen proposals.
- **H. Production State & System Sync:** Audit consistency across `Status`, `Next step`, `§2` timecodes, `§7` `VA-nn` rows, `Results.md`, and `Publish-Pack.md`.
- **I. Prioritized Action Plan (`P0 / P1 / P2`):** Respecting Triple Constraint when voice/video is already rendered.
- **J. Final Decision:** Verdict + exact next step and owner gate.
- **K. Targeted Rewrites (Optional):** At most 2 options per line, stating which is preferred, preserving factual qualifiers, and reminding that any accepted script edit requires `F-n` trace + re-verification (`CS-008`).

## Added by D-054: comment prompt check
In the audience lens, check the last scene for the subtle comment-inviting question of `CH-12`: one question, about 15 words or fewer, drawn from the Insight, answerable from the viewer's own place or experience; flag any "comment", "like", "subscribe" wording, any request for a specific word, emoji or number, any side to pick, and (for war, religion) any wording that invites a quarrel. Check both language versions and that the pinned comment's paragraph 1 echoes it.

## Added by D-063: editorial interpretation check
Read section 1b of the script (EI-1 to EI-6). Flag: an EI-3 that names two sides the sources do not show (blocking: invented opposition), an EI-4 that disagrees with the F table or the "not used" list, an EI-5 that is not the last-scene question, an EI-2 the script never delivers, a voice-over line that gives an answer the evidence cannot support (the Manifesto commitment, `CH-13`: leave the question open). "None: pure observation" in EI-3 is valid, not a gap.

## Added by D-064: Artifact Showdown check
For a script that sets two or three objects side by side (`CH-14`), flag as blocking: any ranking or "better" wording from the channel in the voice-over or on-screen text (SH-1), unequal screen time or information depth for the objects (SH-3), a national-camp frame or a skill comparison between countries (SH-5), an object without its own museum record and open-licence image (SH-2). The last question may ask the viewer which looks finer; the channel must not answer it.
