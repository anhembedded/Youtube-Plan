# EPIC-034C — Một lệnh kiểm môi trường; `video-check` báo thiếu thứ dự án cần

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — đọc phiên bản và sự có mặt của công cụ, ghi vào khung JSON.
**Readiness:** Draft — chờ thiết kế (EPIC-034A, EPIC-034B).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ đọc môi trường, không đổi đầu ra video.
**Size:** S — một lệnh mới, một phát hiện mới trong `video-check`.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
Ngày 2026-11-30, `video-frame` trên `VP-022_en` hỏng sau 5,6 giây với `ERR_MODULE_NOT_FOUND` vì worktree không có `tools/vidkit/remotion/node_modules`, trong khi `video-check` báo `complete`. Ảnh vàng hỏng 16 ca trên máy Windows này vì thiếu libraqm, chỉ biết được khi so với lần chạy trước.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thiếu phụ thuộc chỉ lộ ra giữa lúc dựng | Không có bước kiểm môi trường; `video-check` không xét thứ dự án cần để dựng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_project_cli.py` | `run_video_check` | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/impl/render_adapters.py` | chọn bộ tăng tốc, Remotion | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** lệnh kiểm môi trường theo thiết kế; phát hiện mới trong `video-check` khi dự án dùng chuyển động mà thiếu phụ thuộc; test; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** tự cài phụ thuộc (lệnh chỉ báo và in cách sửa).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Báo đủ thứ thiếu trước khi dựng | Ca thiếu `node_modules` và ca thiếu libraqm đều có hàng kèm `fix` | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Lệnh kiểm môi trường in một hàng cho mỗi phụ thuộc trong thiết kế, kèm phiên bản hoặc `fix`, trong khung JSON (CR-1).
- [ ] 2. `video-check` trên một dự án dùng Remotion mà thiếu `node_modules` có phát hiện kèm `fix`, không còn báo `complete`.
- [ ] 3. Lệnh hay cờ mới có hàng trong `tools/vidkit/docs/USAGE.md` §2 và được nêu trong hướng dẫn `.agents/skills/use-vidkit/SKILL.md`, cùng commit với mã.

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
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Lệnh mới, phát hiện mới, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
