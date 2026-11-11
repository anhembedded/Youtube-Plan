---
description: The format of the design of one vidkit module (tools/vidkit/docs/modules/<module>.md): its contracts, tests and migration. Copy it, fill every brace, delete this front matter and instructional comments.
---

# vidkit — Thiết kế mô-đun `{module}`

**Trạng thái:** {v0.1 nháp / v1.0 đã duyệt}. **Kiến trúc:** `tools/vidkit/docs/SAD.md` §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** `tools/vidkit/docs/CONTRACTS.md`.

## At a glance
- **Việc của mô-đun:** {một câu}
- **Không làm:** {điều thuộc mô-đun khác}
- **Phụ thuộc:** {cổng nó dùng, mô-đun nó được nhập}
- **Yêu cầu phục vụ:** {VK-nn}
- **Xong khi:** {các test ở bốn tầng cho mọi hợp đồng bên dưới chạy qua}
- **Chờ:** {owner duyệt thiết kế, hoặc không}
- **Tiếp theo:** {task thi hành}

## 1. Trách nhiệm và ranh giới
{Một lý do để đổi (chữ S của SOLID). Liệt kê điều mô-đun sở hữu và điều nó từ chối, kèm mô-đun nhận phần đó.}

## 2. Hợp đồng công khai
<!-- Mỗi mục là một hợp đồng: ký hiệu (kiểu, cổng Protocol, hàm, lớp), tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra, đơn vị. Không viết thân hàm. -->
### 2.1 Kiểu dữ liệu
| Tên | Gồm | Bất biến | Đơn vị |
| :--- | :--- | :--- | :--- |
| {…} | {…} | {…} | {…} |

### 2.2 Cổng do mô-đun này khai báo (Protocol)
| Cổng | Phương thức | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| {…} | {…} | {…} | {…} |

### 2.3 Lớp và hàm mô-đun cung cấp
| Tên | Ký hiệu | Tiền và hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- |
| {…} | {…} | {…} | {…} |

## 3. Phụ thuộc
{Cổng mô-đun nhận qua hàm khởi tạo; mô-đun nó được nhập (theo SAD §4); lớp cụ thể nào do `project` tiêm vào.}

## 4. Hành vi và thuật toán
{Quy tắc làm tròn, thứ tự, giá trị mặc định có đơn vị; chỗ nào tất định; chỗ nào lệch hệ điều hành.}

## 5. Lỗi
{Các lớp con của `VidkitError` mô-đun ném, mỗi lỗi nêu tệp, cảnh, giây và cách sửa (VK-42).}

## 6. Kế hoạch test
| Tầng | Ca kiểm (tên) | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | {…} | {…} | {VK-nn} |
| Module | {…} | {…} | {VK-nn} |
| Integration | {…} | {…} | {VK-nn} |
| Regression | {…} | {…} | {VK-nn} |

## 7. Phủ yêu cầu
| Yêu cầu | Hợp đồng đáp ứng | Test |
| :--- | :--- | :--- |
| {VK-nn} | {mục 2.x} | {tên ca kiểm} |

## 8. Chuyển từ mã hiện nay
| Mã hiện nay | Đích trong mô-đun | Ghi chú |
| :--- | :--- | :--- |
| {tệp, hàm} | {tên mới} | {hành vi phải giữ, lỗi cần tránh} |

## 9. Điều còn mở và tiếp theo
{Điều chưa quyết (chốt ở đâu), task thi hành, ai duyệt.}

## 10. Nhật ký rà soát độc lập
<!-- Mỗi lượt rà soát (D-070) do một lượt đọc riêng, không phải lượt viết thiết kế. Ghi cả phát hiện đã sửa. -->
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| {YYYY-MM-DD} | {ngữ cảnh riêng hoặc owner} | {số lượng, mỗi phát hiện một dòng bên dưới} | {Đạt / Sửa rồi rà soát lại} |
