# EPIC-009Q — Cài đặt phần tối thiểu của `assets` và `qa` cho mốc 1

**Status:** 🟡 In progress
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
- [ ] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của assets, qa tối thiểu được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm tìm font, nạp ảnh (màu nền, giới hạn 50 MiB) và lint tĩnh (đứng yên, thiếu nguồn, chồng chữ). (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/assets/, qa/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12. **Đã có:** `qa`: năm quy tắc lint bật được (`StillnessRule` VK-15, `SourceLineRule` thấy cả cảnh nối tiếp VK-16, `TextOverlapRule` VK-08 gồm dải phụ đề, `TransitionFloorRule` sàn độ sáng, `UnknownLayerRule`), siêu dữ liệu `moving`, `known`, `bounds(t, ctx, size)`, `min_luma`; `assets`: sổ tài sản `MarkdownAssetRegister` (VK-20; sổ của video 07 đọc và kiểm sạch), `FileFontSource` có tham số thư mục; thiết kế `assets.md`, `qa.md` v0.1 (bốn sơ đồ Mermaid đã kiểm); VK-15, VK-20, VK-28 ra khỏi `PENDING`. Bốn tầng xanh: 62 đơn vị, 163 mô-đun, 15 tích hợp, 6 hồi quy. **Việc kế tiếp:** rà soát độc lập cho nhóm Q (D-070), sửa, ghi Notes, đóng task; sau đó EPIC-009R (chuyển video 07, VK-30).
