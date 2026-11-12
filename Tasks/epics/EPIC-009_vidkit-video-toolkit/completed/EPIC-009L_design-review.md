# EPIC-009L — Rà soát chéo thiết kế mười mô-đun và xin owner duyệt

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — thiết kế sai làm lệch mọi mô-đun dùng nó
**Size:** M — một tài liệu thiết kế có hợp đồng và kế hoạch test
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009R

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
- [x] 1. Chỉ mục `modules/README.md` liệt kê mười thiết kế, phiên bản và trạng thái.
- [x] 2. Rà soát chéo bằng cách đọc: mọi cổng được khai báo đúng một lần và có bên cài đặt; không có vòng phụ thuộc; kiểu dùng chung khớp CONTRACTS; ghi từng phát hiện và cách sửa.
- [x] 3. Mọi `VK-nn` mức bắt buộc và nên có của SPEC xuất hiện ở ít nhất một bảng phủ yêu cầu; yêu cầu nào chưa ai nhận thì liệt kê và gán (VK-46).
- [x] 4. Việc rà soát do một lượt đọc riêng thực hiện, không phải lượt viết thiết kế (hiến pháp: không tự kiểm việc của mình); ghi ai và khi nào.
- [x] 5. Owner xem bộ thiết kế (các lượt rà soát từng mô-đun đã xong ở các task B đến K) và ghi lời duyệt hoặc yêu cầu sửa vào `Docs/README.md` §3; việc này chỉ kiểm chỗ giao nhau giữa các mô-đun, không chặn việc cài đặt mô-đun đã được rà soát (D-071).
- [x] 6. Tệp `tools/vidkit/docs/modules/README.md` theo mẫu `.agents/templates/module-design.md`, đủ chín mục, không còn ngoặc chưa điền.
- [x] 7. Mỗi kiểu, cổng `Protocol`, lớp và hàm công khai có ký hiệu, tiền điều kiện, hậu điều kiện, bất biến, lỗi ném ra và đơn vị (hợp đồng, không có thân hàm).
- [x] 8. Mỗi yêu cầu VK-43, VK-44, VK-46, VK-47 được ánh xạ tới một mục hợp đồng và một ca kiểm có tên ở bảng phủ yêu cầu (quy tắc mã §3 mục 3, VK-46).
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
| `tools/vidkit/docs/modules/README.md` | thiết kế mô-đun có hợp đồng |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`).

## 6. Verification (kết quả)
Rà soát chéo bằng một lượt đọc riêng (tác nhân mới, ngữ cảnh riêng, cùng loại mô hình, owner chấp nhận ở D-082) đối chiếu mười thiết kế với mã: mọi cổng khai báo đúng một lần và có bên cài đặt; không vòng phụ thuộc; chiều phụ thuộc của SAD, test và mã khớp nhau; bốn test mức chạy xanh (92, 295, 34, 9). Owner duyệt bộ thiết kế: *"EPIC-009L: duyệt"* (chat, 2026-11-12), ghi ở `Docs/README.md` §3.

## Notes (written when done)
- **Phát hiện và sửa (không chặn):** các thiết kế viết trước mã còn dấu "đích" và "(sẽ thêm)" dù mã đã có (core, scene, CONTRACTS, SAD): đã bỏ dấu, đổi tên test theo tên thật, thêm hàng cho `Effect`, `SoundMixer`, `SoundCue`, `Loudness`; bảng "Dùng" của SAD §4 sửa theo chiều phụ thuộc thật (`media` nhập `render`, `qa`, `audio`; `assets` nhập `niche`; `audio`, `render`, `qa` chỉ nhập `core`/`scene`); `Cue` ở `audio` (không ở `core`); cây lỗi có `SceneError`, `RenderError`, `AudioError`; số hiệu ứng (15 trong danh mục, 14 trong `fx`); chỉ mục `modules/README.md` đúng phiên bản; VK-25, VK-40, VK-41, VK-45, VK-46 được gán chỗ phủ; VK-17 gán cho `niche`.
- **Chưa làm, theo dõi:** `Layer.span` vẫn là bộ đôi trong khi SAD §5 và CONTRACTS §2 viết kiểu `Span` (giữ bộ đôi, cần quyết định nếu muốn đổi); chỉ mục cổng đầy đủ của CONTRACTS §5.2 không chép (mỗi mô-đun liệt kê cổng ở mục 3); mẫu `.agents/templates/module-design.md` chưa có mục "Sơ đồ" mà chín thiết kế đã thêm và còn ghi `Protocol` thay cho `abc.ABC` (D-072); một số cổng nhỏ chỉ được nêu qua bên cài đặt (`SubtitleReader`, `TrackWriter`, `ManifestWriter`, `LayerFactory`...); tiêu chí 13 nên trích D-072.
- Một lượt rà soát cùng loại mô hình (owner chấp nhận ở D-082).
