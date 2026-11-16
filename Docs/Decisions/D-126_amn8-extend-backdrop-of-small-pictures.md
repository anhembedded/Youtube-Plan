# D-126 — Ảnh nhỏ hơn khung được mở rộng nền, làm tự động

**Scope:** dựng video bằng vidkit, mọi ngách (dùng đầu tiên cho Short cuộn Nam tuần, `VA-27`)
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: *"gen thêm background để cái hình cái hộp nó hòa màu sắc đi"*, rồi: *"tạo nền mở rộng là rule luôn nhé, nếu hình nào có thể có nền mở rộng thì nên tự động tạo"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | quy tắc và câu trích |
| 🔵 Trợ lý soạn | điều kiện và cách làm |

## 1. Context
Khi máy lùi ra để thấy cả một ảnh đối tượng (hộp, cuộn, bình), ảnh nhỏ hơn khung dọc và phần còn lại là một dải màu phẳng, lệch màu với nền của ảnh. Owner muốn nền hòa với ảnh.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Dải màu phẳng lấy từ góc ảnh (cũ) | Không phải làm gì | Lệch màu, thấy rõ mép ảnh |
| **B. Mở rộng nền của chính ảnh, tự động (chọn)** | Hòa màu, không thêm nội dung | Mỗi ảnh một tệp mới |
| C. Cắt ảnh cho vừa khung | Không có dải trống | Mất phần của vật |

## 3. Decision
🟢 **Chọn B, làm thành quy tắc.** Khi một ảnh tĩnh hiện nhỏ hơn khung (nhìn cả ảnh, hoặc camera lia ra ngoài mép) và mép ảnh là nền trơn (nền studio, lụa, giấy), người dựng tự tạo bản mở rộng nền, không cần hỏi owner:
1. Chỉ nối tiếp nền trơn có sẵn (màu, độ chuyển sáng tối); không thêm vật, chữ hay chi tiết.
2. Bản mở rộng là một tài sản mới có số `VA-nn` riêng, ghi trong sổ tài sản của video là "tự làm từ `VA-mm`"; ảnh gốc giữ nguyên.
3. Cỡ bản mở rộng đúng khung đích khi thấy cả ảnh (cho khung 1080 × 1920 và ảnh rộng 4000 px là 4000 × 7111).
4. Mép ảnh không trơn (phong cảnh, đám đông): không tự bịa nền; chọn cách khác (cắt, giữ dải màu) và báo owner.
5. Nhìn khung thật trước khi giao: chỗ nối không thấy vệt.

🔵 Công cụ tạo tự động trong vidkit là việc sau (TODO → vidkit: một lệnh nhận `VA-mm`, cỡ khung và trả `VA-nn`); đến lúc đó người dựng làm theo cách đã dùng cho `VA-27`.

## 4. Consequences
- Ảnh hưởng (mã): AX-3, D-121, D-122, D-124.
- `VA-27` (hộp sơn mài, nền mở rộng) dùng ở SC-9 của Short.
