# Pilot 01 v2.35 · Artwork mở đầu và biểu cảm outro

## Mở đầu

Owner yêu cầu tạo lại hình từ 00:07 đến 00:23 theo canon. Thay nguyên các shot bị chạm từ 00:06,10 đến 00:25,97 để giữ nét vẽ xuyên suốt từ bước ra khỏi phòng tắm qua chọn đồ, phụ kiện và nhịp cười sau khi xịt nước hoa. Giữ nhịp thoại và Foley, cho các ô dùng vị trí theo panel và điểm nhìn riêng để thấy son, dây túi, kính, má sao và nét mặt. Comic và Replay dùng lại hình mới, riêng lượt đầu bật bubble theo cue cũ. [Khung mở đầu](opening-frames.jpg) · [Cặp Comic/Replay sau chỉnh](opening-two-pass.jpg).

## Outro

Tám pose Gemma theo mặt và tỷ lệ trưởng thành trong bộ tham chiếu Owner. Tách nền café và hai nhân vật. Gemma nhớ ra, bật lên, nói về Notebook, nghe Cap, đáp với vẻ tự hào, chốt câu đùa, vẫy và hạ tay mỉm cười. Mắt được đăng ký cùng neo để giảm nhảy khuôn mặt. Giữ nguyên take Jessica và Mark, cue lời và bìa. End Screen rút từ 12 s xuống 7 s, nhạc fade ở 1,05 s cuối. [Pose trên nền](gemma-poses.jpg) · [Khung outro](outro-frames.jpg).

## Kiểm bản xuất

MP4 1080p30 có 23.265 frame và bảy chapter, dài 12:55,5. SHA-256 `b4fc241df52f`. Sửa ba frame giấy trống tại 10,800, 17,367 và 19,267 s. Đã quét đủ 596 frame đoạn thay hình và 1.551 mẫu ở 2 fps trong toàn tập. Đối chiếu tám cửa sổ tiếng với v2.34, tương quan thấp nhất 0,99937. File MP4 nằm trong thư mục video của Owner tại `Videos/AMN-15/Pilot01-v235/delivery/`.

## Nguồn

Đã dùng BP-14, face/lineup/gesture do Owner chọn, dossier, thước tỷ lệ, hồ sơ nhân vật đầy đủ và master cảnh. Giữ hồng, tím, vàng ấm, chất mực và da matte của tập. [Manifest 13 ảnh mở đầu và 8 sprite](artwork.json).

## Dựng lại

Dùng [recipe](rebuild_v235.py) để xuất binding từ lệnh `opening` và `outro`, rồi dựng [VP-042](../../long/en/produce/VP-042_opening-style-revision/project.json) và [VP-043](../../long/en/produce/VP-043_signature-outro-expression-revision/project.json) ở final. Làm outro với một worker do lớp chuyển cảnh dùng closure trên Windows. Chạy tiếp `splice` và `qc` với `--baseline` trỏ bản v2.34 và `--output` trỏ thư mục đặt bản 1080p. [Bản đo](v235-measurements.json).

QG-6 chờ duyệt hình và tiếng ở tốc độ thật trên điện thoại.
