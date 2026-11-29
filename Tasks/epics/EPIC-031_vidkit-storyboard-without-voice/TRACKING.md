# EPIC-031 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-29)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-031 - Storyboard khong can giong
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Thiet ke va ra thiet ke               :done,    s1, 2026-11-29, 1d

    section Work
    EPIC-031A Thoi gian uoc luong, am thanh im    :done,    a, 2026-11-29, 1d
    EPIC-031B Lenh video-storyboard               :done,    b, 2026-11-29, 1d
    EPIC-031C Scenes override va hướng dẫn                   :done,    c, 2026-11-29, 1d
    EPIC-031D Ra doc lap A den C                  :done,    d, 2026-11-29, 1d
    Dong epic                             :milestone, m1, 2026-11-29, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-031A](completed/EPIC-031A_estimated-timing-and-silent-audio.md) | Thời gian ước lượng, âm thanh im | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-031B](completed/EPIC-031B_storyboard-command-and-sheet.md) | Lệnh `video-storyboard` và tờ khung | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-031C](completed/EPIC-031C_scenes-override-and-guide.md) | `--scenes`, hướng dẫn bước 3 và 7 | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-031D](completed/EPIC-031D_review-a-to-c.md) | Rà độc lập A đến C | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Q-038 | Owner duyệt (SRC-522). |
| 2026-11-29 | Scaffold | Thiết kế, rà thiết kế vòng 1 và sửa; chia 4 task. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt Q-038 (`project.StoryboardOptions`) | B | Owner | ✅ Resolved (SRC-522) |
