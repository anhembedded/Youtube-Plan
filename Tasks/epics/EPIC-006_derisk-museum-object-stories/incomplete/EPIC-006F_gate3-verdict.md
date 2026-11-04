# EPIC-006F — Gate 3 của AMN-8: kết luận A10, A11 (A12 chỉ có tín hiệu, kết luận ở loạt thử); cập nhật R-14 đến R-18 và mọi mã dựa trên chúng; kiểm tra độc lập; owner duyệt

**Status:** 🔵 Planned
**Source:** [D-017](../../../../Docs/Decisions/D-017_amn8-derisk-first-amn9-later.md); Gate 2 của AMN-8
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** EPIC-006A đến E
**Who:** Trợ lý; owner duyệt

---

## 1. Context and problem
Giả định rủi ro nhất của AMN-8 ở [Discover AMN-8 §8b](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Discover.md).

## 3. Acceptance criteria
- [ ] 1. A10 và A11 có kết luận (Holds hoặc False, kèm S hoặc SRC); A12 ghi tín hiệu, kết luận ở loạt thử.
- [ ] 2. R-14 đến R-18 cập nhật kèm bằng chứng; mọi mã dựa trên chúng cập nhật (document rules 7a).
- [ ] 3. Một giả định False thì chạy checklist đổi hướng (Approach §5) và đưa vào hàng chờ owner.
- [ ] 4. Kiểm tra độc lập; owner duyệt Gate 3 của AMN-8 (C7).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Research/Discover.md`, Approach §7, sổ giả định | Kết quả của bước này |
