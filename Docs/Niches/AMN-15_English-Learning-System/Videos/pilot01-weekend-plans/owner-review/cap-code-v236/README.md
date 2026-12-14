# Pilot 01 v2.36 · Cap nhìn thấy lỗi Python

Owner chọn hiển thị code lỗi trên laptop ở cảnh Cap gọi Gemma (chat 2026-12-14). [Khung góc qua vai, ImageGen](cap-python-error.png) thay cue mở đầu lời xin lỗi. Câu thoại tiếp theo và cue cụm học “Something came up at work” giữ theo v2.35. Nền của bản xem thử là MP4 v2.35 đã qua QC cục bộ.

| Lượt xem | Mốc thay | Frame bắt đầu | Frame sau đoạn thay |
| :--- | :--- | ---: | ---: |
| Comic Experience | 00:35,800–00:37,900 | 1074 | 1137 |
| Story Replay | 08:50,400–08:52,500 | 15912 | 15975 |

## Dựng lại

Từ thư mục này, thay đường dẫn MP4 nguồn và đích bằng đường dẫn bản nền và bản duyệt cục bộ. FFmpeg dùng ảnh 16:9 trong đúng hai cửa sổ thời gian, mã hóa lại hình bằng libx264 và sao chép luồng AAC và các chương từ nguồn.

```powershell
$graph = "[1:v]scale=1920:1080:flags=lanczos,setsar=1[art];[0:v][art]overlay=enable='gte(t,35.799)*lt(t,37.899)+gte(t,530.399)*lt(t,532.499)'[v]"
ffmpeg -nostdin -n -i pilot01-v235-1080p-review.mp4 -i cap-python-error.png -filter_complex_threads 2 -filter_complex $graph -map '[v]' -map 0:a:0 -map_chapters 0 -map_metadata 0 -metadata 'title=Weekend Plans - 1080p review v2.36' -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a copy -movflags +faststart pilot01-v236-1080p-review.mp4
```

## Kiểm bản xuất

Bản duyệt 1080p30 có 23.265 frame và 7 chương, dài 775,5 giây. Đã kiểm các khung đầu, giữa, cuối và hai khung kề của mỗi đoạn thay. Hash luồng AAC trùng v2.35 và toàn bộ file giải mã thành công. [Số đo](measurements.json). QG-6 chờ Owner xem ở tốc độ thật trên điện thoại.
