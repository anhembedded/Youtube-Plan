# EPIC-017C — Xây dựng Quy trình 1 (Nội dung & Chứng cứ: `WORKFLOW_01`, `WORKFLOW_02`) và Hướng dẫn Kiểm toán Bằng chứng (`GUIDE_EVIDENCE_AUDITING`)

**Status:** 🟢 Done
**Source:** Owner, chat 2026-11-18, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🟢 — quy chuẩn hóa phần chọn góc tiếp cận và sổ bằng chứng 4 mức (`F/I/H/U`)
**Size:** S — 2 tệp quy trình chuẩn 9 mục và 1 tệp hướng dẫn chuyên môn
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017A](EPIC-017A_scaffold-propose-dirs-templates-and-init-script.md)

---

## 1. Context and problem

### 1.1 Context
Quy trình 1 (Editorial & Evidence) đặt nền móng sự thật cho bộ phim trước khi bàn giao sang Quy trình 2 (Đạo diễn). Nó phải tách biệt việc "chọn hướng tiếp cận nào đáng kể" (Tầng 1) với việc "xác lập sổ dữ kiện và độ chắc chắn của từng nhận định" (Tầng 2).

### 1.2 Core problems (PRB-5)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-5 | Khi nghiên cứu không phân biệt rõ sự thật khách quan với diễn giải học thuật hay giả thuyết, khâu viết kịch bản dễ biến giả thuyết thành lời khẳng định chắc chắn | Bảng dữ kiện cũ chưa tách chuẩn 4 cấp độ (`Fact`, `Interpretation`, `Hypothesis`, `Unknown`) ngay từ đầu | C1, C5, R-17 |

## 2. Evaluation criteria (CR-5)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Truy vết nguồn và phân tầng độ tin cậy nghiêm ngặt | Mọi nhận định trong `02_EVIDENCE_LEDGER.md` phải được xếp vào đúng 1 trong 4 nhóm (`F-n`, `I-n`, `H-n`, `U-n`) kèm trích dẫn nguyên văn nguồn `SRC-n` | PRB-5 |

## 3. Acceptance criteria
- [x] 1. Viết `WORKFLOW_01_EDITORIAL_DIRECTION.md` (chuẩn 9 mục) hướng dẫn trả lời 7 câu hỏi chọn đề tài, lập bảng so sánh các hướng tiếp cận (trade-off) và xuất `01_EDITORIAL_DIRECTION.md`. (CR-3; O4, AC5)
- [x] 2. Viết `WORKFLOW_02_RESEARCH_AND_EVIDENCE.md` (chuẩn 9 mục) hướng dẫn lập `02_EVIDENCE_LEDGER.md` với 4 mức độ (`F-n`, `I-n`, `H-n`, `U-n`), lưu bằng chứng vào `evidence/` và cấm nâng cấp độ chắc chắn khi sang các tầng sau. (CR-5; C1, C5)
- [x] 3. Viết `GUIDE_EVIDENCE_AUDITING.md` trong `propose/documentary-system/common/guides/` hướng dẫn phân biệt *What the object/record shows*, *What historical sources establish*, *What scholars interpret*, và *What the filmmaker infers*. (CR-5; C1, C5)

## 4. Approach
- Soạn thảo trong `propose/documentary-system/common/workflows/P1_editorial-and-evidence/` và `common/guides/`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `propose/documentary-system/common/workflows/P1_editorial-and-evidence/WORKFLOW_01_EDITORIAL_DIRECTION.md` | Quy trình Tầng 1 |
| `propose/documentary-system/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md` | Quy trình Tầng 2 |
| `propose/documentary-system/common/guides/GUIDE_EVIDENCE_AUDITING.md` | Hướng dẫn kiểm toán bằng chứng lịch sử |

## 6. Verification
Kiểm tra đủ 9 mục trên cả 2 tệp quy trình và các quy tắc kiểm chứng trong tệp hướng dẫn; chạy `python3 .github/scripts/check_docs.py`.

## Notes (written when done)
Đã hoàn thành toàn bộ 3 sản phẩm của `EPIC-017C` ngày 2026-11-18:
1. `WORKFLOW_01_EDITORIAL_DIRECTION.md`: Quy trình chuẩn 9 mục, hướng dẫn trả lời 7 câu hỏi sàng lọc đề tài (Concrete Anchor, Central Paradox, Central Question, Evidence Feasibility, Audience Relevance, Takeaway Insight, Scope Boundaries), ma trận so sánh trade-off các hướng tiếp cận, và tư duy "Lưỡi dao biên tập" (Editorial Razor) cắt bỏ chi tiết ngoài phạm vi vào `Out-of-Scope`.
2. `WORKFLOW_02_RESEARCH_AND_EVIDENCE.md`: Quy trình chuẩn 9 mục, hướng dẫn thu thập nguồn `SRC-n`, phân tầng 4 cấp độ nhận thức (`F-n`, `I-n`, `H-n`, `U-n`), tổ chức thư mục `evidence/`, rà soát bản quyền tư liệu tự động (PD/CC0) và cảnh báo đỏ cần duyệt (D-113), thiết lập nguyên tắc bất biến "Đóng băng Cấp độ" (Level Freezing).
3. `GUIDE_EVIDENCE_AUDITING.md`: Cẩm nang chuyên sâu về kiểm toán sự thật, thiết lập Thang 4 tầng nhận thức luận (*What the object shows*, *What historical sources establish*, *What scholars interpret*, *What the filmmaker infers*), Bảng ánh xạ ngữ khí kịch bản chống "Lạm phát sự thật" (Epistemic Inflation), đạo đức trích dẫn và quy chuẩn bản quyền tư liệu lịch sử.
