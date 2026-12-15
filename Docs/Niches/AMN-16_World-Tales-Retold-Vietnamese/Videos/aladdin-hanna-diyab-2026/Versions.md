# Các bản dựng — video Aladdin và Hanna Diyab (AMN-16)

Mỗi bản dựng là một dự án riêng trong `produce/` (mã `VP-nnn`, [D-080](../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md)); bản mới không ghi đè bản cũ. Cùng một kịch bản, giọng và hình; chỉ bố cục khác nhau.

| Bản | Dự án | Dựng lúc (giờ Việt Nam, 2026-12-15) | Thời gian dựng | Tệp: kích thước, mã băm | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A | [`VP-035_vi`](produce/VP-035_vi/project.json) | khoảng 22:59 (dựng có `libraqm`, sau bản đầu lúc 21:49 chưa có `libraqm`) | 102,7 s | 28,6 MiB, `6e0c6fff83a5` (bản đầu chưa có `libraqm`: `214a839a2a7e`, đã được owner duyệt) | Không dùng để đăng (owner chọn bản B, chat 2026-12-15) |
| B | [`VP-036_vi`](produce/VP-036_vi/project.json) | 23:08:50 đến 23:10:07 | 76,4 s (`video-build` 50,6 s) | 32,9 MiB, `2f5aa2d21da1` | **Được owner chọn để đăng** (chat 2026-12-15); là bản [Publish-Pack](Publish-Pack.md) trỏ tới |

Cả hai dài 88,1 s, 1080×1920, 30 fps, −13,9 LUFS.

## Bản B khác bản A ở đâu
Theo lời owner (2026-12-15): *"Áp chuyển động và chữ trơn"*, rút từ [CH-15](../../../AMN-8_Museum-Object-Stories/Channel/Visual-Effects-Checklist.md) và [D-121](../../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) của AMN-8.

| Thay đổi | Bản A | Bản B | Lý do |
| :--- | :--- | :--- | :--- |
| Chuyển động của 5 hình đứng yên (VA-29, VA-31, VA-32, VA-34, VA-02, mỗi hình 7 đến 9 s) | zoom 1,0 đến 1,0 | đẩy vào hoặc kéo ra xen kẽ (1,0 đến 1,08 hoặc 1,08 đến 1,0) | CH-15: hình tĩnh tối đa 2,5 đến 3 s |
| Thẻ chữ T1, T2, T3, T4, T6b | có hộp | chữ trơn, không hộp; cỡ 76 (T1), 52 (còn lại) | D-121: hộp che tranh |
| Thẻ T5 và T9 | có hộp | giữ hộp | nằm trên hình sáng (bản thảo Cleveland, ảnh Aleppo): chữ trơn trắng hòa vào nền |
| Kịch bản, giọng, hình, phụ đề | | không đổi | |

## Chưa biết
- Chuyển động của bản B chỉ được xem trên 8 khung tĩnh, chưa xem video chạy; độ mượt của kéo/đẩy chưa kiểm.
- Owner chọn bản B; chưa ghi lại việc đã xem trên điện thoại hay chưa.

## Bản `.mp4` của bản B
Tạo ngày 2026-12-15 (23:21 giờ Việt Nam) từ `VP-036_vi` để tải lên nền tảng khi cần, theo cách D-185 cho phép (bản dẫn xuất, giữ `.mkv` làm bản gốc).
- Tệp: `produce/VP-036_vi/build/aladdin-hanna-diyab-2026.mp4` (không nằm trong Git, D-056), 32,96 MiB, 88,10 s, 1080×1920.
- Cách làm: `ffmpeg -map 0:v -map 0:a -c copy -movflags +faststart`; chép nguyên luồng H.264 và AAC, không mã hóa lại, nên hình và tiếng giống hệt bản `.mkv`.
- Khác bản `.mkv`: **không có track phụ đề** (track `.srt` của `.mkv` bị bỏ). Phụ đề đã đốt vào hình; tải riêng `aladdin-hanna-diyab-2026_CC_youtube.srt` lên YouTube.
- Đã kiểm: ffprobe đọc đủ một luồng hình và một luồng tiếng; ffmpeg giải mã hết tệp không báo lỗi. Chưa kiểm bằng cách tải thử lên YouTube hay Facebook, và chưa xem trên điện thoại.


## Dựng lại bản A (2026-12-15, 23:40 giờ Việt Nam)
Owner yêu cầu dựng lại bản A sau khi giữ `VP-035_vi` trong Git (chat 2026-12-15). Cùng lệnh `video-make --quality final --accept`, máy đã có `libraqm`.
- Tệp: `produce/VP-035_vi/build/aladdin-hanna-diyab-2026.mkv` (không nằm trong Git), 29.977.182 byte (28,6 MiB), mã băm SHA-256 bắt đầu `4ddc8afd2819`; `video-make` chạy 84,8 s; tệp `build-manifest.json` của dự án được ghi lại theo lần dựng này.
- **Mã băm khác `6e0c6fff83a5` của lần dựng lúc 22:59**, nên bản dựng lại không trùng từng byte với bản đó. Chưa so từng khung hình, nên chưa biết hình có giống hệt hay không.
- Bản đầu lúc 21:49 (`214a839a2a7e`, chưa có `libraqm`, đã được owner duyệt) không dựng lại được trên máy này; chỉ còn một bản sao ngoài Git.
