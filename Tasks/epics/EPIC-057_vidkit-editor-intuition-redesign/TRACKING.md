# EPIC-057 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** 🟡 In progress (`2/6` · `EPIC-057A/B` Done; `C1–C3` Ready)
- **Target completion:** None — no deadline (ưu tiên chất lượng thiết kế theo yêu cầu owner ngày 2026-12-30)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-057 - Vidkit Editor Intuition Audit and Redesign
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Epic scaffold and tracking            :done,    s1, 2026-12-30, 1d

    section Work
    EPIC-057A Audit editor intuition      :done,    a, after s1, 1d
    EPIC-057B Redesign philosophy spec    :done,    b, after a, 1d
    Owner design approval (OPT-B)         :milestone, crit, done, m0, after b, 0d
    EPIC-057C1 Foundation and lint fixes  :active,  c1, after m0, 1d
    EPIC-057C2 Origin parallax and cut    :         c2, after c1, 1d
    EPIC-057C3 Continuous shot and comic  :         c3, after c2, 2d
    EPIC-057D Independent pattern review  :         d, after c3, 1d
    Epic exit check                       :milestone, m1, after d, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-057A](completed/EPIC-057A_audit-editor-intuition-mechanisms.md) | Rà soát toàn bộ cơ chế dựng `vidkit` theo trực giác editor (`RF-nn`) | `main` (chưa commit) | 🟡 | ✅ Done | 2026-12-30 |
| [EPIC-057B](completed/EPIC-057B_redesign-editor-philosophy-and-spec.md) | Thiết kế lại triết lý user-end, chính sách lint và lộ trình chuyển đổi (`D-251` `OPT-B`) | `main` (chưa commit) | 🔴 | ✅ Done | 2026-12-30 |
| [EPIC-057C1](incomplete/EPIC-057C1_foundation-lint-bugs-and-camera-hold.md) | Nền an toàn: bug `Finding`, hold-frame, kiểm `scale`, bỏ clamp ngầm, severity | `main` (chưa nhánh) | 🟡 | 🔵 Ready | TBD |
| [EPIC-057C2](incomplete/EPIC-057C2_origin-parallax-and-default-cut.md) | Đổi mặc định mới: `parallax_px` neo `0` & bỏ trống `transition` = hard cut | `main` (chưa nhánh) | 🔴 | 🔵 Ready | TBD |
| [EPIC-057C3](incomplete/EPIC-057C3_continuous-shot-and-comic-phase.md) | Continuous visual shot xuyên beat thoại & pha liên tục `comic` | `main` (chưa nhánh) | 🔴 | 🔵 Ready | TBD |
| [EPIC-057D](incomplete/EPIC-057D_redesign-pattern-review.md) | Rà soát độc lập diff, contact sheet `>= 3 fps` và design pattern | `main` (chưa nhánh) | 🟡 | 🔵 Draft | TBD |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-30 | `D-251` | Owner chốt **`OPT-B`**, đóng `EPIC-057B`, tách `EPIC-057C` thành `C1`, `C2`, `C3` (`Ready`). |
| 2026-12-30 | `EPIC-057B` | Soạn [D-251](../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) (`Proposed`, kiến nghị `OPT-C`); chờ owner duyệt. |
| 2026-12-30 | `EPIC-057A` | Hoàn tất kiểm toán 7 nhóm cơ chế (`25 RF-nn`), xuất `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md`. |
| 2026-12-30 | Scaffold | Khởi tạo `EPIC-057`, tách 4 task con (`A` Ready, `B–D` Draft). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Kết quả kiểm toán `RF-nn` từ `EPIC-057A` | `EPIC-057B`, `EPIC-057C` | Hoàn tất `Editor-Intuition-Audit.md` | ✅ Resolved |
| Owner duyệt phương án thiết kế lại triết lý (`D-nnn`) | `EPIC-057C1..C3`, `EPIC-057D` | Owner chốt `OPT-B` tại `D-251` (2026-12-30) | ✅ Resolved |
