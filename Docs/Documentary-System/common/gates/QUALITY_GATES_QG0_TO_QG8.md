# Quy chuẩn 9 Cổng Kiểm Định Chất Lượng (Quality Gates QG-0 đến QG-8)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)).

---

## 1. Nguyên tắc vận hành cổng

1. **Tuần tự và không nhảy cóc:** Mọi sản phẩm trung gian (artifact) phải vượt qua cổng tương ứng trước khi chuyển giao sang tầng tiếp theo.
2. **Ba trạng thái đánh giá:**
   - 🟢 `PASS`: Đạt toàn bộ tiêu chí cốt lõi, không có vi phạm nghiêm trọng; được phép chuyển sang tầng kế tiếp.
   - 🟡 `REVISE`: Có điểm chưa đạt hoặc cần làm rõ nhưng cơ sở nền tảng còn vững; cần bổ sung/chỉnh sửa tại chỗ rồi kiểm tra lại.
   - 🔴 `BLOCKED`: Vi phạm nguyên tắc bất biến (vi phạm hiến pháp ngách, thiếu bằng chứng xác thực, hổng cấu trúc dẫn dắt); đình chỉ công việc và kích hoạt cơ chế quay lui (Backtrack).
3. **Ba cổng cứng của người phụ trách (Human Gates - HG) & Kỷ luật D-053:**
   Để bảo vệ thời gian của người phụ trách dự án (Owner) và đảm bảo chất lượng tác phẩm, có 3 cổng phê duyệt trực tiếp:
   - 🔴 **HG-1 (tại Cổng QG-3):** Duyệt Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi viết bất kỳ câu thoại kịch bản nào.
   - 🔴 **HG-2 (sau Cổng QG-7):** Duyệt **Gói Tiền kỳ hoàn chỉnh** gồm Kịch bản thoại, Bảng phân cảnh hình ảnh (`06_VISUAL_STORYBOARD.md`), Kế hoạch âm thanh (`06b_AUDIO_DESIGN.md`) và Tệp âm thanh đọc thử phối nháp (`audio_dry_run`).
     > **Quy tắc D-053:** Owner chỉ duyệt `HG-2` **sau khi Hội đồng phản biện 5 vai độc lập ở Tầng 7 (`QG-7`) đã thẩm tra và chấm PASS** (sạch lỗi dữ kiện, không vi phạm bản quyền, nhịp kịch bản vững vàng). Tuyệt đối không trình Owner duyệt sản phẩm chưa qua phản biện độc lập.
   - 🔴 **HG-3 (tại Cổng QG-8):** Nghiệm thu bản dựng video hoàn chỉnh (`.mp4`) trên thiết bị di động thật và duyệt gói xuất bản trước khi đăng bài công khai.
4. **Cơ chế quay lui (Backtrack) & Quy tắc Reset trạng thái:**
   - Khi phát hiện lỗ hổng ở tầng sau, quy trình **không được phép tự ý bịa chi tiết hoặc vá víu cục bộ**; bắt buộc phải quay lui về đúng tầng sinh ra dữ liệu đó:
     - Thiếu dữ kiện / nguồn không chắc chắn $\rightarrow$ Quay lui về **Tầng 2 (QG-2)** để cập nhật Sổ bằng chứng.
     - Xung đột góc nhìn biên tập $\rightarrow$ Quay lui về **Tầng 1 (QG-1)**.
     - Hỏng nhịp / vỡ cảm xúc / thừa beat $\rightarrow$ Quay lui về **Tầng 4 (QG-4)** hoặc **Tầng 3 (QG-3)**.
     - Kịch bản thoại lệch nhịp hình ảnh $\rightarrow$ Quay lui về **Tầng 5 (QG-5)** để nén lại từ ngữ.
     - Lỗi phân cảnh hoặc xung đột kỹ thuật dựng $\rightarrow$ Quay lui về **Tầng 6 (QG-6)**.
   - **Quy tắc Reset trạng thái:** Khi kích hoạt Backtrack về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.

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
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md` và thư mục `Evidence/` của ngách (`Docs/Niches/<niche>/Evidence/`).
- **Tiêu chuẩn kiểm tra:**
  1. Phân loại minh bạch 100% tuyên bố thành 4 nhóm:
     - `F-n` (Fact): Dữ kiện có nguồn sơ cấp/thứ cấp uy tín xác nhận (tài liệu lưu trữ, nhân chứng, hồ sơ học thuật...).
     - `I-n` (Interpretation): Nhận định, suy luận chuyên gia (ghi rõ ai suy luận).
     - `H-n` (Hypothesis): Giả thuyết lịch sử/khoa học còn tranh cãi (nêu đủ 2 chiều).
     - `U-n` (Unverified/Myth): Giai thoại truyền miệng, đồn đoán (bắt buộc nêu rõ, không đánh tráo thành dữ kiện).
  2. Mỗi mục `F-n` có trích dẫn nguồn cụ thể (tác giả, tài liệu lưu trữ, cơ quan phát hành, link hoặc vị trí trang).
  3. Đã tải hoặc lưu tài liệu gốc trong thư mục `Evidence/` của ngách.
- **Điều kiện PASS:** Không còn dữ kiện cốt lõi nào bị thả nổi hoặc gán nhầm Fact trong khi chỉ là giai thoại.

---

### Cổng QG-3: Cổng Bản Thiết kế Đạo diễn (Director Blueprint) — 🔴 HUMAN GATE 1
- **Tầng sở hữu:** Tầng 3 (Quy trình 2).
- **Hồ sơ đầu ra:** `03_DIRECTOR_BLUEPRINT.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Có đủ 6 module đạo diễn chuyên sâu:
     - Module 1: Ý niệm cốt lõi & Câu hỏi kịch tính (Central Idea & Dramatic Question).
     - Module 2: Chuyển hóa khán giả & Cung bậc cảm xúc (Audience Transformation & Emotional Arc).
     - Module 3: Kiến trúc phơi bày thông tin (Information Release Architecture).
     - Module 4: Ngữ pháp thị giác & Bảng màu (Visual Grammar & Palette).
     - Module 5: Ngữ pháp âm thanh & Bản đồ khoảng lặng (Audio Grammar & Silence Mapping).
     - Module 6: Góc nhìn tác giả & Điểm neo giác quan (Authorial Perspective & Sensory Anchors).
  2. Bản thiết kế hướng tới trải nghiệm tối ưu của người xem, không chịu giới hạn ép buộc bởi công cụ có sẵn ("không bóp cổ đạo diễn").
  3. Tuyệt đối không chứa kịch bản lời thoại chi tiết.
- **Điều kiện PASS:** Người phụ trách dự án (Owner) trực tiếp xem xét và phê duyệt (🔴 HG-1).

---

### Cổng QG-4: Cổng Cấu trúc Chuyện kể (Story Architecture)
- **Tầng sở hữu:** Tầng 4 (Quy trình 2).
- **Hồ sơ đầu ra:** `04_STORY_ARCHITECTURE.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Bản dài (`long`): Có bản đồ phân đoạn (Sequence Map 3 hồi / 5 phân đoạn); có Beat Sheet chỉ rõ chức năng tâm lý và mã bằng chứng cho từng beat.
  2. Bản ngắn (`short`): Có cấu trúc 4 bước (Hook 0-3s, Context 3-15s, Twist 15-45s, Loop/Outro 45-60s).
  3. Phân bổ thời lượng ước tính hợp lý, tạo độ dồn nén cảm xúc trước cao trào.
  4. Tuyệt đối không chứa câu thoại kịch bản hoàn chỉnh hoặc trích dẫn thoại.
- **Điều kiện PASS:** Chuỗi chuyển động tâm lý liền mạch, không có đoạn bị trùng lặp chức năng hoặc đứt gãy nhịp.

---

### Cổng QG-5: Cổng Kịch bản Hoàn chỉnh (Full Script & Voice Prep)
- **Tầng sở hữu:** Tầng 5 (Quy trình 2).
- **Hồ sơ đầu ra:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Kịch bản trải qua đủ 3 lượt viết độc lập:
     - Pass A: Dựng khung cấu trúc (Structural Pass - khớp 100% Beat Sheet).
     - Pass B: Thổi hồn điện ảnh & cảm xúc tự sự (Narrative Pass).
     - Pass C: Nén từ ngữ, tối ưu cho tai nghe (Compression & Spoken Word Pass).
  2. Tốc độ đọc (WPM) nằm trong ngưỡng chuẩn của ngách.
  3. Mọi dữ kiện trong kịch bản đều có mã tham chiếu ngược về Sổ bằng chứng (`[F-n]`, `[I-n]`...).
  4. Tệp `05b_VOICE_PRODUCTION.md` có đủ cấu hình giọng, từ điển phiên âm chuẩn hóa cho mọi danh từ riêng, và xuất tệp âm thanh đọc thử (`audio_dry_run`).
- **Điều kiện PASS:** Kịch bản đọc thành tiếng mượt mà, ngôn ngữ tự nhiên, khớp 100% bằng chứng.

---

### Cổng QG-6: Cổng Phân cảnh Hình & Âm (Storyboard & Audio Design Plan)
- **Tầng sở hữu:** Tầng 6 (Quy trình 2).
- **Hồ sơ đầu ra:** `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Bảng phân cảnh điền đủ 10 trường thông tin cho từng shot: loại cú máy, chuyển động máy, ẩn dụ thị giác, tư liệu nguồn hoặc quy chuẩn yêu cầu sản xuất mới (Spec mới), không khí ánh sáng, chuyển cảnh và vùng an toàn 9:16 (Vertical Safe Zone).
  2. Thiết kế âm thanh 4 lớp (VO, BGM, Ambience/Room Tone, SFX); các khoảng lặng duy trì lớp Room Tone (-36 dB), tránh Dead Air; chuẩn mastering -14 LUFS.
  3. Không có tình trạng "hình minh họa câu chữ hời hợt"; hình ảnh và âm thanh bổ trợ nghĩa độc lập cho lời kể.
- **Điều kiện PASS:** Đạt đủ các tiêu chuẩn hình/âm, sẵn sàng chuyển sang Hội đồng 5 vai ở Tầng 7 thẩm định phản biện.

---

### Cổng QG-7: Cổng Kiểm duyệt Phản biện 5 Vai (5-Role Independent Review) $\rightarrow$ 🔴 HUMAN GATE 2
- **Tầng sở hữu:** Tầng 7 (Quy trình 3).
- **Hồ sơ đầu ra:** `07_REVIEW_REPORT.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Có đủ 5 góc nhìn phản biện độc lập:
     - Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor).
     - Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic).
     - Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian).
     - Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability).
     - Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright).
  2. Mọi khuyết tật phát hiện đều được ghi đầy đủ 6 trường kèm Trade-off: `Vị trí`, `Mô tả lỗi & Cơ chế gốc`, `Hệ quả`, `Đề xuất xử lý`, `Đánh đổi (Trade-off)`, `Trạng thái`.
  3. Toàn bộ lỗi mức độ `Critical` và `Major` đã được xử lý xong; 100% tư liệu hình ảnh và âm thanh hợp lệ bản quyền.
- **Điều kiện PASS:** Hội đồng 5 vai ký PASS `QG-7`.
- **Bàn giao Cổng cứng:** Sau khi `QG-7` PASS, toàn bộ Gói Tiền kỳ (Kịch bản, Storyboard, Bản phối âm đọc thử nháp) được trình nộp cho Owner xem xét và ký duyệt **🔴 HUMAN GATE 2 (HG-2)** trước khi bộ phận sản xuất kỹ thuật tiến hành thu âm chính thức và dựng bản hoàn chỉnh trên `vidkit`.

---

### Cổng QG-8: Cổng Kiểm định Bản dựng Cuối & Xuất bản (Final QC & Deliverables) — 🔴 HUMAN GATE 3
- **Tầng sở hữu:** Tầng 8 (Quy trình 3).
- **Hồ sơ đầu ra:** `[format]/[lang]/08_FINAL_QC.md`, tệp video hoàn chỉnh (`produce/final_render.mp4`) và `publish/Publish-Pack.md`.
- **Tiêu chuẩn kiểm tra:**
  1. Video render sắc nét, không drop frame, đúng tỷ lệ khung hình (16:9 hoặc 9:16).
  2. Phụ đề chính xác từng chữ, nằm trọn trong vùng an toàn (Safe Zone).
  3. Âm thanh đạt chuẩn: Master -14 LUFS (±1.0 LUFS), True Peak $\le$ -1.0 dBFS, cân bằng giọng đọc - BGM - Ambience - SFX.
  4. Gói xuất bản hoàn chỉnh: Tiêu đề thu hút, mô tả có trích dẫn nguồn, bình luận ghim nguồn theo D-053, ảnh đại diện chuẩn thị giác.
- **Điều kiện PASS:** Người phụ trách dự án (Owner) xem bản dựng cuối trên điện thoại thật và phê duyệt xuất bản công khai (🔴 HG-3).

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
| **QG-6** | Phân cảnh Hình & Âm | 6 | Đạo diễn hình ảnh & Âm thanh | — | Điều chỉnh storyboard và kế hoạch âm thanh |
| **QG-7** | Phản biện Độc lập 5 Vai | 7 | Hội đồng Phản biện (5 vai) | 🔴 **HG-2 (sau QG-7)** | Backtrack về đúng tầng gây lỗi; Owner chỉ duyệt HG-2 khi QG-7 PASS |
| **QG-8** | Kiểm định Bản dựng Cuối | 8 | Quản đốc Sản xuất & QA | 🔴 **HG-3** | Dựng lại bản sửa lỗi trước khi đăng |
