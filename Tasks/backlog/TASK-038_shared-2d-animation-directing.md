# TASK-038 — Đưa quy trình đạo diễn 2D animation thành hướng dẫn dùng chung

**Status:** ✅ Done (2026-12-21)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner, yêu cầu dùng lại phương pháp đạo diễn 2D animation cho nhiều kênh, 2026-12-21. [D-247](../../Docs/Decisions/D-247_shared-2d-animation-direction.md).

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Chỉ thị owner | Phương pháp dùng cho nhiều kênh | Authoritative | 2026-12-21 |
| [Storyboard Pilot 01](../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | Dàn cảnh, panel, hành động và nhịp chuyển | Reference | AMN-15 long |

### 1.4 Scope

- **In-scope:** Hướng dẫn dùng chung, điểm gọi từ blueprint và storyboard, mục lục và kiểm tra hướng dẫn.
- **Out-of-scope:** Đổi tự động format từng kênh hoặc sản xuất một video.
- **Invariants to preserve:** Quy chuẩn riêng của ngách, bản lời đã chọn và các cổng duyệt.

## 3. Acceptance criteria

- [x] 1. Hướng dẫn dùng được từ bản lời hoặc hành động đến storyboard, artwork và animatic (yêu cầu owner, D-141).
- [x] 2. Điểm gọi hiện diện ở blueprint, storyboard, sơ đồ profile và glossary (C7).
- [x] 3. Rà C1–C7, liên kết và render Mermaid (tiêu chí C1–C7).

## 5. Output

`.agents/skills/direct-2d-animation/SKILL.md` và điểm gọi trong [Genre Profiles](../../Docs/Documentary-System/README.md#11-phân-nhánh-theo-loại-ngách-genre-profiles--chống-mỏ-neo).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc thử theo ba đầu vào | Cùng một luồng từ beat đến kiểm nhịp | AMN-15 dùng thoại và inset phản ứng. AMN-17 dùng lời dẫn và mốc lộ ý. Cảnh 2D không thoại bám hành động và tiếng động. | Pass |
| 2 | Kiểm điểm gọi và phạm vi | Chỉ có một hướng dẫn, gọi đúng mức | Blueprint dùng ở mức định hướng, storyboard dùng ở mức shot, profile và glossary lập chỉ mục. | Pass |
| 3 | Rà C1–C7 và chạy Mermaid CLI | Có phép kiểm theo bước, giữ thẩm quyền duyệt, đồ thị chạy được | Hướng dẫn 46 dòng, mô tả 194 ký tự, tám liên kết hợp lệ. Mermaid CLI 11.17.0 xuất SVG. | Pass |

**Independent review:** Không yêu cầu ở lượt ghi hướng dẫn. Kiểm duyệt tiền kỳ độc lập của video theo luồng hiện hành.
