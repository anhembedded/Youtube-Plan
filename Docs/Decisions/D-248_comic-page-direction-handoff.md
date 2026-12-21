# D-248 — Lấy trang truyện làm đơn vị đạo diễn và bàn giao cho Vidkit

**Scope:** Quy trình dùng chung cho những đoạn chọn kể bằng trang comic.
**Date:** 2026-12-21
**Status:** Accepted
**Decided by:** Owner xác nhận một screen là một trang truyện có panel, giao triển khai prompt, chuyển động, mẫu tài liệu và cách xử lý đầu vào thiếu.
**Updates:** [D-247](D-247_shared-2d-animation-direction.md) ở phần đơn vị thiết kế, điểm gọi và bàn giao.

## 1. Context

[AMN-15 Pilot 01](../Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) có trang nhiều panel, yêu cầu tạo hình và bản ráp thử. D-247 nối hướng dẫn chung vào đạo diễn và storyboard. Owner chốt cách áp dụng với những đoạn kể bằng trang comic.

## 2. Options

| Phương án | Đơn vị thiết kế và đầu ra |
| :--- | :--- |
| Theo shot riêng | Đạo diễn từng khung, rồi chọn cách ghép khi dựng. |
| Theo trang truyện | Đặt các panel cùng kể một chuyển biến, thiết kế thứ tự lộ và chỉ rõ hình cần gen cùng chuyển động. |

## 3. Decision

Chọn thiết kế theo trang cho phạm vi đã chọn comic theo trang. Blueprint ghi phạm vi và nguồn mỹ thuật. Tầng 6 dùng quy tắc comic chung và mỹ thuật của kênh hoặc tập để bàn giao trang, prompt và chuyển động sang Vidkit.

## 4. Consequences

Dùng [mẫu trang truyện](../Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) và [mẫu mỹ thuật riêng của tập](../Documentary-System/common/artifact-templates/06_EPISODE_ART_DIRECTION.template.md) khi cần. Theo dõi đầu vào thiếu theo trang bị ảnh hưởng. Trình lựa chọn còn thiếu khi không tìm được nguồn có hiệu lực. Giữ hồ sơ và các cổng duyệt của tập theo quy trình hiện hành.
