# D-053 — AMN-8: bước kịch bản có bản tiếng Việt và kiểm độc lập; bảng dữ kiện thành bình luận nguồn khi đăng

**Scope:** AMN-8, quy trình làm video từ video 05; áp cho mọi video sau
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** The owner, sau khi trợ lý nói ý kiến: *"tui chưa duyệt, nhưng muốn thêm quy trình, là kịch bản sẽ dùng quy trình chuyển tiếng Việt để dịch luôn 1 version ra tiếng việt, và kịch bản phải được review bởi 1 section khác với quy trình kiểm kịch bản tài liệu trước khi đưa tui review. thêm 1 nội dung nữa là, bản FACT sẽ được gửi qua giai đoạn update video luôn, tui muốn cmt bản fact đó lên các nền tảng, để tăng uy tín ... ok thì sửa quy trình"* (chat, 2026-11-11)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Quy trình hiện tại: trợ lý viết kịch bản tiếng Anh, tự kiểm hai lăng kính (D-041 tạm ngưng người kiểm độc lập), owner duyệt, bản tiếng Việt làm sau (D-048). Review ngoài của video 05 (2026-11-11) bắt được lỗi mà tự kiểm bỏ sót (nền ảnh gây hiểu nhầm, lẫn quyết định giọng), nên người kiểm khác với người viết có giá trị. Owner cũng muốn người xem thấy nguồn để tăng uy tín (CH-9, AX-8).

## 2. Options
| Option | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- |
| A. Giữ như cũ | Ít việc | Bản tiếng Việt chậm; tự kiểm bỏ sót lỗi; nguồn chỉ ở mô tả, ít người thấy |
| B. Ba phần của owner: bản Việt ngay ở bước kịch bản, kiểm bởi phiên làm việc riêng, bình luận nguồn khi đăng | Owner duyệt cả hai bản một lần; lỗi bị bắt trước owner; uy tín tăng | Thêm giờ đọc của owner (bản Việt); bản tiếng Anh đổi sau kiểm thì bản Việt phải làm lại phần đổi |
| C. Chỉ thêm kiểm độc lập | Rẻ nhất | Không có bản Việt sớm, không có bình luận nguồn |

## 3. Decision
🟢 Phương án B, với giới hạn:
1. **Bước kịch bản (Video-Workflow bước 3):** viết bản tiếng Anh; làm ngay bản tiếng Việt `vi/S2_script_vi.md` (cùng SC, F-n, VA; bảng tên riêng); một **phiên làm việc riêng**, không phải người viết, kiểm cả hai bản bằng quy trình kiểm kịch bản tài liệu (hai lăng kính, tối đa hai vòng); sửa mọi lỗi chặn; rồi owner nhận cả hai bản, đúng bản đã kiểm.
2. Người kiểm là một mô hình, không nghe được giọng và không thay owner duyệt; mỗi vòng ghi ở §10 với bản đã kiểm; tên của phiên kiểm ghi trong hàng đó. D-041 tạm ngưng người kiểm độc lập cho các việc khác vẫn giữ; riêng kiểm kịch bản này được owner chỉ định lại.
3. Bản tiếng Anh đổi sau kiểm (kể cả đổi một chữ) thì phần tiếng Việt tương ứng làm lại và hai bản kiểm lại phần đổi.
4. Giọng và đăng bản Việt vẫn theo D-048 và câu hỏi Q-019; chỉ phần kịch bản được làm sớm.
5. **Bình luận nguồn:** các dữ kiện F-n có nói trong lời đọc, cộng một dòng nói điều chưa biết, thành **đoạn 2 của bình luận ghim** trên mỗi nền tảng (đoạn 1 vẫn là câu hỏi cho AX-9). Viết ngôn ngữ của người xem, không có mã nội bộ (F-n, SRC-n), ghi kho và số hiệu để người xem tự tìm; đường dẫn để ở mô tả. Bảng đối chiếu từng dòng với F-n nằm trong `Publish-Pack.md`; máy kiểm trước khi đăng. Owner là người đăng bình luận. Sửa một dữ kiện sau khi đăng thì sửa bình luận và ghi ở `Results.md` §4.

## 4. Consequences
- Sửa: bước 3 và 8 của [Video-Workflow](../Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md), mẫu `publish-pack.md`, kiểm `prepublish.py` (PP-12, PP-13) và `PM-12`.
- Giờ owner đọc bản Việt ghi riêng ở `Results.md` (KPI-7, R-18).
- Số ký tự hiển thị của bình luận ghim trên điện thoại chưa đo: `TODO → De-risk phase` đo trên bản đăng đầu tiên.
- Ảnh hưởng (mã): R-17, R-18, D-035, D-041, D-048, CH-9, AX-8.
