# EPIC-009C — Thiết kế mô-đun `scene`: cảnh, lớp, cảnh lồng, chuyển cảnh, sổ đăng ký

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009A

---

## 1. Context and problem

### 1.1 Context
Hiện cảnh là hàm đóng `scN(vo, d)` trả `f(t)`: dựng được nhưng không nhìn vào trong được để kiểm lỗi. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hợp đồng của mô-đun chưa được viết ra nên mô-đun khác và test không có chỗ dựa | Mỗi thiết kế tự định nghĩa kiểu và lỗi, hoặc bỏ sót ranh giới | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-01, VK-03, VK-10, VK-11, VK-14, VK-47 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Hợp đồng `Layer`: `span`, `bounds(t)`, `moving`, `source`, `min_luma`, `draw(canvas, t, ctx)`; nêu rõ trường nào bắt buộc với loại lớp nào (ảnh phải có `source`).
- [x] 2. Hợp đồng `Scene` (không trạng thái giữa các lần gọi `frame(t, ctx)`), `Composition`, `Sequence` (độ lệch, cảnh lồng) và `Timeline` (mốc lấy từ phụ đề).
- [x] 3. Hợp đồng `FnLayer` bọc hàm cũ và cách lint đánh dấu "mờ".
- [x] 4. Hợp đồng `Transition` (`blend(a, b, t)`) và sổ đăng ký tường minh (VK-14).
- [x] 5. Bộ test hợp đồng cho `Layer` và `Transition` chạy trên mọi triển khai đã đăng ký (VK-47).
- [x] 6. Tệp `tools/vidkit/docs/modules/scene.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [x] 7. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [x] 8. Mỗi yêu cầu VK-01, VK-03, VK-10, VK-11, VK-14, VK-47 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
- [x] 9. Kế hoạch test nêu ca kiểm cho cả bốn tầng (unit, module, integration, regression) và các đối tượng giả cần dùng, hoặc ghi rõ tầng nào không áp dụng và vì sao (VK-45).
- [x] 10. Bảng chuyển từ mã hiện nay nêu hàm nguồn trong `render_lib.py`, `segments.py` hay script cũ, hành vi phải giữ và lỗi cần tránh.
- [x] 11. Thiết kế phục vụ R-14 và R-19 (video dựng lại được, không phụ thuộc người dựng ngoài) và ràng buộc C1 qua D-067: mọi kiểu và cổng nêu trong thiết kế đều truy ngược được tới một `VK-nn`.
- [x] 12. Rà soát độc lập đã xong trước khi task Done: một lượt đọc riêng, không phải lượt viết thiết kế, đối chiếu SPEC, SAD, quy tắc mã và các hợp đồng đã có; mọi phát hiện chặn đã sửa; kết quả ghi ở mục 10 của thiết kế (D-070).
- [x] 13. Phụ thuộc khớp SAD §4 và quy tắc mã §2 (chỉ `core`, `scene` và cổng của chính nó); không tạo vòng (VK-43, VK-44). Nếu thiết kế buộc đổi SPEC hay SAD thì sửa trong cùng commit.
- [x] 14. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết theo mẫu `.agents/templates/module-design.md`, dựa trên mã hiện nay (mục chuyển) và SPEC. Hợp đồng viết trước, rồi kế hoạch test, rồi bảng phủ. Việc chọn giữa hai cách thiết kế ngang nhau được ghi thành `D-nnn`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/scene.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Notes (written when done)
- **Kết quả:** [`tools/vidkit/docs/modules/scene.md`](../../../../tools/vidkit/docs/modules/scene.md) v0.2: `Layer` (bảng thành phần đầy đủ), `Scene` (`placed_layers`), `SequentialScene` với `Join` (cắt cứng là 0 khung) và độ lệch bằng số khung nguyên, `Transition` với `Crossfade` và `DissolveLayer` (chuyển cảnh trong một cảnh, đúng cách mã cũ dùng), `Scheduler` (`PerSceneRounding` giữ phép cũ cho VK-30, `CumulativeBoundary` không trôi), `FnLayer`; sơ đồ Mermaid; kế hoạch test; bảng chuyển từ `render_lib.py`.
- **Rà soát độc lập (D-070):** một lượt (agent mới, cùng loại mô hình), 3 chặn, 9 cần sửa, 6 nhỏ; đã sửa ở v0.2. **Theo D-075 (owner đổi cách làm giữa chừng) không chạy lượt hai riêng cho thiết kế**; thiết kế và mã `scene` được rà soát cùng lúc ở EPIC-009O.
- **Điều đáng nhớ rà soát phát hiện:** `crossfade` cũ chỉ dùng trong một cảnh (video 07 nối cảnh bằng cắt cứng `ffmpeg concat`), nên cơ chế chồng giữa hai cảnh (`Join`) là tính năng mới; `u` của `DissolveLayer` liên tục theo `t`, khác `j/n` nguyên của `Join`; `tail` làm tròn hai lần và hằng ngầm `+0,6 s` của `align` ảnh hưởng VK-30.
- **Kèm theo:** CONTRACTS, SAD, core.md (cổng `FrameBlender`, sơ đồ), D-074 đồng bộ; Vocabulary §4 (thuật ngữ vidkit) và mục lục `tools/vidkit/docs/README.md`, `modules/README.md` (owner nhắc 2026-11-12).
- **Giới hạn:** mọi mục "đích" chưa có mã; số đo so với mã cũ mới làm bằng thử nghiệm của người rà soát.
- **Việc kế tiếp:** EPIC-009N (cài đặt `core` cùng thiết kế).
