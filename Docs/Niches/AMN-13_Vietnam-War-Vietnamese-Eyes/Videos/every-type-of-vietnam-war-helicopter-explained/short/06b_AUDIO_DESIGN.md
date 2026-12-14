# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản ngắn 9:16)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16` · *Historical Aviation Adventure Documentary* (`Chuck Miller`, `165 WPM` crisp delivery, `0` âm gốc chiến trường, `0` tiếng động cơ/súng giả)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `short/06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch:** Giữ nhịp mở cửa dứt khoát cho Shorts/Reels: `Chuck Miller` đọc gọn gàng trong `~36.7 s` (`101` từ `@ 165 WPM`), lồng mượt trên một bản nhạc xuyên suốt duy nhất (`BGM-23` *Curious Historical Adventure*) để tránh đổi cue nhạc gãy nhịp trong khung ngắn `56 s`.
- **Cách dùng:** Vào giọng gần như ngay ở `0:00.5` trên nền hình `H-21` (`S01`), hãm nhẹ một nhịp trước chữ *"turbine"* (`S05–S06`) bằng `SFX-48`, giữ không khí mở rộng ở chuỗi 3 hình dáng (`S08`) và fade sạch trước `56.0 s` (`S09`).
- **Nguồn:** `100%` dùng nhạc & SFX sáng tác sẵn trong `Docs/Resources/Audio/` (`BGM-23`, `SFX-04, 25, 48, 51`); tắt `100%` âm thanh gốc của `VF-01, VF-03, VF-04`.
- **Khoảng lặng:** Chừa `~1 s` nhịp nhìn ở `0:20–0:21` (`S04` khoanh hai cụm rotor), `~1 s` hẫng trước đổi thế hệ (`S05–S06`), và trọn **`5 s` im thoại ở thẻ kết `B05` (`S09`)** giúp mắt đọc gọn tựa bản dài.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** `Chuck Miller` (`Eleven v4`), mục tiêu `-15.5 LUFS` (integrated trên phần đọc, gọn gàng trên loa điện thoại), peak `≤ −1.5 dBTP`. Kiểm phát âm *Saigon, Shawnees, Huey*.
- **Ducking:** Sidechain kích từ kênh thoại (`VO`): giảm `BGM-23` thêm **`-9 dB`** tương đối (từ `-18 dBFS` xuống `-27 dBFS` khi đang đọc), attack `60 ms`, release `350 ms` cho nhịp đáp nhanh đặc trưng Shorts/Reels.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 0:56` | `PHASE-01`..`04` (`B01..B05`) | `BGM-23` (*Curious Historical Adventure*, trích đoạn `56 s` khớp cadence) | Giữ một mạch tò mò – hóm nhẹ liền mạch từ câu hook `Flying Banana` sang thẻ cầu nối bản dài | `-18 dBFS` (`S04`, `S08–S09`) | `-9 dB` (`-27 dBFS`) | Vào ngay `0:00`, nổi nhẹ `S06` (`turbine`), fade out êm từ `0:53` về `-inf` tại `0:56` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 0:56` *(Toàn bộ Short)* | Room tone nền tĩnh ổn định | `SFX-25` (`Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3`) | `-38 dBFS` *(RMS)* | Giữ nền âm sạch liên tục giữa hai nhịp nghỉ ngắn và sau khi hạ thoại ở `0:51` |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:08` (`S04` *Saigon Dec 1961*) | `S04` | `SFX-04` (*Tick Card*) | `SFX-04_tick-card.mp3` | Điểm nhịp nhẹ (`-27 dBFS`) khi thẻ mốc `Dec 1961` hiện lên |
| `0:27` (`S06->S07` *turbine*) | `S06` | `SFX-48` (*Focus Breath*) | `SFX-48_focus-breath.mp3` | Nhịp chuyển êm sang cảnh `UH-1` bay thoát bụi đỏ |
| `0:36` (`S08` *June 1964*), `0:42` (`S09`) | `S08, S09` | `SFX-51` (*Archival Shutter*) | `SFX-51_archival-shutter-snap.mp3` | Tiếng bấm cơ khẽ (`-26 dBFS`) báo cắt sang chuỗi hình dáng bản dài |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Đủ `100%` trong kho cục bộ (`check_stock.py` exit `0`). | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| **Giọng đọc (`VO`)** | `-15.5 LUFS` (vùng thoại), `≤ −1.5 dBTP` | Nghe kiểm trên loa điện thoại `9:16`, đảm bảo rõ `Saigon / Shawnees / sixty-one` | Đo thật tại Tầng 8 |
| **Nhạc & SFX** | `BGM`: `-18 dBFS` (`-27 dBFS` khi có thoại); `SFX`: `-26` đến `-27 dBFS`; `SFX-25`: `-38 dBFS` | Fade sạch trước `56.0 s` không bị cắt gắt | Đo thật tại Tầng 8 |
| **Tổng thể xuất bản (`Shorts/Reels`)** | **`−14.0 LUFS integrated (±1.0 LUFS)`**, **`≤ −1.0 dBTP`** | Tầng 8 đo `ffmpeg ebur128` và ghi vào `short/en/08_FINAL_QC.md` | `[Chờ trộn bản xuất Tầng 8]` |
