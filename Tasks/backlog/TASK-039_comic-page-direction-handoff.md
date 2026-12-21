# TASK-039 — Chuẩn hóa bàn giao trang truyện, prompt và chuyển động

**Status:** ✅ Done (2026-12-21)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner, [D-248](../../Docs/Decisions/D-248_comic-page-direction-handoff.md).

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| D-248 | Điểm gọi, đơn vị trang và hợp đồng bàn giao | Authoritative | 2026-12-21 |
| [Storyboard Pilot 01](../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | Quy tắc dàn panel, beat sheet và yêu cầu tạo hình | Reference | Bản long |
| [Vidkit Comic](../../tools/vidkit/docs/modules/comic.md) | Các thao tác hiện có | Reference | Tài liệu mô-đun |

### 1.4 Scope

- **In-scope:** Quy tắc thủ pháp, đầu vào và cách báo thiếu, mẫu trang và mỹ thuật tập, các điểm gọi và bàn giao.
- **Out-of-scope:** Dựng tập, sửa mã Vidkit và áp định dạng mới cho các kênh.
- **Invariants to preserve:** Mỹ thuật đã duyệt, kịch bản đã chọn và các cổng duyệt.

## 3. Acceptance criteria

- [x] 1. Quy tắc chung và điểm gọi Tầng 6 định hướng mỗi trang theo chuyển biến kể chuyện, có cơ chế xử lý đầu vào thiếu.
- [x] 2. Mẫu trang nối mã trang, panel, hình và chuyển động theo cue. Mẫu mỹ thuật của tập dùng khi cần bổ sung lựa chọn riêng.
- [x] 3. Blueprint, storyboard và Vidkit nhận đúng phần việc. Hồ sơ và cổng duyệt hiện hành giữ đúng vai trò.

## 5. Output

`.agents/rules/comic-page-direction.md`, `.agents/skills/direct-2d-animation/SKILL.md`, [mẫu trang](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) và [mẫu mỹ thuật tập](../../Docs/Documentary-System/common/artifact-templates/06_EPISODE_ART_DIRECTION.template.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà nguồn mỹ thuật và các trường hợp thiếu | Mỗi trang có chuyển biến kể chuyện, phần vướng được báo cụ thể | Đối chiếu trang S06 và các trường hợp thiếu bản lời, mỹ thuật, mẫu, asset và timing | Pass |
| 2 | Điền thử bằng một màn lộ chi tiết trong panel | Mã hình và cue nối được từ bố cục sang prompt và thao tác dựng | PG01-A là bàn hẹn, PG01-B là inset hồ sơ. PG01-ART02 là ảnh hồ sơ độc lập. PG01-M01 lộ inset trên cue “vòng phỏng vấn”, timing tạm nếu thiếu take. | Pass |
| 3 | Rà điểm gọi, liên kết, sơ đồ và đối chiếu thao tác Vidkit | Bàn giao theo đúng phạm vi và dùng được các thao tác đã kiểm | Mermaid CLI render; kiểm tài liệu; phép kiểm inset tích hợp chạy qua. Phép kiểm reveal EPIC-044D lỗi ở frame giữa trên cả hai worktree có cùng mã Vidkit. | Pass cho hồ sơ |

**Independent review:** Không yêu cầu cho lượt cập nhật hướng dẫn. Review độc lập vẫn thuộc quy trình từng video.
