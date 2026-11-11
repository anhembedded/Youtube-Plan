**Status:** Draft

# Kết quả — Video thử 05 của AMN-8 ("Một cái hầm ở Đức Phổ")

| Field | Value |
| :--- | :--- |
| Tư liệu | Ảnh Signal Corps NAID 530613 và 17331470 ([SRC-312](../../Sources.md), [SRC-307](../../Sources.md)), bài báo [SRC-311](../../Sources.md) |
| Vì sao làm | Phép thử hướng 3 ([D-051](../../../../Decisions/D-051_amn8-public-domain-archive-for-vietnam-wartime.md)): chủ đề Việt Nam thời chiến bằng tư liệu miền công cộng; câu mời bình luận tinh tế (D-054)) |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Dữ kiện F-n và kịch bản S-2; owner duyệt kịch bản |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (KPI-7, R-18)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Chọn đề tài | 2026-11-11 | Không đo | Owner chọn H1 và hướng nguồn: *"chọn H1, làm tiếp đi"*, *"làm 2. tìm thêm đi"*, *"ok"* |
| Đọc to và duyệt kịch bản (cả hai bản) | 2026-11-11 | Chờ owner báo | Owner: *"đọc xong rồi, duyệt"*; số phút chưa báo, không ghi ước tính |
| Tạo giọng | | | |
| Xem bản dựng, góp ý | | | |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Tìm nguồn phía Việt và ảnh thứ hai | Chưa ghi | Sẽ ghi khi có số đo |
| Viết kế hoạch dựng `segments.py`, sửa khung, dựng mẫu 7 cảnh và bản ghép không tiếng 84 giây | khoảng 45 | Máy chạy, ước tính theo thời gian lệnh: `check` mỗi lần khoảng 37 giây, ảnh tờ mỗi cảnh khoảng 20 đến 60 giây, ghép đủ khoảng 4 phút; bản mẫu 84,0 giây, 14,5 MB, 1080 × 1920, BT.709 (đo), không khung đen, không đứng hình quá 2,5 giây trừ thẻ cuối 3,4 giây (đo) |

## 2b. Kiểm bản dựng
Tự kiểm của trợ lý bằng bộ kiểm bản dựng (D-041: không có người kiểm độc lập; chưa thay vòng owner xem trên điện thoại). Trợ lý không nghe được giọng.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `v3` ([`amn8-05-duc-pho-tunnel-en-v3.mp4`](final/amn8-05-duc-pho-tunnel-en-v3.mp4)) | `c68f041e9ad4` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 3` | Đo: 74,33 s, 25,2 MiB, 1080 × 1920, BT.709, −14,8 LUFS, đỉnh thật −3,6 dBTP, không C2PA, không khung đen, không đứng hình trừ thẻ cuối; `segments.py check` đã chạy, đạt. `v3` có cùng hình, giọng và phụ đề với `v2` (v2 đã sửa nhãn "1.7 M" chạm vòng tròn ở cảnh 5, xem khung giây 39); chỉ thêm tiếng động theo `CH-11` (12 sự kiện thay cho 7: thêm `chime` trước đèn rọi và trước câu đáp, `sea` dưới bản đồ, `tick` cho thẻ báo, `linger` `SFX-07` ở 4 giây cuối, quy tắc owner 2026-11-11); `v1` và `v2` đã bỏ khỏi `final/`. **Nhỏ (3):** (1) bốn cue phụ đề đọc 20,5 đến 21,8 ký tự mỗi giây, vượt 20 (SRC-195) vì giọng nói nhanh (khoảng 162 từ mỗi phút): owner xem trên điện thoại xem có đọc kịp không; (2) dòng phụ đề nguồn dài trên 42 ký tự, chữ đã tách lại khi in; (3) thẻ cuối đứng hình 3,8 s, đúng ý. **Chưa kiểm được:** cách giọng AI đọc "Coo Chee" và "Duk Faw", độ to của tiếng động so với giọng trên loa điện thoại (đo: loudness tổng và đỉnh đạt), chữ dưới lớp giao diện ứng dụng (TX-7). |

## 3. Số liệu sau 7 ngày (KPI-1 đến KPI-4)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng; câu mời bình luận tinh tế (D-054).

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi có bản đăng: giờ đăng, kiểu câu mở, câu mời bình luận tinh tế (D-054), chủ đề chiến tranh.
