# Project Framework — how this project is run

The steps the project follows and the rules for moving work between them. It applies the owner's project-management framework
(Clarify, Discover, De-risk, Plan, Implement, Validate) to the YouTube Plan project. Gate definitions and exit criteria will live in
[Approach §5](../../../../Docs/Project-Management/Initiation-phase/Approach.md#5-gates-and-exit-criteria); this file adds only the mapping and the working rules.
Terms are defined in [Vocabulary](../../../../Docs/VOCABULARY/README.md). Status, registers and approvals are in [Docs/README.md](../../../../Docs/README.md).

Source of the framework: [Docs/Project-Process](../../../../Docs/Project-Process/Guide/Thinking%20New%20project.md).
The repository layout and the decision process were accepted in [PRO-001](../../../../Tasks/proposal/PRO-001.md).

## 1. Steps and gates

| Gate | Step | Question it answers | Who or what answers it | Evidence of passing |
|------|------|---------------------|------------------------|---------------------|
| 1 | Clarify | Why, what, scope, constraints, done? | The owner | Approach §5, Gate 1 |
| 2 | Discover | What is true out there? | Research: YouTube policies, competitor channels, niche and language data, tool prices, the owner's real time | Approach §5, Gate 2 |
| 3 | De-risk | Which assumption could sink the project, and does it hold? | A time-boxed spike, e.g. a pilot video from story to upload | Approach §5, Gate 3 |
| 4 | Plan | Who does what, in what order? | The owner, from Gate 3 evidence | Approach §5, Gate 4 |
| 5 | Implement | Does each increment work? | Measurement against the quality checklist and channel analytics | Approach §5, Gate 5 |
| 6 | Validate | Did we meet the acceptance criteria? | Results against Clarify §6 | Approach §5, Gate 6 |

A gate is passed only when its exit criterion is met and the evidence is linked in the index. Merged work does not pass a gate.

**Gates per niche.** Gates 2 and 3 are passed per candidate niche, not once for the project. A gate passed for one niche (e.g. AMN-1, 2026-11-02) never carries over to another. Each niche goes: its own Discover epic, all sections of its `Niche.md` filled, the owner's Gate 2 approval recorded in `Docs/README.md` §3, and only then De-risk work (pilot script, pilot video, accounts, publishing). Two niches may share De-risk conditions for a fair comparison, but each enters De-risk through its own Gate 2.

**Locate the gate before planning.** Before proposing any plan or list of next steps, name the current gate of the project and of the niche concerned, and its exit criterion. List only that gate's work in detail; work of a later gate appears in one line, after the gate that unlocks it ("after Gate 2: …"). An urge for speed (the owner wants fast proof) shortens the work inside a gate, never the order of gates.

## 2. Triage a `TODO` or an open question

Ask where the answer comes from.

| The answer is in... | Phase | Tag |
|---------------------|------|-----|
| a person with authority (the owner) | Clarify | none |
| research or a measurement: policies, competitor channels, market data, tool prices | Discover | `TODO → Discover phase` |
| something that must be tried to know (e.g. make a pilot video) | De-risk | `TODO → De-risk phase` |
| ownership, order, effort | Plan | `TODO → Plan phase` |

- An untagged `TODO` is decided at Clarify. A tagged one is not decided there.
- A question in the register (`Docs/README.md` §5) is listed under the gate where it is needed, and agrees with the tag in the document.
- If a tagged item is something the owner could simply answer now (budget, hours per week), untag it and ask.

## 3. Where a change goes

Each rule, spec or definition lives in one place (Constitution invariant 2).

| Change in... | Update |
|--------------|--------|
| scope, constraints, acceptance criteria, stakeholders | `Docs/Project-Management/Initiation-phase/Clarify/Clarify.md` |
| method, gates, risks | `Docs/Project-Management/Initiation-phase/Approach.md` |
| a choice between alternatives | `Docs/Decisions/` (from `_template.md`) |
| a word or its meaning | `Docs/VOCABULARY/README.md` |
| exploratory research or candidate options of one candidate niche (unofficial) | `Docs/Niches/AMN-n_slug/Research/`, listed in `Docs/Niches/README.md` |
| official approved channel specifications or principles extracted from a niche's research | `Docs/Niches/AMN-n_slug/Channel/` (indexed by `CH-n` and `AX-n` in `Channel/README.md`, linking back to `Research/` and `D-nnn`) |
| a video of one candidate niche | `Docs/Niches/AMN-n_slug/Videos/<topic>-<year>/` |
| a criterion for choosing a niche | `Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md` only; other documents cite its CR IDs |
| an official framework, criterion, rule or principle extracted from project-level research and used by every niche | `Docs/Project-Management/Initiation-phase/Discover/Frameworks/` (indexed in `Frameworks/README.md` and linking back to `Discover/Research/`), never a niche folder or left only inside `Research/` |
| status, registers, approvals | `Docs/README.md` |
| order of work, milestones, the epic roadmap | `Docs/Project-Management/Plan/Plan.md` |
| new scope or work of unclear value | a proposal in `Tasks/proposal/` (`.agents/templates/proposal.md`) |
| the state of an epic or a task | the epic's `README.md` and `TRACKING.md`, the task file, and `Tasks/README.md` |

Changing scope or acceptance criteria, spending money, choosing a tool or provider, publishing, and using third-party material are
Tier C (Constitution §2): they need the owner's approval, recorded in the approvals table.

## 4. Status report

Lead with the conclusion. Then, as a table:

| Item | Content |
|------|---------|
| Where we are | Current gate and step |
| Blocking | Open questions that stop the next gate, and who can answer each |
| Done since the last report | Questions closed, decisions made, approvals given |
| Risks | New or changed, from Approach §7 |
| Next | The next step and who must act |

State uncertainty early. Give dates only where one exists; see the constraints in Clarify §5.1.

## 5. Consistency checks

**Run the guard first:** `python3 .github/scripts/check_docs.py`. It checks mechanically, and again on every push to `main` (`.github/workflows/docs-check.yml`): links and anchors; Clarify, risk, question, decision and source IDs cited but not defined; the assumption log against the assumptions; the document map and the board; AI-process words in `Docs/` and `Tasks/`; personal data and secrets; the assumption backbone (no phase-output folder inside an epic; a Holds or False assumption cites its S-n or SRC-n; a Closed risk cites its D, S or SRC; no hardcoded range of charter IDs in assistant files; a ten-area niche Discover has its Clarify trace; a De-risk or later task cites an ID in its acceptance criteria; a video folder of a niche in De-risk has its brief, and every PB row cites an ID; a niche's assumptions may be defined in its `Research/Discover.md`); and that every Mermaid block renders. Its known exceptions are listed in the script with a reason and may only shrink.
Do the rows it cannot judge by reading. Report each finding as a table row (location, issue, fix).

| Check | Looks for |
|-------|-----------|
| Abstraction per folder | Files of different abstraction levels in the same folder ([Document rules](../../../rules/document-rules.md) rule 2a, 2b): unofficial `Research/` mixed with official specs/principles (`Discover/Frameworks/` at project level, `Niches/<niche>/Channel/` at niche level), or an official spec/principle lacking its ID in the directory's `README.md` index and backward link to `Research/` |
| Single source | A rule, spec or definition copied into a second document |
| Retired terms | Any term listed in Vocabulary §4 still in use |
| Vocabulary | A term used in documents but missing from Vocabulary |
| Tags | An untagged `TODO` that cannot be decided at Clarify; a tagged one that can be answered now |
| Labels | A statement that is not a Fact (with source), an Assumption (with a way to validate) or an Open question (with an owner) |
| Index drift | A document missing from the map, a decision missing from the log, an assumption missing from the assumption log, a fact whose SRC ID is not in the source register, a register row that disagrees with its source |
| Traceability | A pain (P#) with no objective, constraint or gate addressing it and not marked "not addressed"; an objective (O#) that cites no pain; a deliverable (DL#) that serves no objective; a constraint (C#) whose "Affects" cell is empty or cites an ID that does not exist; a Q or D whose link to a C# does not agree in both directions |
| Document rules | A rule in [Document rules](../../../rules/document-rules.md) broken: no At a glance block, a tag without its phase, a SMART table, a table wider than five columns, a secret or personal data, an ID prefix that collides |
| Links | A link to a file or heading that does not exist |
| Triple constraint | A plan or scope change that does not state its effect on scope, schedule and resources (§6) |
| End condition | A gate or step with neither a time-box nor a stop rule (§6) |
| Discover coverage | A niche's Discover or Gate 2 proposal with an evidence area DA-1 to DA-10 (Niche-Criteria §4) or a Clarify trace row (§5) neither answered nor handed on with a reason; a ✅ cell whose area has no evidence; a risk recorded only as DS, with no R ID; a phase output stored inside an epic folder |
| Operating model | A gate proposal sent to the owner without an independent review (§8 rule 1); an open Tier C item missing from the owner decision queue; a stale board or status row after a pivot; a niche Discover or spike without a time-box |
| Back-propagation | A DS, S, D or R created or changed since 2026-11-04 that names no P, O, AC, C, G, A or R it affects (document rules 7a); a False assumption with no owner decision; a niche at Gate 2 without its riskiest assumptions as A IDs with the spike or KPI that tests them |
| Forward trace | A De-risk or later task whose acceptance criteria cite no ID it answers; a script, visuals or video made without a brief in its video folder, or a brief that leaves an open R, DS or C5 item of the niche unmentioned (document rules 7b) |
| Task readiness (DoR) | A new or upgraded task missing classification (`Task type`, `Reasoning demand`, `Readiness`) or hardcoding a model name; an `Execution` task marked `Readiness: Ready` or `🟡 In progress` that lacks any Definition of Ready gate (required inputs with `Authoritative`/`Reference` role and baseline, bounded scope and preserved invariants, locked selected solution with resolved decisions, step-by-step execution plan, conditional/stop rules, 5-column verification matrix); or an executor self-certifying independent review ([Task contract](../../execute-task/references/task-contract.md)) |
| Phase order | A plan or next-steps list that puts a later gate's work (script, pilot video, accounts, publishing) before the current gate's exit; a niche in De-risk without its own Gate 2 approval; a framework entry condition that skips a gate |
| System boundary & bias | A decision matrix or strategic evaluation that omits upstream supply (`S0/S1`), human psychology (`S7`), or falsification (confirmation-bias check) |

## 6. What a project is, and the triple constraint

A project is work with a clear goal, a clear end and limited resources. Three parts shape it (the triple constraint):

| Part | Question | Where it is stated for this project |
|------|----------|-------------------------------------|
| Scope | What will the project deliver? | Clarify §3, §4 |
| Schedule | When will it be finished? | Clarify §5.1 (constraints) |
| Resources | What is needed: money, people, equipment, tools? | Clarify §5.1, Stakeholders |

Rules:
1. **Change one, review the others.** A change to scope, schedule or resources states its effect on the other two. A change of scope or acceptance criteria is Tier C.
2. **Every plan states all three.** If a part does not exist, say so and cite where that is recorded; do not leave it blank.
3. **The end tells whether the project succeeded.** If there is no end date, success is measured by the acceptance criteria (Clarify §6) and gate evidence. Without a date there is a risk of never finishing, so every gate and spike needs a time-box or an explicit stop rule.
4. **Resources limit the product.** Fit the scope to the resources; do not plan the scope first and hope the resources appear. Resources include the owner's time per week, the money for tools, and the accounts and hardware available, not only money.

The four phases of a project and where they sit here (PMBOK 6 names in brackets):

| Phase | What happens | Gates |
|-------|--------------|-------|
| 1. Starting the project (Initiating) | Define the goal and get approval to begin | 1 |
| 2. Organizing and preparing (Planning) | Research, test the riskiest assumptions with a pilot, plan, gather tools | 2, 3, 4 |
| 3. Carrying out the work (Executing, Monitoring and Controlling) | Publish in increments and check results against the analytics and the checklist | 5, 6 |
| 4. Closing the project (Closing) | Confirm the acceptance criteria, review lessons learned, decide what runs next (e.g. steady operation of the channel) | after 6 |

## 7. Planning rules

1. **No estimate without evidence.** Do not commit to a tool, schedule or budget before the uncertainty behind it is reduced. Before Gate 3, plan only the next gate and mark the rest `TODO → Plan phase`. This holds per niche (§1, gates per niche).
2. **Plan from the open questions.** List the register questions (`Docs/README.md` §5) and decisions that block each step; a step blocked by an open Tier C item is not ready to start.
3. **Each step states:** goal, output, exit criterion, time-box or stop rule, owner, and what blocks it (Q and D IDs).
4. **Sequence by risk, not by ease.** Do first the step whose answer is most likely to change a major decision (e.g. whether remade AI-voice story videos can be monetized at all).
5. **Close the plan.** Include what closing needs: acceptance against Clarify §6, lessons learned, and what happens after the project ends.
6. **Where the plan is kept:** the milestones and the epic roadmap in `Docs/Project-Management/Plan/Plan.md`; the work itself as epics and tasks in `Tasks/` (`.agents/skills/create-epic/SKILL.md`), shown on `Tasks/README.md`. Gate 1 and Gate 4 (Plan) are tracked by EPIC-001; Gates 2 and 3 are tracked per niche by that niche's epics (§1, gates per niche).

## 8. Operating model: the AI executes, the owner guides and monitors

The owner directs and approves; the AI does the work end to end (owner, 2026-11-04, SRC-143). Every defect so far (CS-003 to CS-005) was found by the owner after the AI called the work done. These rules close the blind spots of a process that checks itself.

1. **Independent review before every owner gate.** Before presenting a gate proposal, a decision with options, or a finished phase output, run a reviewer with no conversation context (a fresh subagent given only the file paths, this framework's §5 checks and the skill's verification list) (authorised by the owner, D-015, 2026-11-04). Fix the findings, or report why not, before the owner sees the work. A self-check by the same context is not independence (Constitution §1, QA hat).
2. **Owner decision queue.** Every open Tier C item sits in one place: `Docs/README.md` §1a, each with its options, recommendation and the date asked. The owner's monitoring page `Docs/Status.md` is generated from the registers by `python3 .github/scripts/status_page.py` (never edited by hand; the guard fails when it is stale); strategy, portfolio rules and the pivot log live in `Docs/Project-Management/Strategy.md`. Never bury a decision in a long report; continue with work that the open item does not block.
3. **Pivot checklist.** When a decision drops or changes a niche, format, platform or money route, run the checklist of `Docs/Project-Management/Strategy.md` §4 in the same change (its single home). A stale row on the board or in §1 is a defect: the next session reads it as truth.
4. **Work in progress and time-boxes.** At most two niches in Discover or De-risk at once. Each niche Discover and each spike carries a time-box or stop rule before it starts (§6 rule 3); a gate with neither is a finding.
5. **Real-world output.** Documents are not progress toward the acceptance criteria. Report at every gate how far the project is from its first published pilot (invariant 6); when two gates pass without an artifact beyond documents, raise it to the owner with options.
6. **Framing duty.** With every recommendation, state the strongest evidence against it and what result would change it. The owner decides on what the AI chose to show, so show the disconfirming data too.
7. **Process change control.** Each new rule names the lesson that produced it. At each gate, review the rules, skills and guard for conflicts, duplicates and drift, and merge or retire before adding. The guard and the rules must agree: when the guard enforces something the rules do not say (e.g. it requires every assumption to be defined in Clarify, while document rules allow the document that raised it), fix one of them with the owner's agreement.
8. **Who executes each step.** The production steps (voice, visuals, editing, accounts, upload, analytics) each have an executor, the AI or the owner, and the access the AI needs; for the first pilot video the owner settled it (D-016): the AI writes the script, picks the images, writes the narration and the edit guide; the owner creates accounts, runs paid tools (voice), edits and publishes. Hours measured per video (KPI-7) state whose hours they are.

