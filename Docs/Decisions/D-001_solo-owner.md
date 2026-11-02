# D-001 — Dự án chuyển sang một owner duy nhất (solo owner); bỏ partner khỏi cơ chế phê duyệt

- **Scope:** Project (governance, [Clarify C7](../Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints))
- **Date:** 2026-11-02
- **Status:** Accepted
- **Decided by:** The owner (*"duyệt"*, chat 2026-11-02, SRC-10 — bản dịch: *"approved"*)
- **Supersedes:** Cơ chế hai người phê duyệt của Clarify v0.2 (C7 cũ: owner và partner cùng phê duyệt)
- **Answers:** Q-001 (đóng lại: solo project), Q-010 (không còn hiệu lực)

> Bản ghi này được viết bổ sung ngày 2026-11-02, sau khi quyết định đã được ghi vào decision log (`Docs/README.md` §4) nhưng chưa có tệp riêng. Nội dung lấy từ bảng phê duyệt và lịch sử thay đổi của Clarify, không thêm dữ kiện mới.

| Nhãn (Label) | Ý nghĩa |
| :--- | :--- |
| ✅ Fact | Dữ kiện đã được kiểm chứng từ nguồn định danh kèm ngày kiểm tra |
| 🟢 Owner decision | Quyết định chính thức của chủ dự án (The owner) |

---

## 1. Context (Bối cảnh)
- Ngày 2026-10-29, owner cho biết dự án có một partner ngang quyền, hai người cùng phê duyệt mọi gate và mọi quyết định chi tiền, xuất bản hay đổi scope (Fact, SRC-1). Clarify C7 và Q-010 (partner ghi nhận phê duyệt bằng cách nào) được lập theo đó.
- Q-010 chưa từng được trả lời, nên không có phê duyệt nào của partner được ghi nhận; Gate 1 bị chặn vì cần hai chữ ký.
- Ngày 2026-11-02, owner quyết định chuyển sang dự án một người (Fact, SRC-10).

## 2. Options (Các phương án)
| Phương án | Lợi ích | Chi phí & Rủi ro | Bằng chứng |
| :--- | :--- | :--- | :--- |
| A. Giữ hai người phê duyệt | Hai góc nhìn cho mỗi quyết định | Mọi gate chờ cả hai; Q-010 chưa có cách ghi nhận phê duyệt của partner | SRC-1, Q-010 |
| B. Solo owner (được chọn) | Một người quyết định, không có điểm chờ thứ hai | Không có người thứ hai kiểm tra các quyết định quan trọng | SRC-10 |

## 3. Decision (Quyết định)
🟢 Phương án B. Owner (GitHub `anhembedded`, SH-1) là người duy nhất phê duyệt mọi gate và mọi quyết định thuộc thẩm quyền owner (chi tiền, tạo tài khoản, xuất bản, dùng tư liệu bên ngoài, đổi scope, nghiệm thu, ngân sách, deadline).

## 4. Consequences (Hệ quả)
- Clarify C7 được viết lại thành "The owner phê duyệt" (Clarify v0.5); thuật ngữ "The owners" ngừng sử dụng ([Vocabulary §4](../VOCABULARY/README.md)).
- Q-001 đóng (solo project); Q-010 không còn hiệu lực.
- Stakeholders bỏ partner khỏi vai trò phê duyệt.
- Vì không còn người thứ hai kiểm tra, các bằng chứng của gate (số đo thật, file thật, nguồn có link) càng quan trọng hơn: chúng là cách duy nhất để kiểm tra lại một kết luận.

## 5. Open questions
Không có.
