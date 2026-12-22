# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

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

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

### Phân tích âm thanh (đồng bộ cùng phân tích cảnh trước khi đặt cue)
- **Bổ sung / phản biện / giấu:** [Âm nào mang ẩn ý (`subtext`) mà thoại và hình không nói ra; âm nào cố tình đi ngược sắc thái hình; âm nào bị giữ lại tới đúng cue mới mở]
- **Cấm lặp thoại (`Audio Redundancy Ban`):** [Cấm gắn SFX/BGM chỉ để minh họa lại từ khóa vừa đọc; liệt kê các âm đã chủ động cắt bỏ]
- **Motif & không gian `establishing`:** [Âm nền định vị không gian `2–4 s` trước thoại ở mỗi điểm chuyển cảnh và vật/không gian lặp lại xuyên tập]
- **Khoảng lặng mạnh nhất:** [Chỗ nào rút sạch nhạc/SFX để giọng hoặc sự im lặng đè nặng nhất]

### Nguyên tắc thực hiện

- **Bản sắc và mạch:** [Ghi giọng, nhạc, môi trường, motif âm, nhịp lặng và cách chúng nối các chặng. Chọn theo Blueprint và yêu cầu ngách.]
- **Cách dùng:** [Ghi mục đích cue, âm duy trì, thiết kế tối giản, khoảng lặng và lớp không dùng. Ghi nhạc và âm theo chức năng, không đổi cue chỉ vì đến mốc thời gian.]
- **Nguồn:** [Phân biệt bản ghi lịch sử đã xác minh với âm thiết kế, tái tạo hoặc minh họa. Ghi nguồn, quyền và nhãn cần dùng. Âm minh họa không xác nhận điều kiện lịch sử.]
- **Khoảng lặng:** [Beat/shot, giây, âm được giữ hoặc bỏ và cách thực hiện. Phân biệt khoảng lặng có chủ đích với mất tín hiệu; **không chồng khoảng lặng timeline lên khoảng lặng đã có sẵn ở cuối take VO**.]
- **Phân tách VO Tags với Audio Design:** [Audio Tags `[...]` trong `05b` chỉ đạo diễn xuất giọng đọc; **SFX, ambience và BGM** được quản lý riêng trong `06b` này — không trộn vào văn bản TTS.]

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** [Mức lời, dải động, nguy cơ che lời, méo/clipping, cao độ và mức dễ nghe. Ghi cơ sở và đơn vị đo, cùng bước kiểm bằng tai khi có giọng.]
- **Ducking:** [Khi dùng: nguồn kích, mức giảm tương đối theo `below_db` hoặc cách chỉnh khác. Ghi mục đích và chỗ nghe kiểm.]

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->

<!-- Trường: Khung thời gian / Chặng · Phân đoạn hoặc Beat · Mã & Tên bản nhạc (`BGM-nn` trong kho) · Vai trò kể chuyện · Mức âm khi không VO · Mức giảm khi có VO (dB tương đối) · Chuyển nhạc (`Transition / Reset`) -->
#### [0:00 - ...]
- **Phân đoạn hoặc Beat:** `SEQ-01` (`B01..`)
- **Mã & Tên bản nhạc:** `BGM-..`
- **Vai trò kể chuyện:** [Mở không gian & giữ sức căng ban đầu]
- **Mức âm khi không VO:** [Mức, đơn vị/cơ sở]
- **Mức giảm khi có VO (dB tương đối):** [Mức giảm, dB]
- **Chuyển nhạc (`Transition / Reset`):** [Giữ qua chặng hoặc chuyển có chủ đích]

#### [... - ...]
- **Phân đoạn hoặc Beat:** `SEQ-02` (`B0..`)
- **Mã & Tên bản nhạc:** `BGM-..`
- **Vai trò kể chuyện:** [Đổi nhịp/màu nhạc nếu phục vụ chặng]
- **Mức âm khi không VO:** [Mức, đơn vị/cơ sở]
- **Mức giảm khi có VO (dB tương đối):** [Mức giảm, dB]
- **Chuyển nhạc (`Transition / Reset`):** [Hạ sâu trước khoảng lặng / cao trào]

#### [Cảnh cuối]
- **Phân đoạn hoặc Beat:** `Outro / End Card`
- **Mã & Tên bản nhạc:** [Cue kết nếu có]
- **Vai trò kể chuyện:** [Dư âm kết thúc & bàn giao CTA]
- **Mức âm khi không VO:** [Mức, đơn vị/cơ sở]
- **Mức giảm khi có VO (dB tương đối):** [Mức giảm, dB]
- **Chuyển nhạc (`Transition / Reset`):** [Fade out mượt về cuối]

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->

<!-- Trường: Khung thời gian · Không gian âm thanh · Mã / Tệp âm thanh nguồn · Mức âm lượng · Vai trò kỹ thuật -->
#### Toàn bộ video
- **Không gian âm thanh:** Room tone nền tĩnh
- **Mã / Tệp âm thanh nguồn:** `[Tệp room tone / ambience có sẵn]`
- **Mức âm lượng:** [Nếu dùng, mức và cơ sở]
- **Vai trò kỹ thuật:** [Kết nối không gian hay giữ lặng chủ ý]

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->

<!-- Trường: Thời điểm / Cụm từ neo · Khớp Shot (`Sxx`) · Mã & Tên hiệu ứng (`SFX-nn`) · Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) · Chức năng và nguồn gốc -->
#### [Khung theo Blueprint]
- **Khớp Shot:** [Cảnh]
- **Mã & Tên hiệu ứng:** [Mã nếu dùng]
- **Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`):** [Tệp, xuất xứ, hoặc spec]
- **Chức năng và nguồn gốc:** [Chức năng trong trải nghiệm nghe]

#### [Beat/hold theo Blueprint]
- **Khớp Shot:** `S..`
- **Mã & Tên hiệu ứng:** `Khoảng lặng chiến lược`
- **Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`):** [Nguồn room tone nếu dùng]
- **Chức năng và nguồn gốc:** Ngắt VO & BGM tạo độ rơi nhận thức theo Silence Map

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create` — nếu chưa có trong kho)

<!-- Trường: Mã dự kiến · Shot (`Sxx`) · Độ dài (giây) · Mô tả / Prompt chi tiết để tạo mới · Trạng thái -->
#### `[Không có — 100% dùng kho có sẵn]`
- **Shot:** —
- **Độ dài (giây):** —
- **Mô tả / Prompt chi tiết để tạo mới:** —
- **Trạng thái:** 🟢 Đủ trong kho

---

### 2c. Cue âm thanh theo trang comic

Dùng khi phân cảnh kể bằng trang comic. Ghi một cue liền cho âm chạy xuyên nhiều trang. Dùng cùng mã trong storyboard và timeline dựng.

#### [AUD-PG01-01 · Mục đích nghe]

- **Điểm neo:** [Trang/panel hoặc shot · mã câu/take, cụm lời, hành động hoặc trạng thái lộ ô]
- **Lớp âm và vai trò:** [Giọng, nhạc, môi trường, SFX hoặc khoảng lặng · âm này dẫn mắt, đổi điểm nghe hay giữ không gian như thế nào]
- **Cách vào, giữ và ra:** [Trước / đồng thời / sau hình · mốc hoặc offset đã đo hay tạm · thời gian giữ/fade · ô hoặc trang kế tiếp có nối không]
- **Âm được giữ hoặc rút:** [Các lớp giữ, lùi, ngắt hoặc tiếp tục trong nhịp lặng. Ghi mức tương đối hoặc đánh dấu chờ phối.]
- **Nguồn và trạng thái:** [Mã/tệp đã tra hoặc mô tả âm cần có · quyền và loại âm · đủ dùng, chờ thử hoặc chờ duyệt]
- **Kiểm nghe:** [Đoạn và take kiểm, chi tiết cần nghe hoặc thấy đúng cue, phương án bỏ cue/đổi vị trí nếu có · kết quả hoặc chờ bản ráp]

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->

<!-- Trường: Kênh · Kế hoạch và đơn vị · Kiểm tra cần làm · Kết quả đo/nghe nếu có -->
### Giọng
- **Kế hoạch và đơn vị:** [LUFS khi phù hợp, dBTP để kiểm đỉnh]
- **Kiểm tra cần làm:** Lời rõ và dễ nghe, dải động, clipping và che lời
- **Kết quả đo/nghe nếu có:** [Tạm tính / tệp đã đo và kết quả]

### Nhạc, môi trường và SFX
- **Kế hoạch và đơn vị:** [dB tương đối và mốc tham chiếu, dBFS nếu có đo và ghi peak/RMS]
- **Kiểm tra cần làm:** Cân bằng, nhịp ducking và khoảng lặng
- **Kết quả đo/nghe nếu có:** [Tạm tính / tệp đã đo hoặc nghe]

### Tổng thể xuất bản
- **Kế hoạch và đơn vị:** `−14 LUFS integrated (±1.0 LUFS)`, `≤ −1 dBTP`, theo yêu cầu nền tảng/ngách đã duyệt
- **Kiểm tra cần làm:** Tầng 8 đo file xuất, nghe bản phối và ghi vào `08_FINAL_QC.md`
- **Kết quả đo/nghe nếu có:** [Chờ bản xuất / đường dẫn và số đo]

### Phần còn lại của mục

`dB` cho mức thay đổi hay chênh lệch có tham chiếu. `dBFS` cho mức tín hiệu số với cách đo ghi rõ. `dBTP` dành cho đỉnh thực. `LUFS` dùng cùng khoảng đo (integrated, short-term hoặc momentary). Kiểm đỉnh, mức lời, dải động và độ rõ khi nghe như các kết quả riêng.
