# EPIC-039D — Dựng lại chỉ cảnh đã đổi (đệm theo cảnh)

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — đệm sai cho ra video cũ mà không báo
**Readiness:** Draft — chờ thiết kế EPIC-039A và rà EPIC-039B chốt; khi chốt, Planner điền lại §1.3, §4.1, §4.2 theo D-205
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🔴 — đoạn đệm lỗi thời lọt vào bản cuối
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](../completed/EPIC-039B_review-design.md)

---

## 1. Context and problem

### 1.1 Context
PRB-1 của A: sửa một cảnh vẽ lại cả video. Phần đã có, chưa có, cách làm đề xuất và ba chỗ phải xử lý (chuyển cảnh vắt qua ranh giới, phụ đề đốt ở bước cuối, test dựng từng phần giống dựng toàn bộ): [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-1 của EPIC-039A | — | thời gian của owner |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | `JsonBuildManifest` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | `include_files` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | `ParallelSceneRenderer` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** dấu vân tay mỗi cảnh, thư mục đệm, ghép đoạn, lệnh báo cảnh nào dựng lại, dọn đệm cũ; test dựng từng phần bằng dựng toàn bộ
- **Out-of-scope:** đổi cú pháp (E, F, G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; tệp ra giống dựng toàn bộ

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Thời gian khi sửa 1/5 cảnh | đích do A đặt | PRB-1 |
| CR-2 | Giống dựng toàn bộ | so băm khung hoặc khung | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-build` chỉ vẽ lại cảnh có dấu vân tay đổi và in danh sách cảnh dựng lại (CR-1, C3)
- [ ] 2. Chuyển cảnh vắt qua ranh giới hai cảnh và phụ đề đốt vào hình cho kết quả đúng khi chỉ một cảnh dựng lại; test integration (băm từng khung đã giải mã trước bước mã hóa cuối, và bản trộn âm thanh): dựng từng phần sau khi sửa một cảnh ra cùng khung như dựng toàn bộ (CR-2)
- [ ] 3. Đo thời gian khi sửa 1 trong 5 cảnh của VP-025_vi so với mốc của A (CR-2)
- [ ] 4. Đệm nằm trong `build/`, lưu dạng không suy hao, có trần dung lượng và lệnh dọn; test cho lệnh dọn (CR-1)
- [ ] 5. Dòng `VK-nn` của phần đệm ở SPEC đổi từ `S` sang `B` cùng test; USAGE, SAD cập nhật (CR-2)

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
- **Stop conditions:** dừng nếu khung khác dựng toàn bộ

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | bốn mức OK | Not done | Not done |
| 2 | test integration so khung | giống | Not done | Not done |
| 3 | đo VP-025_vi | đạt CR-1 | Not done | Not done |
| 4 | test lệnh dọn và trần dung lượng | đệm không vượt trần | Not done | Not done |
| 5 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Pending — EPIC-039I
