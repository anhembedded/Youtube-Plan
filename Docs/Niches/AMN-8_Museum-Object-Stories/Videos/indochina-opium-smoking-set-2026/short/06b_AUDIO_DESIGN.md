# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design · Bản ngắn 9:16 Tiếng Việt)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Định dạng:** Bản ngắn 9:16 (`short/vi`, `120 giây` = `2:00`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh Khóa theo Định dạng (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16 (Sonic Hook 0–2 s mở màn · tối đa 1 khoảng lặng 0.8–1.5 s ở cú lật cuối · cấm khoảng lặng giữa bài >= 1.0 s)`
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Căn cứ:** [Storyboard `06`](06_VISUAL_STORYBOARD.md) · [Hồ sơ giọng đọc `05b`](vi/05b_VOICE_PRODUCTION.md) · [Quy chuẩn thị giác & âm thanh `03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) · [Kho BGM](../../../../../Resources/Audio/BGM/README.md) · [Kho SFX](../../../../../Resources/Audio/SFX/README.md)
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh & Nhịp Giữ chân (`Format Sonic Architecture`)

- **Bản sắc âm thanh 4 lớp (Sonic Identity — tách biệt khỏi 2 tập trước theo `[RULE-06-NOVELTY]`):**
  - Bỏ chuông đồng thiền (`SFX-08`) và tiếng va kim loại; mở đầu bằng **tiếng gõ sứ thật (`SFX-06`) ở `0–2 s`** ngay trên khung macro chén sứ trắng, dẫn vào **3 chặng BGM chuyển màu lạnh dần**: piano/cello bảo tàng (`BGM-02`) → lớp dây căng trầm khi bẻ góc Luật `1916` (`BGM-09`) → hợp âm treo không giải quyết ở cú chốt *"cỗ máy thu ngân"* và thẻ hồ sơ kết (`BGM-12`).
- **Đòn bẩy Âm thanh Giữ chân theo `Profile A: Short 9:16`:**
  - **Sonic Entry Hook (`0:00 – 0:02`):** `SFX-06` gõ sứ cực khẽ (`0:00.2`) đi cùng `BGM-02` fade-in sớm `0.4 s`, không để nửa giây đầu câm lặng.
  - **Chuyển màu nhạc tại Mid-Shift Re-hook (`0:54`) & Late Climax (`1:36`):** `BGM-02` → `BGM-09` ở `S14` (Luật `1916`) và `BGM-09` → `BGM-12` ở `S21` (cú chốt Epiphany).
- **Quy chuẩn Khoảng lặng (`Format-Safe Silence vs Dead Air`):**
  - Tuyệt đối không để `0 dBFS` (*Dead Air*).
  - Chỉ đặt **`1` khoảng lặng chiến lược duy nhất (`1.0 s`) tại `S23` (`1:48 – 1:49`)** ngay sau câu chốt *"Bên dưới là một cỗ máy thu ngân."*, giữ lớp **`SFX-25` (`SFX-25_room-tone-quiet.mp3`) ở mức `-36 dBFS`**.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng đọc đã chốt (`VD-04`):** Giọng đọc AI **ElevenLabs (`eleven_v3` / `eleven_v4`)** tiếng Việt, sắc lạnh – tỉnh táo – châm biếm nhẹ (`VD-03`), tốc độ mục tiêu **`~170` âm tiết/phút** cho `324` token từ (`~327` âm tiết đọc thực tế trong [`05b_VOICE_PRODUCTION.md`](vi/05b_VOICE_PRODUCTION.md)). Tổng hợp file `.mp3` thật sau khi Owner duyệt `HG-2` (`video-retime` tách đúng khoảng lặng `1.0 s` cuối `B08`).
- **Mức âm lượng mục tiêu:** `-14 LUFS`, True Peak `<= -1.0 dBFS` (`CH-8`).
- **Sidechain Ducking:** Hạ BGM `-6 dB` dưới giọng đọc theo chuẩn `bed_default_db: 6.0` trong `pack.json` ([D-156](../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn & Điểm Re-hook (`Beat / Shot`) | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Sắc thái & Vai trò giữ chân | Mức âm khi không VO | Mức âm dưới VO (`below_db`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| `0:00 – 0:54` | `PHASE-1`–`B04` (`S01`–`S13`) | **`BGM-02`** (`BGM-02_piano-cello-history-take1_75s.mp3`) | Piano mộc & solo cello trầm lạnh kiểu hồ sơ tài liệu, giữ độ điềm tĩnh khi giải phẫu khay sứ và ảnh `1914–1917` | `-6 dB` | `-6 dB` dưới VO | Fade-in `0.4 s` ở `0:00`; crossfade `1.0 s` sang `BGM-09` tại `0:54` |
| `0:54 – 1:36` | `B05`–`B07` (`S14`–`S20`) | **`BGM-09`** (`BGM-09_tense-build.mp3`) | Dây trầm căng tăng dần không trống, tạo áp lực lạnh khi bẻ góc Luật `1916` và công bố `20%–30%` ngân sách | `-6 dB` | `-6 dB` dưới VO | Crossfade `1.0 s` từ `BGM-02`; crossfade `1.0 s` sang `BGM-12` tại `1:36` |
| `1:36 – 2:00` | `B08`–`B09` (`S21`–`S25` & thẻ kết `end-card`) | **`BGM-12`** (`BGM-12_unresolved-afterimage.mp3`) | Hợp âm treo không giải quyết, đọng dư âm ám ảnh cho cú chốt *"cỗ máy thu ngân"*, câu hỏi kết và `3.5 s` thẻ `end-card` | `-6 dB → -∞` | `-6 dB` dưới VO | Tắt/hạ sâu vào nền tại `S23` (`1.0 s` lặng), rồi fade-out `1.2 s` ở cuối `S25` (**không SFX per `D-156`**) |

### Lớp 3: Âm thanh Môi trường & Room Tone Bed (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 – 2:00` | Room tone phòng trưng bày yên tĩnh | **`SFX-25`** (`SFX-25_room-tone-quiet.mp3`, loop) | `-36 dBFS` | Chạy nền liên tục suốt `120 s`, lấp đầy nền ở `S23` (`Khoảng lặng 1.0 s`), chống Dead Air |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mức chuẩn kho | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :---: | :--- |
| `0:00.2` · *"Người ta hay né..."* | `S01` | **`SFX-06`** (`ceramic`) | `SFX-06_ceramic-resonance.mp3` | `-18 dB` | **Sonic Entry Hook (`0–2 s`):** tiếng gõ cực khẽ lên chất liệu chén sứ |
| `0:09.5`, `0:15.0`, `0:28.0` | `S04`, `S06`, `S09` | **`SFX-01`** (`whoosh`) | `SFX-01_whoosh-soft.mp3` | `-19 dB` | Chuyển góc giữa `VA-01`, `VA-02` và ảnh màu `VA-03` |
| `0:24.0`, `0:39.0`, `0:54.0`, `1:24.0` | `S08`, `S11`, `S14`, `S19` | **`SFX-04`** (`tick`) | `SFX-04_tick-card.mp3` | `-22 dB` | Nhịp gõ giấy/thẻ khi mở cột mốc lệnh cấm, 2 bản đồ `map-journey` và trích `02/09/1945` |
| `0:45.0`, `1:05.0`, `1:09.0` | `S12`, `S15`, `S16` | **`SFX-02`** (`chime`) | `SFX-02_chime-spotlight.mp3` | `-20 dB` | Một nốt chuông trầm điểm mâm bạc `VA-05`, vế đối lập Đông Dương và số `20%–25%` |
| `1:30.0` · *"...không kể nhiều về người hút."* | `S20` | **`SFX-48`** (`focus_breath`) | `SFX-48_focus-breath.mp3` | `-30 dB` | Hơi thở tiêu điểm trước khi làm tối nền rọi mã `LSb.38536` (`spotlight`) |
| `1:48.0 – 1:49.0` | `S23` | `Khoảng lặng chiến lược` (`1.0 s`) | Giữ Room Tone `SFX-25` `-36 dBFS` | `-36 dBFS` | Điểm rơi nhận thức duy nhất sau *"Bên dưới là một cỗ máy thu ngân."* |
| `1:56.5 – 2:00.0` | `S25` | *(Không gắn SFX per `D-156`)* | — | — | Thẻ hồ sơ bảo tàng `end-card` chỉ giữ `BGM-12` fade-out + `SFX-25` |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `Không có — 100% dùng kho có sẵn` | — | — | Toàn bộ `BGM-02`, `BGM-09`, `BGM-12`, `SFX-01`, `SFX-02`, `SFX-04`, `SFX-06`, `SFX-25`, `SFX-48` đã có file trong `Docs/Resources/Audio/` | 🟢 Đủ trong kho |

---

## 3. Bảng Cue Âm thanh theo Từng Shot (`S01`–`S25`)

| Shot | Mốc (`m:ss`) | VO (`05b`) | BGM | Ambience | SFX / Foley |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **`S01`** | `0:00 – 0:03` | `B01` (phần 1) | `BGM-02` fade-in `0.4 s`, `-6 dB` dưới VO | `SFX-25` `-36 dB` | `SFX-06` (`0:00.2` gõ sứ) |
| **`S02`** | `0:03 – 0:06` | `B01` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S03`** | `0:06 – 0:09.5` | `B01` (phần 3) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S04`** | `0:09.5 – 0:12` | `B01` (phần 4) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-01` (`0:09.5`) |
| **`S05`** | `0:12 – 0:15` | `B01` (phần 5) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S06`** | `0:15 – 0:19` | `B02` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-01` (`0:15.0`) |
| **`S07`** | `0:19 – 0:24` | `B02` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S08`** | `0:24 – 0:28` | `B03` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (`0:24.0` thẻ Minh Mạng) |
| **`S09`** | `0:28 – 0:34` | `B03` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-01` (`0:28.0` sang `VA-03`) |
| **`S10`** | `0:34 – 0:39` | `B03` (phần 3) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S11`** | `0:39 – 0:45` | `B04` (phần 1) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (`0:39.0` mở bản đồ `1898`) |
| **`S12`** | `0:45 – 0:50` | `B04` (phần 2) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | `SFX-02` (`0:45.0` điểm khay bạc) |
| **`S13`** | `0:50 – 0:54` | `B04` (phần 3) | `BGM-02` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S14`** | `0:54 – 1:02` | `B05` (phần 1) | Crossfade sang `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (`0:54.0` mở bản đồ `1916`) |
| **`S15`** | `1:02 – 1:09` | `B05` (phần 2) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | `SFX-02` (`1:05.0` vế Đông Dương) |
| **`S16`** | `1:09 – 1:15` | `B06` (phần 1) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | `SFX-02` (`1:09.0` số `20%–25%`) |
| **`S17`** | `1:15 – 1:20` | `B06` (phần 2) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S18`** | `1:20 – 1:24` | `B06` (phần 3) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S19`** | `1:24 – 1:30` | `B07` (phần 1) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | `SFX-04` (`1:24.0` mốc `02/09/1945`) |
| **`S20`** | `1:30 – 1:36` | `B07` (phần 2) | `BGM-09` `-6 dB` | `SFX-25` `-36 dB` | `SFX-48` (`1:30.0` rọi mã `LSb.38536`) |
| **`S21`** | `1:36 – 1:41` | `B08` (phần 1) | Crossfade sang `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S22`** | `1:41 – 1:48` | `B08` (phần 2) | `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S23`** | `1:48 – 1:49` | — *(Khoảng lặng `1.0 s`)* | Hạ sâu chờ `S24` | `SFX-25` `-36 dB` | — |
| **`S24`** | `1:49 – 1:56.5` | `B09` | `BGM-12` `-6 dB` | `SFX-25` `-36 dB` | — |
| **`S25`** | `1:56.5 – 2:00` | — *(Thẻ `end-card` im lặng)* | `BGM-12` fade-out `1.2 s` | `SFX-25` fade-out cuối | *(Không SFX per `D-156`)* |

---

## 4. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target Level) | Thiết lập xử lý & Kiểm định |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 LUFS`, True Peak `<= -1.0 dBFS` | EQ cắt trầm `< 80 Hz`, De-ess, nén nhẹ giữ độ rõ trên loa điện thoại; `c2pa = 0` (`CH-8`) |
| **Nhạc nền (BGM)** | `-6 dB` dưới giọng đọc (`bed_default_db: 6.0` trong `pack.json`) | Sidechain Ducking mượt; đổi cue tại `0:54` (`BGM-09`) & `1:36` (`BGM-12`) + tách riêng qua `S25` |
| **Môi trường (Ambience)** | `-36 dBFS` liên tục (`SFX-25`) | Giữ nền liên tục trong `S23` (`1.0 s` lặng) và `S25`, không Dead Air |
| **Hiệu ứng (SFX)** | Mức chuẩn kho (`-30 dB` đến `-18 dB` + `sfx_gain_db: 6.0` từ `pack.json`) | Cắt trùng dải `1–3 kHz` của giọng đọc; `check_stock.py` đạt `0` lỗi |
| **Tổng thể xuất bản (Master)** | **`-14 LUFS (±1.0 LUFS)`** | **True Peak `<= -1.0 dBFS`** (chuẩn phát sóng TikTok / Shorts / Reels) |
