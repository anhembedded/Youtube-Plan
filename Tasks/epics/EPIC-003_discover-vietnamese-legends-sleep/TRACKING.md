# EPIC-003 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-003 - Discover truyen co Viet Nam de ngu
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Discover
    EPIC-003A Kho truyện và độ phủ tiếng Anh          :done, a, 2026-11-03, 1d
    EPIC-003B Thị trường video để ngủ                 :done, b, 2026-11-03, 1d
    EPIC-003C Kiểm chứng                              :done, c, after a, 1d
    EPIC-003D Chính sách                              :done, d, 2026-11-03, 1d
    EPIC-003E Hình                                    :active, e, 2026-11-03, 1d
    EPIC-003F Sản xuất                                :done, f, after b, 1d
    EPIC-003G Tổng hợp                                : g, after c, 1d
    Owner duyet hoac loai ngach              :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-003A](completed/EPIC-003A_tale-stock-coverage.md) | Kho truyện và độ phủ tiếng Anh | `main` | 🔴 | ✅ Done | 2026-11-03 |
| [EPIC-003B](completed/EPIC-003B_sleep-market.md) | Thị trường video để ngủ | `main` | 🔴 | ✅ Done | 2026-11-03 |
| [EPIC-003C](completed/EPIC-003C_source-verification.md) | Kiểm chứng | `main` | 🟡 | ✅ Done | 2026-11-03 |
| [EPIC-003D](completed/EPIC-003D_policy.md) | Chính sách | `main` | 🔴 | ✅ Done | 2026-11-03 |
| [EPIC-003E](incomplete/EPIC-003E_visuals.md) | Hình | `main` | 🟡 | 🟡 Active | — |
| [EPIC-003F](completed/EPIC-003F_production-cost.md) | Sản xuất | `main` | 🔴 | ✅ Done | 2026-11-03 |
| [EPIC-003G](incomplete/EPIC-003G_synthesis.md) | Tổng hợp | `main` | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-03 | EPIC-003A, B, C | Xong: kho truyện, nhịp đăng, kiểm chứng truyện thử; E một phần (SRC-96 đến SRC-102). |
| 2026-11-03 | EPIC-003D, F | Xong: chính sách (§4.3) và chi phí giọng ước tính (§4.4). |
| 2026-11-03 | EPIC-003A, B | Đo 20 truyện (SRC-91) và mảng ngủ (SRC-92, SRC-93); ghi DS-1 đến DS-6. |
| 2026-11-03 | Scaffold | Epic tạo theo yêu cầu của owner; 7 task con. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt công cụ hoặc nguồn hình (nếu cần) | EPIC-003E | The owner | 🟡 Open |
