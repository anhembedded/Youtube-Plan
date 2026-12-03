# EPIC-039G — `shots` thành cách viết mặc định và lệnh chuyển cảnh cũ

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — chuyển hàng nghìn khóa thô mà hình không đổi
**Readiness:** Draft — chờ thiết kế EPIC-039A và rà EPIC-039B chốt; khi chốt, Planner điền lại §1.3, §4.1, §4.2 theo D-205
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🔴 — chuyển làm đổi video owner đã duyệt
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039E](EPIC-039E_names-units-defaults.md), [EPIC-039F](EPIC-039F_narration-time-anchors.md)

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
Soát 2026-12-03: 1734 chỗ `"fx": "FX-nn"`, 0 tệp video dùng `shots`; quy tắc vidkit §10.1 nói viết ý định trước.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tầng ý định không được dùng | thiếu lệnh chuyển và ví dụ thật | quy tắc §10.1 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | `include_files` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |
| `Docs/Decisions/D-173_per-niche-git-worktree-production.md` | cả bản (sản xuất video trong worktree của ngách) | Authoritative | 2026-11 |

### 1.4 Scope
- **In-scope:** lệnh chuyển cảnh cũ sang cách viết mới (in khác biệt, không ghi khi chưa bảo); chuyển các video đang làm (làm trong worktree của từng ngách theo D-173, không sửa thẳng trên `main` khi ngách đang có worktree); hướng dẫn `use-vidkit` cho trợ lý, TUTORIAL, USAGE dùng cách viết mới
- **Out-of-scope:** video đã đăng (chỉ chuyển khi owner bảo)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; mỗi video chuyển xong so khung trước và sau, sai lệch không vượt ngưỡng D-205 đặt (ngưỡng chỉ được siết); chuyển video owner đã duyệt cần owner trả lời câu hỏi của A

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hình không đổi | so khung mỗi giây | PRB-1 |
| CR-2 | Tệp ngắn hơn | số khóa trước và sau | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Lệnh chuyển chạy được, có chế độ xem trước (CR-1, C3)
- [ ] 2. Mọi video đang làm đã chuyển (video owner đã duyệt chỉ khi owner đồng ý); so khung mỗi giây trong ngưỡng D-205 (CR-2)
- [ ] 3. `use-vidkit`, TUTORIAL, USAGE hướng dẫn cách viết mới (CR-2)
- [ ] 4. Ghi số khóa trước và sau (CR-2)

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
- **Conditional handling:** Video nào so khung khác thì giữ tệp cũ và ghi lý do
- **Stop conditions:** dừng nếu phải đổi video đã đăng

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/`, `Docs/Niches/**/produce/`, hướng dẫn `use-vidkit` cho trợ lý | mã, cảnh chuyển, hướng dẫn |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | Not done | Not done |
| 2 | so khung mỗi video | giống | Not done | Not done |
| 3 | đọc hướng dẫn `use-vidkit` và USAGE | dùng cách mới | Not done | Not done |
| 4 | đếm khóa | có số | Not done | Not done |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
Owner đã trả lời (SRC-548, 2026-12-03, D-205 §4): Q-052 chỉ chuyển thử **một video ngắn gần nhất** để kiểm tra (băm khung trước và sau bằng nhau), không chuyển hàng loạt. Planner chọn video đó khi điền DoR (cần xác định "ngắn gần nhất" từ `Videos/` của các niche). Chưa làm: DoR, chờ E, F.
