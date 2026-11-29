# EPIC-032A — Audit cơ sở đã có và phần thiếu có bằng chứng

**Status:** ✅ Done (2026-11-29)
**Task type:** Research
**Reasoning demand:** High — cần tổng hợp các ràng buộc, craft và bằng chứng chưa khóa.
**Readiness:** Ready — thiết kế/audit đã kiểm và review độc lập; không đồng nghĩa quyền áp dụng T8 hoặc production readiness.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🟡 — kết luận thiếu bằng chứng có thể làm sai phạm vi downstream.
**Size:** M — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** None

## At a glance

Audit nội bộ đang thực hiện; chỉ đọc hệ thống và ghi evidence, không generation/render/đổi code hoặc quy định. Kết thúc khi có ma trận capability và handoff B–D.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Audit theo OPT-B đã duyệt; mọi capability chưa có render/test vẫn ghi chưa xác minh.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa phân biệt được phần đã làm ở spike cũ với phần thực sự thiếu cho chuẩn mới. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; CED-MOTION-001 bắt buộc theo D-181 |

Bổ sung đầu vào audit: Docs/Documentary-System/common/workflows (Layer 0/2/3/5–8, Hard Rules/Procedure/Acceptance), common/artifact-templates (dossier/storyboard), common/gates/QUALITY_GATES_QG0_TO_QG8.md; .github/scripts/storyboard_html.py, craft_signals.py, check_stock.py; tools/vidkit/docs (SPEC, CONTRACTS, fx/KEYS, schema), vidkit/project/impl (scene_file_reader, scene_key_checker), remotion/src/components/VillageMotionSpike.tsx; Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion và Channel-vi/Visual-Style-and-Workflow.md; TASK-019 và các README EPIC-024..031. Scope là các section/symbol liên quan alpha/layer/motion/evidence/timing; baseline là HEAD cộng trạng thái working tree ghi trong SRC-524. Đây là Research nên được phép lần theo dependency để kiểm chứng kết luận, không suy đoán từ tên file.

### 1.4 Scope
- **In-scope:** Đối chiếu D-181, CED-01, TASK-019, EPIC-027; đọc workflow 0/2/3/5–8, template, validator, schema và source renderer. Lập bảng capability → spec/code/sample → đã có/chưa xác minh/thiếu; lập bản đồ thay đổi và giao thoa với EPIC-024..031.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; chưa coi T8 được duyệt; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Có audit ghi từng capability và nguồn kiểm chứng; không gán chưa đọc thành chưa hỗ trợ (EPIC-032 AC1; O3).
- [x] 2. Có danh sách đầu vào còn thiếu, ranh giới EN/VI, fps và phương án kế thừa thay vì xây mới; soạn đầu vào chính xác cho B–D (EPIC-032 AC1, EPIC-032 AC2; C3, C5).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Audit chỉ đọc của OPT-B; phân biệt có code, có sample đã ghi nhận, đã kiểm mới, chưa xác minh và gap contract. Không chạy render hoặc phát triển trong A.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, PRO-012 Accepted theo D-182; không tự mở task khi input chưa đủ.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này, D-182 và các input audit | Ghi baseline nguồn và lập inventory file/symbol liên quan | Danh mục nguồn có trạng thái rõ |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Chỉ audit; không generation, render, sửa core hoặc quy định chính thức. Kết thúc khi mọi capability có bằng chứng hoặc mục chưa xác minh với phép thử rõ ràng.

## 5. Output
Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Production-Method-Audit.md; nguồn kiểm chứng Docs/Evidence/SRC-524.txt. Chưa có kết luận trước khi đọc nguồn.

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu deliverable với tiêu chí 1 ở §3 và upstream bằng nguồn/artifact được khóa trước Ready | Đủ bằng chứng, không suy diễn | [Output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Production-Method-Audit.md), SRC-524, 2026-11-29 | Pass |
| 2 | Đối chiếu tiêu chí 2 ở §3; `python .github/scripts/check_docs.py` cùng kiểm kỹ thuật cụ thể sẽ được chốt từ design | Không lỗi mới do task, không tuyên bố vượt phạm vi | [Output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Production-Method-Audit.md), SRC-524, 2026-11-29 | Pass |

- **Independent review:** Completed — [review record](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Audit-and-Design-Review.md), 2026-11-29 trong ngữ cảnh riêng; audit đã bổ sung các template/Layer-4 bị thiếu theo finding P2; corrected A và thiết kế B đều Pass, không còn finding. Kết quả chỉ về audit/design.

## Notes

- 2026-11-29: Đạt hai tiêu chí theo [output](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Production-Method-Audit.md); kiểm riêng docs/link/ID và review độc lập. Không generation/render mới, không sửa code/quy định đang áp dụng.
- Đầu vào B–D đã định vị, dữ kiện source/metadata tách khỏi unknown.
