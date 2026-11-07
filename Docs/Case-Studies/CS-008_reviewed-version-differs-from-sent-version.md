# CS-008 — Bản owner nhận khác bản đã kiểm; người kiểm chỉ nhìn dữ kiện, không nhìn người xem

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-008 |
| Lĩnh vực | Project Management / Quản lý chất lượng / Thiết kế lấy người dùng làm trung tâm |
| Kỹ năng PM trọng tâm | Configuration control, independent verification, voice of the customer |
| Câu hỏi phỏng vấn mục tiêu | *"Ba lần kiểm đều đạt, rồi người ngoài tìm ra lỗi trong năm phút. Bạn sửa gì?"* |
| Giai đoạn dự án | De-risk (Gate 3) của ngách AMN-8, kịch bản video thử 02 bản 0.5 |

---

## 1. Tóm tắt
Kịch bản video 02 qua ba lần kiểm độc lập và được gửi owner duyệt. Owner đưa cho một mô hình AI khác đọc (SRC-234). Bản nhận xét tìm ra: câu SC-8 nói nghệ nhân Kyoto in bản sao, trong khi nguồn nói Canon in, nghệ nhân chỉ phủ vàng và lắp; bài học ở giữa video nghe như đoạn kết khi còn 67 giây; một cảnh gánh tám ý; lời kể nói bản sao về Nagasaki mà hình không cho thấy. Owner chỉ ra gốc: quy trình chưa nhìn theo góc người xem.

## 2. Situation
- Câu SC-8 sai được đưa vào **sau** lần kiểm 3: người kiểm đề xuất câu viết lại cho ấm hơn, trợ lý áp dụng thẳng mà không đối chiếu nguồn, rồi gửi owner như bản "đã kiểm".
- Brief video (document rules 7b) kéo vào mọi rủi ro R, phát hiện DS và ràng buộc C5. Các phát hiện về người xem ở Discover (tò mò, kinh ngạc, động cơ khám phá, §4.7) không phải DS nên không thành yêu cầu nào.
- Ba lần kiểm đều cùng một mô hình, cùng kiểu câu hỏi do trợ lý viết: dữ kiện, chính sách, sự tôn trọng.
- Trợ lý dời bài học lên giữa để khác video 01 (quy tắc chống làm theo khuôn), tự tạo đoạn kết giả.

## 3. Task
Sửa kịch bản, và làm cho loại lỗi này không lặp ở video sau: bản owner nhận phải là bản đã kiểm, và điều Discover biết về người xem phải thành yêu cầu của từng video.

## 4. Action
1. **Khóa phiên bản bằng máy:** kịch bản chờ owner duyệt phải có dòng kiểm cuối ghi đúng số bản, nếu không bộ kiểm báo lỗi.
2. **Nguyên tắc trải nghiệm người xem AX-n** ở Discover của ngách (AMN-8 AX-1 đến AX-11), đầu ra bắt buộc của mảng DA-2; brief có §1b ghi từng AX nằm ở đâu trong video; bộ kiểm báo lỗi khi thiếu AX hay thiếu dòng Insight.
3. **Ba tầng Surface, Context, Insight** và tiêu chuẩn biên tập của owner: *"Don't just show people what an object is. Show them something they didn't notice before."*
4. **Hai lăng kính kiểm:** dữ kiện và chính sách; người xem không biết gì kiêm biên tập phim tài liệu.
5. **Đo theo cảnh** sau khi đăng; tối đa hai vòng kiểm trước khi gửi owner.

## 5. Result
- Lỗi SC-8 sửa ở bản 0.6 trước khi owner duyệt; không có video nào đăng với lỗi này.
- Bộ kiểm chạy trên mọi brief: thiếu AX, thiếu Insight, hay gửi bản chưa kiểm đều bị chặn.

## 6. Lesson
- Kiểm xong rồi sửa là chưa kiểm. Câu người kiểm đề xuất cũng là câu mới, phải đối chiếu nguồn như mọi câu khác.
- Quy trình chỉ chuyển tiếp thứ nó được thiết kế để chuyển. Nếu ống từ Discover sang brief chỉ chở rủi ro, video sẽ an toàn nhưng không chắc hay. Cùng gốc với CS-006 (bài học không thành yêu cầu).
- Người kiểm cùng một lăng kính sẽ cùng bỏ sót một kiểu lỗi.
