# TASK-043 — Thêm quy trình đạo diễn âm thanh truyện tranh

**Status:** ✅ Done (2026-12-22)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner, [D-250](../../Docs/Decisions/D-250_comic-sound-direction.md).

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| D-250 | Điểm gọi và sơ đồ bàn giao | Authoritative | 2026-12-22 |
| [Workflow 06](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md) | Bốn lớp nghe, khoảng lặng và cổng QG-6 | Authoritative | Quy trình hiện hành |
| [Mẫu trang](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) | Liên kết page/panel/cue | Reference | D-248, D-249 |

### 1.4 Scope

- **In-scope:** Hướng dẫn đạo diễn âm thanh riêng, mục cue trong 06b, điểm gọi từ storyboard và bàn giao dựng.
- **Out-of-scope:** Thu hoặc tạo âm thanh, phối và xuất bản một tập.
- **Invariants to preserve:** Bản lời và phong cách kênh, nguồn âm thanh, các cổng duyệt hiện hành.

## 3. Acceptance criteria

- [x] 1. Quy trình nêu thời điểm gọi, nguồn phải đọc, cách báo thiếu và cách đánh dấu timing tạm.
- [x] 2. Có các bước định hướng nghe, đặt cue, nghe thử và bàn giao với mã cue tra được hai chiều.
- [x] 3. Nối storyboard Tầng 6, 06b và Vidkit theo đúng phạm vi, kiểm sơ đồ và liên kết.

## 5. Output

`.agents/skills/direct-comic-audio/SKILL.md`, [mẫu 06b](../../Docs/Documentary-System/common/artifact-templates/06b_AUDIO_DESIGN.template.md), [mẫu trang comic](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà điểm gọi và ca thiếu take | Có thể định hướng cue tạm từ lời, vẫn chờ take để khóa nhịp | Luồng Tầng 6 nạp bản lời, trang, mỹ thuật âm thanh, 05b nếu có và nguồn stock | Pass |
| 2 | Áp thử lên cảnh lộ hồ sơ BN-01 | Tiếng quán liền qua nhiều ô; tiếng giấy là phương án thử A/B; khoảng giữ neo vào câu chốt | Mẫu 06b chứa sáu trường cue. ID và điểm neo ghi lại ở storyboard. Thiết kế tạm chờ bản thu, chưa có kết quả nghe. | Pass |
| 3 | Kiểm cấu trúc và đường dẫn, render Mermaid | Hướng dẫn mới có trigger, kết nối storyboard và bước dựng, không thay đổi cổng duyệt | Mermaid CLI render. Đã kiểm tên, số dòng, liên kết, bốn điểm tham chiếu và sáu trường cue. | Pass |

**Independent review:** Quy trình mới được rà ở cấp tài liệu. Kiểm duyệt độc lập của từng tập áp dụng tại cổng hiện hành.
