# EPIC-018 — Tracking

- **Epic:** [EPIC-018](README.md)
- **Status:** ✅ Done (2026-11-19)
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
    EPIC-018A Dark battlefield map style     :done,    a, after s1, 1d
    EPIC-018B Inset corner footage clip      :done,    b, after s1, 1d
    EPIC-018C Document highlight `document-highlight`       :done,    c, after s1, 1d
    EPIC-018D Artillery flash `artillery-flash`          :done,    d, after s1, 1d

    section Phase 2 Docs and Trial
    EPIC-018E Catalog docs and trial frames  :done,    e, after d, 1d
    Owner visual review                      :milestone, m1, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-018A](completed/EPIC-018A_dark-battlefield-map-style.md) | Bổ sung kiểu bản đồ nền tối (`DarkMapStyle`, `Theme.map_style`) cho `MapPlate` `map-journey` | `main` | 🟡 | ✅ Done | 2026-11-19 |
| [EPIC-018B](completed/EPIC-018B_inset-corner-footage-clip.md) | Hỗ trợ hiển thị lớp clip thu nhỏ ở góc khung (`rect`, `border`) cho `FootageLayer` `footage-clip` | `main` | 🟡 | ✅ Done | 2026-11-19 |
| [EPIC-018C](completed/EPIC-018C_document-highlight-and-underline.md) | Cài đặt hiệu ứng gạch chân và tô sáng vùng chữ trên tài liệu (`DocumentHighlight` `document-highlight`) | `main` | 🟡 | ✅ Done | 2026-11-19 |
| [EPIC-018D](completed/EPIC-018D_artillery-flash-and-shake-overlay.md) | Cài đặt hiệu ứng chớp sáng theo nhịp pháo đêm (`ArtilleryFlash` `artillery-flash` cho S24) | `main` | 🟢 | ✅ Done | 2026-11-19 |
| [EPIC-018E](completed/EPIC-018E_catalog-docs-and-gulf-of-tonkin-trial-frames.md) | Cập nhật danh mục FX, tài liệu `USAGE.md`/`fx.md` và xuất khung thử S01, S07, S08, S23, S24, S31 | `main` | 🟢 | ✅ Done | 2026-11-19 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-19 | EPIC-018A..E | Hoàn thành toàn bộ 5 task con, ảnh vàng `document-highlight`/`artillery-flash`, 7 khung thử thật `PRO006_*.jpg`, tài liệu và rà soát độc lập D-070 (`design_epic018.md`). |
| 2026-11-19 | Scaffold | Khởi tạo EPIC-018 từ [PRO-006](../../proposal/PRO-006.md), chia 5 task con (`EPIC-018A` đến `EPIC-018E`) theo mẫu `TASK_TEMPLATE.md`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt phương án trong [PRO-006](../../proposal/PRO-006.md) và xem khung thử sau EPIC-018E | EPIC-018E | Owner xem khung thử S01, S07, S08, S23, S24, S31 | 🟡 Open |
