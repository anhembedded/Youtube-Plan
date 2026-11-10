# EPIC-007 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done — Gate 2 qua 2026-11-10 (D-041)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-007 - Discover tu duy ky su phan mem
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-007A Khan gia va thi truong       :done, a, 2026-11-10, 1d
    EPIC-007B Nguon doi thu chinh sach     :done, b, 2026-11-10, 1d
    EPIC-007C Tong hop va kiem doc lap     :done, c, after a, 1d
    Owner duyet Gate 2 AMN-11              :done, milestone, m1, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-007A](completed/EPIC-007A_audience-and-market.md) | Định vị, tâm lý, xã hội, hành vi, thị trường | `main` | 🔴 | ✅ Done | 2026-11-10 |
| [EPIC-007B](completed/EPIC-007B_sources-competitors-policy-production.md) | Nguồn, đối thủ, chính sách, sản xuất | `main` | 🟡 | ✅ Done | 2026-11-10 |
| [EPIC-007C](completed/EPIC-007C_synthesis.md) | Tổng hợp và kiểm độc lập | `main` | 🟡 | ✅ Done | 2026-11-10 |
