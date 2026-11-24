# D-154 — Thiết kế 4 nâng cấp lõi `vidkit` sau hậu kiểm Tập 2 (`VK-85`–`VK-88`)

- **Ngày:** 2026-11-24
- **Trạng thái:** Accepted (quyết định kỹ thuật nội bộ trong phạm vi Python/Pillow/FFmpeg hiện hành, không thêm gói thứ ba)
- **Nguồn:** Hậu kiểm Tập 2 `VP-016_en` (*The Fence Around the Village*) và [EPIC-021](../../Tasks/epics/EPIC-021_vidkit-ep2-retrospective-and-motion-pipeline/README.md).

## 1. Bối cảnh và vấn đề
Quá trình dựng Tập 2 (`VP-016_en`) xác định 4 nút thắt kỹ thuật cần giải quyết trong `tools/vidkit/`:
1. Chỉnh sửa mức nhạc hoặc đổi track phải render lại toàn bộ 12.803 khung hình (~`663 s`).
2. `ProjectAudioPlanner._one_music` reset bài nhạc về `0:00` khi sang cảnh mới, buộc phải viết cứng số giây `until: 398.5`.
3. `ImageLayer.draw` gọi `canvas.paste` nên không ghép được ảnh PNG nền trong suốt lên clip `FX-17`.
4. `MapPlate` cần cấu hình được `border_colour`/`border_width` cho nét đứt trên nền tối và kiểm va chạm nhãn bản đồ với hộp `FX-19`/`FX-20`.

## 2. Quyết định thiết kế
1. **`--audio-only` trên `video-make` (`VK-85`):** Thêm cờ `--audio-only` vào `MakeOptions` và `MediaRemuxer` (cổng ở `media/contracts/`, `FfmpegRemuxer` ở `media/impl/`). Khi bật, bỏ qua dựng khung, kiểm tra `.mp4` sẵn có tồn tại và khớp độ dài (±1 khung), trộn luồng âm thanh mới (`SoundMixer` + `Loudness`), rồi remux với `-c:v copy`.
2. **Nhạc nối cảnh trong `ProjectAudioPlanner` (`VK-86`):** `SceneMusicSpec.until_moment` hỗ trợ `{"scene": "SC-n", "at": ...}` bên cạnh số giây và `"say"`, quy đổi qua `spans[target_scene].start + resolver.at(...)`. Khi dùng `continue: true`, bỏ qua khởi tạo cue trùng ID đang phát từ cảnh trước.
3. **Alpha composite trong `ImageLayer` (`VK-87`):** Thêm `transparent: bool = False` cho `ImageLayer` (và `transparent` trong `scenes.json` cho `FX-01`/`FX-02`). Khi `transparent=True`, giữ nguyên nền `Canvas` bên dưới (không `fill`) và `canvas.composite(...)` ảnh đã lấy mẫu theo alpha thẳng; mặc định `False` giữ 100% hành vi cũ.
4. **Cấu hình viền `MapPlate` & kiểm va chạm HUD (`VK-88`):** `MapPlate` nhận `border_colour` và `border_width` tùy chọn; `TextOverlapRule` nhận thêm `label_rects` của `MapPlate` để báo va chạm với `FX-19`/`FX-20`.

## 3. Hệ quả và phạm vi
- **Không đổi hành vi mặc định:** Mọi dự án và ảnh vàng hiện có cho kết quả giống 100% khi không khai các tùy chọn mới.
- **Mở khóa trực tiếp:** Chuyển `EPIC-021B` và `EPIC-021C` sang `Readiness: Ready`.
