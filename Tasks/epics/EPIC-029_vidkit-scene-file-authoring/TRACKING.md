# EPIC-029 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-29) · 8/8 task hoàn tất
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-029 - Viet scenes.json chac tay
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Thiet ke va ra thiet ke               :done,    s1, 2026-11-29, 1d

    section Work
    EPIC-029A Danh muc khoa cot loi               :done,    a, after s1, 2d
    EPIC-029B Danh muc khoa `map-journey` den `editorial-title`       :done,    b, after a, 2d
    EPIC-029C Bo doc dung danh muc                :done,    c, after b, 2d
    EPIC-029D Ra doc lap A den C                  :done,    d, after c, 1d
    EPIC-029F Moi canh mot tep                    :done,    f, after d, 2d
    EPIC-029E Gian do va video-describe           :done,    e, after d, 2d
    EPIC-029G Lenh video-scenes-split             :done,    g, after f, 1d
    EPIC-029H Ra doc lap E den G                  :done,    h, after e g, 1d
    Dong epic                             :done, milestone, m1, after h, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-029A](completed/EPIC-029A_key-catalogue-core.md) | Danh mục khóa: cấp tệp, cảnh, FX-01 đến FX-07 | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-029B](completed/EPIC-029B_key-catalogue-rich-effects.md) | Danh mục khóa FX-08 đến FX-29 | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-029C](completed/EPIC-029C_reader-uses-catalogue.md) | Bộ đọc kiểm khóa và kiểu | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-029D](completed/EPIC-029D_review-a-to-c.md) | Rà độc lập A đến C | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-029F](completed/EPIC-029F_scene-include-files.md) | Mỗi cảnh một tệp qua `include` | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-029E](completed/EPIC-029E_schema-and-describe.md) | Giản đồ JSON, `KEYS.md`, `video-describe` | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-029G](completed/EPIC-029G_scenes-split-command.md) | Lệnh `video-scenes-split` | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-029H](completed/EPIC-029H_review-e-to-g.md) | Rà độc lập E đến G | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Q-038 | Owner duyệt (SRC-522). |
| 2026-11-29 | Scaffold | Thiết kế, rà thiết kế vòng 1 và sửa; chia 8 task. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt Q-038 (ngoại lệ `VK-49`) | A, E, G | Owner | ✅ Resolved (SRC-522) |
