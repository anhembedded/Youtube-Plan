# D-078 — `vidkit`: mỗi hiệu ứng có mã `FX-nn` vĩnh viễn, một lớp cơ sở `Effect` và một bảng danh mục được test giữ khớp với mã

**Scope:** EPIC-009P (`fx`), SPEC VK-13, VK-14
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"các FX nên có ID và bảng index nhé, sau này thêm fx cũng phải dễ dàng"*; chi tiết cơ chế do trợ lý chọn và báo lại owner.

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | mỗi hiệu ứng có ID và nằm trong một bảng index |
| 🟢 Chọn bởi trợ lý, báo lại owner | cách đặt `Effect` ở `core`, test bảng-so-với-mã, đánh số FX-11 đến FX-13 cho chuyển cảnh |

## 1. Context
Danh mục hiệu ứng hiện có ở kênh AMN-8 (CH-15, `FX-01` đến `FX-10`), nhưng bộ công cụ cần danh mục của riêng nó (D-076, D-077): hiệu ứng nào đã cài, lớp nào, loại nào, có chuyển động không. Thêm hiệu ứng mới phải là việc nhỏ và không thể quên cập nhật danh mục.

## 2. Decision
🔴 🟢
1. **`Effect`** (lớp trừu tượng ở `core`, nơi mọi mô-đun nhập được) có hai thành phần trừu tượng `fx_id` (`FX-` và ít nhất hai chữ số) và `title`. Mọi lớp hiệu ứng (`Motion`, lớp `Layer` hiệu ứng, `Transition`) kế thừa nó.
2. **ID vĩnh viễn:** không dùng lại, không đánh số lại; hiệu ứng bỏ đi giữ hàng với trạng thái "bỏ".
3. **Bảng danh mục** `tools/vidkit/docs/fx/README.md` (ID, tên, lớp, loại, động, trạng thái, mã CH-15 để tra chéo). Hiệu ứng "dự kiến" chưa có lớp; "đã cài" phải có lớp.
4. **Test giữ khớp:** mỗi lớp `Effect` cài đặt phải có ID đúng khuôn, duy nhất, và một hàng "đã cài" cùng tên lớp; mỗi hàng "đã cài" phải có lớp; hàng "dự kiến" không được có lớp. Thêm hiệu ứng mà quên bảng, hoặc ngược lại, làm test đỏ.
5. **Số thứ tự FX-01 đến FX-10** giữ trùng danh mục kênh để tra chéo; FX-11 trở đi dành cho chuyển cảnh và hiệu ứng mới. Nội dung riêng của kênh ở gói ngách (D-077).

## 3. Consequences
- Mọi hiệu ứng mới có một nơi duy nhất để tra và một danh sách việc phải làm (hàng, lớp, ảnh vàng, test).
- `MicroPush` bỏ trần 0,04 mỗi giây khỏi bộ công cụ (đó là quy tắc của kênh): trần là tham số `max_dz`, gói ngách truyền vào (D-076).
- Rủi ro: bảng thành thủ tục; giảm bằng test tự động.
- Ảnh hưởng: R-14, R-19, C1, D-076, D-077; VK-13, VK-14.
