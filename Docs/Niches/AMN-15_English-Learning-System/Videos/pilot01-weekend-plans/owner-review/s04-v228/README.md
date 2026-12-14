# S04 v2.28 · Gemma cứu tối thứ Sáu

**Bản thử 18 giây, tương ứng 00:58–01:16 của tập.** [Trước sửa](s04-v227-before.mp4) · [Comic có bubble](s04-v228-comic.mp4) · [Replay sạch](s04-v228-cinematic.mp4) · [Khung đối chiếu nhịp](s04-v228-frames.jpg).

| Mốc trong tập | Hình và ý diễn |
|---|---|
| 01:02,1–01:02,9 | Match cận búi tóc sau trang mì và remote. Giữ 0,8 s để nhận diện cùng kiểu tóc. |
| 01:02,9–01:04,3 | Mở toàn cảnh, giữ 1,4 s để thấy đồ ngủ và tô mì trước khi vào nét mặt. |
| 01:04,3–01:06,4 | Cận vừa VA-842. Gemma cười về phía TV bên trái. |
| 01:06,4–01:09,8 | VA-843. Mắt khép, vai hạ, đũa hạ lên miệng tô. |
| 01:09,8–01:13,3 | Quay lại cận nụ cười nhẹ cho câu tự nhủ đã thu của Jessica, sau đó hòa sang kính mưa. |

Dựng bằng [recipe](rebuild_s04_v228.py) và [timeline B012 native](../../long/en/timeline.s04-sofa-v228.json). [Prompt và nguồn ảnh](IMAGEGEN.md). Hai pose mới giữ cùng bên TV, cửa kính, đèn và tô sứ. Các bản thử đều có 180 frame, 854×480, 10 fps và cùng SHA-256 của PCM giải mã `f747fb133999e8cfcca4587067e367045102a47216a18fcd2dea51884fa86fe2`. Preview là các pose minh họa theo cut, với phản ứng thể hiện bằng hình trên track tiếng gốc. Đã đưa cùng nhịp này vào [bản toàn tập v2.28](../comic-story-replay/pilot01-v228-two-viewings.mp4). Bản v2.27 là mốc so sánh. QG-6 đang mở.

## Bản toàn tập

[Bản 11:49 có bảy chapter](../comic-story-replay/pilot01-v228-two-viewings.mp4), SHA-256 `1b0dbab0266d`. Đoạn thay hình chạy từ 00:58 đến 01:16 ở Comic và từ 08:01,1 đến 08:19,1 ở Replay. Chọn frame cận đã sạch lớp hòa từ trang montage để giữ ở hai mốc. Đối chiếu 72 frame trong các đoạn ghép và 8 frame sát biên, đọc đủ 7.090 frame và xác nhận PCM của cả tập trùng v2.27. [Khung hai lượt](s04-v228-full-cut-check.jpg) · [Số đo](full-cut-measurements.json) · [Recipe ráp](assemble_full_v228.py).

## v2.29 · Tiếng cười của Gemma

[Trước khi thêm tiếng cười](s04-laugh-before.mp4) · [Sau khi thêm tiếng cười](s04-laugh-after.mp4) · [Toàn tập v2.29](../comic-story-replay/pilot01-v229-two-viewings.mp4).

Tiếng cười không lời của Jessica từ T25 vào ở 01:04,43 và 08:07,53. Dùng phần 0,09–0,66 s của take, với fade đầu và cuối, trên nền cảnh đã ráp. FP01 “You know what? This isn’t so bad.” vẫn là câu tự nhủ khi Gemma đã thả lỏng. Giữ mọi nguồn thoại. Bản xuất dùng nguyên track hình của v2.28 và cùng bảy chapter. Mix trung bình -15.3 LUFS, true peak -2.1 dBTP. [Cách phối](mix_s04_laugh_v229.py) · [Số đo](laugh-mix-measurements.json).
