# EPIC-002 — Tracking

- **Epic:** [README](README.md)
- **Status:** ⏸️ Tạm dừng (2026-11-03)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-002 - Discover ngach Lich su Trung Quoc
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-002A Nguồn tư liệu và độ phủ tiếng Anh           :active,      a, 2026-11-03, 1d
    EPIC-002B Đối thủ và thị trường                       :      b, 2026-11-03, 1d
    EPIC-002C Khả năng kiểm chứng                         :      c, 2026-11-03, 1d
    EPIC-002D Chính sách YouTube cho nội dung lịch sử bằng:      d, 2026-11-03, 1d
    EPIC-002E Nguồn hình                                  :      e, 2026-11-03, 1d
    EPIC-002F Ngách trong ngách và cách kể                :      f, after a, 1d
    EPIC-002G Tổng hợp                                    :      g, after f, 1d
    Owner duyet hoac loai ngach            :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-002A](incomplete/EPIC-002A_sourcing-english-coverage.md) | Nguồn tư liệu và độ phủ tiếng Anh | `main` | 🔴 | 🟡 Active | — |
| [EPIC-002B](incomplete/EPIC-002B_competitors-market.md) | Đối thủ và thị trường | `main` | 🔴 | 🟡 Active | — |
| [EPIC-002C](incomplete/EPIC-002C_verification-feasibility.md) | Khả năng kiểm chứng | `main` | 🔴 | 🔵 Planned | — |
| [EPIC-002D](incomplete/EPIC-002D_policy-ai-slop.md) | Chính sách YouTube cho nội dung lịch sử bằng AI | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-002E](incomplete/EPIC-002E_visual-sources.md) | Nguồn hình | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-002F](incomplete/EPIC-002F_micro-niche-hooks.md) | Ngách trong ngách và cách kể | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-002G](incomplete/EPIC-002G_synthesis.md) | Tổng hợp | `main` | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-03 | EPIC-002A, B | Đo 20 chủ đề và 16 kênh trên YouTube; ghi vào Discover §4 và DS-1 đến DS-7. |
| 2026-11-03 | Scaffold | Epic tạo theo yêu cầu của owner; 7 task con; thư mục `discover/` riêng. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt tư liệu bên thứ ba (ảnh CC0) nếu dùng | EPIC-002E, EPIC-002G | The owner | 🟡 Open |
