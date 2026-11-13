# EPIC-010 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done — chờ owner duyệt Gate 2 của AMN-12
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-010 - Discover tin lan truyen Viet Nam
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-010A Nghien cuu cac mang        :done, a, 2026-11-13, 1d
    EPIC-010B Tong hop va de xuat Gate 2 :done, b, after a, 1d
    Owner duyet Gate 2 AMN-12            :milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-010A](completed/EPIC-010A_research-areas.md) | Nghiên cứu DA-1 đến DA-9 | `main` | 🔴 | ✅ Done | 2026-11-13 |
| [EPIC-010B](completed/EPIC-010B_synthesis.md) | Tổng hợp và đề xuất Gate 2 | `main` | 🟡 | ✅ Done | 2026-11-13 |
