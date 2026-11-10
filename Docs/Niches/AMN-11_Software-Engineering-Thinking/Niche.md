# AMN-11 — Software Engineering Thinking in the AI era (Tư duy kỹ sư phần mềm thời AI)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.4 (2026-11-10): theo Discover 0.4 sau kiểm độc lập lần 2 · 0.3 (2026-11-10): thêm góc hoạt hình mô phỏng (SRC-260) · 0.2 (2026-11-10): theo Discover 0.2 sau kiểm độc lập · 0.1 (2026-11-10) |
| Trạng thái | Ứng viên; Discover mỏng xong và đã kiểm độc lập; chờ owner duyệt Gate 2 ([D-040](../../Decisions/D-040_discover-amn11-software-engineering-thinking.md)) |
| Nối với | Clarify G1, G2; [Discover của ngách](Research/Discover.md); epic [EPIC-007](../../../Tasks/epics/EPIC-007_discover-software-engineering-thinking/README.md) |

## At a glance
Video dọc 1–3 phút giải thích cách kỹ sư phần mềm suy nghĩ và ra quyết định: mở bằng một hiểu lầm về AI hoặc một câu hỏi khó (góc SL-04), giải thích bằng hoạt hình mô phỏng chính cơ chế của phần mềm và hệ thống (SL-06, SL-07), cho người làm phần mềm Việt Nam trước. Đạt ở câu mở và nhu cầu kế bên; một phần ở khoảng trống (người Việt tìm khái niệm phần mềm thì gặp video tiếng Anh nhiều lượt xem, video tiếng Việt có nhưng nhỏ, SRC-257; khoảng trống hoạt hình chưa đo) và lợi thế (hoạt hình sao chép được), kho chủ đề (chưa đếm), chính sách (R-17); chưa biết ở doanh thu (RPM tiếng Việt), lợi thế và thỏa thuận bảo mật của owner (Q-018, A17), niềm tin vào giọng AI không lộ mặt. Owner cần quyết: Gate 2, tiếng Việt (G2), công cụ hoạt hình (G4), kênh riêng, câu chữ C1, chỗ của AMN-9.

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Video tiếng Việt về thiết kế và kiến trúc phần mềm phần lớn đã cũ; góc "dùng AI sai cách" đã có video dài (SRC-250); tìm khái niệm phần mềm bằng tiếng Việt thì video nhiều lượt xem nhất là tiếng Anh, Ấn Độ, video tiếng Việt phần lớn dưới 20 nghìn lượt (SRC-257). Hiểu lầm về AI có số đo làm câu mở, với giới hạn của nó (SRC-253: 16 lập trình viên có kinh nghiệm, công cụ đầu 2025, chậm hơn 19% nhưng tin nhanh hơn 20%). Tám nguyên tắc người xem AX-1 đến AX-8 ở [Discover §4.2a](Research/Discover.md#42a-trải-nghiệm-người-xem-ax-thêm-2026-11-10).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
73% người trả lời khảo sát dùng trợ lý code hằng ngày (SRC-252). Khán giả cốt lõi khoảng 530.000 người làm phần mềm năm 2023 (SRC-255): nhỏ so với mức chia doanh thu Shorts (R-13, R-20), dù người xem thật rộng hơn; RPM chưa có nguồn đo.

## 3. Nguồn và quyền (DA-6)
Lập luận, kinh nghiệm và code tự viết; số liệu từ khảo sát và nghiên cứu công khai, chỉ dùng dữ kiện. Không cần tư liệu bên thứ ba. Kho chủ đề chưa đếm; kinh nghiệm của owner có thể vướng thỏa thuận bảo mật (A17).

## 4. Đối thủ (DA-7)
Kênh tiếng Việt mạnh ở phỏng vấn thử và nghề (Việt Trí Đạo, Phạm Huy Hoàng); giải thích khái niệm đã đông ở tiếng Anh, có cả kênh hoạt hình (CodeAesthetic, Core Dumped, SRC-258); ở tiếng Việt video nhỏ, có hoạt hình hay không chưa đo (SRC-257, mẫu một ngày).

## 5. Chính sách và rủi ro (DA-8)
R-17 (khuôn lặp, giọng AI) áp như mọi ngách; rủi ro riêng: nói sai về kỹ thuật (R-21), nhờn chủ đề AI (R-22), không tin giọng AI (R-23), mô hình minh họa bị hiểu là dự báo (R-24).

## 6. Sản xuất và chi phí (DA-9)
Eleven v4 có tiếng Việt (SRC-254); hình là hoạt hình mô phỏng; một phương án công cụ là Manim (Python, MIT, SRC-259), owner chọn và cho phép thử; tốn công hơn sơ đồ tĩnh, chưa ước tính, đo bằng một đoạn thử 2 phút (A15, CR-22).

## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Không cạn nguồn; có nguy cơ nhờn và mất lợi thế nếu thiếu góc người trong cuộc; bẫy "có khán giả mà không ra tiền" rõ nhất (DS-3, A16).

## 8. Chấm theo Niche-Criteria
Lớp 0: không có ❌; CR-40, CR-41, CR-42 ✅; CR-35, CR-36 🟡 (chi phí hình chưa đo, R-17). Lớp 1: CR-30, CR-32, CR-43 ✅; CR-31 🟡 (khoảng trống ngôn ngữ, hình thức chưa đo); CR-33 🟡 (hoạt hình có thể là lợi thế nhưng sao chép được; Q-018). Lớp 2: CR-34 ✅; CR-23, CR-37, CR-39, CR-44 🟡; CR-38, CR-22 ❔. Chi tiết: [Discover §5](Research/Discover.md#5-chấm-theo-niche-criteria).

## 9. Kết luận và bước tiếp
Không có gì loại ngách ở bản mỏng. Đề xuất: trả lời Q-018 (cả thỏa thuận bảo mật), rồi vào De-risk với một video thử góc SL-04 (hiểu lầm hoặc câu hỏi phỏng vấn) có phần hình hoạt hình mô phỏng (SL-06) để đo A13 đến A15 và A19; quyết đường tiền (video dài, tiếng Anh song song) ở Plan. Owner duyệt Gate 2.
