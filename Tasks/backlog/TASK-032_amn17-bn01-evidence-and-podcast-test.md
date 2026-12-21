# TASK-032 — Khóa bằng chứng và thử podcast có thoại cho BN-01

**Status:** 🟡 In progress · tạm dừng ở mẫu thử (2026-12-19)

**Task type:** Research

**Reasoning demand:** High

**Readiness:** Blocked · chờ owner xem và xác định bước tiếp

**Source:** Owner, 2026-12-19, [D-240](../../Docs/Decisions/D-240_amn17-activate-bn01-narrow-derisk.md).

## At a glance

| Mục | Nội dung |
| :--- | :--- |
| Bằng chứng | [Sổ nguồn Tầng 2](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/02_SOURCE_DOSSIER.md) khóa mệnh đề, phản chứng, giới hạn và vai trò hình |
| Mẫu | [Podcast thử](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/short/vi/preview/README.md) có thoại, hình thay theo tình huống và phụ đề |
| Phạm vi | Một phiên De-risk hẹp cho BN-01 trong workspace hiện tại |

### 1.3 Required inputs

| Input | Section | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-240](../../Docs/Decisions/D-240_amn17-activate-bn01-narrow-derisk.md) | At a glance, phạm vi và truy vết | Authoritative | 2026-12-19 |
| [Brief](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md) | Mệnh đề sơ bộ, phản chứng và điều kiện QG-1 | Authoritative | D-239, brief v0.1 |
| [Discover riêng](../../Docs/Niches/AMN-17_Boc-Nghia/Research/BN-01_Discover.md) | Ba tình huống | Reference | TASK-030 |

### 1.4 Scope

- **In-scope:** Hồ sơ Tầng 2, kiểm ba ảnh minh họa mới và một mẫu dọc có thoại.
- **Out-of-scope:** Thiết kế Tầng 3, hoàn thiện kịch bản cả tập, xuất bản, tạo kênh.
- **Invariants to preserve:** Giữ câu hỏi hẹp, quy gán lời tự thuật, giữ phản ví dụ, ghi nhãn minh họa, giữ phạm vi một tập và chuẩn C1/C5.

## 3. Acceptance criteria

- [x] 1. Mọi mệnh đề trong phạm vi Tầng 2 có phân loại, nguồn, giới hạn và phản chứng (DS-6, AX-3, R-54, R-56).
- [x] 2. Mẫu dọc có tiếng nói, hình thay theo nội dung và phụ đề, không dùng hình làm chứng cứ (A55, AX-2, PB-3, PB-4, PB-6).
- [ ] 3. Ghi trạng thái cổng và xác nhận phạm vi tiếp theo sau khi owner xem (D-240, C3, C7, R-58).

## 6. Verification

| AC | Phép kiểm | Kết quả mong đợi | Bằng chứng | Kết quả |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Mở lại nguồn khi kiểm F-01, F-03, F-05 | Đúng lời kể và giới hạn | [Sổ nguồn](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/02_SOURCE_DOSSIER.md#2-sổ-mệnh-đề-đã-khóa) | Pass |
| 2 | Kiểm stream, khung ở các mốc và nhãn minh họa | Tệp có hình dọc, giọng, phụ đề và thay hình đúng ba tình huống | [Hồ sơ mẫu](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/short/vi/preview/README.md) | Pass |
| 3 | So trạng thái cổng và phạm vi theo quyết định đã có | Trạng thái chính thức khớp xác nhận của owner | [Tracking](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/TRACKING.md) | Not done |

**Independent review:** Đã tự rà. Kiểm độc lập tạm dừng theo D-041.

## Resume

- Bản sổ nguồn và mẫu thử 43,875 giây đã có cục bộ. Clip giải mã được cả hình lẫn tiếng.
- Owner hỏi tình trạng và nói chưa duyệt. Dừng ở mẫu, chưa ghi quyết định mới, chưa commit hoặc push.
- D-241 duyệt tám DNA và Tầng 0, giao rà brief ở cấp tài liệu. Cổng còn mở và bản thử vẫn chờ owner xem. Không chạy thêm bước sản xuất trong lượt này.
- Owner đã chọn bản kịch bản [SRC-683](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md). Bước tài liệu còn mở là rà nguồn các mệnh đề trong bản sáu phần; mẫu thử 44 giây chỉ giữ làm mốc kiểm định dạng cũ.
- Theo SRC-684, rút mẫu 44 giây khỏi đường làm tập. Sổ nguồn cũ được tham chiếu trong 05. Tầng 5 hoạt động theo Tracking và không dùng lượt nghiệm thu mẫu cũ làm phụ thuộc.
- SRC-685 xác nhận dùng nguyên văn bản Tầng 5 cho video bình luận xã hội. Bản viết lại và hồ sơ giọng cũ đã rút khỏi luồng làm tập.
- SRC-686 làm rõ quy trình bình luận xã hội riêng. Theo Tracking dùng đúng bản 05 nguyên văn. Brief short và mẫu đã tách khỏi hồ sơ hiện hành.
