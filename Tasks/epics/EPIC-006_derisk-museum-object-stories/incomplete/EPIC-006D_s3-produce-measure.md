# EPIC-006D — S-3: tạo giọng, giao dựng cho người dựng thuê ngoài, nghiệm thu, ghi giờ và chi phí (KPI-7, R-18, R-19)

**Status:** 🔵 Planned (chờ EPIC-006C)
**Source:** [D-017](../../../../Docs/Decisions/D-017_amn8-derisk-first-amn9-later.md); Gate 2 của AMN-8
**Risk:** 🔴
**Size:** M
**Epic:** [EPIC-006](../README.md)
**Gate:** De-risk (Gate 3 của AMN-8)
**Depends on:** EPIC-006B, C
**Who:** Owner tạo giọng, giao việc, nghiệm thu; người dựng thuê ngoài dựng (D-021); trợ lý kiểm bản dựng

---

## 1. Context and problem
Giả định rủi ro nhất của AMN-8 ở [Discover AMN-8 §8b](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Research/Discover.md).

## 3. Acceptance criteria
- [x] 1. Thử giọng (S-2 §3a) xong, owner chọn giọng, trợ lý ghi decision record; file giọng toàn bài tạo từ S-2 §4, kiểm thẻ bằng lệnh `--allow` (PB-17). Giọng: Nichalia Schwartz, Eleven v4 (D-025); còn file toàn bài.
- [x] 2. Bản cuối do trợ lý dựng có giọng và phụ đề theo SRT owner tạo (D-028); người dựng thuê ngoài chỉ khi owner không duyệt: khi đó gói [Editor-Brief](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-duong-planetary-deity-2026/Editor-Brief.md) gửi người dựng kèm file ở §2 (D-021, R-19, C1).
- [x] 3. Bản dựng đạt 15 mục nghiệm thu của Editor-Brief §8 trước khi đăng (và trước khi trả tiền nếu dùng người dựng) (PB-4, PB-6, PB-7, PB-10, PB-12, PB-19, PB-20).
- [ ] 4. Giờ của owner từng khâu, thời gian chờ, số lần sửa và giá đã trả ghi ở `Results.md` (KPI-7, R-18, R-19, C2, C3, AC3); ước tính không thay cho số đo. Ghi được: số lần sửa (4: v2 đến v5), giá 0 đồng; giờ owner: owner chọn không ghi (SRC-203), nên mục này không đạt cho video 01.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/<topic>-2026/Results.md` | Kết quả của bước này |
