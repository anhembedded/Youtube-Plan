# EPIC-034I — Lệnh dựng báo trước thời gian chạy

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — ước lượng từ số đo tốc độ và kiểm sai số trên dự án thật.
**Readiness:** Draft — chờ thiết kế (EPIC-034A, EPIC-034B).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — ước lượng lệch nhiều làm người dùng chọn sai mức chất lượng.
**Size:** M — ước lượng, in ra, đo sai số.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
`video-build` không cho biết trước sẽ chạy bao lâu ở `preview`, `sample` hay `final`. `video-bench` (`VK-79`) đã đo được mili giây mỗi khung.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết trước lệnh dựng chạy bao lâu | Không có ước lượng; chỉ biết sau khi chạy | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_bench_cli.py` | đo mili giây mỗi khung | Reference | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | luồng dựng | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** ước lượng theo thiết kế; in trước khi dựng và trong khung JSON; đo sai số; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** làm dựng nhanh hơn.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chính xác để chọn mức chất lượng | Sai số trong ngưỡng của thiết kế trên hai dự án thật, mỗi dự án hai mức chất lượng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Lệnh dựng in ước lượng trước khi chạy, trong chữ và trong khung JSON (CR-1).
- [ ] 2. Ước lượng và thời gian thật của hai dự án, mỗi dự án hai mức chất lượng, ghi trong Notes; sai số trong ngưỡng.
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
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Ước lượng, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
