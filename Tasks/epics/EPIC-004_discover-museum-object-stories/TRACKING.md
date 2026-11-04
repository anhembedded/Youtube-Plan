# EPIC-004 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done — Gate 2 duyệt 2026-11-04
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-004 - Discover hien vat bao tang
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-004A Định vị và góc hẹp                 :done, a, 2026-11-04, 1d
    EPIC-004B Nguồn và giấy phép                 :done, b, after a, 1d
    EPIC-004C Đối thủ                            :done, c, after a, 1d
    EPIC-004D Chính sách                         :done, d, 2026-11-04, 1d
    EPIC-004E Sản xuất ước tính                  :done, e, after b, 1d
    EPIC-004F Tổng hợp                           :done, f, after e, 1d
    EPIC-004G Tâm lý xã hội hành vi thị trường   :done, g, after f, 1d
    Owner duyet Gate 2 AMN-8                     :done, milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-004A](completed/EPIC-004A_positioning.md) | Định vị và góc hẹp | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-004B](completed/EPIC-004B_sources-licences.md) | Mỏ nguyên liệu và giấy phép | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-004C](completed/EPIC-004C_competitors.md) | Đối thủ | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-004D](completed/EPIC-004D_policy.md) | Chính sách | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-004E](completed/EPIC-004E_production-estimate.md) | Chuỗi sản xuất ước tính | `main` | 🟡 | ✅ Done | 2026-11-04 |
| [EPIC-004G](completed/EPIC-004G_psychology-society-behaviour-market.md) | Tâm lý, xã hội, hành vi, thị trường | `main` | 🔴 | ✅ Done | 2026-11-04 |
| [EPIC-004F](completed/EPIC-004F_synthesis.md) | Tổng hợp | `main` | 🟡 | ✅ Done | 2026-11-04 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-04 | EPIC-004G | Xong (SRC-133 đến SRC-140); chờ owner duyệt Gate 2. |
| 2026-11-04 | EPIC-004G | Thêm sau khi đối chiếu mười mảng bằng chứng; Gate 2 treo. |
| 2026-11-04 | EPIC-004A đến F | Xong Discover: nguồn CC0 (SRC-126 đến SRC-129), số đo API (SRC-130), video ngắn (SRC-131); chờ owner duyệt Gate 2. |
| 2026-11-04 | Scaffold | Epic tạo theo yêu cầu của owner; 6 task con. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt Gate 2 trước mọi việc De-risk | Sau EPIC-004F | The owner | 🔵 Chưa tới |
