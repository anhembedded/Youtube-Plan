# D-184 — Khóa hướng Master Look ưu tiên tham chiếu tư liệu, nhãn T8 cố định và bàn giao mở Phase 2 CED-01

**Scope:** EPIC-032C/D/E/F ([Asset Playbook](../Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-Production-and-Playbook.md), [Scene Contract](../Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md)), [D-181](D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** The owner trong chat ngày `2026-11-29` ([SRC-525](../README.md#7-source-register))
**Answers:** Q-041
**Extends:** [D-181](D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), [D-182](D-182_ced01-production-method-epic-scope.md), [D-183](D-183_ced01-t8-profile-and-frame-rate.md)

## 1. Context

Sau khi xem mẫu kỹ thuật 12 giây đầu tiên (`VP-025_vi` trên `wip/amn13`) và trước khi khóa Phase 1 (`EPIC-032C`, `EPIC-032D`) để bước vào chỉnh sửa `E/F/G`, ba điểm cần Owner chốt theo đúng bước:
1. **Chất lượng thẩm mỹ & căn cứ lịch sử của Master Frame T8:** mẫu kỹ thuật `KF_gate_v001.png` (`1672×941`) còn thiên về phong cách anime nắng vàng, có rặng núi không khớp đồng bằng Nam Bộ và chưa tận dụng tối đa tham chiếu vật thật từ tư liệu lịch sử.
2. **Cách hiển thị nhãn `Minh họa nghệ thuật` (T8):** hộp badge `FX-19` trong `render_6s.png` bị mờ ở đầu/cuối cảnh do fade mặc định và đè hộp xám lên vùng lá tiền cảnh.
3. **Điều kiện bàn giao pipeline theo D-181:** có mở `EPIC-032E/F/G` bằng playbook mới + bộ `vidkit` hiện có (gồm tách cảnh `include` của `EPIC-029F`) sau khi `C/D` được review độc lập hay dừng chờ công cụ riêng.

## 2. Decision

1. **Master Look `CED-01` + Ưu tiên tham chiếu vật thật từ ảnh tư liệu:** Khi sinh bất kỳ asset minh họa nào (`T8`) cho `CED-01`, bám đúng bảng màu/chất liệu biên tập `CED-01` (bỏ chất anime/Ghibli nắng vàng, đúng bối cảnh địa lý lịch sử của cảnh) **và ưu tiên truyền ảnh/khung tham chiếu vật thật từ tư liệu gốc (`VA-nn`)** cho các chi tiết vật thể, kiến trúc, công sự, khí tài, trang phục; đồng thời đảm bảo độ phân giải gốc (`native`) đạt tối thiểu `1920×1080` (+ overscan).
2. **Nhãn disclosure T8 nhỏ gọn cố định không fade:** Hiển thị dòng chú thích nhỏ gọn cố định từ giây `0.0` đến hết cảnh (không hộp xám to đè hình, không fade mất ở đầu hoặc cuối cảnh).
3. **Mở bàn giao Phase 2 (`D-181`):** Phê duyệt dùng playbook của `C/D` và bộ `vidkit` hiện có (kèm tách cảnh `include` `VK-99` vừa hoàn tất) để sau khi `C/D` qua review độc lập sẽ triển khai ngay `EPIC-032E`, làm lại cảnh thử 12s đạt chuẩn tại `EPIC-032F` và review độc lập toàn chuyển động/âm thanh tại `EPIC-032G`. (Giữ nguyên các cổng `HG-2`, `HG-3` và không mở toàn tập ở epic này.)
