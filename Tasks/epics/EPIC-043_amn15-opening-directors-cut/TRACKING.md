# EPIC-043 — Tracking

- **Epic:** [Opening Director’s Cut](README.md)
- **Status:** 🟡 In progress
- **Target completion:** Chưa có hạn. Các độ dài trong Gantt dùng để minh họa thứ tự, không tính thời gian chờ artwork hoặc Owner.

## 1. Schedule

```mermaid
gantt
    title EPIC-043 - Pilot 01 Opening Director's Cut
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section Opening
    EPIC-043A Animatic         : done, a, 2026-12-06, 1d
    EPIC-043B Render           : b, after a, 1d
    EPIC-043C Review           : c, after b, 1d
    Owner acceptance           : milestone, gate, after c, 0d
```

## 2. Task matrix

| Task | Nhánh | Rủi ro | Trạng thái |
| --- | --- | --- | --- |
| [043A · Animatic](completed/EPIC-043A_opening-animatic.md) | `codex/amn15-pilot01` | 🟡 | Done |
| [043B · Render](incomplete/EPIC-043B_render-opening.md) | `codex/amn15-pilot01` | 🟡 | Draft, sau 043A |
| [043C · Review](incomplete/EPIC-043C_review-opening.md) | `codex/amn15-pilot01` | 🟡 | Ready để review bản xuất |

## 3. Log

- **2026-12-06** — Tách bản dựng opening khỏi việc ráp toàn Pilot. Brief đã có. Bắt đầu từ 043A.

- **2026-12-06** — 043A hoàn tất animatic 34.565 s và bộ prompt. 043B chờ artwork và Foley chính.

- **2026-12-06** — Owner duyệt bản B trên cổng chuyển động opening. [Bằng chứng và hash](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md#owner-duyệt-hướng-chuyển-động).

- **2026-12-06** — Owner chốt bản opening có viền `32e8bd363310`. [Hồ sơ duyệt](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md).
