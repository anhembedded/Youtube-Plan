# Sổ Quyết định Nội bộ Video (Video Decision Log)

- **Video:** Tại sao xe mới mua lại cần chạy rô-đai? (`chay-ro-dai-xe-moi-2026`)
- **Ngách:** `AMN-14_Everything-Explained`
- **Ngày lập:** 2026-11-26

---

## Danh mục Quyết định

| Mã Quyết định | Ngày | Khâu công việc | Vấn đề / Lựa chọn | Quyết định cuối cùng | Lý do & Đánh đổi (Trade-off) | Người quyết định |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `VD-01` | 2026-11-26 | Tầng 1: Biên tập | Lựa chọn giữa đọc lại mẹo sổ tay (A), mở hộp đen cơ chế xi-lanh rồi suy ra việc cần làm (B), hay tranh luận "hard break-in" (C) | Chọn **Phương án B** (`DUAL-SPLIT` `long/vi` + `short/vi`) | Giữ đúng tinh thần khám phá công nghệ mức lớp 9 (`ED-03`, `ED-04`) và tuân thủ `[RED-06]`; cần đọc nguyên văn sổ tay chính hãng ở Tầng 2 | Trợ lý (`QG-1`, theo phạm vi `D-158`) |
| `VD-02` | 2026-11-26 | Tầng 1: Biên tập (v0.2) | Điều chỉnh phạm vi, mốc km, tỷ trọng nội dung, sơ đồ và đóng gói sau review biên tập của owner ([SRC-484](../../../../README.md#7-source-register)) | Khóa **xe máy xăng**, bỏ mốc cứng `1.000 km`, tách khuyến nghị hãng và cơ chế, chia `long/vi` tỷ trọng **70/15/15** (chỉ phanh + lốp ở mục ngoài động cơ, bỏ hộp số nếu thiếu chứng cứ), `short/vi` `60–90 s`, chốt **Tiêu đề A** + thumbnail `"VÂN XƯỚC CÓ CHỦ Ý?"`, tách 3 sơ đồ động cơ `PRO-007` + 1 sơ đồ phanh/lốp | Tránh nói quá cơ chế áp suất xéc-măng, giữ đúng trọng tâm cho khán giả phổ thông và chuẩn hóa cấu trúc trước khi thu thập bằng chứng Tầng 2 | Owner rà soát (`SRC-484`) & Trợ lý cập nhật (`QG-1`) |
| `VD-03` | 2026-11-26 | Tầng 1: Biên tập (v0.3) & Quy chuẩn ngách | Xác định rõ các nhóm xe máy tại Việt Nam và ranh giới áp dụng trước khi giải thích cơ chế ([SRC-485](../../../../README.md#7-source-register)) | Bổ sung mục **§0 Bối cảnh Phương tiện & Phạm vi Áp dụng** (`20–30 s` montage, không nêu doanh số), phân biệt 2 trục **kiểu xe** (số / tay ga / côn tay / PKL) × **động lực** (xăng vs điện), khóa trọng tâm nghiên cứu đủ 3 dòng xe máy xăng phổ biến + tách nhịp giải thích khác biệt giữa xe số/tay ga/côn tay; nâng thành bước `0` trong [01_EDITORIAL_RULES.md §5](../../rules/01_EDITORIAL_RULES.md#5-mô-hình-hóa-cơ-chế-bắt-buộc-trước-kịch-bản-mechanism-modeling-gate) | Ngăn người xem Wave/Vision/Exciter/xe máy điện áp nhầm cùng một quy trình chạy rà; giữ retention bằng cách đặt ngay sau hook `0–15 s` | Owner rà soát (`SRC-485`) & Trợ lý cập nhật (`QG-1`) |
