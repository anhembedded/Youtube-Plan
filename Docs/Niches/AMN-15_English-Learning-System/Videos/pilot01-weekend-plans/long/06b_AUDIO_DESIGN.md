# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (khung tham chiếu `05 v2.0`, canh timeline Assembly thật theo lời thoại `65.46s`, `-14 LUFS`, `True Peak <= -1.2 dBFS`)
- **Ngày lập:** 2026-12-03 (`v2.1` đã khóa tệp ElevenLabs SFX thực tế `VA-04`)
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

## 2. Bản đồ Khoảng lặng (*Silence Map*, `CH-6` — Đồng bộ Timeline Thực tế `94.0s`)
1. **`4.05 - 4.65s` (`0.6s`):** Ngắt nền bước chân, nổ `ImpactFrame` + `PING!` (`SFX-02`) trước `"Huh? A text?"` (`B01–B02`).
2. **`41.38 - 42.45s` (`1.07s`):** Ngắt toàn bộ thoại và kéo giảm nền café siêu nhẹ cho *deadpan pause* khi `Cap` nhìn danh sách của `Gemma` (`B05`).
3. **`79.67 - 86.67s` (`7.00s`):** Khoảng im lặng nền văn phòng siêu nhẹ (`SFX-25`) cho *Free Response / Transfer* (`B08`) trước tiếng *ting* `SFX-07` và câu đáp mẫu của `Cap (Mark)`.
