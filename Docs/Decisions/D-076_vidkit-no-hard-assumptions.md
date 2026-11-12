# D-076 — `vidkit` chỉ dựng video: không ràng buộc ngách và không giả định cứng; giả định phải cấu hình được hoặc nằm ở mô-đun kiểm định

**Scope:** EPIC-009 (SPEC, SAD, quy tắc mã của `tools/vidkit/`)
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"triết lý của kit là hỗ trợ dựng video thôi, không có ràng buộc với ngách hay bất kì giả định cứng nào, nếu có thì phải config được, hoặc là có module kiểm định riêng"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | đổi phạm vi và nguyên tắc thiết kế của bộ công cụ |

## 1. Context
Bộ công cụ được viết từ việc dựng video 07 của kênh hiện nay, nên một số quy tắc của kênh đã lọt vào mã như thể là luật của bộ công cụ: khổ 1080 × 1920 trong bố cục chữ, trần 50 MiB cho tệp ảnh (quy tắc lưu tệp trong repo, D-028), dòng nguồn bắt buộc trên mọi lớp ảnh (VK-16) và cảnh báo hình đứng yên 2,5 đến 3 giây (VK-15). Nếu kênh làm video dài ngang hay đổi ngách, các quy tắc này sẽ cản đường dù không liên quan đến việc dựng.

## 2. Decision
🔴
1. **Lõi chỉ dựng video.** `core`, `scene`, `fx`, `audio`, `media`, `render` không biết gì về kênh, ngách, nền tảng, khổ hay độ dài cụ thể.
2. **Mọi giả định phải thuộc một trong hai loại:** (a) **tham số cấu hình** có giá trị mặc định ghi rõ nguồn, đưa vào qua hồ sơ (`Theme`, `Composition`, hồ sơ mã hóa, hồ sơ ngách) hoặc hàm khởi tạo; (b) **quy tắc của mô-đun kiểm định** (`qa` và các `LintRule`, `FactsChecker`), được bật, tắt hay chỉnh ngưỡng bởi `project` theo hồ sơ.
3. **Quy tắc của kênh nằm ở (b) hoặc ở hồ sơ ngách, không ở lõi:** dòng nguồn bắt buộc (VK-16), chống hình đứng yên (VK-15), giới hạn 50 MiB (D-028), vùng an toàn của Shorts. Bộ công cụ vẫn cung cấp các quy tắc đó như quy tắc bật được.
4. **Kiểm bằng máy:** một test kiến trúc quét mã trong `vidkit/` và fail khi gặp khổ khung hay trần tệp viết cứng ngoài danh sách ngoại lệ có lý do (danh sách chỉ co lại; thêm vào cần owner).
5. **Video dài, khổ ngang và khổ khác** vì vậy không bị bộ công cụ chặn. Việc làm nhanh đủ cho video dài (dựng song song, bộ nhớ đệm) vẫn tuân theo mốc và D-012 và không thuộc quyết định này.

## 3. Consequences
- SPEC (mục tiêu, VK-15, VK-16, VK-19) và quy tắc mã (mục 9) đổi cùng commit.
- Mã đổi: bố cục chữ tính theo khổ tham chiếu trong `Theme`, ảnh nạp không có trần mặc định (trần do `project` truyền), lệnh demo nhận khổ và fps.
- Rủi ro: một giả định cứng mới lọt vào mã mà test không bắt được (test chỉ quét một số con số); giảm bằng rà soát độc lập (D-070) kiểm mục này.
- Ảnh hưởng: R-14, R-19, C1, D-012, D-028, D-067.
