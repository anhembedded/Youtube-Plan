# TASK-009 — Chỉ dẫn diễn xuất cho lời dẫn tạo bằng AI

**Status:** ✅ Done (2026-11-22)
**Priority:** P2
**Board:** System prompt Tầng 5 dùng chung quy định sắc thái, nhịp nghỉ và bản chép cho giọng AI.
**Source:** Owner yêu cầu ngày 2026-11-22 áp dụng cách ghi chỉ dẫn vừa dùng cho mọi ngách tạo giọng bằng AI.
**Risk:** 🟢 — Chỉ dẫn diễn xuất có thể bị lẫn với mã chứng cứ khi chép lời.
**Size:** S — Một quy tắc trong system prompt dùng chung.
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md).

## 1. Context and problem

| ID | Vấn đề | Nguyên nhân | Liên hệ |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người tạo giọng phải tự suy ra sắc thái và nhịp nghỉ từ lời dẫn. | Bản lời dẫn và bản chép để tạo giọng chưa có yêu cầu chung về chỉ dẫn diễn xuất. | O2, AC3 |

## 2. Evaluation criteria

| ID | Tiêu chí | Cách kiểm | Xử lý |
| :--- | :--- | :--- | :--- |
| CR-1 | Một quy tắc dùng chung có đầu ra cụ thể. | System prompt quy định cách ghi trong Narration và bản chép. | PRB-1 |

## 3. Acceptance criteria

- [x] 1. System prompt dùng chung yêu cầu ghi sắc thái và nhịp nghỉ trong Narration cho mọi ngách tạo giọng bằng AI, kèm bản chép sạch mã chứng cứ (O2, AC3).

## 4. Approach

Bổ sung quy tắc tại system prompt chung của Tầng 5, nơi hướng dẫn viết kịch bản đã dẫn chiếu.

## 5. Output

[System prompt Tầng 5](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md)

## 6. Verification

Đọc điều kiện áp dụng và hai đầu ra. Chạy bộ kiểm tài liệu.

## Notes

RULE-05-AI-DELIVERY áp dụng cho mọi ngách dùng giọng AI. QG5-CRIT-7 kiểm cả Narration và bản chép.
