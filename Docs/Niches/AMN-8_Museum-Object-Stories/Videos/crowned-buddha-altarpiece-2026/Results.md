**Status:** Draft

# Kết quả — Video thử 06 của AMN-8 ("Khám thờ Đức Phật đội vương miện", `1942.149`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Altarpiece with Buddha Enthroned*, The Cleveland Museum of Art, mã `1942.149` ([`SRC-322`](../../Sources.md)) |
| Vì sao làm | Mở lại mạch tượng đồng Angkor tìm thấy tại Việt Nam (`D-057`, ngoại lệ `S-1`); đổi hoàn toàn dạng chuyện so với ảnh chiến tranh Video 05 (`R-16`), kể câu chuyện biểu tượng học vì sao tượng Phật đội vương miện và đeo trang sức |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Hoàn tất `Pilot-Brief.md`, bảng `F-n`, kịch bản song ngữ Anh–Việt (`D-053`, `D-055`), kiểm độc lập rồi gửi owner đọc to và duyệt |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (`KPI-7`, `R-18`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Duyệt mở đề tài `VN-08` (`1942.149`) | 2026-11-11 | Không đo | Owner xem ảnh xem trước và duyệt (`"OK, duyệt"`, `D-057`) |
| Đọc to và duyệt kịch bản (cả hai bản) | | | |
| Tạo giọng | | | |
| Xem bản dựng, góp ý | | | |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Kiểm tra nguồn `1942.149`, tải ảnh `CC0` (`VA-01`, `VA-04`) | Chưa ghi | Sẽ ghi khi khép bước dựng |

## 2b. Kiểm bản dựng
Kiểm tra độc lập bởi Independent Video Cut Reviewer theo rubric `.agents/skills/review-video/references/rubric.md` (8 chiều TE, VI, AU, CO, IM, MO, TX, ST, RE, PO). Đã xem toàn bộ 6 tờ ảnh tiếp xúc (`sheet_01.png`..`sheet_06.png`, 71 khung), 5 tờ storyboard (`storyboard_01.png`..`storyboard_05.png`, 51 ô tương ứng 51 câu thoại), và trích xuất khung hình độ phân giải cao tại các điểm chuyển tiếp. `segments.py check` xác nhận 0 vi phạm vùng mặt thiêng liêng (`CS-007`). Trợ lý không nghe trực tiếp được bằng tai người: các chỉ số âm thanh đo bằng máy (-14,9 LUFS, Peak -4,1 dBTP, BGM-02 tại -28 dB); vòng thẩm định tai nghe thực tế và giao diện ứng dụng bàn giao cho owner kiểm trên điện thoại.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `vi/build` ([`build-manifest_vi.json`](vi/build-manifest_vi.json)) | `8e3ca87e2ce8` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng đầu trước khi hoàn thiện chuỗi cao trào 3 nhịp SC-8. |
| `vi/build` ([`build-manifest_vi.json`](vi/build-manifest_vi.json)) | `01612a462b1b` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 1` | Đo: 119.53 s, 46.2 MiB (< 50 MiB, `D-028`), 1080 × 1920 (9:16), 30 fps CFR h264 High yuv420p, BT.709 limited, AAC 48 kHz stereo; -14,9 LUFS (`AU-1`), true peak -4,3 dBTP (`AU-2`), 0 C2PA (`D-033`), không khung đen (`VI-1`). Hiệu ứng thị giác & Chống chết hình (`CH-15`): SC-3 có thước đo calipers HUD `FX-04` (26,8 CM / 10.5 IN); SC-4 có spotlight rọi sáng `FX-03` vào đôi tay nâng nụ sen; SC-7 có bản đồ động `FX-08`; SC-8 chuỗi cao trào 3 nhịp hoàn chỉnh: Ken Burns thăng hoa (`FX-01`) $\to$ Thẻ câu hỏi cao trào tương tác `FX-09` (~103–108.5s) $\to$ Thẻ thương hiệu kênh `FX-07` (108.5–115.5s) $\to$ Thẻ nguồn bảo tàng hai lớp `FX-10` 4s cuối (115.5–119.5s). Vùng mặt thiêng liêng (`CS-007`, `D-057`) của tượng Phật Cleveland và tượng Mathura an toàn tuyệt đối (0 vi phạm, `segments.py check` 8/8 passed). Thử nghiệm nhạc nền (`D-065`, `CH-11`): BGM-02 phối ở mức -28 dB dưới giọng đọc, âm nền êm, chuông xoay thiền `SFX-08` + SFX cân bằng. Phụ đề: không có câu nào vượt 2 dòng (`TX-2`), căn chỉnh cân đối, phông Be Vietnam Pro. Thẻ nguồn cuối giữ tĩnh 4,0 giây đầy đủ 5 dấu hiệu tin cậy (`PO-1`, `D-033`), tuyên bố bản quyền CC0 Cleveland, cam kết kênh Objects of Asia và khai báo giọng AI. Nhỏ: Cue 31-32 và 35-37 nhịp đọc phụ đề nhanh (34-41 cps) theo tốc độ giọng AI; chưa kiểm được loa ngoài điện thoại (`AU-8`), ngữ điệu tên riêng (`AU-7`) và che khuất giao diện TikTok (`TX-7`) do thuộc khâu kiểm trên điện thoại của owner. Chi tiết xem tại [`vi/Results.md`](vi/Results.md). |

## 3. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng (`read-channel-results`).

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi đăng (giờ đăng, phong cách câu mở, tượng Phật đội vương miện, câu mời bình luận `CH-12`).

