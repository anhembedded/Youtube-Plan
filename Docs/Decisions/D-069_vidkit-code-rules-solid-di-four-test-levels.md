# D-069 — Quy tắc mã của `vidkit`: SOLID, tiêm phụ thuộc, bốn tầng test

**Scope:** mã dưới `tools/vidkit/` (D-067, D-068)
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-11: *"tạo code rule đi, theo SOLID, các module phải dependency injection, test thì phải có unit, module, integration, regression"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | owner đặt chuẩn mã và chuẩn test cho bộ công cụ |

## 1. Context
D-068 chia `vidkit` thành mười mô-đun xếp tầng. Để chia thật được (thay một bộ vẽ hay bộ mã hóa mà không sửa mô-đun khác) và để mỗi lỗi đã gặp không quay lại, cần quy tắc viết mã và quy tắc test ghi thành văn bản, kiểm được bằng test.

## 2. Decision
🔴 Áp dụng toàn bộ [`vidkit-code-rules.md`](../../.agents/rules/vidkit-code-rules.md):
1. **SOLID** theo cách của Python: mỗi mô-đun đúng một việc, thêm hiệu ứng bằng đăng ký không sửa lõi, mọi triển khai của một cổng qua cùng bộ test hợp đồng, cổng nhỏ dạng `Protocol`, phụ thuộc vào cổng chứ không vào lớp cụ thể.
2. **Tiêm phụ thuộc** qua hàm khởi tạo; `core`, `scene`, `fx` thuần (không vào ra tệp); chỉ `project` (gốc ghép nối) và test được nhập lớp cụ thể; không biến toàn cục có trạng thái; thời gian và số ngẫu nhiên được tiêm vào; test dùng đối tượng giả viết tay.
3. **Bốn tầng test** trong bốn thư mục: `unit`, `module`, `integration`, `regression`; mỗi tầng chứng minh một việc khác nhau; tầng media không được bỏ qua âm thầm; dung sai chỉ siết, không nới (nới cần owner); mỗi lỗi đã sửa để lại một test hồi quy.

## 3. Consequences
- SPEC lên v0.3 với VK-44 đến VK-48; SAD thêm AD-9 (cổng và gốc ghép nối) và chỉnh quy tắc phụ thuộc của VK-43 cho khớp.
- Mốc 1 phải dựng khung `tests/` bốn tầng và `tests/fakes/`, đồng thời chốt giới hạn kích thước hàm và tệp, phiên bản Python tối thiểu.
- Ảnh hưởng (mã): R-14, R-19, C1, D-067, D-068.
