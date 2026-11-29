# D-177 — Tách nền hiện vật: cổng ở `assets`, thư viện AI là nhóm tùy chọn, pixel lõi kiểm bằng mã

**Scope:** [EPIC-024](../../Tasks/epics/EPIC-024_vidkit-artifact-ai-matting/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** trợ lý, trong phạm vi epic đã duyệt; the packages and model were approved by the owner in [D-174](D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md) §6 Owner duyệt ngày 2026-11-29: *"Duyệt và push"* ([SRC-520](../README.md#7-source-register)).

## 1. Context
`D-174` mục 6 đã duyệt `rembg[cpu]` (`birefnet-general`) và `pymatting`, nhưng quy trình mới là lệnh rời ngoài `vidkit`. Cần một lệnh lặp lại được mà không làm lõi nặng thêm (`VK-41`, `D-069`) và không sửa hiện vật (`D-113`).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Cổng và bộ cài đặt trong `assets` (mô-đun đã là adapter ảnh, chỉ `project` được nhập) | Không thêm mô-đun, không đổi cạnh phụ thuộc | `assets` rộng hơn | `test_dependencies.py`, đọc 2026-11-29 |
| B. Mô-đun `matting` mới | Tách rõ | Đổi SAD, test kiến trúc cho một tính năng nhỏ | SAD §4 |
| C. Đặt ở `media` | Cạnh các adapter công cụ ngoài | `media` là nơi bọc ffmpeg và Remotion; kéo ảnh tư liệu sang đó | SAD §4 |

## 3. Decision
Chọn A. Tách ba cổng: mặt nạ (`AlphaPredictor`), ước lượng màu viền (`ForegroundEstimator`) và quy trình (`ArtifactMatter`), nên toàn bộ logic ghép, giữ pixel lõi và báo cáo chạy được bằng Pillow và đối tượng giả, không cần model. `rembg`, `onnxruntime`, `pymatting`, `numpy` khai trong `[project.optional-dependencies] matting`; test quét `import` chỉ cho `rembg` và `pymatting` ở đúng một tệp adapter mỗi cái. Đo thật ngày 2026-11-29 trên bốn ảnh `AMN-8`: trong lòng hiện vật model trả 250 đến 254, chỉ 1,2% đến 3,9% khung đạt đúng 255, nên mặt nạ được chốt (`>= 250` thành 255, `<= 5` thành 0) trước khi khử viền; ngưỡng chỉ đo trên bốn ảnh đó. Ngưỡng cảnh báo trong `CutoutSettings` là giá trị khởi đầu, chưa hiệu chỉnh trên tập ảnh lớn.

## 3a. Phạm vi và hoàn tác
Gói mới đã được owner duyệt ở `D-174`; hai danh sách ngoại lệ trong test kiến trúc (`VK-41`: gói được phép, `VK-49`: lớp giá trị) được mở thêm, owner đã đồng ý ([SRC-520](../README.md#7-source-register)). Không tốn tiền, không đăng gì, không dùng tư liệu mới; hoàn tác bằng git.

Rà độc lập 2026-11-29 thêm hai ràng buộc: chỉ nhận ảnh có pixel 8 bit giữ nguyên được khi đổi sang RGB, và không đầu ra nào được ghi lên ảnh đầu vào. Giới hạn của model còn lại: chốt đỡ mảnh và mép răng cưa (`USAGE`).

## 4. Consequences
Thêm `VK-93` vào [SPEC](../../tools/vidkit/docs/SPEC.md). Ảnh cutout vẫn phải được người xem duyệt bằng tờ đối chiếu trước khi đưa vào `scenes.json`.
