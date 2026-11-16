# D-123 — Hướng dẫn thiết kế cảnh rút từ góp ý của owner, viết như lời dặn cho người dựng

**Scope:** dựng video bằng vidkit, mọi ngách (rút từ AMN-8); nháp tới khi owner duyệt
**Date:** 2026-11-16
**Status:** Proposed (chờ owner duyệt)
**Decided by:** Chờ owner. Yêu cầu của owner, chat 2026-11-16: *"tui nói mấy cái mà máy k check dc kìa các rule tổng thể, loại cảnh nào thì nên tạo bố cục, dựng video như nào"*, rồi: *"viết kiểu system prompt á, đừng làm quá cứng"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner yêu cầu | có câu trích |
| 🔵 Trợ lý soạn | chuyển góp ý thành hướng dẫn, chưa được duyệt |

## 1. Context
Owner xem bản dựng Short cuộn Nam tuần và viết tám góp ý ([Review-1](../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Owner-Review/Review-1.md)). Các góp ý dùng lại được cho video khác, nhưng lint của bộ công cụ chỉ kiểm được vài điều máy đo được.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Chỉ thêm quy tắc lint | Máy tự bắt | Chỉ bắt được ít điều; không nói loại cảnh nào dựng thế nào |
| **B. Hướng dẫn mềm cho người dựng: tư duy, kiểu cảnh thường gặp, lý do (đề xuất)** | Phủ phần máy không kiểm; người dựng vẫn tự quyết từng cảnh | Phụ thuộc vào việc người dựng đọc và làm theo |
| C. Bảng cấm cứng | Dễ kiểm | Owner không muốn quá cứng; cảnh đặc biệt bị ép khuôn |

## 3. Decision
🔵 **Đề xuất B.** Hướng dẫn nằm trong quy trình dựng bằng vidkit, tệp `scene-design.md` ở thư mục `references` của quy trình `use-vidkit` dưới `.agents`: viết như lời dặn cho người dựng, nêu điều cần để mắt tới, mười kiểu cảnh thường gặp và lý do; làm khác thì nói rõ lý do với owner. Các mức thời gian trong đó là mức khởi đầu chưa đo.

## 4. Consequences
- Người dựng đọc hướng dẫn trước khi viết `scenes.json` và khi đề xuất khung hình; vòng xem bản dựng dùng nó làm tham chiếu.
- Ba điều máy có thể kiểm là việc sau (cảnh gần như không đổi quá lâu, chữ hiện trước lời đọc, phụ đề đè đồ họa).
- Ảnh hưởng (mã): CH-15, AX-3, AX-6, AX-11, AX-12, D-113, D-119, D-121, D-122.
