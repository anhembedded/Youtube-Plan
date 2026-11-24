---
description: The format of a standalone task (Tasks/backlog/TASK-nnn_slug.md) or an epic child task (incomplete/EPIC-nnnA_slug.md) as an AI-optimized Executable Task Contract (Planner – Executor – Reviewer). Copy it, fill every brace, delete this front matter and instructional comments.
---

# {task id} — {the outcome, not the activity}

<!-- TASK-nnn for a standalone task, EPIC-nnnA for an epic child. Choose one value for status, task type, reasoning demand, readiness, risk and size. Never hardcode specific AI model names. Remove optional fields that do not apply. Keep project/task prose free of AI-layer words (Constitution, Tier A/B/C, skill, hat, singular "invariant" — use "owner decision" and plural "invariants"). Contract rules: .agents/skills/execute-task/references/task-contract.md. Done through .agents/skills/execute-task/SKILL.md. -->
**Status:** {🔵 Backlog / 🟡 In progress / ✅ Done (YYYY-MM-DD) / ❌ Cancelled (YYYY-MM-DD; reason)}
**Task type:** {Research / Design / Execution / Review}
**Reasoning demand:** {Low / Medium / High} — {why: cognitive complexity and ambiguity, distinct from Size and Risk}
**Readiness:** {Draft / Ready / Blocked} — {DoR check summary, or blocker ID when Blocked}
**Priority:** {optional, standalone only: P1 / P2 / P3}
**Board:** {standalone only: the one line Tasks/README.md shows — the outcome while open, the result once Done. An epic child has none: its epic README row is its board.}
**Source:** {who asked, when — the owner's words quoted once, then translated}
**Risk:** {🟢 / 🟡 / 🔴} — {what could go wrong, one line}
**Size:** {S / M / L} — {why, one line}
**Epic (optional):** {link to the parent epic README}
**Gate (optional):** {the project gate this task serves: Clarify / Discover / De-risk / Plan / Implement / Validate}
**Depends on:** {task or decision links and what must be ready, or None}

---

## 1. Context and problem

### 1.1 Context
{The real situation with evidence: a link, a quoted source with the date checked, the owner's answer. Why now.}

### 1.2 Core problems (PRB-1, PRB-2...)
<!-- Rule 12a: Never name or pre-bake tools/solutions in the problem statement. State the obstacles, hurdles, constraints, and risks without jumping to tools. Give each problem a permanent ID: PRB-1, PRB-2... For an Execution task whose PRB-n lives in an upstream Discover/Design doc, cite the upstream PRB-n in one row. -->
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | {Specific hurdle or pain} | {Technical obstacle or root cause} | {R-n, C-n, A-n} |

### 1.3 Required inputs
<!-- DoR-1 (Strict Input Allowlist): The executor reads ONLY this task file and the inputs listed here. Distinguish Authoritative (binding specification, decision record, brief, schema) from Reference (background context, prior example). State the exact section heading (§x.y), symbol (Class.method) or line range (#Lxx-Lyy) and baseline metric or effective version so the executor needs zero exploratory grep/search calls. -->
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| {exact relative link or repo path} | {exact heading §x.y, symbol Class.method, or line range #L10-L50} | {Authoritative / Reference} | {version, date, hash, or measured baseline} |

### 1.4 Scope
<!-- DoR-2 (Pre-baked Invariants): Bound the task tightly and inline all applicable project/code rules directly into "Invariants to preserve" (e.g. table column limits, function length limits, golden frame parity) so the executor never has to chase external rule files. Use plural "invariants" in prose. -->
- **In-scope:** {exact files, symbols, sections or deliverables this task will create or change}
- **Out-of-scope:** {adjacent work deliberately excluded, and where it lives instead}
- **Invariants to preserve:** {inlined rules, existing behaviors, interfaces, locked decisions, or golden outputs that must remain unchanged}

## 2. Evaluation criteria (CR-1, CR-2...)
<!-- Define measurable criteria with permanent IDs before surveying solutions. For an Execution task whose CR-n is already locked upstream, cite the upstream CR-n in one compact row. -->
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | {Measurable criterion} | {Target metric and scale} | {PRB-n} |

## 3. Acceptance criteria
<!-- The observable deliverables of this specific task, numbered 1, 2, 3... From the De-risk gate on, each criterion cites the IDs it answers (R, A, DS, C, O, AC, KPI, PB): document rules 7b. A task that produces a script, visuals, a video or a publish step has as criterion 1 its brief (Pilot-Brief.md or 01_EDITORIAL_DIRECTION.md). -->
- [ ] 1. {An observable outcome: a document section filled, a decision recorded, a number measured.}
- [ ] 2. {A boundary or failure outcome; omit if not applicable.}

## 4. Approach

### 4.1 Selected solution
<!-- DoR-3 & DoR-4: For Research/Design tasks, survey solution candidates (SL-01, SL-02...) and compare options (OPT-A, OPT-B...) against CR-n; list owner choices as waiting (Readiness: Draft or Blocked). For a Ready Execution task, state the single locked solution, why it was chosen, and the decision or authority reference (e.g. D-nnn, PRO-nnn, approved brief/spec); leave no open choices or TODOs for the executor. -->
- **Locked option / approach:** {the chosen solution, or candidate options OPT-A/OPT-B for Research/Design}
- **Rationale:** {why this option satisfies CR-n and preserves invariants}
- **Decision / authority reference:** {link to D-nnn, PRO-nnn, approved brief/spec, or project rule settling this choice}

### 4.2 Execution plan
<!-- DoR-5: Ordered, deterministic steps naming exact file path and symbol/section so the executor applies each change in 1 tool call without re-planning. -->
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | {exact path + symbol or section} | {concrete transformation or check} | {observable intermediate state} |

### 4.3 Conditional handling and stop conditions
<!-- DoR-6: Pre-authorize allowed exception branches and define hard stop triggers. -->
- **Conditional handling:** {pre-authorized fallback if a known condition occurs, or "None — any deviation triggers a stop condition."}
- **Stop conditions:** {when the executor must halt immediately, record in Resume, and report: e.g. authoritative input missing or baseline mismatch, locked solution breaks a preserved condition or acceptance criterion, unapproved owner decision needed, or out-of-scope failure}

## 5. Output
| File or place | Change |
| :--- | :--- |
| {path, or an outside place such as the YouTube channel, by name} | {what, and why} |

## 6. Verification
<!-- DoR-7: Every acceptance criterion in section 3 has a row here (at most 5 columns: document rule 14). For a Ready Execution task, Check method MUST include an exact runnable command in backticks (`...`) or deterministic check; Evidence and Actual result are filled during execution (write "Not done" until checked). Separate the executor's technical checks from independent review. -->
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | {exact command in backticks e.g. `python3 .github/scripts/check_docs.py --diff` or deterministic check} | {pass threshold or observable output} | {dated link, command output, or Not done} | {Pass / Fail / Not done} |
| 2 | {exact command in backticks e.g. `python3 tools/vidkit/run_tests.py` or deterministic check} | {pass threshold or observable output} | {dated link, command output, or Not done} | {Pass / Fail / Not done} |

- **Independent review:** {Not required / Pending fresh reviewer context / Completed (link to review record) — never self-certified by the executor. Triage defects as Execution defect (return to Executor) or Design defect (return to Planner).}

## Notes (written when done)
{What was found, the decisions taken, the evidence for each criterion with its date, and the real delivery state.}

## Resume (optional; while unfinished)
{The last verified result, the unchecked criteria, any blocker (execution vs design defect) and what releases it, and the next action. Remove once resolved.}
