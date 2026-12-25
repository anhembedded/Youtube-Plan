# Vidkit Cinematic 2.5D — Đánh giá spec trước khi phát triển

> **Kết luận.** Đủ căn cứ mở EPIC-054. Ưu tiên camera continuity và thoại rõ trước, rồi chứng minh 2.5D bằng layer thật ở ba hero shot. Test150 là mốc duyệt tích hợp. Đầu việc đầu tiên là xác định đúng baseline VP-906, bộ 348T và patch được nhắc trong spec.

## 1. Nguồn và hiện trạng

| ID | Loại | Quan sát | Hệ quả |
| :--- | :--- | :--- | :--- |
| SRC-692 | Yêu cầu và số liệu do người gửi báo | Spec đặt mục tiêu 348T, 70:20. Pilot 14:16 được báo có 36 lần đảo zoom, 47 biên nhảy và khoảng −14,9 LUFS. Spec ghi peak +0,1 dBFS. [Spec gốc](../../../Evidence/SRC-692.txt) | Đo lại trên đúng file/hash, phân biệt sample peak dBFS với true peak dBTP. Các số pilot chưa được tái lập. |
| EPIC-054 PRB-1 | Fact kiểm repo ở `0b39aae2` | README VP-906 ghi 48:46,875, 236 clip voice và ending 60 s. Dữ liệu 348T có production map riêng. [VP-906](../../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-906_vi/README-CINEMATIC-VP906.md) · [Map 348T](../../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/production-map/PRODUCTION-MAP-348T.json) | VP-906 làm chuẩn hình/ending. Map 348T làm nguồn cut ứng viên sau khi đối chiếu ID và timecode. Chưa xác nhận được những đoạn nào có thể so trực tiếp. |
| EPIC-054 PRB-2 | Fact kiểm repo ở `0b39aae2` | `CinematicFullbleedFactory.make` đọc một picture, focal và camera. Driver đã có crop, grade, foreground procedural và zoom cap. Diff của các tệp được nêu không hiện trong các worktree truy cập được. Hồ sơ `DIAGNOSIS-AND-FIX-TEST150.md` chưa tìm thấy trong kho chính. [Factory](../../../../tools/vidkit/vidkit/project/impl/cinematic_factory.py) · [Driver](../../../../tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py) | Audit lại từ đúng máy/worktree hoặc diff trước khi nhận phần xử lý depth, easing hay particle đã được làm thử. |
| EPIC-054 PRB-3 | Fact kiểm repo ở `0b39aae2` | Có `video-cutout` (VK-93), ducking/ambience (VK-121), `video-sound` (VK-110), `--audio-only` (VK-85) và nhóm tùy chọn `motion`, `matting`. USAGE ghi một lần đo cutout khoảng 7,4 GiB working set. [USAGE](../../../../tools/vidkit/docs/USAGE.md) · [SPEC](../../../../tools/vidkit/docs/SPEC.md) · [Phụ thuộc](../../../../tools/vidkit/pyproject.toml) | Mở rộng lệnh và pipeline hiện có. Thử bộ nhớ trên đúng môi trường trước khi mặc định BiRefNet. |
| EPIC-054 PRB-4 | Yêu cầu cần đối chiếu | Test150 lấy 37,1 + 53,6 + 39,0 + 20,4 = 150,1 s. Mẫu epilogue 20,4 s chỉ kiểm được phần ending mà nó chứa. [Spec gốc](../../../Evidence/SRC-692.txt) | Đối chiếu đầy đủ 60 s ending bằng regression riêng hoặc manifest cue có hash, song song với việc nghe đoạn trích. |

## 2. Điều chỉnh đề xuất cho hợp đồng kỹ thuật

| Mảng | Đề xuất để chốt ở EPIC-054B | Bằng chứng cần có |
| :--- | :--- | :--- |
| Camera | Một bộ tính transform dùng chung cho lint và render. Ghi danh tính master ổn định sau khi resolve asset, phân biệt đoạn nối tiếp với inset/cut có động cơ. So vị trí và vận tốc tại đúng thời điểm biên, quy định epsilon cho dấu và độ trôi, log override có lý do. Ngưỡng mỗi trục và zoom 0,001 lấy từ spec. | Test cùng master qua hai chunk có cùng mẫu hình tại biên, test cut hợp lệ và test lỗi tại timestamp. Mục tiêu 0 đảo hướng ngoài chủ đích và 0 nhảy biên trên Test150. |
| Depth | Mở rộng `cinematic-fullbleed` theo opt-in. Chốt alpha straight lưu PNG, lấy mẫu theo alpha-aware pipeline, cùng tọa độ với master và thứ tự vẽ rõ. Tính vùng lộ thực tế từ camera + parallax + bán kính lọc. Overscan xử lý mép khung. Vùng bị chủ thể che cần plate lấp nền đã QC. | Golden tổng hợp cho tóc/biên bán trong suốt, kiểm z-order/particle slot, không lộ mép ở cực trị, so khung legacy cùng toolchain. |
| Cutout | Dùng PNG/mask sửa tay để chứng minh renderer trước. Sau đó nối chức năng tách nền tự động và kiểm lần lượt `blur-fill`, `opencv-inpaint`, `clone-mirror`. Đề xuất ưu tiên một phương án inpaint có thể chạy với cấu hình hiện có và đường nhập plate đã sửa tay cho lát cắt đầu. Giữ đủ ba chế độ trong phạm vi spec hoặc xin duyệt đổi thứ tự bàn giao. Để adapter từ xa ở P1 tùy chọn. | Layer report ghi model thực, mask settings, phương pháp fill, SHA-256 và cảnh báo. Kiểm tóc/voan/ngón tay, cùng frame subject lệch cực đại để bắt bóng ma. |
| Ánh sáng | So sau encode ở 480p CRF28 và 720p CRF23 với cùng source/frame. Đo ảnh A/B bật tắt hiệu ứng trong vùng đã đánh dấu, xem thêm ở 1×. Biên độ sáng có kiểm soát theo cảnh, giữ da và các vùng chữ. | Sheet hook/mưa/cưới, kèm khác biệt pixel trong vùng đèn và ảnh vùng bảo vệ. |
| Dialogue-first | Tận dụng mixer/duck hiện có. Chốt stem là pre hay post duck, vị trí limiter, cửa sổ có thoại, chế độ mono và dung sai tích hợp. Dùng khoảng cách thoại/nền làm tín hiệu QC, rồi nghe phụ âm và đuôi câu trên điện thoại. Đo dBTP trên file mux cuối, chừa headroom codec nếu cần. | Khoảng −14 LUFS, ≤ −1 dBTP, LRA, số đo cùng cửa sổ thoại cho từng bus, báo cáo pumping và stem canh sample. Remux giữ hash luồng video. |
| Hiệu năng | Dùng cache theo hash asset + model/settings + thông số render có ảnh hưởng. Thử invalidation theo từng shot và stem. Dùng EPIC-052 làm nguồn cho worker và sampler, đo trên đúng máy thay vì suy từ fps cũ. | Cold/warm 480p10, 720p15, 1080p24. Mốc khoảng 10 phút 720p15 là mục tiêu thử, cập nhật bằng đo thật và nêu bottleneck. [EPIC-052](../../../../Tasks/epics/EPIC-052_vidkit-host-utilisation/README.md) |

## 3. Ranh giới và nghiệm thu

- **EPIC-054 AC1.** Khóa manifest phiên bản, hash và mốc 4 đoạn. Đặc tả làm tròn ở biên theo frame audio/video dùng chung. 150,1 giây tương ứng 2251,5 frame ở 15 fps nên bản test phải công bố frame count thực tế và sai số lượng tử hóa.
- **EPIC-054 AC2.** Đạt kiểm camera và hồi quy VP-905/906. Các key và validator mới bật có chủ đích. Cut tiếp nối cùng tranh không tạo pop. Lệnh remux hiện có tiếp tục bảo vệ đồng bộ phụ đề.
- **EPIC-054 AC3.** Ba hero shot có depth nhìn thấy mà giữ được mặt/tay/vật chứng, hạt nhận ra sau nén và grade được đối chiếu với VP-906. Nếu shot phải về một plate, ghi cả lý do và tiêu chí 2.5D của shot còn mở.
- **EPIC-054 AC4.** Thoại nghe rõ trên điện thoại và mono, có bằng chứng mức thoại/nền, peak và ending. Dùng các asset đã có quyền dùng. Giữ timelapse, BGM-39 và SFX của ending theo baseline đã khóa. Stem cho phép mux lại khi owner cung cấp bản thay.
- **EPIC-054 AC5.** Có test suite, tài liệu, bundle Test150 và benchmark; rà độc lập trước khi trình owner duyệt. Không render phim đầy đủ, chuyển Drive hoặc merge/push implementation trong gate Test150. Kịch bản, take 348T và storyboard là đầu vào khóa của lát cắt.

Đề xuất A trước, B sau. Các task implementation đang Blocked chờ hợp đồng và fixture. Các số liệu pilot, RAM/CPU của VM, tính tái lập patch và việc có đủ source cho regression là mục cần xác minh trong A; nếu nguồn thiếu, vẫn có thể thiết kế và thử fixture synthetic, còn gate trên video thật giữ mở.

[EPIC-054 và các task](../../../../Tasks/epics/EPIC-054_vidkit-cinematic-25d/README.md)


## 4. Điều chỉnh phạm vi thử theo chỉ đạo owner

Owner xác nhận mục tiêu là nâng cấp Vidkit và có thể dùng cảnh tượng trưng để thử. Bộ thử dùng ảnh master tự tạo, nền và chủ thể RGBA có hình học dễ đo, cùng âm thanh thử được phép sử dụng. Thử nối hai đoạn dùng chung master, cắt sang master khác, chồng layer, thay âm thanh và tái dựng timeline cũ. Mỗi phép thử ghi lệnh, đầu vào, hash và kết quả thực tế.

Các lựa chọn thiết kế cần chốt trước khi code gồm danh tính master, tọa độ layer, phép biến đổi dùng chung cho camera và validator, định nghĩa bus cùng điểm đo, thứ tự composite và điều kiện invalidation cache. Kiểm chứng bằng fixture có thể chạy trong repo. Dữ liệu VP-906, patch và Test150 là nguồn tham khảo để đánh giá bổ sung khi truy cập được.
