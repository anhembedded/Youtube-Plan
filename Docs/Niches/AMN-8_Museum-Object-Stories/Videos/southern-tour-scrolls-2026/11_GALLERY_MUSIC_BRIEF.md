# 11 — Bản mô tả nhạc cho phần chiêm ngưỡng (cảnh `SC-34`) — Cuộn tranh Nam tuần, video dài (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-18) |
| Status | **Đã có nhạc: owner chọn `BGM-14` (Wistful Lanterns, 240 giây), `BGM-15` để dự phòng.** Bản mô tả ban đầu để owner tạo nhạc. Owner duyệt hướng này (chat 2026-11-18: phần chiêm ngưỡng khoảng 5 phút, nhạc mới giàu cảm xúc, đặt sau lời kết). Công cụ tạo nhạc và chi phí là việc của owner |
| Căn cứ | [09_AUDIO_DESIGN.md](09_AUDIO_DESIGN.md) (nhạc giọng đọc), [D-135](../../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md) và [D-138](../../../../Decisions/D-138_all-channels-music-range-12-to-26.md) (mức nhạc), [en/S2_script_en.md](en/S2_script_en.md) (cảnh `SC-34`) |

## At a glance
| | |
| :--- | :--- |
| Là gì | Một bản nhạc **240 giây** (4 phút, đúng độ dài bản nhạc `BGM-14` owner đã chọn) không lời cho cảnh cuối: camera lia chậm dọc toàn cuộn 13,9 m từ trang đề chữ Hán đến Thái Sơn, rồi lùi ra cả cuộn |
| Cảm xúc | Náo nức lúc đoàn xa giá ra khỏi thành, hoài niệm khi đi qua làng và cầu đá, đáng tiếc và lắng khi tới núi và lùi ra; không bi lụy, không kịch tính |
| Chờ | Owner tạo bản nhạc, lưu `Docs/Resources/Audio/BGM/BGM-14_gallery-southern-tour.mp3` và đăng ký trong [BGM/README.md](../../../../Resources/Audio/BGM/README.md); hiện bản dựng dùng tạm `BGM-03` |
| Tiếp theo | Khi có tệp: đổi `BGM-03` thành `BGM-14` ở `SC-34`, đo lại mức, nghe lại cả cảnh |

## 1. Yêu cầu chung
- **Độ dài đúng 240 giây** (bản đã chọn), không lặp ngắn kiểu vòng; nếu công cụ chỉ tạo bản ngắn thì nối bằng chuyển chéo ở chỗ đổi đoạn, không lặp một đoạn quá hai lần.
- **Nhạc cụ:** dây (cello, violin), piano, một nhạc cụ hơi mộc (sáo trúc hoặc đàn nhị rất khẽ để gợi Trung Hoa, không sa vào nhạc cổ trang rập khuôn); không trống lớn, không dàn nhạc hoàng cung, không giọng hát.
- **Không dùng giai điệu có bản quyền của bài có sẵn**; chỉ nhạc do công cụ của owner tạo và theo giấy phép của gói đang dùng (quyết định của owner).
- **Mức:** theo gói AMN-8, mặc định 18 dB dưới giọng; cảnh này không có giọng nên nhạc có thể to hơn, mục tiêu −16 đến −14 LUFS tích hợp trước khi cân với phần còn lại.
- **Mở đầu liền mạch** với nhạc kết `BGM-12` của `SC-33` (cùng cung, kết treo không giải) và **kết thúc rơi chậm trong 8 giây**, không cắt đột ngột.

## 2. Cấu trúc theo thời gian (mốc tính từ đầu cảnh)
| Mốc | Hình | Cảm xúc | Nhạc |
| :--- | :--- | :--- | :--- |
| 0:00–0:45 | Trang đề chữ Hán rồi tường thành Tế Nam, cổng, cầu | Náo nức, mở ra | Piano nhịp nhẹ, dây vào dần, nhịp 70 đến 76; một giai điệu ngắn dễ nhớ |
| 0:45–1:45 | Đoàn kỵ mã, làng, chợ | Ấm, nhộn nhịp | Giai điệu chính mở rộng, thêm sáo hoặc nhị khẽ; năng lượng cao nhất của cảnh |
| 1:45–3:00 | Cầu đá, dòng suối, thị trấn | Hoài niệm | Thưa dần, cello dẫn, piano vòng hợp âm đơn giản; giai điệu chính trở lại chậm hơn |
| 3:00–4:10 | Đường mòn, chùa, núi Thái Sơn | Đáng tiếc, trang nghiêm | Dây dài, ít nốt; một lần dâng nhẹ khi tới đỉnh |
| 4:10–5:00 | Lùi ra cả cuộn 13,9 m | Lắng, biết ơn | Giai điệu chính lần cuối, nốt cuối kéo dài và tan |

## 3. Câu mô tả cho công cụ tạo nhạc (gợi ý, sửa theo công cụ)
> "Instrumental, cinematic and tender, for a slow camera glide along a Chinese silk handscroll. Solo piano and cello with warm strings and a very soft bamboo flute. Begins with a gentle, hopeful motif, grows warm and busy, turns nostalgic, then settles into a quiet, grateful ending. No drums, no vocals, no heroic brass. About 5 minutes, 72 bpm, D minor to D major, ending slowly."

## 4. Việc tiếp theo
Owner tạo và đưa tệp vào thư viện → cập nhật `SC-34` → dựng lại và nghe. Trong lúc chờ, bản dựng dùng `BGM-03` tạm.
