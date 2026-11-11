# D-049 — AMN-8: thử lời mời tương tác trong video, xen kẽ có và không có, từ video kế tiếp

**Scope:** AMN-8, mọi video chưa có brief (video 03 đã dựng xong nên chưa tính); thay yêu cầu PB-16 của video 01 và 02 ("không lời kêu gọi follow")
**Date:** 2026-11-10
**Status:** Accepted; nhóm "không lời mời" hết hiệu lực từ video 05 theo [D-054](D-054_amn8-subtle-comment-prompt-every-video.md)
**Decided by:** The owner: *"chọn B"* (chat, 2026-11-10), trả lời ba phương án do trợ lý nêu, trong đó trợ lý đề xuất B.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
PB-16 cấm lời kêu gọi follow trong loạt thử để KPI-3 đọc sạch. Mỗi video chỉ có khoảng 150 đến 250 lượt xem, KPI-3 (sub trên 1.000 lượt) không đọc riêng từng video được, nên cái giá của việc giữ PB-16 lớn hơn cái được ([Channel-Results](../Niches/AMN-8_Museum-Object-Stories/Channel-Results.md): 2 sub trên 412 lượt xem).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ PB-16 tới khi đọc 7 ngày của hai video | Mốc nền không có lời mời | Chậm; ít thông tin |
| B. Xen kẽ video có và không có lời mời, cùng khung giờ | Vẫn một biến; gộp nhiều video để đọc | Cần khoảng 4 video mỗi nhóm mới đọc được |
| C. Thêm lời mời ở mọi video | Nhanh | Không biết nó có hiệu quả không |

## 3. Decision
🟢 Phương án B, từ video kế tiếp chưa có brief; video 01 và 02 giữ nguyên.
- **Biến duy nhất:** một dòng mời trong cảnh cuối của video. Bình luận ghim (AX-9) có ở cả hai nhóm.
- **Dòng mời:** tối đa khoảng 3 giây, nằm trong giới hạn 40 từ của cảnh (CH-7); giọng trò chuyện, dạng câu hỏi mời bình luận kèm một lời hứa về video sau; không viết "like và subscribe"; cùng một khuôn chữ ở mọi video có lời mời, chỉ đổi phần liên quan tới hiện vật. Không dùng kiểu kết "xem lại" để tăng lượt xem lặp.
- **Xen kẽ:** video có, video không, lần lượt; cùng khung giờ và nhịp (D-038). Brief của từng video ghi nhóm của nó ở yêu cầu thay PB-16.
- **Đo:** KPI-3 (sub trên 1.000 lượt xem), bình luận trên 1.000 lượt xem (AX-9) và KPI-4, gộp theo nhóm. Đọc khi mỗi nhóm có ít nhất 4 video đủ 7 ngày (ví dụ); chưa đủ thì ghi "chưa đọc được", không kết luận. Biến gây nhiễu (chủ đề, kiểu câu mở, giờ đăng) ghi ở `Results.md`.
- Giả định mới A21 ở [Discover AMN-8](../Niches/AMN-8_Museum-Object-Stories/Research/Discover.md).

## 4. Consequences
- Brief video kế tiếp thay PB-16 bằng yêu cầu của nhóm có hoặc không có lời mời.
- Trailer kênh chưa quyết; là việc riêng, không ảnh hưởng biến này nếu làm trước khi bắt đầu nhóm.
- Ảnh hưởng (mã): A12, A21, R-12, KPI-3, KPI-4, D-038.
