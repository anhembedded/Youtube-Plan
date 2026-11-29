# Số đo hiệu quả video

Chưa có bản phát hành công khai hoặc số liệu người xem (đang chờ Owner kiểm điện thoại và duyệt `🔴 HG-3` tại [08_FINAL_QC.md](long/en/08_FINAL_QC.md)).

## Số đo kiểm định bản dựng cuối (`VP-021_en` · `Pass F+`, 2026-11-27)
- **Tệp xuất bản:** `produce/VP-021_en/build/who-controlled-the-village.mp4` (`1920×1080`, `30 fps`, `h264/aac`, `bt709/tv`, `16,009` frames, `533.633 s` / `8:53.63`, `174,283,402` bytes / `166.21 MiB`, `sha256_12: 90e3caeb2012`, `0` `c2pa`/`jumbf`)
- **Phụ đề rời (`D-056` / `RULE-08-SAFE-ZONE`):** `produce/VP-021_en/build/who-controlled-the-village_CC_youtube.srt` (`154` captions / `13,222` bytes, dựng qua `--clips` khớp từng khối `SC-1..15.mp3`, `11` ngoại lệ CPS `20.0–30.0` chấp nhận theo nhịp đọc tự nhiên)
- **Âm thanh (`AU-1..AU-5`):**
  - `AU-1` Integrated Loudness: `-14.5 LUFS` (`PASS`)
  - `AU-2` True Peak: `-1.4 dBTP` (`PASS`)
  - `AU-3` Loudness Range: `4.2 LU` (`INFO`)
  - `AU-4` Speech silence >= 0.8 s inside speech: `none` (`PASS` — `14` khoảng nghỉ chuyển cảnh đo trong `voice_en.wav`: `1.38 s – 2.02 s`)
  - `AU-5` First speech start: `0.00 s` (`PASS`)
- **Hình ảnh & Nhịp (`VI-1..VI-3`, `MO-0..MO-10`):**
  - `VI-1` Black frames >= 0.1 s: `none` (`PASS`)
  - `VI-2` Frozen >= 1.5 s: `372.0+1.9, 376.0+2.0, 380.0+1.5, 444.0+1.8, 530.0+2.0, 532.0+end` (`REVIEW` — giữ khung có chủ đích trên ảnh trực thăng `SC-12` dưới bảng `EP03_gfx08`, ảnh `CC22529` cuối `SC-13` và End Screen `EP03_end-screen.png`)
  - `VI-3` Flash screening: `frames=16009 swings=49 windows=none` (`PASS`)
  - `MO-0` Frames with YDIF: `16,009` (`PASS`)
  - `MO-8` Cuts & shot length: `55` cuts, min `0.3 s`, median `8.6 s` (`INFO`)
  - `MO-9` Motion per second: median `0.29`, p95 `4.47`, busiest `[65, 162, 308, 490, 493]` (`INFO`)
  - `MO-10` Longest near-static run: `344 s, 20 s` (`REVIEW` — giữ khung nền tư liệu `FX-02` zoom chậm dưới đồ họa USIA ở `344–364 s`)
  - `Contact sheets`: Đã tạo & kiểm tra mẫu `45/45` (`sheet_01.png..sheet_45.png`, `0.0s..533.0s`)
  - `FLAG`: `0`

## Kiểm định pilot CED-01 phương án C (VP-025_vi, 2026-11-29)

| Bản dựng | SHA-256 (12 ký tự) | Kiểm tra |
| --- | --- | --- |
| [Mẫu 16 giây](long/vi/preview/ced01-scene/CED01_optionC_16s_sample.mkv) | `caa82f2771d5` | 384 khung, kiểm 19 khung trên 2 contact sheet. Cảnh cận phủ kín khung ở giây 8–16 và bỏ lớp bụi, sương trên cảnh cận. |
| [Pilot 68 giây](long/vi/preview/ced01-scene/CED01_pilot_optionC_68s_sample.mkv) | `a97d4f715b6e` | 1.632 khung, kiểm 77 khung trên 7 contact sheet. Cảnh cận phủ kín khung ở giây 12–24, gồm nền, nhân vật và hàng rào chuyển động lệch nhẹ. |

- Cả hai tệp là MKV 1920×1080, 24 fps, H.264/AAC, BT.709. Âm thanh là nhạc thử. SRT `timing_*.srt` dùng để canh thời gian. Phụ đề lời dẫn và kiểm khớp lời đều N/A.
- Probe không phát hiện chuỗi khung đen từ 0,1 s hoặc nhấp nháy trong cả hai tệp. Có một khung gần đen lúc vào bản đồ ở giây 24 của pilot. Nhãn minh họa mờ dần khoảng 0,3 s ở đầu và cuối cảnh do FX-19. Chưa chạy kiểm tra va chạm chữ theo từng khung hoặc xem trên điện thoại.
- Pilot đo −14,7 LUFS và −1,9 dBTP. VI-2 báo giữ hình tại 64,0 s và 66,0 s, sau khi camera SC-5 dừng trên biểu đồ. Mẫu 16 giây đo −15,3 LUFS. TE-1 và TE-9 áp dụng mục tiêu khung dọc và cơ chế fast-start MP4 của probe.
- Trước HG-2, cần nguồn ảnh native 1080p, Việt hóa đồ họa 77 → 27 ở SC-4, dời thẻ đang che chữ gốc ở SC-5 và kiểm lại nhãn qua điểm cắt.

## Phúc kiểm pilot CED-01 (VP-025_vi, 2026-11-29)

- [Pilot QC02, MKV](long/vi/preview/ced01-scene/CED01_pilot_optionC_68s_qc02.mkv), SHA-256 `890e2a773282`, 1.632 khung, 1920×1080 @ 24 fps, 68,021 s tính theo container. Lint 0 finding. Đã xem 77 khung lấy mẫu trên 7 contact sheet của tệp giao.
- SC-1 và SC-2 hiện nhãn minh họa từ khung đầu đến sát điểm cắt. Không còn khung gần đen lúc vào SC-3 ở giây 24. SC-4 dùng đồ họa tiếng Việt, giữ nguyên số ấp bị tấn công và mốc tháng theo F-03. SC-5 dời thẻ lên khoảng trống bên phải và tách số báo cáo tháng 4 khỏi con số dự phóng tháng 7 theo F-02.
- AU-1 −14,7 LUFS, AU-2 −1,9 dBTP. VI-1/2/3 đạt. Hai khoảng giữ hình ở giây 64 và 66 không còn bị VI-2 đánh dấu. MO-10 vẫn yêu cầu kiểm nhịp từ giây 44–50, khi giữ đồ họa và lời giải thích trên thẻ. Sẽ đánh giá nhịp cùng giọng dẫn. TE-1 và TE-9 dùng mục tiêu khung dọc và cơ chế fast-start MP4 của probe.
- Phụ đề và kiểm khớp lời N/A vì pilot dùng nhạc thử. Chưa kiểm trên điện thoại. Nguồn ảnh SC-1 có bản gốc 1376×768 theo [ghi nhận sản xuất](long/vi/preview/ced01-scene/README.md). Đo tệp gốc SC-2 được 1024×576. Cả hai bản 2048×1152 dùng để thử parallax đều qua phóng ảnh và chưa đạt điều kiện ảnh gốc 1080p trước HG-2.
