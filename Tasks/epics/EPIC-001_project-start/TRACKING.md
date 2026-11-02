# EPIC-001 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (Gate 2 Discover)
- **Target completion:** None — no deadline yet (Clarify C4, Q-008)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

Durations of C and D are not estimated yet. Their bars show order only and are set when each task is sliced.

```mermaid
gantt
    title EPIC-001 - Start the project, Gates 1 to 4
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Gate 1 Clarify
    EPIC-001A Clarify                     :done,      a, 2026-10-29, 2026-11-02
    Gate 1 approval                       :milestone, g1, 2026-11-02, 0d

    section Gate 2 Discover
    EPIC-001B1 Competitors & Genres       :done,      b1, 2026-11-02, 1d
    EPIC-001B2 AI Tools Benchmark         :active,    b2, after b1, 1d
    EPIC-001B3 YouTube Policies           :           b3, after b2, 1d
    Gate 2                                :milestone, g2, after b3, 0d

    section Gate 3 De-risk
    EPIC-001C De-risk (not estimated)     :           c, after g2, 1d
    Gate 3                                :milestone, g3, after c, 0d

    section Gate 4 Plan
    EPIC-001D Plan (not estimated)        :           d, after g3, 1d
    Gate 4                                :milestone, g4, after d, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-001A](completed/EPIC-001A_clarify.md) | Clarify — project charter approved | `claude/great-albattani-6cukhy` | 🟡 | 🟢 Done | 2026-11-02 |
| [EPIC-001B1](completed/EPIC-001B1_competitors-genres.md) | Discover — Competitors & genres research | `claude/great-albattani-6cukhy` | 🟡 | 🟢 Done | 2026-11-02 |
| EPIC-001B2 | Discover — AI tools benchmark & cost | — | 🔴 | 🔵 Planned | — |
| EPIC-001B3 | Discover — YouTube policies & reused content | — | 🔴 | 🔵 Planned | — |
| EPIC-001C | De-risk | — | 🔴 | 🔵 Planned | — |
| EPIC-001D | Plan | — | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-10-29 | Scaffold | Epic created; EPIC-001A started with Clarify v0.1. |
| 2026-10-29 | EPIC-001A | Two rounds of questions answered; Clarify v0.2 written; waiting for both owners' approval. |
| 2026-10-30 | EPIC-001A | Clarify v0.3: P3 and G7 (how a channel grows); assumption log and source register added to the index. |
| 2026-10-30 | EPIC-001A | Clarify v0.4: YouTube's rules checked against seven official pages (SRC-3 to SRC-9); the 2027 threshold for new channels doubles; Q-011 asks which tier counts as monetized. |
| 2026-11-02 | EPIC-001A | Transition to solo project (partner removed, C7 amended, Q-010 closed). Clarify v0.5 written. |
| 2026-11-02 | EPIC-001A | Gate 1 charter approved by the owner; task completed. |
| 2026-11-02 | EPIC-001B1 | Real competitor channel metrics and RPM data compiled in Discover.md; task completed. |
| 2026-11-02 | Candidate Strategy | Evaluated Churn & Burn Douyin dubbing vs Original Remake Asset with primary AdSense policy (SRC-16, SRC-17) and MMO market data (SRC-18); updated Clarify to v1.2 and Discover to v0.5. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Answers to Q-001 to Q-009 | EPIC-001A | The owner | ✅ Resolved: answered or carried forward, 2026-10-29 |
| The owner approves Clarify §7 | EPIC-001A | The owner | ✅ Resolved: approved 2026-11-02 |
