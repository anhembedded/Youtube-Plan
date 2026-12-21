# Ali Baba — tổng hợp sản xuất (bản web, 2026-12-16)

## Trạng thái
- Video dựng trên web Muse: 72 cảnh cắt từ 9 tờ ghép (mỗi tờ 8 cảnh, 2 cột × 4 hàng, theo `Docs/Resources/Images/README.md`), dài 10:08, 1280×720, 30fps.
- Ngoài EPIC-049 De-risk Shorts; đo riêng, không trộn KPI cụm Shorts.

## Kịch bản
- `Script-72-canh.md` (v5): mỗi cảnh một đoạn thoại khớp ô hình tương ứng.
- Tiêu chí owner: duyên dáng, hài, giải trí, câu đùa đại chúng/meme vừa phải; văn kể điện ảnh theo AMN-13 (D-099 đặt khán giả vào khoảnh khắc, D-098, D-094), SEQ + nhịp, mở bằng hình ảnh và trở lại ở cuối.
- Góc SL-01: nguồn gốc truyện, Hanna Diyab / Antoine Galland, Paris 1709, truyện mồ côi, Macdonald 1910, Jean Varsy dịch ngược, Mahdi.

## QC/QA (bắt buộc trước khi dựng)
Hai vòng kiểm tra độc lập: (1) biên tập — câu lặp, logic, tiếng Việt, câu đùa gượng; (2) khớp hình-thoại và dữ kiện.
Lỗi đã sửa ở v5: lệch hình-thoại cảnh 55–71; mật khẩu đóng cửa; lần đánh dấu phấn thứ hai + hai tên trinh sát (khớp số 37 chum); trả tự do Morgiana sau vụ chum dầu; Morgiana là người hầu nhà Cassim; đèn cạn dầu + giả giọng thủ lĩnh + dầu từ chum thật; minh oan bằng dao giấu trong áo; tuổi Galland; phạm vi khẳng định bản thảo Ả Rập; tên Macdonald/Varsy; giảm meme lặp.
Lưu ý còn mở: chi tiết "cân" theo bản kể phổ biến (Galland gốc là đồ đong); hình vẽ theo cân nên thoại giữ cân.

## Hook mở đầu và chất kênh
- Không để 2–3 giây đầu im lặng. Hook nói ngay giây đầu: "Vừng ơi, mở ra. Nhưng câu chuyện này, không có bản gốc."
- Âm thanh/hình ảnh nhận diện cố định: tranh sơn dầu màu trầm, một font tiêu đề, một màu nhấn, phụ đề một kiểu.
- Lời hứa 10 giây đầu phải được trả ở cuối video.

## Giọng và hiệu ứng
- Giọng đọc tiếng Việt tốc độ 1,5 lần so với bản chậm đầu tiên (2 lần là quá nhanh, đã xóa).
- Hiệu ứng: zoom chậm một chiều (không lia qua lại gây chóng mặt), mờ dần chuyển cảnh, viền tối, hạt phim, 30fps.
- Đề xuất hiệu ứng điểm nhấn bản sau: ánh sáng vàng khe cửa đá khi hô mật khẩu, lấp lánh kho báu, dấu phấn phát sáng, vệt sáng dao găm.
- Phụ đề: không để dòng tiêu đề nằm sát/chồng phụ đề; kiểm tra khung hình trước khi gửi.

## Hình ảnh
- 9 tờ ghép, prompt trong `Image-Prompts-9-to-ghep.md`; storyboard khớp thoại trong `Storyboard-72-canh.md`.
- Hình AI vẽ tái hiện: cần chú thích "Minh họa do AI vẽ" và chọn Altered content = Yes khi đăng; owner xác nhận điều khoản công cụ trước khi đăng công khai.
- Không dấu hiệu thiếu nhi, không mặt người thật rõ, bạo lực chỉ kể không tả đồ họa.

## Việc còn lại cho owner
- Nghe/xem bản cuối, quyết định giọng nhân bản local thay giọng web nếu muốn.
- Chọn kênh đăng AMN-16, viết lý do "not made for kids", đăng Private kiểm tra nhãn trước khi Public.

## Bài học âm lượng nhạc (2026-12-16)
Nhạc nền tự chế ở mức khoảng 12% nhưng khi trộn tự động bị hạ thêm một nửa, đo thực tế nhỏ hơn giọng đọc khoảng 15dB nên gần như không nghe thấy. Cách đúng: trộn không tự động hạ âm lượng, nâng nhạc gấp khoảng 3 lần so với bản chìm, đo lại bằng volumedetect/loudnorm trước khi gửi; nhạc vẫn nằm dưới giọng đọc, đoạn cao trào nổi hơn. Quy chuẩn: nhạc khoảng 10–15% cảm nhận thực tế, kiểm tra bằng tai và số đo, không chỉ theo phần trăm đặt trong lệnh trộn.
