# Pilot 01 v2.33 · Notebook có đủ minh họa

[Bản duyệt toàn tập 13:00,5](../comic-story-replay/pilot01-v233-notebook-full-review.mp4) · [Chương Notebook 2:35](notebook-v233-voiced-cues.mp4) · [10 ô minh họa](artwork-contact-sheet.jpg) · [Danh mục artwork](artwork-manifest.json).

## Tạo hình và lắp dựng

Đã so cả mười ô với BP-14 và tình huống trong [brief Notebook](../notebook-v232/ARTWORK.md). Sáu ô có Cap được dựng lại với dossier, ảnh mặt và diễn xuất, outfit đúng bối cảnh, thước tỉ lệ và ảnh cảnh. Kiểm ở ô nhỏ các dấu hiệu Cap gồm kính chữ nhật, mái tóc vuốt lệch, mặt thon sạch râu, áo tweed nâu, cổ lọ đen và cử chỉ tiết chế. Gemma dùng bộ face, lineup và gesture do Owner chọn. NB-02B là cận đạo cụ và giữ kết quả đầu. Cả mười ảnh có hồ sơ nguồn và hash trong manifest. [Hồ sơ Cap](../../../../Channel/characters/cap/profile.json) · [Hồ sơ Gemma](../../../../Channel/characters/gemma/profile.json).

Thay đủ sơ đồ bằng ảnh. Mũi tên chỉ từ tình huống trên xuống kết quả bên dưới. Khung ảnh trôi nhẹ trong vùng ảnh, chữ thoại giữ nguyên vị trí đọc. Bản ráp sử dụng 20 pickup đã có, highlight theo mốc từ và bốn cue giấy từ SFX-28. Build illustrated dừng nếu thiếu ảnh hoặc pickup. [Mốc thoại](voiced-measurements.json) · [Đo cue giấy](note-cue-measurements.json).

## QC bản duyệt · 2026-12-13

| Kiểm | Bằng chứng |
|---|---|
| Giải mã toàn file, thời lượng và ranh giới | 780,5 s, 18.732 frame, 960×540/24 fps, 7 chapter, 46.169.639 byte. SHA-256 `195671421516`. [Ranh giới chapter](full-review-chapter-boundaries.jpg) |
| Căn hình và tiếng | 41 mẫu hình đối chiếu, chênh trung bình lớn nhất trong một mẫu 2,18/255. 8 mẫu audio đối chiếu có tương quan từ 0,9967 và offset đo được 5 ms. −16,3 LUFS, −2,0 dBTP. [Số đo](full-review-measurements.json) |
| Quét màn hình đen | 1.561 mẫu toàn tập ở 2 fps, không có mẫu gần đen theo ngưỡng luma p99 < 16. |
| Hình, chữ và mạch truyện | Đã soi ảnh và trang lên hình của cả năm Note, các mốc chuyển chapter và cặp mẫu Comic/Replay ở đoạn gọi điện, vào café và vào chợ. Ở mẫu cuộc gọi, lượt Comic có bubble hướng về Cap, Replay có cùng bố cục sạch. [Năm Note](full-review-notebook-five-notes.jpg) · [Khung hai lượt](comic-replay-pairs.jpg) |

Comic Experience 00:00, Notebook 03:46,5, Recall 06:21,5, Your Turn 07:35,8, Replay 08:05,1 (truyện vào 08:14,6), Takeaways 12:01,1, Outro 12:31,3.

QG-6 còn mở. Video này là bản duyệt dựng trên nguồn story v2.31 480p10. Cần render lại master nguồn ở chất lượng đích và xem liên tục 1× qua màn hình, loa điện thoại để chốt lỗi đọc chữ, nhịp và chất lượng nghe.

Recipe dựng lại chạy từ root, thêm `--illustrated` lần lượt vào [render Notebook](../notebook-v232/render_notebook_v232.py), [mix cue](../notebook-v232/add_note_transition_sound.py), [ghép tập](../notebook-v232/assemble_notebook_full_review.py) và [kiểm khớp hình tiếng](../notebook-v232/check_notebook_full_review.py) (lệnh kiểm nhận thêm đường dẫn thư mục pilot).
