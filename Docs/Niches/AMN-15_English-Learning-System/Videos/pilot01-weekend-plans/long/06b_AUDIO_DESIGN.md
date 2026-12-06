# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (khớp `05 v2.2` & `timeline.json` v2: `218.80 s` video / `218.92 s` audio, `-14.3 LUFS`, `-1.3 dBTP`, `48 kHz AAC-LC`)
- **Ngày lập:** 2026-12-03 (`v2.2` đồng bộ `2026-12-06` theo bản dựng v2 `fca566125e24`)
- **Mục tiêu:** Đảm bảo Foley SFX đa lớp sạch bản quyền `100%` (`D-039`, `D-100`) và đóng điều kiện `VA-04` trước `HG-2`.

---

## 1. Bảng Danh mục Foley SFX & BGM Đã Lưu (`assets/audio/sfx/` — `VA-04`)

| ID Âm thanh | Beat sử dụng | Mô tả âm thanh | Nguồn & Tệp thực tế (Đo `ffprobe` / `ebur128`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| `SFX-01` | `B01`, `B06` | Tiếng bước chân nhẹ trong phòng / ngoài phố | Owner gen ElevenLabs: `SFX-01_footsteps-bedroom_take1.mp3` (`3.08s`, `-39.8 LUFS`; `take2`: `-46.3 LUFS`) | `🟢 CLEARED` |
| `SFX-02` | `B01–B02` | Tiếng *BUZZ + PING* tin nhắn điện thoại sắc nét | Owner gen ElevenLabs: `SFX-02_phone-ping.mp3` (`1.76s`, `-26.2 LUFS`) | `🟢 CLEARED` |
| `SFX-03` | `B01–B02` | Tiếng gõ phím laptop nhanh | Owner gen ElevenLabs: `SFX-03_keyboard-typing_take2.mp3` (`3.20s`, `-33.4 LUFS`; `take1/take3` giữ dự phòng) | `🟢 CLEARED` |
| `SFX-04` | `B03` | Tiếng mưa rơi ngoài cửa sổ (chỉ dùng ở `B03`, **0%** ở `B02`) | Owner gen ElevenLabs: `SFX-04_rain-window_take2.mp3` (`10.88s`, `-47.2 LUFS`; `take1`: `-47.5 LUFS`) | `🟢 CLEARED` |
| `SFX-05` | `B04–B05` | Không khí quán café êm (ly tách sứ chạm nhẹ) | Owner gen ElevenLabs: `SFX-05_cafe-ambience_take2.mp3` (`10.88s`, `-36.8 LUFS`; `take1`: `-44.9 LUFS`) | `🟢 CLEARED` |
| `SFX-06` | `B06–B07` | Không khí phố sáng + chợ nghệ thuật ngoài trời rộn ràng nhẹ | Owner gen ElevenLabs: `SFX-06_street-market_take2.mp3` (`10.88s`, `-38.2 LUFS`; `take1`: `-39.3 LUFS`) | `🟢 CLEARED` |
| `SFX-07` | `B08` | Tiếng gõ cửa gỗ 2 nhịp (`0..1.35s`) + *ting* dịu (`1.45..2.85s`) sau `7.0s` | Owner gen ElevenLabs: `SFX-07_door-knock-chime_take2.mp3` (`2.88s`, `-29.2 LUFS`; `take1`: `-35.2 LUFS`) | `🟢 CLEARED` |
| `SFX-25` | `B08` | Nền phòng văn phòng yên tĩnh dưới `7.0s` Free Response | Kho dùng chung dự án: `Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3` (`-38 dB`, ElevenLabs dự án) | `🟢 CLEARED` |
| `BGM-01` | `B01–B08` | Nhạc nền acoustic ấm nhẹ (`44.1 kHz stereo`, ducking dưới thoại `-24 dB`, ngắt theo Silence Map) | Owner gen ElevenLabs (`2026-12-04`): `assets/audio/music/BGM-01_urban-acoustic-warm_30s.mp3` (`30.04s`, `-15.1 LUFS`, `Peak -1.2 dBFS`) | `🟢 CLEARED` |
| `AUD-END` | `B09` (`MF-11` & `END-01`) | Nhạc hiệu kết tập **AMN-15 (`30.04s`)** — acoustic guitar tươi vui kết mở, dùng lại giữa các tập dài | Owner gen ElevenLabs (`2026-12-04`): `assets/audio/music/AUD-END_amn15-outro-jingle_30s.mp3` (`30.04s`, `-14.5 LUFS`, `Peak -1.1 dBFS`) | `🟢 CLEARED` |

### Prompt tạo `AUD-END` (ElevenLabs — chọn duration `15.0 s`)
```text
Warm cheerful indie acoustic guitar and gentle marimba outro jingle for a friendly cozy urban comedy series, bright uplifting chord progression with soft vinyl warmth and playful relaxed vibe, clean loop-friendly finish, zero vocals, zero heavy drums
```

## 2. Bản đồ Khoảng lặng & Nhạc nền Thực tế (*Silence & Bed Map* — `timeline.json` v2 `218.80 s`)
1. **`0.0 - 3.6 s` (`V00`, Opening):** Chỉ dùng `OPEN_JINGLE` (`AUD-END`, `fade_out 0.8s`), không chèn tiếng bước chân `SFX-01`.
2. **`3.6 - 9.1 s` (`V01–V02`, `B01`):** `M1` (`BGM-01`, `fade_in 0.4s`) đi cùng `FX1` (`SFX-01` tại `3.6s`), ngắt `M1` `0.6s` trước `"Huh? A text?"` khi `FX2` (`SFX-02` ping) nổ.
3. **`38.0 - 53.5 s` (`V09`, `B05`):** Giữ nhịp ngắt câu *deadpan* trước lời đề nghị `"Let's just play it by ear."` của Cap trên nền `AMB2` siêu nhẹ.
4. **`135.3 - 177.4 s` (`V_RC1_H..V_RC5_H`, Part 5):** `5` khoảng im lặng gợi nhớ (`3.5 s` mỗi cụm, tổng `5` lượt) giữa câu hỏi `T18..T22` và đáp án `R01..R05` trên nền `M3` cực nhỏ (`-58 dB`).
5. **`183.8 - 190.6 s` (`V19_H`, Part 6 `POV`):** `7.0 s` khoảng lặng *Free Response* trên nền văn phòng yên tĩnh `SFX-25` (`AMB4`) trước đáp án mẫu của Cap (`T17`, `190.6–195.9s`).
6. **`195.9 - 218.8 s` (`V_SUM..V21_END`, Part 7–8):** `M3` nối liền qua `TPL-06`, chuyển mượt sang `END` (`AUD-END`, `fade_in 0.5s`, `fade_out 2.0s`) từ `V20` (`201.9s`) tới hết `V21_END`.

> `vidkit video-sound` xác nhận **`50/50` cảnh (`SC-V00..SC-V21_END`) có `0` khoảng lặng ngoài ý muốn (`silence: none`)**.
