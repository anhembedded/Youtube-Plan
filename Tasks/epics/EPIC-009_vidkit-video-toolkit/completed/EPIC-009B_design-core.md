# EPIC-009B — Thiết kế mô-đun `core`: hình học, camera, nội suy, ghép lớp, chữ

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
- [x] 1. Hợp đồng `Rect`, `Affine` (ghép, nghịch đảo, áp lên ảnh bằng tham số số thực, lọc bicubic) và bảo đảm không làm tròn vị trí giữa các khung (VK-04).
- [x] 2. Hợp đồng `Camera` (các khóa thời gian, nội suy, hộp mục tiêu về vị trí tiêu điểm) dùng chung cho mọi lớp cần thẳng hàng (VK-06).
- [x] 3. Hợp đồng easing, nội suy có kẹp và chuyển động lò xo (VK-09).
- [x] 4. Hợp đồng `Canvas`: ghép lớp có độ trong suốt không để lỗ, khoảng đệm theo màu nền ảnh (VK-05, VK-07).
- [x] 5. Hợp đồng chữ: kiểu chữ, đo, xuống dòng, viền, vẽ trên lớp trong suốt; cổng `FontSource` do `core` khai báo (cài đặt ở `assets`).
- [x] 6. Tệp `tools/vidkit/docs/modules/core.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [x] 7. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [x] 8. Mỗi yêu cầu VK-04, VK-05, VK-06, VK-07, VK-09, VK-12 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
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
| `tools/vidkit/docs/modules/core.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Notes (written when done)
- **Kết quả:** [`tools/vidkit/docs/modules/core.md`](../../../../tools/vidkit/docs/modules/core.md) v0.3: hợp đồng `Span`, `Rect`, `Transform` (có `map_rect`, `rotate`), `Canvas` (có `paste`), chữ (`TextStyle`, `TextShadow`, `wrap`, `measure`, `render_lines`, `ink_bounds`), easing và nội suy (kẹp ở easing, không kẹp ở `blend`), camera (`CropPlanner` theo `rect_of` cũ, `FixedPointCropPath` nội suy vùng cắt đã kẹp, `ImageCamera`, `PlannedCameraFactory`, `PaddedLanczosSampler`), `Registry`; kế hoạch test bốn tầng với tên test (đã có hay sẽ thêm); bảng chuyển từ `render_lib.py`.
- **Rà soát độc lập (D-070), hai lượt, mỗi lượt một agent mới (cùng loại mô hình với người viết):** lượt 1: 2 chặn, 11 cần sửa, 6 nhỏ; lượt 2: 1 chặn, 17 cần sửa, 8 nhỏ. Tất cả đã sửa ở v0.3. **Hết hai vòng nên không có lượt ba**: các sửa của lượt 2 chưa được xác nhận độc lập; owner xem ở EPIC-009L. Lượt 2 đã so số thuật toán camera với `move` cũ: hiệu lớn nhất bằng 0 trên bốn bộ khóa.
- **Điều rà soát đã sửa đáng kể:** (1) nội suy hộp rồi kẹp tạo nếp gấp ở mép (lệch khoảng 135 điểm ảnh giữa đường) nên đổi sang nội suy vùng cắt đã kẹp; (2) quyết định bỏ bản sao ảnh có lề của `_show` là sai và được đổi lại, nhưng lề phải là hàm thuần của yêu cầu để khung không phụ thuộc thứ tự dựng; (3) `Affine.warp` vẫn có giới hạn lọc (hệ số 0,55 đến 0,9) và mép nhị phân, nên không dùng cho ảnh nền camera.
- **Kèm theo:** CONTRACTS và D-074 cập nhật cho các cổng và phương thức mới.
- **Giới hạn:** mọi mục "đích" chưa có mã và chưa có test; hiệu năng và bộ nhớ chưa đo.
- **Việc kế tiếp:** EPIC-009C (thiết kế `scene`).
