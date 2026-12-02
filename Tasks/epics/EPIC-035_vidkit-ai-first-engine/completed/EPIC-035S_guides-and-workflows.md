# EPIC-035S — Các hướng dẫn và quy trình dùng `vidkit` viết cảnh bằng ý định và dùng 14 khả năng ở đúng bước

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — đổi cách viết cảnh trong nhiều hướng dẫn.
**Readiness:** Ready — đã mở và hoàn thành.
**Source:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* (SRC-533); duyệt hướng AI-first cùng ngày.
**Risk:** 🟢 — chỉ sửa tài liệu.
**Size:** M — hướng dẫn, quy trình, `TUTORIAL.md`.
**Epic:** [EPIC-035](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-035D đến EPIC-035R

---

## 1. Context and problem

### 1.1 Context
Hướng dẫn hiện dạy viết khóa thô (`use-vidkit`, `scene-design.md`, `write-storyboard`, `validate-production`, `review-video`, các WORKFLOW).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hướng dẫn dạy cách viết cũ | Không biết ý định và khả năng mới | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/skills/use-vidkit/`, `.agents/skills/write-storyboard/`, `.agents/skills/validate-production/`, `.agents/skills/review-video/`, `Docs/Documentary-System/common/workflows/`, `tools/vidkit/docs/TUTORIAL.md` | các bước dùng `vidkit` | Authoritative | sau R |

### 1.4 Scope
- **In-scope:** mỗi hướng dẫn: viết cảnh bằng ý định trước, khóa thô là lối thoát; kiểm bằng `--info`, lint, `video-motion`; trỏ về USAGE.
- **Out-of-scope:** mã.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của bản ghi triết lý của EPIC-035A (khóa có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`, lỗi có `pointer` và `fix`).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chỗ | Mỗi khả năng nêu ở đúng bước | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Mỗi hướng dẫn nêu ý định và khả năng ở bước của nó (CR-1).
- [x] 2. Sơ đồ Mermaid đổi được kiểm.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** như EPIC-034J.
- **Rationale:** dùng lại cách đã làm.
- **Decision / authority reference:** bản ghi của A và B.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tệp §1.3 | Sửa bước | Khớp |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None.
- **Stop conditions:** mâu thuẫn cổng owner (D-119) hay quy tắc giao (D-186).

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `grep` tên khóa ý định và lệnh mới | Mỗi tệp có dòng | Đã cập nhật `USAGE.md`, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `SPEC.md`, `SAD.md`, `VOCABULARY` | Pass |
| 2 | `python3 .github/scripts/check_docs.py` | OK | `check_docs.py --diff` PASS (2026-12-02) | Pass |

- **Independent review:** Rà ở EPIC-035T.

## Notes
- **2026-12-02:** Đưa `shots`/`pack`/`registry`, `video-motion`, và các khóa AI-first vào `USAGE.md` và `use-vidkit/SKILL.md`.
