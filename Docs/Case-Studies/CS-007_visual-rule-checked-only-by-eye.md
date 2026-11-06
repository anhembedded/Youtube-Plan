# CS-007 — Quy tắc về hình chỉ kiểm bằng mắt; sau một thay đổi chung chỉ kiểm lại vài cảnh

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-007 |
| Lĩnh vực | Project Management / Quản lý chất lượng / Kiểm thử hồi quy |
| Kỹ năng PM trọng tâm | Quality control, regression testing, error-proofing (poka-yoke) |
| Câu hỏi phỏng vấn mục tiêu | *"Một lỗi lọt qua cả bạn và người kiểm độc lập. Bạn sửa cái gì để nó không lặp lại?"* |
| Giai đoạn dự án | De-risk (Gate 3) của ngách AMN-8, video thử 01 bản v3 |

---

## 1. Tóm tắt
Owner xem bản v3 và thấy ở SC-2 (giây 12–14) chữ "1935" và "TODAY" đè lên mặt tượng thần. Quy tắc "không đặt chữ lên mặt tượng thờ" đã có trong gói giao việc từ trước, nhưng lỗi vẫn lọt qua trợ lý và qua kiểm độc lập lần 6. Khi máy kiểm lại, lỗi nằm ở bốn chỗ chứ không phải một: SC-1, SC-2, SC-3 và phụ đề đè cằm ở một khung cận của SC-3.

## 2. Situation
- Quy tắc chỉ được kiểm bằng mắt, trên ảnh xem trước thu nhỏ 216×384, mỗi cảnh 5 khung. Ở cỡ đó, chữ đè trán hay mắt khó nhìn ra; kiểm độc lập còn ghi "titles do not cover the eyes".
- Lỗi có từ bản v1: ở khung toàn thân và màn chia đôi, mặt tượng nằm đúng dải chữ tiêu đề (y 345–455).
- Khi đổi điểm tập trung khung cận cho cả video (D-029), trợ lý chỉ dựng lại ảnh xem trước của sáu cảnh nó nghĩ bị ảnh hưởng, bỏ qua SC-2, SC-6, SC-7.

## 3. Task
Sửa bản dựng, và làm cho lỗi loại này không thể lọt ở video sau, bất kể ai kiểm.

## 4. Action
1. **Máy kiểm thay mắt.** Mỗi video khai vùng mặt tượng (vùng được bảo vệ) bằng tọa độ ảnh gốc. Công cụ dựng tính vị trí vùng đó trên từng khung hình và báo lỗi khi có chữ nào đè lên, ghi cảnh và giây. Bản dựng dừng khi có lỗi.
2. **Kiểm lại cả video sau mọi thay đổi chung.** Lệnh kiểm chạy trên mọi khung của cả 9 cảnh trong khoảng 3 phút, nên không còn lý do chỉ kiểm vài cảnh.
3. **Quy tắc vị trí chữ:** chữ tiêu đề đặt ở dải trên (tâm y 400); khi khung làm mặt tượng nằm ở dải đó (toàn thân, nửa thân, màn chia đôi), chữ xuống dải dưới (tâm y 1240), ngay trên phụ đề. Một chữ tiêu đề tắt trước khi khung lia đưa mặt tượng vào dải chữ.
4. Sửa video 01: SC-1, SC-2, SC-3, SC-9 theo quy tắc trên; hạ một khung cận của SC-3 để phụ đề không đè cằm. Lệnh kiểm báo không còn lỗi; dựng bản v4.

## 5. Result
Lần đầu chạy, máy tìm ra bốn chỗ lỗi trong khi mắt người chỉ thấy một. Sau khi sửa, cả 9 cảnh qua kiểm, nhưng chỉ của các lớp chữ đi qua hàm kiểm: kiểm độc lập lần 7 tìm thêm câu trích và đường gạch nằm trên mặt tượng làm mờ ở SC-7, vì nền đó dựng một lần ngoài vòng lặp khung hình và đường gạch vẽ thẳng lên ảnh. Phần kiểm được mở rộng cho cả hai trường hợp, vùng mặt được nới lề, và bản v5 qua kiểm. Quy tắc được ghi vào gói giao việc (§4a), quy trình làm video và công cụ dựng, nên video 02 dùng ngay.

## 6. Bài học
Một quy tắc chỉ có người nhìn kiểm sẽ lọt lỗi, nhất là trên ảnh nhỏ và khi người kiểm biết trước câu trả lời. Quy tắc nào máy đo được thì để máy đo trên mọi khung hình. Sau một thay đổi áp cho cả video, kiểm lại cả video, không chọn cảnh theo phán đoán. Và một bộ kiểm chỉ chứng minh điều nó thật sự đo: phải ghi rõ nó không đo gì (ở đây: hình vẽ trực tiếp, nền dựng một lần), rồi bịt các chỗ đó.
