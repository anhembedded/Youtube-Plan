# EPIC-057E — Đánh giá thiết kế lại mã nguồn (không chấp vá)

- **Ngày đánh giá:** 2026-12-30
- **Nguồn:** Phiên đọc độc lập (`75f05a8c-8982-4094-ac88-69e8c59ba715`) sau `EPIC-057D`.
- **Phán quyết tổng thể:** **`Redesign needed`** cho cụm 4 file lõi (`cinematic_fullbleed.py`, `cinematic_depth.py`, `cinematic_continuity.py`, `scene_edit_compiler.py`) — **không tiếp tục vá đắp lên cấu trúc hiện tại**.

---

## 1. Số đo & phán quyết từng file

*(Giới hạn dự án: tối đa `400` dòng/file, `40` dòng/hàm)*

| File | Số dòng | Hàm dài nhất | Phán quyết |
| :--- | :-: | :--- | :--- |
| `vidkit/fx/impl/cinematic_fullbleed.py` | **448** | `__init__` (`44`), `draw` (`41`) | **Redesign needed** |
| `vidkit/project/impl/cinematic_continuity.py` | 217 | `_boundary_issues` (`34`) | **Redesign needed** |
| `vidkit/timeline/impl/scene_edit_compiler.py` | 181 | `_overlay` (`32`) | **Redesign needed** |
| `vidkit/fx/impl/cinematic_depth.py` | 177 | `_cached_plate` (`25`) | **Redesign needed** |
| `vidkit/project/impl/video_build_cli.py` | 396 | `__init__` (`38`) | Minor cleanup |
| `vidkit/project/impl/cinematic_factory.py` | 216 | `make` (`37`) | Minor cleanup |
| `vidkit/comic/impl/master_frame_motion.py` | 94 | `draw` (`22`) | Minor cleanup |
| `vidkit/project/impl/intent_wiring.py` | 330 | `expand_intent_scenes` (`39`) | Clean |
| `vidkit/project/impl/scene_key_checker.py` | 111 | `_matches_kind` (`26`) | Clean |
| `vidkit/qa/impl/{glyph,banding,look_drift,mask}_rule.py`, `timeline_lint_rules.py` | 32–82 | 14–24 | Clean |

---

## 2. Vì sao 4 file lõi đang bị chấp vá

1. **`cinematic_depth.py`:** Dùng tuple biến thiên độ dài `4..7..9` thay vì một value object có tên (`DepthPlate`), kèm `as_plate_spec()` âm thầm cắt mất phần tử 7–8.
2. **`cinematic_fullbleed.py`:** File ôm đồm quá nhiều trách nhiệm (`448` dòng, 2 hàm vượt `40` dòng): camera math, clamping, unused `clamp_warnings`, depth state, grade, particles, vignette, grain, letterbox và `CinematicTypography`.
3. **`scene_edit_compiler.py`:** `_link_continuous_shots` vá nối sau khi compile bằng `repr()`, thiếu kiểm tra liền kề thời gian và hard-cut join, bỏ sót `comic-motion`.
4. **`cinematic_continuity.py`:** Lặp 2 vòng duyệt cặp (`_boundary_issues` vs `check_cinematic_continuity`), lặp nhánh hero/flat giữa offset và scale.

---

## 3. Kế hoạch tái thiết kế sạch (không chấp vá) đề xuất cho epic mới

1. **Thay tuple `4..7..9` bằng frozen dataclass `DepthPlate`** (`picture, parallax_from, parallax_to, opacity, blend, scale_from, scale_to, anchor`) — xóa hoàn toàn `as_plate_spec()` cắt cụt và chỉ số magic `entry[7]`.
2. **Tách `cinematic_fullbleed.py` thành 3 file gọn (`< 250` dòng/file, mọi hàm `< 35` dòng):**
   - `cinematic_camera.py`: validate camera, báo lỗi/cảnh báo clamp rõ ràng qua `Diagnostic` (xóa dead code `clamp_warnings`), `CameraClock` (`span_offset`/`total_seconds`), `crop_at`.
   - `cinematic_fullbleed.py`: `draw()` gọn chỉ điều phối grade/particles/vignette/grain/letterbox.
   - `cinematic_typography.py`: tách `CinematicTypography`.
3. **Gom đường lint `LINT-CAM-CONT` + clamp diagnostics về 1 chỗ:** tạo `ContinuityLintRule` chính thức thay generator inline trong `video_build_cli.py`.
4. **Hợp nhất `cinematic_continuity.py`:** `check_cinematic_continuity()` gọi thẳng `continuity_report()` (bỏ vòng lặp thứ 2); `_depth_boundary_problems()` kiểm đồng thời vị trí & scale trên `DepthPlate`.
5. **Làm sạch grouping continuous shot trong `scene_edit_compiler.py`:** chuẩn hóa khóa canonical (JSON/tuple sorted, **không dùng `repr()`**), kiểm liền kề thời gian (`abs(start - prev_end) <= EPS`) và hard cut (`joins[i] is None`), hỗ trợ luôn `comic-motion` (thêm `total_seconds` cho `MasterFrameMotionLayer` + test pixel pha `draw()`).
