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
