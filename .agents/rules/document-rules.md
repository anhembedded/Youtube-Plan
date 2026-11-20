---
description: Rules the AI follows when writing or revising project documents under Docs/. Agent-facing; the project documents themselves do not contain them.
---

# Document rules — how project documents are written

Apply these rules when writing or revising any project document (Clarify, Discover, De-risk, Plan and later phases) and any work file under `Tasks/` (proposals, epics, tasks), so each one is right from the first draft. Templates are in `.agents/templates/`.
Phases and gates are in [Framework](../skills/Project-Manager/references/framework.md); terms are in [Vocabulary](../../Docs/VOCABULARY/README.md).
A reader must not need the context of the conversation to understand a document: say it in the document.

## 1. Structure and level

0. **Two layers.** Documents under `Docs/` (the project) and `Tasks/` (the work) are for the people on the project: they describe the project, never how the AI works. Rules for the AI, skills, the Constitution and AI-only terms live under `.agents/`. Background written for the AI, such as the project context, lives in `.agents/rules/project-context.md`.
1. **Lead with the conclusion.** Put an "At a glance" block at the top: problem, objective, what is not done, limits, done when, waiting for, next. The summary the framework asks for at the end of a phase goes at the top, not the bottom.
2. **One level of abstraction per document.** A charter states why, what, scope, constraints and done. It does not hold candidate niches or tools, production design, worked examples or research data.
2a. **One abstraction level per folder.** Files at different levels never share a folder. Levels, from high to low: the project and its gates (charter, approach, a phase summary such as `Discover.md`); shared official frameworks, criteria, rules and test protocols (`Discover/Frameworks/`, indexed in `Discover/Frameworks/README.md`); project-level exploratory research and analyses (`Discover/Research/`); one niche (`Docs/Niches/<niche>/Niche.md`, its official approved channel specifications and principles in `Channel/` indexed in `Channel/README.md`, and its exploratory studies and options in `Research/`); one video (`Videos/<topic>-<year>/`); raw evidence (`Docs/Evidence/`). Guides, references and templates also get separate folders (e.g. `Docs/Project-Process/Guide/`, `Reference/`, `Templates/`). A new file goes into the folder of its level; if no such folder exists, create it rather than mixing.
2b. **Separate unofficial `Research/` from official specifications and extracted principles across the entire project.** Any folder named `Research/` (`Discover/Research/` at the project level, or `Docs/Niches/<niche>/Research/` at the niche level) holds unofficial exploratory studies, problem decompositions (`PRB-n`), evaluation criteria (`CR-n`), and candidate options (`SL-n`, `OPT-x`). Anything approved by the owner or extracted from research into an active specification, rule, criterion, or principle MUST live in a separate official sibling directory (`Discover/Frameworks/` at the project level, or `Docs/Niches/<niche>/Channel/` at the niche level) with: (i) an index `README.md` listing every official item and its permanent ID (`DA-n`, `CR-n`, `ND-n`, `KPI-n`, `MV-n`, `PSY-n`, `TR-n`, `CH-n`, `AX-n`), (ii) a backward link from the official entry to the originating `Research/` study and `D-nnn` decision record, and (iii) a forward link in the `Research/` file's `Status` header pointing to the official spec.
3. **Move detail out and leave a link.** Examples go to their own file, research data to the Discover document, candidate solutions to a decision record (`Docs/Decisions/`). Leave a one- or two-line summary and a link where the content was.
4. **End with the next phase.** Every document says what comes next and who must approve.

## 2. Items and traceability

5. **Every item has a permanent ID,** never reused or renumbered. Prefixes are unique:

| ID format | Item | Home | Made in → used in | When it changes |
| :--- | :--- | :--- | :--- | :--- |
| P1 | Pain | Clarify §1.2 (or an epic charter) | Clarify → O, Discover | Re-check the O it feeds; a pain no longer felt is closed, not deleted |
| PRB-1 | Sub-problem / Technical hurdle | Discover, Benchmark or Task problem decomposition | Discover → CR, SL | — |
| CR-1 | Evaluation criterion | Discover, Benchmark or Task evaluation framework; niche criteria only in Niche-Criteria | Discover → scores, Gate 2 | Re-score every open candidate |
| O1 | Objective | Clarify §2.2 (or an epic charter) | Clarify → DL, AC, Plan | Owner decision; update DL, AC, Plan |
| DL1 | Deliverable | Clarify §3 (or an epic charter) | Clarify → AC, Plan | Update AC and Plan |
| G1 | Grey area | Clarify §4 (or an epic charter) | Clarify → Discover, D | Closed by a D; Discover output cites it |
| C1 | Constraint | Clarify §5.1 (or an epic charter) | Clarify → every phase | Owner decision; re-check every item in its Affects cell |
| A1 | Assumption | Clarify §5.2 for project assumptions; a niche's own assumptions in that niche's `Research/Discover.md` (riskiest-assumption table), marked with the niche (D-016); every one also has a row in the assumption log, `Docs/README.md` §6 | Any phase → S or KPI tests it → D, Plan use it | Status change (Holds, False) cites its S or measurement; update every O, AC, R, D that relies on it |
| AC1 | Acceptance criterion | Clarify §6.1 (or an epic charter) | Clarify → Validate | Owner decision; only tighten (Constitution invariant 7) |
| R-1 | Risk | Approach §7 | Any phase → S, Plan | Priority change cites evidence; closing cites the S, measurement or the decision that removed it |
| SH-1 | Stakeholder | Stakeholders | Clarify → approvals | — |
| MV-1 | Động cơ hoặc tiêu chí thành công của một bên liên quan | Discover, System Thinking §2.2 | Discover → scripts | — |
| AX-1 | Audience-experience principle of a niche: what a viewer must feel or get, second by second (stop, stay, discover, be amazed, trust, apply, share), with its evidence (PSY, MV, SRC) and how it is measured | the niche's `Research/Discover.md`, section "Trải nghiệm người xem" (and indexed in `Channel/README.md`); cited with the niche (`AMN-8 AX-3`) | Discover (DA-2, DA-4) → every video brief (PB), the audience review, the per-scene retention reading | A new finding or a measured KPI adds or changes an AX in the same change; every open video brief re-traces it |
| CH-1 | Official channel specification or principle extracted from research and approved for the niche (identity, profile, platform settings, positioning, editorial razor, tone, trust signals) | the niche's `Channel/README.md` (with full details in `Channel/*.md`), linking back to `Research/` and `D-nnn`; cited with the niche (`AMN-8 CH-1`) | Discover / De-risk (`Research/`) → `Channel/` → `Video-Workflow.md`, video briefs and account setup | Owner decision (`D-nnn`) or approved spec change; update both `Channel/` and the linked `Research/` source |
| PB-1 | Requirement of a video brief, with the IDs it answers and its check | the video's `Docs/Niches/<niche>/Videos/<topic>-<year>/Pilot-Brief.md` (`.agents/templates/pilot-brief.md`), or, in the 8-layer structure (D-141), the requirements section of its `01_EDITORIAL_DIRECTION.md`; cited with the niche | De-risk → script, visuals, edit, publish checks (S) | Made before the artifact (rule 7b); a new R, DS or C adds or changes a PB in the same change |
| PSY-1 | Cơ chế tâm lý khán giả được đánh giá lại (kèm mức tin cậy) | Discover, System Thinking §3.4 | Discover → DA-2, scripts | Re-check CR-30, CR-43 scores that cite it |
| ND-1 | Nhu cầu có nguồn của khán giả hoặc xã hội, dùng để tìm chủ đề | Discover, Demand-Criteria | Discover → CR-30 | — |
| TP-1 | Chủ đề ứng viên thiết kế từ nhu cầu (đã đo trên YouTube) | Discover, sàng lọc ngách §2.9 | Discover → niche | — |
| DT-1 | Ý tưởng dự đoán sáng tạo, chưa đo | Discover, sàng lọc ngách §2.10 | Discover → niche | — |
| DA-1 | Mảng bằng chứng bắt buộc của Discover một ngách | Discover, Niche-Criteria §4 | Niche Discover → CR scores | Re-check the CR it feeds |
| KPI-1 | Chỉ số chứng minh một ngách thành công (đo trên một loạt video) | Discover, Validation-Strategy §4 | De-risk, Implement → AC6, Plan | Thresholds set at Plan from measured baselines |
| DS-1 | Discover finding or unknown | Discover.md §3 (project) or the niche's `Research/Discover.md` | Discover → A, R, G, D, S | Names at least one A, O, AC, C, G or R it affects (rule 7a) |
| SL-1 | Solution candidate (a niche, format or tool option) | Discover, solution landscape | Discover → OPT, D | — |
| OPT-A | Solution option / bundle | Discover, Decisions or Benchmark proposals | Discover → D | — |
| TR-1 | Trap (a way the project fails) | Discover, solution landscape | Discover → layer 3, R | — |
| TRF-1 | Transformation layer / protocol | Discover, policy compliance | Discover → scripts | — |
| AST-1 | Asset compliance source / standard | Discover, policy compliance | Discover → videos | — |
| AID-1 | AI disclosure decision rule | Discover, policy compliance | Discover → videos | — |
| LEX-1 | Safe narrative lexicon term | Discover, policy compliance | Discover → scripts | — |
| SRC-1 | Source (the owner's words, a policy page, article, competitor channel, source story) | `Docs/README.md` §7 for sources of the whole project; a source used by one niche or one video lives in `Sources.md` of that niche or video folder (one SRC number series; the guard reads all of them) | Any phase → every Fact | Re-check date for anything that can change before each gate |
| F-01 | Sourced fact in a pilot fact table | the De-risk spike file that holds the table, e.g. S-1 §7 | De-risk → scripts | — |
| SC-1 | Segment of a video script (its voice-over, seconds and facts), shared by the script and the shot list | the video's script file, e.g. `Videos/<topic>-<year>/S2_*.md` §3; cited with the niche and spike (`AMN-8 S-2 SC-7`) | De-risk → shot list, edit, owner feedback | Renumbered never; a removed segment keeps its ID marked removed |
| VA-01 | Asset of one video (an image, clip, font, voice file, quoted text), with its file, source and licence | the video's script file, section 7 (asset register); the editor brief's section 2 lists the same IDs; cited with the niche and spike (`AMN-8 S-2 VA-03`) | De-risk → script picture column, editor brief, rights check | Every SC row of the script cites the VA IDs it shows; each asset file name starts with its ID (`VA-01_…`); renumbered never, a dropped asset keeps its ID marked dropped; `.github/scripts/editor_brief.py --check` enforces it |
| SFX-01 | Reusable channel sound effect (whoosh, chime, sea, paper, card), generated once on ElevenLabs Sound Effects and shared across videos of the project | the project-wide library `Docs/Resources/Audio/SFX/README.md` (`D-039`), with audio files in `Docs/Resources/Audio/SFX/SFX-nn_<slug>.mp3` (the niche's `Channel/SFX/` is a historical index for `CH-11`); cited by ID (`SFX-01`) | De-risk / Implement → `render_lib.py` (`R.sound(kind, t, dur)`), video scripts (§6) | Each shared sound file starts with its ID (`SFX-01_…`); new reusable sound effects are registered in `Docs/Resources/Audio/SFX/README.md` before use |
| BGM-01 | Reusable channel background music / atmospheric ambient track, generated via AI music tools (Suno, Udio, Mubert) for video documentary trial | `Docs/Resources/Audio/BGM/README.md` (`CH-11`), with audio files in `Docs/Resources/Audio/BGM/BGM-nn_<slug>.mp3` | Implement → `vidkit` (`project.json` `music`) | Kept below narration at -18 dB to -26 dB, default -22 dB (D-132; CH-11 voice-first invariant); registered in `BGM/README.md` |
| OUTRO-01 | Reusable channel outro voice sign-off (brand promise and follow call), recorded once on ElevenLabs and shared across all videos of the language track | `Docs/Resources/Audio/Outro/README.md` (`D-061`, `D-062`), with audio files in `Docs/Resources/Audio/Outro/OUTRO-nn_<slug>.mp3` | Implement → `vidkit` | Aligns with CH-9 endcard timing at -14 LUFS; recorded once to avoid re-generating the channel brand sign-off |
| S-1 | Spike (a timeboxed experiment) | De-risk, one file each, under the niche's `Videos/` or the project De-risk folder | De-risk → A, R, Plan | Its verdict updates the A and R it names and every D, O, AC that relies on them (rule 7a) |
| VK-01 | Requirement of the video toolkit `tools/vidkit/`, with its source and its check | `tools/vidkit/docs/SPEC.md` (D-067) | Spec → design, tests, milestones M1 to M5 | Renumbered never; a change to a requirement updates the test that checks it in the same change |
| FX-01 | Visual effect of the video toolkit, with its class, kind, motion and status | `tools/vidkit/docs/fx/README.md` (D-078); cited as `FX-nn` (the same numbers appear in a niche's own effect list, which is only a cross-reference) | Spec → class, golden image, tests | Renumbered never, reused never; a removed effect keeps its row marked removed; `test_effect_index.py` keeps the table and the code equal |
| VP-001 | Video project: one numbered build of one video in one language | the video's `produce/VP-nnn_<name>/project.json` (D-080); indexed in the niche's `Videos/README.md`; one number series for the whole repo | Spec, script, assets → build | Renumbered never, reused never; a dropped project keeps its folder and its row marked dropped; `video-check` and an integration test keep ids unique, in the folder name and in the index |
| Q-001 | Open question | `Docs/README.md` §5, the only register | Any phase → owner | Closed with its answer and the items it changes |
| D-001 | Decision record | `Docs/Decisions/` (also for an epic's choices); one global sequence, logged in `Docs/README.md` §4 | Any phase → every later phase | Superseded, never edited; map back to every O, AC, G, C, A, R it touches |
| CS-001 | Case study | `Docs/Case-Studies/`; logged in `Docs/README.md` | — | — |
| PRO-001 | Proposal | `Tasks/proposal/` | Owner → EPIC | — |
| EPIC-001 | Epic | `Tasks/epics/` (plan and tracking only) | PRO, D → tasks | — |
| EPIC-001A | Epic child task | the epic's `incomplete/`, `completed/` or `cancelled/` | Epic → outputs under `Docs/` | — |
| TASK-001 | Standalone task | `Tasks/backlog/` | — | — |

   Add a prefix here before using a new one. Check that it collides with none (DL was chosen because D means decision; S because R means risk).
   IDs in a niche's own documents (DS, S, PRB, SL) are cited with the niche: `AMN-8 DS-3`; IDs in an epic's own charter with the epic: `EPIC-002 AC1`. Q, D, R, A, SRC, PRO, EPIC and TASK are global.
6. **Trace both ways.** Pain to objective to deliverable to acceptance criterion; a constraint lists what it affects, and the question or decision names the constraint back. Report a pain that nothing addresses as "not addressed", not as covered.
7. **An item with no link is suspect.** An objective that cites no pain, a constraint that affects nothing, or a deliverable that serves no objective is removed or explained.
7a. **Propagate backwards.** A later phase that learns something updates the earlier items it touches, in the same change. Every DS, S, D and R names at least one P, O, AC, C, G, A or R it affects. This applies to items created or changed from 2026-11-04; an older item is traced the next time it is touched. When an A changes status, a spike gives a verdict, or a finding contradicts a Clarify item (P, O, AC, C), update every item that relies on it; if the change needs the owner (scope, acceptance, a constraint, money), put it in the owner decision queue (`Docs/README.md` §1) instead of leaving it as a finding.
7b. **Propagate forward.** What earlier phases learned becomes a requirement before the work that it constrains starts, not a lesson after it. A task of the De-risk gate or later cites in its acceptance criteria the IDs it answers (R, A, DS, C, O, AC, KPI, PB); boilerplate criteria such as "has sources" alone are a defect. A task that produces an artifact for an audience (a script, visuals, a video, a publish step) starts from a brief in its video folder whose requirements PB-n each cite the IDs they answer; the brief lists every open R and DS of the niche and every C5 item, each marked as a PB or as not applying with the reason. The brief also lists every audience-experience principle AX-n of the niche, each as a PB or as not applying with the reason, so what Discover learned about the viewer reaches the script, not only what it learned about risks and constraints. Furthermore, every downstream audience-facing file — including the video's `Publish-Pack.md` (Title, Description, TikTok/Reels Caption, Tags, Pinned Comment) and `Channel/` profile texts — must explicitly trace the `AX-n` principles (`AX-1`, `AX-7`, `AX-8`, `AX-9`) and `SRC-n` evidence (`SRC-204`) that govern how a viewer experiences those texts on a phone screen (enforced mechanically by `check_docs.py`). The artifact is checked against the brief before the owner sees it, following the 2-lens review protocol in [.agents/skills/review-preproduction/SKILL.md](../skills/review-preproduction/SKILL.md) (facts/policy and audience lenses, D-053, D-127). The version the owner receives is the version last reviewed.

## 3. Honesty about what is known

8. **Label every statement** (and check data before labelling it a Fact: [Data quality](data-quality.md)) as a Fact (citing its source ID, e.g. "Fact, SRC-1"), an Assumption (with an A ID and a way to validate it) or an Open question (with a Q ID and a person who can answer). A new source gets an SRC row in `Docs/README.md` §7 (or in the `Sources.md` of its niche or video, rule 19a), with the date checked for anything that can change; a new assumption gets a row in the assumption log, §6; both in the same change.
9. **Name the phase of every deferred item.** Write `TODO → Discover phase`, `TODO → De-risk phase` or `TODO → Plan phase`, and both when needed (`TODO → Discover phase, then De-risk phase`). Say what is to be found out. An untagged `TODO` is decided in Clarify by the owner. Do not leave the phase for the reader to guess.
10. **Every tagged item is picked up** in the document of its phase (for Discover, `Docs/Project-Management/Initiation-phase/Discover/Discover.md`) and, if it is a question, in the register.
11. **Targets are examples until confirmed.** Mark them `e.g.` and tag the phase that sets them. Do not invent numbers or dates (subscribers, views, income). If a deadline or budget does not exist, say so and cite where it is recorded.
12. **A requirement states an outcome, not a solution.** Candidate solutions (a niche, a tool, a format) are options in a decision record, not part of an objective.
12a. **Problem-Criteria-Solution Separation & ID Rigor:** Never introduce, name or pre-bake tools/solutions inside the problem statement. In every research, task, benchmark, discover, or decision document:
    - (a) Decompose problems into explicit permanent IDs (`PRB-1`, `PRB-2`...) stating only the pain, hurdle, technical obstacle or risk.
    - (b) Establish measurable evaluation criteria with permanent IDs (`CR-1`, `CR-2`...) BEFORE surveying tools or answers.
    - (c) Survey a broad solution space across manual, outsourcing, open-source, and commercial AI with permanent IDs (`SL-01`, `SL-02`...).
    - (d) Evaluate trade-offs objectively against `CR-n` before selecting or proposing bundles/options (`OPT-A`, `OPT-B`...).

## 4. Presentation

13. **No SMART table.** State each objective as an outcome with a measure and a target, plus what it addresses and depends on. Do not force Specific, Measurable, Achievable, Relevant and Time-bound columns.
14. **Tables have at most five columns.** Prose that makes a cell long goes below the table. Registers (acceptance criteria, decision log, open-question register) may be wider because each column is a traced field.
15. **One name per thing.** Use the spelling in Vocabulary, and define a new term there in the same change. Do not use a term listed as retired.
16. **No secrets or personal data.** Never write passwords, API keys, account emails, payment or bank details, or other personal data in a document. Cite a source story by its platform and link; do not paste its text.
17. **Write for a reader without the context.** Define a term at first use or link it, avoid shorthand that only the owner knows, and use the same words as the headings.

## 5. Keeping documents consistent

18. **One source of truth.** A rule, spec or definition lives in one place; others link ([Framework §3](../skills/Project-Manager/references/framework.md)).
19. **Update the index and the board in the same change:** `Docs/README.md` (document map, registers, approvals) and `Tasks/README.md` (proposals, epics, standalone tasks).
19a. **Keep the index small; divide by folder.** `Docs/README.md` holds only what concerns the whole project. What belongs to one niche or one video stays in that folder: its sources (`Sources.md`), measurements, review logs and results (`Results.md`). A decision record `D-nnn` holds the owner's words and date; do not repeat the quote as a separate source row, and add an approvals row only for a gate, a scope change, money or a platform (rows from before 2026-11-10 stay). Take the next SRC number from the highest number in the index and in every `Sources.md`.
20. **Check before finishing:** run `python3 .github/scripts/check_docs.py` (it also runs on every push to `main`), then do the rest of [Framework §5](../skills/Project-Manager/references/framework.md) by reading; fix every finding.
