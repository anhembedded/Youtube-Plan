# EPIC-024 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Complete (2026-11-29) — owner chấp nhận các điểm còn mở ([SRC-520](../../../Docs/README.md#7-source-register))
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
    EPIC-024A Design VK-93 and DI contract   :done,    a, 2026-11-29, 1d
    Design Gate                              :milestone, m1, after a, 0d

    section Phase 2 Implementation and Review
    EPIC-024B Implement matting port and CLI :done,    b, 2026-11-29, 1d
    EPIC-024C Independent D-070 review       :done,    c, 2026-11-29, 1d
    Completion Gate                          :milestone, m2, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-024A](completed/EPIC-024A_design-artifact-ai-matting.md) | Thiết kế & khóa `VK-93` cho công cụ tách nền AI | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-024B](completed/EPIC-024B_implement-artifact-matting-cli.md) | Cài đặt cổng tách nền `BiRefNet + pymatting` & CLI | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-024C](completed/EPIC-024C_review-and-verify-matting.md) | Rà soát độc lập `D-070` & nghiệm thu thực tế `AMN-8` | `main` | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Khởi tạo `EPIC-024` trực tiếp theo chỉ đạo Owner (`PRO-012 -> epic luôn`); khóa `EPIC-024A` ở trạng thái `Ready`. |
| 2026-11-29 | `A`, `B` | Thiết kế lại theo số đo (D-177, D-176), cài đặt và kiểm bốn tầng; `C` chuyển Ready, chưa chạy. |
| 2026-11-29 | `C` | Rà độc lập hai vòng: FAIL, không còn lỗi chặn; chờ owner. |
| 2026-11-29 | Close | Owner: *"Duyệt và push"* (SRC-520); đóng epic. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner quyết các điểm còn FAIL sau hai vòng rà | `EPIC-024C` | Owner chấp nhận (SRC-520) | ✅ Resolved |
