# 06b — Bản Thiết kế Âm thanh & Nhạc nền (`Audio Design & Soundscape`)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh Khóa theo Định dạng (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9` (Đổi cue/sắc thái BGM tại các mốc `Sequence / Open Loop ~2–3 phút` + tách riêng cue nhạc kết `BGM-11` ở cảnh cuối · khoảng lặng `1.0–2.5 s` giữ Room Tone `-36 dB` · Master `-14.0 LUFS ±1.0`, `True Peak <= -1.0 dBFS`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh (`Profile B: Long 16:9`)

- **Bản sắc âm thanh 4 lớp (`CH-11`, `03_STYLE_GUIDE.md` §3):** Phối hợp Giọng đọc (VO), Nhạc nền (BGM), Không gian nền (Ambience / Room Tone `-36 dB` qua `SFX-25`) và Tiếng động điểm nhấn (SFX). Không đánh tráo *designed sound* thành băng ghi âm hiện trường gốc.
- **Nhịp giữ chân thính giác:** Đổi cue hoặc chuyển sắc thái BGM tại mỗi ranh giới Sequence / Open Loop (`~2–3 phút`) và **luôn giữ cue nhạc kết `BGM-11` tách biệt ở cảnh cuối cùng**.
- **Khoảng lặng chiến lược (`Format-Safe Silence vs Dead Air`):** Tuyệt đối không để `0.00 s` Dead Air (`0 dBFS`). Mọi khoảng lặng `1.0–2.5 s` sau bước ngoặt đều giữ lớp Room Tone `~ -36 dB`.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Mức âm lượng mục tiêu:** `-14 dB` đến `-12 dB` True Peak.
- **Sidechain Ducking:** Hạ BGM dưới giọng đọc trong dải `12–26 dB` (`pack.json` `bed_default_db: 6.0` hoặc mức đã kiểm định).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian | Phân đoạn (`SEQ`) | Mã & Tên bản nhạc (`BGM-nn`) | Sắc thái & Vai trò giữ chân | Mức không VO | Mức dưới VO (`below_db`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - ~2:55` | `SEQ-01`–`SEQ-02` | `BGM-..` | [Mở không gian & giữ sức căng hồ sơ] | — | — | Crossfade sang chặng mới tại `Re-Hook #1` |
| `~2:55 - ~8:20` | `SEQ-03`–`SEQ-04` | `BGM-..` | [Leo thang mâu thuẫn → cao trào `85–92%`] | — | — | Hạ sâu vào khoảng lặng trước `SEQ-05` |
| `~8:20 - ~9:00` | `SEQ-05` (`Outro`) | `BGM-11` (tách riêng) | [Dư âm kết bộ ba & `Selected Sources` / End Screen] | — | — | Fade out mượt về cuối |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Toàn bộ video | Room tone nền tĩnh | `SFX-25` | `-36 dB` | Lấp nền trong các khoảng lặng `1.0–2.5 s`, chống Dead Air |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (`SFX Cues` — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :--- |
| `0:05` | `S02` | `SFX-12` (`hit_low`) | [Trong kho SFX] | Neo mở tựa `FX-29` đồng nhất series |
| [Mốc khoảng lặng] | `S..` | Khoảng lặng `1.0–2.5 s` | Giữ `SFX-25` `-36 dB` | Ngắt VO & BGM sau bước ngoặt lớn |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create` — nếu chưa có trong kho)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | — | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target Level) | Thiết lập xử lý & Kiểm định |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 dB` đến `-12 dB` True Peak | EQ cắt trầm `< 80 Hz`, De-ess, giữ độ rõ trên loa điện thoại |
| **Nhạc nền (BGM)** | Theo `pack.json` (`12–26 dB` dưới giọng) | Đổi sắc thái mỗi `~2–3 phút` + tách riêng `BGM-11` ở cảnh cuối |
| **Môi trường (Ambience)** | `-36 dB` đến `-24 dB` | Room tone liên tục, tuân thủ trần `SFX-25` (`<= -27.0 dB`) |
| **Hiệu ứng (SFX)** | Đạt `check_stock.py` (`0` lỗi) | Không đè dải tần `1–3 kHz` của giọng đọc |
| **Tổng thể xuất bản (Master)** | **`-14.0 LUFS (±1.0 LUFS)`** | **True Peak `≤ -1.0 dBFS`** |
