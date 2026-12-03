# 05 — Kịch bản Hoàn chỉnh (Full Script · Tiếng Việt · Bản 0.2)

<!-- SCHEMA: FULL_SCRIPT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels/TikTok (9:16, mục tiêu `120 giây`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Việt (Vietnamese) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language — [VD-02](../../DECISIONS.md)) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-8 — Museum Object Stories (`Objects of Asia`)
- **Ngày lập:** 2026-11-22 (cập nhật Bản 0.2 theo Director/Editorial Revision) <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../../rules/01_EDITORIAL_RULES.md), [Cấu trúc chuyện kể `QG-4`](../04_STORY_ARCHITECTURE.md).
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) — Owner đã duyệt HG-2 (2026-11-22) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký các Lượt Viết (Pass Log; ba lượt A, B, C + Revision 0.2)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure & Evidence) -> Pass B (Cinematic Voice) -> Pass C (Compression & Spoken Rhythm). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú & Đánh giá chất lượng |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structural Pass** | Dựng khung lời kể theo 10 beat (`B01`–`B10`), gắn 100% mã `[F-n]`..`[U-n]` | `322` | — | 2026-11-22 | Đủ toàn bộ dữ kiện `F-01`..`F-08`, `I-01`..`I-02`, `H-01`, `U-01`. |
| **Pass B: Narrative Pass** | Chỉnh giọng kể điềm tĩnh, bỏ từ cảm tính chưa có căn cứ | `298` | — | 2026-11-22 | Phân định rõ lời sử quan với thực tế tượng thờ. |
| **Pass C: Compression Pass** | Nén câu ngắn dưới 35 âm tiết cho đôi tai | `282` | `~148 WPM` | 2026-11-22 | Đạt `0` cảnh báo `check_narration.py`. |
| **Revision 0.2 (Director / Editorial)** | Sửa theo 9 điểm review của Owner: chuẩn bị nhận thức ở `B04` cho `B08`; bỏ tên đại thần ở `B06` và nén thành 3 nhịp; thêm cầu nối ở `B07`; tăng sức nặng giải thích *hậu Phật* ở `B08`; sửa `B09` thành kết tổng hợp; bỏ số đo `111 cm` khỏi lời đọc `B03` | `266` | Tham chiếu (`kiểm bằng tai`) | 2026-11-22 | `266 từ` giữ tốc độ tự nhiên thoải mái cho phần `B08` lắng nghe và khoảng nghỉ nhận thức; thời lượng khóa khi nghe bản thu thực tế trên điện thoại. |

---

## 1a. Phương án Mở đầu đã chốt (`RULE-05-ALTERNATIVES`)

| Phương án | Lời mở đầu `0:00 – 0:08` | Quyết định |
| :--- | :--- | :---: |
| **Mở đầu A** *(Đã chốt)* | *"Trên đỉnh chiếc mũ này là một pho tượng Phật A Di Đà đang tọa thiền, còn bàn tay kia lại kết ấn từ bi. [F-03] Nhưng nhìn xuống tấm áo choàng, bạn sẽ thấy đôi rồng chầu phượng của hoàng cung." [F-04]* | 🟢 **Giữ** (theo chỉ đạo của Owner) |
| **Mở đầu B** | *(So sánh tượng Quan Âm ngay câu đầu)* | ⚪ Bỏ |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script · Bản 0.2)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. -->

### Phân đoạn 1: The Visual Paradox (`0:00 – 0:15`)

#### Beat `B01` (`0:00 – 0:08`) — Chi tiết Phật giáo va chạm phẩm phục hoàng gia
- **Tín hiệu hình ảnh (Visual Cue):** `0–3s`: Cận cảnh đỉnh mũ miện có tượng Phật A Di Đà (`VA-01`, không cắt sang tượng khác); `3–8s`: Lia trục dọc xuống tấm áo vân kiên chạm rồng chầu phượng trên chính `VA-01`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng chuông đồng thiền trầm `SFX-08` nhẹ và ngắn ở `0:00`, nhạc nền `BGM-06` vào êm.
- **Lời dẫn (Narration):**
  > "Trên đỉnh chiếc mũ này là một pho tượng Phật A Di Đà đang tọa thiền, còn bàn tay kia lại kết ấn từ bi. [F-03] Nhưng nhìn xuống tấm áo choàng, bạn sẽ thấy đôi rồng chầu phượng của hoàng cung." [F-04]

#### Beat `B02` (`0:08 – 0:15`) — Reveal toàn thân & Tương phản danh tính
- **Tín hiệu hình ảnh (Visual Cue):** Reveal toàn bộ pho tượng `VA-01` từ đỉnh mũ xuống bệ gỗ; chữ trơn nhỏ góc dưới: *"Tượng Hoàng hậu Trịnh Thị Ngọc Trúc · TK XVII"*.
- **Tín hiệu âm thanh (Audio Cue):** Dừng lời ở **Khoảng lặng 1** để người xem tự nhìn sự đối lập trên tượng.
- **Lời dẫn (Narration):**
  > "Đây là tượng Hoàng hậu Trịnh Thị Ngọc Trúc tại Bảo tàng Mỹ thuật Việt Nam. [F-01] Vì sao một bà Hoàng hậu lại mang ngôn ngữ tạo hình của Phật giáo?" [F-01, I-01]

---

### Phân đoạn 2: Reading the Object (`0:15 – 0:35`)

#### Beat `B03` (`0:15 – 0:25`) — Không chỉ là tượng trang trí
- **Tín hiệu hình ảnh (Visual Cue):** Cận cảnh gương mặt phúc hậu và cổ cao ba ngấn của `VA-01`, lia chậm lên vành mũ vân lửa (thông số `Cao 111 cm` giữ lại cho thẻ hồ sơ cuối, không chèn chime).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhạc nền êm, không dùng hiệu ứng chime.
- **Lời dẫn (Narration):**
  > "Được tạc từ gỗ mít nguyên khối sơn son thếp vàng, pho tượng không mang vẻ ước lệ hoàn toàn như tượng Phật thông thường. [F-01, I-02] Gương mặt đầy đặn và cổ cao ba ngấn gợi lên dáng dấp của một con người có thật." [F-04, I-02]

#### Beat `B04` (`0:25 – 0:35`) — Chìa khóa đọc pho tượng (Chuẩn bị cho `B08`)
- **Tín hiệu hình ảnh (Visual Cue):** Lia dọc chậm từ áo vân kiên chạm lưỡng long triều phượng (`VA-01`) sang hai bàn tay kết ấn Vô Úy và Cam Lồ trong tư thế ngồi kiết già.
- **Tín hiệu âm thanh (Audio Cue):** Không dùng whoosh, để chuyển động camera mượt tự nhiên theo lời.
- **Lời dẫn (Narration):**
  > "Ba lớp triều phục hoàng hậu ôm lấy tư thế ngồi kiết già và đôi tay kết ấn. [F-03, F-04] Hai nhóm chi tiết ấy không đứng cạnh nhau một cách ngẫu nhiên, mà chính là chìa khóa để đọc cuộc đời người phụ nữ đứng sau pho tượng." [I-01]

---

### Phân đoạn 3: The Woman Behind the Statue (`0:35 – 1:05`)

#### Beat `B05` (`0:35 – 0:48`) — Gia thế & Cuộc hôn nhân trước
- **Tín hiệu hình ảnh (Visual Cue):** Giữ máy ngay trên cận cảnh gương mặt và tư thế ngồi của pho tượng `VA-01` (không rời pho tượng sang ảnh minh họa khác).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền (`BGM-02` hoặc `BGM-20`) ổn định, điềm tĩnh.
- **Lời dẫn (Narration):**
  > "Trịnh Thị Ngọc Trúc là con gái chúa Trịnh Tráng. [F-05] Trước khi vào cung, bà từng kết hôn với Cường Quận công Lê Trụ thuộc tôn thất nhà Lê, và đã có bốn người con." [F-05]

#### Beat `B06` (`0:48 – 1:05`) — Biến cố `1630`, phản ứng & hệ quả (Nén 3 nhịp)
- **Tín hiệu hình ảnh (Visual Cue):** Chuyển sang chi tiết áo rồng phượng hoàng gia trên `VA-01` khi nói ngôi Hoàng hậu năm `1630` (chữ phụ đề nhẹ hiển thị tên hai đại thần can gián), rồi giữ khung hình tĩnh trên `VA-01` khi nêu phản ứng triều đình và vị thế của bà.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền ổn định, không tạo kịch tính giả tạo, không dùng tiếng tick.
- **Lời dẫn (Narration):**
  > "Sau khi Lê Trụ bị giam vì tội mưu nghịch, năm một nghìn sáu trăm ba mươi, bà trở thành Hoàng hậu của vua Lê Thần Tông, người kém bà mười hai tuổi. [F-06] Cuộc hôn nhân ấy vấp phải sự phản đối của các đại thần, và quốc sử còn ghi lại những lời phê bình khắt khe dành cho bà. [F-06, H-01] Nhưng bất chấp những tranh luận ấy, bà vẫn giữ ngôi Hoàng hậu qua nhiều biến động triều chính." [H-01]

---

### Phân đoạn 4a: A Different Chapter (`1:05 – 1:25`)

#### Beat `B07` (`1:05 – 1:25`) — Cầu nối sang cửa Phật & Chùa Bút Tháp (`1647`)
- **Tín hiệu hình ảnh (Visual Cue):** Chuyển sang ảnh kiến trúc **Chùa Bút Tháp** (`VA-11`, nhãn *"Chùa Bút Tháp, Bắc Ninh · Ảnh: Jean-Pierre Dalbéra (CC BY 2.0)"*), rồi sang tượng con gái bà là **Công chúa Lê Thị Ngọc Duyên** (`VA-02`, nhãn *"Tượng Công chúa Lê Thị Ngọc Duyên · Chùa Bút Tháp, 1647"*).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền chuyển hòa âm nhẹ, ấm áp đánh dấu sang chương mới.
- **Lời dẫn (Narration):**
  > "Những năm cuối đời, câu chuyện của bà gắn với một không gian khác: cửa Phật. [F-07] Bà xuất gia với pháp hiệu Pháp Tính, rồi năm một nghìn sáu trăm bốn mươi bảy cùng con gái là Công chúa Lê Thị Ngọc Duyên trùng tu chùa Bút Tháp." [F-07]

---

### Phân đoạn 4b: Understanding the Object (`1:25 – 1:48`)

#### Beat `B08` (`1:25 – 1:48`) — Giải mã "Tượng hậu Phật" & Quay về hiện vật chính
- **Tín hiệu hình ảnh (Visual Cue):** Hiện 1 tượng hậu Phật đối chứng (`VA-08`, nhãn *"Minh họa: Tượng hậu Phật Quận chúa Yên, TK 16"*) để cho thấy đây là một truyền thống tạo hình, rồi quay trở lại toàn cảnh `VA-01` (nhãn *"Chùa Mật Sơn, Thanh Hóa → Bảo tàng Mỹ thuật VN, 1992"*); kết thúc bằng **Khoảng lặng 2**.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng chuông đồng `SFX-08` ngân nhẹ phục vụ khoảnh khắc nhận thức, sau đó dừng lời ở **Khoảng lặng 2**.
- **Lời dẫn (Narration):**
  > "Trong truyền thống chùa Việt thế kỷ mười bảy, người có công lớn xây dựng hoặc tu sửa chùa gọi là hậu Phật. [F-08] Trong truyền thống ấy, người có công với chùa có thể được tạc tượng để thờ và tưởng niệm. [F-08] Pho tượng này vốn được thờ tại chùa Mật Sơn ở Thanh Hóa, trước khi chuyển về Bảo tàng Mỹ thuật Việt Nam năm một nghìn chín trăm chín mươi hai. [F-02] Pho tượng Trịnh Thị Ngọc Trúc vì thế mang một ý nghĩa đặc biệt: hình tượng một Hoàng hậu được lưu giữ trong không gian thờ tự Phật giáo." [I-01]

---

### Phân đoạn 5: A New Way to See (`1:48 – 2:00`)

#### Beat `B09` (`1:48 – 1:55`) — Kết thúc tổng hợp, trả người xem về với pho tượng
- **Tín hiệu hình ảnh (Visual Cue):** Giữ toàn cảnh `VA-01` đẩy zoom rất êm vào gương mặt và tư thế tọa thiền.
- **Tín hiệu âm thanh (Audio Cue):** Rút nhạc nền xuống nhẹ nhàng để lời kết có không gian lắng đọng.
- **Lời dẫn (Narration):**
  > "Một pho tượng, hai thế giới tưởng như khác biệt. [I-01] Nhưng chính sự hiện diện của cả hai mới là điều khiến pho tượng này đáng để dừng lại và nhìn lâu hơn. [I-01, I-02] Ở quê bạn, có ngôi chùa nào còn giữ một pho tượng cổ như thế không? Follow để cùng xem cổ vật tiếp theo." [CH-12, D-062, D-066]

#### Beat `B10` (`1:55 – 2:00`) — Thẻ hồ sơ bảo tàng 2 lớp (`FX-21`)
- **Tín hiệu hình ảnh (Visual Cue):** Hiện thẻ hồ sơ bảo tàng 2 lớp `end-card` (`VA-05`) trên nền tối `#111215`: Lớp trên ghi *Tượng Hoàng hậu Trịnh Thị Ngọc Trúc · Gỗ mít sơn son thếp vàng · Cao 111 cm · Bảo tàng Mỹ thuật Việt Nam (Gốc chùa Mật Sơn)*; đường kẻ mảnh tách lớp dưới ghi *Nghiên cứu & biên tập: Objects of Asia* và *Giọng đọc: AI voice* (`CH-9`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhạc nền êm rút dần và tắt sạch hiệu ứng SFX ở thẻ hồ sơ `end-card` theo chỉ đạo của Owner.
- **Lời dẫn (Narration):**
  *(Không lời — giữ thẻ hồ sơ để người xem đọc trọn thông tin bảo tàng).*

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` Pass Log ghi đủ các lượt viết A, B, C và Revision 0.2 (`322` $\rightarrow$ `298` $\rightarrow$ `282` $\rightarrow$ `266 từ`).
- [x] `[QG5-CRIT-2]` Thời lượng mục tiêu `120 giây` kiểm chứng bằng nghe bản thu và xem trên điện thoại (`05b`).
- [x] `[QG5-CRIT-3]` 100% câu khẳng định dữ kiện mang mã `[F-n]`, `[I-n]`, `[H-n]` khớp với [`02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md).
- [x] `[QG5-CRIT-4]` Không suy diễn tâm lý hay bịa thoại `[RED-03]`, không dùng từ cảm tính chưa có căn cứ.
- [x] `[QG5-CRIT-5]` Đã cập nhật đồng bộ [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md).
- [x] `[QG5-CRIT-6]` Đã chốt **Mở đầu A** theo chỉ đạo của Owner.
