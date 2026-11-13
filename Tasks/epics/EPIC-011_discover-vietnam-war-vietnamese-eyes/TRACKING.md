# EPIC-011 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done — Gate 2 của AMN-13 qua 2026-11-13 (D-092)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-011 - Discover chien tranh Viet Nam goc nhin nguoi Viet
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-011A Nghien cuu cac mang        :done, a, 2026-11-13, 1d
    EPIC-011B Tong hop va de xuat Gate 2 :done, b, after a, 1d
    Owner duyet Gate 2 AMN-13            :done, milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-011A](completed/EPIC-011A_research-areas.md) | Nghiên cứu DA-1 đến DA-9 | `main` | 🔴 | ✅ Done | 2026-11-13 |
| [EPIC-011B](completed/EPIC-011B_synthesis.md) | Tổng hợp và đề xuất Gate 2 | `main` | 🟡 | ✅ Done | 2026-11-13 |
