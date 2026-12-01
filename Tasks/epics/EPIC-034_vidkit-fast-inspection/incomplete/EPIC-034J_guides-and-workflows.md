# EPIC-034J — Các hướng dẫn và quy trình dùng `vidkit` dùng bảy tính năng ở đúng bước

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — đổi quy trình của nhiều hướng dẫn theo bảng của D-191.
**Readiness:** Ready — các câu cần sửa nằm ở D-191 bản 1.3 §3.9; bắt đầu khi C đến I xong (Depends on).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ sửa tài liệu.
**Size:** M — sáu hướng dẫn, hai quy trình, `TUTORIAL.md`.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034C](../completed/EPIC-034C_environment-doctor.md) đến [EPIC-034I](../completed/EPIC-034I_run-time-estimate.md); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.9

---

## 1. Context and problem

### 1.1 Context
Mỗi task C đến I thêm câu của mình vào USAGE và hướng dẫn `use-vidkit`. Các hướng dẫn khác vẫn mô tả cách cũ: nhìn ảnh từng khung, kiểm âm thanh sau khi dựng, gặp lỗi môi trường giữa chừng. Owner yêu cầu các hướng dẫn dùng `vidkit` phải biết tính năng mới, và quy trình nào phải đổi thì sửa (SRC-530).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tính năng có mà quy trình không dùng | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.9 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/skills/use-vidkit/SKILL.md` | §2 bước 2, 3, 7; §3 | Authoritative | `25e4c695` |
| `.agents/skills/use-vidkit/references/scene-design.md` | khai cảnh | Authoritative | `25e4c695` |
| `.agents/skills/write-storyboard/SKILL.md`, `.agents/skills/review-video/SKILL.md`, `.agents/skills/review-video/references/rubric.md`, `.agents/skills/validate-production/SKILL.md`, `.agents/skills/develop-vidkit/SKILL.md` | các mục ở D-191 §3.9 | Authoritative | `25e4c695` |
| `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md`, `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md`, `Docs/Documentary-System/common/artifact-templates/08_FINAL_QC.template.md`, `tools/vidkit/docs/TUTORIAL.md` | các bước dùng `vidkit` | Authoritative | `25e4c695` |

### 1.4 Scope
- **In-scope:** sửa từng hàng của D-191 §3.9 ở đúng tệp và đúng bước; sơ đồ Mermaid nào đổi thì kiểm lại.
- **Out-of-scope:** mã `vidkit`; câu đã thêm ở USAGE và `use-vidkit` bởi C đến I (chỉ nối vào quy trình).
- **Invariants to preserve:** mỗi hướng dẫn trỏ về USAGE thay vì chép cú pháp lệnh; cổng duyệt của owner giữ nguyên (D-119); quy tắc giao giữ nguyên (D-186); tài liệu dự án không chứa từ của lớp AI.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chỗ | Mỗi hàng của D-191 §3.9 có bản sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Mỗi hàng của D-191 §3.9 (trừ hàng "Không đổi") đã sửa ở đúng tệp và đúng bước (CR-1).
- [ ] 2. `grep` tên lệnh và cờ mới cho thấy mỗi tệp ở §1.3 nêu tính năng dùng ở bước của nó.
- [ ] 3. Sơ đồ Mermaid nào đổi đều được kiểm.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.9: bảng thiết kế cũ phải sửa; mỗi hướng dẫn trỏ về USAGE thay vì chép cú pháp.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.9; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Mỗi tệp ở §1.3 | Thêm hay sửa câu theo hàng tương ứng của D-191 §3.9 | Mỗi hàng có bản sửa |
| 2 | Sơ đồ Mermaid đã đổi | Kiểm theo `.agents/skills/execute-task/references/mermaid-validation.md` | SVG mới, mã thoát 0 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Một bước của hướng dẫn mâu thuẫn với cổng duyệt của owner (D-119) hay quy tắc giao (D-186). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Sửa bước |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `git diff --stat HEAD~1 -- .agents Docs/Documentary-System tools/vidkit/docs/TUTORIAL.md`, đọc diff đối chiếu D-191 §3.9 | Mỗi hàng có bản sửa | Not done | Not done |
| 2 | `grep -n "video-doctor\|video-sound\|\-\-sheet\|\-\-info\|\-\-compare" .agents/skills/*/SKILL.md .agents/skills/use-vidkit/references/scene-design.md Docs/Documentary-System/common/workflows/*/*.md tools/vidkit/docs/TUTORIAL.md` | Mỗi tệp có dòng | Not done | Not done |
| 3 | `npm exec --yes --package=@mermaid-js/mermaid-cli@11.17.0 -- mmdc ...` theo hướng dẫn kiểm Mermaid | Mã thoát 0, SVG mới | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
