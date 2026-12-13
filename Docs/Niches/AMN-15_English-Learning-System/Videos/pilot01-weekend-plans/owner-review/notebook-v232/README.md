# The Corner Notebook v2.32 · Học cụm từ từ tình huống

[Bản mới có giọng, animation và cue chuyển Note](notebook-v232-voiced-cues.mp4) · [Bản có animation, 2:35](notebook-v232-motion.mp4) · [Khung kiểm animation](notebook-v232-motion-check.jpg) · [Bản blocking trước](notebook-v232-blocking.mp4) · [20 pickup ElevenLabs](ELEVENLABS.md) · [Brief 10 ô truyện](ARTWORK.md).

| Giây từ đầu chương | Cụm từ | Hai tình huống |
|---|---|---|
| 8.0–37.4 | Something came up. | Dinner plans · Arriving late |
| 37.4–66.8 | Can we take a rain check? | Coffee after work · Moving the movie |
| 66.8–96.2 | ended up + -ing | Dinner at home · The wrong train |
| 96.2–125.6 | It was pretty chill. | A quiet Sunday · A casual get-together |
| 125.6–155.1 | Let’s play it by ear. | Park or café? · Booking dinner |

Mỗi Note đi từ câu trong truyện tới hai ví dụ và một câu chốt. Trong ví dụ, giữ hình và tình huống khoảng 1,15 giây trước câu đầu. Hai vai lên từng lượt, cụm học được nhấn bằng mực tím. Nhịp chốt giữ trang đọc trong khoảng 7,3 giây. Khi có take thật, timeline lấy lại thời lượng file và canh highlight theo âm đầu. Khung ảnh giữ Tactile Ink & Print và Kalam. Các case đang là sơ đồ giấy để xem nhịp. 10 artwork 16:9 là đầu vào còn chờ. Hai bản so sánh cũ được giữ để đối chiếu.

Bản MP4 đã giải mã hình và tiếng, thời lượng 155.1 s. Có lời dẫn và năm trích đoạn dùng take sẵn. Ví dụ và câu chốt mới có chữ và khoảng giữ, chưa có voice thu. SHA-256 `db67978df1b2`.

[Dữ liệu thoại và artwork](notebook-cues.json) · [Mốc từng pickup](blocking-measurements.json) · [Recipe](render_notebook_v232.py). Khi bind đủ media, thay chương Notebook 03:46,5–05:10,0 trong v2.31, cập nhật chapter sau và giữ nguyên các khoảng Recall, Your Turn và Takeaways. Với nhịp preview, bản full ước tính 13:01. QG-6 còn mở.

## Animation theo nội dung

Ảnh Polaroid mở rồi trôi nhẹ trong lòng ảnh. Mỗi ví dụ hiện kế hoạch, mũi tên, rồi mới hiện tình huống phát sinh. Câu thoại vào sau nhịp nhìn 1,15 giây. Dòng chữ lên nguyên khối và giữ vị trí trong cửa sổ đọc. Trang chốt vẽ nét gạch và trả lại hai thẻ tình huống lần lượt. Khi ô artwork thật có mặt, camera chỉ dịch phía trong vùng ảnh.

Đã kiểm thứ tự hai ô và độ ổn định của vùng thoại ở cả năm Note trên render 24 fps. Âm thanh giải mã trùng bản blocking. SHA-256 `a17ea811adb4`. [Mốc và số đo](motion-measurements.json).

## Hai giọng ElevenLabs đã được tích hợp

20/20 take gen qua [ElevenLabs MCP](https://elevenlabs.io/app/flows/1aWvIXx1TTAFw6neAiIH) bằng Jessica và Mark bản professional, model `eleven_v4`. Tên và câu thoại lấy nguyên từ manifest đã chốt. Kiểm ASR cục bộ đủ 20 câu sau khi chuẩn hóa dấu câu và dấu sắc trong “café”. Giữ MP3 đã nhận và mốc nhận dạng từ ở bảng nguồn. Đo thời lượng thật của từng file và gắn mốc đổi màu cụm học tại từ đầu tiên của cụm trong ví dụ.

[Bản có giọng](notebook-v232-voiced.mp4), 155.0 s, 24 fps, SHA-256 `68d7a6ef0bf7`. [Danh sách nguồn](elevenlabs-generations.json) · [Đối chiếu câu đọc](elevenlabs-audio-check.json) · [Mốc dựng sau khi có thoại](voiced-measurements.json). Các ô minh họa mới còn dùng sơ đồ tình huống. Bản này để xem riêng chương Notebook trước khi khóa hình và ghép tập.

## Cue báo sang cụm mới

Tiếng giấy SFX-28 lướt một lần khi vào Note 02, 03, 04 và 05. Mốc cue là 00:37,47, 01:06,87, 01:36,27 và 02:05,67. Đuôi giấy kết thúc trước câu đầu của Note. Đã kiểm track hình trùng bản có giọng và mức bản có cue −15,9 LUFS, −2,7 dBTP. [Bản mới](notebook-v232-voiced-cues.mp4) · [Số đo](note-cue-measurements.json) · [Recipe](add_note_transition_sound.py).

## Bản duyệt toàn tập và QC kỹ thuật · 2026-12-13

[Bản full v2.32 — 13:00,5](../comic-story-replay/pilot01-v232-notebook-full-review.mp4), SHA-256 `af14b2e07601`, 7 chapter, 18.732 frame ở 960×540/24 fps. Phần truyện và các chương kế tiếp lấy hình từ bản duyệt v2.31. Thay khoảng 03:46,5–05:10,0 cũ bằng 155 giây Notebook có cả 20 pickup và bốn cue giấy.

| Chương | Mốc mới |
|---|---|
| Comic Experience | 00:00,0 |
| The Corner Notebook | 03:46,5 |
| Comic Recall | 06:21,5 |
| Your Turn | 07:35,8 |
| Story Replay | 08:05,1 |
| Your Takeaways | 12:01,1 |
| Gemma’s Signature Outro | 12:31,3 |

Đã giải mã hết bản xuất, kiểm 41 khung dựa trên nguồn, 8 mẫu audio, các ranh giới chapter và đầu truyện Replay ở 08:14,6. Mức xuất -16.3 LUFS, true peak -2.0 dBTP. [Khung quanh chapter](full-review-chapter-boundaries.jpg) · [Năm Note trên bản full](full-review-notebook-five-notes.jpg) · [Số đo](full-review-measurements.json).

Còn 10 ảnh ví dụ và bản xuất chất lượng đích. Chính sách tạo ảnh của repo giao phần gen ảnh cho Owner trừ khi Owner giao riêng; [brief đã sẵn](ARTWORK.md). Bản 960×540 chỉ dùng để duyệt phối hợp hình–tiếng và nhịp. QG-6, QC cuối ở độ phân giải đích và kiểm điện thoại còn mở.

Cách chạy lại sau khi có ảnh. Chạy lần lượt `render_notebook_v232.py`, `add_note_transition_sound.py`, `assemble_notebook_full_review.py`, rồi `check_notebook_full_review.py <pilot-folder>`.
