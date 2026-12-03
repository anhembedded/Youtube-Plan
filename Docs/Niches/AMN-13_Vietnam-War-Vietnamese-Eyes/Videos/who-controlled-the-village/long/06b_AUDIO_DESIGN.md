# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh Khóa theo Định dạng (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9 (Đổi cue/màu nhạc BGM mỗi ~2–3 phút theo Sequence/Open Loop + tách riêng cue nhạc kết ở cảnh cuối · khoảng lặng 1.0–2.5s giữ Room Tone -36 dB)`
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-27 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->
- **Căn cứ:** [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md) · [05b_VOICE_PRODUCTION.md](en/05b_VOICE_PRODUCTION.md) · [`03_STYLE_GUIDE.md` §3](../../../rules/03_STYLE_GUIDE.md#3-hướng-triển-khai-âm-thanh-theo-định-dạng-audio-direction-v3)

---

## 1. Định hướng Không gian Âm thanh & Nhịp Giữ chân (`Format Sonic Architecture`)

- **Bản sắc âm thanh 4 lớp (`Sonic Identity`):**
  1. **VO:** Bản `Pass F+` hoàn thiện (`1,171` từ, `91` câu) từ [05b_VOICE_PRODUCTION.md](en/05b_VOICE_PRODUCTION.md), chuẩn giọng *Restrained, Grounded & Dignified*; đã kiểm chuẩn *actual audio dry-run* cục bộ (`515.80 s` đọc thuần / `9:03.1` tổng cộng) bên cạnh mốc đo thực tế *Chuck Miller* `144.0 WPM` (`8:35.2` tổng cộng) và bảng chia shot `@140 WPM` (`9:33.5`).
  2. **BGM (Đổi màu theo ranh giới Open Loop `~2–3 phút` + Tách riêng cue kết):**
     - `0:04.5 – 2:57.2` (`SEQ-01 & SEQ-02`, ngắt tại Khoảng lặng 1 `0:31.5–0:33.0`): **`BGM-22`** (`BGM-22_solemn-cinema-strings.mp3`) mở sắc thái điện ảnh trầm lạnh cho câu chuyện Long An ban ngày vs. đêm không cứu viện.
     - `2:59.0 – 5:54.5` (`SEQ-03`): Đổi sang **`BGM-19`** (`BGM-19_solemn-rural-tension_take2.mp3`, `-24 dB`) tại ranh giới Open Loop 1 để tạo màu sắc điều tra – giải mã hồ sơ ngân sách và đứt gãy chỉ huy sau đảo chính.
     - `5:54.5 – 6:29.5` (`B11` · `1,250` gia đình Long An): Chuyển sang **`BGM-21b`** (`BGM-21b_reflective-return-end.mp3`, solo cello & piano thưa `-24 dB`) cho chiều sâu nhân văn trước Khoảng lặng 3.
     - `6:31.5 – 8:48.5` (`B12–B14` · Phép thử `1964` & Bến Tượng): Quay lại **`BGM-22`** (`-22 dB`) tạo cao trào `92` ngày đêm rồi hạ dần trước Khoảng lặng 4 (`8:48.5–8:50.5`).
     - `8:50.5 – 9:33.5` (`SEQ-05` · `B15–B16`): Tách riêng cue kết **`BGM-11`** (`BGM-11_reflective-end.mp3`) dưới câu kết phân biệt kiểm soát vs. ủng hộ + `10 s` `Selected Sources` + `10 s` End Screen.
  3. **Ambience & Room Tone:** `SFX-25` (`SFX-25_room-tone-quiet.mp3`, `-36 dBFS` đạt chuẩn `pack.json`) duy trì xuyên suốt 4 khoảng lặng (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`, `0.00 s` Dead Air).
  4. **SFX Điểm nhấn tiết chế:** `SFX-12` (`hit_low`, `-22 dB` ở tựa `S02`), `SFX-27` (`teleprinter`, `-28 dB` ngắn ở Điện `1122` `S10`), `SFX-28` (`paper_rustle`, `-26 dB` ở `S20` `VA-35` & `S26` `VA-25g`), `SFX-30` (`key_tap`, `-24 dB` ở `S30` mốc `1 NOV 1963`), và `SFX-14` (`plane_pass`, `-28 dB` ở `S47` trực thăng/không kích `1964`, công khai là âm thanh thiết kế trên tư liệu câm). **Cấm tuyệt đối** thêm tiếng súng giả hay tiếng bom nổ rền.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Mức âm lượng mục tiêu:** `-14.0 dB` đến `-12.0 dB` True Peak (Integrated Master `-14.0 LUFS ±1.0`).
- **Sidechain Ducking:** `bed_default_db: 6.0` (giữ BGM `12–26 dB` dưới giọng đọc theo `03_STYLE_GUIDE.md`).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian (`@140 WPM`) | Phân đoạn & Điểm Re-hook | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Sắc thái & Vai trò giữ chân | Mức âm không VO | Mức âm dưới VO (`below_db`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:04.5 – 2:57.2` | `SEQ-01` & `SEQ-02` (`S02–S23`, ngắt ở `S07`) | `BGM-22` (`BGM-22_solemn-cinema-strings.mp3`) | Nhạc dây điện ảnh trầm lạnh, giữ căng thẳng ban đêm Long An | `-18 dB` | `-22 dB` đến `-24 dB` | Ngắt sạch tại `S07` (`1.5s`) & trước Khoảng lặng 2 (`S24`) |
| `2:59.0 – 5:54.5` | `SEQ-03` (`S25–S41`, Re-hook 1 → Re-hook 2) | `BGM-19` (`BGM-19_solemn-rural-tension_take2.mp3`) | Trầm thoáng, bass drone & sáo thưa giữ nhịp giải mã hồ sơ & đảo chính | `-18 dB` | `-24 dB` đến `-26 dB` | Đổi màu nhạc tại `S25`, rút mượt 2s cuối `S41` sang khảo sát hộ dân |
| `5:54.5 – 6:29.5` | `SEQ-04` đầu (`B11`: `S42–S44`) | `BGM-21b` (`BGM-21b_reflective-return-end.mp3`) | Solo cello ấm & piano thưa lắng đọng khi nói về `1.250` hộ dân | `-18 dB` | `-24 dB` | Ngắt hoàn toàn trước Khoảng lặng 3 (`S45`) |
| `6:31.5 – 8:48.5` | `SEQ-04` cao trào (`B12–B14`: `S46–S57`) | `BGM-22` (`BGM-22_solemn-cinema-strings.mp3`) | Dâng lực trở lại qua *Ấp Tân Sinh* & `92` ngày đêm Bến Tượng tới `"case not proved"` | `-18 dB` | `-22 dB` đến `-28 dB` | Rút hết cuối `S57` nhường trọn Khoảng lặng 4 (`S58`) |
| `8:50.5 – 9:33.5` | `SEQ-05` (`B15–B16`: `S59–S62`) | `BGM-11` (`BGM-11_reflective-end.mp3`, cue kết tách riêng) | Hồi tưởng, hợp âm mở không giải về âm chủ — dư âm bộ ba & End Screen | `-18 dB` | `-24 dB` (`-18 dB` ở `S61–S62`) | Fade out mượt 2,5s cuối ở `9:33.5` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Toàn bộ `0:00.0 – 9:33.5` | Room tone nền tĩnh | `SFX-25` (`SFX-25_room-tone-quiet.mp3`) | `-36 dB` | Lấp nền liên tục trong 4 khoảng lặng (`S07, S24, S45, S58`) và dưới mọi cảnh tĩnh/phim câm (`0.00 s` Dead Air) |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (`SFX Cues` — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm (`@140 WPM`) | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mức âm | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :---: | :--- |
| `0:04.5` | `S02` | `SFX-12` (`hit_low`) | `SFX-12_hit-low.mp3` | `-22 dB` | Nhấn điểm vào cụm tựa chính `editorial-title` |
| `0:31.5 – 0:33.0` | `S07` | Khoảng lặng 1 (`1.5 s`) | Giữ `SFX-25` Room Tone | `-36 dB` | Dư âm câu hỏi trung tâm *"But who controlled those communities after dark?"* |
| `0:50.5` | `S10` | `SFX-27` (`teleprinter`) | `SFX-27_teleprinter.mp3` | `-28 dB` | Chấm nhẹ 1,5s mở bức điện mật `1122` (`FRUS IV/352`, không đè chữ) |
| `2:23.0` | `S20` | `SFX-28` (`paper_rustle`) | `SFX-28_paper-rustle.mp3` | `-26 dB` | Lật mở trang biểu đồ tháng `5/1963` (`VA-35`) |
| `2:57.2 – 2:59.0` | `S24` | Khoảng lặng 2 (`1.8 s`) | Giữ `SFX-25` Room Tone | `-36 dB` | Ngắt VO/BGM trước chuyển cảnh sang `SEQ-03` |
| `3:07.5` | `S26` | `SFX-28` (`paper_rustle`) | `SFX-28_paper-rustle.mp3` | `-26 dB` | Lật sang bảng thống kê công vụ `1/1963` |
| `3:44.5` | `S30` | `SFX-30` (`key_tap`) | `SFX-30_key-tap.mp3` | `-24 dB` | Một tiếng gõ nhẹ khi hiện thẻ mốc `1 NOVEMBER 1963 · COUP IN SAIGON` |
| `6:29.5 – 6:31.5` | `S45` | Khoảng lặng 3 (`2.0 s`) | Giữ `SFX-25` Room Tone | `-36 dB` | Ngắt VO/BGM sau câu `The other twenty-five percent gave no answer` |
| `6:43.0` | `S47` | `SFX-14` (`plane_pass`) | `SFX-14_plane-pass.mp3` | `-28 dB` | Tiếng phi cơ bay xa thoảng qua dưới cảnh không quân Vĩnh Long `1964` (âm thanh thiết kế, công khai trong Research Notes) |
| `8:48.5 – 8:50.5` | `S58` | Khoảng lặng 4 (`2.0 s`) | Giữ `SFX-25` Room Tone | `-36 dB` | Khoảng lắng 2 giây trên ba chữ `"case not proved"` trước nhạc kết `BGM-11` |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `Không có — 100% dùng kho có sẵn` | — | — | Toàn bộ `BGM-11, 19, 21b, 22` và `SFX-12, 14, 25, 27, 28, 30` đều có tệp vật lý trong `Docs/Resources/Audio/` | 🟢 Đủ 100% trong kho |

---

## 3. Phân bổ Cue Âm thanh qua `62` Shot

| Nhóm Shot | Beat | Khung thời gian (`@140 WPM`) | VO | BGM | Ambience | SFX |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `S01` | `B01` | `0:00.0 - 0:04.5` | Câu 1 `B01` (vào) | — | `SFX-25` `-36 dB` | — |
| `S02` | `B01` | `0:04.5 - 0:11.5` | Câu 1 (hết) `B01` | `BGM-22` vào `-24 dB` | `SFX-25` `-36 dB` | `SFX-12` `-22 dB` ở `editorial-title` |
| `S03–S06` | `B01–B02` | `0:11.5 - 0:31.5` | Câu 2 `B01` & `B02` | `BGM-22` `-22 dB` (rút hết cuối `S06`) | `SFX-25` `-36 dB` | — |
| `S07` | `B02` | `0:31.5 - 0:33.0` | — *(Dừng VO)* | — *(Dừng nhạc)* | `SFX-25` `-36 dB` | Khoảng lặng 1 (`1.5 s`) |
| `S08–S09` | `B03` | `0:33.0 - 0:50.5` | Câu 1–4 `B03` | `BGM-22` vào lại `-22 dB` | `SFX-25` `-36 dB` | — |
| `S10` | `B03` | `0:50.5 - 1:00.0` | Câu 5–6 `B03` | `BGM-22` `-24 dB` | `SFX-25` `-36 dB` | `SFX-27` `-28 dB` (ngắn) |
| `S11–S19` | `B03–B05` | `1:00.0 - 2:23.0` | Câu 7 `B03`, `B04`, `B05` | `BGM-22` `-22 dB` đến `-24 dB` | `SFX-25` `-36 dB` | — |
| `S20` | `B06` | `2:23.0 - 2:31.0` | Câu 1–2 `B06` | `BGM-22` `-22 dB` | `SFX-25` `-36 dB` | `SFX-28` `-26 dB` |
| `S21–S23` | `B06` | `2:31.0 - 2:57.2` | Câu 3–5 `B06` | `BGM-22` rút hết cuối `S23` | `SFX-25` `-36 dB` | — |
| `S24` | `B06` | `2:57.2 - 2:59.0` | — *(Dừng VO)* | — *(Dừng nhạc)* | `SFX-25` `-36 dB` | Khoảng lặng 2 (`1.8 s`) |
| `S25` | `B07` | `2:59.0 - 3:07.5` | Câu 1–2 `B07` | `BGM-19` take 2 vào `-24 dB` | `SFX-25` `-36 dB` | — |
| `S26` | `B07` | `3:07.5 - 3:17.0` | Câu 3–5 `B07` | `BGM-19` `-24 dB` | `SFX-25` `-36 dB` | `SFX-28` `-26 dB` |
| `S27–S29` | `B07` | `3:17.0 - 3:44.5` | Câu 6–8 `B07` | `BGM-19` `-24 dB` | `SFX-25` `-36 dB` | — |
| `S30` | `B08` | `3:44.5 - 3:55.0` | Câu 1–2 `B08` | `BGM-19` `-24 dB` | `SFX-25` `-36 dB` | `SFX-30` `-24 dB` |
| `S31–S41` | `B08–B10` | `3:55.0 - 5:54.5` | Câu 3–8 `B08`, `B09`, `B10` | `BGM-19` `-24 dB` (rút cuối `S41`) | `SFX-25` `-36 dB` | — |
| `S42–S44` | `B11` | `5:54.5 - 6:29.5` | Câu 1–6 `B11` | `BGM-21b` `-24 dB` (tắt cuối `S44`) | `SFX-25` `-36 dB` | — |
| `S45` | `B11` | `6:29.5 - 6:31.5` | — *(Dừng VO)* | — *(Dừng nhạc)* | `SFX-25` `-36 dB` | Khoảng lặng 3 (`2.0 s`) |
| `S46` | `B12` | `6:31.5 - 6:43.0` | Câu 1–3 `B12` | `BGM-22` vào lại `-22 dB` | `SFX-25` `-36 dB` | — |
| `S47` | `B12` | `6:43.0 - 6:56.0` | Câu 4–5 `B12` | `BGM-22` `-22 dB` | `SFX-25` `-36 dB` | `SFX-14` `-28 dB` (xa, thiết kế) |
| `S48–S57` | `B12–B14` | `6:56.0 - 8:48.5` | Câu 6–7 `B12`, `B13`, `B14` | `BGM-22` `-22` → rút tắt cuối `S57` | `SFX-25` `-36 dB` | — |
| `S58` | `B14` | `8:48.5 - 8:50.5` | — *(Dừng VO)* | — *(Dừng nhạc)* | `SFX-25` `-36 dB` | Khoảng lặng 4 (`2.0 s`) |
| `S59–S60` | `B15` | `8:50.5 - 9:13.5` | Câu 1–4 `B15` | `BGM-11` vào êm `-24 dB` | `SFX-25` `-36 dB` | — |
| `S61–S62` | `B16` | `9:13.5 - 9:33.5` | — *(Không VO)* | `BGM-11` `-18 dB` (fade tắt `9:33.5`) | `SFX-25` `-36 dB` | — |

---

## 4. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target Level) | Thiết lập xử lý & Kiểm định |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 dB` đến `-12 dB` True Peak | EQ cắt trầm `< 80 Hz`, De-ess, nén nhẹ giữ rõ trên loa điện thoại |
| **Nhạc nền (BGM)** | Dưới giọng đọc `12–26 dB` (`pack.json` `bed_default_db: 6.0`) | Đổi cue theo ranh giới Open Loop + tách riêng `BGM-11` ở `SEQ-05` |
| **Môi trường (Ambience)** | `-36 dB` (`SFX-25`, tuân thủ trần `-27.0 dB` trong `pack.json`) | Không có Dead Air ở 4 khoảng lặng |
| **Hiệu ứng (SFX)** | `-22 dB` đến `-28 dB` | `check_stock.py` đạt `0` lỗi; không lạm dụng tiếng chiến đấu |
| **Tổng thể xuất bản (Master)** | **`-14.0 LUFS (±1.0 LUFS)`** | **True Peak `≤ -1.0 dBFS`** (`pack.json` đích `-14.2 LUFS / -2.0 dBTP`) |
