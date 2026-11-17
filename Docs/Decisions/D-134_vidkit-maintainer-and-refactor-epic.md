# D-134 — vidkit có người bảo trì là trợ lý; đợt tái cấu trúc đi qua một epic, đo trước rồi mới sửa

**Scope:** `tools/vidkit/`; [EPIC-016](../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md)
**Date:** 2026-11-17
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-17: *"you are project ower of vidkit, you will manteina vidkit on funture, but now, you need to refactor vikkid what are weak and bad desin, weak performence. you just review and crating epic, task."* (trợ lý là chủ dự án vidkit và bảo trì nó về sau; trước mắt cần tái cấu trúc những chỗ thiết kế yếu và chạy chậm; lượt này chỉ soát xét và lập epic, task)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã đo hoặc đọc trong mã, ngày ghi kèm |
| 🟢 Owner decision | owner quyết; trích lời ở trên |
| 🔵 Proposed | cách làm trợ lý đề xuất trong phạm vi owner giao |

## 1. Context
1. ✅ Bộ công cụ dựng video `vidkit` (D-067) đã qua ba epic: nền tảng (EPIC-009), bản sắc hình ảnh từng ngách (EPIC-013), tăng tốc (EPIC-014). Mã hiện có 13.696 dòng trong mười mô-đun, 735 test xanh (đo 2026-11-17).
2. ✅ Bản [soát xét 2026-11](../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) tìm thấy 17 vấn đề: 3 lỗi chức năng lọt qua test (trong đó hai dự án đã làm không dựng lại được), 9 điểm yếu thiết kế, 5 điểm nghẽn tốc độ. Ở khổ thật 1080 × 1920, 30 khung/giây, video 07 vẫn vẽ 121 ms mỗi khung trên một tiến trình, ngang mốc 124 ms ghi trước EPIC-014.
3. ✅ Con số "nhanh gấp 5,9 lần" ghi ở EPIC-014 so hai dự án khác khổ, nên không dùng làm mốc (soát xét, PRB-12).
4. 🟢 Owner giao trợ lý làm chủ và bảo trì vidkit, và yêu cầu lượt này chỉ soát xét và lập kế hoạch.

## 2. Options
| Phương án | Được | Mất | Bằng chứng |
| :--- | :--- | :--- | :--- |
| A. Sửa dần khi gặp, trong lúc làm video | Không tốn công lập kế hoạch | Lỗi cùng cơ chế quay lại (lỗi `--clips` ngày 2026-11-16 rồi `--accel`); không có mốc đo nên không biết sửa có ích không | Soát xét, PRB-2, PRB-12 |
| **B. Một epic: đo trước, sửa lỗi, rồi sửa thiết kế và tốc độ theo thứ tự rủi ro; hình không đổi là điều kiện của mọi task (chọn)** | Mỗi thay đổi có số đo trước và sau; video đang làm không bị ảnh hưởng; từng task nhỏ, lùi lại được | Tốn thời gian của trợ lý; trong lúc đó vidkit vẫn đang được dùng nên phải làm từng bước nhỏ | Soát xét, mục 2 và 4 |
| C. Viết lại lõi dựng (đổi sang mảng số hoặc công cụ khác) | Có thể nhanh hơn nhiều | Bỏ ảnh vàng và 735 test; rủi ro đổi hình mọi video; đổi công cụ là việc owner quyết | D-067, D-068 |

## 3. Decision
🟢 Trợ lý là người bảo trì vidkit. Đợt tái cấu trúc theo **Phương án B**, qua [EPIC-016](../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md); lượt này chỉ lập bản soát xét, epic và các task, chưa sửa mã.

Ranh giới của vai trò này (🔵, theo các quyết định đã có):
1. **Người bảo trì tự quyết, ghi lại và báo owner:** thiết kế bên trong vidkit, thứ tự các task, bỏ mã không còn dùng, cách test, tài liệu thiết kế.
2. **Vẫn là việc của owner:** mọi thay đổi làm khác hình hay tiếng của video giao (owner xem khung rồi mới đổi); thêm gói bên thứ ba hay công cụ mới (D-067, D-116); thay giới hạn trong quy tắc mã do owner đặt (D-072); tiền; mọi việc ngoài `tools/vidkit/`.
3. **Điều kiện của mọi task:** ảnh vàng và khung của video đã làm không đổi một điểm ảnh nếu không chủ ý; các dự án `VP-nnn` đã có vẫn dựng được; vẫn chạy trên Linux và Windows không có card rời (D-116); rà soát độc lập theo D-070.

## 4. Consequences
- Lập [EPIC-016](../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md) với 14 task con; bản soát xét là tài liệu gốc của các vấn đề `PRB-n`.
- [SAD](../../tools/vidkit/docs/SAD.md) lên bản 0.4 khi epic đóng (EPIC-016N); trong lúc làm, tài liệu mô-đun đổi cùng mã (D-075).
- Số đo tốc độ của EPIC-014 không còn là mốc; mốc mới do EPIC-016A đo trên máy owner.
- Ảnh hưởng: C3, O2, AC3 (thời gian dựng và sửa một video), D-067, D-068, D-069, D-070, D-072, D-075, D-076, D-116.
- Khó hơn: các phiên làm video dùng vidkit cùng lúc với đợt sửa, nên mỗi task phải nhỏ và giữ nguyên lệnh, `project.json` và `scenes.json` hiện có.

## 5. Open questions
Không có câu hỏi mở mới. Hai điểm cần owner xem khung trước khi đổi hình nằm trong EPIC-016I (đường lấy mẫu nào là hình chuẩn) và được hỏi khi task đó bắt đầu.
