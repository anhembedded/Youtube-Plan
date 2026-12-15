# EPIC-049B — Brief và kịch bản video thử đầu của AMN-16

**Status:** 🟡 In progress
**Task type:** Design
**Reasoning demand:** High
**Readiness:** Draft — chờ owner duyệt kịch bản
**Source:** [D-223](../../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-049](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-049A](../completed/EPIC-049A_sources-and-rights.md)

---

## 1. Context and problem
Chủ đề đầu đề xuất: Aladdin không có trong bản gốc, người kể là Hanna Diyab. Kịch bản nguyên bản, có bình luận (tránh nội dung không xác thực, `R-49`), kèm bản ghi lý do khai nhãn (`R-48`).

## 3. Acceptance criteria
- [x] 1. (`R-49`, `A46`) Brief và kịch bản nguyên bản có bình luận, mọi chi tiết có nguồn (`SRC-562`, `SRC-570`) (2026-12-15, [Pilot-Brief](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Pilot-Brief.md), [S1](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/S1_aladdin-hanna-diyab.md)).
- [x] 2. (`R-48`, `A45`) Bản ghi lý do khai nhãn "không dành cho trẻ em" viết cho video (Pilot-Brief §4).
- [ ] 3. Owner duyệt kịch bản.
- [x] 4. `check_docs.py` đạt 0 lỗi (2026-12-15).

## Resume
- **Last verified:** 2026-12-15: brief `Pilot-Brief.md` (PB-1 đến PB-11, bản ghi lý do khai nhãn) và kịch bản `S1_aladdin-hanna-diyab.md` (9 cảnh, 320 từ, ước tính 125 đến 145 giây) viết xong; năm hình đã chép vào `images/`; `check_docs.py` 0 lỗi. Chỉ dựa trên hai nguồn thứ cấp (SRC-562, SRC-570).
- **Unchecked criteria:** 3 (owner duyệt kịch bản).
- **Blocker:** chờ owner đọc và duyệt kịch bản.
- **Next action:** sửa theo ý owner; khi duyệt, đóng 049B và mở 049C (cần owner duyệt giọng, công cụ, nhạc, phông chữ trước khi dựng).
