# Bản thử âm thanh sau QG-7 · 2026-12-14

Bản duyệt v2.37 là mốc so sánh. Các clip thử nằm ngoài Git tại Videos/AMN-15/Pilot01-v235/qg7-audio-revision. Các kết quả dưới đây chưa thay luồng âm thanh của MP4 v2.37.

| Việc | Đầu ra | Bằng chứng và giới hạn |
| :--- | :--- | :--- |
| ENV06-B phố → gallery | gallery-cleared-audio-preview-v2.mp4, 8 s | Dùng BGM-01 và nền phố VA-321 đã truy ngược nguồn, thay khoảng 2,7 s trong clip bắt đầu tại 02:12 của v2.37. Đã giải mã clip thử. Trước khi áp vào toàn tập cần kiểm mốc hai đầu ở cả Comic và Replay để giữ các lượt thoại kề cảnh. |
| S04 Kitchen to Sofa | s04-cleared-audio-preview.mp4, 20 s | Dựng lại hai mix VP-032 bằng vidkit với cùng thoại/Foley. Bản mới thay cue VA-763 bằng BGM-01 đã có hồ sơ nguồn. Tính hiệu hai mix và đặt vào v2.37 theo canh sóng. Tại bảy cửa sổ 1 s, độ lớn hệ số chiếu theo cue cũ giảm từ 0,063–0,108 xuống 0,001–0,024. Còn cần nghe lại chuyển cảnh và kiểm phần dư trước khi đóng lỗi nguồn. |
| ORI-06 Your Takeaways | [Take Jessica](ORI-06_jessica_candidate.mp3), [nguồn MCP](ori-06-provenance.json), takeaways-jessica-preview.mp4 | Owner giao tạo thêm. Eleven v4, Jessica – Playful, Bright, Warm, 7,36 s. Dùng nguyên lời ORI-06 trong [05](../../long/en/05_SCRIPT.md). Đã giải mã bản thử 10 s. Khi ráp bản phát hành cần canh đủ nhịp đọc Summary sau lời dẫn theo 05b. |
| Chuẩn bị đăng | [Bản nháp copy YouTube](../../long/en/publish/YouTube-copy-draft.md) | Tiêu đề, mô tả, bảy chapter và bình luận ghim. Gói đăng cuối cần đúng bản khóa, URL Notebook, thumbnail và nghiệm thu. |

## Thumbnail nháp

[Xem cả ba ở kích thước nhỏ](thumbnail-draft-phone-size.jpg) · [A: Gemma và Cap](thumbnail-draft-a.jpg) · [B: Rain Check](thumbnail-draft-b.jpg) · [C: What Now](thumbnail-draft-c.jpg). Ba mẫu dùng lại artwork tập và chữ biên tập; chưa phải các biến thể phát hành.

## Proof toàn tập v2.38

File cục bộ `pilot01-v238-audio-proof.mp4` giữ nguyên luồng hình, 23.265 frame, thời lượng 12:55,5 và bảy chapter của v2.37. Hai vùng Kitchen to Sofa dùng hiệu giữa hai mix VP-032 (một mix gốc và một mix dùng BGM-01 cùng cue); hai vùng gallery dùng BGM-01 + VA-321, có fade ở ranh giới. [Số đo file và cửa sổ áp](v238-proof.json). Đã giải mã toàn tập và đối chiếu hash luồng hình. Do khử cue khỏi mix đã trộn, việc còn lại là nghe lại khoảnh khắc nối, kiểm mức dư của cue VA-763 và phần giữ âm quanh gallery trước khi đóng lỗi. Bản proof giữ các take Cap của v2.37. ORI-06 có bản thử riêng, chưa đưa vào proof toàn tập do thời lượng đọc Summary cần giữ đủ sau lời dẫn.

## Proof v2.38b · canh lại theo mẫu âm thanh

Bản thử toàn tập dùng tiếp là `pilot01-v238b-audio-proof.mp4`. Bản v2.38 đầu cách trên chưa đạt do lệch mốc seek. Bản b dò trực tiếp vị trí trong PCM toàn tập bằng các cửa sổ waveform VP-032 và ENV06-B trước khi đưa hiệu mix vào. [Thông số và mốc theo mẫu](v238b-proof.json). Đã giải mã toàn file và đối chiếu hash hình, 23.265 frame cùng bảy chapter với v2.37.

Đo trung vị trên bảy cửa sổ 1 s cho thấy hệ số chiếu theo VA-763 giảm 95,26% ở Comic và 95,73% ở Replay. [Số đo](v238b-music-residual.json). Đây là bằng chứng giảm tín hiệu trong các đoạn đo. Phần dư, hai mối nối gallery, tích hợp ORI-06 và các bước nghiệm thu vẫn còn mở. Đối với bản phát hành, ưu tiên xuất mix sạch từ các lớp có nguồn nếu kiểm nghe hoặc kiểm tra quyền còn vướng.

## Bản duyệt v2.39 · 2026-12-14

File ngoài Git: `Videos/AMN-15/Pilot01-v235/qg7-audio-revision/pilot01-v239-1080p-review.mp4` (13:03,5, 1080p30, 23.505 khung). Các bản v2.37 và v2.38b lịch sử vắng trên máy này. Dựng lại nền từ v2.35 đã xác minh SHA, ghép khung Python v2.36 ở hai lượt và khớp đủ năm vị trí take B của Cap bằng recipe v2.37. Bản tái lập dùng NVENC và có SHA riêng. [Hash đầu vào, điểm cắt và số đo](v239-review-evidence.json).

- S04 hai lượt dùng lại mix VP-032 từ các lớp gốc. Thay đúng file `VA-763_Kitchen_To_Sofa.mp3` của `MUS03-cozy` trong bản sao `timeline.candidate-v224.json` bằng `BGM-01_urban-acoustic-warm_30s.mp3` rồi chạy `video-build --audio-only` trên bản sao VP-032. Kết quả pass DL-1/2/3. Thay nguyên vùng cue, khớp thoại theo mẫu và chèn lại tiếng cười Jessica. Vùng chuyển 80 ms dùng mix cũ tại hai đầu ngoài vùng nhạc chính.
- Hai đoạn ENV06-B thay trọn 2,7 s âm thanh nhúng bằng BGM-01 và VA-321. Hai rìa 60 ms nằm ngoài cửa sổ thay. Việc khớp waveform xác nhận vị trí cắt. Xác minh nguồn cho toàn bộ phần âm thanh còn lại của master là việc mở.
- ORI-06 Jessica từ 12:01,400 đến 12:08,760. Chèn 8 s trên plate đang giữ, sau đó tiếp tục nhịp chuyển café và outro gốc. [Khung 12:31,300](v239-summary-reading.jpg) và kiểm độc lập tới 12:31,400 cho ít nhất 22,64 s đọc sau file thoại. Tiêu đề giữ nguyên bố cục đã duyệt.
- FFmpeg giải mã toàn bộ hình/tiếng. Đo –16,4 LUFS, –1,8 dBTP. Các clip trích cục bộ có tên `v239-comic-s04.mp4`, `v239-replay-s04.mp4`, `v239-comic-gallery.mp4`, `v239-replay-gallery.mp4` và `v239-takeaways.mp4`.
- [Recipe ghép cuối](rebuild_v239.py) nhận thư mục pilot, MP4 nền v2.37 tái lập, hai WAV VP-032 và đường dẫn MP4 đích theo thứ tự. Recipe v2.37 nằm tại [cap-voice-v237](../cap-voice-v237/README.md). Các bản dựng lớn lưu ngoài Git.

QG-7 tiếp tục REVISE. Kiểm lời thoại toàn tập theo AA-22/23, rà nguồn và điểm nối âm thanh còn lại, xác nhận HG-1 cho phạm vi bảy chương, rồi nghiệm thu HG-2/HG-3 trên đúng file. [Báo cáo phản biện](../../long/07_REVIEW_REPORT.md).

## Rà lời phát v2.39

Chạy Faster Whisper base.en cục bộ trên PCM mono 16 kHz giải mã từ MP4 v2.39. Máy nhận 178 đoạn. Đây là lượt sàng lọc; transcript tự động có thể nhận sai từ hoặc mốc. Rà lại các đoạn dưới bằng đoạn cắt riêng, tắt VAD.

| Vị trí | Kết quả và giới hạn |
| :--- | :--- |
| Comic 01:09 và Replay 09:23,6 | Cả hai trích đoạn sau khi thay mix đều nhận đúng “You know what? This isn't so bad.” |
| Notebook 04:24–04:26 · Note 02 | ASR trên MP4 và trên file nguồn `R02_ans_rain_check.mp3` đều nhận “Can we take a rain check on tonight?”. [Khung Note 02](v239-note02-exact-match.jpg) in “Can we take a rain check?” trong ô trích thoại bên dưới. Cần đồng bộ ô trích với câu Cap; tiêu đề vẫn có thể giữ cụm mục tiêu. |
| Takeaways 12:01,4 | ASR nhận đầy đủ bốn câu Jessica đọc. Độc lập xác nhận take khớp waveform. |
| Cap chào cuối ở khoảng 12:54,5 | ASR ghi “See ya”. Hồ sơ take B đã duyệt ghi “See you.”. Khác biệt cách ghi chưa đủ căn cứ để đổi take. |

Kiểm hai khung từ cùng cảnh ở 00:40,6 và 08:55,2: Comic có balloon của Cap với từ tô màu, Replay giữ đúng khung hai người và tắt balloon. Hai khung này là kiểm điểm, không thay cho rà toàn tập.
