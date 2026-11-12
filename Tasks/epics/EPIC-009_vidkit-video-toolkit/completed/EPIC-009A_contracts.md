# EPIC-009A — Hợp đồng chung của vidkit: kiểu dùng chung, mô hình thời gian, ngữ cảnh `ctx`, mô hình lỗi, quy ước cổng và sổ đăng ký

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009Z

---

## 1. Context and problem

### 1.1 Context
Mọi mô-đun nhắc cùng một vài khái niệm (khung, thời gian, ngữ cảnh, lỗi). Nếu mỗi thiết kế mô-đun tự định nghĩa thì sẽ lệch nhau, nên chốt chúng một lần trước. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hợp đồng của mô-đun chưa được viết ra nên mô-đun khác và test không có chỗ dựa | Mỗi thiết kế tự định nghĩa kiểu và lỗi, hoặc bỏ sót ranh giới | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-01, VK-03, VK-04, VK-05, VK-42, VK-44 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Chốt quy ước toàn bộ mô-đun dùng chung: hệ tọa độ (gốc, chiều y, tâm điểm ảnh), đơn vị (giây số thực, điểm ảnh, dB, LUFS), kiểu ảnh khung (RGBA của Pillow) và quy ước alpha (thẳng hay nhân trước), màu sRGB 8 bit.
- [x] 2. Chốt mô hình thời gian: khung `i` ứng với `t = i / fps`; quy tắc làm tròn thời lượng cảnh ra số khung nguyên; mốc cảnh lấy từ phụ đề.
- [x] 3. Chốt `ctx`: các trường, ai tạo, ai đọc, bất biến (không trạng thái toàn cục, VK-44).
- [x] 4. Chốt cây lỗi `VidkitError`: mỗi lỗi mang tệp, cảnh, giây, cách sửa (VK-42), và danh sách lỗi gốc cho từng mô-đun.
- [x] 5. Chốt quy ước cổng và sổ đăng ký: đặt tên, nơi khai báo, đăng ký tường minh, bộ test hợp đồng cho mỗi cổng (VK-47); bảng chỉ mục mọi cổng và mô-đun khai báo nó.
- [x] 6. Chốt phiên bản giản đồ cho manifest và hồ sơ ngách, và quy tắc thay đổi phá vỡ.
- [x] 7. Tệp `tools/vidkit/docs/CONTRACTS.md` có các mục: quy ước, kiểu dùng chung, `Ctx`, cây lỗi, cổng và sổ đăng ký, giản đồ, quy tắc đổi hợp đồng, kế hoạch test, phủ yêu cầu, chuyển từ mã hiện nay, điều còn mở (mẫu `module-design.md` thích nghi cho tài liệu chung), không còn ngoặc chưa điền.
- [x] 8. Mỗi kiểu, lớp trừu tượng, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [x] 9. Mỗi yêu cầu VK-01, VK-03, VK-04, VK-05, VK-42, VK-44 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
- [x] 10. Kế hoạch test nêu ca kiểm cho cả bốn tầng (unit, module, integration, regression) và các đối tượng giả cần dùng, hoặc ghi rõ tầng nào không áp dụng và vì sao (VK-45).
- [x] 11. Bảng chuyển từ mã hiện nay nêu hàm nguồn trong `render_lib.py`, `segments.py` hay script cũ, hành vi phải giữ và lỗi cần tránh.
- [x] 12. Thiết kế phục vụ R-14 và R-19 (video dựng lại được, không phụ thuộc người dựng ngoài) và ràng buộc C1 qua D-067: mọi kiểu và cổng nêu trong thiết kế đều truy ngược được tới một `VK-nn`.
- [x] 13. Rà soát độc lập đã xong trước khi task Done: một lượt đọc riêng, không phải lượt viết thiết kế, đối chiếu SPEC, SAD, quy tắc mã và các hợp đồng đã có; mọi phát hiện chặn đã sửa; kết quả ghi ở mục nhật ký rà soát của tài liệu (D-070).
- [x] 14. Phụ thuộc khớp SAD §4 và quy tắc mã §2 (chỉ `core`, `scene` và cổng của chính nó); không tạo vòng (VK-43, VK-44). Nếu thiết kế buộc đổi SPEC hay SAD thì sửa trong cùng commit.
- [x] 15. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Viết theo mẫu `.agents/templates/module-design.md`, dựa trên mã hiện nay (mục chuyển) và SPEC. Hợp đồng viết trước, rồi kế hoạch test, rồi bảng phủ. Việc chọn giữa hai cách thiết kế ngang nhau được ghi thành `D-nnn`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/CONTRACTS.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Notes (written when done)
- **Kết quả:** [`tools/vidkit/docs/CONTRACTS.md`](../../../../tools/vidkit/docs/CONTRACTS.md) v0.3: quy ước, mô hình thời gian (hai hệ thời gian, độ lệch bằng số khung nguyên, làm tròn, khoảng nửa mở), kiểu dùng chung và hợp đồng đích (`Span`, `Rect`), `Ctx`, cây lỗi có gốc theo mô-đun và danh sách chỗ lọt, chỉ mục 20 cổng cùng hợp đồng từng phương thức, hợp đồng đích của `Layer` và `TextRenderer`, sổ đăng ký theo thể hiện, giản đồ có phiên bản, quy tắc đổi hợp đồng, kế hoạch test, bảng chuyển từ mã cũ, điều còn mở.
- **Rà soát độc lập (D-070), hai lượt, mỗi lượt một agent mới (cùng loại mô hình với người viết):** lượt 1: 3 chặn, 13 cần sửa, 12 nhỏ; lượt 2: 2 chặn, 14 cần sửa, 11 nhỏ. Tất cả đã sửa ở v0.3. **Hết hai vòng nên không có lượt ba**: các sửa của lượt 2 chưa được xác nhận độc lập; owner xem ở EPIC-009L.
- **Kèm theo:** D-074 (các thay đổi hợp đồng: `Span`, `Rect`, sổ đăng ký, `Layer` mở rộng, `Ctx` tối giản, hai hệ thời gian); sửa SAD §4, §5, AD-6; sửa mã: `MicroPush` ném `VidkitError`, thêm `QaError`, manifest `vidkit-manifest.json` (tránh guard), `ProbeFactsChecker(expect_audio)`, bộ mã hóa xóa tệp dở khi ffmpeg trả mã khác 0 (nhánh này chưa có test chứng minh riêng vì ffmpeg không tạo tệp ở lỗi mà ta kích hoạt được), `LayerContract` đổi cho khớp.
- **Giới hạn:** các mục "hợp đồng đích" (Span, Rect, siêu dữ liệu của Layer, `TextRenderer.wrap` và `measure`, `Registry`) chưa có mã và chưa có test; mô hình thời gian chưa có test (ghi ở §8 là "sẽ thêm").
- **Việc kế tiếp:** EPIC-009B (thiết kế `core`).
