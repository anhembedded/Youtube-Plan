# D-038 — AMN-8: bỏ lệnh chờ 7 ngày giữa các video; đăng đều khoảng 3 video một tuần, đọc mỗi video khi đủ 7 ngày

**Scope:** AMN-8, video thử 02 trở đi; thay phần "chờ" của [D-032](D-032_amn8-second-pilot-timed.md)
**Date:** 2026-11-07
**Status:** Accepted
**Decided by:** The owner: *"ok"* (chat, 2026-11-07, SRC-241), trả lời ba phương án dưới đây, trong đó trợ lý đề xuất A. Owner trước đó hỏi: *"kiểm tra 1 ngách mà phải chờ cả tháng sao? rùi cái thực toán tần xuất up video của 2 nền tảng. mình k tính toán tới sao"*.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
D-032 giữ video 02 tới khi đọc xong số liệu 7 ngày của video 01, với lý do đăng thêm sẽ làm nhiễu số liệu. Lý do đó yếu: KPI-1, KPI-2, KPI-4 được các nền tảng tính riêng cho từng video; YouTube có số người đăng ký mới theo từng video (KPI-3; TikTok và Facebook chưa kiểm). [Chiến lược kiểm chứng §3](../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md) đã ghi nhịp ví dụ 20 video trong 6 đến 8 tuần. Chờ 7 ngày mỗi video thì 20 video mất khoảng 20 tuần. Trợ lý không tìm thấy trang chính thức nào của YouTube hay TikTok nêu số video nên đăng; các con số trên blog không dùng làm căn cứ.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Bỏ lệnh chờ; đăng đều khoảng 3 video một tuần, cùng khung giờ, ba nền tảng; đọc mỗi video khi đủ 7 ngày | 20 video trong khoảng 7 tuần, đúng nhịp ví dụ của chiến lược; giữ đủ vòng kiểm | Video làm trước Plan có thể phải sửa nếu Gate 3 tìm ra vấn đề lớn |
| B. 1 video mỗi ngày | Khoảng 3 tuần | Phải giảm số vòng kiểm mỗi video |
| C. Giữ D-032: chờ tới 2026-11-14 | Không đổi gì | Chậm; không có lý do đo lường thật |

## 3. Decision
🟢 Phương án A. Nhịp đăng giữ nguyên trong cả loạt để không thành biến gây nhiễu. Gate 3 vẫn kết luận khi có số liệu 7 ngày của video 01 (sớm nhất 2026-11-14); Plan ngay sau đó; video làm trước được tính vào loạt nếu Plan giữ định dạng.

## 4. Consequences
- D-032 bị thay ở phần "không đăng trước khi đọc KPI video 01"; phần ghi giờ (KPI-7) giữ nguyên.
- Video 02 đăng khi owner nghiệm thu bản dựng.
- Ảnh hưởng (mã): D-032, KPI-1 đến KPI-7, O5, AC6, C3, CR-44, EPIC-006E, EPIC-006J.
