# Pilot 01 · Animatic v2.7

- **Bản xem:** [MP4 có thoại, nhạc, SFX và phụ đề English](pilot01-animatic.mp4). Thời lượng 4:19.933, 960×540, 30 fps, 39.4 MB, SHA-256 rút gọn `809789ca8b24`.
- **Đầu vào:** Opening Owner đã duyệt `32e8bd363310` làm đoạn đầu đến 0:45.50. Dùng cùng nội dung hình/tiếng, đổi cỡ và mã hóa lại để ghép. Phần sau dựng bằng Vidkit từ [timeline animatic](../../long/en/timeline.animatic.json) và take thoại hiện có. Timeline tính từ S04. Khi đọc timecode, cộng 45.50 s để đối chiếu MP4.
- **Đối chiếu:** [Storyboard v2.7](../../long/06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09) · [Cue chuyển phần](../../long/06_VISUAL_STORYBOARD.md#54-cue-chuyển-phần-toàn-tập--chapter-choreography) · [Audio Design](../../long/06b_AUDIO_DESIGN.md#33-cầu-âm-giữa-các-phần-của-animatic-v27).

## Các điểm chuyển trong MP4

- **0:45.50 · Tối mưa.** Cửa sổ xuất hiện trước sofa. Kiểm các frame hai thời điểm để thấy chuyển động vùng kính. Mưa, hạt hơi bát tạm và ánh TV vào trên các cut riêng.
- **1:08.57 · Cap bắt đầu đáp sau deadpan.** Khoảng từ cuối file T07 đến đầu T08 là 1,0 s. Cận Cap tạm dùng một biểu cảm. Hai trạng thái mắt chờ artwork.
- **1:25.53 · Sang chợ.** Tiếng chợ lên cùng reveal. Plate tạm vào thẳng trong chợ; góc qua vai từ phía gallery chưa có.
- **1:37.95 · Nhịp cất điện thoại.** 1,12 s được dành cho hành động trước T14. Bản tạm dùng crop người và Foley túi. Cần pose tay, máy, miệng túi và trạng thái sau cất để người xem thấy rõ lựa chọn của Gemma.
- **1:45.39 / 2:05.48 / 2:20.47.** Notebook → Listen Again lượt sạch → lượt transcript. Năm thẻ Notebook đi đủ trước hai lượt nghe.
- **2:36.95 / 3:29.84.** Comic Recall → Your Turn. Năm khoảng từ hết file câu hỏi đến đầu đáp án lần lượt 3,6 / 4,4 / 4,5 / 3,3 / 4,7 s. Your Turn giữ 7,0 s từ hết câu hỏi đến đầu đáp mẫu.
- **3:46.04 / 4:00.04 / 4:07.95.** Summary → Closure → End Screen. Summary giữ 14 s. End Screen giữ 12 s; bố trí native còn chờ kiểm trong YouTube Studio.

## Kết quả kiểm và việc còn mở

- `video-timeline` giải 119 clip, 0 lỗi. Vidkit sample render kết thúc thành công. MP4 giải mã hết cả hình và tiếng, phụ đề có track riêng. Đo toàn file được −14,4 LUFS và −0,4 dBTP; đây là mức của bản review, peak còn cần chỉnh khi khóa bản xuất.
- Kiểm khung tiêu biểu từ opening, đổi đồ, café, gallery, chợ và toàn bộ phần học. Đã sửa crop đầu S04 sau lượt kiểm để tránh lộ sofa sớm. Kiểm chuyển động vùng mưa từ hai frame của bản đã sửa. Đánh giá xem/nghe liền mạch trên điện thoại và Directorial PASS vẫn còn mở.
- Ba integration test VK-133 đạt. Bài test timeline chạy cả custom preset và built-in. Frame info của cut sofa đọc được hạt rain và preset hơi tạm của ngách. Chưa sửa engine.
- Artwork và Foley còn thiếu theo [§6.2 storyboard](../../long/06_VISUAL_STORYBOARD.md#62-quyết-định-artwork-sau-khi-đạo-diễn) và [Audio Design §3.2](../../long/06b_AUDIO_DESIGN.md#32-cue-theo-cut--s04s09). Mưa và ánh dùng effect đã có; hơi trong animatic là proxy, cần duyệt dạng hơi thực tế. Lượt ráp này ưu tiên kiểm nhịp trước khi Owner tạo artwork mới. QG-6 còn mở.
