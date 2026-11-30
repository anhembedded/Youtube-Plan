# EPIC-034F — Lint bố cục bắt chữ đè hình chính, chữ ngoài vùng an toàn, tương phản thấp và phông dự phòng

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — ngưỡng phải có nguồn, ít bắt nhầm, chạy trên dữ liệu của EPIC-034E.
**Readiness:** Draft — chờ thiết kế và EPIC-034E.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — bắt nhầm nhiều khiến người dùng tắt luật.
**Size:** M — đến bốn luật mới hoặc mở rộng `LINT-OVERLAP`.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034E](EPIC-034E_frame-inspect-data.md); thiết kế [EPIC-034A](EPIC-034A_design-fast-inspection.md) (bản ghi `D-nnn` do A viết)

---

## 1. Context and problem

### 1.1 Context
`LINT-OVERLAP` chỉ bắt chữ đè chữ và chữ đè dải phụ đề, và gói ngách phải bật. Khung `VP-021_en` giây 20 (2026-11-30) có nhãn bản đồ bị vòng tròn đè và một nhãn có vẻ in bằng phông khác; không luật nào bắt.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi bố cục lọt qua nếu người nhìn lướt | Lint không xét hình chính, vùng an toàn, tương phản hay ký tự thiếu trong phông | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-nnn_vidkit-fast-inspection.md` | mục của tính năng này | Authoritative | bản sau EPIC-034B |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule` | Reference | `936f8664` |
| `tools/vidkit/vidkit/qa/impl/rule_linter.py` | `RuleLinter` | Reference | `936f8664` |
| `Docs/Decisions/D-076_vidkit-no-hard-assumptions.md` | toàn bộ | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** luật theo thiết kế; khóa trong `lint` của `pack.json`; test ca dương và ca âm; USAGE §6 bảng mã lỗi và hướng dẫn `use-vidkit`.
- **Out-of-scope:** sửa nội dung video đang bị bắt (việc của dự án đó).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`, dữ liệu trong `models/`, nhập qua gốc mô-đun; giá trị mới chỉ dùng sau khi owner duyệt `Q-nnn` của EPIC-034A; test đủ bốn mức (unit, module, integration, regression); ảnh vàng không đổi; khung `--json` giản đồ 1 (D-179) chỉ thêm khóa; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; lệnh hay cờ mới được ghi vào `tools/vidkit/docs/USAGE.md` §2 và hướng dẫn `.agents/skills/use-vidkit/SKILL.md` trong cùng commit; luật nào ngưỡng chưa có nguồn thì mặc định tắt (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Bắt đúng | Mỗi luật có ca dương và ca âm; chạy trên ba dự án thật, số phát hiện và số bắt nhầm ghi trong Notes | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Mỗi luật trong thiết kế báo phát hiện có đường dẫn JSON, giây và `fix` (CR-1).
- [ ] 2. Chạy `video-build --lint-only` trên ba dự án thật; mỗi phát hiện được người thực hiện xếp đúng hay nhầm, số liệu trong Notes.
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
| `tools/vidkit/` (mã, test, USAGE), `.agents/skills/use-vidkit/SKILL.md` | Luật lint mới, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Do EPIC-034A điền lệnh kiểm | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
