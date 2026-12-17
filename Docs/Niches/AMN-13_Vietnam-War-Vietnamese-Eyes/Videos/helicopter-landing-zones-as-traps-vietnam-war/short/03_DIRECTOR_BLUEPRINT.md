# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** How Landing Zones Became Traps for Helicopters in the Vietnam War (`helicopter-landing-zones-as-traps-vietnam-war`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`]
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-17 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Draft [`🟡 Draft` / `REVISE` / `HOLD` / `PIVOT` / `BLOCKED` / `🟡 Chờ Owner duyệt (HG-1)` / `🟢 Owner đã duyệt (HG-1)`]

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** [Tóm tắt hướng đề xuất từ Module 1]
- **Điều kiện đầu vào:** [Phiên bản `01`, `02`, kết quả QG-1/2, điều kiện còn áp dụng và phạm vi cho phép]
- **Ràng buộc định dạng & ngách:** [Nguồn, vùng an toàn, thời lượng dự kiến và yêu cầu đã được duyệt]
- **Phụ thuộc trọng yếu:** [Tham chiếu các hàng Module 4 cần quyết định hoặc `[TECH-REQUEST]`]

## 2. Trục Nội dung & Điểm tựa

<!-- Trường: Trục áp dụng (dẫn Layer 0) · Điểm tựa cụ thể · Quan hệ với câu chuyện và mã bằng chứng -->
### [Trục của ngách hoặc N/A có lý do]
- **Điểm tựa cụ thể:** [Người, nhóm, hiện vật, cơ chế, thí nghiệm hoặc chi tiết]
- **Quan hệ với câu chuyện và mã bằng chứng:** [Cách điểm tựa làm rõ chủ đề và bối cảnh cần thiết]

### Phần còn lại của mục

**`[HUM-SCHEMA]` (khi nhân vật có tên là trọng tâm):** [Vai trò, sự việc đã trải qua, hành động/quyết định, hệ quả, tiếng nói đã xác minh và mã nguồn. Dùng `UNKNOWN` hoặc `N/A` đúng nghĩa. Với điểm tựa phi nhân vật, ghi lý do áp dụng hoặc không áp dụng hồ sơ.]

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo của video:** [Dẫn mục đã duyệt của Layer 0 cho lời hứa, thế giới quan, giọng kể, quan hệ với khán giả, cảm xúc, lối kể, hình, âm, triết lý nhịp và những lối kể ngách tránh. Nêu lựa chọn giữ và điều chỉnh. Ghi chiều chưa có quy định.]
- **Trình tự khám phá:** [Phân biệt cấu trúc tri thức nội bộ và thứ tự khán giả tiếp cận; khi nào mô hình hình thành và vì sao. Không ép bí ẩn, không chậm thông tin an toàn, không giả vờ khám phá.]
- **Narrative Engine & câu hỏi trung tâm:** [Kế thừa Tầng 1, liên kết điểm tựa và điều khán giả sẽ hiểu, cảm nhận hoặc có thể tự giải thích]
- **Hai engine & payoff thưởng thức:** [Knowledge Engine kế thừa; Entertainment Engine phù hợp ngách và nguyên liệu cụ thể; Narrative Engine nối hai phần. Nêu điều thích thú ở hành trình, không lặp khẩu hiệu. Không mặc định người dẫn hài ở ngách khác.]
- **Kết quả nhận thức (`Supported Payoff / Final Understanding`):** [Giá trị và mã chứng cứ, kể cả câu hỏi vẫn còn bỏ ngỏ có căn cứ]
- **Hướng đề xuất & đánh đổi:** [So sánh các hướng khả thi khi có đánh đổi trọng yếu về trải nghiệm, bản sắc, chứng cứ, hình và công sức. Nếu chỉ một hướng phù hợp, ghi lý do.]
- **Dấu ấn & biến thể:** [Kỹ thuật nhận diện cần giữ, lựa chọn riêng của chủ đề, đối chiếu tác phẩm cùng ngách nếu có]

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging và cửa mở (`Audience-First` — `D-233`):** [Phương án theo cặp `Title + Thumbnail/0–3 s` cho bề mặt chính/phụ (`Search / Browse / Shorts`), lời hứa có căn cứ (không dùng tên tập nội bộ/hứa lố `Every / NO AI / real footage`), điều hình/âm đầu tiên truyền tải và mốc `Payoff` tương ứng. Giữ `PACKAGING-EVIDENCE-COMPATIBLE` đến khi Owner duyệt và ghi `PACKAGING-LOCKED`.]
- **Nhịp & cầu nối độc lập:** [Hướng nhịp, bối cảnh học trước khi cần và giới hạn trùng lặp nếu là series]
- **Kết & hành động sau câu chuyện:** [CTA, cầu nối tập sau hoặc chủ ý bỏ qua, vị trí và lý do]

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

<!-- Trường: Chặng · Người xem học gì và vì sao quan trọng · Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp · Bằng chứng và cấp thông tin -->
#### [Chặng chủ đạo]
- **Người xem học gì và vì sao quan trọng:** [Điều đã hiểu, thời điểm cấp bối cảnh]
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** [Thay đổi kỳ vọng/cảm xúc và chất liệu tạo thưởng thức hoặc payoff khi phù hợp; không buộc mỗi chặng có twist/joke]
- **Bằng chứng và cấp thông tin:** [Mã nguồn, thiết yếu / bổ trợ / mở rộng]

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác:** [Khung hình, motif, đồ họa, bảng màu và dụng ý; khám phá bằng hình, visual comedy/callback nếu hợp ngách, không chỉ minh họa lời]
- **Điểm nhìn thấy được:**

<!-- Trường: Khám phá, giải thích hoặc chuyển biến · Hình cần thấy, loại thể hiện và mã claim/asset · Sẵn sàng / quyền / nhãn công khai · Tầng phụ trách, năng lực và phương án dự phòng -->
#### [Payoff]
- **Hình cần thấy, loại thể hiện và mã claim/asset:** [Trực tiếp / so sánh / bối cảnh / phục dựng / đồ họa]
- **Sẵn sàng / quyền / nhãn công khai:** [Đã có và đã duyệt / đồ họa dự kiến / năng lực chưa xác minh]
- **Tầng phụ trách, năng lực và phương án dự phòng:** [Bước xác minh, `[TECH-REQUEST]` nếu cần, cách thay thế trung thực]

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe:** [Giọng, nhạc, môi trường, âm thanh thiết kế theo chặng. Phân biệt tư liệu âm thanh xác thực với minh họa hoặc âm tổng hợp.]
- **Silence Map:** [Vị trí và chức năng khoảng lặng nếu có, hoặc chủ ý không dùng; anticipation/reveal/reaction nếu hợp ý đồ, không quota. Bàn giao cue và đo âm lượng ở tầng sau.]

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & nguyên liệu:** [Quy tắc ngách, `SF-n` phù hợp, giới hạn và cách ghi nguồn cho người xem]
- **Audience Contract:** [Kiến thức nền, ngôn ngữ, chức năng thuật ngữ, vùng địa lý xuất hiện dần và tín hiệu hình/âm cần bàn giao]

## 4. QG-3 & 🔴 HG-1

Dùng bảng ACCEPTANCE gốc trong `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md`. Ghi kết quả và bằng chứng riêng cho mỗi mã. Giữ mục 8 chờ cho đến khi có quyết định thực tế.

<!-- Trường: Mã · Kết quả và bằng chứng tại Blueprint -->
- **`[QG3-CRIT-1]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-2]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-3]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-4]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-5]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-6]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-7]`:** [Kết quả, tham chiếu]
- **`[QG3-CRIT-8]`:** ⚪ Pending — chờ quyết định của Owner

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** [Chờ Owner]
- **Hướng được duyệt, phiên bản và điều kiện:** [Chờ Owner]
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** [Lời hứa được duyệt, tầng/biến thể bị tác động]
