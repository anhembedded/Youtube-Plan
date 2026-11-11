# EPIC-009L — Rà soát chéo thiết kế mười mô-đun và xin owner duyệt

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009B, EPIC-009C, EPIC-009D, EPIC-009E, EPIC-009F, EPIC-009G, EPIC-009H, EPIC-009I, EPIC-009J, EPIC-009K

---

## 1. Context and problem

### 1.1 Context
Mỗi thiết kế viết riêng có thể lệch nhau ở chỗ giao nhau giữa các mô-đun (cổng, kiểu, lỗi). Rà soát chéo là cơ chế bắt lệch trước khi viết mã. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hợp đồng của mô-đun chưa được viết ra nên mô-đun khác và test không có chỗ dựa | Mỗi thiết kế tự định nghĩa kiểu và lỗi, hoặc bỏ sót ranh giới | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-43, VK-44, VK-46, VK-47 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Chỉ mục `modules/README.md` liệt kê mười thiết kế, phiên bản và trạng thái.
- [ ] 2. Rà soát chéo bằng cách đọc: mọi cổng được khai báo đúng một lần và có bên cài đặt; không có vòng phụ thuộc; kiểu dùng chung khớp CONTRACTS; ghi từng phát hiện và cách sửa.
- [ ] 3. Mọi `VK-nn` mức bắt buộc và nên có của SPEC xuất hiện ở ít nhất một bảng phủ yêu cầu; yêu cầu nào chưa ai nhận thì liệt kê và gán (VK-46).
- [ ] 4. Việc rà soát do một lượt đọc riêng thực hiện, không phải lượt viết thiết kế (hiến pháp: không tự kiểm việc của mình); ghi ai và khi nào.
- [ ] 5. Owner xem bộ thiết kế (các lượt rà soát từng mô-đun đã xong ở các task B đến K) và ghi lời duyệt hoặc yêu cầu sửa vào `Docs/README.md` §3; việc này chỉ kiểm chỗ giao nhau giữa các mô-đun, không chặn việc cài đặt mô-đun đã được rà soát (D-071).
- [ ] 6. Tệp `tools/vidkit/docs/modules/README.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [ ] 7. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [ ] 8. Mỗi yêu cầu VK-43, VK-44, VK-46, VK-47 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
- [ ] 9. Kế hoạch test nêu ca kiểm cho cả bốn tầng (unit, module, integration, regression) và các đối tượng giả cần dùng, hoặc ghi rõ tầng nào không áp dụng và vì sao (VK-45).
- [ ] 10. Bảng chuyển từ mã hiện nay nêu hàm nguồn trong `render_lib.py`, `segments.py` hay script cũ, hành vi phải giữ và lỗi cần tránh.
- [ ] 11. Thiết kế phục vụ R-14 và R-19 (video dựng lại được, không phụ thuộc người dựng ngoài) và ràng buộc C1 qua D-067: mọi kiểu và cổng nêu trong thiết kế đều truy ngược được tới một `VK-nn`.
- [ ] 12. Rà soát độc lập đã xong trước khi task Done: một lượt đọc riêng, không phải lượt viết thiết kế, đối chiếu SPEC, SAD, quy tắc mã và các hợp đồng đã có; mọi phát hiện chặn đã sửa; kết quả ghi ở mục 10 của thiết kế (D-070).
- [ ] 13. Phụ thuộc khớp SAD §4 và quy tắc mã §2 (chỉ `core`, `scene` và cổng của chính nó); không tạo vòng (VK-43, VK-44). Nếu thiết kế buộc đổi SPEC hay SAD thì sửa trong cùng commit.
- [ ] 14. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết theo mẫu `.agents/templates/module-design.md`, dựa trên mã hiện nay (mục chuyển) và SPEC. Hợp đồng viết trước, rồi kế hoạch test, rồi bảng phủ. Việc chọn giữa hai cách thiết kế ngang nhau được ghi thành `D-nnn`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/README.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.
