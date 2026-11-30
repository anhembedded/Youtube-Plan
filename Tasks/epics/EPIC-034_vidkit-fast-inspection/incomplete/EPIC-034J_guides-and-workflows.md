# EPIC-034J — Các hướng dẫn và quy trình dùng `vidkit` dùng bảy tính năng ở đúng bước

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — đổi quy trình của nhiều hướng dẫn theo bảng thiết kế cũ phải sửa của A.
**Readiness:** Draft — chờ A và các task C đến I.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ sửa tài liệu.
**Size:** M — sáu hướng dẫn, hai quy trình, `TUTORIAL.md`.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034C](EPIC-034C_environment-doctor.md) đến [EPIC-034I](EPIC-034I_run-time-estimate.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
Mỗi task C đến I đã thêm hàng của mình vào USAGE và hướng dẫn `use-vidkit`. Các hướng dẫn khác vẫn mô tả cách làm cũ: nhìn ảnh từng khung, kiểm âm thanh sau khi dựng, gặp lỗi môi trường giữa chừng. Owner yêu cầu các hướng dẫn dùng `vidkit` phải biết tính năng mới, và quy trình nào phải đổi vì tính năng mới thì sửa (SRC-530).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tính năng có mà không ai dùng | Quy trình trong các hướng dẫn vẫn theo cách cũ | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | bảng thiết kế cũ phải sửa | Authoritative | bản sau EPIC-034B |
| `.agents/skills/use-vidkit/SKILL.md`, `.agents/skills/use-vidkit/references/scene-design.md` | §2 các bước, §3 | Authoritative | `936f8664` |
| `.agents/skills/write-storyboard/SKILL.md`, `.agents/skills/review-video/SKILL.md`, `.agents/skills/validate-production/SKILL.md`, `.agents/skills/develop-vidkit/SKILL.md` | các bước nhắc lệnh `vidkit` | Authoritative | `936f8664` |
| `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md`, `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md`, `tools/vidkit/docs/TUTORIAL.md` | các bước dùng `vidkit` | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** sửa từng hàng của bảng thiết kế cũ phải sửa; đặt mỗi tính năng ở đúng bước (vẽ storyboard, kiểm bố cục, kiểm âm thanh, rà video, phát triển `vidkit`); sơ đồ Mermaid nào đổi thì kiểm lại.
- **Out-of-scope:** mã `vidkit`.
- **Invariants to preserve:** mỗi hướng dẫn trỏ về USAGE thay vì chép cú pháp lệnh; cổng duyệt của owner giữ nguyên (D-119); tài liệu dự án không chứa từ của lớp AI..

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chỗ | Mỗi hàng của bảng thiết kế cũ phải sửa có bản sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Mỗi hàng của bảng thiết kế cũ phải sửa trong `D-nnn` đã sửa ở đúng tệp và đúng bước (CR-1).
- [ ] 2. `grep` tên lệnh và cờ mới trong `.agents/skills` và `Docs/Documentary-System` cho thấy mỗi hướng dẫn ở §1.3 nêu tính năng dùng ở bước của nó.
- [ ] 3. Sơ đồ Mermaid nào đổi đều được kiểm theo `.agents/skills/execute-task/references/mermaid-validation.md`.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** chưa khóa; EPIC-034A chọn phương án và điền mục này, §4.2 và §4.3 trước khi đặt `Ready`.
- **Rationale:** thiết kế trước, rồi mới viết mã (EPIC-034 §1).
- **Decision / authority reference:** SRC-530; `D-nnn` của EPIC-034A.

### 4.2 Execution plan
EPIC-034A điền khi khóa thiết kế.

### 4.3 Conditional handling and stop conditions
EPIC-034A điền khi khóa thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.3 | Sửa bước |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
