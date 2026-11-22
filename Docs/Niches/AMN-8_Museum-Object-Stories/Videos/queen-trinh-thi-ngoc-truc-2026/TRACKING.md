# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày khởi tạo:** 2026-11-22
- **Trạng thái tổng thể:** 🟡 In progress (Bản ngắn Tiếng Việt `VP-015_vi` đã dựng xong `.mp4` và hoàn tất `08_FINAL_QC.md` + `Publish-Pack.md`; đang chờ Owner nghiệm thu trên điện thoại **🔴 `HG-3`**)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`Object-Pool/Vietnam.md`](../../Research/Object-Pool/Vietnam.md) (`VN-09`) | Biên tập | 🟢 PASS | 2026-11-22 | Owner chọn chủ đề Hoàng hậu Trịnh Thị Ngọc Trúc trong chat (`SRC-457`, `SRC-458`) |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟢 PASS | 2026-11-22 | Chọn Phương án B (`VD-01`): Giải phẫu thị giác 2 nửa Phật & Hoàng hậu trên pho tượng |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-11-22 | Khóa `F-01`..`F-08`, `I-01`..`I-02`, `H-01`, `U-01`; làm rõ nguồn gốc chùa Mật Sơn $\rightarrow$ BTMV 1992, định nghĩa *hậu Phật* (`SRC-459`), ranh giới tả thực/ước lệ; tải 4 ảnh `3648×5472 px` (`VA-01`..`VA-04`, `Tier B`) |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn EN (`short/en`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | 🟢 [Owner đã duyệt (HG-1)](short/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS (QG-4)](short/04_STORY_ARCHITECTURE.md) | 🟢 [PASS (QG-5)](short/vi/05_SCRIPT.md) | 🟢 [PASS (QG-6)](short/06_VISUAL_STORYBOARD.md) | 🟢 [PASS (QG-7)](short/07_REVIEW_REPORT.md) | 🟢 [Owner đã duyệt (2026-11-22)](short/07_REVIEW_REPORT.md) | 🟢 Đã dựng [`VP-015_vi`](produce/VP-015_vi/README.md) (`v6 --quality final`, `151,83 s`, `05916b09cb70`, `31 cuts`) | 🟢 [Sẵn sàng đăng TikTok · Gói xuất bản + `D-133`](short/vi/publish/Publish-Pack.md) |
| **Bản dài EN (`long/en`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản dài VI (`long/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| — | — | — | — | Không có | — | — |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-11-22 | Chung | Tầng 1 (`QG-0`, `QG-1`): Sàng lọc 5 ứng viên & lập `01_EDITORIAL_DIRECTION.md` | — | Trợ lý & Owner | Chờ owner báo số phút (`KPI-7`) |
