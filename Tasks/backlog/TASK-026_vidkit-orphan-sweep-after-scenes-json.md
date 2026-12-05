# TASK-026 — Dọn mã mồ côi của vidkit sau khi gỡ đường `scenes.json`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — gỡ mã cần bằng chứng không còn nơi dùng, và giữ test truy vết xanh
**Readiness:** Draft — chưa liệt kê hết mã mồ côi bằng quét import
**Priority:** P3
**Board:** Dọn nhánh `scenes.json` còn trong bộ kiểm tra và các mô-đun mồ côi của vidkit.
**Source:** Việc còn lại của [EPIC-041G](../epics/EPIC-041_vidkit-timeline-json/completed/EPIC-041G_remove-scenes-json-path.md) (Owner, chat 2026-12-05: *"Okay, do all the tasks for me."*)
**Risk:** 🟢 — chỉ gỡ mã không còn lệnh nào gọi; test và quy tắc kiến trúc bắt lỗi
**Size:** M — nhiều tệp, mỗi tệp nhỏ
**Gate:** Implement
**Depends on:** EPIC-041G

---

## 1. Context and problem

### 1.1 Context
EPIC-041G gỡ đường dựng `scenes.json` khỏi các lệnh (D-213). Còn lại mã mà không lệnh nào gọi nữa nhưng vẫn nằm trong cây: chỉ test và `tests/fakes/scene_file_builder.py` dùng.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `file_project_checker`, `file_next_step_advisor`, `json_build_manifest` còn nhánh cho dự án không có timeline | Gỡ lệnh trước, nhánh phụ sau | D-213 |
| PRB-2 | Các bộ đọc kịch bản, bộ căn lời, đo nhịp, ước lượng phụ đề trong `audio` và `project` không còn lệnh gọi | Chỉ phục vụ đường cũ | D-213 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [SPEC.md](../../tools/vidkit/docs/SPEC.md) | mục "Gỡ đường `scenes.json`" | Authoritative | 2026-12-05 |
| [vidkit-code-rules.md](../../.agents/rules/vidkit-code-rules.md) | §1 đến §6 | Authoritative | 2026-12-05 |

### 1.4 Scope
- **In-scope:** gỡ nhánh không timeline trong ba tệp trên; gỡ mô-đun mồ côi sau khi quét import cho thấy chỉ test dùng; xóa hoặc chuyển test tương ứng; cập nhật `SPEC.md`, `PENDING`, `KNOWN_DEFECTS`.
- **Out-of-scope:** thêm tính năng; nối `shots` hay con trỏ lỗi vào timeline (việc riêng).
- **Invariants to preserve:** bốn mức test xanh; mỗi `VK-nn` mức `B` còn một test có tên; kiểm kiến trúc và `check_docs.py` sạch.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn mã trong `vidkit/` mà chỉ test dùng | quét import: 0 mô-đun | PRB-2 |
| CR-2 | Mọi nhánh `project.timeline` giả đã gỡ | `grep "if not project.timeline"` ở ba tệp: 0 | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Ba tệp không còn nhánh cho dự án không timeline (PRB-1, CR-2).
- [ ] 2. Mô-đun mồ côi đã gỡ cùng test của chúng, `VK-nn` bị ảnh hưởng đánh `X` trong `SPEC.md` (PRB-2, CR-1).
- [ ] 3. `python3 run_tests.py --full` và `check_docs.py` sạch.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** quét import, gỡ từng mô-đun, chạy test sau mỗi bước.
- **Rationale:** gỡ nhỏ, kiểm liên tục; D-213 đã quyết gỡ đường cũ.
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `file_project_checker.py`, `file_next_step_advisor.py`, `json_build_manifest.py` | gỡ nhánh `scenes.json` | test xanh |
| 2 | quét import `vidkit/audio`, `vidkit/project` | liệt kê mô-đun chỉ test dùng | danh sách |
| 3 | từng mô-đun trong danh sách | gỡ, sửa `__init__`, test, SPEC | test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** một `VK-nn` mức `B` mất hết test; một mô-đun hóa ra còn lệnh gọi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/`, `tools/vidkit/tests/`, `tools/vidkit/docs/SPEC.md` | gỡ mã mồ côi và cập nhật bảng yêu cầu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc ba tệp, chạy test module `project` | không còn nhánh, xanh | Not done | Not done |
| 2 | quét import, chạy test kiến trúc | 0 mô-đun mồ côi | Not done | Not done |
| 3 | `run_tests.py --full`, `check_docs.py` | sạch | Not done | Not done |

- **Independent review:** Pending fresh reviewer context.

## Notes (written when done)
—
