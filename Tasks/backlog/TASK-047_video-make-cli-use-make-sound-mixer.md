# TASK-047 — `video_make_cli.py`: dùng `make_sound_mixer()` thay vì hardcode `FfmpegSoundMixer()`

- **Task type:** Execution
- **Reasoning demand:** Low
- **Risk:** Low
- **Size:** S
- **Readiness:** Ready
- **Status:** ✅ Done (2026-12-31) — Independent review: `PASS WITH FOLLOW-UPS` (0 blocking)
- **Owner / Hat:** `vidkit-dev` (Executor) + Independent Reviewer

## 1. Context & Evidence
- `tools/vidkit/vidkit/project/impl/video_make_cli.py:324` đang hardcode `FfmpegSoundMixer()` khi khởi tạo `StandardBuildCommand`, nên lệnh `video-make` bỏ qua `make_sound_mixer()` (bỏ qua `stem-v2` Pocket EQ và `VIDKIT_EXPORT_STEMS`).
- `command_wiring.py` và `timeline_wiring.py` đã chuyển sang `make_sound_mixer()`.

## 2. Scope & Invariants
- **In-scope:**
  - Thay `FfmpegSoundMixer()` tại `video_make_cli.py:324` bằng `make_sound_mixer(reporter=rep)`.
  - Bỏ import thừa `FfmpegSoundMixer` trong `video_make_cli.py` (nếu không còn dùng chỗ nào khác).
  - Thêm integration test kiểm tra `video-make` (hoặc `run_video_make`) nối đúng backend từ `make_sound_mixer()` và tôn trọng `VIDKIT_MIXER=stem|ffmpeg` + `VIDKIT_EXPORT_STEMS`.
  - Rà độc lập diff + kết quả test (`PASS` / `PASS WITH FOLLOW-UPS` / `REVISE`).
- **Out-of-scope:** không chạm các file `AMN-16` hoặc các lệnh CLI khác ngoài `video_make_cli.py`.
- **Invariants:** tuân thủ `.agents/rules/vidkit-code-rules.md` (`<= 400` dòng/file, `<= 40` dòng/hàm, import qua module root).

## 3. Execution Plan
1. Kiểm tra mọi chỗ dùng `FfmpegSoundMixer` trong `video_make_cli.py`.
2. Đổi dòng `324` sang `make_sound_mixer(reporter=rep)` (import từ `.sound_mixer_wiring`).
3. Viết integration test xác nhận:
   - Mặc định (`VIDKIT_MIXER=auto` có `numpy`) dùng `StemAccumulatorMixer` (`stem-v2` Pocket EQ).
   - `VIDKIT_MIXER=ffmpeg` fallback về `FfmpegSoundMixer`.
   - `VIDKIT_EXPORT_STEMS=1` hoạt động khi build qua `video-make`.
4. Chạy test suite liên quan + `test_command_architecture`.
5. Chạy 1 vòng review độc lập trên toàn bộ diff và sửa mọi finding chặn.

## 4. Verification Matrix

| Check | Command / Evidence | Expected | Status |
| :--- | :--- | :--- | :--- |
| Integration test `video-make` mixer wiring | `python -m unittest ...` (test mới) | Pass, xác nhận đúng backend & `VIDKIT_EXPORT_STEMS` | ⏳ Pending |
| Regression tests | `test_command_architecture`, `test_stem_accumulator_mixer`, `test_rich_logging` | All OK | ⏳ Pending |
| Independent review | Subagent reviewer read-only | `PASS` (0 blocking) | ⏳ Pending |
