# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design · Bản ngắn 9:16 Tiếng Anh)

<!-- SCHEMA: AUDIO_DESIGN_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (`short/en`, `120 giây`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** AMN-8_Museum-Object-Stories (*Thử nghiệm ngoài phạm vi châu Á, `VD-02`*)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Căn cứ:** [Storyboard `06`](06_VISUAL_STORYBOARD.md) · [Hồ sơ giọng đọc `05b`](en/05b_VOICE_PRODUCTION.md) · [Kho BGM](../../../../../Resources/Audio/BGM/README.md) · [Kho SFX](../../../../../Resources/Audio/SFX/README.md)
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh (Soundscape Philosophy)

- **Bản sắc âm thanh (`HG-1` Module 5):** Không gian phòng trưng bày tối giản, điềm tĩnh, tách khỏi màu sắc nhạc cụ cung đình/thiền Á Đông của các video trước (`BGM-06`, `SFX-08`): sử dụng nền dây trầm/piano bảo tàng nhẹ nhàng (`BGM-02`), chuyển sang hợp âm treo dang dở ở hồi chiêm nghiệm & kết thúc (`BGM-12`).
- **Quy chuẩn Khoảng lặng (Strategic Silence vs. Dead Air):**
  - Không bao giờ để khoảng trống kỹ thuật `0 dBFS` (*Dead Air*).
  - Tại **Khoảng lặng 1 (`S04`, `0:20–0:21`, `~0.8–1.0s`)** và **Khoảng lặng 2 (`S16`, `1:45–1:47`, `~1.5–2.0s`)**, tắt hoàn toàn VO và hạ/tạm ngưng BGM theo cấu trúc từng pha, giữ lớp nền `SFX-25` (`SFX-25_room-tone-quiet.mp3`) ở mức **`-36 dBFS`**.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng đọc:** `Nichalia Schwartz` (Eleven v4, tiếng Anh, chuẩn `~136 WPM`, `244 từ` trong [05b_VOICE_PRODUCTION.md](en/05b_VOICE_PRODUCTION.md), tổng hợp giọng thực tế chỉ chạy sau `HG-2`).
- **Mức âm lượng:** Chuẩn hóa về **`-14 LUFS`**, True Peak $\le -1.0\text{ dBFS}$ (`CH-8`).
- **Sidechain ducking:** Khi có VO, tự động hạ nhạc nền xuống mức `-6 dB` dưới giọng đọc (`bed_default_db: 6.0` theo `pack.json`, `AMN-13` & `D-156`).

### Lớp 2: Nhạc nền (BGM Track Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Đoạn thời gian | Đoạn kịch bản | Tên bản nhạc (BGM Track) | Tính chất âm nhạc & Năng lượng | Âm lượng khi không có VO | Âm lượng khi có VO | Chuyển nhạc (Transition) |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| 0:00 – 1:29 | `PH-1`..`PH-4` (`S01`–`S13`) | **`BGM-02`** (`BGM-02_piano-cello-history-take1_75s.mp3`) | Piano nhẹ & solo cello trầm ấm kiểu tài liệu bảo tàng, không trống, nối vòng mượt | `-6 dB` | `-6 dB` dưới VO | Fade-in `0.8s`; chuyển chéo êm sang `BGM-12` sau `SC-7` |
| 1:29 – 1:57 | `PH-4`–`PH-5` (`S14`–`S17`) | **`BGM-12`** (`BGM-12_unresolved-afterimage.mp3`) | Hợp âm treo trầm lắng, dư ba không khép tròn, giữ nguyên nhịp chiêm nghiệm của câu Insight và câu hỏi mở | `-6 dB` | `-6 dB` dưới VO | Crossfade `1.5s` từ `BGM-02` vào `SC-8`; hạ nhẹ cuối `SC-9` |
| 1:57 – 2:00 | `PH-5` (`S18` Thẻ kết) | **`BGM-12`** *(cue kết nối mượt sang thẻ cuối, không SFX per `D-156`)* | Tiếp âm vang nhẹ của hợp âm treo dưới thẻ `end-card` và fade-out êm `1.2s` ở cuối video | `-6 dB → 0` | — | Fade-out `1.2s` tại `tail = 3.0s`; **không chèn SFX kết (`D-156`)** |

### Lớp 3: Âm thanh Môi trường & Không gian (Ambience / Room Tone)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Đoạn thời gian | Loại không gian âm thanh | Tệp âm thanh nguồn (trong kho) | Mức âm lượng | Ghi chú & Tác dụng |
| :---: | :--- | :--- | :---: | :--- |
| 0:00 – 2:00 | Nền phòng trưng bày yên tĩnh (Room tone) | **`SFX-25`** (`SFX-25_room-tone-quiet.mp3`, loop) | `-36 dBFS` | Chạy nền liên tục suốt `120s`, giữ không khí sống động trong `S04` (`Khoảng lặng 1`) và `S16` (`Khoảng lặng 2`), chống Dead Air |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Tiết chế)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm | Khớp Shot | Tên hiệu ứng âm thanh | Tệp nguồn (trong kho) | Mức chuẩn kho | Tác dụng tâm lý |
| :---: | :---: | :--- | :--- | :---: | :--- |
| 0:11.0 | `S03` | Chạm thẻ định danh & thước đo `scale-bracket` | **`SFX-04`** (`SFX-04_tick-card.mp3`) | `-22 dB` | Gõ nhẹ gọn khi thước tỷ lệ `19.1 CM` xuất hiện |
| 0:20.0 | `S04` | Chuyển lật mặt từ `VA-01` sang `VA-01b` | **`SFX-01`** (`SFX-01_whoosh-soft.mp3`) | `-19 dB` | Luồng không khí rất êm khi con dao lật sang mặt lưng |
| 0:28.0 | `S06` | Hơi thở tiêu điểm trước khi làm dịu nền rọi quai da (`spotlight`) | **`SFX-48`** (`SFX-48_focus-breath.mp3`) | `-30 dB` | Đưa mắt tập trung vào quai dây da mà không gây giật mình (`CH-11`, thay `SFX-02`) |
| 0:44.0 | `S08` | Chuyển khung sang hiện vật đối chứng `1916.719` | **`SFX-01`** (`SFX-01_whoosh-soft.mp3`) | `-19 dB` | Báo hiệu chuyển sang mẫu vật thứ hai trong bảo tàng |
| 0:59.0 | `S10` | Mở tấm bản đồ địa lý `map-journey` Đông Nam Alaska | **`SFX-04`** (`SFX-04_tick-card.mp3`) | `-22 dB` | Tiếng lật thẻ gọn khi mở khung bản đồ |
| 1:20.0 | `S13` | Xuất hiện trục thời gian `? → 1916` (`timeline`) | **`SFX-04`** (`SFX-04_tick-card.mp3`) | `-22 dB` | Nhấn nhẹ ranh giới tư liệu trước năm 1916 |
| 1:29.0 | `S14` | Hơi thở tiêu điểm rọi sáng mặt gấu ở cao trào (`spotlight`) | **`SFX-48`** (`SFX-48_focus-breath.mp3`) | `-30 dB` | Mở tia sáng Climax tĩnh tâm trên nền tối 68% |
| 1:57.0 | `S18` | Thẻ hồ sơ bảo tàng hai lớp `end-card` | *(Không gắn SFX per `D-156`)* | — | Thẻ kết đóng khung sạch sẽ chỉ với `BGM-12` fade-out và room tone `SFX-25` |

---

## 3. Bảng Cue Âm thanh theo Từng Shot (`S01`–`S18`)

| Shot | Mốc | VO (`05b`) | BGM | Ambience | SFX / Foley |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **`S01`** | `0:00 – 0:04` | `B01` (phần 1) | `BGM-02` fade-in `-6 dB` dưới VO | `SFX-25` `-36 dB` | — |
| **`S02`** | `0:04 – 0:09` | `B01` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S03`** | `0:09 – 0:20` | `B02` | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (`19.1 CM` thước đo) |
| **`S04`** | `0:20 – 0:21` | — *(Khoảng lặng 1)* | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-01` (lật mặt sau `VA-01b`) |
| **`S05`** | `0:21 – 0:28` | `B03` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S06`** | `0:28 – 0:34` | `B03` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-48` (làm dịu nền rọi quai da) |
| **`S07`** | `0:34 – 0:44` | `B04` | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S08`** | `0:44 – 0:53` | `B05` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-01` (chuyển sang `1916.719`) |
| **`S09`** | `0:53 – 0:59` | `B05` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S10`** | `0:59 – 1:05` | `B05` (phần 3) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (mở bản đồ `map-journey`) |
| **`S11`** | `1:05 – 1:11` | `B06` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S12`** | `1:11 – 1:18` | `B06` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S13`** | `1:18 – 1:29` | `B07` | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (mở trục `? → 1916` `timeline`) |
| **`S14`** | `1:29 – 1:39` | `B08` (phần 1) | Crossfade sang `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | `SFX-48` (rọi sáng Climax `spotlight`) |
| **`S15`** | `1:39 – 1:45.5` | `B08` (phần 2) | `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S16`** | `1:45.5 – 1:47` | — *(Khoảng lặng 2)* | `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S17`** | `1:47 – 1:57` | `B09` | `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S18`** | `1:57 – 2:00` | — *(Thẻ hồ sơ `end-card`)* | `BGM-12` fade-out `1.2s` | `SFX-25` fade-out cùng cuối clip | *(Không SFX per `D-156`)* |

### 3b. Âm thanh Cần Tạo Mới
- **Không có (`0` tệp cần tạo mới):** Toàn bộ `BGM-02`, `BGM-12`, `SFX-01`, `SFX-04`, `SFX-25`, `SFX-48` đều đã có sẵn trong kho dự án `Docs/Resources/Audio/` (`SFX-05` & `SFX-07` đã bỏ trên thẻ kết cuối theo `D-156`).

---

## 4. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target RMS / Peak) | Thiết lập xử lý âm thanh |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 LUFS` (hai lượt `loudnorm`), True Peak $\le -1.0\text{ dBFS}$ | Cắt tần thấp (`< 80 Hz`), giữ sạch sibilance, `c2pa = 0` (`CH-8`, `CH-9`) |
| **Nhạc nền (BGM)** | **`-6 dB`** dưới giọng đọc (`bed_default_db: 6.0`, theo `AMN-13` & `D-156`) | Fade-in `0.8s`, crossfade `1.5s`, fade-out `1.2s` cuối `SC-9` |
| **Môi trường (Ambience)** | `-36 dBFS` liên tục (`SFX-25`) | Giữ sóng nền tự nhiên ở `S04` và `S16`, tránh Dead Air |
| **Hiệu ứng (SFX)** | Áp mức chuẩn kho (`-30 dB` đến `-16 dB`) + kiểm True Peak tổng | Cắt trùng dải trung giọng nói (`1–3 kHz`) nếu cần, đảm bảo đỉnh thật cuối không vượt `-1.0 dBTP` |
| **Tổng thể xuất bản (Master)** | **`-14 LUFS (±1.0 LUFS)`** | True Peak $\le -1.0\text{ dBFS}$ (chuẩn YouTube Shorts & Facebook Reels) |
