# EPIC-008F — Quyết định đầu tư: mở rộng, thu hẹp, đổi định dạng, dừng

**Status:** ⬜ Not started
**Source:** Gate 2 của AMN-11 ([D-041](../../../../Docs/Decisions/D-041_amn11-gate2-pass-to-derisk.md)); bản review owner dán (SRC-264)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-008](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-008E

---

## 1. Context and problem
Owner chọn một trong bốn hướng dựa trên số đo của EPIC-008E và chi phí sản xuất của EPIC-008B, EPIC-008D.

## 2. Evaluation criteria
[Discover AMN-11](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (giả định A13 đến A19, rủi ro R-20 đến R-27); [Channel/README](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Channel/README.md) (CH-1 đến CH-6).

## 3. Acceptance criteria
- [ ] 1. Một decision record nêu số đo, phương án và lý do.
- [ ] 2. Chỉ mở rộng hệ thống sản xuất khi đồng thời có khán giả phù hợp, giá trị học và kinh tế sản xuất (D-041).
- [ ] 3. Cập nhật A13 đến A19, R-20 đến R-27 theo kết quả (quy tắc tài liệu 7a).

## 4. Approach
Kiểm giả định trước, sản xuất sau (D-041). Ước tính ghi rõ là ước tính; số đo ghi nguồn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/` | Decision record |

## 6. Verification
`python3 .github/scripts/check_docs.py`; đọc đối chiếu với tiêu chí ở §3.
