**Status:** Draft

# Kết quả — bản tiếng Việt, video thử 07 của AMN-8 (Đoản kiếm Đông Sơn, `2000.139`)

| Field | Value |
| :--- | :--- |
| Hiện vật | [Met 2000.139](https://metmuseum.org/art/collection/search/25370), chọn ngày 2026-11-11 ([D-060](../../../../../Decisions/D-060_amn8-video07-dong-son-sword.md)) |
| Vì sao làm | Dạng chuyện *một chi tiết chế tác kể điều gì* (R-16), đồ Đông Sơn Việt Nam, tên miền công cộng; owner yêu cầu đề tài Việt Nam; câu mời bình luận tinh tế ([D-054](../../../../../Decisions/D-054_amn8-subtle-comment-prompt-every-video.md)); dựng cục bộ ([D-056](../../../../../Decisions/D-056_amn8-local-build-no-video-in-git.md)) |
| Ai điền | Số liệu TikTok tách riêng khỏi bản tiếng Anh (`D-048`). Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng, không tính vào giờ owner |
| Next step | Owner tạo giọng (ElevenLabs, hai ngôn ngữ) và gửi file; trợ lý dựng bằng `build.py`, kiểm bản dựng, rồi owner xem trên điện thoại và đăng |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (KPI-7, R-18)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Chọn hiện vật | 2026-11-11 | Không đo | Owner giao trợ lý chọn video 07: *"nên chọn video 7 thì hơn"* |
| Đọc to và duyệt kịch bản (cả hai bản) | 2026-11-11 | Chờ owner báo | Duyệt bản 0.7 |
| Tạo giọng (ElevenLabs), hai ngôn ngữ | | | |
| Xem bản dựng, góp ý | | | |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Chọn hiện vật, mở thư mục video | Chưa ghi | Sẽ ghi khi có số đo |

## 2b. Kiểm bản dựng
Tự kiểm của trợ lý bằng bộ kiểm bản dựng đủ các bước (D-041: không có người kiểm độc lập; chưa thay vòng owner xem trên điện thoại). Đã xem mọi tờ ảnh tổng và ba tờ storyboard (mỗi câu một ô) của bản Anh, các khung đầy đủ của dòng nguồn và phụ đề; bản Việt đo bằng cùng bộ kiểm và xem tờ ảnh tổng. Trợ lý không nghe được giọng. Bản dựng không nằm trong Git (D-056); gửi owner qua chat.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `8080d21a4d84` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 4` | Đo: 80.47 s, 18.6 MiB, 1080 × 1920, BT.709, -14,9 LUFS, đỉnh thật -4,2 dBTP, không C2PA, không khung đen, không hình đứng yên quá 1,5 s trừ thẻ cuối. Vòng review này sửa trong `segments.py`: (1) 10 giây đầu không thấy cả thanh kiếm (owner bắt được) nên cảnh 1 mở bằng toàn cảnh; (2) dòng nguồn trắng trên ảnh tư liệu trắng gần như không đọc được nên thêm lớp tối mờ ở cảnh 3 và 5, đã xem khung đầy đủ; (3) mốc thời gian ở cảnh 6 chưa chạy hết khi cảnh kết thúc nên rút thời gian chạy; (4) 8,6 giây liên tục cùng một góc chuôi nên cảnh 3 mở bằng ảnh tư liệu đen trắng; (5) theo owner, nền khung quanh toàn cảnh lấy đúng màu nền ảnh hiện vật (xám của ảnh màu, trắng của ảnh đen trắng) thay vì nền đen. Giọng của owner được giãn khoảng nghỉ bằng `retime_voice.py` nên `AU-4` báo REVIEW ở các chỗ nghỉ giữa cảnh, đúng ý owner. Nhỏ: phụ đề của vài câu ngắn đọc nhanh hơn 20 ký tự/giây (`TX-1`) và có dòng dài (`TX-2`); đoạn chuôi ở giây 9,8 đến 15 giữ cùng một góc khoảng 5 giây; thẻ cuối đứng yên có chủ ý (`MO-10`). Chưa kiểm được: cách đọc tên riêng, ngữ điệu, loa điện thoại, phần che của ứng dụng (`TX-7`) |

## 3. Số liệu sau 7 ngày (KPI-1 đến KPI-4)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng; nhóm có câu mời bình luận tinh tế (D-054).

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi có bản đăng: giờ đăng, kiểu câu mở, câu mời bình luận tinh tế (D-054), dạng chuyện *chi tiết chế tác*.
