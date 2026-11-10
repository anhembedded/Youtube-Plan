# D-047 — Quy trình chung: Tìm thêm tư liệu/ảnh đối chứng khớp kịch bản sau khi owner duyệt kịch bản

**Scope:** Mọi video của kênh `AMN-8` và quy trình dựng chung (`Video 03` trở đi)
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** The owner: *"có cái quy trình chung tui muốn thêm vào là, sau khi duyệt scrtip thì tìm thêm tư liệu bổ sung cho scipt đó. tui muốn nó là quy trình chung luôn"* (chat, 2026-11-11). Được đúc rút từ kết quả thử nghiệm thực tế trên Video 03 ([vietnam-covered-jar-2026](../Niches/AMN-8_Museum-Object-Stories/Videos/vietnam-covered-jar-2026/S3_facts-and-script.md)).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Ở bước lập kịch bản (`S-n`), video thường chỉ mới gom ảnh chính của một hiện vật (ví dụ 1–3 góc chụp từ bảo tàng lưu giữ hiện vật đó). Khi chuyển sang dựng hình cho các cảnh so sánh lịch sử, đối chiếu phong cách, bối cảnh thương mại hay địa danh (như "looks like Chinese porcelain", "northern Vietnamese kilns", "shipwreck cargo", "Bangkok flea market" trong Video 03), chỉ xoay đi xoay lại ảnh một hiện vật khiến nhịp hình đơn điệu và thiếu bằng chứng trực quan khớp từng câu thoại (`PB-24`, `AX-6`).

Thử nghiệm trên Video 03 bằng cách rà soát lại các câu thoại **sau khi kịch bản đã được owner duyệt** và bổ sung 4 tư liệu `CC0` / `Public domain` từ Cleveland `1917.13`, Bảo tàng Lịch sử Quốc gia, tàu đắm Cù Lao Chàm và ảnh phố Bangkok 1948 (`VA-12`..`VA-15`, [SRC-290](../Evidence/SRC-290.txt)) đã nâng rõ rệt sức thuyết phục và độ bám câu thoại.

## 2. Decision
🟢 Chính thức hóa thành **quy trình chung bắt buộc ngay sau bước Owner duyệt kịch bản (`S-n`)** và trước/trong bước **Tài nguyên (`Assets`)**:
1. **Rà từng cảnh `SC-n` của bản kịch bản đã duyệt:** Đánh dấu mọi đoạn thoại nhắc tới phong cách đối chiếu, hiện vật cùng thời, vùng sản xuất, di chỉ tàu đắm hoặc bối cảnh địa lý/niên đại mà chỉ ảnh hiện vật chính chưa thể hiện đủ.
2. **Tìm tư liệu hình ảnh bổ sung từ kho mở hợp lệ (`D-014`):** Ưu tiên tìm trên Open Access API của bảo tàng (Cleveland, Met, Smithsonian, MIA, Rijksmuseum…) và Wikimedia Commons **chỉ chọn bản `CC0` hoặc `Public domain`** có độ phân giải đủ nét; nếu phải dùng nguồn ngoài điều kiện `CC0`/`PD` hoặc kho trả phí mới thì dừng trình owner duyệt riêng.
3. **Lưu chứng từ & ghi sổ đồng bộ:** Lưu bản ghi/URL/giấy phép về `Docs/Evidence/SRC-nnn.txt`, cập nhật `Docs/Evidence/README.md`, `Docs/README.md §7`, đăng ký mã `VA-nn` mới vào `S-n` §2 & §7, và ghi nguồn ảnh bổ sung vào `Publish-Pack.md`.
4. **Nguyên tắc hiển thị trung thực trên khung hình:** Ảnh đối chứng hoặc ảnh tư liệu bối cảnh (như ảnh phố lịch sử `1948`) phải có chú thích rõ đối tượng/niên đại trên màn hình hoặc dòng credit góc trên để khán giả không hiểu nhầm đó là hiện vật chính hay ảnh chụp chính chủ sở hữu.

## 3. Consequences
- Cập nhật [`Video-Workflow.md`](../Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) (bước 4 Tài nguyên & §4 Bài học) và quy trình sản xuất chung để áp dụng mặc định cho mọi video từ Video 04 trở đi.
- Kết hợp đồng thời với các chuẩn kỹ thuật đã kiểm chứng qua Video 03: đệm dọc nền studio (`pad_studio`) tránh kẹt chữ dưới `y = 1335`, bản đồ chữ S liền dải tương phản cao (`#303942` / `#0e1218`) tránh `Hoàng Sa`/`Trường Sa`, thẻ kết tách bạch nguồn sự kiện–ảnh thật–giọng AI theo `CH-9`, và bộ SFX dùng chung `SFX-01`..`SFX-06` (`CH-11`).
- Ảnh hưởng (mã): `D-014`, `D-026`, `D-033`, `D-039`, `PB-12`, `PB-24`, `AX-6`, `CH-8`, `CH-9`, `CH-11`.
