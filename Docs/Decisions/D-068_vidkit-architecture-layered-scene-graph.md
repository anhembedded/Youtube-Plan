# D-068 — Kiến trúc `vidkit`: các mô-đun xếp tầng, cảnh là đồ thị lớp có siêu dữ liệu

**Scope:** bộ công cụ dựng video `tools/vidkit/` (D-067)
**Date:** 2026-11-11
**Status:** Accepted (mức B: trợ lý chọn và ghi; owner xem [SAD](../../tools/vidkit/docs/SAD.md) và có thể đổi)
**Decided by:** Trợ lý, theo yêu cầu của owner trong chat 2026-11-11: *"chọn kiến trúc, nhưng phải chia được module, sau đó cho tôi xem SAD"*, sau khi owner duyệt [đặc tả](../../tools/vidkit/docs/SPEC.md) (*"OK duyệt"*)

| Label | Meaning |
| :--- | :--- |
| 🟡 Trợ lý quyết, owner xem lại | chọn kiến trúc trong phạm vi D-067; không đổi phạm vi, tiền hay công cụ |

## 1. Context
Đặc tả cần ba điều mà mã hiện nay (`render_lib.py` và `segments.py`) không có: khung hình là hàm thuần (VK-01), kiểm lỗi trước khi dựng (VK-28), và chia mô-đun để thêm hiệu ứng hay ngách mà không sửa lõi (VK-14, VK-36). Hiện mỗi cảnh là một hàm đóng (closure) trả về khung ở thời điểm `t`; hàm đóng thì dựng được nhưng không nhìn vào trong được, nên muốn biết "cảnh này đứng yên 4 giây", "hai chữ chồng nhau" hay "ảnh thiếu dòng nguồn" thì phải dựng cả video.

## 2. Tiêu chí (từ đặc tả, đặt trước khi chọn)
| ID | Tiêu chí | Nguồn |
| :--- | :--- | :--- |
| CR-1 | Khung là hàm thuần, dựng riêng được, song song được | VK-01, 02, 32 |
| CR-2 | Kiểm lỗi (đứng yên, chồng chữ, thiếu nguồn) mà không dựng | VK-15, 16, 28 |
| CR-3 | Thêm hiệu ứng, chuyển cảnh, ngách không sửa lõi; chia mô-đun rõ | VK-14, 36, 37 |
| CR-4 | Chỉ Pillow và ffmpeg; chạy Windows và Linux | VK-34, D-067 |
| CR-5 | Chuyển video 07 sang không đổi hình, chuyển dần được | VK-30 |

## 3. Options
| Option | Mô tả | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- | :--- |
| A. Thư viện hàm, cảnh là closure | Giữ kiểu hiện nay, chỉ tách tệp và thêm test | Chuyển nhanh nhất (CR-5) | Không nhìn vào trong cảnh được: lint phải dựng thật (CR-2 hỏng) |
| B. Đồ thị lớp có siêu dữ liệu, mô-đun xếp tầng | Cảnh là danh sách lớp; mỗi lớp khai báo khoảng thời gian, hộp bao, có chuyển động hay không, dòng nguồn; có lối thoát `FnLayer` cho mã cũ | Lint tĩnh; khung thuần; hiệu ứng là lớp đăng ký được; chuyển dần được nhờ `FnLayer` | Thiết kế nhiều hơn A; phải giữ lớp đủ mỏng |
| C. Dựng bằng bộ lọc ffmpeg | Đẩy zoom, ghép lớp, chữ sang `filtergraph` | Nhanh; ít mã Python | Khó kiểm theo khung và ảnh vàng; dưới điểm ảnh khó chủ động (VK-04); lỗi khó đọc; chữ tiếng Việt vẫn phải vẽ bằng Pillow |

## 4. Decision
🟡 Phương án B. Chi tiết, sơ đồ và ranh giới mô-đun ở [SAD](../../tools/vidkit/docs/SAD.md). Các điểm chốt:
1. Chín mô-đun, phụ thuộc một chiều (`core` ← `scene` ← `fx` ← `niche` ← `project`; `media` là chỗ duy nhất gọi ffmpeg), có test kiểm hướng phụ thuộc (VK-43).
2. Lớp (`Layer`) có siêu dữ liệu cho lint; `FnLayer` bọc hàm cũ và được lint đánh dấu "mờ", để chuyển video 07 ở mốc 1 mà không đổi hình.
3. Trạng thái dùng chung trong `render_lib.py` (`_PROT`, `_CTX`, `VIOLATIONS`) chuyển thành một đối tượng `ctx` truyền rõ vào từng khung.
4. Đăng ký hiệu ứng bằng gọi tường minh, không tự dò.
5. Chưa quyết ở đây, đo ở mốc 1: ghi khung vào ffmpeg qua ống hay qua tệp tạm; dung sai ảnh vàng giữa hai hệ điều hành.

## 5. Consequences
- Thêm `VK-43` vào đặc tả (hướng phụ thuộc có test); đặc tả lên v0.2.
- Mốc 1 phải tạo `core`, `scene`, `fx`, `media`, phần tối thiểu của `assets` và `qa` (lint); `audio`, `project`, `niche` vào dần theo D-067.
- Ảnh hưởng (mã): R-14, R-19, C1, D-067.
