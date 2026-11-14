# EPIC-012 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4); spike đầu có time-box một buổi
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-012 - De-risk chien tranh Viet Nam goc nhin nguoi Viet
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    EPIC-012A Spike nguon hinh           :active, a, 2026-11-13, 1d
    EPIC-012B PB va bang du kien         :active, b, 2026-11-13, 2d
    EPIC-012C Nguong KPI cho owner duyet :c, after a, 2d
    EPIC-012D Video thu dai dau tien     :d, after b, 7d
    Owner duyet Gate 3                   :milestone, m1, after d, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-012A](incomplete/EPIC-012A_image-source-spike.md) | Spike nguồn hình và nguồn kiểm chứng | `main` | 🔴 | 🟡 In progress | 2026-11-13 |
| [EPIC-012B](incomplete/EPIC-012B_pilot-brief-and-facts.md) | Bản yêu cầu PB và bảng dữ kiện F-nn | `main` | 🔴 | 🟡 In progress | 2026-11-13 |
| [EPIC-012C](incomplete/EPIC-012C_kpi-thresholds-and-stop-criteria.md) | Ngưỡng KPI, tiêu chí dừng | `main` | 🟡 | 🟡 In progress | 2026-11-14 |
| EPIC-012D | Video thử dài đầu tiên | — | 🔴 | 🔵 Planned | — |
