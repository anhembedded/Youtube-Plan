# EPIC-008E — Đọc khán giả theo tín hiệu thất bại

**Status:** ⬜ Not started
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🔴 — Đọc sai nguyên nhân dẫn tới dừng hoặc mở rộng sai
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-008D

---

## 1. Context and problem
Đọc ba video theo ngưỡng của EPIC-008A, không chỉ theo tổng lượt xem.

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [ ] 1. KPI-1 đến KPI-4 mỗi video khi đủ e.g. 7 ngày (D-038).
- [ ] 2. Chỉ số hiểu và chuyển giao (A19): tỷ lệ bình luận giải thích lại đúng cơ chế, áp dụng sang ví dụ khác.
- [ ] 3. Tỷ lệ bình luận có nội dung kỹ thuật so với bình luận chỉ tranh luận về AI (A13).
- [ ] 4. Mỗi điểm yếu gán vào một tầng của bảng tín hiệu thất bại (EPIC-008A).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Results.md của từng video | Số đo và cách đọc |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.
