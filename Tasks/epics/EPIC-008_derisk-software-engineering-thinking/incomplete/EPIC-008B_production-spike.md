# EPIC-008B — Kiểm thử kỹ thuật hoạt hình: race condition, hai nguyên mẫu, chi phí lần đầu và chi phí biên

**Status:** ⬜ Not started
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🔴 — Chi phí hoạt hình chưa đo (CR-22, A15)
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem
Chưa biết làm một đoạn hoạt hình mô phỏng tốn bao nhiêu giờ và công cụ nào hợp. D-041 cho phép kiểm thử trước khi chọn công cụ (Manim, mở rộng công cụ dựng hiện có, hoặc một công cụ khác); chọn công cụ là quyết định riêng.

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [ ] 1. Kịch bản kiểm thử: race condition, hai luồng tăng một biến đếm dùng chung; hiện đọc và ghi xen kẽ, cập nhật bị mất (lost update), bản sửa có đồng bộ, dòng thời gian khớp lời đọc (A19, CH-4).
- [ ] 2. Hai nguyên mẫu: một biến đổi sơ đồ hoặc code (trước và sau); một mô phỏng có trạng thái và chuyển động.
- [ ] 3. Mô hình tách ba tầng (mô hình kỹ thuật → mô phỏng → vẽ) và có thẻ mô hình đủ mục của CH-4.
- [ ] 4. Đo cho từng công cụ thử: giờ lần đầu, giờ cho đoạn thứ hai dùng lại thành phần (chi phí biên, FIX-14), độ mượt, dễ sửa, đúng cơ chế, khả năng dùng lại (A15, CR-22).
- [ ] 5. Đề xuất công cụ cho owner chọn (decision record); không xây hệ thống hoàn chỉnh.

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/` | Kết quả kiểm thử, số giờ, đề xuất công cụ |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.
