# D-165 — Cấu trúc Tầng 4 thực thi ý đồ đã duyệt, kiểm quan hệ chứng cứ và tính thời lượng từng beat

**Scope:** Quy trình chung Tầng 4 và bàn giao liên quan ở Tầng 3–8
**Date:** 2026-11-27
**Status:** Accepted
**Decided by:** Owner, theo chỉ đạo đính kèm “OWNER DIRECTION — WORKFLOW-04 STORY ARCHITECTURE UPGRADE”

## 1. Bối cảnh

Tầng 3 giao một hướng sáng tạo đã duyệt. Tầng 4 cần làm rõ trình tự, quan hệ và thời lượng mà không áp cùng một cung chuyện cho mọi ngách. Việc truy được từng mệnh đề chưa đủ để suy ra quan hệ giữa hai mệnh đề. Tổng thời lượng vừa cũng chưa đủ để xác nhận từng beat có đủ chỗ cho lời và hình. [D-141](D-141_three-process-8-layer-documentary-system.md) · [D-160](D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md) · [D-164](D-164_layer3-niche-adaptive-documentary-directing.md)

## 2. Phương án

| Phương án | Giá trị | Đánh đổi |
| :--- | :--- | :--- |
| Thêm bảng thời lượng và biểu mẫu kiểm quan hệ | Có chỗ riêng cho từng phép kiểm | Lặp Beat Sheet và sổ bằng chứng, phát sinh nhiều nơi phải đồng bộ |
| Giữ tám cột, thêm ngân sách lời trong cột thời lượng | Cùng một beat chứa khung giây, giới hạn bằng chứng và tài liệu bàn giao | Cần khai báo đúng đơn vị và phân biệt giờ đọc, giờ không đọc |

## 3. Quyết định

Chọn phương án thứ hai. Giữ kiến trúc D-141, tên hồ sơ, tám cột, mã quy tắc và sáu mã QG-4. Tầng 4 có quyền chọn cách triển khai cấu trúc trong hướng đã duyệt. Đổi trọng yếu mở lại HG-1 đúng phạm vi. Số chặng, cao trào, vòng lặp, lần đổi nhạc, điểm đặt khoảng lặng và các mốc thời lượng sáng tạo là tham khảo dùng chung. Ràng buộc ngách hoặc video đã được duyệt vẫn áp dụng và bản dài giữ thời lượng tự nhiên. [D-163](D-163_remove-long-form-duration-cap-natural-runtime.md) · [WORKFLOW_04](../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_04_STORY_ARCHITECTURE.md)

Kiểm cả quan hệ hàm ý, bối cảnh thiết yếu, phản chứng và tư liệu hình ảnh. Phân biệt hình dự kiến với tài sản đã sẵn sàng. Ước tính lời theo ngôn ngữ và tốc độ phù hợp. Áp dụng AA-23 ở Tầng 5 và 7, đối chiếu bản dựng ở Tầng 8. Chỉ QG-4 PASS mở viết kịch bản trong phạm vi được phép. Phê duyệt sáng tạo không xác nhận dữ kiện hoặc bản quyền.

## 4. Hệ quả

Áp dụng cho hồ sơ Tầng 4 mới và cho phần cần sửa khi có quay lui thực tế. Hồ sơ đã duyệt vẫn đọc được với cột thời lượng và trạng thái vòng lặp cũ. Chỉ chỉnh timing hoặc mẫu theo phạm vi ảnh hưởng. Kết quả đối chiếu bốn ca và điểm cần kiểm ở lần sửa tiếp theo nằm trong [TASK-014](../../Tasks/backlog/TASK-014_layer4-story-architecture-upgrade.md).
