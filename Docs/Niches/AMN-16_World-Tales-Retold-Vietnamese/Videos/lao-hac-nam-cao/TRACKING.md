# TRACKING — Lão Hạc

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Bản VI đã xuất bản (baseline cũ) | Đã đăng *(không xóa)* | `https://youtu.be/XesaPeUbPao` (`1:06:25`, `720p`, `VP-156`, QC FAIL tạm duyệt) |
| **Tầng 5 — `05_SCRIPT.md` chuẩn `AMN-16`** | **Xong (`2026-12-29`)** | `94` cảnh, **`402` `T-ID`** nguyên văn `LH-VI-SCRIPT-51` (`~64,0` phút thoại thuần / `~69,5` phút gồm nghỉ), `Tone Mode A` + `[NO-HUMOR ZONE]` (`SC01`, `SC50–SC94`); bản cũ v3 15p lưu ở `archive/05_SCRIPT-v3-15p-legacy.md` *(lưu ý kỹ thuật: `check_script_safety.py` trả `SS-00` & `check_voice_sync.py` trả `EXIT 1` vì chưa hỗ trợ header native `AMN-16`; đã quét EDSA trực tiếp `0` vi phạm)* |
| **Tầng 5b — `05b_VOICE_PRODUCTION.md`** | **Draft (`0` fail / `0` warn máy)** | `eleven_v4`, `40.5%` tag, `0` `BANNED_TAGS`, `46` cảnh `[NO-HUMOR ZONE]` & `VA-C01` + `--audition-ids` đã pass `check_voice_acting.py`; **chờ chủ dự án duyệt chọn giọng (`3` vai phụ), `K1/K2` & chi phí trước khi sinh giọng** |
| **Anchor Index & Prompts (`assets/anchors/`)** | **Xong (`2026-12-29`)** | [`assets/anchors/README.md`](assets/anchors/README.md) (`12/12` vai `LH-NV-01..12` + link Drive, `0` binary local) & [`ANCHOR-PROMPTS-LAO-HAC-2026-12-29.md`](assets/anchors/ANCHOR-PROMPTS-LAO-HAC-2026-12-29.md) (**`14` bảng prompt** chuẩn Bắc Bộ `1940s`) |
| **Khóa lịch sử & Pilot `SC01`** | **Sẵn sàng (`2026-12-29`)** | [`RETRO-IMAGE-DIRECTION.md`](long/vi/RETRO-IMAGE-DIRECTION.md) (tư liệu `1943`, trang phục Bắc Bộ, `SC85`/`SC12`, chó ta) · [`BRIEF-SC01.md`](long/vi/BRIEF-SC01.md) (`4` ảnh pilot `SC01`) · [`IMAGE_QA_LOG.md`](long/vi/IMAGE_QA_LOG.md) |
| **Tầng 6 — `06_COMIC_PAGE_DIRECTION.md` + `subframes/`** | **Draft (`Blueprint ready`)** | `VP-906` Full-Bleed `16:9` (đã dọn sạch `14` `Inset:`, `SC07/43/66/91`, `SC73–76`, `479` `áo bà ba`), `4` lô `subframes/` (`11` cột `BP-05` `7` trụ, `T-ID` `1:1`): **`312` ảnh tạo mới + `312` nhịp `0 gen` = `624` nhịp** (`3.829,5 s + 14,0 s Epilogue`) |
| **Tầng 6 — `06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`** | **Draft (`Blueprint ready`)** | `1:1` `94` cảnh + `Epilogue`; `AV Matrix` gắn đủ mã stock thật (`6` BGM + `20` SFX trên đĩa, `SFX-107` `13` cảnh tiền, `SFX-72` `11` cảnh đêm) & đủ **`GAP-01..GAP-11`** chờ chủ dự án duyệt chi phí |
| Duyệt QA độc lập (`QG-7`) / Pilot `SC01–02` | Chưa làm | Cần Owner duyệt `05b` + tải anchor cắt solo + pilot `6–8` khung |
| Bản Nhật (`JA-260`) & Anh (`EN-261`) | Tài liệu riêng | Giữ nguyên trong `long/ja/`, `long/en/` — lưu ý `edge-tts` cũ không phải chuẩn `AMN-16` cuối |
