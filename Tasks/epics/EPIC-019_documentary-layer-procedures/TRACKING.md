# EPIC-019 — Tracking

- **Epic:** [EPIC-019](README.md)
- **Status:** ✅ Done (2026-11-20)
- **Target completion:** None — không có hạn; mỗi kỹ năng chờ Owner duyệt trước khi kỹ năng kế tiếp bắt đầu
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-019 - Mỗi tầng một kỹ năng
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lập epic và task :done, s1, 2026-11-20, 1d

    section Work
    EPIC-019A set-editorial-direction :done, a, after s1, 1d
    EPIC-019B build-evidence-ledger :done, b, after a, 1d
    EPIC-019C design-director-blueprint :done, c, after b, 1d
    EPIC-019D architect-story :done, d, after c, 1d
    EPIC-019E write-script :done, e, after d, 1d
    EPIC-019F rà soát write-storyboard :done, f, after e, 1d
    EPIC-019G rà soát review-preproduction :done, g, after f, 1d
    EPIC-019H validate-production :done, h, after g, 1d
    EPIC-019I bỏ produce-video :done, i, after h, 1d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-019A](completed/EPIC-019A_set-editorial-direction.md) | Kỹ năng tầng 1 `set-editorial-direction` viết xong và Owner duyệt | — | 🟢 | ✅ Merged | 2026-11-20 |
| [EPIC-019B](completed/EPIC-019B_build-evidence-ledger.md) | Kỹ năng tầng 2 `build-evidence-ledger` viết xong và Owner duyệt | — | 🟡 | ✅ Merged | 2026-11-20 |
| [EPIC-019C](completed/EPIC-019C_design-director-blueprint.md) | Kỹ năng tầng 3 `design-director-blueprint` viết xong và Owner duyệt | — | 🟢 | ✅ Merged | 2026-11-20 |
| [EPIC-019D](completed/EPIC-019D_architect-story.md) | Kỹ năng tầng 4 `architect-story` viết xong và Owner duyệt | — | 🟢 | ✅ Merged | 2026-11-20 |
| [EPIC-019E](completed/EPIC-019E_write-script.md) | Kỹ năng tầng 5 `write-script` viết xong và Owner duyệt | — | 🟡 | ✅ Merged | 2026-11-20 |
| [EPIC-019F](completed/EPIC-019F_review-write-storyboard.md) | Rà soát kỹ năng tầng 6 `write-storyboard` và Owner duyệt | — | 🟡 | ✅ Merged | 2026-11-20 |
| [EPIC-019G](completed/EPIC-019G_review-layer-7.md) | Rà soát kỹ năng tầng 7 `review-preproduction` và Owner duyệt | — | 🟡 | ✅ Merged | 2026-11-20 |
| [EPIC-019H](completed/EPIC-019H_validate-production.md) | Kỹ năng tầng 8 `validate-production` viết xong và Owner duyệt | — | 🟡 | ✅ Merged | 2026-11-20 |
| [EPIC-019I](completed/EPIC-019I_retire-produce-video.md) | Bỏ kỹ năng `produce-video` | — | 🔴 | ✅ Merged | 2026-11-20 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-20 | EPIC-019I | `produce-video` đã xóa theo chỉ đạo của Owner; epic xong. |
| 2026-11-20 | EPIC-019H | Tầng 8 xong, Owner duyệt; EPIC-019I bắt đầu. |
| 2026-11-20 | EPIC-019G | Tầng 7 xong (đổi tên review-preproduction), Owner duyệt; EPIC-019H bắt đầu. |
| 2026-11-20 | EPIC-019F | Rà soát tầng 6 xong, Owner duyệt; EPIC-019G bắt đầu. |
| 2026-11-20 | EPIC-019E | Kỹ năng tầng 5 viết xong, Owner duyệt; EPIC-019F bắt đầu. |
| 2026-11-20 | EPIC-019D | Kỹ năng tầng 4 viết xong, Owner duyệt; EPIC-019E bắt đầu. |
| 2026-11-20 | EPIC-019C | Kỹ năng tầng 3 viết xong, Owner duyệt; EPIC-019D bắt đầu. |
| 2026-11-20 | EPIC-019B | Kỹ năng tầng 2 viết xong, Owner duyệt; EPIC-019C bắt đầu. |
| 2026-11-20 | EPIC-019A | Kỹ năng tầng 1 viết xong, Owner duyệt. |
| 2026-11-20 | EPIC-019B | Bắt đầu; Owner chốt `Evidence/` của ngách; sửa 11 file hệ thống. |
| 2026-11-20 | Scaffold | Tạo epic và 9 task con từ yêu cầu của Owner; chưa làm task nào. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt từng kỹ năng trước khi bắt đầu kỹ năng kế tiếp | EPIC-019B đến EPIC-019I | Owner | 🟡 Open |
