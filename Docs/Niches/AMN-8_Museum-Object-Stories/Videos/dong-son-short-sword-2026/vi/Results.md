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
Tự kiểm của trợ lý bằng bộ kiểm bản dựng (D-041: không có người kiểm độc lập; chưa thay vòng owner xem trên điện thoại). Trợ lý không nghe được giọng. Bản dựng không nằm trong Git (D-056); gửi owner qua chat.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `c31101f8b253` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 3` | Đo: 80,47 s, 19,5 MiB, 1080 × 1920, BT.709, −14,9 LUFS, đỉnh thật −4,3 dBTP, không C2PA, không khung đen (bản dựng đầu có 0,33 s khung tối ở đầu cảnh 7, đã sửa), không hình đứng yên quá 1,5 s trừ thẻ cuối. Giọng của owner (72,2 s, 18 câu khớp kịch bản) được giãn khoảng nghỉ bằng `retime_voice.py`: 0,45 s giữa câu, 0,85 s giữa cảnh, 1,1 s trước dòng kết, nên mục kiểm `AU-4` (khoảng lặng từ 0,8 s) báo REVIEW ở sáu chỗ giữa cảnh, đúng ý owner. Nhỏ: phụ đề của năm câu rất ngắn đọc nhanh hơn 20 ký tự/giây (`SRC-195`); đã xem tờ ảnh cả video |

## 3. Số liệu sau 7 ngày (KPI-1 đến KPI-4)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng; nhóm có câu mời bình luận tinh tế (D-054).

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi có bản đăng: giờ đăng, kiểu câu mở, câu mời bình luận tinh tế (D-054), dạng chuyện *chi tiết chế tác*.
