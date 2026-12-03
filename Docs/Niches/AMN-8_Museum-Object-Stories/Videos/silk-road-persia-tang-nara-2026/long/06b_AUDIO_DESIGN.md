# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape · Rev 3)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** How Persian Art Reached Ancient China and Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`8:11` = `491.0 s` thời lượng tự nhiên theo nội dung & bằng chứng dưới [D-163](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md); khung `8–15 phút` cũ của [D-114](../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md) không còn ràng buộc) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh Khóa theo Định dạng (`ACTIVE_AUDIO_PROFILE`):** **`Profile B: Long 16:9`** *(Đổi cue/màu nhạc BGM mỗi `~1.5–2.5 phút` theo ranh giới Sequence/Open Loop + tách riêng cue nhạc kết ở cảnh cuối · `2` khoảng lặng `1.5 s` & `2.0 s` giữ Room Tone `-36 dB` + thẻ kết `end-card` `3.5 s` im lặng không VO/SFX theo [D-156](../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))*
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-26 *(Đồng bộ `Rev 3 · VD-06` ngày `2026-11-27`)*
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Định hướng Không gian Âm thanh & Nhịp Giữ chân (`Format Sonic Architecture`)

- **Bản sắc âm thanh 4 lớp (Sonic Identity — `03_STYLE_GUIDE.md` & `pack.json`):** Giọng kể điềm tĩnh (`Nichalia Schwartz`, Eleven v4, `138 WPM`), chuỗi nhạc mộc Piano/Cello/Drone bảo tàng (`BGM-01..BGM-05` theo **`bed_default_db: 6.0`**, [D-156](../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)), nền phòng tĩnh `-36 dB`, và các điểm nhấn âm học tiết chế (`sfx_gain_db: 6.0`).
- **Nhịp Đổi Màu Nhạc theo Định dạng (`BGM Cue Reset`):** Chuyển sắc thái qua **4 bản BGM nối tiếp + 1 bản Outro tách riêng** tại đúng các ranh giới Sequence (`0:00` → `1:36` → `2:43` → `5:19` → `7:08`).
- **Quy chuẩn Khoảng lặng (`Silence vs. Dead Air` & `[D-156]`):** Tuyệt đối không *Dead Air*; trong hai khoảng lặng tại `B08` (`1.5 s`, `2:34.5–2:36.0`) và `B20` (`2.0 s`, `6:57–6:59`), giữ Room Tone **`-36 dB`**. Trên thẻ kết `end-card` (`8:07.5–8:11.0`, `3.5 s` cuối), **0 lời đọc, 0 SFX (`[D-156]`)**, chỉ giữ `BGM-05` tan dần về êm trên Room Tone `-36 dB`.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Tệp nguồn & Giọng:** `Nichalia Schwartz` (Eleven v4, 3 Track A/B/C sạch trong `05b_VOICE_PRODUCTION.md`, `1,015` từ @ `138 WPM`, ghép bằng `vidkit video-retime` đúng ranh giới 2 khoảng lặng).
- **Mức âm lượng mục tiêu:** `-14 dB` đến `-12 dB` True Peak (cắt trầm `< 80 Hz`, de-ess nhẹ, ưu tiên rõ phụ âm trên loa điện thoại).
- **Sidechain Ducking:** `BGM` dùng nền chuẩn `bed_default_db: 6.0` (`[D-156]` / `pack.json`) khi trộn tự động dưới `VO` (`chờ dựng` tinh chỉnh `LUFS`).

### Lớp 2: Nhạc nền & Nhịp Đổi Màu Nhạc (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn & Điểm Re-hook (`Sequence / Beat`) | Mã & Tên bản nhạc (`BGM-nn` trong kho `Docs/Resources/Audio/BGM/`) | Sắc thái & Vai trò giữ chân | Thiết lập nền (`pack.json` · `[D-156]`) | Độ dìm dưới VO (`chờ dựng`) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 1:36` | `SEQ-01` & đầu `SEQ-02` (`B01–B05`, Mặt nạ Nara) | `BGM-01` · `BGM-01_minimal-museum-drone.mp3` | Tĩnh tại, mở không gian tủ kính bảo tàng, giữ sự tò mò ngay `0–5 s` | `bed_default_db: 6.0` | Hạ tự động dưới VO | Fade out mượt cuối `B05` sang `BGM Cue Reset #1` |
| `1:36 - 2:43` | Nửa sau `SEQ-02` (`B06–B08`, Chén bạc & Sasanian) | `BGM-02` · `BGM-02_piano-cello-history-take1.mp3` | **BGM Cue Reset #1:** Piano & cello chậm rãi, ấm hơn khi sang Trường An & bạc Sasanian | `bed_default_db: 6.0` | Hạ tự động dưới VO | Ngắt hoàn toàn về Room Tone `-36 dB` tại **Khoảng lặng 1 (`2:34.5–2:36.0`)**, nối nhẹ vào `SEQ-03` |
| `2:43 - 5:19` | Toàn bộ `SEQ-03` (`B09–B15`, Đàn hạc, Bối cảnh & Niên đại) | `BGM-03` · `BGM-03_piano-cello-history-take2.mp3` | **BGM Cue Reset #2:** Nhịp dây & cello có động lực di chuyển theo dàn nhạc và đoàn thồ sa mạc | `bed_default_db: 6.0` | Hạ tự động dưới VO | Hạ sâu dưới sóng biển ở cuối `B15`, nhường cho `BGM Cue Reset #3` |
| `5:19 - 7:08` | `SEQ-04` (`B16–B19` & đầu `B20`, *Kentōshi*, *Shōsō-in* & Cao trào) | `BGM-04` · `BGM-04_piano-cello-history-take3.mp3` | **BGM Cue Reset #3:** Nghiêm cẩn, mở biên độ nhẹ ở cao trào Lawergren (`B19`) | `bed_default_db: 6.0` | Hạ tự động dưới VO | Tắt sạch về Room Tone `-36 dB` suốt **Khoảng lặng 2 (`6:57–6:59`)**, trở lại khẽ cho câu chuyển `B20` |
| `7:08 - 8:11` | Phần cuối `SEQ-04` (`S70`–`B21`) & Toàn bộ `SEQ-05` (`B22–B23`) | `BGM-05` · `BGM-05_piano-cello-history-take4.mp3` *(Cue kết tách riêng)* | **BGM Cue Reset #4:** Dư âm sâu lắng, bàn giao câu hỏi mở & thẻ hồ sơ `end-card` không kịch tính giả | `bed_default_db: 6.0` | Hạ êm + fade out | Hạ dần rồi fade out tự nhiên hết thẻ `end-card` (`8:11.0`) |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 8:11` | Room tone bảo tàng tĩnh xuyên suốt | Nền tĩnh nội bộ (`vidkit` ambient bed trích xuất từ `BGM-01` tail chuẩn hóa `-36 dB`) | **`-36 dB`** | Giữ liên kết âm học xuyên suốt và chống Dead Air tại 2 khoảng lặng (`2:34.5–2:36.0` và `6:57–6:59`) |
| `5:12 - 5:31` & `6:59 - 7:08` | Không gian biển Hoa Đông / Ấn Độ Dương | `SFX-03` · `SFX-03_sea-waves.mp3` *(trải rất êm làm ambience biển)* | `-28 dB` | Đánh dấu hai chặng vượt biển (*Kentōshi* `630–838` và gốm Đường TK 9 đi Tây Á) |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Mục đích giữ chân / Điểm nhấn tâm lý |
| :---: | :---: | :--- | :--- | :--- |
| `0:00 - 0:02` (`B01`) | `S01` | `SFX-01` · `Whoosh soft` | `SFX-01_whoosh-soft.mp3` | **Sonic Entry Hook (`0–2 s`):** mở tĩnh nhẹ đặt tai người nghe vào cận mặt nạ gỗ |
| `0:18`, `4:22` | `S04, S43` | `SFX-06` · `Ceramic resonance` | `SFX-06_ceramic-resonance.mp3` | Điểm nhấn âm kim khí/men gốm khi chén bạc `1951.396` & cận men *sancai* xuất hiện |
| `0:52`, `1:31`, `3:40`, `4:35` | `S10, S17, S36, S46` | `SFX-02` · `Chime spotlight` | `SFX-02_chime-spotlight.mp3` | Âm chuông rất khẽ đánh dấu mốc bản đồ `map-journey`, trục thời gian hoặc cận thuyền *Ṭāq-e Bostān* (`S36`) |
| `1:59`, `2:56` | `S21, S30` | `SFX-05` · `Card close` | `SFX-05_card-close.mp3` | Chuyển khung đối chứng đồ bạc Sasanian & tách góc khung đàn hạc không cột trước |
| `2:34.5 - 2:36.0` (`B08`) | `S26` | `Khoảng lặng chiến lược 1` | `Giữ Room Tone -36 dB` (`0` VO, `0` SFX) | Nhịp nghỉ `1.5 s` cho mắt soi hoa văn bạc trước khi bước vào `SEQ-03` |
| `3:59`, `5:12 - 5:25`, `6:59` | `S38, S52, S53, S69` | `SFX-03` · `Sea waves` *(hòa dịu)* | `SFX-03_sea-waves.mp3` | Tạo chuyển dịch quy mô và không gian hàng hải khi vượt biển Hoa Đông & Ấn Độ Dương |
| `5:42` (`B17`) | `S57` | `SFX-08` · `Singing bowl` | `SFX-08_singing-bowl.mp3` | Âm chuông chùa mộc lắng đọng mở phân đoạn đại lễ `752 CE` tại Tōdai-ji |
| `6:57 - 6:59` (`B20`) | `S68` | `Khoảng lặng chiến lược 2` | `Giữ Room Tone -36 dB` (`0` VO, `0` SFX) | Nhịp ngân `2.0 s` ngay sau cao trào Bo Lawergren (`B19`) |
| `8:07.5 - 8:11.0` (`B23`) | `S77` (`end-card`) | **Thẻ kết Im lặng (`[D-156]`)** | **`0` SFX · `0` VO** (chỉ giữ `BGM-05` fade out êm trên `-36 dB`) | Tuân thủ tuyệt đối `[D-156]`: không chèn `SFX` trên thẻ hồ sơ bảo tàng cuối video |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho Docs/Resources/Audio/]` | — | — | Dùng đủ `BGM-01..BGM-05` và `SFX-01, SFX-02, SFX-03, SFX-05, SFX-06, SFX-08` có sẵn (`check_stock.py` 0 thiếu) | 🟢 Đủ 100% trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh âm thanh | Mức âm lượng chuẩn (Target Level) | Thiết lập xử lý & Kiểm định |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `-14 dB` đến `-12 dB` True Peak | EQ cắt trầm `< 80 Hz`, de-ess nhẹ, nén giữ rõ từng phụ âm qua loa điện thoại (`138 WPM`) |
| **Nhạc nền (BGM)** | `bed_default_db: 6.0` (`pack.json`) + Ducking `-22..-25 dB` dưới VO | Đổi 4 màu nhạc `BGM-01..04` + `BGM-05` riêng cho cảnh kết; fade out êm cuối `end-card` |
| **Môi trường (Ambience)** | `-36 dB` Room Tone liên tục | Duy trì nền liên tục qua cả 2 khoảng lặng chiến lược (`1.5 s`, `2.0 s`), không *Dead Air* |
| **Hiệu ứng (SFX)** | `-18 dB` đến `-12 dB` (`sfx_gain_db: 6.0`, không đè dải `1–3 kHz`) | Toàn bộ `7` mã SFX nằm sẵn trong kho; **0 SFX tại thẻ kết `end-card`** (`[D-156]`); `check_stock.py` đạt `0` lỗi |
| **Tổng thể xuất bản (Master)** | **`-14.0 LUFS (±1.0 LUFS)`** | **True Peak `≤ -1.0 dBFS`** (`pack.json` `loudness: -14.0` · YouTube Long `16:9` broadcast spec) |
