# D-081 — Video 07 được dựng lại bằng vidkit để thử tính khả thi, không phải để khớp từng khung với bản cũ

**Scope:** EPIC-009R, SPEC VK-30 và mốc 1
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"dựng lại bằng kit đi, tui muốn kiểm tra tính khả thi của kit, video này dù sao cũng sẽ được tui viết lại kịch bản"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | đổi tiêu chí chấp nhận của mốc 1 (VK-30) và cách chuyển video 07 |

## 1. Context
D-067 đặt mốc 1 là chuyển video 07 sang vidkit với khung hình trùng bản dựng 2026-11-11 trong dung sai (VK-30). Sau đó các hiệu ứng FX-03 đến FX-10 được làm lại ở dạng mới và owner đã duyệt hình qua clip mẫu (2026-11-12), nên dạng cũ (thước dọc, kính lúp cũ, tuyến thẳng) không còn là đích. Owner cũng sẽ viết lại kịch bản video 07.

## 2. Decision
🔴
1. **Dựng lại video 07 bằng vidkit** từ kịch bản, giọng, phụ đề, ảnh và tiếng động hiện có, bằng các hiệu ứng mới của vidkit; **không yêu cầu khớp từng khung với bản 2026-11-11** và không bọc `segments.py` cũ bằng `FnLayer` để so khung.
2. **Mục đích là thử tính khả thi của bộ công cụ:** kiểm xem vidkit dựng được một video hoàn chỉnh (cảnh theo kịch bản, chuyển cảnh, hiệu ứng, phụ đề, giọng và tiếng động đúng chỗ) và ghi lại **mọi chỗ còn thiếu hay khó** thành việc cho các task sau (âm thanh, kiểm chất lượng, ngách).
3. **Tiêu chí mới của mốc 1:** video của dự án `VP-001` dựng xong từ đầu vào của dự án, qua lint (VK-28) và kiểm tệp (khổ, fps, thời lượng, hai luồng), owner xem được; báo cáo khả thi liệt kê điều đã làm được, điều phải làm tay, điều còn thiếu; số đo thời gian dựng.
4. VK-30 đổi theo (so khung với bản cũ bị bỏ); ảnh vàng của skeleton và của từng hiệu ứng (VK-13, VK-29) vẫn giữ. Chín lỗi cũ của video 07 vẫn thành test hồi quy (VK-48).
5. Kịch bản sẽ được viết lại: dự án không khóa vào nội dung hiện nay; khi kịch bản đổi, cảnh được khai báo lại bằng dữ liệu của dự án (D-079).

## 3. Consequences
- EPIC-009R đổi tiêu chí; mốc 1 không còn cần cầu nối `FnLayer` với `render_lib.py`.
- Phần âm thanh (đọc phụ đề, mốc cảnh từ lời, trộn giọng và tiếng động) và dòng chữ phụ đề được làm sớm hơn kế hoạch, vì dựng cả video cần đến chúng; những phần chưa đủ sẽ ghi vào báo cáo khả thi.
- Rủi ro: "dựng được" không chứng minh chất lượng bằng bản cũ; giảm bằng owner xem và bằng lint và kiểm tệp.
- Ảnh hưởng: R-14, R-19, C1, D-067, D-079, D-080.
