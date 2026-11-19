# WORKFLOW-07 — Thẩm định Phản biện Độc lập 5 Vai (Five-Role Editorial Review)

- **Tầng:** Tầng 7 (Quy trình 3: Sản xuất & Kiểm định)
- **Cổng chất lượng:** `QG-7` (Hội đồng Phản biện Độc lập) $\rightarrow$ 🔴 **HUMAN GATE 2 (Owner Duyệt Gói Tiền kỳ)**
- **Sản phẩm bàn giao:** `[format]/07_REVIEW_REPORT.md` (trong đó `[format]` là `long` hoặc `short`)
- **Mẫu hồ sơ:** [07_REVIEW_REPORT.template.md](../../artifact-templates/07_REVIEW_REPORT.template.md)
- **Căn cứ kiến trúc:** [D-141](../../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)

---

## 1. Role (Vai trò Sở hữu)
- **Hội đồng Phản biện Độc lập (Independent Review Board / Adversarial QA Panel).**
- Đóng vai trò là "lực lượng phản biện đối lập" độc lập hoàn toàn với người trực tiếp biên kịch và thiết kế, nhằm soi chiếu tác phẩm dưới 5 lăng kính chuyên môn khắt khe nhất trước khi tiến hành sản xuất kỹ thuật nặng.

---

## 2. Objective (Mục tiêu Cốt lõi)
- Đánh giá toàn diện Gói Tiền kỳ (Pre-production Package gồm: Bản thiết kế đạo diễn `03`, Cấu trúc phân đoạn `04`, Kịch bản `05` + Chỉ dẫn giọng đọc `05b`, Storyboard `06` + Thiết kế âm thanh `06b`) trước khi tiêu tốn thời gian và tài nguyên dựng video.
- Phản biện độc lập qua **5 vai chuyên môn độc lập**:
  1. *Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor).*
  2. *Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic).*
  3. *Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian).*
  4. *Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability Engineer).*
  5. *Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright Specialist).*
- Ghi nhận mọi khuyết tật theo cấu trúc chuẩn 6 trường kèm **Phân tích Đánh đổi (Trade-off Analysis)**.
- Đưa ra khuyến nghị quay lui (Backtrack) chính xác nếu phát hiện khuyết tật hệ thống.
- Đạt chuẩn Cổng `QG-7` và chuẩn bị hồ sơ trình nộp Owner phê duyệt Cổng cứng **🔴 HUMAN GATE 2 (HG-2)**.

---

## 3. Inputs (Đầu vào Bắt buộc)
1. Toàn bộ hồ sơ Quy trình 2 đã hoàn thành:
   - `03_DIRECTOR_BLUEPRINT.md` (Đã qua 🔴 HG-1).
   - `04_STORY_ARCHITECTURE.md` (Đã qua `QG-4`).
   - `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` (Đã qua `QG-5`).
   - `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md` (Đã qua `QG-6`).
2. Sổ bằng chứng `02_SOURCE_DOSSIER.md` và thư mục `evidence/`.
3. Bộ luật ngách Tầng 0 (`00_PROJECT_CONSTITUTION.md` đến `03_STYLE_GUIDE.md`).

---

## 4. Non-negotiable rules (Nguyên tắc Bất biến)
1. **Phản biện Độc lập Thực chất (Adversarial Discipline):** Tuyệt đối cấm người trực tiếp viết kịch bản hoặc vẽ Storyboard tự chấm điểm và duyệt cho chính mình. Người thẩm định phải đứng ở vị thế nghiêm khắc, tìm kiếm các điểm gãy, điểm vô lý và rủi ro tiềm ẩn.
2. **Chuẩn 6 Trường Bắt buộc kèm Phân tích Đánh đổi (Trade-off):** Mọi khuyết tật ghi nhận trong Bảng lỗi (Defect Log) bắt buộc phải có đủ 6 trường: `Vị trí`, `Mô tả lỗi & Cơ chế gốc`, `Hệ quả nếu giữ nguyên`, `Đề xuất xử lý`, `Đánh đổi (Trade-off) của việc sửa`, và `Trạng thái`. Cấm ghi nhận xét chung chung không có cơ chế và đề xuất giải pháp.
3. **Không thỏa hiệp với Lỗi Critical / Major:** Tác phẩm chỉ được cấp trạng thái `PASS` Cổng `QG-7` khi 100% lỗi nghiêm trọng (`Critical`) và lớn (`Major`) đã được khắc phục triệt để và được thẩm tra lại.
4. **Cổng cứng Owner bắt buộc (Human Gate 2):** Sau khi `QG-7` PASS, toàn bộ gói tiền kỳ phải dừng lại trình Owner ký duyệt **🔴 HG-2**. Cấm khâu sản xuất kỹ thuật tự ý thu âm chính thức hoặc dựng video khi chưa có sự đồng ý của Owner.
5. **Duyệt ở mức ý tưởng trước khi dựng (Owner, 2026-11-19):** storyboard và khung xem trước để Owner duyệt ý tưởng; hình có thể được tạo lại toàn bộ khi dựng. Trước khi dựng, Tầng 7 chỉ xét ý tưởng: mỗi shot nói gì và cho thấy gì, khẳng định so với nguồn, cách thể hiện nguồn, quyền sử dụng, chữ trên màn hình so với lời. Không ghi lỗi hay đòi sửa phần hoàn thiện kỹ thuật (tọa độ ô tô sáng, vị trí phụ đề và nhãn, vùng an toàn, mép cắt ảnh, khung xem trước cũ, thiết lập bản đồ hay hiệu ứng, chi tiết `scenes.json`): việc đó thuộc dựng và kiểm ở Tầng 8 (`review-video`).
6. **Không kiểm nhịp khi chưa có âm thanh (Owner, 2026-11-19):** khi chưa có tệp giọng, báo cáo không ghi lỗi về thời lượng (tràn cửa sổ beat, số từ trên phút, tổng thời lượng, ngân sách quãng nghỉ, lệch mốc giây); ghi là `chờ giọng`, không phải Major hay Minor và không chặn `QG-7`. Các luật về nội dung (lời nói gì, hình nói gì, nguồn, quyền, chữ trên màn hình so với lời) vẫn kiểm.

---

## 5. Tasks / Steps (Các Bước Thực hiện)

### Bước 1: Phản biện theo 5 Vai Độc lập
Hội đồng tiến hành rà soát song song qua 5 lăng kính:
1. **Fact & Evidence Auditor:** Đối chiếu từng dòng dữ kiện trong `05_SCRIPT` với `02_SOURCE_DOSSIER`. Kiểm tra xem có tình trạng "lạm phát sự thật" (biến giả thuyết thành sự thật khẳng định) không? Các con số, niên đại, địa danh có chuẩn xác 100% không?
2. **Narrative & Architecture Critic:** Kiểm tra nhịp điệu của phim. Cao trào nhận thức (Epiphany) có thực sự bùng nổ không? Có phân đoạn nào bị dài dòng, lặp lại chức năng tâm lý, hoặc gây tụt cảm xúc không?
3. **Director Vision Guardian:** So chiếu kịch bản và storyboard với Bản thiết kế đạo diễn `03`. Tác phẩm có giữ được câu hỏi kịch tính trung tâm và lăng kính tác giả không? Có bị sa đà vào việc minh họa câu chữ hời hợt không? Bản đồ khoảng lặng có được tôn trọng không?
4. **Production Viability Engineer:** Đánh giá tính khả thi kỹ thuật. Các phân cảnh đặc tả, chuyển động camera pan/zoom, đồ họa bản đồ có thực hiện được mượt mà trên `vidkit` không? Nếu khó, có giải pháp kỹ thuật nào thay thế mà không làm nghèo ý đồ đạo diễn không?
5. **Platform Policy & Copyright Specialist:** Quét toàn bộ hình ảnh và âm thanh trong Storyboard. Có tư liệu nào vướng bản quyền `Tier C` chưa được cấp phép không? Có nguy cơ vi phạm chính sách nội dung tái sử dụng (Reused Content) của YouTube/TikTok không?

### Bước 2: Lập Bảng Khuyết tật & Đề xuất Xử lý (Defect Log)
- Tổng hợp toàn bộ các vấn đề vào Bảng Defect Log trong `07_REVIEW_REPORT.md`.
- Xác định rõ mức độ: `Critical` (Chặn đứng, sai sự thật cốt lõi/vi phạm bản quyền), `Major` (Hỏng nhịp, mâu thuẫn phong cách), `Minor` (Lỗi chính tả, câu từ chưa mượt).
- Nêu rõ cơ chế gốc và phân tích đánh đổi (Trade-off): Việc sửa lỗi này sẽ tốn bao nhiêu thời gian, ảnh hưởng thế nào đến các cảnh xung quanh?

### Bước 3: Đánh giá Khuyến nghị Quay lui (Backtrack Recommendations)
- Nếu lỗi mang tính hệ thống (ví dụ: dữ kiện nền tảng bị sai, cấu trúc 3 hồi bị gãy):
  - Kích hoạt cơ chế quay lui chính thức về đúng tầng gây lỗi (`QG-2`, `QG-3`, `QG-4`, hoặc `QG-5`).
  - Đặt lại trạng thái của các tầng bị ảnh hưởng sang `🟡 Chờ sửa đổi`.

### Bước 4: Khắc phục Lỗi & Tái Thẩm tra
- Nhóm sáng tác tiến hành sửa chữa theo các đề xuất đã thống nhất.
- Hội đồng thẩm tra viên kiểm tra lại từng mục lỗi và chuyển trạng thái sang `🟢 Đã sửa`.

### Bước 5: Ra Phán quyết Cổng `QG-7`
- Đưa ra kết luận: `🟢 PASS`, `🟡 REVISE` (cần sửa thêm), hoặc `🔴 BLOCKED` (vi phạm nghiêm trọng).
- Khi đạt `🟢 PASS`, chuyển giao Gói Tiền kỳ hoàn chỉnh sang Cổng cứng của Owner.

### Bước 6: Trình nộp Owner Phê duyệt Cổng cứng (🔴 HUMAN GATE 2)
- Trình nộp báo cáo phản biện và gói hồ sơ tiền kỳ cho Owner.
- Owner xem xét, cho ý kiến chỉ đạo và ký duyệt `HG-2` trong `07_REVIEW_REPORT.md`.

---

## 6. Output format (Định dạng Sản phẩm Bàn giao)
Sản phẩm là tệp markdown hoàn chỉnh tại:
- `long/07_REVIEW_REPORT.md` (cho bản dài 16:9)
- `short/07_REVIEW_REPORT.md` (cho bản ngắn 9:16)
Tuân thủ đầy đủ cấu trúc tại [07_REVIEW_REPORT.template.md](../../artifact-templates/07_REVIEW_REPORT.template.md):
- Phần 1: Đánh giá chi tiết từ 5 vai phản biện độc lập.
- Phần 2: Bảng Tổng hợp Khuyết tật (Defect Log) chuẩn 6 trường kèm Trade-off.
- Phần 3: Khuyến nghị Quay lui (Backtrack).
- Phần 4: Quyết định Cổng `QG-7` và chữ ký duyệt 🔴 **HUMAN GATE 2** của Owner.

---

## 7. Acceptance criteria (Tiêu chí Nghiệm thu Cổng QG-7 & HG-2)
- [ ] Báo cáo ghi nhận đầy đủ đánh giá từ cả 5 vai phản biện độc lập, không bỏ sót vai nào.
- [ ] 100% khuyết tật được lập hồ sơ đầy đủ 6 trường kèm phân tích đánh đổi (Trade-off) rõ ràng.
- [ ] Không còn bất kỳ khuyết tật mức `Critical` hoặc `Major` nào ở trạng thái mở.
- [ ] 100% hình ảnh và tư liệu nghe nhìn dự kiến sử dụng đã được kiểm chứng bản quyền hợp lệ (`Tier B`: CC0 / Public Domain / Đã cấp phép).
- [ ] Hội đồng phản biện đã ký xác nhận đạt chuẩn Cổng `QG-7`.
- [ ] **Owner đã chính thức ký duyệt thông qua Cổng cứng 🔴 HUMAN GATE 2 (HG-2).**

---

## 8. Self-critique / Pre-gate checklist (Tự kiểm tra Trước cổng)
1. *Phiên phản biện này có thực sự gay gắt và độc lập không, hay chỉ là duyệt chiếu lệ cho xong quy trình?*
2. *Có bỏ lọt dữ kiện nào chưa được kiểm chứng chéo trong Sổ bằng chứng không?*
3. *Các đề xuất sửa chữa có làm phá vỡ tầm nhìn đạo diễn đã được duyệt ở HG-1 không?*
4. *Phân tích đánh đổi (Trade-off) có thực tế và khả thi trong giới hạn thời gian không?*

---

## 9. Handoff / Next layer & Backtrack (Chuyển giao Thuận & Cơ chế Quay lui)
- **Chuyển giao thuận (Forward):** Khi Owner ký duyệt PASS 🔴 **HG-2**, toàn bộ Quy trình 2 khép lại. Bàn giao sang **Tầng 8 — Hiện thực hóa Kỹ thuật & Kiểm định Thực tế (`WORKFLOW_08_PRODUCTION_VALIDATION.md`)** để tiến hành sản xuất video.
- **Cơ chế quay lui (Backtrack):**
  - Khuyết tật dữ kiện $\rightarrow$ Quay lui về **Tầng 2 (`QG-2`)**.
  - Khuyết tật tầm nhìn điện ảnh $\rightarrow$ Quay lui về **Tầng 3 (`QG-3`)**.
  - Khuyết tật cấu trúc nhịp $\rightarrow$ Quay lui về **Tầng 4 (`QG-4`)**.
  - Khuyết tật lời văn thoại $\rightarrow$ Quay lui về **Tầng 5 (`QG-5`)**.
  - Khuyết tật hình/âm phân cảnh $\rightarrow$ Quay lui về **Tầng 6 (`QG-6`)**.
