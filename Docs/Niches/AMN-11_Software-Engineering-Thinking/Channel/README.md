# Chỉ mục thông số và nguyên tắc chính thức của kênh (AMN-11: Engineering Thinking)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-10): lập khi qua Gate 2 ([D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md)) |
| Trạng thái | **Chính thức** — chỉ chứa điều owner đã duyệt; nghiên cứu và phương án bị loại ở [`../Research/`](../Research/Discover.md) |
| Ngách | [AMN-11 — Tư duy kỹ sư phần mềm thời AI](../Niche.md) |
| Tiếp theo | Mọi brief video của AMN-11 truy vết CH-1 đến CH-6 và AX-1 đến AX-9; tên kênh, hồ sơ và thông số nền tảng thêm khi owner duyệt tạo kênh |

## At a glance
| | |
| :--- | :--- |
| Lời hứa | *Engineering Thinking — Think beyond the code.* Hiểu cơ chế, ràng buộc, quan hệ phụ thuộc và cái giá của lựa chọn kỹ thuật; không chỉ biết viết code |
| Điều người xem mang về | Mô hình tư duy tốt hơn, quyết định kỹ thuật tốt hơn; không phải thêm công thức code |
| Chưa có | Tên kênh, hồ sơ, thông số nền tảng (chờ owner duyệt tạo kênh); công cụ hoạt hình (chờ kiểm thử, EPIC-008B) |

## 1. Sổ thông số và nguyên tắc chính thức (CH-1 đến CH-6)
| ID | Nội dung chính thức | Nguồn nghiên cứu và quyết định |
| :--- | :--- | :--- |
| CH-1 | **Định vị và khán giả.** Giải thích cách kỹ sư phần mềm suy nghĩ và ra quyết định, qua hoạt hình mô phỏng chính cơ chế của phần mềm và hệ thống. Khán giả chính: lập trình viên junior đến trung cấp (khoảng 1–5 năm), đang dùng AI và muốn giỏi hơn về thiết kế, kiểm chứng. Khán giả phụ: sinh viên năm cuối CNTT, người tự học có nền tảng, QA, DevOps | [Research/Discover §3, DA-3](../Research/Discover.md); D-041 |
| CH-2 | **Ngôn ngữ của loạt thử.** Lời đọc tiếng Việt; thuật ngữ tiếng Anh giữ nguyên trên màn hình và trong lời; giải thích bằng tiếng Việt. Không song ngữ trong loạt thử | [Research/Discover §6, G2](../Research/Discover.md); D-041 |
| CH-3 | **Nguyên tắc biên tập.** (a) Câu mở là một vấn đề có thật dẫn vào một nguyên lý bền, luân phiên bốn loại: nghịch lý AI, lỗi kỹ thuật, thế khó thiết kế, hành vi hệ thống; không bắt mọi video mở bằng AI. (b) Bối cảnh trước lời khuyên: nêu điều kiện, ràng buộc, cái giá của lựa chọn trước khi kết luận; không khẩu hiệu tuyệt đối. (c) Cân bằng về AI: có video AI làm tốt, có video AI gây lỗi, có video lỗi nằm ở cách kỹ sư thiết kế quy trình; không thành kênh chống AI. (d) Khẳng định về nghiên cứu nêu đúng bối cảnh (ví dụ METR 2025 là nghiên cứu điển hình, không mô tả năng suất hiện nay) | [Research/Discover §3 SL-04, §4.2a, R-22, R-27](../Research/Discover.md); D-041 |
| CH-4 | **Tính trung thực của mô hình và hoạt hình.** Hoạt hình phải thể hiện trung thực mô hình đã nêu, không chỉ là hình thuyết phục cho kết luận. Mỗi mô hình có thẻ: mã mô hình, mục đích, ranh giới hệ thống, thành phần, biến, điều kiện đầu, giả định, quy tắc chuyển trạng thái, hành vi kỳ vọng, cách kiểm, giới hạn. Mô hình chỉ minh họa cơ chế, không làm bằng chứng cho luận điểm; ẩn dụ (ví dụ "lãi" của technical debt) ghi là ẩn dụ. Tách ba tầng: mô hình kỹ thuật (module, phụ thuộc, trạng thái, sự kiện, hàng đợi) → lớp mô phỏng (trạng thái theo thời gian hoặc theo bước) → lớp vẽ (công cụ hoạt hình chỉ hiển thị) | [Research/Discover R-24, R-25](../Research/Discover.md); D-041 |
| CH-5 | **Hệ thống niềm tin.** Giải thích kỹ thuật và ví dụ thật; nguồn chính thức (tài liệu, nghiên cứu, RFC); code chạy được công khai cho video có code (kho mã của kênh, viết mới); ghi giả định mô hình; phân biệt dữ kiện, cách hiểu, ý kiến; sửa lỗi công khai; giới thiệu nền tảng kỹ thuật của người làm (phần mềm nhúng) mà không lộ nơi làm việc, khách hàng, mã hay kiến trúc mật | [Research/Discover R-23, R-26, A14, A17](../Research/Discover.md); D-041 |
| CH-6 | **Ranh giới với AMN-9.** Câu hỏi về việc làm, nghề nghiệp, thị trường lao động, thay đổi ngành thuộc AMN-9. Câu hỏi về quyết định kỹ thuật, cơ chế, chất lượng phần mềm, hành vi hệ thống thuộc AMN-11. Ví dụ "AI có thay junior không": nói về thị trường lao động là AMN-9; nói junior cần hiểu kiến trúc, kiểm thử, yêu cầu để kiểm soát code AI sinh ra là AMN-11 | [Research/Discover §3 SL-05, SL-07](../Research/Discover.md); D-040, D-041 |

### Khái niệm cần cẩn thận (CH-4)
| Khái niệm | Không được nói thành |
| :--- | :--- |
| Coupling | Mọi thay đổi một module đều làm vỡ module khác |
| Race condition | Đồng nhất race condition với data race ở mọi ngôn ngữ |
| Observer | Dùng Observer là tự động lỏng phụ thuộc |
| Technical debt | Có một hàm chung tính "lãi" cho mọi codebase |
| Bottleneck | Chỗ nhiều việc nhất là nút thắt; phải xác định ràng buộc của hệ thống |
| Conway's Law | Quy luật định mệnh; đây là quan sát về quan hệ cấu trúc giao tiếp và cấu trúc hệ thống |
| Deep copy, shallow copy | "Deep copy chép luôn bộ nhớ, chép luôn WebSocket": deep copy chép đồ thị đối tượng trong chương trình; tài nguyên bên ngoài (socket, file, kết nối) không chép được theo cách đó, mỗi ngôn ngữ xử lý khác nhau (báo lỗi, chép handle, cấm sao chép) (D-042) |

## 2. Nguyên tắc trải nghiệm người xem (AX-1 đến AX-9)
Bản đầy đủ có bằng chứng và cách đo: [Research/Discover §4.2a](../Research/Discover.md). AX-1 lý do dừng trong 2 giây; AX-2 nhận ra tình huống của mình; AX-3 thấy cơ chế chạy (đo giữ người xem, hiểu, chuyển giao); AX-4 thấy cái giá của lựa chọn; AX-5 mang về một câu kiểm tra; AX-6 tin người nói; AX-7 hiểu từng câu với thuật ngữ tiếng Anh giữ nguyên; AX-8 một câu hỏi để bình luận; AX-9 bối cảnh trước lời khuyên.
