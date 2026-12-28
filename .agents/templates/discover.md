---
description: The format of a Discover document — the project Discover (Docs/Project-Management/Discover/Discover.md) or an epic's research under `Docs/` (never inside the epic folder; a niche uses niche-discover.md). Research before any choice, layer by layer, ending in the unknowns De-risk must prove. Copy it, fill every brace, delete this front matter and instructional comments.
---

# Discover — {the project, or EPIC-{nnn} short title}

<!-- An epic writes one only when epic-planner §4 calls for it. Every statement is a Fact (source and date checked), an Assumption (how to check it) or an Open question (who answers). Long research may live in its own file beside this one (Markdown or images only). -->
| Field | Value |
| :--- | :--- |
| Version | {0.1} ({Draft / Reviewed}) |
| Status | {for the owner's review; no solution is chosen here} |
| Inputs | {charter version or PRO-nnn; the date the sources were checked} |
| Next step | {De-risk / decision records} |

**The question this research answers:** *{which facts must be known to settle G…}*

---

## 1. Context — where does the problem live?
{Audience, platform, market and rules that frame the choice (e.g. who watches, which countries pay, what the monetization policy allows).}

## 2. Problem decomposition and evaluation criteria
<!-- Rule 12a: Never name or pre-bake tools/solutions in the problem statement. Decompose into PRB-n and CR-n before looking at solutions. -->
### 2.1 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | {Specific hurdle or pain} | {Technical obstacle or root cause} | {R-n, C-n} |

### 2.2 Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Definition & Metric | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | {Criterion name} | {How it is measured objectively} | {PRB-n} |

## 3. Solution landscape and candidate options (SL-01, SL-02...)
<!-- Broad exploration across manual, outsourcing, open-source, and commercial AI -->
| Stage / Area | Candidate solution | Pros & Cons | Trade-off against CR |
| :--- | :--- | :--- | :--- |
| {Pipeline stage} | SL-01: {Candidate option} | {Key strengths & weaknesses} | {CR-1 to CR-5} |

## 4. Empirical evaluation and trade-offs
<!-- Test data, benchmarks, cost calculations, and comparison tables -->
{Empirical test results comparing candidates against CR-n.}

## 5. Proposed solution bundles / options (OPT-A, OPT-B...)
| Option ID | Name | Configuration / Candidate stack | Cost & Viability | Target phase |
| :--- | :--- | :--- | :--- | :--- |
| OPT-A | {Lean option} | {SL-xx + SL-yy} | {Monthly cost} | {Pilot / De-risk} |
| OPT-B | {Pro option} | {SL-xx + SL-zz} | {Monthly cost} | {Production / Gate 5} |

## 6. Verification — how would we know it works?
{The measures that would prove the outcome (e.g. click-through rate, average view duration, revenue per 1,000 views); what can be measured today, what cannot.}

## 7. Findings and the unknowns for De-risk
| ID | Finding or unknown | Effect on the charter | Proved by |
| :--- | :--- | :--- | :--- |
| DS-1 | {…} | {G… holds / changes} | {De-risk S-n / not needed} |

## Sources
<!-- Every source gets one row in the source register, Docs/README.md §7, with the date checked; this section lists the IDs used here. -->
{SRC-n, SRC-m … — the sources this document cites, registered in Docs/README.md §7}
