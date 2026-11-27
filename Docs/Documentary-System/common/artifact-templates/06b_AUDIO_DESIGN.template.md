# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`]. Thực hiện đúng ý đồ nghe đã duyệt.
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh & Nhịp Giữ chân (`Format Sonic Architecture`)

- **Bản sắc âm thanh:** Chọn giọng, nhạc, môi trường và tiếng động theo Blueprint và `03_STYLE_GUIDE.md`. Đánh dấu `N/A` cho lớp không dùng. Ghi rõ âm tư liệu có xác nhận và âm minh họa hay tổng hợp.
- **Đòn bẩy Âm thanh Giữ chân theo Định dạng:**
  - *Cửa mở và đổi cue:* Theo ý đồ đã duyệt. Ghi lớp âm thanh chủ ý không dùng.
  - *Độ rõ lời:* Nêu cách cân giọng, nhạc và môi trường cho từng chặng.
- **Quy chuẩn Khoảng lặng theo Định dạng (`Format-Safe Silence vs Dead Air`):**
  - Kiểm tra khoảng lặng ngoài ý đồ và ghi cách thực hiện nền phòng hoặc im lặng chủ ý theo Blueprint.
  - *Khoảng lặng:* Ghi cue, mục đích và cách thực hiện, hoặc ghi không có khoảng lặng chiến lược.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Mức âm lượng mục tiêu:** `-14 dB` đến `-12 dB` True Peak.
- **Sidechain Ducking:** Tự động hạ BGM dưới giọng đọc theo biên độ chuẩn của ngách (`03_STYLE_GUIDE.md` / `pack.json`).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Sắc thái & Vai trò giữ chân | Mức âm khi không VO | Mức âm dưới VO (`below_db`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| [0:00 - ...] | `SEQ-01` (`B01..`) | `BGM-..` | [Mở không gian & giữ sức căng ban đầu] | [-18 dB] | [-24 dB] | [Crossfade / Reset màu nhạc sang SEQ-02] |
| [... - ...] | `SEQ-02` (`B0..`) | `BGM-..` | [Đổi nhịp/màu nhạc nếu phục vụ chặng] | [-16 dB] | [-22 dB] | [Hạ sâu trước khoảng lặng / cao trào] |
| [Cảnh cuối] | `Outro / End Card` | [Cue kết nếu có] | [Dư âm kết thúc & bàn giao CTA] | [-18 dB] | [-24 dB] | [Fade out mượt về cuối] |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Toàn bộ video | Room tone nền tĩnh | `[Tệp room tone / ambience có sẵn]` | `-36 dB` | Lấp nền trong các khoảng lặng, chống Dead Air |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :--- |
| [Khung theo Blueprint] | [Cảnh] | [Mã nếu dùng] | [Tệp, xuất xứ, hoặc spec] | [Chức năng trong trải nghiệm nghe] |
| [Mốc twist / khoảng lặng] | `S..` | `Khoảng lặng chiến lược` | `Giữ Room Tone -36 dB` | Ngắt VO & BGM tạo độ rơi nhận thức theo Silence Map |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create` — nếu chưa có trong kho)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | — | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target Level) | Thiết lập xử lý & Kiểm định |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 dB` đến `-12 dB` True Peak | EQ cắt trầm `< 80 Hz`, De-ess, nén nhẹ giữ độ rõ trên loa điện thoại |
| **Nhạc nền (BGM)** | Mức tương đối theo `pack.json` | Lịch cue và nhạc kết theo Blueprint |
| **Môi trường (Ambience)** | Mức hoặc khoảng lặng đã duyệt | Ghi nguồn và mục đích của lớp âm |
| **Hiệu ứng (SFX)** | `-18 dB` đến `-10 dB` tùy loại | Không đè dải tần `1–3 kHz` của giọng đọc; `check_stock.py` đạt `0` lỗi |
| **Tổng thể xuất bản (Master)** | **`-14 LUFS (±1.0 LUFS)`** | **True Peak `≤ -1.0 dBFS`** (chuẩn phát sóng YouTube / Shorts / Reels) |
