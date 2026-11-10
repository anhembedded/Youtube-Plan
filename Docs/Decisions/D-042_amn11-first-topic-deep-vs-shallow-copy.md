# D-042 — AMN-11: chủ đề kiểm thử kỹ thuật và video thử đầu là deep copy và shallow copy với tài nguyên bên ngoài

**Scope:** AMN-11 De-risk (EPIC-008B, EPIC-008D)
**Date:** 2026-11-10
**Status:** Accepted
**Decided by:** The owner: *"tui muôn deepcopy vs shllow copy được ko? có nhiều người chỉ hiểu nó là copy luôn memory, nhưng thực chất là có thể là webscjet hoặc các tài nguyên khác v.v.. tui định giật tít bằng chủ để này, bạn có quyền bác bỏ"* (chat, 2026-11-10, SRC-265). Trợ lý không bác bỏ, có điều chỉnh cách nói (§3).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Lộ trình De-risk (D-041) chọn race condition cho kiểm thử kỹ thuật và video thử đầu vì không phụ thuộc phiên bản AI, mô phỏng được, có code kiểm, có trạng thái đúng và sai, đo được mức hiểu. Owner đề xuất deep copy và shallow copy, với ý: nhiều người hiểu copy là "chép luôn bộ nhớ", trong khi đối tượng có thể giữ tài nguyên bên ngoài (WebSocket, file, kết nối).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Deep copy và shallow copy với tài nguyên bên ngoài | Đạt cả năm lý do chọn race condition; hiểu lầm phổ biến ở khán giả chính (junior); hình là đồ thị tham chiếu, dùng lại cho coupling, dependency injection; câu mở mạnh | Dễ nói quá ("deep copy chép luôn WebSocket"): phải nói theo từng ngôn ngữ |
| B. Race condition như kế hoạch | Kiểm hình dòng thời gian, đồng thời | Kém gần khán giả junior hơn; owner muốn A |

## 3. Decision
🟢 Phương án A. Cách nói đúng (đã chạy code kiểm, 2026-11-10, Python 3.13 và C++ g++): shallow copy làm hai đối tượng dùng chung một socket, bản gốc đóng thì bản sao cũng mất kết nối; `copy.deepcopy` của Python báo `TypeError: cannot pickle 'socket' object`; trong C++, hàm sao chép mặc định chép con số file descriptor, hủy hai đối tượng thì `close` chạy hai lần, lần hai lỗi. Bài học: sao chép là chuyện ai sở hữu tài nguyên, không chỉ là chép bộ nhớ. Race condition chuyển xuống video sau.

## 4. Consequences
- EPIC-008B kiểm thử bằng chủ đề này; EPIC-008D video 1 đổi theo.
- Thêm dòng vào bảng khái niệm cần cẩn thận (CH-4).
- Ảnh hưởng (mã): A15, A19, CH-4, R-21, R-25, EPIC-008B, EPIC-008D.
