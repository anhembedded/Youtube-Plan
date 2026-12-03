# De-risk — EPIC-039C S1: thử các lớp nền thay thế của `vidkit`

| Field | Value |
| :--- | :--- |
| Version | 0.1 (Complete) |
| Status | Đã đo (2026-12-03) trên máy phiên làm việc cloud (Linux, 4 lõi, Python 3.13, Pillow 13.0.0, NumPy 2.5.3, OpenCV 5.1.0, skia-python 144.1, rembg 2.0.88). **Không phải máy Windows của owner**: số tuyệt đối đổi theo máy, thứ tự và tỉ lệ đáng tin hơn giây |
| Inputs | [Task EPIC-039C](../../../../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/EPIC-039C_spike-infrastructure.md), [D-205](../../../../Decisions/D-205_vidkit-scene-cache-syntax-infra.md) |
| Next step | Owner trả lời [Q-054](../../../../README.md#5-open-question-register); nếu duyệt, EPIC-039H đưa OpenCV vào `Affine.warp` |

## Summary
| ID | Câu hỏi | Kết luận | Tác động |
| :--- | :--- | :--- | :--- |
| S1-1 | Chỗ nào trong lúc vẽ chậm nhất | Hàm làm méo ảnh `Affine.warp` (Pillow, 142 đến 148 ms mỗi lần) và làm mờ (Pillow, 51 ms) | Hai chỗ này là đích thay |
| S1-2 | OpenCV thay `Affine.warp` được không | Nhanh gấp 6 đến 10 lần, sai khác trung bình 0,2 đến 0,5 trên thang 255 | Đề xuất làm; ước tính bớt khoảng 26% thời gian vẽ và mã hóa (gồm cả làm mờ bằng OpenCV, chưa duyệt; chỉ `Affine.warp` khoảng 30% thời gian vẽ, xem D-205 §2.4) của VP-025_vi (chưa đo cả lần dựng; chỉ cho lớp trong suốt, xem giới hạn) |
| S1-3 | Skia thay Pillow được không | Không có lợi ở chỗ nóng: làm mờ cả khung chậm hơn OpenCV 9 lần; chữ và gradient không đẹp hơn thấy được | Không đề xuất |
| S1-4 | Mô hình tách nền khác | Ba mô hình nhẹ hơn cho hình gần như giống nhau trên một ảnh minh họa; mô hình đang dùng không chạy được ở đây (hết bộ nhớ) | Không đề xuất đổi |
| S1-5 | Đọc độ to âm thanh bằng numpy | Nhanh gấp khoảng 42 lần nhưng chỉ tiết kiệm 0,23 s mỗi lần đọc | Không đề xuất |

Mã đo nằm cạnh tệp này làm bằng chứng, không thuộc `tools/vidkit/`: `s1_affine.py`, `s1_filters.py`, `s1_text_gradient.py`, `s1_matting.py`, `s1_audio.py`. Mọi số là trung vị của 5 đến 7 lần chạy sau một lần chạy làm nóng.

## S1-1 — Hồ sơ thời gian của VP-025_vi
- **Cách đo.** `video-build --quality final` hai lần trên `VP-025_vi` (1632 khung, 1920×1080): 168,3 s và 162,1 s cả lần; bước "render and encode" 159,8 s và 157,0 s. Mã hóa riêng (giải mã thêm một lần để cô lập) khoảng 52 s; phần vẽ khoảng 105 s chạy chung 4 lõi. `video-bench --profile-only --every-k 4`: vẽ trung bình 182 ms mỗi khung, ước tính một tiến trình 297,7 s.
- **Theo lớp.** `PanTiltReveal` 56% thời gian vẽ (75 ms mỗi lần gọi), `MapPlate` 41% (421 ms mỗi lần gọi), `InfoCard` 2,6%, `SourceTag` 0,1%.
- **Theo hàm.** `cProfile` trên `video-bench --every-k 40` (9,2 s): `ImagingCore.transform` 22 lần, 3,11 s (142 ms mỗi lần, gọi từ `core/impl/affine.py` `warp`), tức 34%; `gaussian_blur` 28 lần, 1,43 s (51 ms mỗi lần), 15%; `convert` 6%; `alpha_composite` 5%.
- **Giới hạn.** Hai lần dựng trên một máy phiên; hồ sơ lấy mẫu 1 trong 4 và 1 trong 40 khung.

## S1-2 — `Affine.warp`: Pillow so với OpenCV
- **Cách đo.** `s1_affine.py` trên ảnh thật `VA-01_ai-bg-v002.png` (2048×1152), ra khung 1920×1080: Pillow `AFFINE` bicubic (mã hiện tại) so với `cv2.warpAffine` bicubic trên ảnh alpha nhân sẵn 8 bit, có thu nhỏ trước bằng `INTER_AREA` khi thu từ 2 lần trở lên (cùng cách `Affine.warp` làm).

| Ca | Pillow (ms) | OpenCV (ms) | Nhanh hơn | Sai khác trung bình | Điểm lệch hơn 3 mức |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Pan và zoom, tỉ lệ 0,99 | 148,3 | 14,3 | 10,4 lần | 0,49 | 0,95% (lệch tối đa 12) |
| Thu 0,5 | 58,6 | 6,3 | 9,3 lần | 0,24 | 1,1% (lệch tối đa 255 ở vài điểm viền alpha) |
| Thu 0,3 | 35,6 | 5,6 | 6,4 lần | 0,24 | 1,2% (lệch tối đa 255 ở vài điểm viền alpha) |

- **Đọc.** Nguồn chậm nhất của bước vẽ nhanh gấp 6 đến 10 lần mà không thêm gói mới: OpenCV đã nằm trong extra `motion` và `CvCubicSampler` đã dùng nó cho cắt ảnh. Hình đổi nhẹ (sai khác trung bình dưới nửa mức trên 255), nên các ảnh vàng (`golden`) của test hồi quy phải ghi lại và video owner đã duyệt đổi vài điểm ảnh: việc đó cần owner ([Q-054](../../../../README.md#5-open-question-register)).
- **Ước tính cả lần dựng (Assumption, chưa đo).** Nếu `transform` (34% hồ sơ) giảm khoảng 90% và `gaussian_blur` (15%) giảm khoảng 60% bằng `cv2.GaussianBlur` (S1-3), phần vẽ giảm khoảng 40% = 105 s xuống khoảng 63 s, tức "render and encode" từ 157 s xuống khoảng 115 s (khoảng 26%). Chỉ đo thật được khi mã đã viết (EPIC-039H, EPIC-039I).
- **Giới hạn.** Một ảnh minh họa mờ đục RGB (cutout có alpha thật chưa đo; "lệch 255" ở viền alpha là một phần của kết quả, nên Q-054 nêu cả điều này); thời gian OpenCV không gồm chuyển Pillow sang numpy, nên "6 đến 10 lần" là cận trên; `Affine.warp` chỉ chạy cho lớp trong suốt (VP-025_vi có 3), lớp mờ đục đã đi qua `CvCubicSampler`; hồ sơ lấy bằng `video-bench` mức `sample` một tiến trình, áp lên lần dựng `final` là giả định; OpenCV đo là 5.1.0, `pyproject.toml` ghi `>=4.9`; ba hệ số tỉ lệ; ảnh nhiễu ngẫu nhiên không dùng (so khác thuật toán lấy mẫu, cho sai khác lớn vô nghĩa). `MapPlate` (41%) dùng `transform` kiểu `PERSPECTIVE` và `BILINEAR` ở tệp khác (`map_glass.py`, `map_view.py`): chưa đo thay bằng `cv2.warpPerspective`, việc của EPIC-039H.

## S1-3 — Bộ lọc, chữ, gradient: Pillow, numpy, OpenCV, Skia
- **Cách đo.** `s1_filters.py`: lớp 300×100 đặt lên khung 1080p (bộ lọc riêng, không gồm chép cả khung của nhóm lớp); `s1_text_gradient.py`: chữ, gradient tối, glow 960×270. Skia dùng một bề mặt giữ nguyên giữa các lần đo (bề mặt tạo lại mỗi lần cho kết quả sai lệch lớn: tải khung lên 0,64 ms, tải xuống 4,5 ms mỗi khung 1080p).

| Phép (ms) | Pillow | numpy | OpenCV | Skia |
| :--- | :--- | :--- | :--- | :--- |
| Chỉnh sáng và tương phản lớp 300×100 | 1,40 | 2,01 | 1,53 | 0,25 |
| Glow (làm mờ 12 px lớp 300×100) | 1,96 | — | 4,81 | 4,74 |
| LUT toàn khung 1080p | 6,44 | 21,07 | 9,90 | — |
| Co ảnh 2000×1200 về 1920×1080 (bicubic) | 68,54 | — | 1,71 | — |
| Làm mờ toàn khung bán kính 8 | 56,91 | — | 22,72 | 203,64 |
| Chữ (960×270) | 2,73 | — | — | 4,58 |
| Gradient tối (960×270) | 0,94 | — | — | 6,92 |

- **Đọc.** Skia nhanh nhất ở phép nhỏ (0,25 ms) nhưng đó là phần không đáng kể; ở chỗ đắt (làm mờ cả khung) Skia CPU chậm gấp 9 lần OpenCV. Pillow vẫn nhanh nhất ở LUT, chữ và gradient. OpenCV thắng rõ ở co ảnh (40 lần) và làm mờ cả khung (2,5 lần), làm mờ nằm trong hồ sơ S1-1; phép co ảnh không có trong hồ sơ đó (chỉ để tham khảo).
- **Hình.** [Cạnh nhau: Pillow trái, Skia phải](images/pillow-left_skia-right.png). Hình dạng chữ giống nhau; hai gradient cùng 33 mức xám trên 270 hàng (không đỡ banding); glow của hai bên dùng hai công thức khác nhau nên chỉ so hình dạng. Khung Skia trong ảnh ngả nâu vì mã đo đọc BGRA như RGB (lỗi của mã đo, không phải của Skia): chỉ so nét chữ.
- **Giới hạn.** Các phép đo bộ lọc là vi đo riêng từng phép; số 53, 73 và 119 ms của nhóm lớp trong [D-200](../../../../Decisions/D-200_vidkit-epic-036-design-recheck.md) §2 là chi phí cả nhóm (gồm chép cả khung) và **không tái tạo được ở đây** nếu không gọi mã nhóm lớp; phần đó của tiêu chí 1 chỉ đạt một phần. Chữ đo một câu, một phông (Source Serif 4 nghiêng).

## S1-4 — Mô hình tách nền
- **Cách đo.** `s1_matting.py` trên 3 ảnh của VP-025_vi (thu về tối đa 1024 px): `u2net`, `isnet-general-use`, `birefnet-general-lite` qua `rembg`; thời gian mỗi ảnh trên CPU.

| Mô hình | Cỡ tải | Giây mỗi ảnh (3 ảnh) | Hình trên VA-03 |
| :--- | :--- | :--- | :--- |
| `u2net` | 176 MB | 0,50; 0,46; 0,34 | Viền sạch, hơi quầng ở mép dưới |
| `isnet-general-use` | 179 MB | 1,12; 1,18; 0,92 | Gần như giống `u2net` |
| `birefnet-general-lite` | 224 MB | 10,39; 9,69; 8,15 | Viền sạch, không quầng |

- **Hình.** [Ba kết quả cạnh nhau trên nền xanh](images/matting_u2net-isnet-birefnetlite_VA-03.png).
- **Đọc.** Trên một ảnh minh họa hiện vật, ba mô hình cho hình giống nhau thấy được; bản lite chậm hơn 20 lần. Mô hình `vidkit` đang dùng (`birefnet-general`, khoảng 973 MB) bị hệ điều hành dừng vì hết bộ nhớ khi chạy trên container này, nên **chưa so được với mô hình hiện dùng**; không có cơ sở để đổi.
- **Giới hạn.** Chỉ ba ảnh, một người chấm bằng mắt; ảnh hiện vật bảo tàng thật (đã có `VP-021`) chưa thử. Giấy phép của từng mô hình chưa kiểm trên trang gốc: TODO → Plan phase (làm trước khi có Q đổi mô hình).

## S1-5 — Đọc độ to âm thanh (`react`)
- **Cách đo.** `s1_audio.py` trên bản trộn `who-controlled-the-village-vi_mix.wav` (khoảng 68 s): thư viện chuẩn `wave` cộng tổng trị tuyệt đối so với `numpy.frombuffer`.
- **Kết quả.** 239,2 ms so với 5,7 ms mỗi lần đọc cả bản trộn (nhanh gấp 42 lần). Cả bước "audio mix" của lần dựng chỉ tốn 3,2 s.
- **Đọc.** Tiết kiệm tối đa khoảng 0,23 s mỗi lần đọc, dưới 0,2% lần dựng: không đáng thêm đường nhập numpy vào `audio`. `soundfile` (đọc mp3) chưa đo: chưa cài, và nhu cầu đọc mp3 chưa có.
