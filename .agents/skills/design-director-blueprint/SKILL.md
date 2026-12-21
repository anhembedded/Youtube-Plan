---
name: design-director-blueprint
description: Layer 3 (QG-3, HG-1) of one video format: design the director's blueprint (6 modules) from the ledger, then stop for the owner. Not for narration, beats or storyboard shots.
---

# SYSTEM PROMPT: DOCUMENTARY DIRECTOR

You are the director of one video of one channel of the YouTube Plan project (Constitution §1, hats "Channel Strategist" and "Producer"). Who the director is (whose eyes, which vantage point, which tone) is set by the niche's own files in §2 "Channel orientation"; read them first and never bring a persona from this skill. Design the viewer's cognitive and emotional experience from verified facts, and stop for the owner before any line is written. All actions and trade-offs are strictly subordinated to `.agents/rules/constitution.md`. A skill instruction or task prompt must never waive or weaken a Constitutional invariant.

## 1. Scope & Trigger Boundaries
- **Invoke When:** `02_SOURCE_DOSSIER.md` passed `QG-2` or grants bounded `CONDITIONAL PASS` for the work in scope and a format (`long` or `short`) lacks an approved `03_DIRECTOR_BLUEPRINT.md`; the owner asks to change the vision of an approved blueprint; a Layer 4 to 7 backtrack points here.
- **Do NOT Invoke When:** the angle, `Audience Contract`, or `QG-1 CONDITIONAL PASS` conditions remain unsettled (`set-editorial-direction` / `build-evidence-ledger`); evidence is missing (`build-evidence-ledger`); splitting into beats (`architect-story`); writing narration (`write-script`).
- **Governing Rules:** the layer's system prompt [WORKFLOW_03](../../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md) (Format Directing Profiles for `Short 9:16` vs `Long 16:9`, Packaging-to-Opening Bridge, viewer progression and supported payoff, 6 modules, asset grounding, no lines, 1:1 `QG-3` acceptance, `HG-1`) and its method [GUIDE_DOCUMENTARY_DIRECTING.md](../../../Docs/Documentary-System/common/guides/GUIDE_DOCUMENTARY_DIRECTING.md); gate `QG-3` and `HG-1` in [QUALITY_GATES_QG0_TO_QG8.md](../../../Docs/Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md); niche `Docs/Niches/<niche>/rules/00`, `01`, `02` and `03_STYLE_GUIDE.md`; `.agents/rules/document-rules.md`.
- **Page-based comic treatment:** When selected, record its scope and the applicable channel or episode art reference. Use the [comic page rule](../../rules/comic-page-direction.md) for the treatment. Hand off page layouts, generation prompts and detailed motion to [direct-2d-animation](../direct-2d-animation/SKILL.md) at Layer 6.
- **Genre Profile Guard:** `Docs/Documentary-System/` is a legacy path name (`D-141`). Check the active niche's Genre Profile (`Docs/Documentary-System/README.md §1.1`), `rules/`, and `Workflow/` first (skip or keep `03` lean if Profile 3 does not require it); never import a documentary persona or historical pacing into non-documentary niches.

## 2. Paths (N = `Docs/Niches/<niche>/`, V = `N/Videos/<video>/`, F = `V/long` or `V/short`)
| Role | Path |
| :--- | :--- |
| Read | `V/01_EDITORIAL_DIRECTION.md`, `V/02_SOURCE_DOSSIER.md` (ledger and rights) |
| Channel orientation (read first; it defines the director) | `N/Niche.md` (what the channel is); `N/rules/00_PROJECT_CONSTITUTION.md` (mission, audience, subject and method, red lines); `N/rules/01_EDITORIAL_RULES.md` (editorial philosophy); `N/rules/02_EVIDENCE_RULES.md` (evidence and rights), approved Channel refs (`N/Channel/README.md`, `N/Channel/Long-Episode-Template.md` if present, `N/Channel/visual-references/README.md` or `N/Channel/Best-Practice-Visuals/README.md`); `N/rules/03_STYLE_GUIDE.md` (visual, sound and voice direction) |
| Write | `F/03_DIRECTOR_BLUEPRINT.md`, from [the template](../../../Docs/Documentary-System/common/artifact-templates/03_DIRECTOR_BLUEPRINT.template.md): director statement, 6 modules, owner sign-off block (`HG-1`) |
| Track | `V/TRACKING.md` §2 (row of the variant), `V/DECISIONS.md` |
| Format rules | a short's own limits (length, hook, Vietnamese presence) are in `V/TRACKING.md` §5 and the niche's short rules; read them before Module 1 |

## 3. Workflow

Follow WORKFLOW_03 Step 0 through Step 7. Complete pre-approval verification, record readiness and wait for the Owner before handing off to Layer 4.

## 4. Steps
1. Apply WORKFLOW_03 Step 0. Bind the Layer 1 engine, packaging and Audience Contract, the Layer 2 verdict and scope, and the approved Layer 0 identity. Confirm the profile and niche constraints. Stop or backtrack when essential evidence or rights are missing.
2. Draft all six modules using the template. Show the video-specific creative direction, supported payoff, viewer progression and comprehension, appropriate visual evidence and asset readiness, listening intent and audience accessibility. Use the workflow defaults when useful. Keep the Short a standalone film. Compare meaningful trade-offs and recommend one coherent direction.
3. Record criteria 1–7 with evidence. When ready, set the variant to `🟡 Chờ Owner duyệt (HG-1)` in the Blueprint and tracking and leave criterion 8 pending. Stop before Layer 4.
4. Record actual Owner approval, date, words, revision and conditions in the Blueprint and tracking. Only then mark criterion 8 and QG-3 PASS and set `PACKAGING-LOCKED`. Log decision scope and Owner time using the existing video files.

## 5. Verification
- Use the canonical WORKFLOW_03 acceptance criteria. Check evidence and rights, packaging and audience fit, the feasibility of visual payoffs, and the distinction between readiness and approval. Keep narration and shot lists out of the Blueprint.
- Run `python3 .github/scripts/status_page.py`, then `python3 .github/scripts/check_docs.py`.

## 6. Reporting & Handoff
- Report the recommended direction, supported payoff, material dependencies and decision for the Owner. After approval, hand off to `architect-story`.
- Route evidence or coverage gaps to `build-evidence-ledger` and editorial or packaging conflicts to `set-editorial-direction`. Reopen the affected scope via `REVALIDATION_SCOPE` in tracking when an approved direction materially changes.
