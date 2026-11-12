# EPIC-009B — Thiết kế mô-đun `core`: hình học, camera, nội suy, ghép lớp, chữ

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009A

---

## 1. Context and problem

### 1.1 Context
Hiện nay `cam`, `move`, `wide`, `text`, `put`, `fade` nằm lẫn trong `render_lib.py` cùng trạng thái chung `_PROT`, `_CTX`. Lỗi rung hình, lỗ dưới chữ trong suốt và spotlight lệch đều đến từ đây. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hợp đồng của mô-đun chưa được viết ra nên mô-đun khác và test không có chỗ dựa | Mỗi thiết kế tự định nghĩa kiểu và lỗi, hoặc bỏ sót ranh giới | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-04, VK-05, VK-06, VK-07, VK-09, VK-12 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Hợp đồng `Rect`, `Affine` (ghép, nghịch đảo, áp lên ảnh bằng tham số số thực, lọc bicubic) và bảo đảm không làm tròn vị trí giữa các khung (VK-04).
- [ ] 2. Hợp đồng `Camera` (các khóa thời gian, nội suy, hộp mục tiêu về vị trí tiêu điểm) dùng chung cho mọi lớp cần thẳng hàng (VK-06).
- [ ] 3. Hợp đồng easing, nội suy có kẹp và chuyển động lò xo (VK-09).
- [ ] 4. Hợp đồng `Canvas`: ghép lớp có độ trong suốt không để lỗ, khoảng đệm theo màu nền ảnh (VK-05, VK-07).
- [ ] 5. Hợp đồng chữ: kiểu chữ, đo, xuống dòng, viền, vẽ trên lớp trong suốt; cổng `FontSource` do `core` khai báo (cài đặt ở `assets`).
- [ ] 6. Tệp `tools/vidkit/docs/modules/core.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [ ] 7. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [ ] 8. Mỗi yêu cầu VK-04, VK-05, VK-06, VK-07, VK-09, VK-12 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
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
| `tools/vidkit/docs/modules/core.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12. Đã có: CONTRACTS.md v0.3, mã `core` của skeleton, bảng chuyển từ `render_lib.py` (cam, move, wide, rect_of, path, ease, lerp). Việc kế tiếp: viết `tools/vidkit/docs/modules/core.md` theo mẫu, rà soát độc lập (D-070), đóng.
