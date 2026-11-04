# CS-005 — Discover chấm tiêu chí nhưng không truy vết về charter; kết quả nằm lẫn trong thư mục kế hoạch

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-005 |
| Lĩnh vực | Project Management / Truy vết yêu cầu / Quản lý tài liệu |
| Kỹ năng PM trọng tâm | Requirements traceability, tách kế hoạch khỏi sản phẩm, đăng ký rủi ro |
| Câu hỏi phỏng vấn mục tiêu | *"Làm sao bạn chắc một nghiên cứu trả lời đúng câu hỏi của charter, chứ không chỉ một bộ tiêu chí tự đặt?"* |
| Giai đoạn dự án | Initiation, Gate 2 (Discover) của ngách AMN-8 |

---

## 1. Tóm tắt
Discover của ngách AMN-8 phủ đủ mười mảng bằng chứng và chấm đủ tiêu chí, nhưng owner phát hiện ba chỗ hở: kết quả nằm trong thư mục epic (chỗ của kế hoạch), rủi ro chỉ ghi là phát hiện chứ không có mã R, và không có đối chiếu với các mã của Clarify. Đối chiếu lại thì lộ ra một mâu thuẫn thật với ràng buộc C1.

## 2. Situation
- Quy ước cũ đặt kết quả Discover của một epic trong `Tasks/epics/<epic>/discover/`, trái với quy tắc "mỗi thư mục một cấp" của dự án.
- Bộ tiêu chí ngách nối mỗi mảng bằng chứng với tiêu chí CR, nhưng không nối với các mã của charter (P, O, G, C, A, AC).
- Rủi ro "kể lại thẻ mô tả bảo tàng" và "nguồn gốc hiện vật" chỉ là phát hiện DS.

## 3. Task
Đưa kết quả về tài liệu dự án, buộc mọi Discover ngách trả lời theo mã của charter, và để quy trình tự chặn ba lỗi này ở các ngách sau.

## 4. Action
1. Chuyển bản Discover của ba ngách (AMN-4, AMN-5, AMN-8) sang `Docs/Niches/<ngách>/Research/Discover.md`; thư mục epic chỉ giữ README, TRACKING và task.
2. Thêm §5 "Truy vết về Clarify" vào bộ tiêu chí ngách: mỗi nhóm mã của charter có câu hỏi Discover phải trả lời; rủi ro phải thành mã R.
3. Sửa quy trình tạo epic, quy trình Discover ngách, mẫu kết quả và bảng kiểm tra định kỳ theo ba quy tắc trên.
4. Áp ngay cho AMN-8: bảng đối chiếu Clarify, ba rủi ro R-14 đến R-16, giả định mới A10.

## 5. Result
Đối chiếu tìm ra một mâu thuẫn mà bảng tiêu chí không thấy: ràng buộc C1 cấm dùng lại hình ảnh của nguồn, trong khi ảnh CC0 của hiện vật là hình chính của ngách. Đây là câu hỏi owner phải quyết trước Gate 2.

## 6. Bài học
Một bộ tiêu chí tự đặt có thể được chấm đủ mà vẫn bỏ sót yêu cầu của charter. Nghiên cứu phải truy vết ngược về từng mã của charter, và sản phẩm của một phase thuộc về tài liệu dự án, không thuộc về kế hoạch.
