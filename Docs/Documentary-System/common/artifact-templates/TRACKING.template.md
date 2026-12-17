# Bảng Theo dõi Tiến độ Video (Video Production Tracking)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Ngách:** {{NICHE_NAME}}
- **Ngày khởi tạo:** {{DATE}}
- **Trạng thái tổng thể:** 🟡 In progress / 🟢 Done

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

<!-- Trường: Cổng · Tên cổng · Hồ sơ đầu ra · Phụ trách · Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`) · Ngày hoàn thành · Ghi chú & Biên bản -->
### QG-0
- **Tên cổng:** Đề tài & Bản sắc Ngách
- **Hồ sơ đầu ra:** `topic-pool/Topic-Pool.md`
- **Phụ trách:** Biên tập
- **Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`):** 🟢 PASS
- **Ngày hoàn thành:** {{DATE}}
- **Ghi chú & Biên bản:** Đã duyệt đề tài

### QG-1
- **Tên cổng:** Định hướng Biên tập
- **Hồ sơ đầu ra:** `01_EDITORIAL_DIRECTION.md`
- **Phụ trách:** Biên kịch
- **Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`):** ⚪ Pending
- **Ngày hoàn thành:** —
- **Ghi chú & Biên bản:** Chờ lập định hướng (ghi rõ điều kiện nếu `CONDITIONAL PASS`)

### QG-2
- **Tên cổng:** Sổ Bằng chứng & Nguồn
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md`
- **Phụ trách:** Nghiên cứu
- **Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`):** ⚪ Pending
- **Ngày hoàn thành:** —
- **Ghi chú & Biên bản:** Chờ kiểm tra nguồn & đóng điều kiện `QG-1` (nếu có)

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

<!-- Mỗi cổng một tiểu mục, mỗi biến thể một dòng, để so sánh các biến thể cạnh nhau. Xóa dòng của biến thể không dùng. -->
### QG-3 / 🔴 HG-1 (Đạo diễn)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### QG-4 (Cấu trúc)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### QG-5 (Kịch bản)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### QG-6 (Storyboard/Âm thanh)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### QG-7 (Phản biện 5 vai)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### 🔴 HG-2 (Owner duyệt Gói Tiền kỳ)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### Dựng vidkit / Thu âm
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

### 🔴 HG-3 / QG-8 (QC & Duyệt xuất bản)
- **short/en:** ⚪ Pending
- **short/vi:** ⚪ Pending
- **long/en:** ⚪ Pending
- **long/vi:** ⚪ Pending

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc (khi có thay đổi nội dung trọng yếu):** Khi phát hiện lỗi hoặc thay đổi trọng yếu (*material change*: câu hỏi trung tâm, `Narrative Engine`, mệnh đề cốt lõi, `Format Fit`, phạm vi hoặc lời hứa `Packaging`) phải quay lui (Backtrack) về Cổng $k$, các cổng phía sau bị ảnh hưởng trực tiếp (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`** theo phạm vi tái thẩm định (`REVALIDATION_SCOPE`). *Lưu ý Migration (`D-161`): không tự động hủy hiệu lực video cũ chỉ vì biểu mẫu thêm trường siêu dữ liệu, và không chạy lại toàn bộ dây chuyền cho chỉnh sửa `Marketing-only` giữ nguyên lời hứa nội dung.*
2. **QG-3 / HG-1:** Ghi `🟡 Chờ Owner duyệt (HG-1)` khi tiêu chí 1–7 đã đạt. Sau khi Owner duyệt, ghi ngày, phiên bản, điều kiện và vị trí ký duyệt. Chỉ lúc đó ghi `🟢 PASS (HG-1)`. Đổi trọng yếu hướng sáng tạo, payoff hoặc bằng chứng thị giác mở lại đúng phạm vi. Điều chỉnh nhịp nhỏ giữ nguyên ý đồ đã duyệt.
3. **QG-4:** Ghi trạng thái theo cổng, kèm beat/biến thể, phạm vi phụ thuộc, tầng phụ trách và điều kiện gỡ nếu còn vướng. Chỉ `PASS` mở viết kịch bản trong phạm vi đã xác minh. Điều chỉnh nhịp nhỏ kiểm lại đầu ra liên quan. Đổi trọng yếu Blueprint mở lại `HG-1` theo `REVALIDATION_SCOPE`.
4. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

<!-- Trường: Ngày · Biến thể · Từ Cổng · Về Cổng · Lý do quay lui · Hành động khắc phục · Trạng thái sau quay lui -->
### Dòng 1
- **Biến thể:** —
- **Từ Cổng:** —
- **Về Cổng:** —
- **Lý do quay lui:** Không có
- **Hành động khắc phục:** —
- **Trạng thái sau quay lui:** —

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

<!-- Trường: Ngày · Biến thể · Khâu công việc · Số giờ · Người thực hiện · Sản phẩm đạt được -->
### {{DATE}}
- **Biến thể:** Chung
- **Khâu công việc:** Khởi tạo thư mục và nghiên cứu sơ bộ
- **Số giờ:** 1.0
- **Người thực hiện:** Biên tập viên
- **Sản phẩm đạt được:** Hồ sơ ban đầu
