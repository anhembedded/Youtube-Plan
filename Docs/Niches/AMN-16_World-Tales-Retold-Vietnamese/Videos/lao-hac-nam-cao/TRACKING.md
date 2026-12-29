# TRACKING — Lão Hạc

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Bản VI đã xuất bản (baseline cũ) | Đã đăng *(không xóa)* | `https://youtu.be/XesaPeUbPao` (`1:06:25`, `720p`, `VP-156`, QC FAIL tạm duyệt) |
| **Tầng 5 — `05_SCRIPT.md` chuẩn `AMN-16`** | **Xong (`2026-12-29`)** | `94` cảnh, **`402` `T-ID`** nguyên văn `LH-VI-SCRIPT-51`, `Tone Mode A` + `[NO-HUMOR ZONE]` (`SC01`, `SC50–SC94`); bản cũ v3 15p lưu ở `archive/05_SCRIPT-v3-15p-legacy.md` *(lưu ý: `check_script_safety.py` chưa hỗ trợ header `AMN-16`, đã quét EDSA trực tiếp)* |
| **Tầng 5b — `05b_VOICE_PRODUCTION.md`** | **Draft (`0` fail / `0` warn máy)** | `eleven_v4`, `40.5%` tag, `0` `BANNED_TAGS`, `46` cảnh `[NO-HUMOR ZONE]` đã pass `check_voice_acting.py` (đã sửa `6` tag đau/sốc `T001–003, T226, T329, T359`); **chờ chủ dự án duyệt chọn giọng (`3` vai phụ) & chi phí trước khi sinh giọng** |
| **Anchor Index (`assets/anchors/README.md`)** | **Xong index (`2026-12-29`)** | Đối chiếu đủ `12/12` vai `LH-NV-01..12` + link Drive (`0` ảnh binary lưu trong repo; cần cắt solo `boards/` `4K` trước khi gen batch mới) |
| **Tầng 6 — `06_COMIC_PAGE_DIRECTION.md` + `subframes/`** | **Draft (`Blueprint ready`, QA fixed)** | `VP-906` Full-Bleed `16:9` (bỏ `20% trên` & inset), Check #1–5 (`SC12/23/85` đủ `6` lớp nghi lễ, `SC84` withhold, `SC84–94` sạch lỗi hậu tử), `4` lô `subframes/` (`11` cột `BP-05` `7` trụ, mã `T-ID` `1:1`): **`312` ảnh tạo mới + `312` nhịp `0 gen`** |
| **Tầng 6 — `06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`** | **Draft (`Blueprint ready`, QA fixed)** | `1:1` `94` cảnh + `Epilogue`; `AV Matrix` chỉ gắn mã stock thật (`20` SFX + `6` BGM, `SFX-107` giới hạn đúng cảnh tiền), liệt kê `GAP-01..GAP-11` làng quê `1940s` chờ chủ dự án duyệt chi phí |
| Duyệt QA độc lập (`QG-7`) / Pilot `SC01–02` | Chưa làm | Cần Owner duyệt `05b` + tải anchor cắt solo + pilot `6–8` khung |
| Bản Nhật (`JA-260`) & Anh (`EN-261`) | Tài liệu riêng | Giữ nguyên trong `long/ja/`, `long/en/` — lưu ý `edge-tts` cũ không phải chuẩn `AMN-16` cuối |
