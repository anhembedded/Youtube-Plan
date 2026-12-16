# EPIC-051 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** 🟡 In progress (`4/5`; `A`, `B`, `C`, `D` xong)
- **Target completion:** None — no fixed calendar deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-051 - Post EP-06 Vidkit QA and Effort Reduction
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    EP-06 retrospective and D-234         :done,    s1, 2026-12-16, 1d

    section Work
    EPIC-051A Design vidkit BP-08 & 1fps  :done,    tA, 2026-12-16, 2d
    EPIC-051D Prepublish & workflow close :done,    tD, 2026-12-16, 1d
    EPIC-051B Implement BP-08 lint rules  :done,    tB, after tA, 2d
    EPIC-051C Implement draft-fps & grid  :done,    tC, after tA, 2d
    EPIC-051E Independent code review     :         tE, after tB, 1d
    Epic exit milestone                   :milestone, m1, after tE, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| `EPIC-051A` | [Design vidkit `BP-08` lint, `--draft-fps 1` & `safezone`](completed/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md) | `main` | 🟡 | ✅ Done | 2026-12-16 |
| `EPIC-051D` | [Prepublish `PP-18` & 1-step close workflow](completed/EPIC-051D_streamline-handoff-prepublish-and-video-close.md) | `main` | 🟢 | ✅ Done | 2026-12-16 |
| `EPIC-051B` | [Implement `BP-08` lint rules in `tools/vidkit`](completed/EPIC-051B_implement-vidkit-bp08-lint-rules.md) | `main` | 🟡 | ✅ Done | 2026-12-16 |
| `EPIC-051C` | [Implement `--draft-fps 1` and `safezone` overlay](completed/EPIC-051C_implement-draft-fps-1-and-safezone-overlay.md) | `main` | 🟡 | 🔵 Planned (`Ready`) | — |
| `EPIC-051E` | [Independent review of code & workflows](incomplete/EPIC-051E_independent-review-vidkit-and-handoff.md) | `main` | 🟢 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-16 | `EPIC-051A` | Done: thiết kế v0.3, hai vòng rà soát độc lập (*PASS WITH FIXES* ×2, đã sửa); `B`, `C` nâng `Ready`; `VK-182` thay `VK-180` (trùng `EPIC-050C`). |
| 2026-12-16 | `EPIC-051B` | Done: `VK-178`, sáu luật `BP-08`, `0` cảnh báo trên `EP-06`; rà soát độc lập *PASS WITH FIXES* (ba test kiến trúc đỏ, đã sửa; giới hạn ghi ở thiết kế). |
| 2026-12-16 | `EPIC-051D` | Done: `PP-18`, manifest chọn theo ngôn ngữ và hình dạng (sửa đo nhầm file Short/Long), `.mkv` ở worktree anh em, quy tắc hậu `HG-2` và đóng tập 1 lượt; rà soát độc lập *PASS WITH FIXES*, đã sửa. |
| 2026-12-16 | Scaffold | Epic created following `EP-06` post-mortem and [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Design lock in `EPIC-051A` | `EPIC-051B`, `EPIC-051C` | Thiết kế v0.3 đã khóa (`2026-12-16`) | ✅ Closed |
