# EPIC-036P — Các hướng dẫn dùng `vidkit` nêu 13 khả năng mới ở đúng bước

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — sửa nhiều hướng dẫn.
**Readiness:** Ready
**Source:** Owner, chat 2026-12-02: *"mở epic mới EPIC-036 đi, viet task hợp lý."* (SRC-542); chỉ tính năng của app dựng, không lấn sang việc của kênh.
**Risk:** 🟢 — chỉ sửa tài liệu.
**Size:** M — hướng dẫn, `TUTORIAL.md`.
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-036C đến EPIC-036O

---

## 1. Context and problem

### 1.1 Context
Hướng dẫn hiện chưa biết các khả năng mới.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Hướng dẫn không biết khả năng mới | Mới thêm | README epic §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `.agents/skills/use-vidkit/`, `.agents/skills/write-storyboard/`, `.agents/skills/validate-production/`, `Docs/Documentary-System/common/workflows/`, `tools/vidkit/docs/TUTORIAL.md` | các bước dùng `vidkit` | Authoritative | sau O |

### 1.4 Scope
- **In-scope:** mỗi hướng dẫn nêu khả năng ở bước của nó, viết bằng ý định, trỏ về USAGE.
- **Out-of-scope:** mã.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, giá trị đông cứng trong `models/` chỉ khi có trong `DATA_ALLOWLIST` (owner duyệt); chỉ `project` ghép lớp cài đặt; `core`, `scene`, `fx` thuần và không biết kênh (D-076); không thêm gói bên thứ ba (cần owner duyệt); khung `--json` chỉ thêm khóa (D-179); ảnh vàng không đổi trừ khi lý do ghi ở `GOLDEN.md`; test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; năm nguyên tắc AI-first của D-196 và §10 quy tắc mã (khóa ý định có kiểu và mặc định từ gói, khả năng hiện trong `--info`/lint/`video-motion`/`--compare`, lỗi có `pointer` và `fix`); dùng lại module `intent` và các khả năng của EPIC-035, không làm bản thứ hai.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chỗ | Mỗi khả năng nêu ở đúng bước | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Mỗi hướng dẫn nêu khả năng ở bước của nó (CR-1).
- [x] 2. Sơ đồ Mermaid đổi được kiểm.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** như EPIC-035S.
- **Rationale:** dùng lại cách đã làm.
- **Decision / authority reference:** bản ghi của EPIC-036A.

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
| 1 | `grep` tên khóa mới | Mỗi tệp có dòng | hướng dẫn use-vidkit nêu track, react, dither, --alpha, video-proxy ở mục AI-first, còn 15.050 byte trong giới hạn 15 KB | Đạt |
| 2 | `git diff --stat` rồi `grep -c mermaid` trên tệp đã đổi | Không khối nào đổi, không cần kiểm lại | Sáu tệp đổi (use-vidkit, write-storyboard, validate-production, workflow 06 và 08, TUTORIAL) không có khối Mermaid bị sửa | Đạt |

- **Independent review:** Rà ở EPIC-036Q.

## Notes
Chỉ thêm đoạn ngắn tại bước dùng; chi tiết khóa nằm ở USAGE, không chép lại.
