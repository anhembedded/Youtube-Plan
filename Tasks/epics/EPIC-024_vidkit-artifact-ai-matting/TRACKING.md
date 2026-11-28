# EPIC-024 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (`EPIC-024A` Ready)
- **Target completion:** None — no deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-024 - vidkit Local AI Artifact Alpha Matting
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Design Lock
    EPIC-024A Design VK-93 and DI contract   :active,  a, 2026-11-29, 1d
    Design Gate                              :milestone, m1, after a, 0d

    section Phase 2 Implementation and Review
    EPIC-024B Implement matting port and CLI :         b, after m1, 2d
    EPIC-024C Independent D-070 review       :         c, after b, 1d
    Completion Gate                          :milestone, m2, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-024A](incomplete/EPIC-024A_design-artifact-ai-matting.md) | Thiết kế & khóa `VK-93` cho công cụ tách nền AI | `main` | 🟡 | 🔵 Ready | — |
| [EPIC-024B](incomplete/EPIC-024B_implement-artifact-matting-cli.md) | Cài đặt cổng tách nền `BiRefNet + pymatting` & CLI | `main` | 🟡 | 📝 Draft | — |
| [EPIC-024C](incomplete/EPIC-024C_review-and-verify-matting.md) | Rà soát độc lập `D-070` & nghiệm thu thực tế `AMN-8` | `main` | 🟡 | 📝 Draft | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Khởi tạo `EPIC-024` trực tiếp theo chỉ đạo Owner (`PRO-012 -> epic luôn`); khóa `EPIC-024A` ở trạng thái `Ready`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Khóa ranh giới mô-đun & đặc tả `VK-93` ở `EPIC-024A` | `EPIC-024B`, `EPIC-024C` | Chạy `EPIC-024A` | 🟡 Open |
