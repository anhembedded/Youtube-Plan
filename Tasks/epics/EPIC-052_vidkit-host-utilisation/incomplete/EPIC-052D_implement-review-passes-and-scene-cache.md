# EPIC-052D — Hậu kiểm ít tốn hơn, đệm cảnh vừa với video dài

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — kết quả đo phải giữ nguyên trong khi đổi cách chạy ffmpeg
**Readiness:** Draft — chờ `EPIC-052B` chọn cách chạy các lượt đo và cách đặt trần đệm
**Source:** Owner, chat 2026-12-16: *"tạo epic push, tui sẽ làm sau"*, sau khi đọc bản soát hiệu năng
**Risk:** 🟢 — kết quả hậu kiểm so được bằng máy
**Size:** S — hai tệp mã, lựa chọn dòng lệnh và test
**Epic:** [EPIC-052](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md)

---

## 1. Context and problem

### 1.1 Context
Xem [bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3, `PF-6` và `PF-7`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-4, PRB-5 | Như [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md) §1.2 | Như trên | C3 |

### 1.3 Required inputs
`EPIC-052B` điền khi chốt thiết kế.

### 1.4 Scope
- **In-scope:** `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`, `tools/vidkit/vidkit/media/impl/ffv1_segment_store.py`, lựa chọn `--scene-cache-gb`, test.
- **Out-of-scope:** ngưỡng của các phép kiểm, tờ ảnh đối chiếu.
- **Invariants to preserve:** mọi dòng hậu kiểm cho cùng giá trị và cùng kết luận như trước; không xóa tệp `.part` mà một bản dựng khác đang ghi.

## 2. Evaluation criteria (CR-1, CR-2...)
Như [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md) §2.

## 3. Acceptance criteria
- [ ] 1. Bước 4 của `video-make VP-040_en` nhanh hơn 23,0 s, theo mục tiêu `EPIC-052B` đặt (C3).
- [ ] 2. Mọi dòng hậu kiểm của `VP-040_en` giữ nguyên giá trị (AC3).
- [ ] 3. Dựng `VP-039_en` hai lần liền không sửa gì: lần hai lấy 63/63 cảnh từ đệm, hoặc lệnh báo trước khi ổ đĩa không đủ chỗ (C3).
- [ ] 4. Tệp `.mkv.part` bỏ dở được dọn, có test (C3).

## 4. Approach

### 4.1 Selected solution
Chưa chốt: lấy từ `EPIC-052B`.

### 4.2 Execution plan
`EPIC-052B` điền.

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** `EPIC-052B` điền.
- **Stop conditions:** một dòng hậu kiểm đổi giá trị.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/impl/` | Theo thiết kế của `EPIC-052B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 đến 4 | `EPIC-052B` điền lệnh đo và lệnh test | Như mục 3 | Not done | Not done |

- **Independent review:** Pending fresh reviewer context, ở [EPIC-052F](EPIC-052F_independent-review-and-remeasure.md).

## Notes (written when done)
Not done.
