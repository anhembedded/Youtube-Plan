# D-072 — Mã `vidkit`: lớp trừu tượng là mặc định, mỗi tệp tối đa 400 dòng, thư mục chỉ chứa cùng một cấp

**Scope:** mã dưới `tools/vidkit/` (bổ sung D-069)
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-11: *"vì không biết sẽ mở rộng tới đâu, nên mọi thứ đều phải có abstract class nhé, cái nào 100% không cần abstract thì mới không có"* và *"mỗi file 400 dòng, những cái không cùng cấp thì không được nằm chung dir"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | owner đặt chuẩn trừu tượng hóa và bố cục thư mục cho mã |

## 1. Context
Bộ công cụ chưa biết sẽ mở rộng tới đâu (ngách, bộ vẽ, bộ mã hóa khác). D-069 dùng cổng dạng `Protocol` và để giới hạn kích thước tệp chốt sau. Owner muốn trừu tượng hóa mặc định, giới hạn tệp cố định và các thứ khác cấp tách thư mục.

## 2. Decision
🔴
1. **Trừu tượng là mặc định.** Mọi lớp có hành vi là một lớp trừu tượng (`abc.ABC` với `@abstractmethod`) cộng một hay nhiều lớp cài đặt; bên dùng chỉ phụ thuộc lớp trừu tượng. Ngoại lệ chỉ khi **chắc chắn 100% không cần**: kiểu giá trị bất biến (dataclass đóng băng không có hành vi thay đổi được) và lớp lỗi. Danh sách ngoại lệ nằm trong test kiến trúc; thêm vào đó cần owner. Cổng không còn dùng `typing.Protocol` mà là lớp trừu tượng (đổi chi tiết "dạng `Protocol`" của D-069).
2. **Mỗi tệp tối đa 400 dòng** (cố định, thay "giới hạn chốt sau" của D-069 cho tệp; giới hạn hàm vẫn chốt từ mã thật).
3. **Thư mục chỉ chứa các thứ cùng cấp.** Trong mỗi mô-đun: `contracts/` (lớp trừu tượng), `models/` (kiểu giá trị và lỗi), `impl/` (lớp cài đặt); gốc mô-đun chỉ có `__init__.py`; lớp trừu tượng không nằm ở `models/` hay `impl/` và ngược lại; mô-đun khác chỉ nhập từ gói gốc của mô-đun, không nhập sâu; thư mục test phản chiếu cây mã nguồn.

## 3. Consequences
- Quy tắc mã (`.agents/rules/vidkit-code-rules.md`) thêm §1b, §1c và đổi "Protocol" thành lớp trừu tượng; SAD thêm AD-10; SPEC thêm VK-49 và VK-50 (có test); SKELETON đổi cổng thành lớp trừu tượng.
- Ảnh hưởng (mã): R-14, R-19, C1, D-069, D-071.
