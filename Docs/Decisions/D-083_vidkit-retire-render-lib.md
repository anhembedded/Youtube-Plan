# D-083 — Cách gỡ `render_lib.py` và công cụ dựng cũ khi vidkit đã dựng được video

**Scope:** EPIC-009W, `.agents/skills/produce-video/scripts/`, guard `check_docs.py` mục 7d và 7e, video 01 đến 07
**Date:** 2026-11-12
**Status:** Proposed (chờ owner chọn)
**Decided by:** chưa có; EPIC-009W ghi "gỡ `render_lib.py` khi không còn ai gọi"

| Label | Meaning |
| :--- | :--- |
| 🟡 Đề xuất của trợ lý | owner chọn một phương án |

## 1. Context
`render_lib.py` (756 dòng) cùng `build.py`, `make_srt.py`, `retime_voice.py`, `maps.py` là công cụ dựng cũ. Vidkit đã thay hầu hết: video 07 dựng được bằng `video-make` (EN và VI), phụ đề và cắt giọng có lệnh riêng, kiểm video có `video-review`. Nhưng `render_lib.py` **vẫn còn người gọi**:
1. `examples/amn8-01` đến `amn8-07/segments.py` import nó (video 01 đến 05 là bản dựng đã chốt, video 06 và 07 cũ).
2. `maps.py` import nó và là công cụ duy nhất vẽ bản đồ (vidkit mới có chính sách bản đồ, chưa có bộ vẽ).
3. Guard `check_docs.py` mục 7d, 7e đọc `build-manifest.json` ở thư mục video của video 06 và 07, trong đó có mã băm của `render_lib.py` và `segments.py`; xóa tệp thì guard báo lỗi.
4. Video 06 đã được owner viết lại kịch bản (0.5.0) nên manifest cũ đang báo "lời đọc đã đổi", chờ dựng lại.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ nguyên các tệp cũ, ghi "đã thay thế" | Không phá gì; hai công cụ cùng tồn tại | Hai nguồn sự thật cho một việc, người mới dễ dùng nhầm |
| B. Chuyển guard sang đọc manifest của vidkit (`produce/VP-*/build-manifest.json`) cho video đã chuyển, giữ `render_lib.py` cho video 01 đến 05 và `maps.py` tới khi vidkit vẽ được bản đồ | Guard khóa đúng bản dựng thật; video 07 và 06 bỏ được manifest cũ | Sửa `check_docs.py`; video 01 đến 05 và bản đồ vẫn cần `render_lib.py` |
| C. B rồi gỡ hẳn `render_lib.py`, `build.py`, `make_srt.py`, `retime_voice.py` và các `segments.py` (video 01 đến 05 chỉ còn bản đã dựng trong lịch sử Git) | Một công cụ duy nhất | Mất khả năng dựng lại video 01 đến 05 bằng mã cũ; `maps.py` cũng phải có thay thế trước |

## 3. Recommendation
**B bây giờ, C sau.** Làm theo thứ tự: (1) dựng video 06 bằng vidkit khi có giọng cho kịch bản 0.5.0 và bản đồ hợp D-022; (2) sửa guard đọc manifest của vidkit cho video đã chuyển và bỏ manifest cũ của video 06 và 07; (3) đánh dấu các tệp cũ "chỉ để tham chiếu"; (4) gỡ khi không còn video hay công cụ nào gọi (cần bộ vẽ bản đồ trong vidkit hoặc quyết định giữ `maps.py` riêng).

## 4. Consequences
- Chưa xóa gì cho tới khi owner chọn.
- Ảnh hưởng: R-14, R-19, C1, D-056, D-067, D-081.
