# EPIC-001A — Clarify: Hiến chương dự án được phê duyệt (Gate 1)

**Status:** ✅ Done (2026-11-02)
**Source:** The owner, 2026-10-29: *"we will do this Clarify phase"*, kế hoạch được chấp thuận cùng ngày
**Risk:** 🟡 — Câu trả lời của owner có thể để trống ngân sách, thời gian hoặc điểm kết thúc dự án
**Size:** M — 4 tài liệu cốt lõi và tối đa 2 vòng câu hỏi
**Epic:** [EPIC-001](../README.md)
**Gate:** Clarify
**Depends on:** Không có

---

## 1. Context and problem (Bối cảnh và Vấn đề)
Quy trình làm việc đã được chấp thuận ([PRO-001](../../../proposal/PRO-001.md)), nhưng chưa có bất kỳ tài liệu dự án nào. Giai đoạn Clarify giải quyết dứt điểm các câu hỏi why, what, scope, constraints và done trước khi bắt đầu bất kỳ hoạt động nghiên cứu hay sản xuất nào.

## 2. Acceptance criteria (Tiêu chí nghiệm thu)
- [x] Tài liệu Clarify làm rõ why, what, scope, constraints và done; mỗi hạng mục đều có mã ID và được truy vết 2 chiều (trace both ways).
- [x] Mọi câu hỏi của owner (Q-001 đến Q-009) đều được trả lời hoặc chuyển tiếp thành Open question sau 2 vòng phỏng vấn.
- [x] Mọi hạng mục dành cho các giai đoạn sau đều được ghi nhận trong Open question register hoặc Clarify grey areas.
- [x] Ngân sách, thời gian và điểm kết thúc dự án được nêu rõ hoặc ghi nhận là "chưa quyết định / owner sẽ chốt".
- [x] Tài liệu Approach (gates, exit criteria, risks), Stakeholders, Vocabulary và Index được khởi tạo và đồng bộ với Clarify.
- [x] Phê duyệt của owner cho Clarify §7 được ghi nhận nguyên văn kèm ngày tháng (Clarify C7).

## 3. Approach (Cách tiếp cận triển khai)
1. Soạn bản thảo v0.1 từ các Fact đã xác nhận; ghi nhận các ẩn số thành câu hỏi. *(Hoàn thành)*
2. Vòng 1 câu hỏi: Q-001 đến Q-004 (nhân sự, ngân sách, thời gian, thành công và kết thúc). Vòng 2: vai trò partner, Q-006 đến Q-008. *(Hoàn thành 2026-10-29; Q-005 và Q-009 chuyển tiếp)*
3. Cập nhật bản v0.2 với các câu trả lời; cập nhật Approach, Stakeholders và Index. *(Hoàn thành)*
4. Chuyển đổi sang solo project: cập nhật C7, loại bỏ partner, đóng Q-010. *(Hoàn thành 2026-11-02)*
5. Owner rà soát và phê duyệt; ghi nhận phê duyệt, đóng task và cập nhật Gantt. *(Hoàn thành 2026-11-02)*

## 4. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Clarify/Clarify.md` | Hiến chương dự án (Charter, v1.0 Approved) |
| `Docs/Project-Management/Initiation-phase/Approach.md` | Gates, exit criteria, risk register (v0.4 Baseline) |
| `Docs/Project-Management/Stakeholders.md` | Các bên liên quan |
| `Docs/VOCABULARY/README.md` | Thuật ngữ dự án |
| `Docs/README.md` | Index, approvals, decision log, question register |
| `Tasks/README.md`, README và TRACKING của Epic này | Bảng theo dõi và biểu đồ Gantt |

## 5. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Kết quả |
| :--- | :--- | :--- |
| 1 | Kiểm tra chuỗi truy vết P → O → DL → AC trong Clarify §6.1 | Hoàn thành 2026-10-29: P1, P3 → O1 → DL1 → AC1; P1 → O2 → DL2 → AC3; P2 → O3 → DL3 → AC4; AC2 rút lại có lý do |
| 2–4 | So sánh đối chiếu từng mục trong question register với Clarify | Hoàn thành 2026-10-29 & 2026-11-02: Q-001, Q-004, Q-006, Q-007 đã đóng; Q-010 đóng (obsolete); Q-002, Q-003, Q-008 owner sẽ chốt tại Plan gate; Q-005, Q-009 mở kèm gate tương ứng |
| 5 | Mọi liên kết tương đối đều hợp lệ; biểu đồ Gantt render chuẩn | Hoàn thành 2026-10-29 (kiểm tra link và anchor) |
| 6 | Bảng approvals ghi nhận chính xác lời phê duyệt và ngày của owner | Hoàn thành 2026-11-02: owner phê duyệt ("Duyệt") |

## Resume
- **Kiểm chứng lần cuối:** 2026-11-02: Gate 1 passed; Hiến chương Clarify được owner phê duyệt; task hoàn thành.
- **Hành động kế tiếp:** Chia nhỏ và thực hiện Gate 2 Discover (EPIC-001B).
