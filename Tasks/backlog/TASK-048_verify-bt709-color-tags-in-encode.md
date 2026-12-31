# TASK-048 — Kiểm chứng & sửa tag màu BT.709 (`-color_primaries` / `-color_trc`, `F-04`) khi encode

- **Task type:** Execution
- **Reasoning demand:** Medium
- **Risk:** Low
- **Size:** S
- **Readiness:** Ready
- **Status:** ✅ Done (2026-12-31) — Independent review: `PASS WITH FOLLOW-UPS` (0 blocking); root fix `setparams` added after `ffprobe` showed missing `color_primaries`/`color_transfer`
- **Owner / Hat:** `vidkit-dev` (Executor) + Independent Reviewer

## 1. Context & Evidence
- Bug report (`F-04`) nêu thiếu `-color_primaries bt709 -color_trc bt709` ở lệnh encode.
- Kiểm tra nhanh mã nguồn hiện tại (`ef6bd82e`):
  - `tools/vidkit/vidkit/media/impl/ffmpeg_command_builder.py:50-51` **đã có** `"-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"`.
  - **Cần kiểm chứng thực tế bằng FFmpeg + `ffprobe`** xem bitstream/container MKV đầu ra từ `FfmpegCommandBuilder` (`libx264` / `h264_nvenc` nếu máy có) **và** `SegmentedFfmpegEncoder` (`concat -c copy`) có thực sự giữ đủ `color_space=bt709`, `color_primaries=bt709`, `color_transfer=bt709`, `color_range=tv` hay không (và kiểm tra luôn `ffmpeg_proxy_maker.py` nếu cần).

## 2. Scope & Invariants
- **In-scope:**
  - Viết integration test encode video ngắn thật bằng FFmpeg (`libx264`, và `h264_nvenc` nếu khả dụng) qua `FfmpegEncoder` và `SegmentedFfmpegEncoder`, sau đó đọc bằng `ffprobe` kiểm tra đủ 4 tag BT.709.
  - Nếu `ffprobe` cho thấy tag nào bị thiếu/`unknown` (đặc biệt sau `concat -c copy` hoặc trên `h264_nvenc`), vá đúng chỗ gốc trong `ffmpeg_command_builder.py` / `segmented_encoder.py`.
  - Rà độc lập diff + kết quả `ffprobe` thực tế.
- **Out-of-scope:** không đổi profile bitrate/CRF/GOP, không chạm các file `AMN-16`.
- **Invariants:** tuân thủ `.agents/rules/vidkit-code-rules.md`; giữ nguyên chất lượng màu BT.709 limited range (`tv`).

## 3. Execution Plan
1. Chạy integration test encode 1 clip ngắn (`FfmpegEncoder` + `SegmentedFfmpegEncoder`) và probe `ffprobe -show_entries stream=color_space,color_primaries,color_transfer,color_range`.
2. Nếu thiếu tag: sửa lệnh encode (vd: đặt ở output args hoặc `-vf` / `bsf`), tái chạy test cho đến khi `ffprobe` trả đủ `bt709 / bt709 / bt709 / tv`.
3. Kiểm tra thêm `ffmpeg_proxy_maker.py` (chỉ ghi chú hoặc vá nếu proxy ảnh hưởng review màu).
4. Chạy 1 vòng review độc lập trên diff và output `ffprobe`.

## 4. Verification Matrix

| Check | Command / Evidence | Expected | Status |
| :--- | :--- | :--- | :--- |
| Integration test `FfmpegEncoder` + `ffprobe` | `python -m unittest ...` (test mới) | `color_space=bt709`, `color_primaries=bt709`, `color_transfer=bt709`, `color_range=tv` | ⏳ Pending |
| Integration test `SegmentedFfmpegEncoder` + `ffprobe` | `python -m unittest ...` (test mới) | Đủ 4 tag BT.709 sau `concat -c copy` | ⏳ Pending |
| Independent review | Subagent reviewer read-only | `PASS` (0 blocking) | ⏳ Pending |
