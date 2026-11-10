# EPIC-007C — Tổng hợp: hệ thống và phản chứng, chấm, đối chiếu Clarify, kiểm độc lập, đề xuất Gate 2

**Status:** 🟡 In progress
**Source:** Owner, 2026-11-10: *"hãy discover giúp toi"* (SRC-256)
**Risk:** 🟡 — Kết luận phải có bằng chứng để owner duyệt Gate 2
**Size:** M
**Epic:** [EPIC-007](../README.md)
**Gate:** Discover
**Depends on:** EPIC-007A, EPIC-007B

---

## 1. Context and problem
Gom mười mảng thành kết luận Gate 2 cho AMN-11 ([Discover của ngách](../../../../Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md)).

## 2. Evaluation criteria
[Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) §1 (bốn lớp), §5 (đối chiếu Clarify).

## 3. Acceptance criteria
- [x] 1. DA-10: ba câu hỏi bác bỏ, ba bẫy, TR-1 đến TR-5, vòng phản hồi (Discover §4 DA-10).
- [x] 2. Bốn lớp chấm, mỗi ô ✅ nêu mảng và nguồn (§5); CR-33 ❔ chờ Q-018.
- [x] 3. Mọi dòng Niche-Criteria §5 có trả lời, phase hoặc mâu thuẫn (§6); R-20 đến R-23 ở Approach §7; A13 đến A16 ở sổ giả định; DS-1 đến DS-5.
- [x] 4. Niche.md, sổ ngách, So sánh ứng viên, chỉ mục, bảng công việc cập nhật.
- [ ] 5. Kiểm độc lập (Framework §8 quy tắc 1) xong, lỗi chặn đã sửa.
- [ ] 6. Owner quyết Gate 2 (C7), G2, DL1, C1, chỗ của AMN-9, Q-018.

## 4. Approach
Chấm theo Niche-Criteria; phản chứng theo Failure-Traps; kiểm độc lập bằng một trợ lý mới.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md` | §4 DA-10, §5 đến §7 |
| `Docs/Niches/AMN-11_Software-Engineering-Thinking/Niche.md` | Hồ sơ ngách |

## 6. Verification
`python3 .github/scripts/check_docs.py`; kiểm độc lập.

## Resume
- **Last verified (2026-11-10):** Discover mỏng viết xong, các sổ đã cập nhật; bộ kiểm tài liệu chạy.
- **Unchecked:** tiêu chí 5 (kiểm độc lập), 6 (owner).
- **Blocker:** không.
- **Next action:** chạy kiểm độc lập bản Discover, sửa lỗi chặn, rồi gửi owner đề xuất Gate 2 (§7 của Discover).
