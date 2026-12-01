# EPIC-034J — Các hướng dẫn và quy trình dùng `vidkit` dùng bảy tính năng ở đúng bước

**Status:** ✅ Done (2026-12-01)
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
- [x] 1. Mỗi hàng của D-191 §3.9 (trừ hàng "Không đổi") đã sửa ở đúng tệp và đúng bước (CR-1).
- [x] 2. `grep` tên lệnh và cờ mới cho thấy mỗi tệp ở §1.3 nêu tính năng dùng ở bước của nó.
- [x] 3. Sơ đồ Mermaid nào đổi đều được kiểm.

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
| 1 | `git diff --stat HEAD~1 -- .agents Docs/Documentary-System tools/vidkit/docs/TUTORIAL.md`, đọc diff đối chiếu D-191 §3.9 | Mỗi hàng có bản sửa | Diff của commit này đối chiếu D-191 §3.9 (bảng ở Notes) | Pass |
| 2 | `grep -n "video-doctor\|video-sound\|\-\-sheet\|\-\-info\|\-\-compare" .agents/skills/*/SKILL.md .agents/skills/use-vidkit/references/scene-design.md Docs/Documentary-System/common/workflows/*/*.md tools/vidkit/docs/TUTORIAL.md` | Mỗi tệp có dòng | `grep -c` trên 10 tệp của §1.3: mỗi tệp 1 đến 3 dòng (kể cả `use-vidkit/SKILL.md` do C đến I thêm) | Pass |
| 3 | `npm exec --yes --package=@mermaid-js/mermaid-cli@11.17.0 -- mmdc ...` theo hướng dẫn kiểm Mermaid | Mã thoát 0, SVG mới | Không có sơ đồ Mermaid nào của các tệp §1.3 bị đổi; chỉ thanh Gantt `done` của `TRACKING.md` đổi, dựng lại ở bước đóng | Pass (không cần kiểm) |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Mỗi hàng của D-191 §3.9 và bản sửa (mỗi hướng dẫn trỏ về `use-vidkit/references/inspection.md` và USAGE, không chép cú pháp):

| Tệp | Bản sửa |
| :--- | :--- |
| `use-vidkit/SKILL.md` bước 1, 3, 4a, 5, 7; §3 | Đã có từ C đến I (`video-doctor`, `--sheet`, `--info`, `--compare`, lint bố cục, `--estimate-only`, `video-sound`); J không sửa thêm |
| `use-vidkit/references/scene-design.md` | Bước 5: khai `subjects`, kiểm hộp bằng `--info` và cảnh bằng `--sheet` |
| `write-storyboard/SKILL.md` §5 | Tờ `--scene --sheet` và `--info` cho cảnh vẽ bằng vidkit; `LINT-SUBJECT`, `LINT-GLYPH` không còn phát hiện; nói rõ chỉ là công cụ kiểm, không thay khung owner duyệt (D-119) |
| `review-video/SKILL.md` bước 3, 4 | Đọc `video-sound` cạnh `AU-1` đến `AU-6`; `--info` cho khung nghi vấn |
| `review-video/references/rubric.md` §2 | Đọc `video-sound` cạnh bảng; `AU-1` vẫn là hàng của tệp đã giao |
| `validate-production/SKILL.md` bước 2 | `video-doctor` đầu phiên; bốn luật lint bố cục; `--estimate-only` để chọn mức; `video-sound` trước bản cuối |
| `develop-vidkit/SKILL.md` §3 | Thay đổi hình được kiểm bằng `video-frame --compare` trên dự án thật |
| `WORKFLOW_06_VISUAL_AND_SOUND.md` bước 5 | Tờ ghép theo cảnh, `--info`, `video-sound`; cổng D-119 giữ nguyên |
| `WORKFLOW_08_PRODUCTION_VALIDATION.md` bước 2, 3 | `video-doctor`, `--estimate-only`, `video-sound`, lint bố cục, `--info` |
| `08_FINAL_QC.template.md` | Dòng mới "Máy, lint bố cục, âm thanh từng cảnh" ở bảng; tiêu chí `QG8-CRIT-4` nêu `--info`, `video-doctor`, lint, `video-sound` |
| `TUTORIAL.md` | Bước 0 `video-doctor` trước bước 1; tiêu đề thành "Bước 0 và sáu bước" |

- Hàng cuối của D-191 §3.9 (D-119, D-180: không đổi) giữ nguyên, không đụng.
- Điều tra khi viết `TUTORIAL.md`: trên máy này `video-doctor` báo `FLAG` cho `node_modules` của Remotion (`ENV-8`), nên bước 0 nói rõ `FLAG` về Node.js hay `node_modules` không chặn dự án mẫu (không có `motions`) nhưng chặn video thật có `motions`. Chưa chạy lại toàn bộ `TUTORIAL.md` từ đầu; chỉ đối chiếu `video-doctor` thật.
- Chưa kiểm: không có kiểm đọc độc lập; các câu mới chưa được người ngoài đọc theo từng bước thật (chờ EPIC-034K).
- Rà độc lập: chờ EPIC-034K.
