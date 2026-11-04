# EPIC-005 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-005 - He van hanh du an
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Implement
    EPIC-005A R0 dọn trạng thái        :done, a, 2026-11-04, 1d
    EPIC-005B R1 xương sống giả thuyết :done, b, after a, 1d
    EPIC-005C R2 chiến lược, trạng thái :done, c, after b, 1d
    EPIC-005D R3 cưỡng chế             :done, d, after b, 1d
    EPIC-005E R4 gộp quy tắc           :done, e, after b, 1d
    EPIC-005F R5 chạy thử AMN-9        :f, after e, 1d
    Owner xac nhan he moi              :milestone, m1, after f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-005A](completed/EPIC-005A_r0-cleanup.md) | R0 | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-005B](completed/EPIC-005B_r1-assumption-backbone.md) | R1 | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-005C](completed/EPIC-005C_r2-strategy-status.md) | R2 | `main` | 🟡 | ✅ Done | 2026-11-04 |
| [EPIC-005D](completed/EPIC-005D_r3-enforcement.md) | R3 | `main` | 🟡 | ✅ Done | 2026-11-04 |
| [EPIC-005E](completed/EPIC-005E_r4-consolidation.md) | R4 | `main` | 🟡 | ✅ Done | 2026-11-04 |
| [EPIC-005F](incomplete/EPIC-005F_r5-pilot-amn9.md) | R5 | `main` | 🔴 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-04 | EPIC-005C, E | Xong R2 (trang chiến lược, trang trạng thái tự sinh) và R4 (gộp; 1.146 dòng quy tắc). R5 chờ sau De-risk AMN-8 (D-017). |
| 2026-11-04 | EPIC-005D | Xong R3: năm luật mới của bộ kiểm tra; giả định của ngách nằm ở tài liệu ngách (D-016). |
| 2026-11-04 | EPIC-005A, B | Xong R0 và R1; kiểm tra độc lập 17 phát hiện, đã xử lý phần không cần owner. |
| 2026-11-04 | Scaffold | Epic tạo sau khi owner chấp thuận PRO-002; 6 task con. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| PRO-002 điểm 4: mở rộng bộ kiểm tra | EPIC-005D | The owner (D-016) | ✅ Closed |
