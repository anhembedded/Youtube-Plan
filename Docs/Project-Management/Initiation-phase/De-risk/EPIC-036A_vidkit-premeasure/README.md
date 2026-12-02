# De-risk — EPIC-036A ba phép đo trước cho 13 khả năng của `vidkit`

| Field | Value |
| :--- | :--- |
| Version | 0.1 (Complete) |
| Status | Ba phép đo đã chạy (2026-12-02), trên máy phiên làm việc (Linux, 4 lõi, Python 3.13, NumPy 2.5.3, OpenCV 5.1.0, Pillow 13.0.0) |
| Inputs | [Task EPIC-036A](../../../../../Tasks/epics/EPIC-036_vidkit-compositing-and-motion/completed/EPIC-036A_design-thirteen-capabilities.md) |
| Next step | [D-199](../../../../Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) dùng ba kết quả này làm đích chi phí và độ chính xác |

**Revision history**

| Version | Date | Description |
| :--- | :--- | :--- |
| 0.1 | 2026-12-02 | M1 banding, M2 bám chuyển động, M3 chi phí dựng |

Mã đo (ba tệp `m1_banding.py`, `m2_tracking.py`, `m3_cost.py`) nằm cạnh tệp này làm bằng chứng, không thuộc `tools/vidkit/`. Mọi số dưới đây là **số đo trên máy này, mã thử**, không phải đo trên máy Windows của owner; số tuyệt đối đổi theo máy, tỉ lệ thì ít đổi hơn.

## Summary
| ID | Question (short) | Verdict | Effect |
| :--- | :--- | :--- | :--- |
| M1 | Ghép 16 bit có giảm banding ở cảnh tối không | Giảm sai số cộng dồn nhưng không thêm mức xám; ghép tuyến tính tốn khoảng 81 ms mỗi lớp (+70% khung 116 ms) | Không bật mặc định; thu hẹp EPIC-036L (xem [D-199](../../../../Decisions/D-199_vidkit-thirteen-compositing-and-motion-capabilities.md) §3.10, câu hỏi Q-048) |
| M2 | OpenCV bám được vùng trên ảnh tư liệu chính xác đến đâu | Lucas-Kanade kim tự tháp đạt sai số trung bình 1,18 px; so khớp mẫu có cập nhật trôi 10,9 px | Chọn Lucas-Kanade làm cài đặt đầu (so với biến thể so khớp mẫu ngây thơ); bám là lệnh tiền xử lý, dựng không cần OpenCV |
| M3 | Chi phí dựng thêm của particle, mesh warp, DOF, ghép tuyến tính | Particle và mesh warp rẻ; DOF năm lớp đầy độ phân giải và ghép tuyến tính quá đắt | Đích chi phí và cách giảm ghi ở D-199 |

## M1 — Banding và ghép 16 bit
- **Cách đo.** 12 khung lấy đều từ `VP-021_en` (bản dựng `.mkv`, 1920×1080, 2026-12-02); giữ 9 khung có độ sáng trung bình dưới 90 (cảnh tối). Chuỗi thử bốn phép (làm tối, vignette, phủ màu 60%, nâng sáng 1,8 lần) chạy hai cách: làm tròn về 8 bit sau mỗi phép (như ghép 8 bit hiện tại) và giữ số thực đến phép cuối. Đếm số mức xám dùng trong vùng tối (dưới 64) và tỉ lệ điểm tối nằm ở bậc chênh một mức.
- **Kết quả.** Số mức xám trong vùng tối **xấp xỉ bằng nhau** (54 đến 56 mức, lệch tối đa 1 mức) ở cả hai cách, trên 9 khung. Sai số trung bình do làm tròn cộng dồn của chuỗi 8 bit so với chuỗi số thực: **0,52 đến 0,59 mức** (trên thang 255). Tỉ lệ bậc một mức không giảm khi dùng số thực (0,04 đến 0,32).
- **Đọc.** Nguồn đã là ảnh 8 bit: số thực không tạo thêm mức mà nguồn không có. Chỗ ghép 16 bit có thể giúp là chuyển màu **do chính `vidkit` tạo ra** (vignette, ánh sáng, chuyển màu nền) và làm tròn sai số cộng dồn dưới một mức. Đó là điều chỉnh bằng dithering ở lần làm tròn cuối, không cần ghép tuyến tính cả khung.
- **Giới hạn.** Chuỗi thử là bốn phép giả lập, không phải đường dựng thật của `vidkit`; chín khung của một video; đo bằng số, chưa có người xem so sánh; không có đo trên gradient do `vidkit` sinh. Bản mã hóa cuối là `yuv420p` 8 bit nên mọi cách đều bị lượng tử một lần nữa.

## M2 — Bám chuyển động bằng OpenCV
- **Cách đo.** Không có người đánh dấu tay trong phiên này, nên vị trí đúng được **tạo**: lấy 12 khung `VP-021_en`, dịch/phóng/xoay theo một đường biết trước 60 khung (lệch tối đa 120 px, phóng 1,0 đến 1,25 lần, xoay 6 độ), làm mờ 1,2 px và thêm nhiễu Gaussian (độ lệch chuẩn 3), rồi bám tâm khung và so với vị trí đúng. Hai phương pháp: Lucas-Kanade kim tự tháp (25 điểm quanh tâm, khớp phép biến đổi đồng dạng) và so khớp mẫu có cập nhật mẫu mỗi khung.
- **Kết quả (1920×1080).**

| Phương pháp | Sai số trung bình | Sai số tệ nhất | Sai số ở khung cuối (trung vị) | Khung > 10 px ở cuối | ms/khung |
| :--- | :-: | :-: | :-: | :-: | :-: |
| Lucas-Kanade kim tự tháp | 1,18 px | 19,3 px | 0,53 px | 1/12 | 3,7 |
| So khớp mẫu có cập nhật | 10,88 px | 97 px | 19,06 px | 10/12 | 1,0 |

- **Đọc.** 1,18 px trên khung 1920 px là 0,06% chiều rộng, đạt đích "dưới 2% chiều rộng" của README epic nếu đường thật giống đường thử. Một trong 12 ảnh mất dấu (tệ nhất 19,3 px, ảnh ít chi tiết), nên bám phải có kiểm tra tin cậy (sai số tiến-lùi) và cờ cảnh báo, không im lặng.
- **Giới hạn.** Chuyển động tổng hợp trên ảnh tĩnh không phải clip có vật chuyển động, bị che khuất hay đổi sáng; chưa có đánh dấu tay; một đường chuyển động; 12 ảnh của một video.

## M3 — Chi phí dựng thêm (ms/khung, trung bình 20 lần, một tiến trình)

| Phép đo | 854×480 | 1920×1080 | So với một khung dựng thật |
| :--- | :-: | :-: | :--- |
| 100 hạt (sprite 24 px, `alpha_composite`) | 1,3 | 2,4 | khoảng 2% của 116 ms (mốc `VP-022_en` ở D-197 §1.1) |
| 500 hạt | 5,3 | 6,4 | khoảng 5,5% |
| Mesh warp (`cv2.remap`, lưới dày) | 1,5 | 11,0 | khoảng 9,5% |
| DOF năm lớp độ sâu, Gaussian đầy độ phân giải | 55,7 | 265,1 | khoảng +228% (quá đắt) |
| Ghép tuyến tính float cho một lớp | 15,7 | 81,2 | ghép 8 bit của OpenCV 0,7 ms, của Pillow `vidkit` 5,07 ms (D-197 §1.1); tỉ lệ phụ thuộc mốc chọn |

- **Mốc khung thật.** Lần chạy `preview` 854×480 của `VP-021_en`: 5.336 khung, `render and encode` 87,8 s với 3 tiến trình, tức khoảng 16,5 ms mỗi khung theo đồng hồ tường (`run-times.jsonl`). Mốc 1080p dùng 116 ms/khung của D-197 §1.1, là số của máy owner, không cùng máy với bảng trên: tỉ lệ chỉ để so cỡ; mọi phần trăm so với 116 ms là chỉ báo (indicative), vì trộn hai máy.
- **Giới hạn.** Ảnh nền là một khung thật nhưng các phép là phiên bản tối thiểu, chưa phải cài đặt vidkit; DOF thử là cách ngây thơ (không giảm độ phân giải, không lưu lớp tĩnh). Đây là cơ sở đặt đích, không phải kết quả cuối: mỗi task cài đặt đo lại trên mã thật.

## Việc đo bổ sung bắt buộc ở task cài đặt
- **M1b (task L):** đo banding trên chuyển màu `vidkit` tự sinh (vignette, glow) qua `PillowCanvas`, 8 bit so với số thực có dithering. Ghi vào Notes của L trước khi viết mã.
- **M2b (task J):** đo bám trên một clip thật có vật chuyển động đã biết vị trí (dán một vật có chuyển động biết trước lên clip thật), không chỉ chuyển động tổng hợp trên ảnh tĩnh.
- **M1b — kết quả (EPIC-036L, 2026-12-02):** vignette trên nền tối phẳng (xám 30, 60, 120), khung 1080x1920, đo bậc dài nhất (đoạn một mức xám giữa chuỗi từ bốn bậc liên tiếp, bỏ bậc đầu và cuối) trên năm hàng. Vignette 8 bit và vignette tính bằng số thực làm tròn thường cho cùng số mức xám và bậc cùng cỡ (55 đến 89 px ở nền 60); `dither` 0,5 đưa bậc xuống 17 đến 23 px và `dither` 1 xuống 6 đến 16 px. Kết luận: giảm banding đến từ dithering, không đến từ độ chính xác số thực (khớp kết luận M1: không thêm mức xám khi đầu ra 8 bit). Giới hạn: đo bằng một thước số (độ dài bậc), chưa có đối chiếu bằng mắt; chỉ vignette trên nền phẳng, chưa glow hay ảnh có hạt. Phép đo lần đầu của tôi trong ngày dùng công thức mặt nạ sai (tối hơn vignette thật) và cho ra kết quả "số thực tốt hơn"; đã bỏ sau khi so với mặt nạ 8 bit thật.
- **M2b — kết quả (EPIC-036J, 2026-12-02):** sáu clip thật `VA-17a` đến `VA-17f` (tư liệu NARA, 960x704, 30 khung/giây, 60 khung đầu), dán lên mỗi khung một mảng nhiễu 120x120 px đi theo đường biết trước (vật dán, không phải vật thật của clip), mã hóa lại x264 crf 18, rồi bám bằng `LucasKanadeTracker` (cửa sổ 15 px, 5 tầng, kiểm tiến-lùi 0,7 px, loại góc lệch khỏi trung vị). Tốc độ chậm (khoảng 4 px/khung, 0,4% chiều rộng mỗi khung): sai số trung bình 0,0 px ở bốn clip, 1,61 px (0,17% chiều rộng) ở `VA-17d`; hai clip (`VA-17a`, `VA-17e`) có cảnh cắt ở khung 9 và 14 nên đường đi dừng và ghi mất dấu, không đoán. Tốc độ nhanh (khoảng 12 px/khung): bốn clip dưới 0,01%, `VA-17d` 6,76 px (0,70%, vượt đích 0,5%). Chi phí 5 đến 9 ms/khung ở 960x704, chạy một lần. Giới hạn đo được: hộp 40 px đi nhanh (trên 5 px/khung) bị mất (sai số 14% chiều rộng ở `VA-17b`), nên dùng hộp từ 100 px; trước khi thêm kiểm tiến-lùi và lọc góc, sai số trung bình ở `VA-17d` là 20 px (2%). Mẫu nhỏ, một loại vật dán, không phải chuyển động thật của một người hay xe: chưa chứng minh cho vật thật.
- Mã đo cần ảnh khung từ bản dựng `VP-021_en`; lấy bằng `ffmpeg -ss <giây> -i <bản dựng>.mkv -frames:v 1 f<giây>.png` ở các giây 20, 60, 100, 140, 180, 220, 260, 300, 340, 380, 420, 460.
- **Tái lập:** các tệp bản dựng `VP-021_en` lấy ở thời điểm 2026-12-02 (bản dựng `who-controlled-the-village.mkv` trong `build/`, không có mã băm ghim); nhiễu của M2 dùng hạt giống 7, của M3 hạt giống 1.
