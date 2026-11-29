# EPIC-033 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-033 - Dung theo beat
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Thiet ke va ra thiet ke               :done,    s1, 2026-11-29, 1d

    section Phan 1
    EPIC-033A Do ban final va doan dem    :         a, after s1, 1d
    EPIC-033B Thu muc theo beat           :         b, after s1, 1d
    Cong D-188 3.6                        :milestone, g1, after a, 0d

    section Phan 2
    EPIC-033C Dem doan khong suy hao      :         c, after g1, 2d
    EPIC-033D Khoa cua tung beat          :         d, after c, 2d
    EPIC-033E Ra doc lap B den D          :         e, after b d, 1d
    EPIC-033F Bo dung dung dem            :         f, after e, 2d
    EPIC-033G video-build dung dem        :         gg, after f, 2d
    EPIC-033H Ra doc lap F den G          :         h, after gg, 1d
    Dong epic                             :milestone, m1, after h, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-033A](incomplete/EPIC-033A_measure-final-render-and-segment-cache.md) | Đo bản final và đoạn đệm | `main` / không PR | 🟢 | 🔵 Planned | — |
| [EPIC-033B](incomplete/EPIC-033B_per-beat-folders-and-previews.md) | Thư mục theo beat | `main` / không PR | 🟢 | 🔵 Planned | — |
| [EPIC-033C](incomplete/EPIC-033C_lossless-segment-cache.md) | Đệm đoạn không suy hao | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-033D](incomplete/EPIC-033D_beat-keys.md) | Khóa của từng beat | `main` / không PR | 🔴 | 🔵 Planned | — |
| [EPIC-033E](incomplete/EPIC-033E_review-b-to-d.md) | Rà độc lập B đến D | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-033F](incomplete/EPIC-033F_cached-segment-renderer.md) | Bộ dựng dùng đệm | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-033G](incomplete/EPIC-033G_video-build-uses-frame-cache.md) | `video-build` dùng đệm | `main` / không PR | 🟡 | 🔵 Planned | — |
| [EPIC-033H](incomplete/EPIC-033H_review-f-to-g.md) | Rà độc lập F đến G | `main` / không PR | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Q-043 | Owner duyệt (SRC-527). |
| 2026-11-29 | Scaffold | Thiết kế D-188, rà vòng 1 và sửa; chia 8 task. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Cổng D-188 §3.6 (số đo của A) | C, D, F, G, H | Executor của A | 🟡 Open |
| Owner duyệt Q-043 (`render.Segment` vào `VK-49`) | C | Owner | ✅ Resolved (SRC-527) |
