# EPIC-013 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)
Độ dài trong biểu đồ chỉ để dựng biểu đồ, chưa phải ước lượng giờ (TODO → Plan phase).

```mermaid
gantt
    title EPIC-013 - Ban sac hinh anh cua ngach trong vidkit
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Phases
    Lap epic                       :done, s1, 2026-11-15, 1d

    section Work
    EPIC-013A Theme properties     :a, after s1, 2d
    EPIC-013B Font roles           :b, after a, 1d
    EPIC-013C Label card painter   :crit, c, after b, 3d
    EPIC-013D Source tag dateline  :d, after b, 3d
    EPIC-013E Ruler timeline       :e, after b, 2d
    EPIC-013F Museum label map     :crit, f, after c, 3d
    EPIC-013G Pack values and trial :g, after f, 2d
    Owner approves trial           :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-013A](incomplete/EPIC-013A_theme-properties.md) | Thuộc tính diện mạo mới trong `Theme` và `pack.json` | `main` | 🟡 | 🔵 Planned | None |
| [EPIC-013B](incomplete/EPIC-013B_font-roles.md) | Vai trò chữ và họ chữ thứ hai | `main` | 🟡 | 🔵 Planned | None |
| [EPIC-013C](incomplete/EPIC-013C_label-card-painter.md) | Lớp vẽ thẻ nhãn phẳng cho FX-07, FX-09, FX-10 | `main` | 🔴 | 🔵 Planned | None |
| [EPIC-013D](incomplete/EPIC-013D_source-tag-dateline.md) | Thẻ nguồn và dòng định vị (hai hiệu ứng mới) | `main` | 🟡 | 🔵 Planned | None |
| [EPIC-013E](incomplete/EPIC-013E_ruler-timeline.md) | Thang thời gian kiểu thước (FX-15) | `main` | 🟡 | 🔵 Planned | None |
| [EPIC-013F](incomplete/EPIC-013F_museum-label-map.md) | Kiểu bản đồ nhãn bảo tàng (FX-08) | `main` | 🔴 | 🔵 Planned | None |
| [EPIC-013G](incomplete/EPIC-013G_pack-values-and-trial.md) | Ghi giá trị vào gói AMN-8 và AMN-13, dựng thử, owner duyệt | `main` | 🟡 | 🔵 Planned | None |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-15 | Scaffold | Epic lập, bảy task chia; chờ phiên khác viết mã. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Bộ công cụ chưa vẽ được bản đồ (D-083 phần C) | EPIC-013F | Task bản đồ của EPIC-009; nếu chưa có, F dừng | 🟡 Open |
| Owner xác nhận cách dùng chung mã cho hai ngách (câu hỏi 4 của PRO-004) | Toàn epic | Owner | 🟡 Open |
