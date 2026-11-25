# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày khởi tạo:** 2026-11-22
- **Trạng thái tổng thể:** 🟢 Bản dài tiếng Anh (`VP-014_en`, `506.73 s`): Đã ký [`HG-3`](long/en/08_FINAL_QC.md) (Nathan Tran duyệt `VA-06..10` & bản dựng ngày 2026-11-22), sẵn sàng xuất bản (`publish-video`); các nhánh `short/` & `long/vi` còn ở trạng thái vỏ chờ mở.

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [Định hướng biên tập](01_EDITORIAL_DIRECTION.md) | Biên tập | 🟢 PASS | 2026-11-22 | Owner giao mở tập 1. Khảo sát sơ bộ có các đầu mối SRC-439, SRC-440 và SRC-441. |
| **QG-1** | Định hướng biên tập | [Định hướng đã duyệt](01_EDITORIAL_DIRECTION.md) | Biên tập | 🟢 PASS | 2026-11-22 | Nathan Tran duyệt trong chat. |
| **QG-2** | Sổ Bằng chứng & Nguồn | [Hồ sơ Tầng 2](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟡 Còn kiểm quyền hình | — | Nathan Tran duyệt mở Tầng 3 ngày 2026-11-22. QG2-CRIT-5 còn mở. |

---

**Bản dài:** mục tiêu 8–10 phút. Tiếng Anh là ngôn ngữ bản nháp đầu, chờ chốt sau đọc thử. Các nhánh bản ngắn là thư mục mẫu.

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn EN (`short/en`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản dài EN (`long/en`)** | 🟢 [Owner giao chốt hướng (HG-1)](long/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS (QG-4)](long/04_STORY_ARCHITECTURE.md) | 🟢 [PASS (QG-5)](long/en/05_SCRIPT.md) | 🟢 [PASS (QG-6)](long/en/06_VISUAL_STORYBOARD_review.html) | 🟢 [CONDITIONAL PASS (QG-7)](long/07_REVIEW_REPORT.md) | 🟢 Owner duyệt 2026-11-22 | 🟢 [VP-014_en](produce/VP-014_en/README.md) · Bản cuối 8:23 | 🟢 [PASS HG-3 (2026-11-22)](long/en/08_FINAL_QC.md) |
| **Bản dài VI (`long/vi`)** | 🟢 [Owner giao chốt hướng (HG-1)](long/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS (QG-4)](long/04_STORY_ARCHITECTURE.md) | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-22 | Dài EN | QG-7 | Kiểm chứng Tầng 2, sửa cục bộ Tầng 5–6 | Định danh nguồn Vùng 3, quy thuộc Long An, nhãn và trang review | Đã khắc phục toàn bộ 7 lỗi theo báo cáo 07 | 🟢 CONDITIONAL PASS · Sẵn sàng trình HG-2 |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| — | Chung | — | — | — | Chưa có số giờ được ghi nhận |
