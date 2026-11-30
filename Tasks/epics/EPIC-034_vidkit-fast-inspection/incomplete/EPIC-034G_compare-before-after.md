# EPIC-034G — So trước và sau một lần sửa `scenes.json` bằng một lệnh

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — vẽ cùng các giây từ hai tệp cảnh và đo khác nhau.
**Readiness:** Draft — chờ thiết kế và EPIC-034D.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ đọc hai tệp cảnh, dùng tờ ghép của D.
**Size:** S — một cờ, một tờ hai cột.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034D](EPIC-034D_frame-ranges-and-sheets.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
`--scenes <tệp>` (D-180) đã vẽ được khung từ một tệp cảnh khác. So hai bản hiện phải chạy hai lần và mở từng cặp ảnh.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết ngay một lần sửa có trúng ý và có làm hỏng chỗ khác không | Không có tờ đặt hai bản cạnh nhau kèm số đo | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `--scenes` | Reference | `936f8664` |
| `Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md` | §3.3 | Reference | `936f8664` |

### 1.4 Scope
- **In-scope:** cờ so sánh theo thiết kế; tờ hai cột; số đo khác nhau từng khung; test; USAGE và hướng dẫn `use-vidkit`.
- **Out-of-scope:** tự quyết bản nào tốt hơn.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một lệnh | Ra một tờ hai cột và số đo khác nhau từng khung trong JSON | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Một lệnh vẽ cùng các giây từ bản cũ và bản mới ra tờ hai cột, có số đo khác nhau từng khung trong khung JSON (CR-1).
- [ ] 2. Hai tệp cảnh giống nhau cho số đo bằng 0; test có ca đó.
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
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Cờ mới, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
