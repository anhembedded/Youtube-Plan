# EPIC-039H — Đưa lớp nền đã chọn vào vidkit (theo kết quả EPIC-039C và lựa chọn của owner)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — thêm bộ vẽ hoặc bộ lọc mới sau cổng có sẵn, giữ ảnh vàng
**Readiness:** Blocked — owner đã duyệt OpenCV cho `Affine.warp` (Q-054, SRC-548); còn chờ EPIC-039B qua rà lại và EPIC-039D, rồi Planner điền DoR
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — bộ vẽ mới cho hình khác ảnh vàng
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039C](../completed/EPIC-039C_spike-infrastructure.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md) (mã lớp nền nằm trong dấu vân tay), câu hỏi owner của C

---

## 1. Context and problem

### 1.1 Context
Thêm gói vào đường dựng chính cần owner duyệt (quy tắc vidkit §5.7).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-1..4 của EPIC-039C | — | thời gian dựng, chất lượng hình |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | khuyến nghị | Authoritative | sau C |
| .agents/rules/vidkit-code-rules.md | §1, §2, §5.7 | Authoritative | main |

### 1.4 Scope
- **In-scope:** cài đặt mới sau cổng `Canvas` hoặc bộ lọc; chọn bằng tham số; gói khai trong `pyproject.toml` như owner chọn
- **Out-of-scope:** gói owner không chọn
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; Pillow vẫn là mặc định, lớp nền mới là cài đặt chọn thêm bằng tham số; ảnh vàng của Pillow không đổi; ảnh vàng hay sai lệch riêng cho lớp nền mới cần owner duyệt (sai lệch chỉ được siết); câu hỏi gói ghi thành `Q-nnn` trong `Docs/README.md` §5

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tốc độ | đạt số đo ở C | PRB-1 |
| CR-2 | Hình | owner xem trên điện thoại | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Cài đặt mới qua test hợp đồng của cổng (CR-1, C3)
- [ ] 2. Đo lại 4 cảnh chậm đạt số ở C (CR-2)
- [ ] 3. Ảnh vàng của Pillow không đổi; ảnh vàng của lớp nền mới có lý do ở `GOLDEN.md` và owner đã duyệt (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Theo câu trả lời owner sau C
- **Rationale:** Thêm gói cần owner
- **Decision / authority reference:** `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md`

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | theo `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | Planner điền sau owner | — |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu cần gói owner chưa duyệt

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, pyproject |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | Not done | Not done |
| 2 | đo 4 cảnh | đạt | Not done | Not done |
| 3 | so ảnh vàng | không đổi | Not done | Not done |

- **Independent review:** Pending — EPIC-039I
