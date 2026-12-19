# TASK-031 — Chính sách Reels và brief BN-01

**Status:** ✅ Done (2026-12-19)

**Task type:** Research

**Reasoning demand:** High

**Readiness:** Ready

**Source:** Owner duyệt Gate 2 theo [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md) và giao rà Reels, lên brief ngay trong workspace hiện tại.

## At a glance

| Mục | Nội dung |
| :--- | :--- |
| Đầu ra | [Rà chính sách Reels](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/Reels-Policy-Review.md) · [Brief tập 1](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md) |
| Tình trạng | QG-1 CONDITIONAL PASS. Thực thi sau brief chờ suất trong danh mục, theo D-239 |

### 1.3 Required inputs

| Input | Section | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md) | Phạm vi và căn cứ | Authoritative | 2026-12-19 |
| [Discover BN-01](../../Docs/Niches/AMN-17_Boc-Nghia/Research/BN-01_Discover.md) | Ba tình huống và điều còn đứng | Reference | TASK-030 |

### 1.4 Scope

- **In-scope:** Quyết định Gate 2, kiểm quy tắc Reels, định hướng, bản đồ nguồn và requirements của brief BN-01.
- **Out-of-scope:** Xác minh sổ dữ kiện Tầng 2 đầy đủ, viết thoại, sản xuất, tạo tài khoản hoặc đăng.
- **Invariants to preserve:** Giữ góc hẹp, phản ví dụ, yêu cầu quyền và nhãn. Giữ suất De-risk theo D-202 và D-223.

## 3. Acceptance criteria

- [x] 1. Rà nguồn Meta chính thức và ghi cách áp dụng vào nội dung, đề xuất, kiếm tiền và nhãn (C5, R-55, A55).
- [x] 2. Brief có luận điểm, nguồn, phản ví dụ, PB, AX và khả năng kiểm hai nền tảng (O4, AC5, AX-1, AX-2, AX-3, AX-4).
- [x] 3. Gate 2 và QG-1 ghi riêng, tình trạng suất rõ (C3, C7, R-42).

## 6. Verification

| AC | Phép kiểm | Kết quả mong đợi | Bằng chứng | Kết quả |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu chính sách gốc với mô tả tập | Phân biệt kiểm bàn giấy với kết quả thực thi | [Rà Reels](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/Reels-Policy-Review.md) | Pass |
| 2 | Rà nội dung và truy vết | Ba tình huống, phản chứng và yêu cầu kiểm | [Brief](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md) | Pass |
| 3 | So trận cổng và quyết định | Phạm vi duyệt, suất và điều kiện Tầng 2 rõ | [Tracking](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/TRACKING.md) | Pass |

**Independent review:** Tự rà trong phạm vi task. Kiểm độc lập tạm dừng theo D-041.
