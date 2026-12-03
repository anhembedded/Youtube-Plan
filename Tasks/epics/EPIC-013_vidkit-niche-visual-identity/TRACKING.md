# EPIC-013 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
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
    EPIC-013A Theme properties     :done, a, after s1, 1d
    EPIC-013B Font roles           :done, b, after a, 1d
    EPIC-013C Label card painter   :done, c, after b, 1d
    EPIC-013D Source tag dateline  :done, d, after b, 1d
    EPIC-013E Ruler timeline       :done, e, after b, 1d
    EPIC-013F Museum label map     :done, f, after c, 3d
    EPIC-013G AMN-8 pack values     :g, after f, 2d
    EPIC-013H AMN-13 pack values    :h, after f, 2d
    Owner approves trials          :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-013A](completed/EPIC-013A_theme-properties.md) | Thuộc tính diện mạo mới trong `Theme` và `pack.json` | `main` | 🟡 | 🟢 Done | None |
| [EPIC-013B](completed/EPIC-013B_font-roles.md) | Vai trò chữ và họ chữ thứ hai | `main` | 🟡 | 🟢 Done | None |
| [EPIC-013C](completed/EPIC-013C_label-card-painter.md) | Lớp vẽ thẻ nhãn phẳng cho `info-card`, `question-card`, `two-layer-card` | `main` | 🔴 | 🟢 Done | None |
| [EPIC-013D](completed/EPIC-013D_source-tag-dateline.md) | Thẻ nguồn và dòng định vị (hai hiệu ứng mới) | `main` | 🟡 | 🟢 Done | None |
| [EPIC-013E](completed/EPIC-013E_ruler-timeline.md) | Thang thời gian kiểu thước (`timeline`) | `main` | 🟡 | 🟢 Done | None |
| [EPIC-013F](completed/EPIC-013F_museum-label-map.md) | Kiểu bản đồ nhãn bảo tàng (`map-journey`) | `main` | 🔴 | 🟢 Done | None |
| [EPIC-013G](incomplete/EPIC-013G_pack-values-and-trial.md) | AMN-8: ghi giá trị vào gói, dựng thử, owner duyệt (phiên ngách AMN-8) | `main` | 🟡 | 🟡 In progress | None |
| [EPIC-013H](incomplete/EPIC-013H_amn13-pack-values-and-trial.md) | AMN-13: ghi giá trị vào gói, dựng thử, owner duyệt (phiên ngách AMN-13) | `main` | 🟡 | 🟡 In progress | None |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-15 | G | Gói AMN-8 ghi `theme` và `fonts`; năm khung thử dựng; ba lỗi bộ công cụ chuyển cho phiên viết mã. |
| 2026-11-15 | G, H | Owner: A đến E do một phiên viết mã, sau đó mỗi ngách tự làm phần giá trị của mình; G tách thành G (AMN-8) và H (AMN-13). |
| 2026-11-15 | Scaffold | Epic lập, tám task chia (G, H tách theo ngách); chờ phiên khác viết mã. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Bộ công cụ chưa vẽ được bản đồ (D-083 phần C) | EPIC-013F | Task bản đồ của EPIC-009; nếu chưa có, F dừng | 🟡 Open |
| Owner xác nhận cách dùng chung mã cho hai ngách (câu hỏi 4 của PRO-004) | Toàn epic | Owner | 🟡 Open |
