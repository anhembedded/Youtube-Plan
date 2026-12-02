# TASK-022 — AMN-14 Edutainment từ định hướng đến blueprint

**Status:** ✅ Done (2026-11-30)
**Task type:** Design
**Reasoning demand:** High — nối trải nghiệm thưởng thức với kiểm chứng và bản sắc ngách.
**Readiness:** Ready — Owner duyệt phương án B, D-190.
**Priority:** P1
**Board:** Hai engine trong workflow hiện có; persona AMN-14 và Pilot 01 trình lại HG-1
**Source:** Owner duyệt audit 2026-11-30.
**Risk:** 🟡 — biến sáng tạo thành quota, làm yếu nguồn hoặc duyệt nhầm HG-1.
**Size:** M
**Gate:** De-risk
**Depends on:** [D-190](../../Docs/Decisions/D-190_amn14-edutainment-and-dual-engine.md)

## 1. Context and problem
PRB-1..3 theo D-190 §1: ý đồ thưởng thức chưa được cụ thể hóa bên cạnh kiến thức và người dẫn.

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-190_amn14-edutainment-and-dual-engine.md` | Toàn tệp | Authoritative | Owner duyệt 2026-11-30 |
| `Docs/Niches/AMN-14_Everything-Explained/` | rules/00,01,03; Niche, Channel index; Pilot 01 01 v0.6, 03 v0.4, tracking | Authoritative | Đã đọc tại audit |
| `Docs/Documentary-System/common/` | workflow 01,03,04,06,07; template 01,03 | Authoritative | Bản hiện hành khi bắt đầu |

### 1.4 Scope
- **In-scope:** D-190, các input trên; vocabulary; chỉ mục và board; theo dõi EPIC-023B.
- **Out-of-scope:** mã vidkit/TASK-021, viết lời/shot, dựng phim, tạo kênh hay đăng.
- **Invariants to preserve:** nguồn và quyền, KNOW – UNDERSTAND – APPLY, 8 tầng và gate hiện có; không quota joke; HG-1 mới vẫn Pending; không sửa hồ sơ đã nghiệm thu của ngách khác.

## 2. Evaluation criteria
CR-1: thiết kế có kiến thức và ý đồ thưởng thức cụ thể, tách kiến trúc chung khỏi persona. CR-2: phạm vi tối thiểu, không gate mới.

## 3. Acceptance criteria
- [x] 1. Hai engine, persona và giới hạn chính xác có nguồn chuẩn (O4, AC5).
- [x] 2. Workflow/template/gate sẵn có bàn giao được trải nghiệm, không thêm hồ sơ bắt buộc (O2, AC3).
- [x] 3. Pilot 01 có hành trình thưởng thức khả thi; tracking/version và HG-1 trung thực (C7, A33, R-40).

## 4. Approach
### 4.1 Selected solution
D-190 §2, phương án B đã được Owner duyệt.
### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Rules và workflow/template | Cụ thể hóa hai engine trong mục cũ | Không gate mới |
| 2 | Pilot 01 và tracking | Sửa 01/03, giữ nguồn, trình HG-1 mới | Không mở Tầng 4 |
| 3 | Guard và rà độc lập | Kiểm cấu trúc và nội dung | Bằng chứng trước bàn giao |
### 4.3 Conditional handling and stop conditions
Claim mới: mở lại đúng phạm vi bằng chứng; quyền/công cụ mới: dừng trình Owner. Không đổi Mermaid; không sửa nội dung đang dở của TASK-021.

## 5. Output
Rules, workflow, template và Pilot 01 theo §1.4.

## 6. Verification
| AC | Check method | Expected | Evidence | Result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc D-190, rules và vocabulary | Khớp yêu cầu Owner | 2026-11-30: D-190, rules/01 §1a, rules/03 §2a, Vocabulary §1; rà độc lập | Pass |
| 2 | Đối chiếu workflow và template, `python .github/scripts/check_docs.py` | Không gate mới, không lỗi mới | 2026-11-30: check_docs 1251 Markdown, 0 lỗi; không đổi Mermaid; workflow/template đúng số tầng/gate | Pass |
| 3 | Rà độc lập 01/03 và tracking | HG-1 mới chưa duyệt, không claim mới | 2026-11-30: rà độc lập và kiểm lại lỗi trạng thái đầu vào; 01 v0.7, 03 v0.5; HG-1 Pending | Pass |

- **Independent review:** Completed — [biên bản trong tệp này](TASK-022_amn14-edutainment-architecture.md#review-record), 2026-11-30.

## Review record
2026-11-30, ngữ cảnh mới, chỉ đọc: AC1/AC2 đạt; AC3 ban đầu có một lỗi P2 (đầu vào Blueprint ghi QG-1 PASS trước Editorial). Sửa thành REVISE đồng nhất, kiểm lại đúng lỗi đó: PASS. Sau rà, đồng bộ trạng thái thiết kế 01/03 và tracking; HG-1 vẫn Pending. Không rà bằng chứng nguồn từ đầu, không đo giọng/diễn xuất, tiếng cười, giữ chân hay bản dựng. Không coi kiến trúc là chứng minh hiệu quả.

## Notes
Đã thực hiện D-190 theo phương án B, không thêm gate/công cụ/biểu mẫu. Định nghĩa chung ở workflow01; persona ở rules03; tài liệu khác tham chiếu/áp dụng. Tiếp theo của EPIC-023B là Owner xem Blueprint v0.5 và ký HG-1 riêng, rồi mới mở Tầng 4.
