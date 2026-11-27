# Tầng 0D — Quy chuẩn Phong cách Thị giác & Âm thanh (Visual & Audio Identity)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Ghi đè đồng bộ chuẩn hệ thống `V3` ngày 2026-11-25, căn cứ [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md))
- **Hồ sơ gốc:** [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../Channel/FX-Catalogue.md`](../Channel/FX-Catalogue.md), [`../Channel/Art/`](../Channel/Art/)

---

## 1. Nhận diện Thương hiệu Chung Toàn Kênh (Unified House Style)

Hai trục nội dung (*Military History* và *Human Stories*) **dùng chung một bản sắc thương hiệu duy nhất** ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):

### 1.1. Bảng màu Đồng Chiến Trận (Battlefield Bronze, `CH-8`, [D-110](../../../Decisions/D-110_amn13-visual-and-technical-pack-properties.md))
- **Màu nền chính (Background):** Nền than vi phim lưu trữ `#0F1216` hoặc xám khói trầm `#14181E`.
- **Màu nhấn thương hiệu (Accent Color):** Vàng đồng lịch sử `#D6A84E`.
- **Màu chữ chính (Primary Text):** Trắng ngà giấy hồ sơ cổ `#F2EFE6`.
- **Màu chữ phụ & Chú thích (Secondary Text):** Xám kim khí `#969BA3`.
- **Màu nhấn ranh giới / biến cố (Alert / Highlight):** Đỏ thẫm `#c0392b` hoặc `#8b0000`.

### 1.2. Typography, Phụ đề, Vùng an toàn & Nhịp cắt theo Định dạng (`WORKFLOW-06 V3`)
- **Khung hình chuẩn:** `16:9` (`1920×1080`) cho phim dài; `9:16` (`1080×1920`) cho Shorts/Reels.
- **Vùng an toàn `9:16` (Profile A):** Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/nhãn ngoài phụ đề trong khung thoáng **`top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`)** để không bị giao diện Shorts/Reels che khuất.
- **Typography lịch sử:** `SourceSerif4` / `Cinzel` / `Playfair Display` hoặc `Courier New` cho thẻ hồ sơ, tựa đề `FX-29`, niên biểu và trích dẫn.
- **Phụ đề:** `Be Vietnam Pro` hoặc `Inter`, kích thước `34 px`, đáy `0.89` (trên bản dài `16:9`). Khi phụ đề đã cháy cứng vào `.mp4`, đổi tên file `.srt` rời thành `*_CC_youtube.srt` để không chồng hai lớp phụ đề.
- **Nhãn trích dẫn nguồn trên hình (`CH-9`):** `FX-19` đặt nhất quán ở góc trên trái mỗi khi đưa tư liệu lưu trữ hoặc đồ họa lên khung hình.
- **Nhịp đổi trạng thái & giới hạn đứng hình (`Format Storyboard Profiles`):**
  - **Profile A — Short `9:16` (`60–130 s`):** Đổi trạng thái hình có nghĩa mỗi **`1.5–3.5 s`** trong `0–15 s` đầu và **`3–5 s`** ở phần thân; không để khung đứng yên **`> 3.5 s`** trừ khi có chủ đích giữ mắt đọc được khai báo.
  - **Profile B — Long `16:9` (`Natural Runtime` — `D-163`):** Mục tiêu **`4–10 s/shot`** co giãn tự nhiên theo thời lượng nội dung (nhóm theo `SEQ-01..SEQ-n`, kiểm từng phân đoạn nếu `> 80` shot), sử dụng chuyển động máy chậm (`Slow Scan`, `Ken Burns Push-in`) hoặc callout mở dần; giữ giới hạn `lint.still_seconds: 7.5 s` trong `pack.json`, không chạy `> 2` thẻ chữ nối tiếp hoặc `> 15 s` trên một văn kiện tĩnh.

### 1.3. CTA và màn hình kết cho phim dài
Để phim khép lại câu hỏi chính rồi mới hiện CTA đăng ký bằng chữ; phim nhiều tập có thể dùng một câu chuyển ngắn trong lời dẫn mà giữ nguyên nhịp lắng của đoạn kết.

- **Chữ trên hình (EN):** **WHERE THEY STOOD** · The Vietnam War, told from where they stood. · **Subscribe for more stories.** (Bản VI chuyển ngữ khẩu hiệu và CTA, giữ tên kênh).
- **Bố cục:** Chữ kênh bên trái, chừa vùng phải sạch cho nút Subscribe và ô xem tiếp; giữ chuyển động nhẹ và nhạc kết tách biệt.
- **Điểm đến:** Ưu tiên tập kế tiếp đã công khai $\rightarrow$ playlist công khai phù hợp $\rightarrow$ chỉ đặt nút Subscribe (không đặt chữ giữ chỗ *"coming soon"* chiếm vùng nút).

| Bước | Việc cần bàn giao |
| :--- | :--- |
| Tầng 3 · Thiết kế đạo diễn | Ghi hành động chính sau phim, hình thức và điểm đến dự kiến. |
| Tầng 4–5 · Cấu trúc & lời dẫn | Chừa nhịp kết trong thời lượng tập (`SEQ-05 ≤ 50 s`). Ghi CTA bằng chữ hoặc câu chuyển trong kịch bản. |
| Tầng 6 · Storyboard & âm thanh | Ghi bố cục, thời lượng, vùng đặt nút và cách chuyển nhạc kết `BGM-11`. |
| Tầng 8 · QC & Publish Pack | Kiểm trên điện thoại và xác nhận nút dẫn tới nội dung đã công khai. |

### 1.4. Kể chuyện bằng hình, Bản đồ `CH-12` & Kiểm tra Chuyển động `QG-6`
- **Vượt qua lặp lời thoại (`Visual Purpose`):** Mỗi shot phải gắn nhãn mục đích (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`). **Tuyệt đối cấm dùng hộp chữ `FX-07` lặp lại hoặc tóm tắt nguyên ý lời thoại đang đọc** (chỉ giữ nhãn nguồn `FX-19`, mốc nơi/thời gian `FX-20` và sơ đồ phân tích có ích), và cấm dùng nền tối trơn `#0F1216` trơ trọi không có chất liệu tư liệu (sơ đồ đặt trên ảnh/phim lưu trữ hạ sáng hoặc overlay trong suốt).
- **Toàn bộ video lưu trữ giữ nguyên tỷ lệ gốc (`FX-17` `fit: "contain"`):** Không crop ép clip 4:3 / ~3:4 sang 16:9.
- **Quy chuẩn bản đồ (`CH-12`, `[RULE-06-MAP-SELF-EXPLANATORY]`):** Mọi bản đồ `FX-08` phải **tự hiểu được khi tắt tiếng** (tiêu đề/thẻ mục đích, nhãn có ngữ cảnh, phạm vi/thước tỷ lệ & nguồn, biên giới đất liền nét đứt, Hoàng Sa/Trường Sa & tên biển theo [D-147](../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)) và **bắt buộc có animation** (`descend_from`, push/zoom, tuyến đường chạy, vùng sáng xuất hiện theo nhịp lời).
- **Long-Form Motion Audit tại `QG-6`:** Mọi bản dài `16:9` bắt buộc xuất và duyệt một đoạn **moving storyboard preview liên tục dài `60–90 giây`** ở phần thân giải thích (có lời dẫn nháp/thật và một lớp phụ đề, kèm điểm cắt vào/ra) trước khi sang `QG-7` (`Short 9:16` ghi `N/A — Short`).

---

## 2. Hai Hướng Triển khai Thị giác theo Trục Nội dung (Visual Direction)

| Hướng triển khai | Hệ thống chất liệu thị giác trọng tâm |
| :--- | :--- |
| **A. Military Documentary** | Bản đồ tác chiến ba cấp ([D-108](../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)), sơ đồ lực lượng/tuyến di chuyển, văn kiện/điện tín giải mật, ảnh/phim phương tiện & chiến trường, đồ họa tương quan lực lượng. |
| **B. Human Documentary** | Ảnh chân dung lịch sử, thư từ, nhật ký, hồ sơ hộ tịch/nhà tù, hình ảnh không gian sống & di tích (`T1`, `T2`, `T6`), trục thời gian đời người và hiện vật cá nhân. |

---

## 3. Hướng Triển khai Âm thanh theo Định dạng (`Audio Direction V3`)

### 3.1. Ma trận Sử dụng Chất liệu Âm thanh theo Trục Nội dung
| Nhóm chất liệu âm thanh | Phim Tác chiến (*Military*) | Phim Con người (*Human*) |
| :--- | :---: | :---: |
| **Radio VHF, điện tín Morse, teletype, sonar** | **Phù hợp** | Chỉ dùng khi bối cảnh liên quan trực tiếp |
| **Âm thanh cơ giới, tàu chiến, chiến trường** | **Phù hợp** | Chỉ dùng khi bối cảnh cần |
| **Không khí nhà tù, đường phố, làng quê, gia đình** | Tùy dự án | **Phù hợp** |
| **Khoảng lặng room tone `-36 dB`** | **Phù hợp** | **Phù hợp** |
| **Nhạc dây trầm, cello, âm hưởng trầm tư** | **Phù hợp** | **Phù hợp** |
| **Âm thanh thiết kế (*Designed sound*)** | Dùng có kiểm soát | Dùng có kiểm soát |

### 3.2. Chuẩn Kỹ thuật Âm thanh & Nhịp Nhạc/Khoảng lặng (`WORKFLOW-06/08 V3`)
1. **Không đánh tráo âm thanh thiết kế thành bản ghi lịch sử ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)).**
2. **Ngưỡng Mastering Bắt buộc:** Integrated **`-14.0 LUFS (±1.0 LUFS)`** và True Peak **`≤ -1.0 dBFS`** (`pack.json` đặt mục tiêu `-14.2 LUFS / -2.0 dBTP`).
3. **Nhạc nền & Room Tone:**
   - Giữ nhạc nền dưới giọng đọc trong dải `12–26 dB` ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), [D-138](../../../Decisions/D-138_all-channels-music-range-12-to-26.md); `pack.json` `bed_default_db: 6.0` là mặc định, `VP-016_en` thử nghiệm `below_db: 3` chờ Owner kiểm điện thoại `HG-3`).
   - Duy trì room tone `~ -36 dB` (`SFX-25`) trong mọi khoảng lặng (`0.00 s` Dead Air).
   - **Profile A (Short `9:16`):** Mở âm thanh (`ambient` hoặc `foley`) ngay trong **`0–2 s` đầu**; **tối đa `1` khoảng lặng `0.8–1.5 s` ở cú lật cuối** (cấm khoảng lặng `>= 1.0 s` ở giữa video).
   - **Profile B (Long `16:9`):** Đổi cue hoặc sắc thái BGM tại mỗi ranh giới Open Loop (`~2–3 phút`), **tách riêng cue nhạc kết (`BGM-11`) ở cảnh cuối cùng**, và cho phép khoảng lặng `1.0–2.5 s` sau các bước ngoặt lớn.

---

## 4. Chỉ dẫn Giọng đọc & Chuẩn TTS (`Voice Direction V3`)

### 4.1. Bản sắc Giọng đọc & `Synthesis Rule`
> *"Authoritative, gripping, cinematic, and grounded in the record."*

- **Quy tắc Tổng hợp với `WORKFLOW_05 V3`:** Bản sắc trên định nghĩa *uy tín biên tập và độ điềm tĩnh*; về **cú pháp viết lời đọc**, kịch bản Tầng 5 bắt buộc viết theo **80% Conversational Tension / 20% Cinematic Resonance**, sử dụng tương phản độ dài câu `S (≤7 từ) / M (8–15 từ) / L (16–25 từ)` (không quá `3` câu liên tiếp cùng nhóm `M`/`L` qua `check_narration.py`), tuyệt đối không sa vào văn phong truyền hình cứng nhắc hay biến người kể thành nhân chứng giả.
- **Quy chuẩn TTS Tag & `video-retime` (`SRC-153`):** Chỉ dùng dấu câu tự nhiên (`—`, `…`, xuống dòng) và Audio Tags hợp lệ của Eleven v4/v3 (`[thoughtfully]`, `[quietly]`, `[short pause]`, `[pause]`); **cấm** nhúng `<break>` SSML hay `[pause x.xs]` trong text TTS (`strip_voice_tags.py` sạch); mọi khoảng lặng `>= 0.8 s` tách ra dòng ghi chú `video-retime` riêng trong `05b_VOICE_PRODUCTION.md`.

### 4.2. Thông số Nhịp đọc theo Định dạng (`FORMAT VOICE & PACING PROFILES`)

| Thông số Giọng & Nhịp | Profile A: Short `9:16` (`60–130 s`) | Profile B: Long `16:9` (`Natural Runtime` · `D-163`) |
| :--- | :--- | :--- |
| **Trần độ dài câu** | **`≤ 15–18` từ/câu**; `0–15 s` đầu (`~40–45` từ) cấm nhồi năm tháng đầy đủ, tên cơ quan dài hay mã lưu trữ. | **`≤ 25` từ/câu**; xen kẽ câu ngắn `4–7` từ (`S`) ngắt các chuỗi `M`/`L`. |
| **Tốc độ đọc mục tiêu (`WPM`)** | Tiếng Anh: **`160–180 WPM`** · Tiếng Việt: **`150–170 WPM`** (hoặc tốc độ thực của giọng Shorts đã chốt). | Tiếng Anh: **`130–155 WPM`** (mốc đo thực tế giọng *Chuck Miller*: **`~148–150 WPM`**) · Tiếng Việt: **`120–145 WPM`** (hoặc mốc ngách `140–150 WPM`). |
| **Ngân sách khoảng lặng** | Tối đa `1` khoảng lặng `0.8–1.5 s` đặt tại cú lật cuối. | `1.0–2.5 s` room tone (`-36 dB`) sau các bước ngoặt hoặc lời chứng lớn. |
