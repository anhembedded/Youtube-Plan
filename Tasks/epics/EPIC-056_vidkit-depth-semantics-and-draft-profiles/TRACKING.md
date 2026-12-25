# EPIC-056 — Tracking

- **Epic:** [EPIC-056](README.md)
- **Status:** 🔵 Planned (0/7)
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
| EPIC-056A | [Thiết kế ngữ nghĩa depth, profiles & seams](incomplete/EPIC-056A_semantics-and-profile-design.md) | — | Ready | Chưa thực thi |
| EPIC-056B | [`VK-DEPTH-01..05` & `VK-QC-01`](incomplete/EPIC-056B_depth-clock-anchor-coverage-roles.md) | A | Blocked | Chưa thực thi |
| EPIC-056C | [`VK-DEPTH-06/08` docs/schema/blur](incomplete/EPIC-056C_docs-schema-blur-units.md) | A, B | Blocked | Chưa thực thi |
| EPIC-056D | [`VK-PERF-01/02/03` pre-scale & profiles](incomplete/EPIC-056D_prescaled-plate-cache-and-profiles.md) | A, B | Blocked | Chưa thực thi |
| EPIC-056E | [`VK-DEPTH-07` `video-depth-prep`](incomplete/EPIC-056E_video-depth-prep-command.md) | A, B | Blocked | Chưa thực thi |
| EPIC-056F | [`VK-AUD-01` `--dialogue-qc`](incomplete/EPIC-056F_dialogue-qc-report.md) | A | Blocked | Chưa thực thi |
| EPIC-056G | [Đánh giá code change & design pattern cuối epic](incomplete/EPIC-056G_redesign-pattern-review.md) | B, C, D, E, F | Blocked | Chưa thực thi |

## 3. Log

| Ngày | Mục | Kết quả |
| :--- | :--- | :--- |
| 2026-12-25 | Scaffold | Đánh giá bug report pilot *Làm Đĩ* trên `8b13ea6e`, lập `EPIC-056` (`056A..G`, có task cuối `056G` rà design pattern). |
