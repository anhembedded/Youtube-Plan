# EPIC-056A — Hợp đồng ngữ nghĩa depth, anchor/coverage, named profiles & Design Seams

> **Baseline:** `4448a268` (`EPIC-055` đã hoàn tất).  
> **Nguyên tắc mở rộng & thay thế hạ tầng (Design Seams):** mọi thay đổi được tách thành hàm/module thuần để có thể mở rộng preset/profile, đổi CPU→OpenCV/GPU hoặc nâng cấp backend audio/video mà không phá caller hiện hành.

## 1. Ngữ nghĩa `parallax_px` & đồng hồ duy nhất (`VK-DEPTH-01/02`)
- **Một đồng hồ duy nhất:** cả `parallax` và `scale` dùng chung `u = camera_progress(t) ∈ [0, 1]`.
- **Quãng dịch thực `@ 720p`:** `shift = parallax_px * (output_h / 720.0) * (u - 0.5)`. Tổng quãng dịch từ `u=0` đến `u=1` bằng **đúng `parallax_px` @ 720p** (ví dụ `fg: 30` dịch `-15 px → +15 px`, chênh `30 px`).

## 2. `scale_anchor`, clamp 2 trục & thứ tự role (`VK-DEPTH-03/04/05`, `VK-QC-01`)
- **`scale_anchor`:** tùy chọn `[x, y]` chuẩn hóa `[0, 1]` cho từng layer (mặc định tâm crop `(cx, cy)`). Phép phóng tính quanh `(ax, ay)` thay vì ép về giữa khung.
- **Clamp 2 trục cho background (`index == 0`):** clamp cả `tx` **và** `ty` vào `[size - plate * scale, 0]`; báo rõ lỗi nếu background không đủ kích thước phủ biên khi `layer_scale < 1`.
- **Thứ tự role bắt buộc:** `background+ → subject+ → foreground*` (cấm lặp `background` sau `subject`/`foreground`, cấm đặt `subject` sau `foreground`).
- **Machine-readable report (`VK-QC-01`):** hàm `depth_motion_report(layer, size)` trả JSON danh sách layer gồm `role`, `parallax_px`, `shift_start_720`, `shift_end_720`, `scale_from`, `scale_to`, `anchor`, và `coverage_margin_px`.

## 3. Chuẩn `blur_px` 720p & đồng bộ docs (`VK-DEPTH-06/08`)
- `blur_eff = blur_px * (plate.size[1] / 720.0)` khi tính blur trước trên plate, đảm bảo độ mềm đồng nhất giữa các kích thước master `480p`/`720p`/`1080p`.
- Cập nhật `tools/vidkit/docs/USAGE.md`, `tools/vidkit/docs/fx/KEYS.md`, và `.agents/skills/use-vidkit/SKILL.md` cùng đợt.

## 4. Named profiles & pre-scaled plate cache (`VK-PERF-01/02/03`)
- Bảng profile chuẩn (table-driven, dễ thêm profile mới):
  - `smoke360p5`: `640×360 @ 5 fps`, `veryfast`, `CRF 27`
  - `preview480p10`: `854×480 @ 10 fps`, `veryfast`, `CRF 25`
  - `pilot720p15`: `1280×720 @ 15 fps`, `veryfast`, `CRF 23`
  - `final1080p24`: `1920×1080 @ 24 fps`, `medium`, `CRF 18`
- `plate_cache` pre-scale plate xuống kích thước overscan cần thiết (`output * 1.25`) khi `output < master`, tránh warp full `1920×1080` mỗi frame khi dựng draft.

## 5. `video-depth-prep` & `--dialogue-qc` (`VK-DEPTH-07`, `VK-AUD-01`)
- **`vidkit/assets/impl/depth_prep.py`:** đóng gói một hàm thuần `prepare_depth_package()` xuất `bg`/`subject`/`fg` PNG, `mask`, `layer-sheet.png` (tối + checker), `report.json` (coverage, alpha extrema, cảnh báo ghost/fringe), và gợi ý `depth_stack` JSON.
- **`dialogue_qc.py`:** bổ sung `worst_windows(windows, limit=20)`, `write_dialogue_qc_csv()`, và seam đo biên độ dải thoại điện thoại `300–3400 Hz` mono.
