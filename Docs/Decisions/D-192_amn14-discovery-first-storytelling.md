# D-192 — ConMeoBietBoi kể chuyện Discovery-first

**Scope:** Kiến trúc kênh AMN-14 và hướng thiết kế lại Pilot 01; làm rõ bàn giao dùng chung, không áp persona cho ngách khác.
**Date:** 2026-11-30
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-30: *“update lại hết trong kênh này theo triết lý mới đi ní”*, sau audit Guided Discovery.
**Extends:** [D-190](D-190_amn14-edutainment-and-dual-engine.md), [D-170](D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md).

## 1. Vấn đề và lựa chọn
Blueprint v0.5 đã có hai engine nhưng vẫn công bố đầy đủ Máy–Lốp–Phanh ngay đầu và giải thích theo mục. Cấu trúc tri thức nội bộ còn bị dùng làm thứ tự kể. Owner chọn Discovery-driven Edutainment: **Curiosity First, Understanding Follows**.

| Hướng kể Pilot 01 | Giá trị và đánh đổi | Kết luận |
| :--- | :--- | :--- |
| A: sổ tay / đối chiếu mẹo | Tra cứu nhanh, dễ rời rạc | Không chọn làm hướng chính |
| B: công bố bản đồ ba hệ thống rồi giải thích | Định hướng sớm, nhưng lấy kết quả khám phá làm điểm xuất phát | Thay bằng C |
| C: Guided Discovery | Câu trả lời dẫn đến nhu cầu tìm hiểu tiếp, mô hình hình thành dần; cần chuyển đoạn gọn để không sa sâu cơ khí | Owner yêu cầu thiết kế lại theo C; HG-1 riêng vẫn Pending |

C là phương án kể chuyện, không phải phương án lập workflow riêng đã loại ở D-190.

## 2. Quyết định
1. AMN-14 là **Discovery-driven Edutainment**. Người dẫn kỹ sư tò mò đồng hành cùng người xem qua quan sát, câu hỏi, suy luận và kiểm chứng. Humor tự nhiên, persona và hai engine của D-190 được giữ.
2. **Knowledge Architecture** là cấu trúc hiểu biết của người làm; **Discovery Architecture** là trình tự tiếp cận của khán giả. Hai góc nhìn trong hồ sơ sẵn có, không thêm engine, bảng hay tài liệu bắt buộc. Mechanism Modeling chuẩn bị sự hiểu đúng, không là mục lục mặc định của phim.
3. KNOW – UNDERSTAND – APPLY giữ nguyên lời hứa, độ sâu, phạm vi; không bắt trình tự kể. Discovery-first là triết lý ưu tiên, không cấm đáp án trực tiếp khi có ích và không ép mọi mở đầu thành bí ẩn.
4. Mô hình có thể hình thành từng phần trước kết; không giấu thứ khán giả đã thấy. Không giả vờ chưa biết, bịa thí nghiệm/phát hiện/niềm tin khán giả, ép twist hay chậm thông tin an toàn. Câu hỏi dẫn dắt không tự trở thành claim đã chứng minh.
5. Pilot 01 giữ câu trả lời Máy–Lốp–Phanh và dossier. Viết 01 v0.8 và 03 v0.6 theo C; xem lại packaging công bố sớm mô hình. Chỉ cập nhật phụ thuộc của Tầng 4–8 đang Draft, không viết beat/lời/shot trước HG-1. Short vẫn tùy chọn hậu Pilot, không tự cắt thành cliffhanger.
6. Giữ nghiên cứu, nguồn và bản lưu như lịch sử. Chuyển điểm tham chiếu bản sắc hiện hành sang rules/Channel; không sửa kết quả nghiên cứu để hợp hướng mới. Không thêm gate, công cụ, quota, người duyệt hay số biểu mẫu.

## 3. Tác động và kiểm chứng
Giữ G1–G9, O1–O5, C1–C8 và AC1–AC6 trong Clarify; không đổi định dạng, phạm vi hai trụ cột, nguồn quyền, ngân sách hay deadline. O4/AC5 vẫn cần hiểu/áp dụng, O2/AC3 và R-18/R-40 vẫn cần đo giờ thực tế. Dùng lại Hybrid và VM đã dự kiến, chưa xác minh đã có. R-38/R-39 giữ kiểm nguồn; A33–A37 vẫn Open. Bản sắc/thứ tự mới chưa có dữ liệu phản ứng hoặc retention.

## 4. Nguồn chuẩn và thực thi
Triết lý ở [rules/01 §1b](../Niches/AMN-14_Everything-Explained/rules/01_EDITORIAL_RULES.md#1b-discovery-first-storytelling-philosophy-d-192), persona ở rules/03, [TASK-023](../../Tasks/backlog/TASK-023_amn14-discovery-first.md). D-190 vẫn là quyết định lịch sử đúng phạm vi; Blueprint mới phải được duyệt HG-1 riêng.
