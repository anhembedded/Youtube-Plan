# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft / 🟢 Pass (QG-6)

---

## 1. Định hướng Không gian Âm thanh (Soundscape Philosophy)

- **Bản sắc âm thanh (Sonic Identity):** Không gian âm thanh mang tính điện ảnh tài liệu: sâu lắng, chân thực, tạo cảm giác thời gian ngưng đọng.
- **Tương tác giữa Giọng đọc và Âm nhạc:** Giọng đọc là nhạc cụ chính; nhạc nền (BGM) chỉ nâng đỡ cảm xúc chứ không tranh chấp dải tần với giọng nói. Mọi điểm cao trào kịch tính đều có sự phối hợp giữa hiệu ứng âm thanh (SFX) và khoảng lặng.

---

## 2. Bảng Phân bổ Nhạc nền (BGM Track Plan)

| Đoạn thời gian | Đoạn kịch bản (Sequence) | Tên bản nhạc (BGM Track) | Tính chất âm nhạc & Năng lượng | Âm lượng (dB) | Điểm chuyển nhạc (Music Transition) |
| :---: | :---: | :--- | :--- | :---: | :--- |
| 0:00 - 1:30 | Seq 1: Mở đầu | `BGM-01_minimal-drone.mp3` | Drone tối giản, huyền bí, kỳ ảo | -22 dB | Crossfade 2.0s sang Seq 2 |
| 1:30 - 3:45 | Seq 2: Thâm nhập | `BGM-02_ancient-strings.mp3` | Đàn dây cổ điển, nhịp điệu khám phá | -20 dB | Giảm dần âm lượng tại điểm thắt |
| 3:45 - 6:30 | Seq 3: Xung đột | `BGM-03_tension-percussion.mp3` | Trống trầm dồn dập, căng thẳng tăng dần | -18 dB | Cắt đột ngột (Cut to silence) ở cao trào |
| 6:30 - 8:00 | Seq 4: Cao trào | `BGM-04_epiphany-climax.mp3` | Giao hưởng mở rộng, bùng nổ nhận thức | -16 dB | Giảm dần để nhường chỗ cho kết luận |
| 8:00 - 9:30 | Seq 5: Dư ba | `BGM-05_contemplation.mp3` | Cello đơn độc, lắng đọng, chiêm nghiệm | -24 dB | Fade out chậm 4.0s về 0 |

---

## 3. Danh mục Hiệu ứng Âm thanh & Điểm im lặng (SFX & Silence Cues)

| Thời điểm | Khớp Shot | Loại âm thanh (SFX / Silence) | Mô tả âm thanh | Tác dụng tâm lý |
| :---: | :---: | :---: | :--- | :--- |
| 0:02 | S01 | SFX | Tiếng kim loại ngân dài và âm u (`sfx_bronze_ring.wav`) | Đánh thức cảm giác cổ xưa |
| 0:48 | S04 | Khoảng lặng (Silence) | Im lặng hoàn toàn (Negative Space) trong 1.5 giây | Thu hút sự chú ý tuyệt đối trước câu hỏi lớn |
| 3:46 | S12 | SFX | Tiếng sấm xa và lửa cháy lách tách (`sfx_distant_fire.wav`) | Báo hiệu biến cố lịch sử |
| 7:28 | S25 | SFX | Tiếng thở phào hoặc tiếng chuông ngân sâu | Giải tỏa căng thẳng sau cú lật |

---

## 4. Chuẩn Kỹ thuật Trộn Âm (Mastering & Mixing Standards)

| Kênh âm thanh | Mức âm lượng chuẩn (Target RMS / Peak) | Tự động hạ âm khi có giọng (Audio Ducking) |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | -14 dB đến -12 dB True Peak | Kênh gốc (Sidechain Trigger) |
| **Nhạc nền (BGM)** | -24 dB đến -18 dB (khi có giọng: giảm thêm -4 dB đến -6 dB) | Tự động Ducking nhanh (Attack 20ms, Release 350ms) |
| **Hiệu ứng âm thanh (SFX)** | -16 dB đến -10 dB tùy cường độ tác động | Không ducking, căn chỉnh tần số tránh lấn giọng |
| **Tổng thể xuất bản (Master)** | **-14 LUFS (±1.0 LUFS)** theo chuẩn YouTube/Reels | Đảm bảo âm thanh to rõ trên loa điện thoại |
