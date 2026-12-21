# TASK-041 — Chuẩn hóa một master mỗi trang và crop từng ô

**Status:** ✅ Done (2026-12-21)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner, [D-249](../../Docs/Decisions/D-249_comic-page-master-first.md).

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| D-249 | Master, crop panel và phạm vi chuyển động | Authoritative | 2026-12-21 |
| [D-248](../../Docs/Decisions/D-248_comic-page-direction-handoff.md) | Mẫu trang và quy trình hiện có | Reference | 2026-12-21 |

### 1.4 Scope

- **In-scope:** Đồng bộ rule, hướng dẫn đạo diễn, mẫu trang và bàn giao Vidkit.
- **Out-of-scope:** Sửa mã Vidkit hoặc dựng tập hoàn chỉnh.
- **Invariants to preserve:** Ý đồ kể chuyện, mỹ thuật của kênh/tập và các cổng duyệt.

## 3. Acceptance criteria

- [x] 1. Mỗi trang có đúng một master làm nguồn và một prompt cho toàn trang.
- [x] 2. Hồ sơ từng ô trỏ về master, crop đo trên ảnh thật và tên tệp đầu ra. Cue chuyển động thuộc về ô hoặc thoại hiển thị.
- [x] 3. Luồng bàn giao đồng nhất giữa rule, Tầng 6 và bước dựng.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà trường prompt và master | Một prompt trên mỗi trang | [Mẫu trang](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) | Pass |
| 2 | Rà ví dụ một trang nhiều ô | Mỗi ô có crop riêng cùng nguồn master, phần thoại thuộc hậu kỳ | [Mẫu trang](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) | Pass |
| 3 | Kiểm tài liệu, sơ đồ và các điểm bàn giao | Cùng mô hình master → crop → ô và thoại | Kiểm tài liệu và render Mermaid, đối chiếu đầu vào Vidkit | Pass |

**Independent review:** Giữ nguyên các bước duyệt độc lập theo tập.
