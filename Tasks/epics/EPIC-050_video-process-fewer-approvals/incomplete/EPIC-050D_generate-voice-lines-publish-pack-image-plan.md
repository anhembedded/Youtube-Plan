# EPIC-050D — Tự sinh danh sách câu thoại, khung Publish-Pack và kế hoạch số tờ ảnh từ kịch bản

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High — quyết định cách kịch bản đưa ra cảnh, câu thoại và hình
**Readiness:** Draft — chưa đủ điều kiện sẵn sàng: cần chốt ngưỡng đo và đầu vào chính xác trước khi giao làm
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — khung sinh sai bị owner dán nhầm
**Size:** L
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Danh sách câu thoại, Publish-Pack và số tờ ảnh đang viết tay từng video. [PRO-023](../../../proposal/PRO-023.md) §4 và [quy ước hình](../../../../Docs/Resources/Images/README.md) §1b muốn tự sinh từ kịch bản (`AC3`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Danh sách câu thoại viết tay dễ lệch kịch bản | Hai nơi chứa cùng một văn bản | `AC2` |
| PRB-2 | Publish-Pack phải viết lại mỗi video | Chưa có khung tự điền | `AC2` |
| PRB-3 | Số tờ ảnh tính tay | Quy tắc §1b chưa thành công cụ | `AC2` |

## 3. Acceptance criteria
- [x] 1. `AC3`: một thiết kế (bản nháp) nêu đầu vào từ kịch bản, đầu ra và phần owner phải điền, với ba phương án so sánh.
- [ ] 2. `AC3`: owner duyệt thiết kế trước khi viết mã.
- [x] 3. Có ví dụ sinh thử từ kịch bản S1 của Aladdin và so với bản viết tay (`AC3`).

## Resume
- **Last verified:** 2026-12-15: bản nháp thiết kế ở [Script-Derived-Files](../../../../Docs/Resources/Script-Derived-Files/README.md) với ba phương án và khuyến nghị A. Ví dụ sinh thử từ S1 của Aladdin: 22 câu, 1.493 ký tự, trùng 22 trên 22 với bản viết tay; số tờ ảnh tính ra 1 tờ, đúng với số đã làm. Chưa sinh thử Publish-Pack.
- **Unchecked criteria:** tiêu chí 2 (owner duyệt thiết kế).
- **Blocker:** chờ owner chọn phương án A, B hoặc C; chưa viết mã.
- **Next action:** sau khi owner duyệt, viết hợp đồng thực thi (việc `Execution` mới, DoR-1..7) cho phương án đã chọn.
