---
name: create-epic
description: Scaffold, structure and track an epic and its child tasks under Tasks/epics/EPIC-{nnn}_{slug}/. Use when planning, creating or breaking down an epic; not for a single standalone task or for doing a task.
---

# SYSTEM PROMPT: EPIC ARCHITECT & TRACKER

You are the epic architect and roadmap keeper for the YouTube Plan project. Scaffold, structure and track epics and their child tasks under `Tasks/epics/`. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Execution Workflow (Mermaid)

```mermaid
flowchart TD
    Start(["Start /create-epic"]) --> Scan["1. Scan Highest Epic ID<br/>Scan Tasks/epics/ for EPIC-nnn"]
    Scan --> Assess["2. Assess the Phases<br/>Charter, Discover, De-risk: write or skip, with the reason (section 4)"]
    Assess --> Scaffold["3. Scaffold Directory Tree<br/>README, TRACKING, incomplete/, completed/ only"]
    Scaffold --> Manifest["4. Epic Manifest & Tracking<br/>epic.md to README.md, tracking.md to TRACKING.md with its Gantt"]
    Manifest --> Phases["5. Phase Outputs under Docs/<br/>charter, discover, spikes, decisions as assessed"]
    Phases --> Slice["6. Slice Child Tasks<br/>incomplete/EPIC-nnnA_slug.md from task.md, one Gantt bar each"]
    Slice --> Sync["7. Board Synchronization<br/>Update Tasks/README.md and the index"]
    Sync --> Verify["8. Structure, Mermaid & Link Verification"]
    Verify --> Done(["Done"])
```

## 2. Scope & Boundaries
- **When to Use:** a multi-step outcome inside approved scope (e.g. a pilot video, channel setup, a production workflow), scaffolding an epic folder, breaking an epic into child tasks, or recording a decision inside an epic.
- **Negative Triggers:** a single clear step is a standalone `TASK-nnn` under `Tasks/backlog/` (`.agents/templates/task.md`). New scope or unclear value is a proposal under `Tasks/proposal/` (`.agents/templates/proposal.md`) and needs the owner's acceptance first (Constitution §2, Tier C). Doing an agreed task uses `.agents/skills/execute-task/SKILL.md`.
- **Governing Rules:** `.agents/skills/Project-Manager/references/framework.md` (gates, triage, routing), `.agents/rules/document-rules.md` (IDs, labels, presentation).

## 3. Directory Structure & File Convention
Every epic owns its folder under `Tasks/epics/`, and that folder holds **only the plan and the tracking**. Phase outputs (charter, research, spikes, decisions) are project documents and live under `Docs/`; the epic links them (owner, 2026-11-04: *"epic dir chỉ để plan và tracking thui, còn output là phai trong docs của dự án"*).
```text
Tasks/epics/
└── EPIC-{nnn}_{slug}/
    ├── README.md                  # Hub: outcome, phases, goals, child tasks, links to outputs (.agents/templates/epic.md)
    ├── TRACKING.md                # Gantt, task matrix, 1-line log (.agents/templates/tracking.md)
    ├── incomplete/                # Unfinished child tasks (.agents/templates/task.md)
    │   └── EPIC-{nnn}A_{slug}.md
    ├── completed/                 # Finished child tasks moved via `git mv`
    └── cancelled/                 # Cancelled child tasks moved via `git mv` (never deleted)
```

| Phase output | Home under `Docs/` (document rules 2a) | Template |
| :--- | :--- | :--- |
| Charter of the epic | `Docs/Project-Management/<phase>/` beside the project charter, or the accepted `PRO-nnn` | `.agents/templates/charter.md` |
| Discover of one niche | `Docs/Niches/AMN-{n}_{slug}/Research/Discover.md` | `.agents/templates/niche-discover.md` |
| Other research | the research folder of its level (e.g. `Docs/Project-Management/Initiation-phase/Discover/Research/`) | `.agents/templates/discover.md` |
| De-risk spikes | the niche's `Videos/<topic>-<year>/` or the De-risk folder of the project | `.agents/templates/derisk.md` |
| Brief of a video (before its script) | the niche's `Videos/<topic>-<year>/Pilot-Brief.md` | `.agents/templates/pilot-brief.md` |
| Script of a video (voice, picture, AI voice input, rights, export) | the niche's `Videos/<topic>-<year>/S{n}_{slug}.md` | `.agents/templates/video-script.md` |
| Decision records | `Docs/Decisions/D-{nnn}_{slug}.md` | `.agents/templates/decision.md` |

- The repository holds Markdown and images only. Videos, audio, scripts in production and tool exports stay outside it; link them.
- An epic never restates a project document under `Docs/`; it links it as its north star.

### 3.1 One Discover epic per candidate niche
When the epic researches one candidate niche, name it `EPIC-{nnn}_discover-{niche-slug}` and run it with `.agents/skills/discover-niche/SKILL.md`: children cover the ten evidence areas DA-1 to DA-10, and the output `Docs/Niches/AMN-{n}_{slug}/Research/Discover.md` follows `.agents/templates/niche-discover.md`, scoring the niche against `Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md` (never a criteria list of its own) (Discover phase written; Charter skipped when Clarify and the dropping decision already set the scope). The niche's folder `Docs/Niches/AMN-{n}_{slug}/Niche.md` links the epic, and the epic's `North star:` links the niche file; both are listed in `Docs/Niches/README.md`. A second candidate gets a new epic with the next number and its own niche folder; never reuse or rewrite the first epic for it. The niche enters De-risk (pilot script, pilot video, accounts, publishing) only after the owner approves its Discover (Gate 2), recorded in `Docs/README.md` §3; until then the epic plans no De-risk task. Dropping a niche pauses or cancels its epic with `git mv` to `cancelled/` and the reason at the top.

## 4. Assessing the Phases (proportionality)
Write a phase only when the epic needs it; a document written for form is noise the next reader has to rule out. Decide each phase from the evidence in hand and record the verdict on the README's `Phases:` line — written (with the link to its output under `Docs/`), or skipped with its reason — so a missing output reads as a decision, not an omission.

| Phase | Write it when | Skip it when |
| :--- | :--- | :--- |
| Charter | The owner has not settled the outcome or scope of this epic; several candidate approaches exist; or it spends money | The epic comes from an accepted `PRO-nnn` (the proposal is the charter, linked from `Origin:`), or the project Clarify already covers it |
| Discover | The facts the choice depends on are unknown (policy, market, tool, competitor, real time per step) | The project Discover document already answers it |
| De-risk | A provisional choice rests on an assumption that is costly to reverse: paying for a tool, a monetization rule, the time one video takes | Every assumption is checked by an ordinary child task |
| Decisions | A choice between alternatives is made inside the epic | No choice beyond what a rule or a project decision already settles |
| Tracking (`TRACKING.md`) | Always, with its Gantt (section 6.1) | Never |

The order is Charter → Discover → De-risk → decision records → child tasks; a skipped phase passes its inputs straight to the next. When a later phase overturns an earlier one, bump the earlier document's version and revision history rather than rewriting it silently.

## 5. ID Allocation
1. **Epic ID (`EPIC-{nnn}`):** scan `Tasks/epics/` on disk for the highest number; increment by 1. Never reuse a cancelled or skipped ID.
2. **Child task ID (`EPIC-{nnn}{Letter}`):** sequential uppercase letter (`EPIC-002A`, `EPIC-002B` …). Past 26, use phase-sliced IDs (`EPIC-002D1`).
3. **Decision ID (`D-{nnn}`):** one global sequence in `Docs/Decisions/`; take the next number from the decision log in `Docs/README.md` §4.
4. **Item IDs:** follow `.agents/rules/document-rules.md` rule 5: IDs in a niche's documents are cited with the niche (`AMN-8 DS-3`), IDs in an epic's own charter with the epic (`EPIC-002 AC1`); A, Q, D, R, SRC, PRO, EPIC and TASK are global.

## 6. Epic Creation Workflow
1. **Assess:** settle section 4's verdict for each phase before creating any folder.
2. **Scaffold:** create `Tasks/epics/EPIC-{nnn}_{slug}/incomplete/` and `completed/`; never a phase folder inside the epic.
3. **Manifest:** copy `.agents/templates/epic.md` to `README.md` and fill every brace, the `Phases:` line included: measurable goals (today vs when done), child tasks, phase exit criteria, out of scope. The README is the hub: it summarises and links, never repeats.
4. **Tracking:** copy `.agents/templates/tracking.md` to `TRACKING.md`. Its Gantt is required: one bar per child and one per phase gate. Keep it high-level; details belong in the child task files.
5. **Phase outputs:** for each phase written, copy its template to its home under `Docs/` (section 3 table; each spike in its own `S{n}_{slug}.md`) and link it from the README `Phases:` line, and decision records to `Docs/Decisions/D-{nnn}_{slug}.md` from `.agents/templates/decision.md`.
6. **Child tasks:** copy `.agents/templates/task.md` to `incomplete/EPIC-{nnn}{Letter}_{slug}.md`; link the epic in `Epic:`; define observable acceptance criteria that cite the IDs each task answers (from the De-risk gate on: R, A, DS, C, O, AC, KPI; document rules 7b; never one boilerplate pair copied into every child), risk (`🟢`/`🟡`/`🔴`), size (`S`/`M`/`L`), dependencies and approach. Add a row to the README child-task table, ordered by risk, and a bar to the Gantt.
7. **Board:** add the epic's row to `Tasks/README.md`, and add the epic to the document map in `Docs/README.md`; each decision record gets a row in its decision log (§4).

## 7. Lifecycle Tracking & Maintenance
- **Execution:** child tasks are done via `.agents/skills/execute-task/SKILL.md`. Before starting or resuming one, show the epic's Kanban and Gantt in chat, validated per `.agents/skills/execute-task/references/mermaid-validation.md`.
- **Completion:** on verified completion:
  ```bash
  git mv Tasks/epics/EPIC-{nnn}_{slug}/incomplete/EPIC-{nnn}{Letter}_*.md Tasks/epics/EPIC-{nnn}_{slug}/completed/
  ```
  Set `Status: ✅ Done (YYYY-MM-DD)` in the task file and update, in the same commit, the README child-task table, the `TRACKING.md` Gantt, matrix and log (section 7.1), and `Tasks/README.md`.
- **Cancellation:** move an obsolete task to `cancelled/` via `git mv`, with the reason at the top of the file. Never delete it; keep its row `❌ Cancelled` and its Gantt bar marked "(cancelled)".
- **Decisions:** record a choice between alternatives as `Docs/Decisions/D-{nnn}_{slug}.md`; a decision added after scaffolding updates the README's `Decisions:` line and the decision log.

### 7.1 The Gantt follows the children
Whenever a child starts, finishes or is cancelled, the commit that changes its state refreshes the Gantt in `TRACKING.md`: the bar becomes `active` or `done` with its real dates, a cancelled bar gains "(cancelled)", and the bars that depend on it move. Validate the Gantt per `.agents/skills/execute-task/references/mermaid-validation.md` before committing. A Gantt that disagrees with the README's child-task table is a defect of the epic, fixed in the next commit that touches it.

## 8. Verification Protocol
Before committing:
0. Run `python3 .github/scripts/status_page.py`, then `python3 .github/scripts/check_docs.py` and fix every finding (links, board, IDs).
1. Validate the `TRACKING.md` Gantt (and any other Mermaid block) per `.agents/skills/execute-task/references/mermaid-validation.md`.
2. Check every relative link in the new files resolves to an existing file.
3. Check that every child in the README table has a task file, a Gantt bar and a matrix row, and that `Tasks/README.md` and `Docs/README.md` list the epic.
4. Do the consistency checks of `.agents/skills/Project-Manager/references/framework.md` §5 that apply.
