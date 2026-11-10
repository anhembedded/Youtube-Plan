# AMN-11 — Software Engineering Thinking in the AI era (Tư duy kỹ sư phần mềm thời AI)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.5 (2026-11-10): Gate 2 PASS, theo Discover 0.5 · 0.4 (2026-11-10): sau kiểm độc lập lần 2 · 0.3: thêm góc hoạt hình mô phỏng · 0.2: sau kiểm độc lập · 0.1 (2026-11-10) |
| Trạng thái | **Gate 2 PASS vào De-risk có điều kiện** ([D-041](../../Decisions/D-041_amn11-gate2-pass-to-derisk.md), 2026-11-10); chưa duyệt sản xuất quy mô lớn |
| Nối với | Clarify G1, G2, C1; [Discover của ngách](Research/Discover.md); hồ sơ chính thức [Channel/README](Channel/README.md); epic [EPIC-007](../../../Tasks/epics/EPIC-007_discover-software-engineering-thinking/README.md) (Discover), [EPIC-008](../../../Tasks/epics/EPIC-008_derisk-software-engineering-thinking/README.md) (De-risk) |

## At a glance
*Engineering Thinking — Think beyond the code.* Video dọc 1–3 phút, lời đọc tiếng Việt, thuật ngữ tiếng Anh giữ nguyên, giải thích cách kỹ sư phần mềm suy nghĩ và ra quyết định: câu mở là một vấn đề có thật (nghịch lý AI, lỗi kỹ thuật, thế khó thiết kế, hành vi hệ thống), phần giải thích là hoạt hình mô phỏng chính cơ chế. Khán giả chính: lập trình viên junior đến trung cấp đang dùng AI. Đã kiểm: định vị, lợi thế chuyên môn của owner (phần mềm nhúng). Chưa đủ: bằng chứng thị trường, chi phí hoạt hình, mô hình kinh doanh. Bước tiếp: EPIC-008A (ngưỡng KPI, tiêu chí dừng), EPIC-008B (kiểm thử kỹ thuật race condition).

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Khoảng trống có thể có là khoảng trống ngôn ngữ: tìm khái niệm phần mềm bằng tiếng Việt thì video nhiều lượt xem nhất là tiếng Anh, Ấn Độ; video tiếng Việt có nhưng nhỏ (SRC-257). Kết quả tìm kiếm không phải lượng tìm kiếm. METR 2025 (chậm hơn 19%, tin nhanh hơn 20%) là nghiên cứu điển hình; vòng 2026 có dấu hiệu tăng tốc nhưng dữ liệu không đủ tin cậy (SRC-253, SRC-262). Chín nguyên tắc người xem AX-1 đến AX-9 ở [Channel/README §2](Channel/README.md).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Quy mô khán giả chưa đo: 530.000 của TopDev 2023 là lực lượng lao động công nghệ và CNTT, không phải số lập trình viên (SRC-261). Không dựa vào quảng cáo Shorts (10 triệu lượt xem Shorts hợp lệ trong 90 ngày, SRC-263); đường đáng nghiên cứu: video dài, tài trợ công cụ, sản phẩm số; RPM giữ Unknown.

## 3. Nguồn và quyền (DA-6)
Lập luận, kinh nghiệm và code tự viết; số liệu chỉ dùng dữ kiện có nguồn; không tư liệu bên thứ ba. Kinh nghiệm phần mềm nhúng của owner dùng được, không lộ nơi làm việc, mã, kiến trúc mật (A17, D-041).

## 4. Đối thủ (DA-7)
Tiếng Việt mạnh ở phỏng vấn thử và nghề; giải thích khái niệm đã đông ở tiếng Anh, có cả kênh hoạt hình (SRC-258); ở tiếng Việt video nhỏ, có hoạt hình hay không chưa đo.

## 5. Chính sách và rủi ro (DA-8)
Chính sách "inauthentic content" nhắm nội dung hàng loạt, lặp lại, thiếu giá trị khác biệt, không cấm giọng AI (SRC-228); mỗi video cần lập luận riêng (R-17, A18). Rủi ro riêng R-20 đến R-27.

## 6. Sản xuất và chi phí (DA-9)
Eleven v4 có tiếng Việt (SRC-254); công cụ hoạt hình chưa chọn, kiểm thử trước (EPIC-008B: chi phí lần đầu và chi phí biên).

## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Không cạn nguồn; nguy cơ nhờn (đổi bốn loại câu mở), đơn giản hóa quá mức (CH-4), thành kênh chống AI (CH-3); bẫy "có khán giả mà không ra tiền" là rủi ro lớn nhất.

## 8. Chấm theo Niche-Criteria
Lớp 0: không có ❌; CR-40, CR-41 ✅; CR-35, CR-36, CR-42 🟡. Lớp 1: CR-30, CR-31, CR-32, CR-33, CR-43 🟡. Lớp 2: CR-34 ✅; CR-23, CR-37, CR-39, CR-44 🟡; CR-38, CR-22 ❔. Chi tiết: [Discover §5](Research/Discover.md#5-chấm-theo-niche-criteria).

## 9. Kết luận và bước tiếp
Gate 2 PASS có điều kiện. De-risk sáu bước (EPIC-008): biên tập và ngưỡng; kiểm thử kỹ thuật; kiểm thử giọng và niềm tin; ba video thử (race condition; AI và nút thắt kiểm chứng; logic nghiệp vụ và GPIO); đọc khán giả; quyết định đầu tư. Owner duyệt ngưỡng KPI và lúc tạo kênh trước video đầu.
