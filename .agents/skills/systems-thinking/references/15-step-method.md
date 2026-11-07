# Systems Thinking — 12 Principles, 15-Step Analytical Protocol & Diagram Standards

Reference companion to [`.agents/skills/systems-thinking/SKILL.md`](../SKILL.md). Canonical project system model (`S0`–`S7`, `MV-1`..`MV-8`, stocks, flows, loops `R`/`B` and leverage points) lives in [`Docs/Project-Management/Initiation-phase/Discover/Frameworks/System-Thinking.md`](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/System-Thinking.md); red-team traps (`TR-1`..`TR-5`) live in [`Niche-Criteria.md`](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); evidence levels (`L0`–`L3`) live in [`.agents/rules/data-quality.md`](../../../rules/data-quality.md).

---

## 1. Twelve Mandatory Thinking Principles

1. **Relationships over isolated parts:** Components matter through flows of work, information, resources, decision rights and incentives.
2. **Behavior over time (`BOT`):** A static snapshot cannot explain how a state emerged.
3. **Endogenous causes first:** Prioritize how internal structure and feedback generate or maintain behavior before blaming exogenous shocks.
4. **Causation over correlation:** Every causal link requires an explicit mechanism and an evidence grade (`L0`–`L3`).
5. **Accumulations and delays:** Stocks, flows and delays create lag, oscillation, overshoot, or premature abandonment of working interventions.
6. **Nonlinearity and thresholds:** Capacity limits, saturation, diminishing returns and state-dependent constraints shift system response.
7. **Multiple interacting loops over a single "root cause":** Persistent problems are sustained by interacting reinforcing and balancing loops.
8. **Evidence-backed archetypes only:** Diagnose a system archetype only when both loop topology and observed behavior match.
9. **Leverage over convenience:** The easiest parameter to tweak (`Meadows Level 12`) is rarely the highest-impact intervention (`Levels 1–6`).
10. **Explicit uncertainty:** Separate *Fact*, *Inference*, *Hypothesis*, *Assumption* and *Unknown* (Constitution invariant 1).
11. **Whole-system optimization:** Reject interventions that optimize a local metric while degrading downstream constraints (`C1`–`C8`).
12. **Decision orientation:** Every structural finding must translate into a concrete decision, guardrail or experiment.

---

## 2. The 15-Step Analytical Protocol

Scale depth to the complexity and risk of the decision; skip diagrams that add no diagnostic value.

### Step 1 — Problem Definition & Target Decision
- Translate vague complaints (*"poor performance"*, *"slow production"*) into observable, measurable behavior over time (`KPI-1`..`KPI-8`, owner minutes `KPI-7`, error rate, throughput).
- Identify who asks, who is affected, who holds decision authority (owner `Nathan Tran` for Tier C), the time horizon, and what decision this analysis supports.

### Step 2 — Purpose, Stakeholders & System Boundary
- Contrast **Stated Goal** vs. **Operational Priority** (what current rules/incentives actually optimize).
- Map stakeholders and motivations (`MV-n` in `System-Thinking.md` §2.2: Solo Owner, Viewer, Platform Algorithm, Advertiser, Source Archive).
- Draw an explicit **In-boundary** (`S0` Supply, `S1–S3` Production, `S4/S7` Demand & Retention, `S5` Cashflow, `S6` Governance) vs. **Out-of-boundary** line (`CS-002`: never draw a narrow boundary that hides upstream supply depletion or viewer psychology).

### Step 3 — Components vs. Variables
- **Components:** People, scripts, tools, platforms, policies, archives.
- **Variables:** Measurable quantities that rise or fall over time (e.g., *Owner minutes per video*, *Verified CC0 object pool*, *0–3 s stayed-to-watch %*, *Unverified claim rate*).
- Define each key variable's unit, direction, and measurement method (`direct measurement` vs. `estimate`). Never use undefined composite nouns (*"quality"*, *"efficiency"*) in causal links.

### Step 4 — Behavior Over Time (`BOT`)
- Classify the trajectory: exponential growth/decay, S-curve saturation, oscillation, overshoot and collapse, delayed recovery, or step change.
- Distinguish measured historical series (`L2`) from reported/hypothesized trajectories (`Assumption`).

### Step 5 — Causal Structure & Polarity
- **`+` link:** Ceteris paribus, cause and effect move in the same direction.
- **`−` link:** Ceteris paribus, cause and effect move in opposite directions.
- Check for confounding third variables, conditions of validity, nonlinear thresholds and asymmetries.

### Step 6 — Stocks and Flows
- **Stock:** Accumulation at a point in time (e.g., *Shortlisted CC0 objects `S-1`*, *Cumulative YPP watch hours / Shorts views*, *ElevenLabs monthly credit balance*, *Unreviewed task backlog*).
- **Flow:** Rate of change per unit time (*objects vetted/week*, *views/day*, *credits burned/video*, *owner hours/week ≤ 14 h*).
- Enforce dimensional consistency ($\Delta \text{Stock} = \int (\text{Inflow} - \text{Outflow})\,dt$).

### Step 7 — Feedback Loops (`R` / `B`) & Delays
- **Reinforcing loop (`R` — even number of `−` links):** Amplifies change (growth or vicious spiral).
- **Balancing loop (`B` — odd number of `−` links):** Resists change, pulls toward a goal or capacity ceiling (`C3 ≤ 14 h/week`, `C2` budget).
- Identify physical, information, decision and learning delays (e.g., platform cold-start delay, 7-day KPI window `D-038`).

### Step 8 — Structural Diagnosis (Triggers vs. Structure)
- Separate proximate triggers from the feedback loops, incentives, information gaps, bottlenecks and path dependencies that make the problem recur.

### Step 9 — System Archetype Scan (`TR-1`..`TR-5`)
- Test against common archetypes (*Limits to Growth*, *Fixes That Fail*, *Shifting the Burden*, *Success to the Successful*, *Growth and Underinvestment*) and project traps (`TR-1` Policy death spiral, `TR-2` Solo-creator burnout, `TR-3` Well-running dry, `TR-4` Commodity AI slop trap, `TR-5` Premature scaling / rule bloat `CS-009`).

### Step 10 — Evidence, Assumptions & Uncertainty Ledger
- Classify claims into **Fact** (`SRC-n`), **Inference**, **Hypothesis**, **Assumption** (`A-n`) and **Unknown** (`Q-n`), graded with `L0`–`L3` (`data-quality.md`).

### Step 11 — Leverage Points (Meadows Hierarchy)
Rank candidate interventions from low to high leverage:
- **Level 12–10:** Constants, parameters, buffers, physical stock-and-flow plumbing.
- **Level 9–7:** Delays, balancing-loop strength, reinforcing-loop gain.
- **Level 6–4:** Information flows (who sees what when, e.g., `check_docs.py` guards), system rules/incentives, self-organization.
- **Level 3–1:** System goal, paradigm/mindset (e.g., `D-036` *"A new way of seeing"* and *"Insight before information volume"*).
*Evaluate each leverage point on 7 dimensions: target location, affected variables/loops, causal mechanism, expected effect + lag, feasibility/cost/authority, side effects/resistance, and supporting evidence.*

### Step 12 — Intervention Design & Sequencing
- Change one variable at a time when testing (`PB-16`, Constitution invariant 7) unless operational urgency requires a bundled fix.
- Prefer reversible, low-cost de-risking spikes (`Gate 3`) before committing capital or scale (`Gate 4 Plan`).
- Apply Subtractive Governance (`CS-009`): prefer one high-leverage decision rule or automated check over adding new document layers.

### Step 13 — Scenario & Sensitivity Analysis
- Always compare against the **Baseline Scenario** (do nothing / keep current structure).
- Test sensitivity to the highest-uncertainty assumptions (`A-n`).

### Step 14 — Unintended Consequences & Second-Order Effects
- Check for local optimization hurting the whole system, short-term relief creating long-term debt, burden shifting to the owner's 14 h/week cap (`C3`), metric gaming, and new bottlenecks emerging after removing an old constraint.

### Step 15 — Balanced Metrics & Learning Loop
- Define **Outcome metrics** (`AC1`–`AC6`), **Leading indicators** (`KPI-1`..`KPI-4`), **Lagging indicators** (`KPI-8`), **Guardrail metrics** (`C1` copyright, `C2` cost, `C3` owner hours `KPI-7`, `C5` policy) and **Balancing metrics** (state-sync and review rework rounds), each with unit, target and review cadence.

---

## 3. Diagram Standards & Pre-Response Quality Checklist

- **Diagram selection:** *System Map* (actors, boundary, subsystems `S0`–`S7`), *Behavior Over Time (`BOT`)*, *Causal Loop Diagram (`CLD`)*, *Stock-and-Flow*, or *Intervention Roadmap*.
- **Mermaid discipline:** Quote labels containing parentheses/brackets (`id["Label (Detail)"]`), keep variable names explicit, and validate per [`.agents/skills/execute-task/references/mermaid-validation.md`](../../execute-task/references/mermaid-validation.md) (if `mmdc` cannot run, explain why and include an equivalent markdown table).
- **16-Point Self-Check before reporting:**
  1. Observable behavior & target decision defined?
  2. Boundary (`S0`–`S7`) & time horizon explicit?
  3. Components separated from measurable variables?
  4. Variable units and directions defined?
  5. Causal mechanisms explained beyond correlation?
  6. Loops (`R`/`B`) truly closed and sign-counted?
  7. Stocks vs. flows dimensionally consistent?
  8. Delays, thresholds and nonlinearities checked?
  9. Structural recurrence separated from one-off triggers?
  10. Archetypes/traps (`TR-1`..`TR-5`) backed by evidence?
  11. Fact / Inference / Hypothesis / Assumption / Unknown labeled?
  12. Leverage points tied to specific mechanisms (not vague slogans)?
  13. Trade-offs, delays, Triple Constraint (`C2`, `C3`) and Tier C gates respected?
  14. Scenarios framed as conditional, not guaranteed forecasts?
  15. Guardrail metrics included to prevent metric gaming?
  16. Confidence level matched to evidence quality (`L0`–`L3`)?

