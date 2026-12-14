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

## Bản duyệt v2.40 · 2026-12-14

Hai ô trích trong The Corner Notebook dùng nguyên lời Cap. Tiêu đề và từ khóa tô màu vẫn theo thiết kế đã duyệt. [Note 01 tại 03:55,200](v240-note01.jpg) thêm “at work” và [Note 02 tại 04:24,600](v240-note02.jpg) thêm “on tonight?”. Rà cả năm clip nguồn và năm câu thu trong MP4. Hai đoạn sửa đều dài 3,8 s, gồm fade giấy gốc. Dùng dữ liệu [notebook-cues](../notebook-v232/notebook-cues.json) và lệnh `render_notebook_v232.py --quote-patches <thư mục>` để tái xuất vùng hình. Ghép hai chuỗi PNG ở x=78, y=802 tại frame 7056 và 7938 của v2.39, sao chép luồng AAC và bảy chapter.

File cục bộ `pilot01-v240-1080p-review.mp4` giải mã toàn bộ ở 1080p30, 23.505 khung, 13:03,5. AAC trùng v2.39 theo SHA-256 luồng. [Bằng chứng hình, âm, chapter và cue](v240-review-evidence.json).

- Đối chiếu cụm tín hiệu trên toàn mix bằng [recipe](scan_replaced_audio.py) và [kết quả](v240-audio-scan.json). VA-763 có hai cụm trong nền tái lập và không có cụm trong bản mới theo ngưỡng đã nêu. Hai điểm match ENV06-B ở cuối Comic và Replay cùng khớp vùng 167,331 s trong WAV VP-032 sạch. Mẫu ENV06-B cũng khớp phần đầu BGM-01 đã đăng ký. Đây là dấu vết dùng chung nhạc; kết quả không cấp quyền hay xác minh từng stem trong mọi đoạn.
- Đối soát 101 cửa sổ đã định vị trước: 80 cửa sổ có đúng chuỗi từ theo sàng lọc ASR, 21 cần đối chiếu bổ sung. Rà lại từng clip nhỏ để tách lỗi nhận dạng khỏi khả năng lệch thật. Lead-in Replay, câu gương, câu phản ứng tin nhắn Comic/Replay, câu payoff và câu Notebook/Recall 03 được xác nhận từ cửa sổ nghe máy riêng. Một số cách đọc hoặc word timing của ASR còn cần tai nghe đối chiếu với take, đặc biệt FP-S04-01 và FP21. Không dùng bảng này làm phụ đề công khai.
- [Notebook nhẹ 6 trang](../../booklet/Corner-Notebook-Weekend-Plans.pdf) nặng khoảng 6,35 MB so với nguồn khoảng 32,43 MB, cùng kích thước trang và 1200×1700 px mỗi trang. [Soi cả sáu trang](v240-booklet-pages.jpg). Repo GitHub hiện ở chế độ riêng tư; chỉ dùng URL PDF xem được khi đăng xuất vào CTA.

## Bản duyệt v2.41 · 2026-12-14

Rà độ đổi hình ở 320 px tại ngưỡng FFmpeg scene score 0,30 đánh dấu 138 mốc trên v2.40. Soi từng khung ở ba cụm chuyển sát nhau. 00:06 là nối hook và 03:46,5 là đổi sang Notebook. 01:22,800 và 09:37,400 có hai frame mặt tiền chen giữa cảnh trong café và khung hai người. Bản v2.41 giữ thêm hai frame từ khung trong quán liền trước ở mỗi lượt, sang khung bàn đúng mốc cũ. [Khung trước–sau ở cả hai lượt](v241-cafe-two-frame-comparison.jpg) và [SHA, vị trí theo frame, số đo](v241-review-evidence.json).

File duyệt ngoài Git là `pilot01-v241-1080p-review.mp4`. Giữ 13:03,5, 1080p30 và bảy chapter, giải mã toàn bộ. AAC giống v2.39/v2.40 theo packet hash. Notebook v2.40, Takeaways 22 s và End Screen 7 s tiếp tục dùng qua cùng vị trí hình. Rà cửa sổ Your Turn cho khoảng 7,36 s giữa câu hỏi và đáp mẫu dựa trên mốc ASR. Đo cắt và spot check bổ sung cho rà thủ công, chưa có bảng shot toàn tập đủ trường của craft_signals.

QG-7 tiếp tục REVISE. Đã hoàn tất hai ô trích và hai lỗi chớp. Chờ rà mối nối âm thanh bằng tai, nghe xác nhận các cue ASR còn bất nhất, đối chiếu nguồn ngoài vùng thay, và duyệt phạm vi/HG-2/HG-3. File Notebook đã chuẩn bị, còn thiếu URL công khai. [Gói đăng nháp](../../long/en/publish/Publish-Pack.md).

### Lượt QG-7 sau v2.41

Đã chạy lại với [162 hàng shot](v241-shot-table.json), [kiểm âm và craft](v241-audio-and-craft-audit.md). [Báo cáo](../../long/07_REVIEW_REPORT.md) dẫn các cửa sổ còn mở theo đúng SHA.
