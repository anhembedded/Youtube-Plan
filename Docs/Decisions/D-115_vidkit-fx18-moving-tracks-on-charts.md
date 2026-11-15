# D-115 — vidkit: hiệu ứng FX-18 chạy đường đi tàu và ngư lôi trên sa bàn; video nào có sa bàn thì làm động

**Scope:** `tools/vidkit/` (mô-đun `fx`, `project`); mọi video của mọi ngách có sa bàn (bản đồ hay sơ đồ đường đi); [SPEC](../../tools/vidkit/docs/SPEC.md) VK-66
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"tui chê design quá giống AI, chứ k chê đồ họa AI làm. nên có thể bạn demo cho tui cái animation sa bàn đi, nếu ok thì các video sau này,, nếu có san bàn thì gen animation trên đó"*; sau khi xem bản demo: *"Tốt, lam to hơn 25 % đi. xóa bug nét đứt luôn nhé,"* và *"đưa vào kit đi, đảm bảo các [hướng dẫn làm việc] hay rule thấy được nhé."* (SRC-417)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo hay chưa kiểm |

## 1. Context
Video Vịnh Bắc Bộ 1964 (AMN-13) có sơ đồ đường đi ngày 2/8 do Hải quân Mỹ vẽ (`VA-20`). Owner chê đồ họa tự thiết kế trông giống máy làm, không chê chuyện máy làm hình. Bản demo giữ nguyên sơ đồ gốc và chỉ cho tàu và ngư lôi chạy trên đó; owner duyệt, xin phóng to 25% và bỏ lỗi hai đường song song (đường chạy lệch khỏi nét đứt in sẵn).

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| A. Giữ script rời ở thư mục tạm của phiên làm việc | Không đụng kit | Mất khi đổi máy; video sau phải viết lại |
| **B. Hiệu ứng FX-18 trong kit (chọn)** | Mô tả bằng dữ liệu trong `scenes.json`, dùng lại, có kiểm thử và ảnh vàng | Thêm mã, tài liệu và kiểm thử |
| C. Vẽ lại sa bàn bằng đồ họa tự thiết kế | Làm động dễ | Đúng kiểu đồ họa owner chê |

## 3. Decision
🟢 Chọn B, trong giới hạn Pillow và ffmpeg (không thêm gói nào).
1. **Hiệu ứng** `TrackAnimation` (FX-18) ở `fx`, vẽ lên ảnh (nhìn qua camera dùng chung của FX-02) các đường đi động: `trail` (tàu: đường dài dần sau một chấm, giữ lại) và `shot` (ngư lôi, đạn: đoạn sáng ngắn chạy dọc đường rồi mờ). Mỗi đường có `points` (điểm ảnh của ảnh), `start`, `until` (giây hay mốc `say`), màu, độ dày, chấm đầu.
2. **Dò nét in** `RidgeSnapper` (cổng `TrackSnapper`): khóa `snap` đặt các điểm đo bằng mắt lên đúng nét đứt in sẵn của ảnh, bằng cách dò sống tối trong tầm cho phép. Đây là cách xóa lỗi hai đường song song; không thêm số liệu nào vào sơ đồ.
3. **Quy ước làm video:** khi một video có sa bàn (sơ đồ đường đi, bản đồ có chuyển động của tàu, máy bay, ngư lôi), dùng tư liệu gốc đã có phép (sơ đồ miền công cộng) và làm động bằng FX-18 thay vì vẽ lại hay thiết kế thêm đồ họa. Phần động là minh họa dựng lại trên sơ đồ, ghi rõ trên hình; vị trí lấy từ sơ đồ, thời gian chạy là chọn cho dễ xem trừ khi nguồn cho số giờ phút.
4. **Camera** cho cảnh sa bàn khai báo bằng khóa camera của FX-02 (phóng to, trượt theo diễn biến); FX-18 không tự điều camera.

## 4. Consequences
- Mã mới: `fx/models/track.py`, `fx/contracts/track_snapper.py`, `fx/impl/ridge_snapper.py`, `fx/impl/track_animation.py`, `fx/impl/polyline.py`, `TrackFactory` ở `project`; kiểu giá trị `Track` vào danh sách ngoại lệ của kiểm thử kiến trúc (theo lời owner trong chat).
- Kiểm thử: module `fx` và `project`, ảnh vàng `FX-18.png`; tài liệu: SPEC VK-66, danh mục FX, thiết kế `fx` và `project`, USAGE, Vocabulary; hướng dẫn vận hành vidkit và làm video nhắc FX-18.
- 🟡 Chưa dựng một video thật bằng FX-18 trong `scenes.json` (bản demo dựng bằng script tạm); chưa qua rà soát độc lập của mã (quy tắc mã mục 7); độ chính xác của `snap` mới thử trên sơ đồ `VA-20` và ảnh vẽ thử.
- Ảnh hưởng (mã): D-067, D-078, D-101, D-108, VK-66.
