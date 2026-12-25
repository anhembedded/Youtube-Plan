# EPIC-056 — Tracking

- **Epic:** [EPIC-056](README.md)
- **Status:** ✅ Done (7/7, 2026-12-25)
- **Target completion:** Chưa chốt ngày. Gantt minh họa thứ tự phụ thuộc.

## 1. Schedule

```mermaid
gantt
    title EPIC-056 - Depth Semantics, Draft Profiles & QC
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Gates
    Semantics locked       :milestone, g1, after a, 0d
    Fixes verified         :milestone, g2, after f, 0d
    Pattern review done    :milestone, g3, after g, 0d
    section Work
    EPIC-056A design       :a, 2026-12-26, 1d
    EPIC-056B depth-p0     :b, after a, 2d
    EPIC-056C docs-blur    :c, after a b, 1d
    EPIC-056D profiles     :d, after a b, 2d
    EPIC-056E depth-prep   :e, after a b, 2d
    EPIC-056F dialogue-qc  :f, after a, 2d
    EPIC-056G pattern-rev  :g, after b c d e f, 1d
```

## 2. Task matrix

| Id | Kết quả | Phụ thuộc | Trạng thái | Bằng chứng |
| :--- | :--- | :--- | :--- | :--- |
| EPIC-056A | [Thiết kế ngữ nghĩa depth, profiles & seams](completed/EPIC-056A_semantics-and-profile-design.md) | — | Done | [`Design.md`](../../../Docs/Evidence/EPIC-056/Design.md) |
| EPIC-056B | [`VK-DEPTH-01..05` & `VK-QC-01`](completed/EPIC-056B_depth-clock-anchor-coverage-roles.md) | A | Done | 1 đồng hồ `u`, `scale_anchor`, clamp `tx`/`ty`, role order, `depth_motion_report` |
| EPIC-056C | [`VK-DEPTH-06/08` docs/schema/blur](completed/EPIC-056C_docs-schema-blur-units.md) | A, B | Done | `blur_px` chuẩn `720p`, `USAGE.md` & `use-vidkit` |
| EPIC-056D | [`VK-PERF-01/02/03` pre-scale & profiles](completed/EPIC-056D_prescaled-plate-cache-and-profiles.md) | A, B | Done | Cover pre-scale cache + `render_profiles.py` (`0` vi phạm `D-076`) |
| EPIC-056E | [`VK-DEPTH-07` `video-depth-prep`](completed/EPIC-056E_video-depth-prep-command.md) | A, B | Done | `depth_prep.py` (`aligned_cutout` + dark/checker sheet) |
| EPIC-056F | [`VK-AUD-01` `--dialogue-qc`](completed/EPIC-056F_dialogue-qc-report.md) | A | Done | `worst_windows()` + `write_dialogue_qc_csv()` |
| EPIC-056G | [Đánh giá code change & design pattern cuối epic](completed/EPIC-056G_redesign-pattern-review.md) | B, C, D, E, F | Done | [Pattern-Review.md](../../../Docs/Evidence/EPIC-056/Pattern-Review.md) (`PASS WITH NOTES`) |

## 3. Log

| Ngày | Mục | Kết quả |
| :--- | :--- | :--- |
| 2026-12-25 | Scaffold | Đánh giá bug report pilot *Làm Đĩ* trên `8b13ea6e`, lập `EPIC-056` (`056A..G`, có task cuối `056G` rà design pattern). |
| 2026-12-25 | `EPIC-056A..G` Done (`7/7`) | Hoàn tất toàn bộ `056A..F` và review độc lập cuối epic `056G` ([Pattern-Review.md](../../../Docs/Evidence/EPIC-056/Pattern-Review.md)): sửa `aligned_cutout`, `D-076` ở `render_profiles.py`, cover ratio `max(...)`, đồng bộ `depth_offsets()`; `26/26` test kiến trúc + `21/21` test chức năng xanh. |
