# EPIC-041 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-041 - vidkit timeline.json
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    PRO-013 accepted and task breakdown  :done,    s1, 2026-12-04, 1d

    section Work
    EPIC-041A Design and review          :active,  a, 2026-12-04, 2d
    EPIC-041B Read and compile           :         b, after a, 3d
    EPIC-041C Audio and subtitles        :         c, after a, 3d
    EPIC-041D Lint and report            :         d, after a, 2d
    EPIC-041E Rebuild Pilot 01 long EN   :         e, after c, 2d
    EPIC-041F Docs and code review    :         f, after e, 2d
    EPIC-041G Remove scenes.json path    :         g, after f, 2d
    Exit check                           :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-041A](incomplete/EPIC-041A_design-timeline-json.md) | Thiết kế và rà soát | `main` | 🔴 | 🟡 Active | — |
| [EPIC-041B](incomplete/EPIC-041B_read-and-compile-timeline.md) | Đọc và biên dịch | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-041C](incomplete/EPIC-041C_place-audio-and-subtitles.md) | Âm thanh và phụ đề | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-041D](incomplete/EPIC-041D_timeline-lint-and-report.md) | Lint và lệnh in timeline | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-041E](incomplete/EPIC-041E_rebuild-pilot01-long-en.md) | Dựng lại bản dài EN Pilot 01 | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-041F](incomplete/EPIC-041F_docs-and-code-review.md) | Tài liệu, kỹ năng, rà soát mã | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-041G](incomplete/EPIC-041G_remove-scenes-json-path.md) | Gỡ đường `scenes.json` | `main` | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-04 | Scaffold | Epic tạo từ PRO-013 (D-213), bảy task; A bắt đầu. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Thiết kế A được rà soát độc lập | B, C, D | Người rà soát có ngữ cảnh riêng | 🟡 Open |
