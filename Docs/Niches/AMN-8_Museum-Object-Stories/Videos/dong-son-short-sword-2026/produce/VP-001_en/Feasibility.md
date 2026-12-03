# VP-001 — báo cáo khả thi: dựng lại video 07 bằng vidkit

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-081](../../../../../../Decisions/D-081_vidkit-rebuild-video-07-for-feasibility.md). **Dự án:** [README](README.md).

## At a glance
- **Kết luận:** vidkit **dựng được một video hoàn chỉnh** từ dữ liệu của dự án: 72,5 giây, 1080 × 1920, 30 fps, tám cảnh theo kịch bản, mười hiệu ứng, chuyển cảnh, phụ đề, giọng và tiếng động đúng chỗ, qua lint và kiểm tệp. Nhưng **chưa dựng được video ở mức chất lượng của bản cũ**: có sáu chỗ còn thiếu hoặc lỗi (mục 3) và việc khai báo cảnh vẫn phải làm tay.
- **Không làm:** không so khung với bản 2026-11-11 (D-081); không phải bản để đăng; bản tiếng Việt (VP-002) chưa dựng.
- **Giới hạn:** một lần dựng, một máy Linux 4 nhân, mức mã hóa `sample`; hình đã được xem qua ảnh chụp từng đoạn, chưa xem cả video liền mạch; chưa chạy trên Windows.
- **Xong khi:** owner xem video và cho biết chỗ nào chấp nhận được, chỗ nào phải sửa.
- **Chờ:** ý kiến của owner; các việc ở mục 3.
- **Tiếp theo:** sửa các chỗ thiếu theo thứ tự ưu tiên của owner; EPIC-009S (âm thanh), EPIC-009T (kiểm chất lượng).

## 1. Số đo (một lần dựng, 2026-11-12)
| Số đo | Giá trị |
| :--- | :--- |
| Video | 72,5 s, 2.175 khung, 1080 × 1920, 30 fps, một luồng hình và một luồng tiếng |
| Tệp (mức `sample`) | 10,7 MB (dưới 50 MiB, D-028) |
| Thời gian dựng khung | 258 s, 119 ms mỗi khung, 3 tiến trình (số nhân trừ một) trên máy 4 nhân |
| Toàn lệnh (đọc, lint, trộn tiếng, dựng, mã hóa, kiểm) | 4 phút 53 giây |
| Âm thanh | độ lớn trung bình −22,1 dB, đỉnh −4,1 dB (giọng gốc trung bình −18,9 dB, tiếng động thấp hơn giọng theo mức của kênh) |
| Lint | không phát hiện (năm quy tắc: nguồn, đứng yên 3 s, chồng chữ, sàn sáng, lớp mờ) |
| Kiểm tệp | khớp khổ, fps, thời lượng, hai luồng |

Giới hạn của số đo: một máy, một lần chạy, cảnh có ảnh 4000 × 2627 lấy mẫu mỗi khung; chưa có số của máy Windows; "bản cũ mất khoảng sáu phút cho hai bản" (SPEC) là số ghi trước đây, chưa đo lại cùng điều kiện, nên chưa so sánh được.

## 2. Đã làm được bằng kit, không viết mã riêng cho video
- Đọc phụ đề SRT, gióng 29 cue với lời của tám cảnh trong kịch bản từng từ một và suy ra thời điểm bắt đầu, kết thúc của từng cảnh (SC-1 từ 0 s đến SC-8 cuối 69,1 s cộng 4 s thẻ kết).
- Khai báo cảnh bằng dữ liệu (`scenes.json`): ảnh theo mã VA, camera dùng chung, hiệu ứng theo mã FX, thời điểm theo lời (`{"say": "Look at the handle"}`), tiếng động theo lời.
- Chín hiệu ứng (FX-01 đến FX-09), thẻ kết (FX-10), phụ đề (FX-14), chuyển cảnh chéo (FX-11) giữa các cảnh.
- Trộn giọng và tám loại tiếng động với mức đúng so với giọng; mã hóa; lint; kiểm tệp; dựng song song.

## 3. Còn thiếu hoặc lỗi thấy khi xem video
| # | Điều thấy | Nguyên nhân trong kit | Việc |
| :--- | :--- | :--- | :--- |
| 1 | Tiêu đề SC-5 tràn khỏi khung | `TextLayer` không ngắt dòng hay thu nhỏ | **Đã sửa**: ngắt dòng và thu nhỏ trong vùng an toàn |
| 2 | Thẻ câu hỏi SC-7 che phụ đề và che ảnh | thẻ chưa khai vùng chiếm nên lint không thấy | **Đã sửa**: thẻ khai `bounds`, kiểm chồng chữ tính cả thẻ; thẻ SC-7 rút gọn dòng |
| 3 | SC-7: hai thanh kiếm nhỏ, không cùng tỉ lệ; không có thước | `SplitCompare` không có tỉ lệ chung | **Đã sửa**: `real_widths` (cm) đặt hai nửa cùng px/cm, `labels` vẽ thước đo (trên cho nửa trên, dưới cho nửa dưới, cùng hướng về đường chia, tránh phụ đề) |
| 4 | SC-6 dùng thẻ chữ thay mốc thời gian | kit chưa có hiệu ứng mốc thời gian | **Đã sửa**: hiệu ứng mới `timeline` `Timeline` |
| 5 | Âm thanh chưa chuẩn hóa độ lớn | chưa có chuẩn hóa | **Đã sửa một phần**: `Loudness` (−14 LUFS, đỉnh thật −1,5 dBTP) trong `scenes.json`, đo bằng `ebur128` trong test; nhạc nền dưới giọng và mã `SFX-nn` (phần còn lại của VK-23) ở EPIC-009S |
| 6 | Không xuất tệp SRT | chưa có bộ ghi | **Đã sửa một phần**: `SrtWriter` ghi tệp `.srt` cạnh video; việc tạo thời điểm từ giọng (VK-24) cần công cụ nhận dạng giọng, cần owner quyết định chọn công cụ nên chưa làm |
| 7 | Chỉnh hộp camera phải dựng lại cả video | chưa có lệnh dựng một khung | **Đã sửa**: lệnh `video-frame --at <giây>` |

## 4. Phải làm tay (chưa có công cụ)
- Viết `scenes.json`: hộp camera và hộp hiệu ứng tính bằng điểm ảnh của ảnh gốc, chọn khung nhìn theo mắt; thời điểm và tiếng động của từng cảnh.
- Bảng mức tiếng động (đo `ffmpeg volumedetect` từng tệp, ghi trong `scenes.json`); `audio` sẽ đo thay ở EPIC-009S.
- Chọn tệp ảnh cho mã VA (khi một mã có nhiều tệp, như bản đồ gần và rộng).

## 5. Việc sau báo cáo này
1. Owner xem video (`build/dong-son-short-sword-2026.mp4`, không đưa vào repo) và chọn thứ tự sửa mục 3.
2. Rà soát độc lập nhóm P, Q, R (D-070), rồi đóng EPIC-009R; các lỗi cũ còn thiếu test hồi quy (rọi sáng lệch, khung gần đen) sẽ có test khi `qa` đầy đủ (EPIC-009T).
3. Bản tiếng Việt VP-002 dựng từ cùng cảnh (VK-38) sau khi sửa mục 3.
