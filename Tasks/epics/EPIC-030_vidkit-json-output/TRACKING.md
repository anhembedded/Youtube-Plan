# EPIC-030 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-29)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-030 - Dau ra JSON cho AI
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Thiet ke va ra thiet ke               :done,    s1, 2026-11-29, 1d

    section Work
    EPIC-030A Khung JSON, check, new              :done,    a, 2026-11-29, 1d
    EPIC-030B JSON cho build, scene, make         :done,    b, 2026-11-29, 1d
    EPIC-030C JSON cho review, frame, pacing, cutout, subtitles:done,    c, 2026-11-29, 1d
    EPIC-030D Ra doc lap A den C                  :done,    d, 2026-11-29, 1d
    Dong epic                             :milestone, m1, 2026-11-29, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-030A](completed/EPIC-030A_json-envelope-check-and-new.md) | Khung JSON, `video-check`, `video-new` | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-030B](completed/EPIC-030B_json-build-scene-make.md) | `video-build`, `video-scene`, `video-make` | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-030C](completed/EPIC-030C_json-review-frame-pacing-cutout-subtitles.md) | `video-review`, `video-frame`, `video-pacing`, `video-cutout`, `video-subtitles` | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-030D](completed/EPIC-030D_review-a-to-c.md) | Rà độc lập A đến C | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Thiết kế, rà thiết kế vòng 1 và sửa; chia 4 task. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| EPIC-026E dùng khung của A cho `video-next` | EPIC-026E | Executor của 026E | 🟡 Open |
