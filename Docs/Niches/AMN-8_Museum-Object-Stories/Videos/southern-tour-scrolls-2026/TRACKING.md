# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** The Qianlong Emperor's Southern Tour Scrolls (`southern-tour-scrolls-2026`)
- **Ngách:** AMN-8 (Objects of Asia)
- **Ngày khởi tạo:** 2026-11-18
- **Trạng thái tổng thể:** 🟡 In progress (bản dài EN đang dựng nháp, chờ owner duyệt; cập nhật 2026-11-18)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | `topic-pool/Topic-Pool.md` | Biên tập | 🟢 PASS | 2026-11-18 | Đã duyệt đề tài |
| **QG-1** | Định hướng Biên tập | `01_EDITORIAL_DIRECTION.md` | Biên kịch | 🟢 PASS | 2026-11-18 | Tệp chuyển từ quy trình cũ; trạng thái PASS ghi trong tệp |
| **QG-2** | Sổ Bằng chứng & Nguồn | `02_SOURCE_DOSSIER.md` | Nghiên cứu | 🟢 PASS | 2026-11-18 | Fact Freeze ghi trong tệp (F-01 đến F-67); tệp chuyển từ quy trình cũ |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn EN (`short/en`)** | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | ⚪ Pending | ⚪ Pending | 🟡 VP-008_en: bản nháp 167,3 s dựng 2026-11-17, chờ owner xem | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | ⚪ Pending | 🟢 Owner đã xem và góp ý nhiều vòng (2026-11-16) | 🟢 VP-006_vi dựng và tự kiểm 2026-11-16 (`Results.md` §2: 0 chặn) | ⚪ Chưa nghiệm thu điện thoại, chưa đăng |
| **Bản dài EN (`long/en`)** | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | ⚪ Pending (các lần soát độc lập đã chạy trên bản nháp, chưa lập `07_REVIEW_REPORT.md`) | 🟡 Owner đang duyệt từng vòng bản nháp (góp ý theo mốc giờ) | 🟡 VP-010_en: 35 cảnh, nháp 1664×936; giọng đã có; nhạc và SFX đã gắn; còn vòng sửa theo góp ý | ⚪ Pending |
| **Bản dài VI (`long/vi`)** | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | 🟡 Làm theo quy trình cũ, chưa chấm lại | ⚪ Pending | ⚪ Pending | 🟡 VP-009_vi: `scenes.json` 32 cảnh, kiểm và lint sạch; chưa dựng với giọng; chưa theo các thay đổi cảnh mới của bản EN | ⚪ Pending |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| — | — | — | — | Chưa ghi. Các vòng sửa của bản dài EN thuộc khâu Dựng, xem `DECISIONS.md` (VD-01 đến VD-09), không phải quay lui cổng | — | — |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-11-18 | Chung | Dòng khởi tạo của mẫu; giờ thực tế chưa ghi (xem `Results.md` §1, giờ của owner) | — | — | — |


## 6. Ghi chú về các hàng "🟡 Làm theo quy trình cũ"
Các tệp `03`, `04`, `06`, `06b` của video này được viết và duyệt trước khi có kiến trúc 3 quy trình × 8 tầng (D-141) rồi được chuyển vào cây thư mục mới. Chưa có ai chấm lại chúng theo cổng QG-3 đến QG-6 của hệ mới, nên không ghi PASS. `07_REVIEW_REPORT.md` của `long/` và `short/` vẫn là mẫu chưa điền.
