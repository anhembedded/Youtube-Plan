# Quy chuẩn 9 Cổng Kiểm Định Chất Lượng (Quality Gates QG-0 đến QG-8)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)).

---

## 1. Nguyên tắc vận hành cổng

1. **Tuần tự và không nhảy cóc:** Mọi sản phẩm trung gian (artifact) phải vượt qua cổng tương ứng trước khi chuyển giao sang tầng tiếp theo.
2. **Ba trạng thái đánh giá:**
   - 🟢 `PASS`: Đạt toàn bộ tiêu chí cốt lõi, không có vi phạm nghiêm trọng; được phép chuyển sang tầng kế tiếp.
   - 🟡 `REVISE`: Có điểm chưa đạt hoặc cần làm rõ nhưng cơ sở nền tảng còn vững; cần bổ sung/chỉnh sửa tại chỗ rồi kiểm tra lại.
   - 🔴 `BLOCKED`: Vi phạm nguyên tắc bất biến (vi phạm hiến pháp ngách, thiếu bằng chứng xác thực, hổng cấu trúc dẫn dắt); đình chỉ công việc và kích hoạt cơ chế quay lui (Backtrack).
3. **Cổng cứng của người phụ trách (Human Gates - HG):**
   Có 3 cổng bắt buộc người phụ trách dự án trực tiếp duyệt trước khi tiêu hao thời gian và chi phí sản xuất:
   - 🔴 **HG-1 (tại Cổng QG-3):** Duyệt bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi viết bất kỳ câu thoại kịch bản nào.
   - 🔴 **HG-2 (tại Cổng QG-6):** Duyệt kịch bản đọc to kèm bảng phân cảnh hình ảnh (`06_VISUAL_STORYBOARD.md`) và thiết kế âm thanh (`06b_AUDIO_DESIGN.md`) trước khi thu giọng chính thức hoặc dựng bản đầy đủ.
   - 🔴 **HG-3 (tại Cổng QG-8):** Nghiệm thu bản dựng video hoàn chỉnh (`.mp4`) và gói xuất bản trước khi đăng bài công khai.
4. **Cơ chế quay lui (Backtrack):**
   - Khi tầng sau phát hiện thiếu sót của tầng trước (ví dụ: Tầng 5 viết kịch bản phát hiện thiếu dữ kiện về bối cảnh; Tầng 7 phản biện phát hiện nhịp phim bị lê thê), quy trình **không được phép tự ý bịa chi tiết hoặc vá víu cục bộ**.
   - Bắt buộc phải quay lui về đúng tầng sinh ra dữ liệu đó để cập nhật:
     - Thiếu dữ kiện / nguồn không chắc $\rightarrow$ Quay lui về **Tầng 2 (QG-2)** để bổ sung vào sổ bằng chứng.
     - Xung đột góc nhìn biên tập $\rightarrow$ Quay lui về **Tầng 1 (QG-1)**.
     - Hỏng nhịp / vỡ cảm xúc / thừa beat $\rightarrow$ Quay lui về **Tầng 4 (QG-4)** hoặc **Tầng 3 (QG-3)**.

---

## 2. Danh mục 9 Cổng kiểm định chi tiết

### Cổng QG-0: Cổng Thẩm định Đề tài & Bản sắc Ngách (Topic & Niche Fit)
- **Tầng sở hữu:** Tầng 0 (Hiến pháp & Luật Ngách).
- **Vị trí tệp:** Đề tài trong `topic-pool/Topic-Pool.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Đề tài có phù hợp với phạm vi, sứ mệnh và đối tượng khán giả của ngách (`00_PROJECT_CONSTITUTION`) hay không?
  2. Đề tài có nguồn tư liệu sơ cấp / thứ cấp khả thi (hồ sơ lưu trữ, nhân chứng, hồi ký, tài liệu giải mật, nghiên cứu học thuật hoặc hiện vật lịch sử) theo tiêu chuẩn bằng chứng (`02_EVIDENCE_RULES`) hay không?
  3. Có điểm chạm cảm xúc, góc khuất chưa kể hoặc giá trị tri thức mới mẻ đối với khán giả không?
- **Điều kiện PASS:** Đáp ứng đủ 3 tiêu chí; được chọn vào kế hoạch sản xuất.

---

### Cổng QG-1: Cổng Định hướng Biên tập (Editorial Direction)
- **Tầng sở hữu:** Tầng 1 (Quy trình 1).
- **Hồ sơ đầu ra:** `01_EDITORIAL_DIRECTION.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Xác định rõ ràng câu hỏi trọng tâm (Central Thesis) hoặc nghịch lý dẫn chuyện.
  2. Có tuyên bố góc nhìn (Editorial Angle) độc đáo, không sao chép lối mòn của các kênh khác.
  3. Xác định rõ đối tượng khán giả mục tiêu của tập phim và cảm xúc đọng lại sau cùng (Takeaway Insight).
- **Điều kiện PASS:** Luận điểm rõ ràng, sắc nét, không chung chung; phù hợp triết lý biên tập của ngách (`01_EDITORIAL_RULES`).

---

### Cổng QG-2: Cổng Sổ Bằng chứng & Hồ sơ Nguồn (Evidence Ledger & Source Dossier)
- **Tầng sở hữu:** Tầng 2 (Quy trình 1).
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md` và thư mục `evidence/`.
- **Tiêu chuẩn kiểm tra:**
  1. Phân loại minh bạch 100% tuyên bố thành 4 nhóm:
     - `F-n` (Fact): Dữ kiện có nguồn sơ cấp/thứ cấp uy tín xác nhận (tài liệu lưu trữ, nhân chứng, hồ sơ học thuật...).
     - `I-n` (Interpretation): Nhận định, suy luận chuyên gia (ghi rõ ai suy luận).
     - `H-n` (Hypothesis): Giả thuyết lịch sử/khoa học còn tranh cãi (nêu đủ 2 chiều).
     - `U-n` (Unverified/Myth): Giai thoại truyền miệng, đồn đoán (bắt buộc nêu rõ, không đánh tráo thành dữ kiện).
  2. Mỗi mục `F-n` có trích dẫn nguồn cụ thể (tác giả, tài liệu lưu trữ, cơ quan phát hành, link hoặc vị trí trang).
  3. Đã tải hoặc lưu tài liệu gốc trong thư mục `evidence/`.
- **Điều kiện PASS:** Không còn dữ kiện cốt lõi nào bị thả nổi hoặc gán nhầm Fact trong khi chỉ là giai thoại.

---

### Cổng QG-3: Cổng Bản Thiết kế Đạo diễn (Director Blueprint) — 🔴 HUMAN GATE 1
- **Tầng sở hữu:** Tầng 3 (Quy trình 2).
- **Hồ sơ đầu ra:** `03_DIRECTOR_BLUEPRINT.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Có đủ 6 module đạo diễn chuyên sâu:
     - Module 1: Câu hỏi kịch tính trung tâm (Core Dramatic Question).
     - Module 2: Cung bậc cảm xúc của người xem (Emotional Arc).
     - Module 3: Ngữ pháp thị giác (Visual Grammar & Palette).
     - Module 4: Ngữ pháp âm thanh & khoảng lặng (Audio Grammar & Silence).
     - Module 5: Nhịp điệu và quán tính dẫn chuyện (Pacing & Momentum).
     - Module 6: Điểm neo giác quan (Sensory Anchors).
  2. Bản thiết kế hướng tới trải nghiệm tối ưu của người xem, không chịu giới hạn ép buộc bởi công cụ có sẵn ("không bóp cổ đạo diễn").
- **Điều kiện PASS:** Người phụ trách dự án (Owner) trực tiếp xem xét và phê duyệt (🔴 HG-1).

---

### Cổng QG-4: Cổng Cấu trúc Chuyện kể (Story Architecture)
- **Tầng sở hữu:** Tầng 4 (Quy trình 2).
- **Hồ sơ đầu ra:** `04_STORY_ARCHITECTURE.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Bản dài (`long`): Có bản đồ phân đoạn (Sequence Map 3 hồi hoặc 5 đoạn) chi tiết; có Beat Sheet chỉ rõ chức năng tâm lý của từng beat.
  2. Bản ngắn (`short`): Có cấu trúc Hook (0-3s), Giữ chân (Retention Loop), Cú lật (Twist/Climax) và Đóng lại (Resolution Loop).
  3. Phân bổ thời lượng ước tính hợp lý, tạo độ dồn nén cảm xúc trước cao trào.
- **Điều kiện PASS:** Chuỗi chuyển động tâm lý liền mạch, không có đoạn bị trùng lặp chức năng hoặc đứt gãy nhịp.

---

### Cổng QG-5: Cổng Kịch bản Hoàn chỉnh (Full Script & Voice Prep)
- **Tầng sở hữu:** Tầng 5 (Quy trình 2).
- **Hồ sơ đầu ra:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Kịch bản trải qua đủ 3 lượt viết:
     - Lượt 1: Dựng khung cấu trúc (Structural Pass).
     - Lượt 2: Thổi hồn tự sự và chất liệu điện ảnh (Narrative Pass).
     - Lượt 3: Nén từ ngữ, tối ưu cho tai nghe (Compression & Spoken Word Pass).
  2. Tốc độ đọc (WPM - Words Per Minute) nằm trong ngưỡng chuẩn của ngách.
  3. Mọi dữ kiện trong kịch bản đều có mã tham chiếu ngược về sổ bằng chứng (`F-n`, `I-n`...).
  4. Tệp `05b_VOICE_PRODUCTION.md` có đủ cấu hình giọng, từ điển phiên âm Hán-Việt/Anh và các điểm ngắt hơi/tốc độ.
- **Điều kiện PASS:** Kịch bản đọc thành tiếng mượt mà, ngôn ngữ tự nhiên, khớp 100% bằng chứng.

---

### Cổng QG-6: Cổng Phân cảnh Hình & Âm (Storyboard & Audio Design) — 🔴 HUMAN GATE 2
- **Tầng sở hữu:** Tầng 6 (Quy trình 2).
- **Hồ sơ đầu ra:** `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Bảng phân cảnh từng shot: loại cú máy, chuyển động hình, ẩn dụ thị giác, nguồn ảnh/video dự kiến.
  2. Thiết kế âm thanh: bản nhạc nền (BGM) cho từng đoạn, hiệu ứng âm thanh (SFX) nhấn nhá, các điểm im lặng chủ động (dưới 3 giây theo quy chuẩn nền tảng).
  3. Không có tình trạng "hình minh họa câu chữ hời hợt"; hình ảnh và âm thanh bổ trợ nghĩa độc lập cho lời kể.
- **Điều kiện PASS:** Người phụ trách dự án (Owner) trực tiếp nghe bản đọc thử và xem bảng phân cảnh, đồng ý bấm nút chuyển sang khâu sản xuất thực tế (🔴 HG-2).

---

### Cổng QG-7: Cổng Kiểm duyệt Phản biện 5 Vai (5-Role Independent Review)
- **Tầng sở hữu:** Tầng 7 (Quy trình 3).
- **Hồ sơ đầu ra:** `07_REVIEW_REPORT.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Có đủ 5 góc nhìn phản biện độc lập:
     - Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor).
     - Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic).
     - Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian).
     - Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability).
     - Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright).
  2. Mọi khuyết tật phát hiện đều được ghi đầy đủ 6 trường: `Vị trí`, `Mô tả lỗi`, `Cơ chế gốc`, `Hệ quả`, `Đề xuất xử lý`, `Đánh đổi (Trade-off)`.
  3. Không có vi phạm bản quyền hay bản quyền mập mờ (tuân thủ nguyên tắc cờ đỏ pháp lý).
- **Điều kiện PASS:** Toàn bộ lỗi mức độ `Critical` và `Major` đã được giải quyết hoặc có quyết định thỏa hiệp được ghi nhận.

---

### Cổng QG-8: Cổng Kiểm định Bản dựng Cuối & Xuất bản (Final QC & Deliverables) — 🔴 HUMAN GATE 3
- **Tầng sở hữu:** Tầng 8 (Quy trình 3).
- **Hồ sơ đầu ra:** `08_FINAL_QC.md`, tệp video hoàn chỉnh (`.mp4`) và `Publish-Pack.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Video render sắc nét, không vỡ hạt, đúng tỉ lệ khung hình (16:9 cho bản dài, 9:16 cho bản ngắn).
  2. Phụ đề chính xác từng chữ, không bị che bởi giao diện người dùng của nền tảng (nằm trong Safe Zone).
  3. Âm thanh cân bằng hoàn hảo: giọng đọc rõ ràng, nhạc nền không lấn át, SFX tự nhiên.
  4. Gói xuất bản hoàn chỉnh: Tiêu đề thu hút, mô tả có nguồn tham khảo và từ khóa, ảnh đại diện (Thumbnail/Cover) chuẩn thị giác ngách.
- **Điều kiện PASS:** Người phụ trách dự án (Owner) xem bản dựng cuối trên thiết bị thật (điện thoại/màn hình) và phê duyệt xuất bản công khai (🔴 HG-3).

---

## 3. Ma trận Tổng hợp Cổng & Hành động

| Cổng | Tên cổng | Tầng | Trách nhiệm chính | Cổng cứng (HG) | Hành động khi BLOCKED |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | 0 | Biên tập viên / Niche Lead | — | Loại bỏ đề tài khỏi danh sách sản xuất |
| **QG-1** | Định hướng Biên tập | 1 | Biên tập viên chính | — | Định nghĩa lại câu hỏi trọng tâm |
| **QG-2** | Sổ Bằng chứng & Hồ sơ Nguồn | 2 | Chuyên viên Nghiên cứu | — | Bổ sung nguồn sơ cấp hoặc hạ bậc Fact |
| **QG-3** | Bản Thiết kế Đạo diễn | 3 | Đạo diễn / Giám đốc Sáng tạo | 🔴 **HG-1** | Làm lại thiết kế cảm xúc và ngữ pháp |
| **QG-4** | Cấu trúc Chuyện kể | 4 | Nhà biên kịch / Cấu trúc | — | Sắp xếp lại nhịp và cấu trúc sequence |
| **QG-5** | Kịch bản Hoàn chỉnh | 5 | Biên kịch / Giọng đọc | — | Viết lại kịch bản / Backtrack về QG-2 nếu thiếu tin |
| **QG-6** | Phân cảnh Hình & Âm | 6 | Đạo diễn hình ảnh & Âm thanh | 🔴 **HG-2** | Đổi phương án hình ảnh / BGM |
| **QG-7** | Phản biện Độc lập 5 Vai | 7 | Hội đồng Phản biện (5 vai) | — | Backtrack về đúng tầng gây lỗi |
| **QG-8** | Kiểm định Bản dựng Cuối | 8 | Quản đốc Sản xuất & QA | 🔴 **HG-3** | Dựng lại bản sửa lỗi trước khi đăng |
