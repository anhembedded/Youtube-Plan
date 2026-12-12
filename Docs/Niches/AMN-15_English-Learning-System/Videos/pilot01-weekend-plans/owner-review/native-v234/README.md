# Pilot 01 v2.34 · Bản duyệt 1080p30

Bản MP4 đi kèm tại thư mục video của Owner, `Videos/AMN-15/Pilot01-1080p/pilot01-v234-1080p-candidate.mp4`. Dài 13:00,5, 7 chapter, 23.415 frame, 937.993.665 byte. SHA-256 `f4462622c0ca`. [Số đo](delivery-qc.json).

## Nguồn dựng

- Dựng lại từ các lớp gốc của [VP-032](../../long/en/produce/VP-032_directors-cut/project.json), [Opening D](../../long/en/produce/VP-040_opening-d-delivery/project.json) và [hook v2.20](../../long/en/produce/VP-041_hook-v220-delivery/project.json). Timeline ghép dùng lại mốc từ v2.26–v2.33. Ba insert ENV café, gallery và chợ dùng nguồn 720p30 sẵn, được scale trong khung 1080p. Các chương Recall, Your Turn và Takeaways dùng chuyển động của timeline nguồn.
- Giữ patch gương và diễn xuất sofa, dùng chung story master cho hai lượt. Comic có 75 cue bubble render bằng Vidkit, Kalam Bold đo được 41–60 px. Replay dùng chung hình truyện và master âm thanh. [Khung đối chiếu thoại, bước chân, café và chợ](comic-replay-1080p-qc.jpg).
- Notebook render chữ tại 1080p, giữ 10 ô ảnh, 20 take, bốn cue giấy. Chuyển reveal sang fade nguyên khối sau khi thấy viền ảnh ló trước và chữ bị cắt trong lúc mở thẻ. [Trạng thái từng chương và thẻ đang vào](chapter-states-1080p-qc.jpg).

## Kiểm bản xuất

Giải mã toàn bộ MP4. Quét 1.561 mẫu toàn tập ở 2 fps, không có mẫu gần đen theo ngưỡng luma p99 < 16. Kiểm 2.265 mẫu Replay theo clock truyện của v2.33, chênh luma trung vị 2,41/255. So mắt các cặp Comic / Replay ở chín mốc, gồm phần mở, gương, cuộc gọi, sofa, cửa café, bước chân, biển CLOSED, vào chợ và đoạn chốt. Hash luồng AAC trùng bản v2.33 và bảy ranh giới chapter trùng theo giây. [Số đo bản xuất](delivery-qc.json).

QG-6 chờ Owner xem hình và nghe qua điện thoại ở 1×. Bản này vẫn dùng ba insert ENV nguồn 720p. Kiểm trên bản này trước khi dựng phiên bản phát hành.

## Tái lập

Dựng ba dự án nguồn với `video-build --quality final`. Chạy [render Notebook](../notebook-v232/render_notebook_v232.py) và [mix cue](../notebook-v232/add_note_transition_sound.py) với `--master-dir <thư-mục-delivery>/notebook-revision`. Gọi [recipe bản 1080p](render_native.py) lần lượt với `story`, `assemble` và `qc`, mỗi lệnh nhận đường dẫn thư mục delivery. Giữ media lớn ở ngoài Git theo D-028.
