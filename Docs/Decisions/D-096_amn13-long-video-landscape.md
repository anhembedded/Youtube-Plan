# D-096 — AMN-13: video dài dựng khung ngang 16:9 (1920×1080)

**Scope:** AMN-13; video dài của ngách; [Pilot-Brief của Vịnh Bắc Bộ](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/01_EDITORIAL_DIRECTION.md) (mục 3, điểm mở về hướng khung hình)
**Date:** 2026-11-14
**Status:** Accepted
**Decided by:** The owner: *"Khung ngang"* (chat, 2026-11-14), trả lời câu hỏi video dài dựng khung ngang hay khung dọc. Dịch: khung ngang.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
[D-088](D-088_amn13-start-shorts-long-form-main.md) đặt video dài là nội dung chính. Các video AMN-8 dựng dọc 1080×1920; công cụ vẽ bản đồ của dự án (`maps.py`) chỉ dựng khung dọc. Brief của Vịnh Bắc Bộ ghi hướng khung hình là điểm mở.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| **A. Ngang 1920×1080 (chọn)** | Khung chuẩn của video dài; hợp màn hình máy tính và TV của khán giả Mỹ; bản đồ ven biển hợp khung ngang | Shorts dọc phải dựng lại khung; cần thêm một tuỳ chọn khung ngang cho công cụ bản đồ |
| B. Dọc 1080×1920 | Dùng nguyên quy trình AMN-8; cắt Shorts dễ | Video 10 phút dọc xem trên máy tính bị viền đen hai bên |

## 3. Decision
🟢 Video dài của AMN-13 dựng khung ngang 1920×1080, 30 khung hình mỗi giây. Ba Shorts dựng riêng ở khung dọc 1080×1920 từ cùng nghiên cứu (D-088, PB-13), không cắt cơ học từ khung ngang.

## 4. Consequences
- `maps.py` có thêm khóa `size` (mặc định vẫn 1080×1920) để vẽ bản đồ ngang; ba bản đồ của video đầu vẽ từ dữ liệu Natural Earth (miền công cộng, D-022): không biên giới, không tên biển, khung không chạm Hoàng Sa và Trường Sa.
- `pack.json` của AMN-13 (bản đề xuất) đặt riêng; kiểu hiển thị (phụ đề, thẻ cuối, giới hạn hình đứng) do owner duyệt.
- Kit lấy độ dài cảnh từ giọng: hình chuyển động và `scenes.json` dựng sau khi có giọng. Dựng một video ngang 10 phút mất nhiều thời gian máy hơn mẫu 72 giây (kit ghi khoảng 5 đến 6 phút cho 72 giây ở khung dọc); chưa đo ở khung ngang.
- Ảnh hưởng (mã): A25, A28, D-088.
