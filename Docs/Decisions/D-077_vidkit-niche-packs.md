# D-077 — `vidkit`: giả định và thông số của ngách nằm trong gói ngách riêng, cắm vào được (plug and play)

**Scope:** EPIC-009 (SPEC VK-36, SAD, EPIC-009V)
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"những giả định của ngách hay thông số thì sẽ tạo module riêng, tụi nó có thể plug-in and play"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | cách đóng gói mọi thứ riêng của một ngách |

## 1. Context
D-076 đặt nguyên tắc: lõi chỉ dựng video, giả định của kênh phải là tham số hoặc quy tắc kiểm định. Chưa nói giả định đó nằm ở đâu và đổi ngách thì đổi thế nào.

## 2. Decision
🔴
1. **Gói ngách (niche pack)** là một mô-đun riêng cho mỗi ngách, gom mọi thứ của ngách đó: hồ sơ (`Theme`, khổ và fps mặc định, vùng an toàn, font, bảng màu, thẻ cuối, bộ tiếng động), hồ sơ mã hóa và trần tệp, bộ quy tắc kiểm định bật cho ngách (ví dụ dòng nguồn bắt buộc, ngưỡng hình đứng yên), và các tình huống mẫu (hàm nhận dữ liệu, trả về cảnh).
2. **Cắm vào, không sửa mã có sẵn:** một gói đăng ký tên của nó vào sổ đăng ký (`Registry` của `core`); `project` chọn gói theo tên (cờ dòng lệnh hay tệp cấu hình) và nối các phần của gói vào bộ dựng. Thêm hoặc bỏ một ngách không đụng đến mã của lõi, của gói khác hay của `project` (đúng tinh thần VK-14).
3. **Hướng phụ thuộc:** gói ngách nhập mô-đun khai báo cổng nó cài (`scene`, `fx`, `qa`, `core`); không mô-đun nào của lõi nhập một gói. Chỉ `project` biết tên gói.
4. **Gói đầu tiên là AMN-8**, chứa đúng diện mạo hiện nay của kênh (VK-36). Các giá trị của kênh đang nằm tạm ở gốc ghép nối (`project`: trần 50 MiB, `SourceLineRule`, hồ sơ `skeleton`) chuyển sang gói này khi làm EPIC-009V, và các mục tương ứng trong danh sách ngoại lệ của test D-076 bị xóa.
5. **Thời điểm:** cài đặt cơ chế gói ở EPIC-009V (mốc 4). Trước đó không thêm khái niệm mới vào mã; chỉ giữ cho mọi giả định đã là tham số hoặc quy tắc (D-076).

## 3. Consequences
- VK-36 đọc lại: hồ sơ ngách là dữ liệu **trong một gói** cắm vào được. SAD thêm quyết định kiến trúc AD-11.
- Rủi ro: gói ngách thành chỗ chứa mọi thứ lẫn lộn; giảm bằng giữ gói chỉ là dữ liệu cộng lớp cài đặt các cổng đã có, không có cổng riêng của gói.
- Ảnh hưởng: R-14, R-19, C1, D-012, D-067, D-076.
