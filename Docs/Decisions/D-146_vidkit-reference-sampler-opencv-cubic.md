# D-146 — Chọn OpenCV INTER_CUBIC (`CvCubicSampler`) làm bộ lấy mẫu chuẩn cho bản cuối (`--quality final`)

**Scope:** `tools/vidkit/` ([EPIC-016I](../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/completed/EPIC-016I_one-reference-sampler.md))
**Date:** 2026-11-19
**Status:** Accepted
**Decided by:** The owner: *"ưu tiên OPT D"* (chat, 2026-11-19), sau khi xem bảng số đo và ảnh so sánh `100% / 400%`; trước đó *"tự cài đi. tui cho cài hết. nhanh nhất là được"*. Dịch: chọn OpenCV `INTER_CUBIC` làm bộ lấy mẫu chuẩn cho cả `--quality sample` và `--quality final` để đạt tốc độ dựng nhanh nhất.
**Supersedes / superseded by (optional):** Bổ sung cho [D-116](D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) (mở rộng phạm vi tăng tốc OpenCV) và [D-134](D-134_vidkit-maintainer-and-refactor-epic.md): riêng bản cuối (`--quality final`) bắt buộc dùng `CvCubicSampler` (`cv2.INTER_CUBIC`), không tự lùi về Pillow khác điểm ảnh khi thiếu `opencv-python`.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |

## 1. Context
- ✅ Trước EPIC-016I, `CvLanczosSampler(fast=True)` dùng `cv2.INTER_CUBIC` (tên lớp không khớp phép nội suy), và `--accel auto` tự chọn OpenCV hoặc Pillow tùy gói cài trên máy, khiến bản cuối (`--quality final`) có thể ra điểm ảnh khác nhau giữa các máy (`PRB-10`).
- ✅ Kết quả đo ngày 2026-11-19 trên máy Windows (Intel Core i7, 8 nhân logic, `opencv-python 5.1.0.95`, `1080 × 1920`):
  - Ảnh `VA-08_dong-son-miniature-drum-met-2000.284.57.jpg` (`3402 × 2560`): Pillow LANCZOS **37.91 ms/lần**, OpenCV `INTER_CUBIC` **14.28 ms/lần** (nhanh gấp 2.65×; lệch `max=42`, `mean=2.29`), OpenCV `INTER_LANCZOS4` **67.38 ms/lần** (chậm hơn Pillow 1.78×; lệch `max=40`, `mean=2.24`).
  - Ảnh cuộn `VA-01_kangxi-scroll3-1979.5-full-scroll-full-res.jpg` (`56250 × 2858`): Pillow LANCZOS **233.48 ms/lần**, OpenCV `INTER_CUBIC` **8.19 ms/lần** (nhanh gấp 28.5×), OpenCV `INTER_LANCZOS4` **21.02 ms/lần**.
  - `vidkit bench --profile-only --every-k 6`: `VP-001_en` giảm từ **120.2 ms/khung** xuống **59.2 ms/khung**; `VP-901_en` giảm từ **129.4 ms/khung** xuống **40.5 ms/khung**.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| OPT-A. Pillow LANCZOS cho bản cuối; OpenCV `INTER_CUBIC` chỉ cho bản nháp | Bản cuối giống nhau không cần `cv2`, giữ ảnh vàng cũ | Bản cuối chậm hơn 2–3× ở khâu lấy mẫu ảnh |
| OPT-B. OpenCV `INTER_LANCZOS4` cho bản cuối | Sắc nét gần Pillow ở mức phóng 400% | Chậm hơn cả Pillow trên ảnh thường (67.38 ms vs 37.91 ms), bắt buộc cài `cv2` |
| **OPT-D. OpenCV `INTER_CUBIC` cho cả bản nháp và bản cuối** | **Nhanh nhất ở cả bản nháp lẫn bản cuối (nhanh gấp 2–3×), đồng nhất điểm ảnh khi dựng cuối** | **`opencv-python` là gói bắt buộc cho `--quality final` (thiếu sẽ báo lỗi rõ thay vì lùi về Pillow khác pixel); cần cập nhật ảnh vàng nếu bị lệch** |

## 3. Decision
Chọn **OPT-D** (🟢 Owner decision):
1. Bộ lấy mẫu chuẩn cho bản cuối (`--quality final`) là `CvCubicSampler` (`cv2.INTER_CUBIC`), bất kể cờ `--accel` truyền gì. Khi `--quality final` mà máy chưa cài `cv2`/`numpy`, `make_sampler` ném `VidkitError` hướng dẫn cài `opencv-python` thay vì âm thầm lùi về Pillow.
2. Đường nhanh `--quality sample` giữ khả năng chọn `--accel pillow` (tường minh) hoặc mặc định `auto` dùng `CvCubicSampler` (lùi về `PaddedLanczosSampler` nếu thiếu `cv2`).
3. 🤖 Assistant decision: đổi tên lớp thành `CvCubicSampler` (`cv2.INTER_CUBIC`) và `CvLanczos4Sampler` (`cv2.INTER_LANCZOS4`) để tên lớp khớp đúng phép nội suy; ghi tên bộ lấy mẫu đã dùng vào nhật ký dựng và `build-manifest.json`.
