# EPIC-037 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-12-02) — Discover mỏng xong, chờ owner quyết Gate 2
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-037 - Discover AMN-15 English Learning System
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    D-202 Mo ngach 15 va nang tran WIP   :done,    d1, 2026-12-02, 1d
    Q-050 Chot pham vi khao sat (D-203)  :done,    q1, 2026-12-02, 1d
    EPIC-037A Khao sat DA-1 den DA-9     :done,    a, 2026-12-02, 1d
    EPIC-037B Tong hop va de xuat Gate 2 :done,    b, 2026-12-02, 1d
    Owner duyet Gate 2 AMN-15            :active,  milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-037A](completed/EPIC-037A_research-areas.md) | Khảo sát `DA-1` đến `DA-9` và đo YouTube VN | `main` | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-037B](completed/EPIC-037B_synthesis.md) | Tổng hợp `DA-10`, chấm và đề xuất Gate 2 | `main` | 🟡 | ✅ Done | 2026-12-02 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-02 | `EPIC-037A/B` | Đo `SRC-546.tsv` (`124` dòng VN), hoàn tất `Discover.md v1.0`, ghi `R-42..R-47`, `A38..A43`, `DS-25` và trình Gate 2 (`SL-04`). |
| 2026-12-02 | `Q-050` / `D-203` | Owner duyệt phương án đề xuất của `Q-050` ([D-203](../../../Docs/Decisions/D-203_amn15-discover-scope-q050.md)); mở khóa `EPIC-037A`. |
| 2026-12-02 | Scaffold | Khởi tạo `EPIC-037` và khung `AMN-15` theo [D-202](../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md); mở [Q-050](../../../Docs/README.md#5-open-question-register). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| [Q-050](../../../Docs/README.md#5-open-question-register): chốt phạm vi khảo sát `AMN-15` | `EPIC-037A`, `EPIC-037B` | Owner duyệt phương án đề xuất ([D-203](../../../Docs/Decisions/D-203_amn15-discover-scope-q050.md)) | ✅ Resolved |
| Quyết định Gate 2 của `AMN-15` ([Discover §8](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#8-conclusion-and-gate-2)) | Mở De-risk `AMN-15` (ngoài `EPIC-037`) | The owner duyệt Gate 2 (`SL-04`, kèm rà tải `C3`) | 🟡 Open |
