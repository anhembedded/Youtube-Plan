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
- [x] 1. `AC2`: lệnh kiểm báo tệp giọng có tiếng ngân đầu câu (đỉnh ngắn rồi im) và cắt đến hết tiếng ngân, giữ phần còn lại nguyên.
- [x] 2. `AC2`: trên 22 tệp của video Aladdin, kết quả giống bản cắt tay (cắt đến hết tiếng ngân, 140 đến 230 ms) và không tệp nào mất âm đầu câu.
- [x] 3. Có kiểm thử đơn vị với tệp tổng hợp có và không có tiếng ngân (`AC2`).

## Resume
- **Last verified:** 2026-12-15: lệnh `video-voice-trim` (VK-181). Trên 22 tệp gốc của video Aladdin phát hiện đủ 22 (hớ 50 đến 140 ms, một tệp đến 230 ms), kết quả cắt khác bản cắt tay dưới 60 ms ở cả 22 tệp. Trên 22 tệp đã cắt tay có 2 tệp bị báo nhầm, nên lệnh chỉ cắt khi từ một nửa số tệp có dấu hiệu (hoặc `--force`). 8 kiểm thử mới qua; cả nhóm `audio` qua. Đây là tự kiểm, chưa có rà soát độc lập (D-041). Không nghe lại từng tệp sau khi cắt: chỉ so độ dài với bản cắt tay đã được chủ kênh nghe ("nghe ổn đấy").
- **Unchecked criteria:** không.
- **Blocker:** mã và kiểm thử đã xong nhưng hợp đồng việc còn `Draft`, nên chưa thể ghi Done; cần điền DoR-1..7 và bảng kiểm chứng (mã làm trước theo yêu cầu của chủ kênh).
- **Next action:** viết bảng kiểm chứng, nâng `Ready`, rồi đóng; khi có video mới, chạy dry-run trước.
