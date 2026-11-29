# EPIC-032E — Khả năng tối thiểu cho scene thử được xác minh

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — thực thi contract đã khóa từ D (`CED-01_Asset-and-Scene-Contract.md` §7) và `D-184`.
**Readiness:** Ready — hoàn tất triển khai `FX-19` (`panel`, `edge`), test và rà soát độc lập `D-070`.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** Bàn giao pipeline Owner theo D-181 phải được A/D ghi bằng chứng trước E/F; D

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Một treatment có thể không thực thi hoặc không kiểm được đúng như thiết kế đã khóa. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [Scene Contract](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md) | §7 | Reference | v0.2 (`FX-19` `panel`/`edge` DoR) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

**Locked symbols (main):** `tools/vidkit/vidkit/fx/impl/source_tag.py` (`SourceTag`), `tools/vidkit/vidkit/project/models/caption_layer_specs.py` (`SourceTagLayerSpec`), `tools/vidkit/vidkit/project/impl/caption_factories.py` (`SourceTagFactory`), `tools/vidkit/vidkit/project/models/fx_keys_rich.py` (`FX-19` thêm `edge`, `panel`), `tools/vidkit/docs/fx/KEYS.md` & `tools/vidkit/docs/schema/*.schema.json` (`video-describe --write-docs`). **Verify:** `python -m unittest tests.unit.fx.test_source_tag_dateline tests.module.fx.test_source_tag_dateline tests.module.qa.test_lint_rules tests.module.project.test_scene_key_catalogue tests.module.project.test_scene_schema tests.module.architecture.test_classes tests.module.architecture.test_dependencies -v`.

### 1.4 Scope
- **In-scope:** Chỉ sửa gap được D chứng minh trong tools/vidkit hoặc kiểm khả năng có sẵn. Giữ Hybrid/VK-91, giải pháp một nguồn schema/registry. Nếu không có gap, ghi bằng chứng thay cho sửa code. Khóa đúng symbol, test và mẫu đối chiếu trong contract trước khi Ready.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 được duyệt theo D-183; chưa coi sản phẩm đã nghiệm thu; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Gap cản pilot được giải quyết hoặc capability hiện có được kiểm chứng; các ca dữ liệu sai bị từ chối đúng; test hồi quy cần thiết đạt, không ảnh hưởng output đã duyệt (EPIC-032 AC4; O2, C5).
- [x] 2. Có bằng chứng render hoặc test phù hợp, thay đổi contract/tài liệu code đi cùng implementation; review code độc lập nếu có sửa (EPIC-032 AC4; AC3 của Clarify).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Mở rộng `FX-19` (`SourceTag` + `SourceTagLayerSpec` + `SourceTagFactory` + `FX-19` keys) thêm `panel: bool = True` và `edge: float = 0.3` theo `D-184` và `CED-01_Asset-and-Scene-Contract.md` §7.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream D | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Giữ tương thích ngược mặc định (`panel=True, edge=0.3`), tuân thủ `vidkit-code-rules.md` và chạy đủ bộ verify ở §1.3; giữ `LINT-AI-DISCLOSURE` hoạt động.

## 5. Output
Chỉ các file code/spec/test được D chỉ định; bằng chứng ở Docs, không lưu sản phẩm production trong thư mục epic.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và chạy `cd tools/vidkit && python -m unittest tests.unit.fx.test_source_tag_dateline tests.module.fx.test_source_tag_dateline tests.module.qa.test_lint_rules tests.module.project.test_scene_key_catalogue tests.module.project.test_scene_schema tests.module.architecture.test_classes tests.module.architecture.test_dependencies -v` | Đủ bằng chứng, không suy diễn | `tests.unit.fx.test_source_tag_dateline` + `tests.module.fx.test_source_tag_dateline` + `test_lint_rules` + `test_scene_key_catalogue` + `test_scene_schema`: **61 tests OK**; `test_classes` + `test_dependencies`: **11 tests OK** | Pass |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | `KEYS.md`, `scene(s).schema.json`, `USAGE.md`, `CONTRACTS.md` §12; review độc lập `4156a1f3` **PASS** (`0` Blocking, `0` Needs-fix; đã xử lý 3/4 Minor và chạy lại đủ 72 test) | Pass |

- **Independent review:** Completed — phiên độc lập (`4156a1f3-4701-46ec-bb91-ea07119915d6`, cùng loại model) chấm **PASS** (`0` chặn, `0` cần sửa); nhật ký ghi tại `tools/vidkit/docs/CONTRACTS.md` §12.

## Resume
- **Last verified (2026-11-29):** Đã hoàn tất `FX-19` (`panel`, `edge`), sinh lại schema/`KEYS.md`, chạy đạt toàn bộ 72 test ở 7 module sau lần sửa cuối và qua rà soát độc lập `D-070` (**PASS**).
- **Unchecked:** Không.
- **Blocker:** Không.
- **Next action:** Đã xong; chuyển giao sang `EPIC-032F` trên `wip/amn13`.
