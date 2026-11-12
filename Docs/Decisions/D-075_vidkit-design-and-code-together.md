# D-075 — `vidkit`: thiết kế và mã viết cùng lúc trong mỗi task, thiết kế được cập nhật và vẽ sơ đồ theo mã

**Scope:** EPIC-009 (đổi cách làm của D-071 từ mô-đun thứ ba trở đi)
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"update design nhé bạn, vừa code vừa vẽ design luôn"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | owner đổi nhịp làm: không thiết kế đầy đủ rồi mới code, mà code và cập nhật thiết kế cùng lúc |

## 1. Context
D-071 chọn "thiết kế, cài đặt, rà soát" cho từng mô-đun. Làm theo thứ tự đó, hai mô-đun đầu (`core`, `scene`) mất nhiều vòng rà soát thiết kế dài trước khi có dòng mã nào, và rà soát đã nhiều lần cho thấy điều đúng chỉ lộ ra khi đối chiếu với mã và số đo thật (ví dụ camera, bộ nhớ đệm, làm tròn độ dài cảnh).

## 2. Decision
🔴
1. **Mỗi task làm cả thiết kế lẫn mã** của mô-đun (hay nhóm mô-đun) đó: viết test và mã, và cập nhật `modules/<mô-đun>.md` cùng commit; thiết kế là tài liệu sống, không phải bản phải xong trước.
2. **Thiết kế có sơ đồ:** mỗi `modules/<mô-đun>.md` có sơ đồ Mermaid (lớp trừu tượng và cài đặt; luồng chính), kiểm cú pháp theo quy trình của repo và cập nhật khi mã đổi.
3. **Các task thiết kế riêng EPIC-009D đến EPIC-009K bị hủy và gộp vào task cài đặt tương ứng**; EPIC-009B (core) và EPIC-009C (scene) giữ kết quả đã có làm điểm xuất phát. Hợp đồng chung (EPIC-009A) giữ nguyên và vẫn cập nhật khi cần.
4. **Rà soát độc lập (D-070)** áp dụng cho thiết kế và mã của cùng một nhóm task (M, N, O ...), không còn riêng thiết kế; EPIC-009L đổi thành rà soát chéo bộ thiết kế đã cập nhật sau mốc 1.

## 3. Consequences
- Epic và bảng theo dõi đổi theo; thứ tự mô-đun theo phụ thuộc giữ nguyên.
- Rủi ro: thiết kế có thể trôi theo mã mà không ai xem; giảm bằng việc owner xem tài liệu và sơ đồ ở các mốc, và rà soát chéo ở EPIC-009L.
- Ảnh hưởng (mã): R-14, R-19, C1, D-071, D-070.
