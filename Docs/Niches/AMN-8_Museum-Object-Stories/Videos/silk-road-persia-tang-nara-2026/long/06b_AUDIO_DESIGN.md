# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh Khóa theo Định dạng (`ACTIVE_AUDIO_PROFILE`):** [`Profile A: Short 9:16 (Sonic Hook 0–2s mở màn · tối đa 1 khoảng lặng 0.8–1.5s ở cú lật cuối · cấm khoảng lặng giữa bài >=1.0s)` / `Profile B: Long 16:9 (Đổi cue/màu nhạc BGM mỗi ~2–3 phút theo Sequence/Open Loop + tách riêng cue nhạc kết ở cảnh cuối · khoảng lặng 1.0–2.5s giữ Room Tone -36 dB)`]
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh & Nhịp Giữ chân (`Format Sonic Architecture`)

- **Bản sắc âm thanh 4 lớp (Sonic Identity):** Phối hợp Giọng đọc (VO), Nhạc nền (BGM), Không gian nền (Ambience / Room Tone `-36 dB`) và Tiếng động điểm nhấn (SFX) theo chuẩn `03_STYLE_GUIDE.md` của ngách.
- **Đòn bẩy Âm thanh Giữ chân theo Định dạng:**
  - *Với Short `9:16`:* Bắt buộc có **Sonic Entry Hook trong `0–2 s` đầu** (tiếng động vật lý sắc nét hoặc âm nền vào ngay cùng hình mở màn) để chặn phản xạ vuốt qua.
  - *Với Long `16:9`:* Bắt buộc **đổi cue hoặc chuyển sắc thái BGM tại mỗi ranh giới Sequence / Open Loop (`~2–3 phút`)** để tái kích hoạt sự chú ý thính giác, đồng thời tách riêng một cue nhạc kết (`Outro BGM`) ở cảnh cuối cùng.
- **Quy chuẩn Khoảng lặng theo Định dạng (`Format-Safe Silence vs Dead Air`):**
  - Tuyệt đối tránh "Dead Air" (`0 dBFS` mất sạch âm nền). Khi ngắt VO và BGM, luôn giữ lớp **Ambience / Room Tone ở mức `~ -36 dB`** (trừ khi Blueprint ghi rõ chủ ý im lặng tuyệt đối).
  - *Trần khoảng lặng:* Short `9:16` chỉ đặt tối đa `1` khoảng lặng (`0.8–1.5 s`) ở cú lật cuối; Long `16:9` đặt các khoảng lặng (`1.0–2.5 s`) sau các bước ngoặt lớn theo Blueprint Module 5.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Mức âm lượng mục tiêu:** `-14 dB` đến `-12 dB` True Peak.
- **Sidechain Ducking:** Tự động hạ BGM dưới giọng đọc theo biên độ chuẩn của ngách (`03_STYLE_GUIDE.md` / `pack.json`).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn & Điểm Re-hook (`Sequence / Beat`) | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Sắc thái & Vai trò giữ chân | Mức âm khi không VO | Mức âm dưới VO (`below_db`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| [0:00 - ...] | `SEQ-01` (`B01..`) | `BGM-..` | [Mở không gian & giữ sức căng ban đầu] | [-18 dB] | [-24 dB] | [Crossfade / Reset màu nhạc sang SEQ-02] |
| [... - ...] | `SEQ-02` (`B0..`) | `BGM-..` | [Đổi nhịp/màu nhạc tại điểm Open Loop] | [-16 dB] | [-22 dB] | [Hạ sâu trước khoảng lặng / cao trào] |
| [Cảnh cuối] | `Outro / End Card` | `BGM-..` (Cue kết tách riêng) | [Dư âm kết thúc & bàn giao CTA] | [-18 dB] | [-24 dB] | [Fade out mượt về cuối] |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Toàn bộ video | Room tone nền tĩnh | `[Tệp room tone / ambience có sẵn]` | `-36 dB` | Lấp nền trong các khoảng lặng, chống Dead Air |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :--- |
| `0:00 - 0:02` | `S01` | `SFX-..` | `[Tệp có sẵn trong kho]` | **Sonic Entry Hook (`0–2 s`)** đánh thức tai người nghe |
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
| **Nhạc nền (BGM)** | Hạ dưới giọng đọc theo chuẩn `pack.json` của ngách | Sidechain Ducking mượt; đổi cue mỗi `~2–3 phút` (Long) + tách cue kết |
| **Môi trường (Ambience)** | `-36 dB` đến `-30 dB` | Giữ nền liên tục trong các khoảng lặng; tuân thủ trần `SFX/Ambience` |
| **Hiệu ứng (SFX)** | `-18 dB` đến `-10 dB` tùy loại | Không đè dải tần `1–3 kHz` của giọng đọc; `check_stock.py` đạt `0` lỗi |
| **Tổng thể xuất bản (Master)** | **`-14 LUFS (±1.0 LUFS)`** | **True Peak `≤ -1.0 dBFS`** (chuẩn phát sóng YouTube / Shorts / Reels) |
