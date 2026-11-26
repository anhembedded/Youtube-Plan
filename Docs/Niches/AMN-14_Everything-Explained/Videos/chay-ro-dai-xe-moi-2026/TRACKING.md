# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Tại sao xe mới mua lại cần chạy rô-đai? (`chay-ro-dai-xe-moi-2026`)
- **Ngách:** `AMN-14_Everything-Explained`
- **Ngày khởi tạo:** 2026-11-26
- **Trạng thái tổng thể:** 🟡 In progress (`EPIC-023A`)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | `topic-pool/Topic-Pool.md` (`TOPIC-09`) | Biên tập | 🟢 PASS | 2026-11-26 | Owner chọn mở tập thử 01 ([D-158](../../../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)) |
| **QG-1** | Định hướng Biên tập | `01_EDITORIAL_DIRECTION.md` | Biên tập | 🟢 PASS | 2026-11-26 | Bản v0.3 sau review [SRC-484](../../../../README.md#7-source-register), [SRC-485](../../../../README.md#7-source-register): thêm §0 bối cảnh 2 trục xe máy (`20–30 s`), khóa 3 nhóm xe máy xăng, góc B (`VD-01`..`VD-03`), tỷ trọng 70/15/15, `DUAL-SPLIT`, chờ kiểm chứng nguồn Tầng 2 |
| **QG-2** | Sổ Bằng chứng & Nguồn | `02_SOURCE_DOSSIER.md` | Nghiên cứu | ⚪ Pending | — | Chờ tải & đọc nguyên văn sổ tay chính hãng |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*(Chú thích: `AMN-14` khởi đầu chỉ chạy nhánh tiếng Việt `long/vi` và `short/vi` theo `D-157`.)*

| Biến thể | Cổng QG-3 / 🔴 HG-1 | Cổng QG-4 | Cổng QG-5 | Cổng QG-6 | Cổng QG-7 | 🔴 HG-2 | Dựng `vidkit` / Thu âm | 🔴 HG-3 / QG-8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài VI (`long/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. Khi phát hiện lỗi phải quay lui về Cổng $k$, toàn bộ cổng phía sau ($> k$) của biến thể đó tự động chuyển về `🟡 Cần duyệt lại`.
2. Owner chỉ duyệt `HG-2` sau khi `QG-7` đạt `PASS`.

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| — | — | — | — | Không có | — | — |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking — đo `A33`, `KPI-7`)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 2026-11-26 | Chung | Khởi tạo thư mục (`init_video.py`) & hoàn tất `QG-1` | 0.5 (trợ lý) · 0.0 (owner) | Trợ lý | `01_EDITORIAL_DIRECTION.md` |
