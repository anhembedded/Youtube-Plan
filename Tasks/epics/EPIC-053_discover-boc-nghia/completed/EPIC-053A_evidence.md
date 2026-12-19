# EPIC-053A — Khảo sát bằng chứng AMN-17

**Status:** ✅ Done (2026-12-19)

**Task type:** Research

**Reasoning demand:** High

**Readiness:** Ready

## At a glance

| Mục | Nội dung |
| :--- | :--- |
| Phạm vi | DA-1 đến DA-9, theo [D-238](../../../../Docs/Decisions/D-238_amn17-discover-only-cap-exception.md) |
| Tiêu chí | Mỗi mảng có bằng chứng đã đọc hoặc ghi khoảng trống. Mẫu tìm kiếm lưu truy vấn, thứ hạng và cách phân biệt đối chứng |
| Xác minh | [Discover §4](../../../../Docs/Niches/AMN-17_Boc-Nghia/Research/Discover.md#4-evidence-areas) và các bản lưu nguồn |

### 1.3 Required inputs

| Input | Section | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-238](../../../../Docs/Decisions/D-238_amn17-discover-only-cap-exception.md) | Quyết định và hệ quả | Authoritative | 2026-12-19 |
| [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) | §4 | Authoritative | v1.4 |
| [Kho đề tài AMN-17](../../../../Docs/Niches/AMN-17_Boc-Nghia/Research/Topic-Pool.md) | BN-01 đến BN-12 | Reference | SRC-644 |

### 1.4 Scope

- **In-scope:** Nguồn công khai, mẫu kết quả tìm kiếm và câu trả lời DA-1 đến DA-9.
- **Out-of-scope:** Kịch bản, tài khoản, video và quyết định Gate 2.
- **Invariants to preserve:** Một phiên tối đa 3 giờ, ưu tiên nguồn gốc, ghi giới hạn mẫu và tôn trọng C1.

## 3. Acceptance criteria

- [x] 1. Chín mảng có nguồn đã đọc hoặc lý do nêu rõ nếu chỉ đo được trên video thật.
- [x] 2. Mẫu công khai có mục đối chứng, truy vấn, metadata và sai lệch khi lấy mẫu.

## 6. Verification

| AC | Phép kiểm | Kết quả mong đợi | Evidence | Kết quả |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà từng mục DA-1 đến DA-9 | Đủ 9 mục có căn cứ và khoảng trống | [Discover §4](../../../../Docs/Niches/AMN-17_Boc-Nghia/Research/Discover.md#4-evidence-areas) | Pass |
| 2 | Đếm dòng và ID riêng, xem quy ước lấy mẫu | Hai mẫu có truy vấn và dữ liệu đối chiếu | [83 video](../../../../Docs/Evidence/SRC-645.tsv) · [25 Short](../../../../Docs/Evidence/SRC-646.tsv) | Pass |

**Independent review:** Phiên này tự rà nguồn. Kiểm độc lập tạm dừng theo D-041.

## Notes

Mẫu dựa trên kết quả công khai. Số liệu kênh mới và chi phí sản xuất giữ mở.
