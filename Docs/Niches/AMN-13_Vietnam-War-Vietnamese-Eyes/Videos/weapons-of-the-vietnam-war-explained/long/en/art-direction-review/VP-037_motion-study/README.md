# VP-037 — Bản thử mỹ thuật chuyển động EP-01 long/en

**Trạng thái:** Bản thử trong [trang nghiệm thu](../acceptance.html), chờ Owner duyệt mỹ thuật chuyển động. Storyboard v2.0 và 94 MP3 đã khóa vẫn là nguồn của tập.

## Cách dựng

[Timeline Vidkit](timeline.json) chứa bốn đoạn, 174 giây. Track hình có 20 shot và một track overlay đặt thứ tự chồng. Các tệp trong [sổ tài sản](asset-register.md) lưu được nguồn ảnh, quyền và đường dẫn đầu vào. Tệp trong `plates/` là lớp đồ họa, ảnh đặt trong khung và chữ tĩnh của mỗi bảng. Bản tham chiếu Owner nằm riêng trên trang nghiệm thu.

- **S03:** Vidkit nhóm ảnh in và dùng keyframe dịch chuyển. Nhãn nguồn bám cụm ảnh qua parent/child. Tựa vào riêng để giữ phân cấp.
- **S05 & S07:** Chuyển sang nền `editorial-imagegen`, đặt VA-26 và VA-02 trong khung bản in kèm tựa, ngữ cảnh `[F-01]` và credit tích hợp ngay trên trang giấy thay thanh đệm mờ và nhãn nổi.
- **S06:** Tách nền riêng cây M16 hàng thứ ba từ VA-26 bằng `vidkit video-cutout` (`birefnet-general`), loại bỏ dải phông xanh và trụ giá đỡ/thẻ số để đặt ngang trên nền giấy đồng bộ với M14, giữ nhịp hai lớp và credit Joe Loong · CC BY-SA 2.0.
- **S23:** Gỡ lưới tối và guide dọc; trình bày VA-08 và VA-07 (`contain`, không lộ tên K-50M) thành hai bản in hồ sơ trên bàn giấy `archival-imagegen` với nhịp hé lộ tách pha và gạch đồng `FX-24`.
- **S24:** Đặt VA-07 (`contain`, giữ nguyên khung 1066:323) trong bố cục spotlight `exhibition-imagegen` kèm bảng trưng bày tích hợp mốc `[F-05]` và credit Public domain.
- **S25–S27:** Thẻ và đường nối xuất hiện tách nhau theo thời gian. Nét liền chỉ phả hệ. Nét đứt chỉ ảnh hưởng MAT-49. Không gán năm cho Type 50.
- **S28:** Chỉ đưa đoạn 67.a lên tấm tài liệu, dùng FX-24 vẽ nét nhấn. Không phóng vùng hình có nhãn điều khiển.
- **S29, S45–S47:** S45 dựng cặp VA-19 (UH-1D) và VA-49 (AH-1G Cobra) thành bố cục so sánh phân vai với credit đặt gọn trong chân mỗi khung ảnh. S29 và S46–S47 giữ ảnh nguồn thật trong không gian trưng bày/toàn khung vì matte cục bộ `rembg/u2netp` thử trước đó bị mất chi tiết ở rotor/thân máy bay.
- **S51–S52:** Ba nhóm ảnh hiện lần lượt, rồi cắt về ảnh Coburg tràn khung để đóng hồi đáp.

Các nhóm chuyển động dùng layer compositing, group, keyframe, easing (`out_cubic`/`ease_in_out`) và Document Highlight (`FX-24`) sẵn có của Vidkit; không thêm hoặc sửa FX trong `tools/vidkit/`. PNG hồ sơ chứa đồ họa và khung bản in tách lớp để reveal.

FFmpeg đóng gói lại bốn đoạn MP4 với phụ đề A, không highlight từng từ. Cả vòng sửa FX dùng lại ba [asset ImageGen gốc](AI-UI.md) (`editorial-imagegen.png`, `archival-imagegen.png`, `exhibition-imagegen.png`), không thêm asset AI mới. Kết quả trước/sau đối chiếu với mẫu Owner nằm tại [mục Nghiệm thu sửa FX](../acceptance.html#fx-redesign) và [mục UI AI](../acceptance.html#ai-ui).

So với bản mốc, bản thử 73 giây giữ điểm đầu và cuối. Ranh giới bên trong S25–S29 theo câu. Trích đoạn S45–S47 dời cú cắt S45/S46 một giây để giữ trọn hai câu T83–84. Không đổi tốc độ hay nội dung MP3.

## Dựng lại

Chạy vidkit video-timeline và video-build --lint-only trên thư mục này trước khi dựng. Lượt render dùng video-build --quality final --workers 1 vì đường keyframe hiện tại không chuyển được hàm easing tới nhiều tiến trình trên Windows. Bản xem được chia từ 0, 47, 120 và 149 giây, với thời lượng tương ứng 47, 73, 29 và 25 giây.

## Motion review

- [Mở tập và vật liệu · 47 giây](../motion/opening.mp4)
- [Hồ sơ và khoảng lặng · 73 giây](../motion/lineage.mp4)
- [Cú đổi quy mô · 29 giây](../motion/scale.mp4)
- [Hồi đáp · 25 giây](../motion/callback.mp4)

Điểm đối chiếu nằm trong [mục Nghiệm thu riêng](../acceptance.html#owner-references) và có đủ bảy mẫu Owner đính kèm.
