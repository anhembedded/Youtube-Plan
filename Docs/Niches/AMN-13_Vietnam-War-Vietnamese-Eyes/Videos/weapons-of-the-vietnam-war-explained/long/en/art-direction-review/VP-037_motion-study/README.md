# VP-037 — Bản thử mỹ thuật chuyển động EP-01 long/en

**Trạng thái:** Bản thử trong [trang nghiệm thu](../acceptance.html), chờ Owner duyệt mỹ thuật chuyển động. Storyboard v2.0 và 94 MP3 đã khóa vẫn là nguồn của tập.

## Cách dựng

[Timeline Vidkit](timeline.json) chứa bốn đoạn, 174 giây. Track hình có 20 shot và một track overlay đặt thứ tự chồng. Các tệp trong [sổ tài sản](asset-register.md) lưu được nguồn ảnh, quyền và đường dẫn đầu vào. Tệp trong `plates/` là lớp đồ họa, ảnh đặt trong khung và chữ tĩnh của mỗi bảng. Bản tham chiếu Owner nằm riêng trên trang nghiệm thu.

- **S03:** Vidkit nhóm ảnh in và dùng keyframe dịch chuyển. Nhãn nguồn bám cụm ảnh qua parent/child. Tựa vào riêng để giữ phân cấp.
- **S06:** Hai ảnh dùng RGBA đặt trên bố cục olive, hiện thành hai lớp theo lời. VA-25/26 giữ vùng crop đã khóa.
- **S25–S27:** Thẻ và đường nối xuất hiện tách nhau theo thời gian. Nét liền chỉ phả hệ. Nét đứt chỉ ảnh hưởng MAT-49. Không gán năm cho Type 50.
- **S28:** Chỉ đưa đoạn 67.a lên tấm tài liệu, dùng FX-24 vẽ nét nhấn. Không phóng vùng hình có nhãn điều khiển.
- **S29, S45–S47:** Giữ ảnh nguồn thật. Matte cục bộ dùng `rembg/u2netp` thử trên VA-39 và VA-40 bị mất chi tiết ở rotor hoặc thân máy bay, nên bản trình duyệt dùng ảnh thật trong khung hoặc toàn khung, giữ nguồn trưng bày và mốc ảnh công vụ riêng.
- **S51–S52:** Ba nhóm ảnh hiện lần lượt, rồi cắt về ảnh Coburg tràn khung để đóng hồi đáp.

Các nhóm chuyển động dùng layer compositing, group, parent/child, keyframe và Document Highlight của Vidkit. PNG hồ sơ chứa đồ họa và chữ biên tập, với khung tách riêng để reveal.

Vidkit dựng hình, xếp 34 tệp thoại sẵn có, gắn cue và trộn fallback. FFmpeg đóng gói các đoạn MP4 với phụ đề A, không highlight từng từ. Vòng sửa UI dùng ba [asset ImageGen gốc](AI-UI.md) cho nền giấy, vải và ánh sáng. Hiện vật vẫn lấy từ manifest. Bộ khung và ảnh trước khi sửa UI có thể đối chiếu tại [mục trước và sau](../acceptance.html#ai-ui).

So với bản mốc, bản thử 73 giây giữ điểm đầu và cuối. Ranh giới bên trong S25–S29 theo câu. Trích đoạn S45–S47 dời cú cắt S45/S46 một giây để giữ trọn hai câu T83–84. Không đổi tốc độ hay nội dung MP3.

## Dựng lại

Chạy vidkit video-timeline và video-build --lint-only trên thư mục này trước khi dựng. Lượt render dùng video-build --quality final --workers 1 vì đường keyframe hiện tại không chuyển được hàm easing tới nhiều tiến trình trên Windows. Bản xem được chia từ 0, 47, 120 và 149 giây, với thời lượng tương ứng 47, 73, 29 và 25 giây.

## Motion review

- [Mở tập và vật liệu · 47 giây](../motion/opening.mp4)
- [Hồ sơ và khoảng lặng · 73 giây](../motion/lineage.mp4)
- [Cú đổi quy mô · 29 giây](../motion/scale.mp4)
- [Hồi đáp · 25 giây](../motion/callback.mp4)

Điểm đối chiếu nằm trong [mục Nghiệm thu riêng](../acceptance.html#owner-references) và có đủ bảy mẫu Owner đính kèm.
