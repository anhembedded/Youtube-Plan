# Số đo hiệu quả video

Chưa có bản phát hành công khai hoặc số liệu người xem (đang chờ Owner kiểm điện thoại và duyệt `🔴 HG-3` tại [08_FINAL_QC.md](long/en/08_FINAL_QC.md)).

## Số đo kiểm định bản dựng cuối (`VP-021_en`, 2026-11-26)
- **Tệp xuất bản:** `produce/VP-021_en/build/who-controlled-the-village.mp4` (`1920×1080`, `30 fps`, `h264/aac`, `16,565` frames, `552.167 s` / `9:12.17`, `188,985,310` bytes, `sha256_12: d06cc293ef17`, `0` `c2pa`)
- **Phụ đề rời (`D-056` / `RULE-08-SAFE-ZONE`):** `produce/VP-021_en/build/who-controlled-the-village_CC_youtube.srt` (`163` dòng, `6` ngoại lệ CPS đã chấp thuận ở ranh giới khoảng lặng)
- **Âm thanh (`AU-1..AU-5`):**
  - `AU-1` Integrated Loudness: `-14.5 LUFS` (`PASS`)
  - `AU-2` True Peak: `-1.1 dBTP` (`PASS`)
  - `AU-3` Loudness Range: `4.1 LU` (`INFO`)
  - `AU-4` Speech silence >= 0.8 s inside speech: `none` (`PASS`)
  - `AU-5` First speech start: `0.00 s` (`PASS`)
- **Hình ảnh & Nhịp (`VI-1..VI-3`, `MO-0..MO-10`):**
  - `VI-1` Black frames >= 0.1 s: `none` (`PASS`)
  - `VI-2` Frozen >= 1.5 s: `550.0+2.0` (`REVIEW` — dừng có chủ đích 2.0 s trên End Screen `EP03_end-screen.png`)
  - `VI-3` Flash screening: `frames=16565 swings=51 windows=none` (`PASS`)
  - `MO-0` Frames with YDIF: `16,565` (`PASS`)
  - `MO-8` Cuts & shot length: `58` cuts, min `0.1 s`, median `7.8 s` (`INFO`)
  - `MO-9` Motion per second: median `0.37`, p95 `4.67` (`INFO`)
  - `MO-10` Longest near-static run: `126 s, 12 s` (`REVIEW` — giữ khung bảng `EP03_gfx04` khi đọc thuyết minh 3 giai đoạn *Phá lỏng / Phá banh / Phá dứt điểm*)
  - `FLAG`: `0`
