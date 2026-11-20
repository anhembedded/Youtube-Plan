# EPIC-019B — Kỹ năng tầng 2 `build-evidence-ledger` viết xong và Owner duyệt

**Status:** ✅ Done (2026-11-20)
**Source:** Owner, chat 2026-11-20: *"Mình có 8 tầng đúng ko, tui muốn mỗi tầng có 1 kỹ năng"* (dịch: có 8 tầng đúng không, tôi muốn mỗi tầng một kỹ năng), *"produce-video sẽ ko còn nữa"* (dịch: `produce-video` sẽ không còn), *"tui sẽ review từ kỹ năng rồi mới qua kỹ năng khác"* (dịch: tôi xem từng kỹ năng, xong mới qua kỹ năng khác).
**Risk:** 🟡 — kỹ năng mới có thể chép lại workflow thay vì trỏ tới nó, hoặc trỏ sai đường dẫn
**Size:** S — một kỹ năng, một lượt duyệt
**Epic:** [EPIC-019](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-019A](../completed/EPIC-019A_set-editorial-direction.md) đã xong và Owner đã duyệt kỹ năng của nó (2026-11-20)

---

## 1. Context and problem

### 1.1 Context
Hệ thống phim tài liệu có 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)); mỗi tầng đã có system prompt ở [WORKFLOW_02_RESEARCH_AND_EVIDENCE.md](../../../../Docs/Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md) (viết lại 2026-11-20). Quy trình làm video đang gom trong kỹ năng `produce-video`, sẽ bỏ ([D-150](../../../../Docs/Decisions/D-150_one-procedure-per-documentary-layer.md)). Tầng 2 cần kỹ năng `build-evidence-ledger` của riêng nó. Nhận phần Facts và nguồn (bước 2 của `produce-video`), phần tư liệu hình và bản quyền (bước 5, ba bậc tư liệu, hàng rào đỏ bản quyền), và script `pdf_crop.py` (dời về `.agents/skills/build-evidence-ledger/scripts/` và sửa đường dẫn gọi nó).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Việc của tầng 2 nằm lẫn trong kỹ năng chung hoặc chưa có chỗ riêng | Quy trình 10 bước dồn vào một kỹ năng | EPIC-019 |
| PRB-2 | Kỹ năng dễ chép lại nội dung workflow, tạo hai nơi giữ một luật | Không có đường dẫn rõ tới nguồn gốc | EPIC-019 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kỹ năng đạt C1 đến C7 của `create-skill` | Từng mục C có bằng chứng; 15 đến 150 dòng (`wc -l`) | PRB-1 |
| CR-2 | Mọi đường dẫn trong kỹ năng tồn tại và workflow được trỏ tới, không chép lại | `ls` từng đường dẫn; không đoạn nào trùng lời với file workflow | PRB-2 |
| CR-3 | Logic khớp với tầng trước và tầng sau | Đầu vào của tầng này là sản phẩm của tầng trước; bàn giao và quay lui nêu đúng tầng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Viết mới `.agents/skills/build-evidence-ledger/SKILL.md`: có bảng đường dẫn (video, mẫu, workflow, hướng dẫn phương pháp), Mermaid hợp lệ, bước làm, cách kiểm, bàn giao và quay lui (trả lời CR-1, CR-2, PRB-1, PRB-2).
- [ ] 2. Đầu vào, sản phẩm, cổng và tầng kế tiếp khớp với system prompt của tầng 2 và với kỹ năng của tầng kề (trả lời CR-3).
- [ ] 3. Kỹ năng được ghi vào bảng thuật ngữ `.agents/rules/ai-glossary.md` và danh sách trong `create-skill`; `check_docs.py` không thêm lỗi (trả lời CR-1).
- [ ] 4. **Owner đã xem và duyệt kỹ năng này (ghi câu trả lời của Owner vào mục Notes).** Chưa duyệt thì chưa bắt đầu task kế tiếp (trả lời CR-3).

## 4. Approach
Làm theo `create-skill` §3 đến §6 (khuôn `.agents/templates/skill.md`): nêu quy trình theo từng bước, trỏ tới workflow của tầng cho nội dung, chỉ giữ trong kỹ năng những gì riêng của kho này (đường dẫn, lệnh, quy tắc của ngách, cổng và `TRACKING.md`). Không chép luật vào kỹ năng (nguyên tắc một nguồn). Sau khi viết, trình Owner xem; sửa theo ý Owner; chỉ khi Owner duyệt mới chuyển trạng thái xong và mở task kế tiếp.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `.agents/skills/build-evidence-ledger/SKILL.md` | Viết mới kỹ năng của tầng 2 |
| `.agents/rules/ai-glossary.md`, `.agents/skills/create-skill/SKILL.md` | thêm tên kỹ năng vào danh sách |

## 6. Verification
Tiêu chí 1 đến 4: Not done.

## Notes (written when done)
Kỹ năng `.agents/skills/build-evidence-ledger/SKILL.md` (64 dòng) viết 2026-11-20; Mermaid hợp lệ; `check_docs` xanh; ghi vào bảng thuật ngữ và `create-skill`. Quyết định: tài liệu nguồn gốc nằm ở `Evidence/` của ngách (Owner chọn); sửa WORKFLOW_02, 03, 06, 07, 08, file cổng QG-2, hai mẫu dossier, README hệ thống, mẫu video và mẫu ngách; `pdf_crop.py` dời về `.agents/skills/build-evidence-ledger/scripts/`. Theo lo ngại của Owner (kỹ năng có thể chỉ thu hình), thêm bảng 7 loại tư liệu và lượt kiểm độ phủ. Owner duyệt: *"approved"* (chat, 2026-11-20).
