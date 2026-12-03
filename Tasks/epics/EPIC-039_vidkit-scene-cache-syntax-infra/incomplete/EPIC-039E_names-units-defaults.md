# EPIC-039E — Cú pháp cảnh: hiệu ứng có tên, một hệ đơn vị, trường `note`, mặc định ở gói

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — đổi giản đồ nhưng giữ khóa cũ dùng được
**Readiness:** Draft — chờ thiết kế EPIC-039A và rà EPIC-039B chốt; khi chốt, Planner điền lại §1.3, §4.1, §4.2 theo D-205
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — đổi đơn vị làm lệch vị trí trong video cũ
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](../completed/EPIC-039B_review-design.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md) (dấu vân tay tính trên dạng cảnh đã chuẩn hóa)

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
PRB-2 của A: hiệu ứng gọi bằng số, pixel trộn tỉ lệ, mặc định lặp.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-2 của EPIC-039A | — | lỗi AI viết cảnh |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/models/scene_keys.py` | `FX_KEYS`, `KeySpec` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** tên cho mọi FX (số cũ vẫn dùng được), một hệ đơn vị cho vị trí và cỡ, `note` ở cảnh và lớp, mặc định kiểu chữ và khung ở `pack.defaults`; giản đồ, KEYS, danh mục khóa
- **Out-of-scope:** mốc theo lời (F), chuyển video cũ (G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; khóa cũ vẫn dựng ra cùng khung

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Gọi bằng tên | mọi FX có tên duy nhất | PRB-1 |
| CR-2 | Một hệ đơn vị | lint báo khi trộn | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Mọi FX-nn có tên; `"fx": "<tên>"` dựng giống `"fx": "FX-nn"` (CR-1, C3)
- [ ] 2. Vị trí và cỡ viết được bằng một hệ đơn vị theo D-205; lint báo tệp trộn hai hệ (CR-2)
- [ ] 3. `note` được nhận ở cảnh và lớp, không cảnh báo (CR-2)
- [ ] 4. Ảnh vàng không đổi; danh mục khóa (VK-98) và `KEYS.md` khớp; tài liệu cập nhật (CR-2)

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
- **Stop conditions:** dừng nếu ảnh vàng đổi

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, giản đồ, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | Not done | Not done |
| 2 | test so khung tên và số | giống | Not done | Not done |
| 3 | test `note` | không cảnh báo | Not done | Not done |
| 4 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
Owner đã trả lời (SRC-548, 2026-12-03, D-205 §4): Q-053 đổi `FX-nn` thành tên ở mọi nơi, kể cả tài liệu kênh và niche (khoảng 256 tệp `.md` dưới `Docs/` nhắc `FX-nn`); đưa bước đổi tài liệu (lệnh chuyển có `--check`, guard giữ liên kết) vào phạm vi khi Planner điền DoR. Q-051: tỉ lệ khung hình. Chưa làm: DoR, chờ EPIC-039B rà lại.
