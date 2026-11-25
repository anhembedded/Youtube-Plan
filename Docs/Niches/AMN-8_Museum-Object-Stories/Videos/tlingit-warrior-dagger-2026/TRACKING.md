# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm ngoài phạm vi châu Á — `VD-02`)*
- **Ngày khởi tạo:** 2026-11-25
- **Trạng thái tổng thể:** 🟡 In progress (Đã tiếp thu phản biện Tầng 1 tại `VD-03`: **`QG-1` đặt `🟡 Revised` chờ Owner chốt 4 điểm `D1–D4`**; **`QG-2` PASS** với `SRC-472`..`SRC-475` và 4 ảnh `CC0` độ phân giải in)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`DECISIONS.md`](DECISIONS.md) (`VD-02`) | Chủ sở hữu / Biên tập | 🟢 PASS *(Thử nghiệm)* | 2026-11-25 | Owner chốt mở hồ sơ #1 (`"ok, lập hồ sơ là số 1"`). Đánh dấu thử nghiệm ngoài châu Á (`VD-02`), chặn đăng công khai lên `@objectsofasia` nếu chưa có phê duyệt riêng của Owner. |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟡 Revised *(Chờ Owner chốt `D1–D4`)* | — | Đã sửa toàn bộ điểm trọng yếu và biên tập sau phản biện (`VD-03`): bỏ chữ "chiến binh", giữ dè dặt *"That may be the case"*, tách *crest* vs. *at.óow*, tách Core Discovery vs. Central Insight, mở khóa 3 nhịp. Chờ Owner xác nhận `D1–D4` trước khi khóa `PASS` sang Tầng 3. |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-11-25 | Đủ `SRC-472`..`SRC-475` (đã thêm Dauenhauer 1990 & Worl/Smithsonian); khóa `F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`; đã tải 4 ảnh `CC0` độ phân giải in (`VA-01`, `VA-01b`, `VA-02`, `VA-02b`). |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn EN (`short/en`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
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
| 2026-11-25 | Chung | `QG-2` / `QG-1` | `QG-1` | Phản biện Tầng 1 chỉ ra lỗi nâng cấp giả thuyết chuyển đổi chức năng thành kết luận lịch sử của riêng `1916.720`, đánh đồng *crest* và *at.óow*, và khóa `QG-1` sớm trước khi Owner chốt `D1–D4`. | Cập nhật `01_EDITORIAL_DIRECTION.md`, bổ sung `SRC-475` vào `02_SOURCE_DOSSIER.md` (`VD-03`), hạ `QG-1` về `🟡 Revised` chờ Owner chốt `D1–D4`. | 🟡 Chờ Owner chốt `D1–D4` |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-11-25 | Chung | Tầng 1–2 (`QG-0`, `QG-1`, `QG-2`): Sàng lọc 3 ứng viên Mỹ, tải 4 ảnh `CC0`, lập hồ sơ và rà sửa theo phản biện Tầng 1 (`VD-03`, thêm `SRC-475`) | — | Trợ lý & Owner | Chờ owner ghi số phút nếu tính đo (`KPI-7`) |
