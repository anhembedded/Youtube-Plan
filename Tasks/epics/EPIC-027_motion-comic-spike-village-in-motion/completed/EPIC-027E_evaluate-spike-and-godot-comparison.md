# EPIC-027E — Nghiệm thu 11 tiêu chí Spike, đối chứng có điều kiện với `Godot` và khóa Decision Record

**Status:** ✅ Done (2026-11-29 — đã hoàn tất đối chứng Godot `v1`/`v2` và chốt [D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md))
**Task type:** Review
**Reasoning demand:** High — Chấm thẳng thắn theo 11 tiêu chí nghiệm thu của Owner (không nói cảm tính *"trông ổn"*); thực thi đối chứng 1-1 đúng phân đoạn `SC-2` (`8–20s`) trên **Godot `4.7.2`** với cả hai bộ asset (`v1` cắt từ `VA-11` vs. `v2` *Modular Bleed Rig* 8 mảnh); và chốt Decision Record [D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md).
**Readiness:** Ready — Đủ `DoR-1..7` sau `EPIC-027D`.
**Source:** [EPIC-027](../README.md) (§6 & §8 bước 6 đề xuất Spike).
**Risk:** 🟡 — Đã loại bỏ rủi ro đoán mò engine nhờ đo cả Remotion, Godot PNG/AVI MovieWriter và chi phí rig 8 mảnh có phần bù khớp.
**Size:** M — Bảng chấm 11 tiêu chí + đối chứng Godot `v1` & `v2` trên cảnh `8–20s` + Decision Record `D-175`.
**Epic:** [EPIC-027](../README.md)
**Gate:** De-risk / Technical & Artistic Spike
**Depends on:** [EPIC-027D](EPIC-027D_program-remotion-spike-and-vidkit-render.md).

---

## 1. Context and problem

### 1.1 Context
Sau khi `EPIC-027D` xuất `spike-01-village-in-motion.mp4` (`30.00 s`, `1920×1080`, `24 fps`, `11.38 MiB`), `EPIC-027E` tổng hợp số đo chi phí/hiệu năng, thực hiện nhánh đối chứng `OPT-B` trên Godot `4.7.2` đúng cảnh `8–20s` (gồm cả thử nghiệm bộ asset 8 mảnh có phần bù khớp `v2`), và trình Owner khóa quyết định chính thức (`D-175`).

### 1.2 Core problems
Tránh bẫy *"làm thử xong bỏ lửng hoặc đoán mò engine"* (`CS-001`, `CS-006`) — mọi quyết định chọn/loại Godot hay giữ Remotion phải dựa trên số đo thực tế trên **cùng một cảnh tham chiếu (`8–20s`)**.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027D_program-remotion-spike-and-vidkit-render.md` | Video `spike-01-village-in-motion.mp4`, số lượt gen, giờ làm, tốc độ render (`162.32 s`) | Authoritative | Hoàn tất ở `D` |
| `Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/README.md` | 11 tiêu chí nghiệm thu & ràng buộc đối chứng | Authoritative | Đã khóa |

### 1.4 Scope
- **In-scope:** Đánh giá 11 tiêu chí & chi phí thực đo (`04_SPIKE_EVALUATION.md`); cài Godot `4.7.2` cục bộ theo duyệt `OPT-B`, dựng đối chứng cảnh `SC-2` (`8–20s`) cả hai biến thể (`v1` cắt `VA-11` & `v2` 8-part Modular Bleed Rig) và xuất báo cáo `05_GODOT_COMPARISON_8_20S.md` kèm ảnh so sánh `1:1`; ghi Decision Record `D-175`.
- **Out-of-scope:** Tích hợp Godot thành phụ thuộc bắt buộc trong lõi Python `vidkit`.
- **Invariants to preserve:** Không benchmark bằng hai cảnh khác nhau; trung thực hoàn toàn về thời gian render PNG/AVI và công chuẩn bị mảnh khớp (~3×).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chấm đủ 11 tiêu chí có bằng chứng & số đo chi phí | Bảng đánh giá điền đủ số đo thật + quyết định Owner | 3 câu hỏi gốc Spike |
| CR-2 | Quyết định kiến trúc dựa trên đối chứng công bằng `8–20s` | `05_GODOT_COMPARISON_8_20S.md` + `D-175` tại `Docs/Decisions/` | Khả năng nhân rộng `AMN-13 VI` |

## 3. Acceptance criteria
- [x] 1. Hoàn tất bảng chấm 11 tiêu chí nghiệm thu kèm bảng đo chi phí thực tế (số lượt gen AI, giờ chạy, thời gian render, công chỉnh sửa) (`C3`, `R-40`, `A33`).
- [x] 2. Hoàn tất clip đối chứng Godot trên **đúng cảnh `8–20s` và cùng bộ asset** (cả bản cắt `v1` lẫn bản 8 mảnh có phần bù khớp `v2`) để so sánh trực tiếp (`O2`, `AC3`).
- [x] 3. Ghi nhận **Decision Record [D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)** và cập nhật lộ trình tiếp theo cho `AMN-13 VI — Hồ Sơ Bằng Tranh` sau khi Owner phê duyệt (`C7`, `D-153`).

## 4. Approach
Thực hiện đánh giá tại [04_SPIKE_EVALUATION.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md), đối chứng 1-1 trên Godot `4.7.2` tại [05_GODOT_COMPARISON_8_20S.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/05_GODOT_COMPARISON_8_20S.md), và chốt [D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) theo lựa chọn **`OPT-A`** của Owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md` | Báo cáo 11 tiêu chí, số đo chi phí & phương án |
| `Docs/Niches/AMN-13_.../Research/Spike-01_Village-in-Motion/05_GODOT_COMPARISON_8_20S.md`, `godot_bench/`, `out/comparison/` | Dự án Godot `4.7.2` (`v1` + `v2` rig 8 mảnh) & ảnh đối chiếu `compare_3way_*.png` |
| `Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md` & `Docs/README.md` | Decision Record `D-175` chốt mô hình Hybrid `vidkit` + Remotion |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu số liệu thực đo trong [04_SPIKE_EVALUATION.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/04_SPIKE_EVALUATION.md) với `VP-901_vi`, `assets_manifest.json` & `git log` | Đủ 11 tiêu chí + bảng chi phí/thời gian thật | `~62 phút` pipeline, `15` seed + `gen_01..02`, `162.32 s` Remotion render, `video-review` `AU-1=-14.0 LUFS` | Pass |
| 2 | Chạy `Godot 4.7.2` trên `godot_bench/` (`v1` & `v2`), đo tốc độ `.png` vs `.avi` & soi `compare_3way_{10,14,18}s.png` bằng `read_file` | So 1-1 cùng cảnh/camera; kiểm chứng giả thuyết phần bù khớp | `.png` `284.05 s`, `.avi` `23.89–24.94 s`; `compare_3way_*.png` (`Panel C` sạch 100% vết rách ngực/khớp, `~3×` công rig) | Pass |
| 3 | Ghi [D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), cập nhật `Docs/README.md` (`SRC-519`) & chạy `check_docs.py` | 0 lỗi, khóa hướng `AMN-13 VI` | Owner chốt `"Vậy làm OPT-A thui, OPT-C nó rủi ro quá"` (`2026-11-29`, `SRC-519`); `check_docs.py` PASS | Pass |

- **Independent review:** Owner đã duyệt thẳng quyết định `OPT-B` đối chứng rồi chốt `OPT-A` ([D-175](../../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), `C7`).

## Notes (written when done)
Hoàn tất `EPIC-027E` và đóng toàn epic `EPIC-027`:
- Đã kiểm chứng cả **Remotion (`162.32 s / 30s`)**, **Godot PNG MovieWriter (`284.05 s / 12s`)**, **Godot AVI MovieWriter (`23.89 s / 12s`)**, và chứng minh bằng hình `compare_3way_*.png` rằng `Skeleton2D` cần bộ 8 mảnh có phần bù khớp (`v2`) mới hết rách mép áo ngực như `v1` nhưng tốn công chuẩn bị asset `~3×`.
- Owner chốt **`OPT-A`** (`D-175`): dùng Hybrid `vidkit` + Remotion (`VK-91`) cho Pilot `AMN-13 VI`, chưa tích hợp Godot vào lõi `vidkit` ở v1.
