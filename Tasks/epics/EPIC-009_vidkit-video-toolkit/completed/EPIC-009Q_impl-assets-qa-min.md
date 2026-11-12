# EPIC-009Q — Cài đặt phần tối thiểu của `assets` và `qa` cho mốc 1

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** M — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009N

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm tìm font, nạp ảnh (màu nền, giới hạn 50 MiB) và lint tĩnh (đứng yên, thiếu nguồn, chồng chữ). Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-08, VK-15, VK-16, VK-18, VK-19, VK-28 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của assets, qa tối thiểu được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm tìm font, nạp ảnh (màu nền, giới hạn 50 MiB) và lint tĩnh (đứng yên, thiếu nguồn, chồng chữ). (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/assets/, qa/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## 6. Verification (kết quả)
Bốn tầng trên Linux: 62 đơn vị, 176 mô-đun, 15 tích hợp, 6 hồi quy, đều xanh; `check_docs.py` xanh. Đã cài: năm quy tắc lint bật được (`StillnessRule`, `SourceLineRule`, `TextOverlapRule`, `TransitionFloorRule`, `UnknownLayerRule`), siêu dữ liệu `moving`, `known`, `bounds(t, ctx, size)`, `min_luma`; sổ tài sản `MarkdownAssetRegister` (VK-20; sổ của video 07 đọc và kiểm sạch); `FileFontSource` có tham số thư mục; thiết kế `assets.md`, `qa.md` v0.1 (bốn sơ đồ Mermaid đã kiểm). VK-15, VK-20, VK-28 ra khỏi `PENDING`. Chưa chạy trên Windows.

## Notes (written when done)
- **Rà soát độc lập (D-070):** tác nhân mới, cùng loại mô hình, 38 đột biến. Không chặn; 10 mục cần sửa; đã sửa hết (chi tiết ở `qa.md` mục 11): sổ tài sản không còn bỏ sót hàng, va chạm tiền tố ID, từ "bỏ" khớp quá rộng, chữ ngắn bị sót, đứng yên đúng ngưỡng báo sai do số thực, khoảng không bị cắt ở độ dài video, cắt cứng báo nhầm sàn sáng. Mọi đột biến sống sót đã có test riêng và được thử lại: bị bắt hết trừ một đột biến tương đương.
- **Chưa làm (ghi ở `qa.md` mục 10):** thẻ chữ chưa khai `bounds` (thẻ có thể chồng chữ mà lint chưa thấy); chuỗi lồng chuỗi chưa duyệt cho quy tắc sàn sáng; chồng chữ chỉ lấy mẫu, chưa tính chính xác; `editor_brief.py` và `MarkdownAssetRegister` kiểm cùng một luật ở hai nơi (EPIC-009U); `ImageStore` chưa giữ ảnh đã nạp (VK-19 vế sau).
- Một lượt rà soát cùng loại mô hình, chưa phải kiểm tra độc lập thật.
