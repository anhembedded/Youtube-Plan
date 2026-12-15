# D-227 — Chấp nhận PRO-023: mỗi video chỉ còn ba điểm owner duyệt, mở epic kiểm tự động

- **Ngày** 2026-12-15
- **Trạng thái** Accepted: hướng B, epic và quyền commit push; chỉ còn việc sửa hiến pháp do owner tự làm
- **Nguồn** Owner, chat 2026-12-15: *"Duyệt hướng B, mở epic các kiểm tự động"*, trả lời [PRO-023](../../Tasks/proposal/PRO-023.md) §5

## Quyết định
1. **Hướng B:** mỗi video chỉ còn ba điểm owner duyệt: (1) chủ đề và kịch bản, (2) bản dựng cuối xem trên điện thoại, (3) đăng. Giọng, nhạc, phông, phong cách hình, bố cục, chọn hình tư liệu đã kiểm, danh sách câu thoại và Publish-Pack do quy chuẩn của ngách quyết và trợ lý làm, theo bảng ở PRO-023 §4.
2. **Mở [EPIC-050](../../Tasks/epics/EPIC-050_video-process-fewer-approvals/README.md)** làm các kiểm tự động của vidkit.
3. **Không đổi:** đăng, chi tiền, công cụ hay tài khoản mới, tư liệu chưa rõ giấy phép, đổi phạm vi và tiêu chí chấp nhận vẫn do owner duyệt từng lần.

## Quyết định bổ sung
- **Commit và push:** owner, chat 2026-12-15: *"Cho phép tự commit push, bắt đầu 050C và 050B"*. Trợ lý được tự commit và push thẳng `main` trong phạm vi việc đã duyệt, báo kết quả sau. Không áp dụng cho đăng, chi tiền, công cụ hay tài khoản mới, tư liệu chưa rõ giấy phép.

## Chưa quyết
- Sửa bảng cấp quyết định của hiến pháp: owner tự sửa theo mục Amendment; trợ lý không sửa.

## Hệ quả
- Từ video kế tiếp, trợ lý không đề xuất lại giọng, nhạc, phông hay phong cách hình đã có trong gói ngách; không mở cổng duyệt bố cục riêng; ghi số phút thật của owner (`KPI-7`).
