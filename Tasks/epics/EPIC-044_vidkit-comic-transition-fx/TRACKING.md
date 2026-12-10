# EPIC-044 — Tracking

- **Epic:** [EPIC-044](README.md)
- **Status:** 🟡 In progress
- **Target completion:** Chưa có hạn chốt. Gantt thể hiện thứ tự và thời lượng dự kiến.

## 1. Schedule

```mermaid
gantt
    title EPIC-044 - Vidkit comic transitions and Pilot integration
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Contract
    044A Contract and fixtures       :done, a, 2026-12-09, 1d
    Contract ready                   :milestone, done, g1, 2026-12-09, 0d
    section Vidkit
    044B Inset placement             :done, b, 2026-12-09, 1d
    044C Motivated occlusion          :done, c, 2026-12-09, 1d
    044D Recall reveal               :done, d, 2026-12-09, 1d
    044E Verify and hand off         :done, e, 2026-12-09, 1d
    API available on main            :milestone, done, g2, 2026-12-09, 0d
    section Pilot
    044F Timeline and candidate      :active, f, 2026-12-10, 1d
    Candidate available for review   :milestone, done, g3, 2026-12-10, 0d
```

## 2. Task matrix

| ID | Task | Delivery | Risk | Status |
| --- | --- | --- | --- | --- |
| 044A | [Chốt contract FX và ca tái hiện](completed/EPIC-044A_design-fx-contract.md) | Vidkit handoff | 🟡 | ✅ Done (2026-12-09) |
| 044B | [Inset giữ đúng bố cục nội dung khi di chuyển](completed/EPIC-044B_panel-local-placement.md) | Vidkit handoff | 🟡 | ✅ Done (2026-12-09) |
| 044C | [Cửa hoặc cột che hình để chuyển cảnh đúng trục](completed/EPIC-044C_motivated-occlusion.md) | Vidkit handoff | 🟡 | ✅ Done (2026-12-09) |
| 044D | [Recall mở đáp án đúng lúc và giữ đủ thời gian đọc](completed/EPIC-044D_recall-paper-reveal.md) | Vidkit handoff | 🟡 | ✅ Done (2026-12-09) |
| 044E | [API, ví dụ JSON và clip mẫu đã kiểm trên main](completed/EPIC-044E_verify-and-handoff.md) | Vidkit handoff | 🟡 | ✅ Done (2026-12-09) |
| 044F | [Timeline Pilot 01 chạy bằng API đã bàn giao](incomplete/EPIC-044F_migrate-pilot-timeline.md) | Pilot candidate | 🟡 | 🟡 Candidate có tiếng, chờ Owner xem |

## 3. Log

- **2026-12-10** — 044F đã render và xuất clip A/B, chuyển tới Owner review.

- **2026-12-10** — Tạo epic, 044A Ready; 044B–F chờ đầu vào ở các task trước.

## 4. Dependencies

- A–E đã bàn giao trên main.
- F còn xem/nghe candidate cùng Owner, xác nhận các cue trước khi thay timeline mốc.
