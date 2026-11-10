# EPIC-008D — Ba video thử: race condition; AI và nút thắt kiểm chứng; logic nghiệp vụ và GPIO

**Status:** ⬜ Not started
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🔴 — Ba dạng bằng chứng: mô phỏng giúp hiểu, câu mở AI kéo đúng khán giả, kinh nghiệm thật tạo khác biệt
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-008A, EPIC-008B, EPIC-008C

---

## 1. Context and problem
Ba video, mỗi video kiểm một giả định: (1) Deep copy và shallow copy: copy không chép được WebSocket (D-042; mô phỏng giúp hiểu cơ chế, A19; race condition chuyển xuống video sau); (2) AI sinh code nhanh hơn, vì sao kiểm chứng thành nút thắt (câu mở AI kéo đúng khán giả, A13; mô hình hàng đợi có giả định, R-24); (3) Vì sao logic nghiệp vụ không nên biết về GPIO (kinh nghiệm phần mềm nhúng tạo khác biệt, CR-33, A17).

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [ ] 1. Mỗi video có brief riêng truy vết R-20 đến R-27, A13 đến A19, CH-1 đến CH-6, AX-1 đến AX-9 (quy tắc tài liệu 7b).
- [ ] 2. Mỗi mô hình có thẻ mô hình (CH-4); mỗi video có code có kho mã công khai viết mới (CH-5); không dùng mã hay chi tiết của nơi làm việc (A17).
- [ ] 3. Mỗi video ghi giờ làm (KPI-7) và chi phí biên so với kiểm thử (A15).
- [ ] 4. Owner duyệt và đăng từng video (C7).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-11_Software-Engineering-Thinking/Videos/<topic>-2026/` | Brief, kịch bản, kết quả từng video |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.
