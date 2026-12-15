# 06b — Thiết kế Âm thanh (Short 9:16)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Phiên bản:** 1.5 · 2026-12-15
- **Nguồn:** [Script 1.2](en/05_SCRIPT.md) · [6 take Mark/Jessica đã duyệt](en/05b_VOICE_PRODUCTION.md) · [Storyboard](06_VISUAL_STORYBOARD.md)
- **Trạng thái:** 🟡 Voice và nguồn Foley đã chọn. Đã đo mix bản xem 1080p. Chờ nghiệm thu.

| Lớp | Quyết định | Tình trạng |
| :--- | :--- | :--- |
| Thoại | Dùng riêng sáu WAV 48 kHz, đúng câu và phiên bản. Giữ vị trí dưới đây cho animatic. | Đã đo, Owner nghe duyệt. |
| Ambience | Nhẹ ở cửa và bàn làm việc, đặt sau lời. | Bỏ trong animatic. Chỉ vào nếu giúp đọc không gian. |
| Foley | Dùng [tiếng báo điện thoại nội bộ](../assets/audio/sfx/SFX-02_phone-ping.mp3) ở S01 từ 1,45s, file 1,76s, giảm 3 dB so với mặc định track. S08 giữ yên để bảo toàn dư âm cú chốt. | Tệp local của Pilot thuộc VA-04. [Hồ sơ nguồn đã xác nhận](../long/06b_AUDIO_DESIGN.md). SHA-256 `b0265fa88941ef0e3ad57a2797587bdc0f0911d66f6ed986bcd8d4eef8341407`. |
| Nhạc | Giữ khoảng trống quanh “Both feet?” và cú lộ ngưỡng cửa. | Bản thử không dùng nhạc hoặc laugh track. |

| Cue | Shot | Vào | Hết file | Khoảng trống cần giữ |
| :--- | :--- | ---: | ---: | :--- |
| R01 | S02 | 3,35s | 5,59s | Cap nói gọn, để hình tác vụ giữ ý. |
| R02 | S03 | 8,50s | 9,94s | 0,36s trước R03. |
| R03 | S03 | 10,30s | 11,50s | Lịch giữ tới hết S03. |
| R04 | S04 | 15,10s | 16,94s | Nhường thời gian cho động tác hạ điện thoại. |
| R05 | S05 | 21,10s | 21,98s | 2,02s đến R06, chủ yếu cho S06. |
| R06 | S07 | 24,00s | 25,68s | 2,32s đến hết Short, gồm nhịp xác nhận. |

Thời lượng WAV lấy từ [hồ sơ đo](en/voice-review-v12/voice-takes.json). Animatic dùng cùng nguồn voice và khoảng giữ hình. Tiếng báo kết thúc khoảng 3,21s trước khi R01 vào 3,35s. Mix đích nếu có ambience/Foley dùng mốc dự kiến −14 LUFS-I, true peak tối đa −1 dBTP. Mốc này cần đo trên bản giao cuối.

Bản [MP4 để duyệt](en/pilot01-short-v1.1-review.mp4) qua two-pass loudnorm để cân mục tiêu. Đo lại trên AAC được −13,92 LUFS-I và −1,41 dBTP.
