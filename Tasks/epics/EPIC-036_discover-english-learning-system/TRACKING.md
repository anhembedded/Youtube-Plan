# EPIC-036 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress — đang chạy `EPIC-036A` (đã chốt `Q-047` ở [D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md))
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-036 - Discover AMN-15 English Learning System
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    D-199 Mo ngach 15 va nang tran WIP   :done,    d1, 2026-12-02, 1d
    Q-047 Chot pham vi khao sat          :done,    q1, after d1, 1d
    EPIC-036A Khao sat DA-1 den DA-9     :active,  a, after q1, 1d
    EPIC-036B Tong hop va de xuat Gate 2 :         b, after a, 1d
    Owner duyet Gate 2 AMN-15            :milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-036A](incomplete/EPIC-036A_research-areas.md) | Khảo sát `DA-1` đến `DA-9` và đo YouTube VN | `main` | 🔴 | 🟡 Active | — |
| [EPIC-036B](incomplete/EPIC-036B_synthesis.md) | Tổng hợp `DA-10`, chấm và đề xuất Gate 2 | `main` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-02 | `Q-047` / `D-200` | Owner duyệt phương án đề xuất của `Q-047` ([D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md)); mở khóa `EPIC-036A`. |
| 2026-12-02 | Scaffold | Khởi tạo `EPIC-036` và khung `AMN-15` theo [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md); mở [Q-047](../../../Docs/README.md#5-open-question-register). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| [Q-047](../../../Docs/README.md#5-open-question-register): chốt phạm vi *Made for Kids* (lớp nhỏ vs 16+), trục định dạng, giọng đọc và điểm vào MVP | `EPIC-036A`, `EPIC-036B` | Owner duyệt phương án đề xuất ([D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md)) | ✅ Resolved |
