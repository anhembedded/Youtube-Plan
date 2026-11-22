# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

<!-- SCHEMA: AUDIO_DESIGN_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh (Soundscape Philosophy)

- **Bản sắc âm thanh (Sonic Identity):** Không gian âm thanh điện ảnh tài liệu 4 lớp hoàn chỉnh: sâu lắng, chân thực, giữ nhịp thở tự nhiên của bối cảnh lịch sử.
- **Quy chuẩn Khoảng lặng (Strategic Silence vs Dead Air):**
  - Tuyệt đối tránh "Dead Air" (mất âm thanh hoàn toàn 0 dBFS) khiến người xem tưởng lỗi mạng hoặc nền tảng gắn cờ lỗi phát.
  - Khi có khoảng lặng kịch tính (Negative Space): **Tắt hoàn toàn giọng đọc (VO) và nhạc nền (BGM), nhưng vẫn duy trì lớp Âm thanh Môi trường (Ambience / Room Tone)** ở mức khẽ (-38 dB đến -32 dB, chuẩn khuyến nghị -36 dB). Giữ khoảng lặng này từ 1.0 đến 2.5 giây.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- Mức âm lượng: -14 dB đến -12 dB True Peak.
- Sidechain ducking: Tự động hạ âm lượng BGM xuống thêm -4 dB đến -6 dB khi có giọng đọc.

### Lớp 2: Nhạc nền (BGM Track Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Đoạn thời gian | Đoạn kịch bản (Sequence) | Tên bản nhạc (BGM Track) | Tính chất âm nhạc & Năng lượng | Âm lượng khi không có VO | Âm lượng khi có VO | Chuyển nhạc (Transition) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| 0:00 - 1:30 | SEQ-01: Mở đầu | `BGM-01_intro_theme.mp3` | Drone tĩnh lặng, kỳ ảo, đặt vấn đề | -18 dB | -24 dB | Crossfade 2.0s sang SEQ-02 |
| 1:30 - 3:45 | SEQ-02: Thâm nhập | `BGM-02_discovery.mp3` | Dàn dây / piano, nhịp độ khám phá | -16 dB | -22 dB | Giảm dần tại điểm thắt |
| 3:45 - 6:30 | SEQ-03: Xung đột | `BGM-03_tension.mp3` | Bộ gõ trầm dồn dập, căng thẳng tăng dần | -14 dB | -20 dB | Cắt đột ngột (Cut to silence) ở cao trào |
| 6:30 - 8:00 | SEQ-04: Cao trào | `BGM-04_climax.mp3` | Giao hưởng mở rộng, bùng nổ nhận thức | -14 dB | -19 dB | Giảm dần nhường chỗ cho kết luận |
| 8:00 - 9:30 | SEQ-05: Dư ba | `BGM-05_contemplation.mp3` | Solo cello trầm lắng, chiêm nghiệm | -20 dB | -26 dB | Fade out chậm 4.0s về 0 |

### Lớp 3: Âm thanh Môi trường & Không gian (Ambience / Drone / Room Tone)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Đoạn thời gian | Loại không gian âm thanh | Tệp âm thanh nguồn | Mức âm lượng | Ghi chú & Tác dụng |
| :---: | :--- | :--- | :---: | :--- |
| Toàn bộ video | Tiếng gió rừng nhẹ / Room tone phòng lưu trữ | `ambience_room_tone.wav` | -36 dB | Giữ không gian sống động, chống hiện tượng Dead Air |
| SEQ-01 & 02 | Tiếng côn trùng nhiệt đới / Tiếng mưa xa | `ambience_tropical_forest.wav` | -32 dB | Tạo cảm xúc cô độc và hoài niệm |
| SEQ-03 (Xung đột) | Tiếng cơ khí âm u / Tiếng gió lạnh rít | `ambience_industrial_low.wav` | -30 dB | Đẩy cao cảm giác ngột ngạt, đe dọa |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm | Khớp Shot | Tên hiệu ứng âm thanh | Tệp nguồn | Tác dụng tâm lý |
| :---: | :---: | :--- | :--- | :--- |
| 0:02 | S01 | Tiếng kim loại ngân sâu hoặc chuông trầm | `sfx_deep_impact.wav` | Đánh thức sự chú ý của người xem |
| 1:28 | S05 | Khoảng lặng kịch tính (VO & BGM tắt, chỉ còn Room Tone) | — | Tạo điểm nhấn trước câu hỏi bước ngoặt (1.5s) |
| 3:46 | S12 | Tiếng rè máy vô tuyến truyền tin quân sự | `sfx_radio_squelch.wav` | Báo hiệu biến cố bùng nổ |
| 7:28 | S25 | Tiếng thở phào hoặc tiếng chuông vang xa | `sfx_resonance_bell.wav` | Giải tỏa căng thẳng sau cú lật nhận thức |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target RMS / Peak) | Thiết lập xử lý âm thanh |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | -14 dB đến -12 dB True Peak | EQ cắt tần số thấp (<80Hz), nén Compressor nhẹ |
| **Nhạc nền (BGM)** | -24 dB đến -18 dB khi có lời đọc | Sidechain Ducking tự động hạ âm khi có tiếng người |
| **Môi trường (Ambience)** | -36 dB đến -30 dB liên tục | Giữ nền tĩnh, không để trống sóng âm |
| **Hiệu ứng (SFX)** | -16 dB đến -10 dB tùy điểm nhấn | Cắt dải tần 1kHz–3kHz để không đè vào giọng đọc |
| **Tổng thể xuất bản (Master)** | **-14 LUFS (±1.0 LUFS)** | True Peak $\le$ -1.0 dBFS (chuẩn YouTube/Reels) |
