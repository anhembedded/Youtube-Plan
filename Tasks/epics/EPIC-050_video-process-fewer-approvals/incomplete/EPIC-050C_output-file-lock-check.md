# EPIC-050C — Báo sớm khi tệp xuất đang bị chương trình khác mở

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — một kiểm trước khi ghi
**Readiness:** Draft — chưa đủ điều kiện sẵn sàng: cần chốt ngưỡng đo và đầu vào chính xác trước khi giao làm
**Source:** [PRO-023](../../../proposal/PRO-023.md) §4, duyệt bởi [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)
**Risk:** 🟢 — kiểm sai có thể chặn nhầm
**Size:** S
**Epic:** [EPIC-050](../README.md)
**Gate:** Implement
**Depends on:** [D-227](../../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md)

---

## 1. Context and problem
Lệnh dựng báo lỗi `WinError 32` sau khi đã chạy hơn một phút khi tệp `.mkv` đang mở trong trình phát, và đã xóa manifest cũ (hai lần ở video Aladdin). Cần báo ngay từ đầu lệnh (`AC2`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi chỉ lộ sau khi dựng xong phần nặng | Kiểm quyền ghi tệp xuất không có ở đầu lệnh | `AC2` |
| PRB-2 | Manifest cũ bị xóa trước khi lỗi lộ ra | Thứ tự bước ghi | `AC2` |

## 3. Acceptance criteria
- [x] 1. `AC2`: `video-make` kiểm ngay ở đầu lệnh việc ghi được vào tệp xuất; nếu không, thoát với thông báo nêu tên tệp và việc phải làm (đóng trình phát).
- [x] 2. `AC2`: khi lỗi xảy ra, manifest cũ vẫn còn nguyên.
- [x] 3. Có kiểm thử đơn vị cho trường hợp tệp bị khóa (`AC2`).

## Resume
- **Last verified:** 2026-12-15: `FileOutputWriteProbe` và kiểm ở đầu `video-make` (VK-180); 5 kiểm thử qua, gồm ca khóa tệp thật trên Windows (`tests/unit/project/test_output_write_probe.py`, `tests/module/project/test_output_lock.py`). Đây là tự kiểm, chưa có rà soát độc lập (D-041).
- **Unchecked criteria:** không; còn chờ lần dựng thật kế tiếp với trình phát đang mở để thấy thông báo trên màn hình.
- **Blocker:** mã và kiểm thử đã xong nhưng hợp đồng việc còn `Draft`, nên chưa thể ghi Done; cần điền DoR-1..7 và bảng kiểm chứng (mã làm trước theo yêu cầu của chủ kênh).
- **Next action:** viết bảng kiểm chứng cho hợp đồng, nâng `Ready`, rồi đóng.
