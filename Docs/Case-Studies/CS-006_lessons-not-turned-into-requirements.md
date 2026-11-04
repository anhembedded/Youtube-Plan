# CS-006 — Bài học của các gate trước không thành yêu cầu cho việc sau; task De-risk dùng tiêu chí rập khuôn

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-006 |
| Lĩnh vực | Project Management / Truy vết yêu cầu / Quản lý chất lượng |
| Kỹ năng PM trọng tâm | Requirements traceability (truy vết xuôi), definition of done, quality planning |
| Câu hỏi phỏng vấn mục tiêu | *"Làm sao bạn chắc rủi ro tìm ra trong nghiên cứu thật sự thay đổi cách đội làm sản phẩm?"* |
| Giai đoạn dự án | De-risk (Gate 3) của ngách AMN-8 |

---

## 1. Tóm tắt
Trước khi viết kịch bản video thử của AMN-8, owner hỏi kịch bản sẽ dựa trên gì và có tiêu chí đáp ứng các vấn đề đã tìm ra chưa. Câu trả lời là chưa: sáu task của EPIC-006 đều mang cùng hai tiêu chí nghiệm thu chung ("có nguồn", "cập nhật mã liên quan"), không task nào nêu rủi ro hay phát hiện nó phải giải quyết.

## 2. Situation
- Discover của AMN-8 đã ghi rủi ro R-14 đến R-16, các phát hiện DS-3 và DS-7, cơ chế tâm lý cho câu mở, quy định C5 và mục tiêu O4 (bài học).
- Quy tắc lan ngược (document rules 7a) buộc phát hiện mới cập nhật mã cũ, nhưng không quy tắc nào buộc mã cũ trở thành yêu cầu của việc sắp làm.
- Mẫu task có bảng vấn đề và tiêu chí, nhưng khi tạo epic, các task con được sinh với tiêu chí chung, và bộ kiểm tra tài liệu không phát hiện được.
- Ở ngách đã bỏ AMN-1, một bản yêu cầu video (Pilot-Brief, PB-1 đến PB-15) đã được làm, nhưng chỉ là việc làm một lần, chưa thành quy trình.

## 3. Task
Buộc mọi bài học đã có trở thành yêu cầu kiểm được trước khi làm sản phẩm, và để bộ kiểm tra chặn lỗi này ở mọi ngách sau.

## 4. Action
1. Thêm quy tắc truy vết xuôi: từ De-risk trở đi, tiêu chí nghiệm thu của task phải nêu mã nó giải quyết; task làm kịch bản, hình, video hay bước đăng bắt đầu từ một brief trong thư mục video, mỗi yêu cầu PB-n nêu mã nó giải quyết, và mọi R, DS mở của ngách cùng mọi mục C5 đều được đối chiếu.
2. Biến Pilot-Brief của AMN-1 thành mẫu dùng chung cho mọi ngách.
3. Bộ kiểm tra tài liệu: task De-risk trở đi không nêu mã thì báo lỗi; thư mục video của ngách đang De-risk thiếu brief, hoặc có PB không nêu mã, thì báo lỗi. Lần chạy đầu bắt được sáu task.
4. Viết lại tiêu chí của sáu task, mỗi tiêu chí nêu mã.

## 5. Result
Bộ kiểm tra báo OK sau khi sửa. Kịch bản của AMN-8 sẽ được viết từ brief, không từ phán đoán. Lỗi này được tính vào chỉ số "lỗi quy trình owner phát hiện" của PRO-002 §2.

## 6. Bài học
Truy vết ngược (phát hiện mới sửa mã cũ) chưa đủ. Bài học phải được truy vết xuôi thành yêu cầu của việc kế tiếp, nếu không thì rủi ro chỉ được ghi lại, không được xử lý.
