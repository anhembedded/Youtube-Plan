# EPIC-032H — Workflow và hướng dẫn thực thi dùng cùng phương pháp đã thử

**Status:** ✅ Done (2026-11-29) — Review độc lập `d697cff9` **PASS** (`0` Blocking, `0` Needs-fix)
**Task type:** Execution
**Reasoning demand:** Medium — thực thi contract đã khóa từ `A`, `B`, `C`, `D`, `G` và `D-183`/`D-184`.
**Readiness:** Ready — PRO-012 OPT-B (`D-182`), `D-183` (T8 + `24 fps`), `D-184` (Master Look + disclosure `panel: false`) và scene-proof `EPIC-032G` (**PASS**) đã khóa đủ đầu vào.
**Source:** [PRO-012](../../../proposal/PRO-012.md), SRC-523, kế hoạch Owner yêu cầu ngày 2026-11-29.
**Risk:** 🔴 — ảnh hưởng quy định, chất lượng asset hoặc kết quả dựng.
**Size:** L — phạm vi dự kiến; khối lượng xác định lại từ audit, không phải ước lượng giờ.
**Epic:** [EPIC-032](../README.md)
**Gate:** De-risk
**Depends on:** B, C, D, G

## At a glance

Hợp đồng nháp, chưa làm; đầu ra và giới hạn ở §1.4/§5, tiêu chí ở §3. Chờ scope và upstream trước khi khóa input để chuyển Ready.

## 1. Context and problem

### 1.1 Context
Đề bài, phạm vi và tiêu chí: [PRO-012 §1–2](../../../proposal/PRO-012.md). Đây là hợp đồng nháp; phần chưa khóa không được coi là thông số triển khai.

### 1.2 Core problems
| ID | Problem statement | Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phương pháp đã thử có thể bị bỏ qua nếu các điểm bàn giao vẫn giữ contract cũ. | Handoff thiếu thông tin hoặc kết luận vượt bằng chứng | O2, AC3 của Clarify, C3, C5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-012](../../../proposal/PRO-012.md) | §2, §4–5 | Authoritative | Accepted OPT-B 2026-11-29 (D-182) |
| [D-181](../../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md) | §3–4 | Authoritative | Accepted 2026-11-29 |
| [D-183](../../../../Docs/Decisions/D-183_ced01-t8-profile-and-frame-rate.md) | §2 | Authoritative | Accepted 2026-11-29 |
| [D-184](../../../../Docs/Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md) | §2 | Authoritative | Accepted 2026-11-29 (SRC-525) |
| [CED-01](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) | §0, §10–14 | Reference | 1.0 proposed; cập nhật chính thức từ Research trong task này |
| [Audit](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Production-Method-Audit.md) | §3 | Authoritative | PASS (`EPIC-032A`) |
| [Integrity & Profile](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Integrity-and-Profile-Design.md) | §2–6 | Authoritative | PASS (`EPIC-032B`) |
| [Playbook](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-Production-and-Playbook.md) | §1–13 | Reference | v0.2 (`EPIC-032C`, PASS) |
| [Scene Contract](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/CED-01_Asset-and-Scene-Contract.md) | §1–8 | Reference | v0.2 (`EPIC-032D`, PASS) |
| [EPIC-032G](../completed/EPIC-032G_review-scene-and-cost.md) | §6 | Authoritative | Phase 2 scene-proof PASS (`69d12131`) |

Đầu vào và quyết định (`D-182`, `D-183`, `D-184`, `G` PASS) đã khóa đầy đủ; sẵn sàng thực thi.

### 1.4 Scope
- **In-scope:** Đưa định nghĩa đã được duyệt về đúng nguồn; cập nhật các điểm tác động A chỉ ra ở workflow 0/2/3/6/7/8, guide, template, QG, validator và hướng dẫn thực thi liên quan. Dùng bài học F/G để hoàn thiện guide/playbook, không copy toàn bộ profile vào nhiều nơi. Tầng 4–5 chỉ thay khi có defect bàn giao cụ thể.
- **Out-of-scope:** Phần việc của task khác; toàn tập, rollout, công cụ mới, chi phí mới hoặc xuất bản.
- **Invariants to preserve:** 8 tầng, 5 role, storyboard 10 trường và parser; cấm T7/skeletal; giữ AMN-13 EN thuần tư liệu; T8 và scoped 24 fps đã được duyệt theo D-183; nhãn T8 gọn (`panel: false`) theo D-184; paid voice/final build sau HG-2. Mỗi file dưới 50 MiB; production AMN-13 trong worktree wip/amn13, không merge trước toàn tập trừ Owner yêu cầu. Không sửa thay đổi đang dở của công việc khác.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận có thể kiểm và đúng phạm vi | Mọi AC có evidence hoặc ghi chưa làm; không dùng thiết kế thay số đo | PRB-1 |
| CR-2 | Bàn giao không mở lại lựa chọn đã chốt | Ràng buộc D-181 và phạm vi PRO-012 được giữ; upstream chưa khóa thì giữ Draft | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Có ma trận rule → criterion → input/output → kiểm tra; đồng bộ disclosure/status/fallback, preview và final, giữ 8 tầng/5 role/10 trường/parser (EPIC-032 AC6; C5).
- [x] 2. Contract cũ vẫn đọc được hoặc có chuyển đổi được phê duyệt; kiểm docs và ca parser/validator cần thiết; nguồn style vẫn là CED-01 và dữ liệu niche đúng phạm vi (EPIC-032 AC6; O2, AC3 của Clarify).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Đưa định nghĩa chính thức `T8` (`D-183` + `D-184` nhãn gọn `panel: false`) và `CED-01` scoped `24 fps` + playbook/contract vào `CED-01_Cinematic-Editorial-2D.md`, rồi đồng bộ tối thiểu các điểm audit `A` §3 & `B` §5–6: `Docs/Niches/AMN-13.../rules/00_PROJECT_CONSTITUTION.md` + `niche-template/rules/00_PROJECT_CONSTITUTION.template.md`, `WORKFLOW_02/03/04/06/07/08`, các template `02/04/06/07/08`, `QUALITY_GATES_QG0_TO_QG8.md`, `.agents/skills/{build-evidence-ledger,architect-story,write-storyboard,review-preproduction,validate-production}`, và `storyboard_html.py` (hỗ trợ badge `T8-*`), giữ một nguồn sự thật và không phá contract cũ.
- **Rationale:** Thử cơ chế bằng một scene trước khi tăng quy mô; chỉ bổ sung phần thiếu được chứng minh.
- **Decision / authority reference:** D-181, D-182, D-183, D-184, `EPIC-032G` PASS.

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Contract này và upstream B, C, D, G | Xác nhận scope và bổ sung input, solution, lệnh kiểm, stop rule còn thiếu trước Ready | Contract đủ điều kiện chuyển giao |
| 2 | Output §5 | Thực hiện scope §1.4 sau khi được mở | Artifact và evidence theo AC |
| 3 | Verification và tracking | Điền kết quả thật, phân lỗi thiết kế/thực thi | Handoff có thể tiếp tục |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Tái sử dụng thành phần đạt contract; thiếu capability thì quay D/E, không tự đổi ý đồ hay giảm tiêu chí.
- **Stop conditions:** Việc sửa hướng dẫn thực thi phải qua quy trình tác giả và kiểm định tương ứng. Không sửa Hiến pháp, không biến hướng dẫn craft thành quá nhiều hard rule.

## 5. Output

| Rule / Binding | Criterion | Input / Output | Check |
| :--- | :--- | :--- | :--- |
| `[RED-04]` + `T8-ILLUSTRATIVE-RECONSTRUCTION` (`D-183`/`D-184`) | `QG2-CRIT-5`, `QG6-CRIT-2`, `QG7-CRIT-4` | `AMN-13/rules/00_PROJECT_CONSTITUTION.md`, `WORKFLOW_02/04/06/07`, templates `02/04/06/07`, `.agents/skills/build-evidence-ledger` & `review-preproduction`, `storyboard_html.py` (`T[1-8]-[A-Z-]+`) | `check_docs.py --skip-tests` (`0` findings on touched files) + `py_compile` + regex `T1/T7/T8` |
| `RULE-06-REALIZATION-PROFILE` & `RULE-06-LAYER-CONTRACT` | `QG6-CRIT-1/2`, `ACTIVE_DIRECTING_PROFILE` preservation | `CED-01_Cinematic-Editorial-2D.md` §15, `WORKFLOW_03`, `WORKFLOW_06`, `write-storyboard/SKILL.md` | `check_docs.py --skip-tests` + independent review `d697cff9` |
| Scoped `24 fps` (`D-183`) & `LINT-AI-DISCLOSURE` | `QG8-CRIT-1` (`30 fps` preserved for non-CED) | `WORKFLOW_08`, `08_FINAL_QC.template.md` | `check_docs.py --skip-tests` + independent review `d697cff9` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu ma trận rule → criterion → input/output → kiểm tra với `A` §3 / `B` §5–6 và kiểm tra `python -m py_compile .agents/skills/write-storyboard/scripts/storyboard_html.py` + regex `T[1-8]-[A-Z-]+` | Đủ bằng chứng, contract cũ vẫn đọc được, không lỗi parser | `py_compile` exit `0`; `['T1-ARCHIVE', 'T8-ILLUSTRATIVE-RECONSTRUCTION', 'T7-AI-SYNTH-PROHIBITED']`; review `d697cff9` **PASS** | Pass |
| 2 | Chạy `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py --skip-tests` | Không lỗi mới do task, nguồn style vẫn là CED-01 và giữ 8 tầng/5 role/10 trường | `check_docs.py --skip-tests`: `0` findings trên mọi file `EPIC-032H` (chỉ còn 6 broken-anchor cũ ở `AMN-8`); review `d697cff9` **PASS** (`0` Blocking, `0` Needs-fix) | Pass |

- **Independent review:** Completed — phiên độc lập (`d697cff9-fc15-4221-b40a-805510daafe7`, cùng loại model) chấm **PASS** (`0` Blocking, `0` Needs-fix, `2` Minor đã xử lý tại §5/§6); nhật ký ghi tại [TRACKING.md](../TRACKING.md).

## Resume
- **Last verified (2026-11-29):** Review độc lập `d697cff9` chấm **PASS** (`0` Blocking, `0` Needs-fix) cho toàn bộ 5 nhóm file của `EPIC-032H`.
- **Unchecked criteria:** Không.
- **Blocker:** Không.
- **Next action:** Đã xong; chuyển giao sang `EPIC-032I` trên `wip/amn13`.
