# Pilot 01 v2.27 · Rà lại các điểm sửa

[Bản xem toàn tập](../pilot01-v227-two-viewings.mp4) dài 11:49, 854 × 480, 10 fps, SHA-256 `569888c8a61a`. [Bản v2.26 và 16 phát hiện ban đầu](../review-v226-2fps/REVIEW.md) là mốc đối chiếu. QG-6 chờ Owner.

| Điểm rà v2.26 | Kiểm trên bản v2.27 |
|---|---|
| IM-5 · B007 che Cap | 00:39,8–00:41,3. Giữ vùng mắt, tóc và điện thoại của Cap thoáng ở cú cắt sang split. Bubble hỏi nằm dưới panel của Cap. |
| AU-2 · Đỉnh vượt mức | Giảm hai cụm accent trên mix truyện dùng chung và áp limiter oversampled trước AAC. AAC xuất cuối đạt −15,2 LUFS và −2,0 dBTP. Chi tiết trong [số đo của bản xuất](measurements.json). |
| MO-3 · Một frame chợ lọt giữa hai reaction | 02:43,8–02:44,0. Gemma giữ qua frame cũ, rồi cắt sang Cap. |
| MO-3/RE-6 · Cận Cap nhảy và split quá ngắn | 01:58,4 dùng tiếp góc Cap đã mở. 02:03,5–02:05,3 giữ một split cho “Gemma.” và “What?”. |
| RE-1/IM-1 · Cuộc gọi thiếu trạng thái | 00:34,5–00:35,8. Inset điện thoại hiện Cap và trạng thái kết nối. Sau đó tới Cap và split hai đầu. Inset thuộc hình truyện của cả hai lượt. |
| TX/RE-1 · Tự nói giống đối thoại | 00:06,5; 00:50,4; 01:10,4. Oval nét đứt, pop nhẹ cho lời tự nói thành tiếng. Xem [người nói và loại thoại của từng cue](../pilot01-v227-comic-delivery.json). |
| IM-1/TX · Cap và Gemma ngoài hình | 01:26,7 và 02:25,8 ghi Cap. 02:52,8–02:57,9 dùng nhãn Gemma ở lời ngoài khung. “Six.” thuộc Cap trong khung. |
| IM-1/TX · Leo | 01:18,6. Bubble dời lên cửa gần Leo, để thoáng mặt Gemma và biển OPEN. |
| TX/CO-3 · Chữ nhỏ | Tăng giới hạn từ 18 lên 27 px, tách câu và đổi vùng đặt theo bố cục. Cỡ cuối do FX đo nét Kalam Bold và lòng giấy. Kiểm 75 cue bằng cùng thuật toán auto-fit, cỡ thực đo 19–27 px tại 480p. Cần duyệt độ đọc ở kích thước điện thoại trên bản 1080p. |
| TX/RE-6 · Bubble thoại điện thoại vào sớm | Lời xin lỗi từ 00:35,8, lý do từ 00:38,48, câu hỏi từ 00:39,94 và giờ hẹn từ 00:41,70. Accent hồng theo âm đầu cụm học và giữ qua cuối cue. |
| RE-1 · Thiếu bước qua cửa café | 01:20,8–01:22,8. Panel khung cửa rồi rộng nội thất trước khi trở lại hai người ở bàn và cận tách. |
| RE-1 · Thiếu bước vào chợ | 02:47,2–02:50,6. Đi từ bên gallery qua phố, vào lối chợ, rồi cắt montage khám phá. |
| TX/RE-6 · Notebook đổi bố cục / mất ví dụ | Note 01 giữ cỡ chữ và cách xuống dòng qua phrase, meaning và example. Cả năm note giữ ví dụ qua nhịp đọc lại. |
| MO/RE · Góc trống ở đoạn ping | 00:32,3–00:32,7. Ba panel đã có đủ hình trong frame mở; âm ping ở mix gốc. |
| MO/RE · Wide sofa tĩnh | 01:09,8–01:13,0. Chuyển khung nhẹ về phía Gemma khi cô nói “This isn’t so bad.” Giữ khoảng lặng và ánh đèn nguyên cảnh. |
| MO/RE · Flash nền café trống ở cuối | 11:36,9 → 11:37,0. Cắt thẳng từ khung vẫy chào vào End Screen. |

- [Các đoạn đã sửa trên khung render](story-fixes.jpg), [cùng khung giữa Comic và Replay](two-viewings.jpg), [Notebook và đoạn kết](notebook-outro.jpg).
- [Số đo và chỉ mục ứng viên đổi hình](measurements.json). Đối chiếu 453 khung Replay với master sạch ở cùng thời điểm. Nguồn tiếng vẫn dùng các take đã có, có thêm ambience riêng ở hai đoạn vượt ngưỡng.
- Lượt sửa này soi có trọng điểm các mốc v2.26 và quét toàn bộ frame bằng máy. Trải nghiệm 1× ở độ phân giải cuối, đọc chữ và nghe qua loa điện thoại cần Owner duyệt.

Dựng lại từ [recipe v2.27](../rebuild_v227.py). Chạy `master` từ repo, build `VP-037` bằng Vidkit, rồi chạy `assemble` để ráp preview 7 chapter.
