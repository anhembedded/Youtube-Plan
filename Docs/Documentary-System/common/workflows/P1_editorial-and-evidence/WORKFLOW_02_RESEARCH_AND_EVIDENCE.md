# WORKFLOW-02 — Nghiên cứu & Thiết lập Sổ Bằng chứng (Research & Evidence Ledger)

- **Tầng:** Tầng 2 (Quy trình 1: Nội dung & Chứng cứ)
- **Cổng chất lượng:** `QG-2`
- **Sản phẩm bàn giao:** `02_SOURCE_DOSSIER.md` (hồ sơ cấp tập phim) và thư mục lưu trữ `evidence/`
- **Mẫu hồ sơ:** [02_SOURCE_DOSSIER.template.md](../../artifact-templates/02_SOURCE_DOSSIER.template.md)
- **Tài liệu phương pháp liên quan:** [GUIDE_EVIDENCE_AUDITING.md](../../guides/GUIDE_EVIDENCE_AUDITING.md)
- **Căn cứ kiến trúc:** [D-141](../../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)

---

## 1. Role (Vai trò Sở hữu)
- **Chuyên viên Kiểm chứng & Thu thập Bằng chứng (Fact-Checker / Archival Researcher / Evidence Lead).**
- Vai trò này là người bảo vệ tính chân thật tuyệt đối của bộ phim tài liệu, xây dựng nền móng học thuật vững chắc, truy vết tận gốc các nguồn tư liệu và ngăn chặn mọi sự thêu dệt, suy diễn sai lệch trước khi bước vào khâu sáng tạo nghệ thuật.

---

## 2. Objective (Mục tiêu Cốt lõi)
- Xây dựng một **Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)** hoàn chỉnh theo đúng cấu trúc chuẩn.
- Thu thập, đối chiếu và lưu trữ các nguồn tài liệu sơ cấp (Primary Sources), thứ cấp (Secondary Sources) và lưu trữ văn khố uy tín vào thư mục `evidence/`.
- Phân tầng minh bạch toàn bộ các tuyên bố và nhận định lịch sử thành 4 cấp độ nhận thức nghiêm ngặt:
  - `F-n` (Fact — Sự thật xác thực).
  - `I-n` (Interpretation — Nhận định, suy luận chuyên gia).
  - `H-n` (Hypothesis — Giả thuyết còn tranh cãi).
  - `U-n` (Unverified / Myth — Giai thoại truyền miệng, dã sử).
- Thiết lập nguyên tắc **Đóng băng Cấp độ (Level Freezing)** nhằm ngăn chặn việc "thổi phồng nhận thức" (Epistemic Inflation) ở các khâu viết kịch bản sau này.
- Rà soát bản quyền tư liệu nghe nhìn và hình ảnh, phân định rõ ràng giữa tư liệu phạm vi công cộng (`Tier B`) và tư liệu vướng bản quyền cần cảnh báo dừng lại (`Tier C`).

---

## 3. Inputs (Đầu vào Bắt buộc)
1. `01_EDITORIAL_DIRECTION.md` (Đã vượt qua cổng `QG-1`): Câu hỏi trung tâm, nghịch lý dẫn chuyện và biên giới nội dung (`In-Scope` / `Out-of-Scope`).
2. **Bộ luật ngách Tầng 0:**
   - `00_PROJECT_CONSTITUTION.md`: Các giới hạn tự chủ `Tier B`/`Tier C` và đạo đức sử dụng tư liệu.
   - `02_EVIDENCE_RULES.md`: Quy chuẩn trích dẫn nguồn và tiêu chuẩn bản quyền của ngách.
3. Các kho tài liệu lưu trữ mở, ấn phẩm học thuật, kỷ yếu nghiên cứu, hồ sơ giải mật, bảo tàng và thư viện số.

---

## 4. Non-negotiable rules (Nguyên tắc Bất biến)
1. **Không có bằng chứng = Không tồn tại:** Mọi dữ kiện đưa vào phim phải có ít nhất một nguồn kiểm chứng có thể truy vết được. Cấm đưa vào những tình tiết nghe đồn không rõ nguồn gốc mà không gán nhãn `U-n`.
2. **Nguyên tắc Đóng băng Cấp độ (Level Freezing Rule):** Cấp độ tin cậy được ấn định tại Tầng 2 là **mức trần tuyệt đối**. Khi chuyển sang Tầng 5 (Viết kịch bản), người viết kịch bản tuyệt đối không được phép nâng cấp độ chắc chắn của dữ kiện (ví dụ: biến một giả thuyết `H-n` hay giai thoại `U-n` thành một sự thật khẳng định `F-n`).
3. **Lưu trữ Bằng chứng Cục bộ:** Mọi tài liệu PDF, bản scan văn khố, hình ảnh nguồn quan trọng phải được lưu bản sao vào thư mục `evidence/` hoặc ghi nhận mã số định danh lưu trữ vĩnh viễn (DOI, mã NARA, link Wayback Machine). Không dựa vào các liên kết web dễ bị đứt gãy (Link Rot).
4. **Phân định Bản quyền Đỏ - Xanh (`Tier B` vs `Tier C`):**
   - *`Tier B` (Được dùng tự do):* Tài liệu/hình ảnh Public Domain, CC0 từ bảo tàng, NARA, Wikimedia Commons.
   - *`Tier C` (Cảnh báo Dừng lại - Hỏi Owner):* Tư liệu báo chí hiện đại còn bản quyền, ảnh tác giả còn sống giữ bản quyền, clip truyền hình. Bắt buộc gắn cờ cảnh báo đỏ, không được tự ý đưa vào bản dựng chính thức.
5. **Cấm viết kịch bản tại Tầng 2:** Nhiệm vụ duy nhất là xác lập sự thật và thu thập bằng chứng; không sáng tác lời thoại ở tầng này.

---

## 5. Tasks / Steps (Các Bước Thực hiện)

### Bước 1: Thu thập Tài liệu & Lập Danh mục Nguồn (`SRC-nn1`, `SRC-nn2`...)
- Tìm kiếm từ các nguồn sơ cấp trước (biên bản gốc, văn kiện lưu trữ, nhật ký nhân chứng, hiện vật thực tế).
- Bổ sung các công trình nghiên cứu học thuật của các sử gia hoặc chuyên gia đầu ngành (nguồn thứ cấp uy tín).
- Đánh mã nguồn tuần tự: `SRC-nn1`, `SRC-nn2`... Điền thông tin tác giả, tên tài liệu, năm xuất bản, cơ quan lưu trữ và đánh giá độ tin cậy (Cao / Trung bình) vào Bảng 1 của `02_SOURCE_DOSSIER.md`.

### Bước 2: Kiểm toán và Phân tầng Sổ Bằng chứng (Evidence Ledger)
Áp dụng hướng dẫn tại [GUIDE_EVIDENCE_AUDITING.md](../../guides/GUIDE_EVIDENCE_AUDITING.md) để bóc tách các tuyên bố vào Bảng 2:
- **`F-n` (Fact):** Dữ kiện vật chất hoặc sự kiện được xác nhận đồng thuận bởi tài liệu lưu trữ chính thức hoặc kiểm chứng chéo từ nhiều nguồn độc lập. (Ngữ khí kịch bản sau này: Khẳng định trực tiếp).
- **`I-n` (Interpretation):** Nhận định, góc nhìn, mô hình giải thích của học giả hoặc nhân chứng. Bắt buộc ghi rõ chủ thể đưa ra nhận định ("Theo sử gia X...").
- **`H-n` (Hypothesis):** Các giả thuyết khoa học hoặc lịch sử chưa ngã ngũ, đang còn tranh luận. Bắt buộc nêu rõ các luồng quan điểm đối lập.
- **`U-n` (Unverified / Myth):** Giai thoại dân gian, truyền thuyết dã sử hoặc tin đồn đương thời. Bắt buộc tuyên bố minh bạch tính chất dã sử để tránh gây hiểu lầm.

### Bước 3: Rà soát Quyền Bản quyền Tư liệu Nghe nhìn (Rights & Licensing Review)
- Lập danh mục toàn bộ hình ảnh, bản đồ, bản vẽ, video tư liệu dự kiến dùng vào Bảng 3.
- Kiểm tra giấy phép: Public Domain (PD), Creative Commons (CC0 / CC-BY), hay All Rights Reserved.
- Đánh dấu trạng thái sử dụng:
  - 🟢 **`Tier B`:** Được phép dùng (PD, CC0 đã kiểm tra trường hạn quyền).
  - 🔴 **`Tier C`:** Cảnh báo bản quyền (Ảnh báo chí, ảnh thương mại, tư liệu chưa rõ bản quyền) $\rightarrow$ Tìm giải pháp thay thế nguồn mở hoặc lập hồ sơ xin ý kiến Owner.

### Bước 4: Tổ chức Lưu trữ Thư mục `evidence/`
- Tải các tài liệu số (PDF bài báo nghiên cứu, ảnh chụp văn khố, trích đoạn sách) lưu vào thư mục `evidence/` với quy ước đặt tên: `SRC-nn1_[ten-ngan-gon].pdf`.
- Đảm bảo thư mục lưu trữ gọn gàng, có thể tra cứu ngay khi tiến hành thẩm định phản biện.

### Bước 5: Hoàn thiện Hồ sơ `02_SOURCE_DOSSIER.md`
- Tổng hợp đầy đủ 3 bảng biểu vào tệp markdown.
- Rà soát tính chính xác của các đường dẫn và số trang trích dẫn.

### Bước 6: Kiểm định Chất lượng Cổng `QG-2`
- Đối chiếu với Tiêu chí nghiệm thu Mục 7 và Sổ tay kiểm toán bằng chứng.
- Cập nhật trạng thái vào `TRACKING.md`.

---

## 6. Output format (Định dạng Sản phẩm Bàn giao)
Sản phẩm là tệp markdown hoàn chỉnh tại:
- `[video-slug]/02_SOURCE_DOSSIER.md`
Kèm toàn bộ tài liệu nguồn được lưu trữ tại:
- `[video-slug]/evidence/`
Tuân thủ đầy đủ cấu trúc tại [02_SOURCE_DOSSIER.template.md](../../artifact-templates/02_SOURCE_DOSSIER.template.md):
- Phần 1: Danh mục Nguồn Tài liệu Tham khảo (`SRC-nn1`...).
- Phần 2: Sổ Bằng chứng Phân tầng 4 Cấp độ (`F-n`, `I-n`, `H-n`, `U-n`).
- Phần 3: Rà soát Bản quyền Tư liệu Nghe nhìn & Hình ảnh (Rights Review).

---

## 7. Acceptance criteria (Tiêu chí Nghiệm thu Cổng QG-2)
- [ ] 100% tuyên bố và dữ kiện cốt lõi được phân loại chính xác vào 1 trong 4 nhóm: `F-n`, `I-n`, `H-n`, `U-n`.
- [ ] Mọi mục `F-n` đều có trích dẫn nguồn `SRC-xx` cụ thể kèm vị trí trang, số hiệu văn bản hoặc đoạn trích kiểm chứng.
- [ ] Không có bất kỳ nhận định chủ quan (`I-n`) hay giả thuyết (`H-n`) hay giai thoại (`U-n`) nào bị đánh tráo thành `F-n`.
- [ ] Thư mục `evidence/` lưu trữ đầy đủ bản sao hoặc mã định danh kiểm tra được của các tài liệu quan trọng.
- [ ] Bảng rà soát bản quyền tư liệu minh bạch, gắn nhãn cảnh báo đỏ đối với các tư liệu `Tier C` theo đúng quy định.
- [ ] Đáp ứng đầy đủ các yêu cầu của Cổng `QG-2` trong [QUALITY_GATES_QG0_TO_QG8.md](../../gates/QUALITY_GATES_QG0_TO_QG8.md).

---

## 8. Self-critique / Pre-gate checklist (Tự kiểm tra Trước cổng)
1. *Có dữ kiện nào trong sổ bằng chứng chỉ dựa trên một bài viết blog vô danh hoặc một video YouTube khác không rõ nguồn không?*
2. *Có tình tiết nào chỉ là suy đoán của cá nhân người nghiên cứu nhưng lại bị gắn mác `F-n` không?*
3. *Đã kiểm tra kỹ điều khoản sử dụng của hình ảnh tư liệu chưa, có ảnh báo chí hiện đại nào bị nhầm là Public Domain không?*
4. *Các tài liệu trong `evidence/` có mở đọc và đối soát trang được ngay không?*

---

## 9. Handoff / Next layer & Backtrack (Chuyển giao Thuận & Cơ chế Quay lui)
- **Chuyển giao thuận (Forward):** Khi hồ sơ đạt Cổng `QG-2`, toàn bộ Quy trình 1 hoàn tất. Bàn giao Sổ Bằng chứng sang **Quy trình 2 (Đạo diễn & Sáng tác)** bắt đầu tại **Tầng 3 — Thiết kế Trải nghiệm Đạo diễn (`WORKFLOW_03_DOCUMENTARY_DIRECTING.md`)**.
- **Cơ chế quay lui (Backtrack):**
  - Nếu trong quá trình thu thập tài liệu phát hiện các bằng chứng lịch sử phủ định hoàn toàn câu hỏi trung tâm hoặc nghịch lý ở Tầng 1 $\rightarrow$ Quay lui về **Tầng 1 (`WORKFLOW_01`)** để hiệu chỉnh lại Định hướng Biên tập trước khi tiếp tục.
