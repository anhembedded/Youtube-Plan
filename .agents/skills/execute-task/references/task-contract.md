# Executable Task Contract — Planner, Executor, Reviewer

Canonical reference for classifying, preparing, executing and reviewing tasks under `Tasks/` (`.agents/templates/task.md`). Referenced by `.agents/skills/create-epic/SKILL.md`, `.agents/skills/execute-task/SKILL.md` and `.github/scripts/check_docs.py`. All rules remain subordinated to `.agents/rules/constitution.md`.

## 1. Operating Model: Planner – Executor – Reviewer

| Role | Responsibility | Entry condition | Output |
| :--- | :--- | :--- | :--- |
| **Planner** | Analyze context, decompose `PRB-n` and `CR-n`, sequence `Research` and `Design` before `Execution`, resolve options (`OPT-x`) within authority (or stop for Tier C), author the Executable Task Contract | Approved scope (`Clarify`, `PRO-nnn`, `D-nnn` or epic) | Task file passing Definition of Ready (`Readiness: Ready`) or explicitly marked `Draft` / `Blocked` |
| **Executor** | Verify DoR at entry, read `Authoritative` required inputs at their specified sections and baselines, execute the locked `Selected solution` and `Execution plan` step by step within `Scope`, record evidence in the `Verification matrix` | `Readiness: Ready` (and all 7 DoR gates met for `Execution` tasks) | Verified deliverables, filled `Verification matrix`, updated board/Gantt |
| **Reviewer** | Audit deliverables in an independent context (no shared conversation bias; Framework §8 rule 1, D-015, D-070) against acceptance criteria, authoritative briefs/specs and platform policies | Executor technical checks pass | Review verdict and defect triage (Execution defect → Executor; Design/Contract defect → Planner) |

## 2. Task Classification (Three Axes + Size and Risk Separation)

Every new or upgraded task declares three classification headers in addition to `Status`, `Risk` and `Size`:

1. **`Task type:`**
   - `Research` — gather primary facts, measure baselines, run spikes (`S-n`), decompose problems (`PRB-n`), define evaluation criteria (`CR-n`) and survey candidates (`SL-n`).
   - `Design` — evaluate options (`OPT-x`) against `CR-n`, lock an architecture, blueprint, specification or decision record (`D-nnn`), and prepare downstream `Execution` contracts.
   - `Execution` — deterministically implement a locked solution (code, script, storyboard, build, document update) under a `Ready` contract.
   - `Review` — independent audit (gate review, Layer 7 pre-production review, D-070 code/design review, rendered video review) in a fresh context.
2. **`Reasoning demand:`** `Low` / `Medium` / `High`
   - Measures cognitive ambiguity, multi-variable trade-off synthesis and open-ended judgment required to do the task.
   - **Orthogonal to `Size` and `Risk`:**
     - `Size` (`S` / `M` / `L`) measures work volume (files, scenes or items touched). A large batch update (`Size: L`) has `Reasoning demand: Low` once its rule and steps are locked; a one-page architectural decision (`Size: S`) has `Reasoning demand: High`.
     - `Risk` (`🟢` / `🟡` / `🔴`) measures failure blast radius (policy violation, regression, irreversible cost). A high-risk production step (`Risk: 🔴`) can have `Reasoning demand: Low` or `Medium` when its inputs, steps, invariants and verification checks are fully locked in the contract.
   - **Model-agnostic rule:** Never hardcode specific AI model names (e.g. Claude, GPT, Gemini versions) in any task, epic, template or rule. Route work by `Task type` and `Reasoning demand`.
3. **`Readiness:`** `Draft` / `Ready` / `Blocked`
   - `Draft` — contract incomplete, upstream research/design still open, or DoR not yet met.
   - `Ready` — satisfies all Definition of Ready gates below; safe for handoff to the Executor.
   - `Blocked` — waiting on an upstream task, external artifact, owner Tier C decision (`Q-nnn`, `D-nnn`), or a triggered stop condition recorded in `## Resume`.

## 3. Definition of Ready (DoR) for Execution Tasks

An `Execution` task may be marked `Readiness: Ready` and handed to an Executor **only** when all seven gates hold:

| Gate | Requirement | Where in `task.md` |
| :--- | :--- | :--- |
| **DoR-1: Required inputs** | Exact file paths, sections/scope to read, role (`Authoritative` vs `Reference`), and baseline metric or effective version/hash; no `TODO` | `### 1.3 Required inputs` (4-column table) |
| **DoR-2: Bounded scope** | Explicit `In-scope`, `Out-of-scope`, and `Invariants to preserve` (constraints and existing behavior that must not change) | `### 1.4 Scope` |
| **DoR-3: Locked solution** | Chosen approach/option, rationale, and authority/decision reference (`D-nnn`, `PRO-nnn`, approved brief/spec, or Tier A/B authority) | `### 4.1 Selected solution` |
| **DoR-4: Decisions resolved** | Zero open Tier C choices, zero unresolved `Q-nnn`, and zero `TODO` or "choose during execution" forks left inside the selected solution | `### 4.1 Selected solution` |
| **DoR-5: Execution plan** | Ordered steps naming `Step`, `Target file or object`, `Action`, and `Expected result` | `### 4.2 Execution plan` (4-column table) |
| **DoR-6: Exception & stop rules** | Pre-authorized `Conditional handling` branches and mandatory `Stop conditions` | `### 4.3 Conditional handling and stop conditions` |
| **DoR-7: Verification matrix** | Every acceptance criterion (`## 3`) mapped to a 5-column row (`AC`, `Check method`, `Expected result`, `Evidence`, `Actual result`) plus `Independent review` status | `## 3. Acceptance criteria` & `## 6. Verification` |

**Hard rule:** An `Execution` task that fails any DoR gate stays `Draft` or `Blocked` and must not enter `🟡 In progress`.

## 4. Executor Constraints & Stop Conditions

When executing a `Ready` task via `.agents/skills/execute-task/SKILL.md`, the Executor must:
1. **Verify DoR first:** Check all 7 DoR gates before editing any file. If a gate is missing or contradicted by disk state, stop before changing files.
2. **Read authoritative inputs first:** Open every `Authoritative` path and section in `### 1.3` and verify its baseline/version matches.
3. **Never re-design or expand scope:** Do not re-open option analysis (`OPT-x`), change the locked solution, edit `## 3. Acceptance criteria`, touch out-of-scope files, or alter locked decisions (`D-nnn`) and upstream artifacts.
4. **Apply only pre-authorized conditional handling:** Follow `### 4.3 Conditional handling` for anticipated branches.
5. **Halt on stop conditions:** Stop immediately, record evidence in `## Resume`, set `Readiness: Blocked`, and report whenever:
   - An authoritative input is missing or its version/baseline contradicts the contract.
   - Concrete evidence proves the locked solution cannot meet an acceptance criterion or breaks a preserved invariant.
   - Any step requires an unapproved Tier C action (spending money, new tool/platform, publishing, non-CC0/PD third-party asset, scope/AC change).
   - A test or `check_docs.py` failure originates outside the task's `In-scope` boundary and cannot be fixed within the contract.

## 5. Technical Verification vs. Independent Review & Defect Routing

- **Executor technical verification:** The Executor runs every check method in `## 6. Verification`, records the dated evidence and `Pass` / `Fail` in `Actual result`, and runs `status_page.py` and `check_docs.py`.
- **Independent review:** Required before owner gates (Framework §8 rule 1, D-015), on `vidkit` design/code changes (D-070), and at video quality gates (`review-preproduction`, `review-video`). Must be performed by a fresh context (or a dedicated `Task type: Review` task), **never self-certified by the Executor**.
- **Defect triage by root cause:**
  - **Execution defect** (implementation deviated from the locked contract, missed a step, introduced a syntax/link/test bug while the contract design remains valid) → return to **Executor** to fix against the same contract (`Readiness: Ready`).
  - **Design / Contract defect** (the locked solution itself is flawed, inputs or constraints were mis-specified, or an acceptance criterion is unreachable under the chosen design) → downgrade `Readiness` to `Draft` or `Blocked`, record the evidence in `## Resume`, and return to **Planner** to revise the contract or decision record.

## 6. Template Elasticity & Progressive Backward Compatibility

- **Elasticity by Task Type:**
  - `Execution` (`Ready`): Full DoR contract required (`### 1.3`, `### 1.4`, `## 3`, `### 4.1`, `### 4.2`, `### 4.3`, `## 5`, `## 6`). If `PRB-n` and `CR-n` were defined in an upstream Discover/Design doc, `### 1.2` and `## 2` may cite those upstream IDs in one compact row instead of repeating the full survey.
  - `Research` / `Design`: Focus on `### 1.2 Core problems (PRB-n)`, `## 2. Evaluation criteria (CR-n)`, option evaluation (`SL-n`, `OPT-x`) in `### 4.1`, and research/design steps in `### 4.2`.
  - `Review`: List target artifacts and review rubric as `Authoritative` inputs in `### 1.3`, invariants in `### 1.4`, verification matrix in `## 6`, and defect triage (Executor vs Planner) in `## Notes`.
- **Backward Compatibility & Progressive Migration:**
  - Legacy tasks created before this contract (lacking `**Task type:**`, `**Reasoning demand:**`, `**Readiness:**`) remain valid without bulk rewriting.
  - **Migration trigger:** Every newly created task, and any existing open task (`🔵 Backlog` or `🟡 In progress`) when resumed, re-scoped, or handed to an Executor, must be upgraded to the Executable Task Contract header and DoR sections before execution proceeds.
  - **Mechanical guard vs. real quality:** `.github/scripts/check_docs.py` verifies structural presence of contract fields on `Execution` tasks marked `Ready`; structural green never proves design soundness or content quality (Constitution invariant 4).
