# D-067 — Bộ công cụ dựng video `vidkit` bằng Python, đặt ở `tools/vidkit/` trong repo này

**Scope:** mọi ngách của kênh; thay cách mỗi video tự viết `segments.py` và `render_lib.py` rời rạc
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-11: *"phải xây một framework chỉnh chu luôn, có các module, các use case, tiện ích, vì sau này sẽ dùng nhiều, có thể cho các ngách khác, chứ không nên chỉ xây một vài hiệu ứng"*; chọn ngôn ngữ **Python** và vị trí **thư mục `tools/vidkit/` trong repo này** khi được hỏi

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | owner chọn công cụ, ngôn ngữ và vị trí; sửa quy tắc "không chứa mã sản phẩm" của repo |

## 1. Context
Dựng video 07 lộ nhiều lỗi mã do thiếu test và mỗi video tự viết hiệu ứng: rọi sáng lệch vị trí, chữ nửa trong suốt đục nền, hình rung do làm tròn điểm ảnh, phụ đề cũ làm hỏng bản dựng, manifest ghi đường dẫn Windows, dòng nguồn trùng vị trí, nhiều đoạn ảnh đứng yên. Owner cần một bộ công cụ dùng lâu dài cho nhiều ngách.

## 2. Options
| Option | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- |
| A. Python, `tools/vidkit/` | Dùng lại Pillow và ffmpeg đã chạy; chạy trên Windows của owner; guard chạy được test cùng chỗ | Phải sửa quy tắc "repo không chứa mã sản phẩm" |
| B. C++ | Nhanh | Phải tự dựng lại chữ, ảnh, ghép lớp; cần compiler trên Windows; không sửa lỗi logic |
| C. Giữ trong `.agents/` | Ít đổi nhất | Lẫn với phần dành cho AI; khó dùng cho ngách khác |

## 3. Decision
🔴 Phương án A, theo hai lựa chọn của owner (Python; `tools/vidkit/`).
1. **Phạm vi:** bộ công cụ gồm các tầng `core` (dòng thời gian, camera, ghép lớp, chữ, vùng an toàn, độ chính xác dưới điểm ảnh), `fx` (mỗi hiệu ứng `FX-01` đến `FX-10` là một class có tham số, tài liệu, ví dụ, và chỗ thêm hiệu ứng mới), `assets`, `audio` (giãn và cắt khoảng nghỉ, ghép câu theo phụ đề, SFX, nhạc nền, chuẩn hóa), `qa` (đo ảnh đứng yên, rung, khung đen, tốc độ phụ đề, tờ ghép từng giây), `project` (quy trình dựng, manifest, đường dẫn đa hệ điều hành), `niche` (hồ sơ từng ngách), các tình huống mẫu (hiện vật đơn, so sánh, bản đồ, ảnh tư liệu, mốc thời gian), tài liệu và test.
2. **Làm nhỏ nhất trước:** năm mốc, mỗi mốc dựng được thật và có test chạy được trước khi sang mốc sau: (M1) `core` và `fx`, chuyển video 07 sang dùng mà không đổi hình; (M2) `audio` và `qa`; (M3) `project`; (M4) `niche` và tình huống mẫu; (M5) chuyển video 06 và tài liệu. `render_lib.py` cũ giữ nguyên cho tới khi M5 xong.
3. **Test:** test đơn vị cho hình học và alpha, "ảnh vàng", chạy trên Windows lẫn Linux; guard chạy test trước khi cho commit.
4. **Quy tắc repo:** `CLAUDE.md` đổi "không chứa mã sản phẩm" thành có một ngoại lệ là `tools/vidkit/` (bộ công cụ dựng video, D-067); video và tài liệu vẫn không chứa mã sản phẩm khác.
5. **Ngôn ngữ:** Python; đo thời gian dựng thật ở mỗi mốc; chỉ cân nhắc C++ cho hàm nào đo được là cái cản.

## 4. Consequences
- `tools/vidkit/` (mới), cập nhật `CLAUDE.md`, `Docs/README.md`, guard (chạy test).
- Ảnh hưởng (mã): R-14, R-19, C1, D-021, D-056, D-065.
