# EPIC-008B — Kiểm thử kỹ thuật hoạt hình: race condition, hai nguyên mẫu, chi phí lần đầu và chi phí biên

**Status:** ✅ Done (2026-11-10, D-043)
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
- [x] 1. Kịch bản kiểm thử (D-042): deep copy và shallow copy của một đối tượng giữ socket; hiện đồ thị tham chiếu, shallow copy dùng chung socket, đóng bản gốc làm bản sao mất kết nối, deep copy báo lỗi ở Python, C++ đóng hai lần; ranh giới bộ nhớ và hệ điều hành; dòng thời gian khớp lời đọc (A19, CH-4).
- [x] 2. Hai nguyên mẫu: một biến đổi sơ đồ hoặc code (trước và sau); một mô phỏng có trạng thái và chuyển động.
- [x] 3. Mô hình tách ba tầng (mô hình kỹ thuật → mô phỏng → vẽ) và có thẻ mô hình đủ mục của CH-4.
- [x] 4. Đo cho từng công cụ thử: giờ lần đầu, giờ cho đoạn thứ hai dùng lại thành phần (chi phí biên, FIX-14), độ mượt, dễ sửa, đúng cơ chế, khả năng dùng lại (A15, CR-22).
- [x] 5. Đề xuất công cụ cho owner chọn (decision record); không xây hệ thống hoàn chỉnh. Owner chọn Manim ([D-043](../../../../Docs/Decisions/D-043_amn11-manim-and-channel-before-first-video.md), SRC-268).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| [S1_animation-spike.md](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S1_animation-spike.md) | Kết quả kiểm thử, số đo, đề xuất công cụ (Manim) |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.

## Resume
- **Last verified (2026-11-10):** hai nguyên mẫu Manim dựng xong ([S-1](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S1_animation-spike.md)), bản dựng thử không tiếng ở `Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/S1/`; tiêu chí 4 đo Manim và Motion Canvas (demo theo yêu cầu owner, SRC-267); phương án mở rộng công cụ dựng hiện có là ước tính.
- **Unchecked:** không còn; tiêu chí 5 xong (owner chọn Manim, D-043).
- **Blocker:** không.
- **Next action:** chuyển EPIC-008B sang `completed/`, rồi EPIC-008C.
