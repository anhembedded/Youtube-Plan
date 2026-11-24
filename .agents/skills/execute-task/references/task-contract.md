# Executable Task Contract — Planner, Executor, Reviewer

Canonical reference for classifying, preparing, executing and reviewing tasks under `Tasks/` (`.agents/templates/task.md`). Referenced by `.agents/skills/create-epic/SKILL.md`, `.agents/skills/execute-task/SKILL.md` and `.github/scripts/check_docs.py`. All rules remain subordinated to `.agents/rules/constitution.md`.

## 1. Operating Model: Planner – Executor – Reviewer

| Role | Responsibility | Entry condition | Output |
| :--- | :--- | :--- | :--- |
| **Planner** | Read broad project context (`Docs/README.md`, rules, decisions), decompose `PRB-n` and `CR-n`, sequence `Research` and `Design` before `Execution`, resolve options (`OPT-x`) within authority (or stop for Tier C), inline applicable rules and exact anchors into a self-contained Executable Task Contract | Approved scope (`Clarify`, `PRO-nnn`, `D-nnn` or epic) | Task file passing Definition of Ready (`Readiness: Ready`) or explicitly marked `Draft` / `Blocked` |
| **Executor** | Verify DoR at entry, load **only** the task file and the exact `### 1.3 Required inputs` sections (Strict Input Allowlist), execute the locked `Selected solution` and `Execution plan` step by step within `Scope`, run deterministic checks (`--diff` during steps, full guard at close), record evidence in the `Verification matrix` | `Readiness: Ready` (and all 7 DoR gates met for `Execution` tasks) | Verified deliverables, filled `Verification matrix`, updated board/Gantt |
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

## 3. Definition of Ready (DoR) & AI-Native Optimization Gates

An `Execution` task may be marked `Readiness: Ready` and handed to an Executor **only** when all seven gates hold:

| Gate | Requirement (AI-Optimized for Zero-Hop Execution) | Where in `task.md` |
| :--- | :--- | :--- |
| **DoR-1: Localized required inputs** | Exact file paths, **exact section heading (`§x.y`), symbol (`Class.method`) or line range (`#Lxx-Lyy`)**, role (`Authoritative` vs `Reference`), and baseline/version; no `TODO`. Prevents multi-hop search and context bloat | `### 1.3 Required inputs` (4-column table) |
| **DoR-2: Bounded scope & pre-baked invariants** | Explicit `In-scope`, `Out-of-scope`, and **inlined `Invariants to preserve`** (the exact project/code rules that apply to the target files, so the Executor never chases multiple rule docs) | `### 1.4 Scope` |
| **DoR-3: Locked solution** | Chosen approach/option, rationale, and authority/decision reference (`D-nnn`, `PRO-nnn`, approved brief/spec, or Tier A/B authority) | `### 4.1 Selected solution` |
| **DoR-4: Decisions resolved** | Zero open Tier C choices, zero unresolved `Q-nnn`, and zero `TODO` or "choose during execution" forks left inside the selected solution | `### 4.1 Selected solution` |
| **DoR-5: Localized execution plan** | Ordered steps naming `Step`, exact `Target file or object` (path + symbol/section), concrete `Action`, and observable `Expected result` | `### 4.2 Execution plan` (4-column table) |
| **DoR-6: Exception & stop rules** | Pre-authorized `Conditional handling` branches and mandatory `Stop conditions` | `### 4.3 Conditional handling and stop conditions` |
| **DoR-7: Runnable verification matrix** | Every acceptance criterion (`## 3`) mapped to a 5-column row (`AC`, `Check method`, `Expected result`, `Evidence`, `Actual result`) where `Check method` contains an **exact runnable command in backticks** (`` `...` ``) or deterministic check, plus `Independent review` status | `## 3. Acceptance criteria` & `## 6. Verification` |

**Hard rule:** An `Execution` task that fails any DoR gate stays `Draft` or `Blocked` and must not enter `🟡 In progress`.

## 4. AI-Native Executor Protocol (Minimal Context & Zero Ceremony)

When executing a `Ready` `Execution` task via `.agents/skills/execute-task/SKILL.md`, the Executor optimizes token budget, tool turns and attention focus:
1. **Strict Input Allowlist (No Context Pollution):** Read the task file first. Load **only** the files and sections listed in `### 1.3 Required inputs`. Do **not** preload `Docs/README.md` (643+ lines) or unrelated project files at task start; read `Docs/README.md` or `Tasks/README.md` only at step 7 (Close) if the task updates a board or index row.
2. **Zero Pre-Work Ceremony:** For `Ready` `Execution` tasks, skip rendering the Epic Gantt via `mmdc`/Puppeteer into chat before starting work. Update `TRACKING.md` and validate changed Mermaid blocks once before committing.
3. **Verify DoR & Baselines First:** Confirm all 7 DoR gates and verify that each `Authoritative` input matches its declared baseline/version.
4. **Never Re-Design or Expand Scope:** Follow `### 4.1 Selected solution` and `### 4.2 Execution plan` in sequence. Do not re-open option analysis (`OPT-x`), edit `## 3. Acceptance criteria`, touch out-of-scope files, or alter locked decisions (`D-nnn`) and upstream artifacts.
5. **Fast Iterative Guard (`--diff`):** During step-by-step verification, run `python3 .github/scripts/check_docs.py --diff` (checks only modified files in `< 0.5 s`). Run `status_page.py` and the full `check_docs.py` once at task completion.
6. **Halt on Stop Conditions:** Apply only pre-authorized branches in `### 4.3 Conditional handling`. Stop immediately, record evidence in `## Resume`, set `Readiness: Blocked`, and report whenever:
   - An authoritative input is missing or its version/baseline contradicts the contract.
   - Concrete evidence proves the locked solution cannot meet an acceptance criterion or breaks a preserved invariant.
   - Any step requires an unapproved Tier C action (spending money, new tool/platform, publishing, non-CC0/PD third-party asset, scope/AC change).
   - A test or `check_docs.py` failure originates outside `In-scope` and cannot be fixed within the contract.

## 5. Technical Verification vs. Independent Review & Defect Routing

- **Executor technical verification:** The Executor runs every backticked command / check method in `## 6. Verification`, records the dated evidence and `Pass` / `Fail` in `Actual result`, and runs `status_page.py` and `check_docs.py`.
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
