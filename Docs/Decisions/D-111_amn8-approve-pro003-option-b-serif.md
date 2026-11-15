# D-111 — AMN-8: duyệt PRO-003 phương án B (bản sắc "nhãn bảo tàng" trong bộ công cụ), thêm họ chữ có chân, dùng cho cả video dọc và ngang

**Scope:** AMN-8; [PRO-003](../../Tasks/proposal/PRO-003.md); hình do bộ công cụ vẽ cho AMN-8 (thẻ, bản đồ, sơ đồ, thang thời gian); không đổi ngách khác
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner: *"duyệt B, giữ một họ chữ, dựng ba đồ họa đi. 1 Bản sắc “nhãn bảo tàng” cổ vật. 2. Cả 2. 3. thêm họ có chân. 4. cho phép bạn tối ưu công việc đó"* (chat, 2026-11-15). Dịch: duyệt phương án B; bản sắc "nhãn bảo tàng" cho cổ vật; dùng cho cả dọc và ngang; thêm họ chữ có chân; cho phép tối ưu việc dựng ba đồ họa.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |

## 1. Context
PRO-003 đề xuất bản sắc "nhãn bảo tàng" cho AMN-8, bốn câu hỏi ở mục 6. Câu trả lời của owner có một chỗ nói hai ý: cụm đầu "giữ một họ chữ" (đồng ý với đề nghị) và câu 3 "thêm họ có chân" (trả lời câu hỏi về họ chữ). Hai ý đó mâu thuẫn.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| A. Giữ một họ chữ (Be Vietnam Pro) | Không thêm phông | Chữ nhãn bảo tàng thiếu kiểu danh mục, tên tác phẩm không in nghiêng được |
| **B. Thêm một họ chữ có chân (chọn)** | Đúng kiểu nhãn và sách danh mục; tên tác phẩm in nghiêng | Thêm một phông (giấy phép mở), thêm vai trò chữ trong bộ công cụ |

## 3. Decision
🟢 1. Duyệt PRO-003 **phương án B**. 2. Bản sắc "nhãn bảo tàng" của cổ vật áp dụng cho **cả khung dọc và khung ngang**. 3. Làm theo câu trả lời đánh số: **thêm họ chữ có chân**, chọn **Source Serif 4** (Adobe, SIL Open Font License 1.1, có đủ chữ tiếng Việt; ghi ở [Docs/Resources/Fonts/README.md](../Resources/Fonts/README.md)). Họ không chân Be Vietnam Pro giữ cho phụ đề, tên kênh và nhãn nhỏ viết hoa. 4. Owner cho phép trợ lý **tối ưu cách làm ba đồ họa**: dựng thành chuỗi ảnh tĩnh theo bước hiện dần (vẽ dần tuyến đường, hiện dần ba tấm, hiện dần các mốc), để dùng ngay mà không chờ mã mới của bộ công cụ.

Nếu owner muốn giữ một họ chữ như cụm đầu của câu trả lời: bỏ Source Serif 4 và vẽ lại chữ bằng Be Vietnam Pro; chỉ phải sửa ở một chỗ (bảng phông trong script dựng đồ họa).

## 4. Consequences
- PRO-003 chuyển Accepted; đợt việc ở bộ công cụ (thuộc tính `theme` mới, lớp vẽ thẻ nhãn, họ chữ thứ hai, kiểu bản đồ và thang thời gian) chưa làm, sẽ lập epic.
- Ba đồ họa của video cuộn Nam tuần (VA-05 bản đồ tuyến, VA-06 sơ đồ ba bước, VA-08 thang thời gian) dựng bằng script `museum_plates.py` (thư mục script dựng video của repo), tạm thời, như `maps.py`, cho tới khi bộ công cụ vẽ được.
- Ảnh hưởng (mã): R-17, O3, D-077, D-107, PB-35.
