# D-009 — Hình ảnh pilot: clip bản đồ CAM-1 cộng đồ họa dữ liệu tự vẽ; CAM-2, CAM-3 và ảnh AI là tùy chọn

- **Scope:** Project ([EPIC-001C3](../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C3_pilot-map-visual.md), Gate 3 De-risk)
- **Date:** 2026-11-03
- **Status:** Accepted (quyết định mức B dựa trên bằng chứng; phần dùng công cụ ảnh AI vẫn cần owner duyệt)
- **Decided by:** Trợ lý, sau khi owner báo chỉ làm được CAM-1 và hỏi về slide AI (chat, 2026-11-03)
- **Answers:** cách thay CAM-2, CAM-3 của [S-3](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S3_pilot-map-visual.md)

| Nhãn (Label) | Ý nghĩa |
| :--- | :--- |
| ✅ Fact | Dữ kiện đã được kiểm chứng từ nguồn định danh kèm ngày kiểm tra |
| 🔵 Proposed | Lựa chọn của trợ lý dựa trên bằng chứng, owner có thể bác bỏ |

## 1. Vấn đề
CAM-2 và CAM-3 cần toạ độ mà ta chưa có (xem [Clip-Spec §2](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Clip-Spec.md)); owner chỉ làm được CAM-1. Cần hình ảnh cho các phần còn lại của kịch bản (khoảng 11 phút).

## 2. Các phương án
| Phương án | Bằng chứng và đánh đổi |
| :--- | :--- |
| A. Đồ họa dữ liệu tự vẽ từ bảng dữ kiện (mặt cắt độ cao, dòng thời gian, thẻ thời tiết, bảng nhân sự) | Không dùng tư liệu bên thứ ba (C1); mỗi con số có F-nn; không cần toạ độ; là giá trị gia tăng thật (SRC-5: "educational value"). Rủi ro: hình tĩnh trong nhiều phút dễ đơn điệu |
| B. Slide ảnh do AI tạo | Cần chọn công cụ và chi tiền (cần owner duyệt, Q-002). Trang SRC-5 liệt kê "image slideshows ... with minimal or no narrative, commentary, or educational value" là nội dung lặp lại, ít giá trị; kịch bản của ta có lời đọc phân tích nên không rơi vào định nghĩa đó, nhưng hình AI thêm ít giá trị. Ảnh AI trông như thật về một địa điểm hay sự kiện có thật có nguy cơ phải khai báo (SRC-6, S-5 §2); ảnh kiểu minh họa nghệ thuật ít hơn. Khó giữ nhất quán giữa các ảnh |
| C. Thêm clip Earth Studio (CAM-2, CAM-3) | Cần toạ độ chính xác; owner đã nói rất khó |

## 3. Decision
🔵 Dùng phương án A làm nền, kèm CAM-1:
- **Nền:** CAM-1 cho địa điểm, và năm đồ họa dữ liệu ([Docs/Assets/Graphics](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Graphics/README.md)) gắn từng phần của kịch bản.
- **Tùy chọn:** ảnh chụp màn hình Earth Studio ở vài góc khác (cùng vùng), và tối đa vài ảnh AI kiểu minh họa nghệ thuật, chỉ khi owner duyệt công cụ. CAM-2 và CAM-3 giữ làm tùy chọn khi owner có thời gian.
- **Cách giảm đơn điệu:** hiện từng sự kiện theo lời đọc, phóng to chậm vào đoạn đang nói, cắt giữa các đồ họa; không để một hình đứng yên quá lâu. Đây là giả thuyết, đo bằng biểu đồ giữ chân của pilot.

## 3a. Video do AI tạo (bổ sung 2026-11-03)
Owner hỏi có dùng video AI (mỗi clip khoảng 10 giây) cho CAM-2 và CAM-3 không. Đánh giá:
- **Không dùng cho cảnh địa điểm hay tuyến chạy.** Video AI bịa địa hình; với một địa điểm có thật, đó là hình ảnh không có thật. Trang SRC-6 yêu cầu khai báo nội dung tạo ra cảnh trông như thật nhưng không xảy ra, và liệt kê "một mô tả chân thực về thời tiết đang tiến về một thành phố thật nhưng chưa từng xảy ra" là ví dụ phải khai báo. Clip Earth Studio là dữ liệu vệ tinh thật; hai thứ không thay thế nhau.
- **Chất lượng:** 10 giây mỗi clip nghĩa là hàng chục clip cho vài phút hình; khó giữ nhất quán, tốn thời gian và tiền (công cụ cần owner duyệt).
- **Chỉ có thể dùng** làm hình nền không gian trừu tượng (mưa trên đá, mây), kiểu minh họa không giả như thật, tối đa vài clip lặp; khai báo nhãn AI theo câu hỏi thật của Studio (S-5 §2).
- **Cách tạo chuyển động mà không cần AI:** hiện từng mốc của đồ họa theo lời đọc, phóng to chậm vào đoạn đang nói, và dùng ảnh chụp màn hình Earth Studio ở vài góc khác (cùng vùng) với chuyển động chậm trong DaVinci.

## 4. Consequences
- Brief PB-9 đổi trạng thái và bảng hình ảnh ở [Pilot brief §4](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Pilot-Brief.md) được cập nhật.
- Nếu biểu đồ giữ chân cho thấy tụt ở các đoạn chỉ có đồ họa, thêm clip hoặc ảnh (cần duyệt công cụ) ở video sau.
- Hình thu nhỏ có thể dùng đồ thị độ cao với CP3 làm nổi bật.

## 5. Open questions
Owner có duyệt công cụ ảnh AI không (chỉ cần nếu dùng phương án B một phần).
