# EPIC-056 — Vidkit Depth Semantics, Schema Sync, Draft Profiles & Depth/Dialogue QC

- **Status:** 🔵 Planned (0/7)
- **Origin:** Bug report từ pilot build *Làm Đĩ* (`VP-990_vi`, `2026-12-25`), đã đối chiếu xác nhận trên `8b13ea6e` tại [Bug-Report-Evaluation.md](../../../Docs/Evidence/EPIC-056/Bug-Report-Evaluation.md).
- **North star:** [Bug-Report-Evaluation.md](../../../Docs/Evidence/EPIC-056/Bug-Report-Evaluation.md), [Contracts.md EPIC-055](../../../Docs/Evidence/EPIC-055/Contracts.md)
- **Phases:** Charter skipped (phạm vi sửa lỗi đã tái lập trực tiếp từ pilot report và owner duyệt lập epic `2026-12-25`). Discover skipped (tất cả mục Critical/High đã đối chiếu trực tiếp trên `8b13ea6e`). Tracking: [TRACKING.md](TRACKING.md).
- **Dependencies:** Hoàn tất [EPIC-055](../EPIC-055_vidkit-cinematic-clean-redesign/README.md) (`8b13ea6e`); liên kết [EPIC-052](../EPIC-052_vidkit-host-utilisation/README.md) cho worker/host cap (không làm trùng).

## 1. Mục tiêu đo được

| Mục | Hôm nay (`8b13ea6e`) | Đích sau EPIC-056 |
| :--- | :--- | :--- |
| Ngữ nghĩa `parallax_px` & đồng hồ (`VK-DEPTH-01/02`) | `parallax_px: 30` ở zoom `1.00→1.04` chỉ dịch `~10 px @ 720p`; 2 đồng hồ lệch nhau | 1 đồng hồ `u` duy nhất cho `parallax` + `scale`; `parallax_px` = quãng dịch thực @ 720p |
| Anchor, coverage & thứ tự role (`VK-DEPTH-03/04/05`) | Phóng quanh tâm crop; chỉ clamp `tx`; chưa khóa `background+ → subject+ → foreground*` | `scale_anchor` per-layer; clamp & validate cả `tx`/`ty`; khóa thứ tự role |
| Docs/Schema & Blur (`VK-DEPTH-06/08`) | Thiếu `scale_from`/`scale_to`, `fg ≤ 36` trong docs/schema; `blur_px` theo master | Đồng bộ `USAGE`/`KEYS`/schema/`use-vidkit`; chuẩn hóa `blur_px` theo `720p` |
| Draft tốc độ & Profiles (`VK-PERF-01/02/03`) | Warp full `1920×1080` khi xuất draft `480p`; phải ghép tay `--quality`/`--draft-scale`/`--draft-fps` | Pre-scale plate theo overscan draft; named profiles `smoke360p5`, `preview480p10`, `pilot720p15`, `final1080p24` |
| Workflow & QC (`VK-DEPTH-07`, `VK-AUD-01`, `VK-QC-01`) | Chuẩn bị layer nhiều bước rời; chưa có báo cáo top-20 cửa sổ thoại & `actual depth shift` | `video-depth-prep`, `video-sound --stems --dialogue-qc`, machine-readable depth report |

## 2. Child tasks

| Id | Kết quả và phân loại | Phụ thuộc | Rủi ro | Trạng thái |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-056A](incomplete/EPIC-056A_semantics-and-profile-design.md) | Chốt hợp đồng ngữ nghĩa depth, anchor/coverage, named profiles & design seams · Design · High | — | 🔴 | 🔵 Backlog · Ready |
| [EPIC-056B](incomplete/EPIC-056B_depth-clock-anchor-coverage-roles.md) | Sửa `VK-DEPTH-01..05` & `VK-QC-01` (1 đồng hồ, `scale_anchor`, clamp `tx`/`ty`, role order, depth report) · Execution · High | A | 🔴 | 🔵 Backlog · Blocked |
| [EPIC-056C](incomplete/EPIC-056C_docs-schema-blur-units.md) | Sửa `VK-DEPTH-06/08` (đồng bộ docs/schema/hướng dẫn & chuẩn `blur_px` 720p) · Execution · Medium | A, B | 🟡 | 🔵 Backlog · Blocked |
| [EPIC-056D](incomplete/EPIC-056D_prescaled-plate-cache-and-profiles.md) | Sửa `VK-PERF-01/02/03` (pre-scale plate cache + named profiles + draft preset) · Execution · High | A, B | 🔴 | 🔵 Backlog · Blocked |
| [EPIC-056E](incomplete/EPIC-056E_video-depth-prep-command.md) | Thêm lệnh gộp `video-depth-prep` (`VK-DEPTH-07`) · Execution · Medium | A, B | 🟡 | 🔵 Backlog · Blocked |
| [EPIC-056F](incomplete/EPIC-056F_dialogue-qc-report.md) | Nâng cấp `video-sound --stems --dialogue-qc` (`VK-AUD-01`, worst-20 + 300–3400 Hz mono) · Execution · Medium | A | 🟡 | 🔵 Backlog · Blocked |
| [EPIC-056G](incomplete/EPIC-056G_redesign-pattern-review.md) | Đánh giá lại toàn bộ code change của epic (redesign / design pattern) · Review · High | B, C, D, E, F | 🟡 | 🔵 Backlog · Blocked |

## 3. Giới hạn

- Không làm trùng worker/cgroup cap đã theo dõi ở `EPIC-052`.
- Không thay media hay render phim thật *Làm Đĩ* khi chưa có chỉ đạo owner.
- Không push/merge khi chưa có chỉ đạo owner.
