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
