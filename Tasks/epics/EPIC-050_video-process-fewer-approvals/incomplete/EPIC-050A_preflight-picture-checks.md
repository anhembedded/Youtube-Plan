# EPIC-050A — Kiểm hình trước khi dựng: trùng, thiếu, chưa đăng ký, thiếu chú thích hình AI

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — quy tắc rõ nhưng phải khớp với cách vidkit đọc bố cục
**Readiness:** Draft — chưa đủ điều kiện sẵn sàng: cần chốt ngưỡng đo và đầu vào chính xác trước khi giao làm
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — kiểm quá chặt có thể chặn video hợp lệ
**Size:** M
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Ở video Aladdin của AMN-16, owner thấy hình trùng và thiếu sau khi xem bản dựng; máy chỉ báo thiếu mục đăng ký tài sản. Cần kiểm trước khi dựng và báo ngay (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cùng một hình xuất hiện ở nhiều cảnh mà không ai chủ ý | Không có quy tắc kiểm trùng trong bước dựng | `AC2` |
| PRB-2 | Cảnh không có hình đúng nội dung và bị thay hình tạm | Không so danh sách cảnh của kịch bản với hình đã dùng | `AC2` |
| PRB-3 | Hình AI thiếu chú thích "Minh họa do AI vẽ" | Chú thích viết tay, không kiểm | `AC2` |

## 3. Acceptance criteria
- [ ] 1. `AC2`: kiểm báo hình dùng lặp quá số lần cho phép của một ngách (số lần đặt trong gói ngách) và nêu cảnh nào.
- [ ] 2. `AC2`: kiểm báo cảnh của kịch bản không có hình hoặc có hình chưa đăng ký.
- [ ] 3. `AC2`: kiểm báo mọi hình AI (theo dòng đăng ký) thiếu dòng chú thích trên màn hình.
- [ ] 4. Có kiểm thử đơn vị cho từng kiểm trên bố cục của video Aladdin (`AC2`).

## Resume
- **Last verified:** 2026-12-15: lập bản nháp, chưa làm.
- **Unchecked criteria:** tất cả.
- **Blocker:** chưa viết đủ hợp đồng việc (đầu vào, phạm vi, ngưỡng); mã theo [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md).
- **Next action:** viết hợp đồng việc: xác định chỗ trong vidkit đọc bố cục và đăng ký tài sản, ngưỡng lặp mặc định, rồi đưa lên `Ready`.
