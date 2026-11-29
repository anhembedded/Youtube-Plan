# EPIC-025 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Complete (2026-11-29) — owner chấp nhận các điểm còn mở ([SRC-520](../../../Docs/README.md#7-source-register))
- **Target completion:** None — no deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-025 - Preview Profile 480p10, GPU Backend and VP-022 Upgrades
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Design Lock
    EPIC-025A Design VK-94 to VK-97          :done,    a, 2026-11-29, 1d
    Design Gate                              :milestone, m1, after a, 0d

    section Phase 2 Build and Benchmark
    EPIC-025B Implement preview GPU lint     :done,    b, 2026-11-29, 1d
    EPIC-025C Benchmark and D-070 review     :done,    c, 2026-11-29, 1d
    Completion Gate                          :milestone, m2, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-025A](completed/EPIC-025A_design-preview-profile-and-gpu-pipeline.md) | Thiết kế & khóa `VK-94..97` cho preview, GPU, pre-warm và lint bản đồ | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-025B](completed/EPIC-025B_implement-preview-gpu-and-lint-upgrades.md) | Cài đặt `--quality preview`, pre-warm, `gl="angle"` & lint `stop_*` | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-025C](completed/EPIC-025C_benchmark-and-review-pipeline.md) | Benchmark trên `VP-022_en` & rà soát độc lập `D-070` | `main` | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Khởi tạo `EPIC-025` trực tiếp theo chỉ đạo Owner (`PRO-013 -> epic luôn`) kết hợp nâng cấp `vidkit` từ `VP-022_en`; khóa `EPIC-025A` ở trạng thái `Ready`. |
| 2026-11-29 | `A`, `B` | Thiết kế lại theo số đo (D-177, D-176), cài đặt và kiểm bốn tầng; `C` chuyển Ready, chưa chạy. |
| 2026-11-29 | `C` | Rà độc lập hai vòng: FAIL, không còn lỗi chặn; chờ owner. |
| 2026-11-29 | Close | Owner: *"Duyệt và push"* (SRC-520); đóng epic. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner quyết các điểm còn FAIL sau hai vòng rà | `EPIC-025C` | Owner chấp nhận (SRC-520) | ✅ Resolved |
