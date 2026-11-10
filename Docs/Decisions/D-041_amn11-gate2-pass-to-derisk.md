# D-041 — AMN-11 qua Gate 2 vào De-risk có điều kiện; tiếng Việt cho loạt thử; mở rộng C1 cho bài giải thích kỹ thuật; tạm dừng kiểm độc lập bằng trợ lý

**Scope:** AMN-11 (tư duy kỹ sư phần mềm thời AI); Clarify C1, G2; danh mục ngách (D-040); quy trình kiểm độc lập (D-035, D-015)
**Date:** 2026-11-10
**Status:** Accepted
**Decided by:** The owner: *"update plan theo review này, và ko cần sonet review nữa, cho đến khi toi chỉ định"* (chat, 2026-11-10, SRC-264), kèm bản review bên ngoài kết luận *"PASS – Proceed to De-risk"* có điều kiện. Trợ lý hiểu câu này là owner chấp nhận các khuyến nghị của bản review; owner có thể đổi bất kỳ điểm nào.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Discover mỏng của AMN-11 bản 0.4 không tìm thấy gì loại ngách ([Discover AMN-11](../Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md)). Bản review owner dán vào chat chấm 8,3/10, chỉ ra hai lỗi dữ liệu (con số 530.000 không phải số lập trình viên; METR đã có cập nhật 2026), đề xuất 14 chỉnh sửa (FIX-01 đến FIX-14) và lộ trình De-risk sáu bước. Trợ lý đã kiểm các dữ kiện mới trên trang gốc (SRC-261, SRC-262, SRC-263).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Qua Gate 2 có điều kiện, De-risk theo sáu bước, bắt đầu bằng kiểm thử kỹ thuật nhỏ | Kiểm giả định có thể giết ngách trước khi sản xuất nhiều | Chậm hơn làm video ngay |
| B. Chưa qua; Discover sâu thêm | Thêm số đo thị trường | Số đo thật chỉ có từ video thật (D-015) |
| C. Bỏ ngách | — | Không có lý do loại ngách |

## 3. Decision
🟢 Phương án A, gồm:
1. **Gate 2: PASS vào De-risk, chưa duyệt sản xuất quy mô lớn.** AMN-11 chiếm chỗ thứ hai của danh mục; AMN-9 tạm hoãn (D-040).
2. **Ngôn ngữ của loạt thử (G2, riêng AMN-11):** lời đọc tiếng Việt, giữ thuật ngữ tiếng Anh, giải thích bằng tiếng Việt. Không làm song ngữ trong loạt thử; xét chuyển thể tiếng Anh sau khoảng 10–15 video.
3. **Kênh riêng cho AMN-11** (DL1); việc tạo tài khoản và đăng bài vẫn cần owner duyệt từng lần (C7).
4. **Clarify C1 mở rộng:** thêm loại nội dung "bài giải thích kỹ thuật dựa trên khái niệm" (concept-driven technical explainer): tình huống kỹ thuật tự dựng, mô hình mô phỏng có ghi giả định, code tự viết, nghiên cứu điển hình công khai có nguồn, tình huống ghép từ các kiểu lỗi phổ biến nhưng không trình bày như sự kiện có thật.
5. **Q-018 đã trả lời:** owner có kinh nghiệm nghề nghiệp ở phần mềm nhúng (vi điều khiển, Linux nhúng): trừu tượng phần cứng, kiến trúc driver và ứng dụng, RTOS và đồng thời, kiểm thử không cần phần cứng, dependency injection, gỡ lỗi và độ tin cậy. Giới hạn: không lộ nơi làm việc, khách hàng, mã nguồn, kiến trúc mật hay sản phẩm chưa ra mắt; mọi ví dụ công khai viết mới; phân biệt kinh nghiệm trực tiếp với kiến thức chung; kiểm khẳng định kỹ thuật với nguồn chính thức.
6. **Công cụ hoạt hình:** chưa chọn; được phép làm kiểm thử kỹ thuật nhỏ (Manim, mở rộng công cụ dựng hiện có, hoặc một công cụ khác) trước khi chọn; chọn công cụ là quyết định riêng sau kiểm thử.
7. **Kiểm độc lập bằng trợ lý tạm dừng** cho tới khi owner chỉ định lại (thay phần "kiểm độc lập" của D-015 và hai lăng kính của D-035 trong thời gian này; trợ lý vẫn tự kiểm theo quy tắc dữ liệu).

## 4. Consequences
- Discover AMN-11 bản 0.5 sửa theo FIX-01 đến FIX-14; hồ sơ chính thức `Channel/` của AMN-11 lập từ các điểm đã duyệt; epic De-risk EPIC-008.
- Clarify C1 thêm ngoại lệ; Q-018 đóng.
- Ảnh hưởng (mã): G1, G2, G4, C1, DL1, O1, A13 đến A19, R-20 đến R-27, Q-018, D-015, D-035, D-040, EPIC-007, EPIC-008.
