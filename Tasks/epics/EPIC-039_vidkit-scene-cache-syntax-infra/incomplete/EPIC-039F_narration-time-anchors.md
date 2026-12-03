# EPIC-039F — Mốc thời gian gắn vào lời đọc

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — cần căn thời gian từ ngữ của giọng và phụ đề
**Readiness:** Draft — chờ thiết kế EPIC-039A và rà EPIC-039B chốt; khi chốt, Planner điền lại §1.3, §4.1, §4.2 theo D-205
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — căn sai từ làm chữ hiện lệch lời
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](../completed/EPIC-039B_review-design.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md)

---

## 1. Context and problem

### 1.1 Context
PRB-3 của A: đổi lời đọc làm lệch mọi mốc.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-3 của EPIC-039A | — | cảnh theo lời |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** mốc `at` hoặc `span` viết bằng câu hoặc từ của lời đọc; báo lỗi khi không tìm thấy từ; dấu vân tay cảnh dùng đoạn lời của cảnh
- **Out-of-scope:** chuyển video cũ (G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; mốc bằng giây vẫn dùng được

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đổi lời không lệch | cảnh không đổi lời không dựng lại | PRB-1 |
| CR-2 | Sai lệch thời gian | đích do A đặt, ví dụ dưới 1 khung | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Mốc viết bằng câu hoặc từ tính ra giây đúng trong sai lệch A đặt (CR-1, C3)
- [ ] 2. Từ không có trong lời báo lỗi có `pointer` và `fix` (CR-2)
- [ ] 3. Đổi lời một cảnh chỉ dựng lại cảnh đó (dùng D) (CR-2)
- [ ] 4. Dòng `VK-nn` của mốc theo lời đổi từ `S` sang `B` cùng test; tài liệu cập nhật (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Theo D-205
- **Rationale:** Chốt ở A, rà ở B
- **Decision / authority reference:** D-205

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | theo D-205 | Planner điền sau B | — |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu cần dịch vụ căn từ trả tiền

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | Not done | Not done |
| 2 | test lỗi từ thiếu | có pointer, fix | Not done | Not done |
| 3 | test D+F | chỉ cảnh đổi lời dựng lại | Not done | Not done |
| 4 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Pending — EPIC-039I
