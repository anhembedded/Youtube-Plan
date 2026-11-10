# EPIC-008 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-008 - De-risk tu duy ky su phan mem
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    EPIC-008A Bien tap va nguong KPI     :done, a, 2026-11-10, 2d
    EPIC-008B Kiem thu ky thuat hoat hinh :done, b, 2026-11-11, 3d
    EPIC-008C Kiem thu giong va niem tin  :c, 2026-11-11, 3d
    EPIC-008D Ba video thu                :d, after b, 7d
    EPIC-008E Doc khan gia                :e, after d, 7d
    EPIC-008F Quyet dinh dau tu           :f, after e, 1d
    Owner quyet Gate 3 AMN-11             :milestone, m1, after f, 0d
```

Ngày sau EPIC-008A là ví dụ (e.g.), không phải cam kết; không có deadline (C4).

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-008A](completed/EPIC-008A_editorial-validation-kpi.md) | Biên tập, ngưỡng KPI, tiêu chí dừng | `main` | 🔴 | ✅ Done | 2026-11-10 |
| [EPIC-008B](completed/EPIC-008B_production-spike.md) | Kiểm thử kỹ thuật hoạt hình | `main` | 🔴 | ✅ Done | 2026-11-10 |
| [EPIC-008C](incomplete/EPIC-008C_voice-trust-spike.md) | Kiểm thử giọng và niềm tin | `main` | 🟡 | 🟡 Chờ owner | — |
| [EPIC-008D](incomplete/EPIC-008D_content-pilot.md) | Ba video thử | `main` | 🔴 | ⬜ | — |
| [EPIC-008E](incomplete/EPIC-008E_audience-validation.md) | Đọc khán giả | `main` | 🔴 | ⬜ | — |
| [EPIC-008F](incomplete/EPIC-008F_investment-decision.md) | Quyết định đầu tư | `main` | 🟡 | ⬜ | — |
