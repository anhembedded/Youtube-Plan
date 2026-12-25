# EPIC-056G — Đánh giá độc lập code change & design pattern cuối epic

- **Baseline đối chiếu:** `4448a268` → `HEAD`
- **Verdict tổng thể:** **`PASS WITH NOTES`** (đã xử lý toàn bộ lỗi blocking & architecture trước khi đóng epic; ghi rõ các mục follow-up nối CLI)

## 1. Đã sửa ngay từ review độc lập `056G`
1. **`depth_prep.py` `ImportError`:** sửa `cut_aligned_layer` → `aligned_cutout`.
2. **`render_profiles.py` vi phạm `test_no_hard_assumptions.py` (`D-076`):** đổi literal sang bội số của `640×360` + bổ sung doctest (`VK-40`).
3. **`_cached_plate()` portrait aspect bug:** đổi `ratio = min(...)` → `max(...)` (cover ratio) để không giảm nét `16:9` → `9:16`.
4. **`CinematicFullbleed.depth_offsets()` desync:** đồng bộ về `camera_progress(t) - 0.5` khớp `composite_depth()` (`VK-DEPTH-01/02`).
5. **Vị trí test:** dời `test_epic056_depth_semantics.py` sang `tests/module/project/`.

## 2. Verdict từng module

| Module | Verdict | Ghi chú / Follow-up |
| :--- | :--- | :--- |
| `vidkit/fx/impl/cinematic_depth.py` | **Keep (follow-up `DepthPlateSpec`)** | Đồng hồ `u`, `scale_anchor`, clamp `tx`/`ty`, cover pre-scale đã đúng; đề xuất nâng tuple 4..7 phần tử lên Value Object khi mở rộng tiếp |
| `vidkit/project/impl/cinematic_factory.py` | **Keep** | Đã khóa thứ tự role `background+ → subject+ → foreground*` và chuẩn hóa `blur_px` theo `720p` |
| `vidkit/project/impl/render_profiles.py` | **Follow-up CLI wiring** | Registry sạch, `0` vi phạm kiến trúc; follow-up: nối cờ `--profile` vào `video-build` |
| `vidkit/assets/impl/depth_prep.py` | **Follow-up CLI wiring** | Hàm thuần chạy sạch xuất đủ `bg`/`subject`/`fg`/`mask`/sheet tối+checker/`report.json`; follow-up: nối lệnh `video-depth-prep` & tái dùng `PillowCutoutSheet` |
| `vidkit/project/impl/dialogue_qc.py` | **Follow-up CLI wiring** | `worst_windows` + `write_dialogue_qc_csv` đã chạy sạch; follow-up: nối `--dialogue-qc` và chỉ số `300–3400 Hz` mono vào `video-sound` |
