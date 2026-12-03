# EPIC-039I — Rà độc lập D đến H và đo lại mục tiêu

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — đối chiếu mã với D-205 và đo
**Readiness:** Draft — chờ D đến H
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — bỏ sót lỗi đệm
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039D](../completed/EPIC-039D_scene-cache.md) đến [EPIC-039G](EPIC-039G_shots-default-and-migration.md), và [EPIC-039H](../completed/EPIC-039H_adopt-infrastructure.md) nếu owner chọn lớp nền mới

---

## 1. Context and problem

### 1.1 Context
Quy tắc vidkit §7: mã do người khác rà; đo lại các mục tiêu ở README §2.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi người viết không thấy | tự kiểm | mọi CR |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | cả bản | Authoritative | sau B |
| .agents/rules/vidkit-code-rules.md | §6, §7 | Authoritative | main |

### 1.4 Scope
- **In-scope:** nhật ký rà, sửa lỗi chặn và cần sửa, bảng đo mục tiêu
- **Out-of-scope:** thêm tính năng mới
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Lỗi chặn | 0 | PRB-1 |
| CR-2 | Mục tiêu §2 | đo đủ | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Nhật ký rà có ba nhóm lỗi; lỗi chặn sửa kèm test hồi quy (CR-1, C3)
- [ ] 2. Bảng đo mục tiêu README §2 (hôm nay và khi xong) (CR-2)
- [ ] 3. Guard xanh (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tác tử riêng, ngữ cảnh mới
- **Rationale:** Quy tắc §7
- **Decision / authority reference:** `.agents/rules/vidkit-code-rules.md` §7

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | D..H | rà và ghi nhật ký | nhật ký |
| 2 | README §2 | đo | bảng |
| 3 | guard | chạy | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng khi lỗi cần owner

## 5. Output
| File or place | Change |
| :--- | :--- |
| Notes của task | nhật ký và bảng đo |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc nhật ký | 0 lỗi chặn mở | Not done | Not done |
| 2 | đọc bảng | đủ | Not done | Not done |
| 3 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Completed khi có nhật ký; độc lập về ngữ cảnh, không độc lập về mô hình
