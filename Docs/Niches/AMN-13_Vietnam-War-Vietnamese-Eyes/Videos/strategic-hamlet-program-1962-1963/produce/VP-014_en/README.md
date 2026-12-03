# VP-014_en — The Strategic Hamlet Program

**Bản dựng hiện hành (chờ HG-3):** Dựng lại toàn bộ `SC-3..SC-19` theo quyết định không dùng ảnh AI và không dùng slide chữ nền đen; thay bằng 16 clip màu gốc NARA 1962 (`NAID 28773/28774`, `Unrestricted`), màn hình mở tập điện ảnh `editorial-title` (`Proposal B`: letterbox `2.39:1` + viền đồng mảnh + chữ serif căn giữa + `SFX-12`), HUD chữ nhật tối mờ không viền (`card_style: "editorial"`, `EditorialCardPainter` trong `pack.json`) nổi trực tiếp trên cảnh, và 4 bản đồ động chuẩn `CH-12` (`descend_from` / `push`, `tracks`, `zones`, tự hiểu khi tắt tiếng). Tra [file nguồn và ảnh của tập](../../sources/README.md) và [danh mục FX riêng của AMN-13](../../../../Channel/FX-Catalogue.md).

Tập 1 · bản dài tiếng Anh · 1920 × 1080 · 30 fps · Tầng 8 chờ HG-3.

- [project.json](project.json) và [scenes.json](scenes.json) khai đủ 16 nhịp cảnh, 16 đoạn phim NARA trong `assets/clips/` (`VA-17a..k`, `VA-18a..f` <13 MiB/tệp), bản quét thật Pentagon Papers (`VA-16`, `NARA 5890494`, `Unrestricted`), các ảnh Củ Chi (`VA-06..10` chờ xác minh quyền), phần CTA và màn hình kết 20 giây tách riêng.
- [Kịch bản dành cho Vidkit](Kit-script_long_en.md) giữ nguyên văn lời đã duyệt và 16 đoạn giọng thật.
- Phụ đề `147` cue (`long/en/produce/subtitles_en.srt`) đốt một lớp duy nhất vào MP4; tệp `.srt` xuất kèm trong `build/` đã đổi tên thành `build/strategic-hamlet-program-1962-1963_CC_youtube.srt` để trình phát không bật chồng phụ đề mềm.
- Âm thanh chuẩn sạch nền: `AMB-FIELD` (`-24`), `SFX-25` (`-36`, đúng chuẩn room tone sạch tiếng xì nền), `SFX-28` (`-14`), `SFX-12` (`-14` ở `SC-3`), khoảng nghỉ không lời + lia cam 4 giây ở cuối `SC-1` (`10.84–14.84 s`) trước khi vào `SC-3`, và 5 chặng BGM xuyên suốt đồng nhất `below_db: 6` (`BGM-08` ở `SC-1..4`, `BGM-19` take 1 ở `SC-5..8`, `BGM-19b` take 3 ở `SC-9..11`, `BGM-09` ở `SC-13..17`, `BGM-11` ở `SC-19`). Toàn bộ `footage-clip` dùng `fit: "contain"` giữ nguyên tỷ lệ gốc 4:3 / ~3:4.

## Bản cắt thô & mẫu đối chiếu (giữ lại)

- `build/strategic-hamlet-program-1962-1963_draft.mp4` · 8:22.73 · 672 × 378 · 30 fps.
- `build/Cuchi-opening-preview.mp4` (mẫu mở đầu 14s đã duyệt cách dẫn mắt), `build/VP-014_en_preview_2m23-3m49.mp4` (đoạn mẫu giữa phim) & `build/VP-014_en_demo_SC1-SC3-SC5.mp4` (bản demo 66s đã duyệt nhịp nghỉ 4s & `fit: "contain"`).

## Bản 1080p chốt cuối chờ kiểm điện thoại & HG-3 · 2026-11-22

- MP4 cục bộ (gitignore theo D-056): `build/strategic-hamlet-program-1962-1963.mp4` · `506.73 s` (`15.202` frames) · `1920 × 1080` · `30 fps` · H.264 (`yuv420p`, `bt709`) / AAC (`48 kHz`, `stereo`) · `203,354,599` bytes · `sha256_12: 7d72e0c72aa2`.
- Thực đo tối ưu worker (trên máy 12 CPU + NVENC): `--workers 7` hết `497.9 s` (`30.3 fps`), `--workers 8` nhanh nhất `420.5 s` (`35.8 fps`), mặc định build đã chốt **4 core** theo yêu cầu Owner.
- Kết quả `vidkit video-make --quality final` (`exit code 0`, mặc định 4 core): **`0` FLAG** — `AU-1` `−14.7 LUFS` PASS, `AU-2` `−1.6 dBTP` PASS, `AU-3` `3.5 LU`, `AU-4` PASS (`none`), `AU-5` PASS (`0.00 s`), `VI-1` PASS (`none`), `VI-2` PASS (`none`), `VI-3` PASS (`frames=15202 swings=47 windows=none`), `MO-0` PASS (`15202`), `MO-8` (`65 cuts, min 0.3, median 6.3`), `MO-9` (`3.16, 7.36`), `MO-10` REVIEW duy nhất tại `497 s, 9 s` (màn hình kết không lời cuối tập). Đã kiểm tra 100% 43 contact sheet từng giây (`0.0s..506.0s`); toàn bộ 100% `footage-clip` (kể cả `SC-7` & `SC-8`) giữ nguyên tỷ lệ gốc `fit: "contain"`, không crop. Chờ Owner xem trên điện thoại thật, nghe phối âm sạch nền mới và duyệt quyền `VA-06..10` tại `HG-3`.
