# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản ngắn 9:16)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16 (1:03.10 / 63.10 s)` · Ngôn ngữ nguồn: Tiếng Anh (`Track EN`, `Chuck Miller`, `Eleven v4`, `12/12` tệp `D-212` `v1.2` = `54.00 s` thoại thô `1.03 MiB`, gồm `T07` `[chuckles]` `3.52 s`). Tuân thủ `[BAN-06]` (phi thao tác, không tiếng súng nổ/lên đạn).
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 Pass (QG-6 · 100% âm thanh có sẵn từ kho `Docs/Resources/Audio/` & `12/12` VO đã kiểm đo) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch (`Profile A: Short 9:16` · *Illustrated Curiosity* / *Natural Amused Storyteller*):**
  1. **Detective Curiosity (`B01–B05`, `0:00.0–53.30 s`):** Sử dụng **`BGM-24`** (*Light Wit & Archival Detective*) để giữ nhịp điều tra nhẹ nhàng, duyên dáng từ câu hỏi *"family resemblance?"* qua hành trình 3 quốc gia đến cú payoff `[chuckles]` tại `T07` (`S06`, `33.00–36.52 s`), rồi lùi nhẹ dưới lớp đọc bằng chứng `DIA p. 81` (`S07–S09`).
  2. **Collection & Funnel Lift (`B06`, `53.30–63.10 s`):** Crossfade mượt sang **`BGM-23`** (*Curious Historical Adventure*) khi mở collage `5` hiện vật (`S10`) và khép cầu nối sang bản dài `16:9` (`S11`), fade out gọn trong `1.6 s` cuối.
- **Kỷ luật nguồn & `[BAN-06]`:** `100%` `BGM` & `SFX` là âm thanh thiết kế sẵn (`D-100`). Tuyệt đối **không** dùng tiếng nổ, tiếng đạn, tiếng cánh quạt giả hay tiếng kéo khóa nòng; không gắn cờ chứng cứ lịch sử cho âm thanh thiết kế.
- **Khoảng lặng & Nhịp thở có chủ đích:**
  - `0.60 s` đầu `S01` (`0.00–0.60 s`): nhịp pickup `BGM-24` + `SFX-51` nhẹ để mắt bắt đối sánh `1941 vs 1962`.
  - `0.90 s` đầu `S07` (`36.80–37.70 s`): mở trang hồ sơ `DIA p. 81` kèm `SFX-28` để mắt đọc dòng `Figure 42. North Vietnamese K-50M submachinegun` trước câu `T08`.
  - `1.86 s` cuối `S11` (`61.24–63.10 s`): giữ nền `BGM-23` + `SFX-25` ổn định vùng chạm Related Video (`D-088`) rồi fade out.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cơ sở đo thật:** Sử dụng trọn vẹn **`12/12` tệp MP3 `Chuck Miller` (`Eleven v4`, `05b v1.2`)** trong `assets/audio/` (`T01_narrator_two_silhouettes.mp3` .. `T12_narrator_funnel_bridge.mp3`): tổng thoại thô **`54.00 s`** (`1.03 MiB`, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.1514`, không còn thì thầm giả; đã kiểm nghe mẫu `T06`, `T07` `[chuckles]` `3.52 s`, `T10`).
- **Ducking (`pack.json` `bed_below_db` / `D-135`, `D-138`):** Lời bình chuẩn hóa **`-14.2 LUFS`** (`VP-040_en`). Nhạc nền lùi **`-14 dB`** dưới thoại (`BGM-24`, `B01–B05`) và **`-13 dB`** (`BGM-23`, `B06`), mở nhẹ tại `0.60 s` mở màn, `0.90 s` mở trang `DIA` (`S07`) và `1.86 s` kết màn.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00.0 - 0:53.3` | `PHASE-1..3` (`B01..B05`, `S01..S09`) | **`BGM-24`** (`BGM-24_light-wit-archival-detective.mp3`, **đã có trong kho**) | Nhịp pizzicato & bassoon hóm hỉnh dẫn hành trình 3 quốc gia -> payoff `T07` `[chuckles]` & bằng chứng `DIA p. 81` | `-14 dBFS` *(dự kiến, kiểm Tầng 8)* | **`-14 dB`** | Fade in `0.25 s` từ `0.0 s`; fade out `0.6 s` tại `53.3 s` |
| `0:53.3 - 1:03.1` | `PHASE-4` (`B06`, `S10..S11`) | **`BGM-23`** (`BGM-23_curious-historical-adventure.mp3`, **đã có trong kho**) | Nâng không gian sang bức tranh rộng `5` hiện vật và lời mời xem bản dài `EP-01` | `-13 dBFS` -> fade | **`-13 dB`** | Fade in `0.4 s` nối tại `53.3 s`; fade out mượt `1.6 s` về cuối |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00.0 - 1:03.1` | Room tone nền tĩnh phòng lưu trữ | **`SFX-25`** (`SFX-25_room-tone-quiet.mp3`, `15.48 s` nối vòng `0–15/15–30/30–45/45–60/60–63.1 s`) | **`-36 dB`** *(tính cùng `sfx_gain_db: +6` = `-30 dB` < `-27 dB` lint)* | Giữ sàn âm liên tục qua mọi cú cắt & 3 điểm thở (`0` khoảng câm số) |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:00.05` · Pickup mở đầu | `S01` | **`SFX-51`** (`archival-shutter-snap`) | `SFX-51_archival-shutter-snap.mp3` (`-16 dB`) | Cú bấm màn trập lưu trữ gọn gàng ngay lúc hiện khung `1941 vs 1962` |
| `0:14.35` · Vào bản đồ xuất xứ | `S03` | **`SFX-28`** (`paper-rustle`) | `SFX-28_paper-rustle.mp3` (`-18 dB`) | Nhịp giấy mở bản đồ tuyến `USSR -> China -> Vietnam` |
| `0:20.10` · Spotlight `K-50M` | `S04` | **`SFX-51`** (`archival-shutter-snap`) | `SFX-51_archival-shutter-snap.mp3` (`-16 dB`) | Đóng dấu hiện vật `K-50M` xưởng `Z1 (1962)` |
| `0:26.10` · Nhánh ảnh hưởng Pháp | `S05` | **`SFX-04`** (`tick-card`) | `SFX-04_tick-card.mp3` (`-18 dB`) | Chạm nhẹ khi nối nhánh `MAT-49` sang `K-50M` |
| `0:36.80` · Mở trang `DIA p. 81` (`0.90 s` hold) | `S07` | **`SFX-28`** (`paper-rustle`) + `Khoảng lặng nhìn tiêu đề` | `SFX-28_paper-rustle.mp3` (`-18 dB`) + `SFX-25` | Tiếng lật tài liệu giải mật `DIA` khi giữ `0.90 s` đọc `Figure 42` |
| `0:57.20` · Nhấn phễu tập dài (`D-088`) | `S11` | **`SFX-05`** (`card-close`) | `SFX-05_card-close.mp3` (`-16 dB`) | Hợp âm chốt nhẹ khi bật tiêu đề `The Weapons of the Vietnam War Explained` |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Sử dụng trọn bộ `BGM-24`, `BGM-23`, `SFX-25`, `SFX-51`, `SFX-28`, `SFX-04`, `SFX-05` đã kiểm nhận trong kho & `VP-039_en`. | 🟢 Đủ trong kho (`0` phát sinh chi phí) |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe hiện có |
| :--- | :--- | :--- | :--- |
| Giọng đọc (`VO`) | Đích **`-14.2 LUFS`** (`±1.0 LUFS`), `True Peak <= -1.0 dBTP` | Kiểm tổng ghép `12/12` file trên `VP-040_en` & nghe loa ĐT (`HG-3`) | Đã gen & kiểm đo đủ `12/12` tệp (`54.00 s` / `1.03 MiB`, `max ZCR = 0.1514`, `[chuckles]` `T07` `3.52 s`) |
| Nhạc, môi trường và SFX | `BGM-24` (`-14 dB` dưới VO), `BGM-23` (`-13 dB`), `SFX-25` (`-36 dB`), spot SFX (`-16..-18 dB`) | Chạy `vidkit video-sound` & kiểm `voice_over_music_db >= 11 dB` tại Tầng 8 | Kế hoạch dùng 100% tệp đã audition ở `VP-039_en`; chờ đo file xuất ở Tầng 8 |
| Tổng thể xuất bản | `−14.0 LUFS (±1.0 LUFS)`, `≤ −1.0 dBTP` | Tầng 8 đo file `.mkv` xuất qua `video-sound` + `video-review` + Owner kiểm ĐT | Chờ dựng `VP-040_en` sau `🔴 HG-2` |
