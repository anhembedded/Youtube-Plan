# EPIC-022 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-26) — Discover mỏng xong, chờ owner quyết Gate 2
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-022 - Discover AMN-14 Everything Explained
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    Q-035 Chot tru cot va ten kenh       :done,    q1, 2026-11-26, 1d
    EPIC-022A Khao sat DA-1 den DA-9     :done,    a, 2026-11-26, 1d
    EPIC-022B Tong hop va de xuat Gate 2 :done,    b, 2026-11-26, 1d
    Owner duyet Gate 2 AMN-14            :active,  milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-022A](completed/EPIC-022A_research-areas.md) | Khảo sát `DA-1` đến `DA-9` | `main` | 🔴 | ✅ Done | 2026-11-26 |
| [EPIC-022B](completed/EPIC-022B_synthesis.md) | Tổng hợp `DA-10`, chấm và đề xuất Gate 2 | `main` | 🟡 | ✅ Done | 2026-11-26 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-26 | `EPIC-022A/B` | Chốt `Q-035`, đo `SRC-479`, hoàn tất Discover mỏng `AMN-14` và trình Gate 2 có điều kiện. |
| 2026-11-26 | Scaffold | Khởi tạo `EPIC-022` và khung `AMN-14` theo [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md); chờ `Q-035`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| [Q-035](../../../Docs/README.md#5-open-question-register): chốt 1–2 trụ cột mũi nhọn (`4B`), tên kênh `ConMeoBietBoi`, mức lộ mặt Hybrid | `EPIC-022A`, `EPIC-022B` | Owner trả lời `PIL-01 + PIL-02`, `ConMeoBietBoi`, Hybrid | ✅ Resolved |
| Quyết định Gate 2 và phương án trần 2 ngách ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md)) | Mở De-risk `AMN-14` (ngoài `EPIC-022`) | The owner duyệt Gate 2 và thu xếp 1 suất De-risk | 🟡 Open |
