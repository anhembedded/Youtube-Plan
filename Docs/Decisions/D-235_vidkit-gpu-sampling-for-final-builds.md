# D-235 — `vidkit`: bản `final` được phóng và dịch ảnh trên GPU, hình lệch tối đa 2/255 so với bộ lấy mẫu chuẩn

**Scope:** `tools/vidkit/` ([EPIC-052E](../../Tasks/epics/EPIC-052_vidkit-host-utilisation/incomplete/EPIC-052E_gpu-sampler-and-warper.md))
**Date:** 2026-12-16
**Status:** Accepted
**Decided by:** The owner: *"duyệt Q-055 và Q-056, duyệt"* (chat, 2026-12-16). Dịch: duyệt cả hai khuyến nghị.
**Supersedes / superseded by (optional):** Bổ sung cho [D-146](D-146_vidkit-reference-sampler-opencv-cubic.md) §3 mục 1: bản `final` được dùng thêm bộ lấy mẫu chạy trên GPU
**Answers (optional):** Q-055

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã đo, kèm ngày |
| 🟢 Owner decision | do owner quyết định |

## 1. Context
- ✅ Phóng và dịch ảnh bằng `cv2.warpAffine` bậc ba chiếm 45 % thời gian vẽ của `VP-040_en` và 67 % của `VP-039_en`; mỗi lần mất 47 ms trên một luồng CPU và 3,2 ms trên RTX 3060 ([bản soát hiệu năng](../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3, 2026-12-16).
- ✅ Trên 169 khung của hai video, hình từ GPU lệch tối đa 2/255, trung bình dưới 0,0001/255.
- D-146 chốt `CvCubicSampler` chạy trên CPU cho bản `final` để mọi máy ra cùng điểm ảnh, nên cần owner quyết.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Giữ CPU cho bản `final` | Máy nào cũng ra cùng điểm ảnh | `VP-040_en` dừng ở 33,9 s (bản thử, 8 tiến trình) | Bản soát §1 |
| **B. GPU cho mọi mức chất lượng, tự lùi về CPU** | 28,2 s (bản thử, 8 tiến trình) | Máy có GPU và máy không có GPU ra hình lệch tối đa 2/255 | Bản soát §1 |

## 3. Decision
🟢 Chọn **B**:
1. Bản `final` được dùng bộ lấy mẫu và bộ warp chạy trên GPU qua OpenCL của OpenCV, không thêm gói.
2. Hình lệch tối đa 2/255 so với `CvCubicSampler`. Vượt mức này thì dừng và hỏi lại owner.
3. Không có GPU hoặc GPU lỗi lúc khởi động thì cả bản dựng dùng CPU như D-146, theo [D-116](D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md). Một bản dựng không trộn hai bộ lấy mẫu.
4. Phép nội suy chuẩn vẫn là `INTER_CUBIC`, và `final` vẫn bắt buộc có OpenCV.

## 4. Consequences
- `EPIC-052E` hết bị chặn vì câu hỏi này; còn chờ `EPIC-052A`, `EPIC-052C` và việc chọn cách cài.
- Tên bộ lấy mẫu và bộ warp phải nằm trong `build-manifest.json` và khóa đệm cảnh, để biết bản dựng nào dùng GPU.
- Khó hơn: so từng byte giữa hai máy chỉ còn đúng khi cả hai cùng dùng CPU.
