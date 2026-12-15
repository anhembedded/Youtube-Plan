# EPIC-050B — Phát hiện và cắt tiếng ngân đầu câu của tệp giọng

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — đo từ 22 tệp thật, cần chống cắt nhầm phụ âm đầu
**Readiness:** Draft — chưa đủ điều kiện sẵn sàng: cần chốt ngưỡng đo và đầu vào chính xác trước khi giao làm
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟡 — cắt sâu quá làm mất âm đầu câu
**Size:** M
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Cả 22 tệp giọng của video Aladdin có tiếng ngân khoảng 100 ms ở mốc 50 ms, rồi im 150 đến 400 ms, owner nghe thành tiếng "hớ" (đo 2026-12-15). Trợ lý cắt tay bằng đoạn mã tạm; cần đưa vào vidkit để không còn lỗi này ở video sau (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tiếng ngân đầu câu lọt tới bản dựng | Bộ nhân bản giọng tạo ra, không bước nào kiểm | `AC2` |
| PRB-2 | Cắt tay dễ cắt nhầm phụ âm đầu câu như "Một" hay "Các" | Ngưỡng độ ồn chưa chuẩn hóa | `AC2` |

## 3. Acceptance criteria
- [ ] 1. `AC2`: lệnh kiểm báo tệp giọng có tiếng ngân đầu câu (đỉnh ngắn rồi im) và cắt đến hết tiếng ngân, giữ phần còn lại nguyên.
- [ ] 2. `AC2`: trên 22 tệp của video Aladdin, kết quả giống bản cắt tay (cắt đến hết tiếng ngân, 140 đến 230 ms) và không tệp nào mất âm đầu câu.
- [ ] 3. Có kiểm thử đơn vị với tệp tổng hợp có và không có tiếng ngân (`AC2`).

## Resume
- **Last verified:** 2026-12-15: lập bản nháp, chưa làm.
- **Unchecked criteria:** tất cả.
- **Blocker:** chưa viết đủ hợp đồng việc (đầu vào, phạm vi, ngưỡng); mã theo [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md).
- **Next action:** viết hợp đồng việc từ số đo ở [Resume của 049C](../../EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) và đoạn mã cắt tạm, rồi đưa lên `Ready`.
