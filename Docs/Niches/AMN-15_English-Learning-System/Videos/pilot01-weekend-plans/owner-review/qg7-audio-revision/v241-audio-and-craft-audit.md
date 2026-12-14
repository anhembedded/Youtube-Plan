# Kiểm âm và bảng shot · Pilot 01 v2.41

Khóa bản MP4 theo [SHA v2.41](v241-review-evidence.json). AAC cùng hash v2.39/v2.40. Bản này dài 13:03,5, gồm 23.505 frame và bảy chương.

## Đối chiếu cue còn nghi vấn

| Cue | Lời trong hồ sơ | Kết quả trên take và MP4 | Kết luận |
| :--- | :--- | :--- | :--- |
| FP-S04-01, khoảng 00:48,6 và 09:03,2 | Well… there goes my Friday night. | ASR nhận hai “Well” ở cả take gốc lẫn hai đoạn xuất. Token đầu tin cậy thấp hơn token hai. Waveform trong hai lượt khớp take r = 0,96250 / 0,96326. | Có khả năng take lặp từ từ lúc thu. Cần nghe xác nhận trước khi đổi thẻ thoại hoặc take. |
| FP21, khoảng 02:01,1 và 10:15,7 | Wait. I can fit that in. | ASR trên take nhận “fit”, trên hai đoạn mix nhận “set”. Waveform khớp cùng take r = 0,95278 / 0,95681. | Cùng take ở cả hai lượt. Chưa đủ căn cứ để kết luận Gemma nói “set” hoặc thay thoại. |

[Word timing của sáu lần nhận dạng](v241-cue-rescan.json) và [SHA/AAC cùng các cửa sổ kiểm](v240-review-evidence.json). Đã trích WAV cục bộ của hai cue và sáu mối nối S04/gallery. Công cụ chạy phiên này không truyền được âm thanh vào phiên xử lý. Các kết luận dùng đối chiếu waveform và ASR, chưa có kiểm bằng tai. Giữ nguyên MP4. Lời dẫn Replay khớp ở lần rà cửa sổ riêng. Note 01/02 đã sửa từ v2.40. Khoảng tự đáp khoảng 7,36 s theo ASR và Summary còn ít nhất 22,64 s sau ORI-06. Cần khóa đủ AA-22/23 theo từng beat và câu, kể cả các cue ngoài nhóm mẫu.

Mục đối chiếu OUT-05-C của bản hiện hành khoảng 12:54,51 sau 8 s chèn vào Takeaways. Mốc 12:46,51 ghi trong bảng cũ là bản v2.37.

## Chuỗi nguồn âm thanh thừa kế

| Cửa sổ / lớp | Nguồn và biến đổi | Chứng cứ |
| :--- | :--- | :--- |
| 00:00–00:06,1 và 08:14,6–08:20,7 | Hook v2.20, lớp liệt kê trong project VP-041 | Mix nhúng hook khớp 12/12 cửa sổ mỗi lượt, trung vị r = 0,9974 và 0,9922. |
| 00:06,1–01:20,8 và 01:22,8–02:14,1, cùng Replay | VA-837 theo edit map v2.26, nguồn tạo hình/timeline VP-040 và VP-032. Các cửa sổ S04 và take Cap đổi tại v2.37/v2.39. | So nửa giây với VA-837 chỉ 52/137 và 40/102 cửa sổ Comic đạt r ≥ 0,95; trung vị khoảng 0,926 và 0,944. Cần truy từng lớp ở 00:19,1, 00:20,1 và 00:52,6, kể cả đoạn Replay tương ứng. |
| Vào café 01:20,8–01:22,8 và vào chợ 02:47,2–02:50,2, cùng Replay | VA-318 + VA-320 theo recipe v2.27 | Hai lượt đều khớp VA-318 r khoảng 0,961 và VA-320 r khoảng 0,993. [Source trim và offset](v241-mix-lineage.json). |
| Kitchen to Sofa và phố → gallery | Mix tái xuất VP-032 dùng BGM-01, T25 Jessica; gallery BGM-01 + VA-321. | Scan toàn tập không còn cụm VA-763 theo ngưỡng đã ghi. Hai match ENV06-B ngoài cửa sổ thay khớp VP-032 sạch và BGM-01 chung. [Scan](v240-audio-scan.json). |
| Sau gallery, Recall, Your Turn, cuối Takeaways, outro | VA-837 qua các bản. v2.31 thêm opening-star-tap và VA-126. v2.37 thay 5 vị trí Cap. v2.39 thêm ORI-06 Jessica. | Khớp VA-837 phần lớn cửa sổ: sau gallery Comic 58/60 và 110/112, Replay 59/60 và 111/112; Recall 67/69, Your Turn 57/58, cuối Takeaways 9/9, outro 45/48. Ba điểm outro còn lại nằm ở đoạn Cap đã thay. |
| Notebook 03:46,5–06:21,5 | Ghép v2.33, ORI-01, năm quote, các take VA-846, shared:SFX-28 | So v2.35 với v2.41, cả 186 cửa sổ có âm ở Notebook đạt r ≥ 0,98. Recall 69/69 và Your Turn 58/58 ở phép so này. |

Nguồn recipe: [v2.26 edit map](../comic-story-replay/pilot01-v226-edit-map.json), [v2.27](../comic-story-replay/rebuild_v227.py), [v2.33](../notebook-v232/assemble_notebook_full_review.py), [v2.34](../native-v234/render_native.py), [v2.35](../art-style-v235/rebuild_v235.py) và [v2.39](rebuild_v239.py). Quyền VA-763 là câu hỏi của bản lịch sử. Bản v2.41 còn thiếu xác nhận từng lớp ở các vùng mix cũ nêu trên; tương quan không cấp quyền sử dụng.

## Chạy craft_signals trên bảng 10 trường

[06 · 162 hàng](../../long/06_VISUAL_STORYBOARD.md#bảng-shot-rà-dựng-v241), [dữ liệu theo frame](v241-shot-table.json). Bảng bao phủ đủ 23.505 frame, dùng mốc cụm hình của MP4 cho story và cue VP-032 cho pha học. Reveal nội bộ cùng plate có thể nằm chung một hàng. Tool đọc 162 hàng và báo 4/12 tín hiệu cần giải thích.

| Tín hiệu | Kết quả | Phúc kiểm |
| :--- | :--- | :--- |
| CR-01 | Cụm cỡ trung và ba khung rộng liền ở chợ | JUSTIFIED. Cỡ trung nối diễn xuất gương, cổ tay, sofa và đối thoại bàn. Khung rộng mở hướng di chuyển và cho khán giả đọc không gian chợ. |
| CR-03 | Parser gom panel và giấy trượt thành pan | JUSTIFIED. So các khung thực tế cho thấy chức năng reveal, mở ví dụ và đổi panel khác nhau; tên lớp chưa chứng minh lặp pan cùng hướng. |
| CR-04 | S155 khoảng 31 s và S162 7 s giữ khung | JUSTIFIED về nhịp đọc và thao tác. End Screen 7 s vẫn lệch yêu cầu 10–15 s trong AA-24, cần quyết định ở hồ sơ nghiệm thu. |
| CR-12 | Lặp ghi chú màu trong địa điểm hoặc hoạt động | JUSTIFIED. Màu được giữ trong từng không gian. Mưa xanh, café hổ phách, chợ sáng và giấy kem phân tầng rõ khi đổi khối. |

Lượt kiểm cơ học của ERR-L06 đã chạy và có đối chiếu thủ công. Một bảng theo layer đầy đủ của mọi FX không nằm trong phép đo này.
