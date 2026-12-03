# EPIC-039B — Rà độc lập thiết kế D-205

**Status:** 🟡 In progress
**Task type:** Review
**Reasoning demand:** Medium — đối chiếu thiết kế với mã, quy tắc và video đang làm
**Readiness:** Ready
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — bỏ sót chỗ làm dựng từng phần khác dựng toàn bộ
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc vidkit §7: thiết kế do người khác rà, ngữ cảnh mới, chỉ đọc SPEC, SAD, quy tắc và bản thiết kế.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thiết kế có lỗi người viết không thấy | Người viết tự kiểm | CR-1..CR-5 của A |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | cả bản | Authoritative | bản Proposed |
| .agents/rules/vidkit-code-rules.md | §7 Independent review | Authoritative | main |

### 1.4 Scope
- **In-scope:** nhật ký rà trong D-205 (chặn, cần sửa, nhỏ)
- **Out-of-scope:** sửa thiết kế (trả về A)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Lỗi chặn | 0 sau khi sửa | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Nhật ký rà có lỗi phân loại chặn, cần sửa, nhỏ (CR-1, C3)
- [ ] 2. Mọi lỗi chặn đã sửa và rà lại (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Tác tử riêng, ngữ cảnh mới
- **Rationale:** Đúng quy tắc §7
- **Decision / authority reference:** `.agents/rules/vidkit-code-rules.md` §7

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | D-205 | đọc và ghi nhật ký rà | nhật ký |
| 2 | D-205 | A sửa, rà lại | 0 lỗi chặn |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng khi lỗi cần owner quyết

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | nhật ký rà |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc nhật ký rà | có ba nhóm | [D-205 §7](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md): 4 chặn, 8 cần sửa, mục nhỏ | Pass |
| 2 | đọc nhật ký rà | 0 lỗi chặn mở | Not done | Not done |

- **Independent review:** Pending — lần 1 xong (nhật ký ở Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md §7), chờ rà lại bản sửa; độc lập về ngữ cảnh, không độc lập về mô hình

## Resume (optional; while unfinished)
Rà lần 1 xong (2026-12-03, tác tử Sonnet ngữ cảnh mới): 4 lỗi chặn B1 đến B4 và 8 mục cần sửa, đều đã sửa trong D-205, SPEC (VK-145, 147, 149, 151, 152, 155), S1 và Vocabulary; nhật ký ở D-205 §7. Chưa xong: tiêu chí 2, **rà lại bản sửa** bằng tác tử mới (kiểm B1 đến B4 và N1, N2, N5, N7 đã được sửa đúng, không sinh lỗi mới). Việc kế: chạy rà lại, ghi kết quả vào D-205 §7, rồi đóng B; sau đó Planner điền DoR của D đến G.
