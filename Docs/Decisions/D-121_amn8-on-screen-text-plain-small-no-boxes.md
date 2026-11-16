# D-121 — AMN-8: chữ trên hình là chữ trơn, nhỏ, không hộp; thẻ chỉ dùng cho thẻ kết hồ sơ

**Scope:** AMN-8, mọi video từ ngày này (bản Short và bản dài); bổ sung `CH-9`, `CH-15` ([Channel/README](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md))
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16, xem storyboard Short có nhiều thẻ chữ: *"chữ che nhiều cảnh quá, tui nghĩ là chỉ cần làm text là được, k cần box. mà có thể làm chữ nhỏ hơn cũng được. tui thấy tụi nó đâu quan trọng gì"*, rồi: *"cái này là quyết định cho toàn ngách luôn bạn"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |
| 🔵 Trợ lý soạn cách làm | chuyển lời owner thành quy tắc kiểm được |

## 1. Context
Storyboard Short cuộn Nam tuần (24 khung) dùng thẻ nhãn (`FX-07`, `FX-09`), thẻ nguồn (`FX-19`) và dòng định vị (`FX-20`) có hộp: nhiều cảnh bị che bớt tranh, trong khi nhãn chỉ nhắc lại điều lời đọc đã nói.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Giữ thẻ có hộp, thu nhỏ | Tách khỏi nền, dễ đọc | Vẫn che tranh |
| **B. Chữ trơn viền mảnh, nhỏ, không hộp; bỏ nhãn lặp lại lời đọc (chọn)** | Tranh hiện trọn; ít chữ cạnh tranh với phụ đề | Mất vài nhãn nhắc tên và năm |
| C. Bỏ hết chữ trên hình | Sạch nhất | Mất dấu cho người xem không bật tiếng |

## 3. Decision
🟢 **Chọn B.** Với AMN-8:
1. Chữ trên hình là **chữ trơn** (lớp `title` của cảnh, viền chữ mảnh, không hộp, không nền), cỡ cơ sở khoảng 44 px ở khung dọc (`title.size`, vidkit), ngắn một dòng; không thẻ `FX-07`, `FX-09`, `FX-19`, `FX-20` để làm nhãn.
2. Bỏ nhãn chỉ nhắc lại điều lời đọc vừa nói; chỉ giữ nhãn mang tên, năm hay số hiệu người xem cần nhìn thấy.
3. **Ngoại lệ duy nhất có hộp:** thẻ kết hồ sơ (`FX-21`, `CH-9`, D-062, D-066) vì là hồ sơ bảo tàng bắt buộc.
4. Dòng nguồn ảnh (`CH-9`) giữ như cũ.

## 4. Consequences
- Cập nhật `CH-9` và `CH-15` (một dòng trỏ tới D-121), quy trình `produce-video` (luật 2026-11-15), Short cuộn Nam tuần (đã bỏ thẻ, dùng chữ trơn).
- Video 01 đến 09 đã làm không sửa lại.
- Ảnh hưởng (mã): AX-3, AX-12, CH-9, CH-15, D-107, D-117.
