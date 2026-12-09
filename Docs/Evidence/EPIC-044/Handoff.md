# EPIC-044 — Bàn giao kỹ thuật Vidkit cho dựng Pilot 01

**Revision dùng được:** `main` từ commit "EPIC-044E: …" trở đi (xem `git log` thư mục `tools/vidkit/vidkit/comic/`). Cả ba ví dụ dưới đây dựng được từ checkout sạch của revision đó.
**Cách dựng lại:** `PYTHONPATH=tools/vidkit python3 tools/vidkit/examples/epic044/make_fixtures.py <thư mục>` rồi `python3 -m vidkit video-build <thư mục>/VP-90x_… --repo .` (từ `tools/vidkit`). Test: `cd tools/vidkit && python3 run_tests.py --module comic fx project`.

## 1. Cue đến chức năng

| Cue Pilot | Chức năng | JSON mẫu | Clip có tiếng (1080p) | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| TR-20, TR-24 (inset ô chợ, điện thoại) | `comic-panel` `kind: "inset"` + `placement: "panel"` (`VK-175`), `enter_scale`, `exit_*` (`VK-176`) | [USAGE.md](../../../tools/vidkit/docs/USAGE.md) mục "Inset theo panel" | [044E_inset.mp4](044E_inset.mp4) | API mới, đã kiểm |
| TR-09, TR-23 (cửa, cột che chỗ cắt) | tấm `comic-motion` có alpha + `keys`, lớp phủ tách đôi tại chỗ cắt | USAGE.md mục "Cửa hoặc cột che chỗ cắt" | [044E_occlusion.mp4](044E_occlusion.mp4) | cấu hình có sẵn; cần matte thật |
| TR-32 (Recall mở đáp án) | `comic-panel` `kind: "diagonal_split"` + `split_keys` (`VK-170`) | USAGE.md mục "Recall mở đáp án" | [044E_recall.mp4](044E_recall.mp4) | cấu hình có sẵn |

## 2. Kết quả cũ và mới

- Inset: trước (canvas) chấm đỏ chủ thể ra khỏi panel, [khung cũ](044A_inset-canvas-crop-repro.png); sau (`panel`) chủ thể ở tâm của cả panel ở mọi trạng thái (khi panel còn trượt ra ngoài mép khung thì phần ngoài mép bị cắt, chấm trông lệch), [khung mới](044B_inset-panel-placement-after.png). Mặc định không đổi: khung `placement: canvas` bằng khung bỏ khóa từng điểm ảnh.
- Che chỗ cắt: [khung 0,6 đến 1,4 s](044C_slab-occlusion-0.6-1.4s.png), khung cắt phủ kín bằng tấm, điểm cắt đúng biên clip (không lệch cue âm).
- Recall: [khung peel](044D_recall-peel.png), đáp án không dịch chữ sau peel.

## 3. Giới hạn và điều cần biết

1. Lớp phủ không được vắt qua chỗ cắt (`TL-06`): tách hai clip nối tại giây cắt; `t` của khóa tính từ đầu cảnh chứa clip.
2. Che chỗ cắt cần matte có alpha đúng trục và cỡ canvas; fixture dùng tấm tổng hợp. Pilot chưa có matte cột hoặc cửa: giữ cut cho TR-09 và TR-23 cho tới khi Owner có artwork.
3. Clip mẫu chạy 10 khung/giây, tông phẳng, giọng là âm thử: kiểm cơ chế, không phải chất lượng hình. Chất lượng nghệ thuật thuộc 044F và Owner.
4. Inset `placement: panel` cắt ảnh theo tỉ lệ panel (cover): artwork đăng ký theo canvas cũ nên giữ `placement: canvas` hoặc chọn `focal` và `zoom`.
5. Lỗi tìm thấy khi dựng từ checkout sạch: làm tròn số thực làm `box offset` âm giữa lúc trượt; đã sửa, có test `test_regression_vk175_cover_crop_never_has_a_negative_box_offset`.
6. Đã rà độc lập (agent mới, ngữ cảnh riêng, cùng mô hình): không có lỗi chặn; hai mục cần sửa đã sửa (panel quá lớn hết bộ nhớ; enter/exit chồng nhau). Peel 6 đến 10 khung ở 24 khung/giây chưa thấy trong clip mẫu (10 khung/giây).
