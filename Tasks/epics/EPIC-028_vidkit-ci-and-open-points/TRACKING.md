# EPIC-028 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-028 - CI xanh va diem con mo cua EPIC-024, EPIC-025
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lap epic va chia task                 :done,    s1, 2026-11-29, 1d

    section Work
    EPIC-028A CI xanh                     :         a, after s1, 1d
    EPIC-028B Anh xam giu ho so mau       :         b, after s1, 1d
    EPIC-028C Test hop dong               :         c, after s1, 2d
    EPIC-028D Ra doc lap A den C          :         d, after a b c, 1d
    EPIC-028E USAGE va trang thai PRB     :         e, after s1, 1d
    EPIC-028F Do RAM theo pha             :         f, after s1, 1d
    Dong epic                             :milestone, m1, after d e f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-028A](incomplete/EPIC-028A_ci-green-links-and-optional-numpy.md) | CI xanh | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-028B](incomplete/EPIC-028B_grey-cutout-keeps-colour-profile.md) | Ảnh xám giữ hồ sơ màu | `main` / không PR | 🟢 | 🔵 Planned | — |
| [EPIC-028C](incomplete/EPIC-028C_contract-tests-motion-cache-and-matting.md) | Test hợp đồng | `main` / không PR | 🟢 | 🔵 Planned | — |
| [EPIC-028D](incomplete/EPIC-028D_review-a-to-c.md) | Rà độc lập A đến C | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-028E](incomplete/EPIC-028E_usage-truth-and-prb-status.md) | USAGE và trạng thái PRB | `main` / không PR | 🟢 | 🔵 Planned | — |
| [EPIC-028F](incomplete/EPIC-028F_measure-ram-by-phase.md) | Đo RAM theo pha | `main` / không PR | 🟢 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Epic lập từ bản rà vidkit, 6 task. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| A, B, C xong | D | Executor | 🟡 Open |
