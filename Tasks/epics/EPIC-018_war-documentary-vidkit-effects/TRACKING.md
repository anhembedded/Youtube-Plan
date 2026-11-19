# EPIC-018 — Tracking

- **Epic:** [EPIC-018](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — no deadline (cite Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-018 - War documentary vidkit effects (PRO-006)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Core FX
    Proposal and task breakdown              :done,    s1, 2026-11-19, 1d
    EPIC-018A Dark battlefield map style     :         a, after s1, 1d
    EPIC-018B Inset corner footage clip      :         b, after s1, 1d
    EPIC-018C Document highlight FX-24       :         c, after s1, 1d
    EPIC-018D Artillery flash FX-25          :         d, after s1, 1d

    section Phase 2 Docs and Trial
    EPIC-018E Catalog docs and trial frames  :         e, after d, 1d
    Owner visual review                      :milestone, m1, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-018A](incomplete/EPIC-018A_dark-battlefield-map-style.md) | Bổ sung kiểu bản đồ nền tối (`DarkMapStyle`, `Theme.map_style`) cho `MapPlate` FX-08 | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-018B](incomplete/EPIC-018B_inset-corner-footage-clip.md) | Hỗ trợ hiển thị lớp clip thu nhỏ ở góc khung (`rect`, `border`) cho `FootageLayer` FX-17 | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-018C](incomplete/EPIC-018C_document-highlight-and-underline.md) | Cài đặt hiệu ứng gạch chân và tô sáng vùng chữ trên tài liệu (`DocumentHighlight` FX-24) | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-018D](incomplete/EPIC-018D_artillery-flash-and-shake-overlay.md) | Cài đặt hiệu ứng chớp sáng theo nhịp pháo đêm (`ArtilleryFlash` FX-25 cho S24) | `main` | 🟢 | 🔵 Planned | — |
| [EPIC-018E](incomplete/EPIC-018E_catalog-docs-and-gulf-of-tonkin-trial-frames.md) | Cập nhật danh mục FX, tài liệu `USAGE.md`/`fx.md` và xuất khung thử S01, S07, S08, S23, S24, S31 | `main` | 🟢 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-19 | Scaffold | Khởi tạo EPIC-018 từ [PRO-006](../../proposal/PRO-006.md), chia 5 task con (`EPIC-018A` đến `EPIC-018E`) theo mẫu `TASK_TEMPLATE.md`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt phương án trong [PRO-006](../../proposal/PRO-006.md) và xem khung thử sau EPIC-018E | EPIC-018E | Owner xem khung thử S01, S07, S08, S23, S24, S31 | 🟡 Open |
