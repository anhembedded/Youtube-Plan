# TASK-023 — AMN-14 Discovery-first đồng bộ toàn kênh

**Status:** ✅ Done (2026-11-30)
**Task type:** Design
**Reasoning demand:** High — nối trải nghiệm thưởng thức với kiểm chứng và bản sắc ngách.
**Readiness:** Ready — Owner duyệt Guided Discovery và cập nhật toàn kênh, D-192.
**Priority:** P1
**Board:** Discovery-first toàn AMN-14; 01 v0.8 / 03 v0.6 Guided Discovery chờ HG-1
**Source:** Owner duyệt audit 2026-11-30.
**Risk:** 🟡 — biến sáng tạo thành quota, làm yếu nguồn hoặc duyệt nhầm HG-1.
**Size:** M
**Gate:** De-risk
**Depends on:** [D-192](../../Docs/Decisions/D-192_amn14-discovery-first-storytelling.md)

## 1. Context and problem
PRB-1: bản đồ tri thức đang quyết định trình tự kể. PRB-2: persona khám phá chưa được nối với cách công bố thông tin. PRB-3: các hồ sơ mẫu vẫn chứa công thức nhịp/late reveal lỗi thời (D-192 §1).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-192_amn14-discovery-first-storytelling.md` | Toàn tệp | Authoritative | Owner duyệt 2026-11-30 |
| `Docs/Niches/AMN-14_Everything-Explained/` | rules/00–03; Niche, Channel, Topic Pool, Research header; Pilot 01 01 v0.7, 03 v0.5, Draft Tầng 4–8 và tracking | Authoritative | Đã đọc tại audit |
| `Docs/Documentary-System/common/` | workflow 01/03/04; template 03; vocabulary, chỉ mục, board và EPIC-023 | Authoritative | Bản hiện hành khi bắt đầu |

### 1.4 Scope
- **In-scope:** D-192, các input trên; vocabulary; chỉ mục và board; theo dõi EPIC-023B.
- **Out-of-scope:** mã vidkit/TASK-021, viết lời/shot, dựng phim, tạo kênh hay đăng.
- **Invariants to preserve:** nguồn và quyền, KNOW – UNDERSTAND – APPLY, 8 tầng và gate hiện có; không quota joke; HG-1 mới vẫn Pending; không sửa hồ sơ đã nghiệm thu của ngách khác.

## 2. Evaluation criteria
CR-1: thiết kế có kiến thức và ý đồ thưởng thức cụ thể, tách kiến trúc chung khỏi persona. CR-2: phạm vi tối thiểu, không gate mới.

## 3. Acceptance criteria
- [x] 1. Discovery-first, hai kiến trúc và persona có nguồn chuẩn và giới hạn chính xác (O4, AC5).
- [x] 2. Workflow/template/gate sẵn có bàn giao được trải nghiệm, không thêm hồ sơ bắt buộc (O2, AC3).
- [x] 3. Pilot 01 có hành trình thưởng thức khả thi; tracking/version và HG-1 trung thực (C7, A33, R-40).

## 4. Approach
### 4.1 Selected solution
D-192 §2, Guided Discovery đã được Owner duyệt về triết lý; HG-1 của bản phim vẫn Pending.
### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Rules và workflow/template | Cụ thể hóa Knowledge/Discovery Architecture trong mục cũ | Không gate mới |
| 2 | Pilot 01 và tracking | Sửa 01/03, giữ nguồn, trình HG-1 mới | Không mở Tầng 4 |
| 3 | Guard và rà độc lập | Kiểm cấu trúc và nội dung | Bằng chứng trước bàn giao |
### 4.3 Conditional handling and stop conditions
Claim mới: mở lại đúng phạm vi bằng chứng; quyền/công cụ mới: dừng trình Owner. Không đổi Mermaid; không sửa nội dung đang dở của TASK-021.

## 5. Output
Rules, workflow, template và Pilot 01 theo §1.4.

## 6. Verification
| AC | Check method | Expected | Evidence | Result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc D-192, rules và vocabulary | Khớp yêu cầu Owner | 2026-11-30: D-192, rules/01 §1b, rules/03 §2b, Channel AX; rà độc lập | Pass |
| 2 | Đối chiếu workflow và template, `python .github/scripts/check_docs.py` | Không gate mới, không lỗi mới | 2026-11-30: check_docs 1266 Markdown, 0 lỗi; Mermaid không đổi; không gate/biểu mẫu mới | Pass |
| 3 | Rà độc lập 01/03 và tracking | HG-1 mới chưa duyệt, không claim mới | 2026-11-30: rà độc lập 01 v0.8 / 03 v0.6 và toàn hồ sơ hiện hành; HG-1 vẫn Pending | Pass |

- **Independent review:** Completed — [Review record](TASK-023_amn14-discovery-first.md#review-record), 2026-11-30.

## Review record
2026-11-30, ngữ cảnh riêng chỉ đọc: PASS cả ba AC, không lỗi nội dung cần sửa. Phạm vi gồm rules/bio/AX/topic pool, engine/packaging/Pilot, tracking và các Draft đã bỏ công thức nhịp/late reveal cùng kết quả mẫu giả. Kiến trúc tri thức khác trình tự khám phá; chưa công bố đủ mô hình ở cửa mở, cơ khí đúng độ sâu KNOW. Reviewer không sửa file, không chạy kiểm cơ học. Sau rà đồng bộ trạng thái: QG-1 PASS phạm vi sửa, packaging tương thích dossier theo 01 §2, Blueprint 1–7 đạt thiết kế, 8 Pending. Không đo phản ứng/retention hoặc duyệt phim.

## Notes
Giữ nguyên byte của Evidence, Sources.md, dossier, archive và pack.json; không thay Mermaid. Dọn mẫu chưa thực thi để không chứa nhịp/claim/asset giả được hiểu là kết quả thật; tiêu chí gốc vẫn ở workflow hiện hành. Bước tiếp theo EPIC-023B là Owner HG-1 v0.6; chỉ sau đó mở Tầng 4.
