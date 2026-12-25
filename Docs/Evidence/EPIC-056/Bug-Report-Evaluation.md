# EPIC-056 — Đánh giá Bug Report hậu *Làm Đĩ* pilot build (`9a9f1bb` → `8b13ea6e`)

- **Ngày kiểm:** `2026-12-25`
- **Commit report kiểm:** `6e3ed21` / `9a9f1bb`
- **Commit đối chiếu hiện hành:** `8b13ea6e` (`EPIC-055` đã hoàn tất)

## 1. Kết luận từng mục

| ID | Mức độ | Xác nhận trên `8b13ea6e` | Xử lý trong `EPIC-056` |
| :--- | :-: | :--- | :--- |
| `VK-DEPTH-01` | Critical | **Đúng** — `depth_progress_at()` dùng `(zoom-1)/0.12 + pan/0.06`, nên `parallax_px: 30` ở zoom `1.00→1.04` chỉ dịch `~10 px @ 720p` | `056A` (chốt ngữ nghĩa) → `056B` |
| `VK-DEPTH-02` | Critical | **Đúng** — `scale` dùng `u` trong khi `parallax` dùng `depth_progress_at()` (2 đồng hồ khác nhau) | `056A` → `056B` |
| `VK-DEPTH-03` | Critical | **Đúng** — `composite_depth()` chỉ phóng quanh tâm crop `(cx, cy)`, chưa có `scale_anchor` | `056B` |
| `VK-DEPTH-04` | Critical | **Đúng** — chỉ clamp `tx` trên `index == 0`, thiếu clamp `ty` & kiểm phủ biên dọc/ngang | `056B` |
| `VK-DEPTH-05` | Critical | **Đúng** — `cinematic_factory.py` chỉ kiểm `index == 0 == "background"`, chưa khóa `background+ → subject+ → foreground*` | `056B` |
| `VK-DEPTH-06` | Critical | **Đúng** — `USAGE.md`, `KEYS.md`, `scene.schema.json`, `use-vidkit/SKILL.md` chưa mô tả `scale_from`/`scale_to` và `fg ≤ 36` | `056C` |
| `VK-DEPTH-08` | High | **Đúng** — `blur_px` đang áp trên kích thước master gốc thay vì chuẩn `720p` | `056C` |
| `VK-PERF-01` | High | **Đúng** — `plate_cache` mới giữ ảnh `1920×1080` gốc, chưa pre-scale theo overscan draft | `056D` |
| `VK-PERF-02/03` | High | **Đúng** — thiếu named profile gộp (`smoke360p5`, `preview480p10`, `pilot720p15`, `final1080p24`) và draft preset `veryfast` | `056D` |
| `VK-PERF-04/05` | High | **Một phần** — scene cache & worker/host cap đã có ở `EPIC-039` / `EPIC-052`; chỉ bổ sung liên kết & verify | Ghi trong `056D` (không trùng `EPIC-052`) |
| `VK-DEPTH-07` | High | **Đúng** — chưa có lệnh gộp `video-depth-prep` | `056E` |
| `VK-AUD-01` | High | **Đúng** — thiếu `--dialogue-qc` JSON/CSV top-20 cửa sổ tệ nhất + dải `300–3400 Hz` mono | `056F` |
| `VK-QC-01` | High | **Đúng** — delivery JSON chưa xuất `actual shift start/end`, `coverage margin`, `anchor drift` | `056B` / `056C` |
