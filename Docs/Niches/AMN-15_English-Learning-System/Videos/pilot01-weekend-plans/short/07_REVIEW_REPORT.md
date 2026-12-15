# 07 — Phản biện tiền kỳ Short EN · Pilot 01

- **Cổng:** QG-7 · Profile A: Short 9:16.
- **Kết luận:** 🟢 PASS cho [bản v1.1](en/pilot01-short-v1.1-review.mp4). Chờ Owner HG-2.
- **Phạm vi:** Kiểm tiền kỳ trên storyboard, hình xem trước, timeline và bản render kiểm chứng. Phản biện ở phiên riêng với ngữ cảnh riêng, cùng mô hình. Kiểm điện thoại thật và nghe toàn tốc của Owner thuộc HG-3.
- **Bản đã phản biện:** MP4 dài 28,000 giây, 1080 × 1920, 24 fps, 672 frame. SHA-256 `db0a6383ca9d64bee0d41896a013f4ba9898911843fc25a4a9ddaea8a72ae851`. [Final QC](en/08_FINAL_QC.md).

## Năm vai

| Vai | Kết quả |
| :--- | :--- |
| Dữ kiện và ý nghĩa | CK-03 có cue việc phát sinh. CK-04 có thứ Bảy 10 giờ và xác nhận. Sáu câu không thêm dữ kiện ra ngoài dossier. |
| Khán giả và cấu trúc | Kèo cũ, đề nghị mới, cú bắt bẻ và nhận lịch khép mạch độc lập. Ở v1.1, lịch đổi sau đề nghị chốt giờ thay vì hiện cả chuyển đổi trước lời. |
| Giọng nhân vật và nhịp | Cap hỏi gọn, Gemma tự trào. Câu ngắn là lượt đối đáp có chủ ý. Đã xác minh luồng PCM của v1.1 giữ nguyên take và tiếng báo đã đối chiếu ở v1.0. Nghiệm thu cảm giác khi nghe thuộc Owner. |
| Hình và sản xuất | Đã xem 8 ảnh chính, các trạng thái sửa và đối chiếu với frame xuất. Mở đầu rõ một giày. Điện thoại hạ trước khi Cap nhìn được hai chân. Không hiện toàn ngưỡng trước cú lộ. |
| Nguồn và khả năng đăng | SFX-02 dùng đúng tệp local Pilot thuộc VA-04, do Owner tạo với ElevenLabs. Rà sổ VP-097, kiểm SRT nhúng khớp sidecar. Kiểm vùng giao diện Shorts trên máy thật vẫn cần làm. |

## Log phản biện

| Mã và mức | Mốc | Phát hiện bản đầu | Hậu quả | Sửa và đánh đổi | Kết quả kiểm lại |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ERR-S01 · Major cũ | S01, local SFX-02 | Hồ sơ Short cũ chưa khóa nguồn âm đúng tệp. | Không xác nhận được nguồn trước HG-2. | Dùng tệp Pilot Owner tạo, ghi path và hash. | Đóng trong phạm vi cue này. |
| ERR-S04 · Major | S04→S05 | V1.0 giữ điện thoại ngang ngực rồi nhảy sang góc chân. | Cap có thông tin chưa được thiết lập. | Thêm pose hạ máy ở 17,75s. Giữ Cap tại 19s và ngưỡng cửa tại 22s. | Đóng, kiểm frame 425→426 và frame 456. |
| ERR-S05 · Minor | S01 | Nhãn gọi hiện trước tiếng báo. | Mất nhịp ngắt chuẩn bị. | Hiện nhãn ở frame 35, sát tiếng báo 1,45s. | Đóng, kiểm frame 34→35. |
| ERR-S06 · Minor | S02/S03 | Cap và dấu lỗi nhỏ, lịch tiết lộ giờ mới quá sớm. | Hình giải nghĩa kém rõ. | Crop lớn vào Cap/laptop, giữ trạng thái thứ Sáu đến frame 248 (10,33s). | Đóng, kiểm các frame tương ứng. |
| ERR-S07 · Minor | S08 | Lịch đã nhận xuất hiện mà thiếu tín hiệu Gemma chọn. | Giảm quyền chủ động ở đoạn kết. | Cận điện thoại từ phía Gemma, chuyển trạng thái nhận ở 26,625s. | Đóng, kiểm frame 624 và 638→639. |
| ERR-S08 · Minor | S05→S06 | Hình nhỏ qua cuộc gọi có nền thảm dưới giày, khung lộ đặt giày bên ngoài trên sàn hành lang. | Lệch nhỏ khi soi continuity. Hình vẫn làm rõ một chân mang giày và một chân mang vớ. | Giữ để đủ thời gian đọc và tránh lộ đường ngưỡng quá sớm. Rà trực tiếp trên điện thoại khi nghiệm thu. | Mở ở mức Minor, không chặn HG-2. |

Kiểm độc lập đã xác nhận cú lộ ở frame 528, luồng PCM v1.1 khớp v1.0, phụ đề nhúng khớp sidecar và bản xuất giữ 28,000 giây. Không còn Critical hoặc Major. **HG-2 chờ Owner duyệt đúng bản v1.1.**
