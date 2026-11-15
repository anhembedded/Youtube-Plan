# D-113 — Quy trình tư liệu hình ảnh 3 tầng: Tự động tải tư liệu bối cảnh/gợi hình (B-Roll) CC0/Public Domain & Giữ nguyên hàng rào đỏ cảnh báo bản quyền

**Scope:** Toàn bộ các video của AMN-8, AMN-13 và quy trình sản xuất chung của dự án
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"OK, nhưng vẫn phải cảnh báo ảnh nào là có vướng bản quyền nhé"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner duyệt đề xuất gỡ trói tư liệu gợi hình; giữ vững lằn ranh đỏ bản quyền |
| 🔴 Red-flag rail | quy tắc an toàn bắt buộc: cảnh báo ngay lập tức nếu ảnh có vướng bản quyền |

## 1. Context
Trước quyết định này, các quy trình tự động bị kiềm hãm bởi nỗi sợ vi phạm `Tier C` (dùng tư liệu bên thứ ba mà chưa xin phép) và gánh nặng thủ tục ghi sổ (mỗi bức ảnh phải lập file `SRC-nnn.txt` riêng, truy vết `F-nn`, soi xét lý lịch UNESCO 1970). Điều này dẫn đến hiện tượng video (đặc biệt là video dài như cuộn Nam tuần) tải tư liệu quá nghèo nàn, chỉ xoay quanh một vài góc chụp của đúng hiện vật chính, gây đơn điệu thị giác.

Khi owner yêu cầu đánh giá nguyên nhân, owner chấp thuận cởi trói cho khâu tìm kiếm tư liệu gợi hình/bối cảnh, nhưng đặt ra điều kiện tiên quyết: **vẫn phải kiểm tra bản quyền và cảnh báo rõ ràng nếu ảnh có vướng bản quyền**.

## 2. Decision
🟢 Thiết lập **Quy chuẩn Tư liệu Hình ảnh 3 Tầng** và **Hàng rào Đỏ Bản quyền**:

### 2.1. Phân loại Tư liệu Hình ảnh 3 Tầng
1. **Tầng 1 — Hiện vật/Sự kiện chính (Primary Subject):**
   - Đối tượng trọng tâm của video. Bắt buộc kiểm tra pháp lý nghiêm ngặt: ảnh chụp thực tế CC0/PD, nguồn gốc sạch trước 1970 (`R-15` cho cổ vật châu Á), tối thiểu 2 nguồn đối chiếu học thuật độc lập.
2. **Tầng 2 — Hiện vật/Tư liệu đối chứng trực tiếp (Direct Comparative, [D-047](D-047_search-supplemental-assets-after-script-approval.md)):**
   - Hiện vật cùng thời, khác trường phái hoặc tài liệu so sánh trực tiếp để làm rõ Insight. Bắt buộc là ảnh CC0/PD, trên màn hình có nhãn phân biệt ("Đối chứng").
3. **Tầng 3 — Tư liệu Bối cảnh & Gợi hình (Contextual & Atmospheric B-Roll):**
   - Tranh phong cảnh, sinh hoạt đời thường, bản vẽ công cụ, địa danh, bản đồ không gian, chân dung nhân vật đương thời.
   - **Quyền tự động hóa (`Tier B`):** Các quy trình sản xuất được phép **tự động tìm kiếm và tải về** từ các kho mở uy tín (Met, Cleveland, Smithsonian, Rijksmuseum, NARA, Wikimedia Commons CC0/PD) để làm phong phú nhịp cắt hình mà **không cần dừng lại hỏi duyệt từng tấm**.
   - Không áp dụng rào cản UNESCO 1970 đối với ảnh Tầng 3.
   - Bắt buộc gắn chữ nhỏ trên màn hình: `"Minh họa: [Tên tác phẩm] · [Bảo tàng/Kho]"` để đảm bảo tính minh bạch, người xem không nhầm lẫn với hiện vật chính (`AX-8`).

### 2.2. Hàng rào Đỏ Bản quyền (Copyright Red-Flag Rail)
🔴 **Nguyên tắc an toàn bản quyền bất di bất dịch:**
- Quyền tự động tải chỉ áp dụng **duy nhất** với tư liệu được xác thực rõ ràng là **`CC0` (Creative Commons Zero), `Public Domain` (Miền công cộng) hoặc `Open Access` không giới hạn thương mại**.
- **Nếu phát hiện bất kỳ tư liệu nào:**
  1. Có bản quyền bảo lưu (*All Rights Reserved*);
  2. Mang giấy phép phi thương mại hoặc cấm phái sinh (*CC BY-NC, CC BY-ND*);
  3. Là ảnh của cơ quan báo chí hiện đại có bản quyền hoặc của nhiếp ảnh gia đương thời;
  4. Trạng thái bản quyền không rõ ràng, mập mờ;
  👉 **BẮT BUỘC DỪNG LẠI Ở `TIER C`**, phát cảnh báo đỏ cho owner (*"Tư liệu này có vướng bản quyền / rủi ro pháp lý"*) kèm đường dẫn, nêu rõ lý do và đề xuất ảnh thay thế hợp lệ để owner quyết định. Tuyệt đối không tự ý đưa vào bản dựng.

### 2.3. Tinh giản Thủ tục Hành chính cho Tư liệu Tầng 3
- Gom danh mục ảnh Tầng 3 vào bảng tài nguyên của video (`Image-Rights-List.md` hoặc bảng Mục 7 kịch bản) kèm URL và giấy phép, không bắt buộc mỗi tấm phải viết một file `SRC-nnn.txt` độc lập trừ khi là tài liệu lịch sử quan trọng cần đối chiếu dữ kiện.

## 3. Consequences
- Cập nhật quy tắc dự án tại `.agents/rules/constitution.md` §2 (làm rõ phạm vi tự động của ảnh CC0/PD bảo tàng mở tại `Tier B` và hàng rào đỏ tại `Tier C`).
- Cập nhật [Editorial-and-Trust.md](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md) (`CH-6`).
- Cập nhật quy trình sản xuất video tại `.agents/skills/produce-video/SKILL.md` bước 5.
- Video cuộn Nam tuần và các video tiếp theo được tự do mở rộng kho hình ảnh B-roll sống động, đa dạng góc nhìn mà vẫn tuyệt đối an toàn bản quyền.
