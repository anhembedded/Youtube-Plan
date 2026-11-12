> **Hủy 2026-11-12:** owner đổi cách làm (D-075, *"vừa code vừa vẽ design luôn"*); nội dung thiết kế này được làm trong task cài đặt EPIC-009T.

# EPIC-009I — Thiết kế mô-đun `qa`: lint tĩnh, kiểm video, tờ ghép từng giây

**Status:** ❌ Cancelled (2026-11-12; gộp vào EPIC-009T theo D-075: thiết kế viết cùng lúc với mã)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009A, EPIC-009C

---

## 1. Context and problem

### 1.1 Context
Hiện `probe.py` và các hàm `report`, `test_orient_rules` làm việc này sau khi đã dựng; lỗi chồng dòng nguồn với phụ đề chỉ thấy khi xem ảnh. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hợp đồng của mô-đun chưa được viết ra nên mô-đun khác và test không có chỗ dựa | Mỗi thiết kế tự định nghĩa kiểu và lỗi, hoặc bỏ sót ranh giới | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-08, VK-15, VK-16, VK-26, VK-27, VK-28 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Hợp đồng quy tắc lint (đăng ký được) và `Finding` (mã, mức, cảnh, giây, cách sửa) cho: đứng yên quá lâu, thiếu dòng nguồn, chồng chữ, mở mềm quá tối (VK-08, 15, 16, 28).
- [ ] 2. Hợp đồng các dòng kiểm video giữ ID cũ `VI-1`, `VI-2`, `MO-8`, `MO-10`, `AU-1`, `AU-4`, `TX-1` đến `TX-3` (VK-26).
- [ ] 3. Hợp đồng tờ ghép từng giây: ô 270 điểm ảnh, 4 cột, 12 ô một tờ (VK-27).
- [ ] 4. Quy tắc `orient` (AX-12) và vùng được bảo vệ hiện trong `render_lib.py` được chuyển thành quy tắc lint.
- [ ] 5. Tệp `tools/vidkit/docs/modules/qa.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [ ] 6. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [ ] 7. Mỗi yêu cầu VK-08, VK-15, VK-16, VK-26, VK-27, VK-28 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
- [ ] 8. Kế hoạch test nêu ca kiểm cho cả bốn tầng (unit, module, integration, regression) và các đối tượng giả cần dùng, hoặc ghi rõ tầng nào không áp dụng và vì sao (VK-45).
- [ ] 9. Bảng chuyển từ mã hiện nay nêu hàm nguồn trong `render_lib.py`, `segments.py` hay script cũ, hành vi phải giữ và lỗi cần tránh.
- [ ] 10. Thiết kế phục vụ R-14 và R-19 (video dựng lại được, không phụ thuộc người dựng ngoài) và ràng buộc C1 qua D-067: mọi kiểu và cổng nêu trong thiết kế đều truy ngược được tới một `VK-nn`.
- [ ] 11. Rà soát độc lập đã xong trước khi task Done: một lượt đọc riêng, không phải lượt viết thiết kế, đối chiếu SPEC, SAD, quy tắc mã và các hợp đồng đã có; mọi phát hiện chặn đã sửa; kết quả ghi ở mục 10 của thiết kế (D-070).
- [ ] 12. Phụ thuộc khớp SAD §4 và quy tắc mã §2 (chỉ `core`, `scene` và cổng của chính nó); không tạo vòng (VK-43, VK-44). Nếu thiết kế buộc đổi SPEC hay SAD thì sửa trong cùng commit.
- [ ] 13. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết theo mẫu `.agents/templates/module-design.md`, dựa trên mã hiện nay (mục chuyển) và SPEC. Hợp đồng viết trước, rồi kế hoạch test, rồi bảng phủ. Việc chọn giữa hai cách thiết kế ngang nhau được ghi thành `D-nnn`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/qa.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.
