# TASK-040 — Thêm lượt phản biện đạo diễn vào quy trình trang truyện

**Status:** ✅ Done (2026-12-21)
**Task type:** Design
**Reasoning demand:** Medium
**Readiness:** Ready
**Priority:** P2
**Source:** Owner yêu cầu bổ sung lượt phản biện và đối chiếu bản đạo diễn truyện tranh trực thăng v1.4 do owner cung cấp.

### 1.3 Required inputs

| Input | Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-248](../../Docs/Decisions/D-248_comic-page-direction-handoff.md) | Phạm vi đạo diễn và bàn giao | Authoritative | 2026-12-21 |
| [Mẫu trang hiện hành](../../Docs/Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) | Bố cục, prompt, cue và bàn giao | Reference | D-248 |
| Bản đạo diễn truyện tranh trực thăng do owner gửi | Bản đồ hành trình, trạng thái lộ ô, prompt và kiểm crop | Reference | v1.4 |

### 1.4 Scope

- **In-scope:** Lượt phản biện trước tạo hình, cách ghi phát hiện, cập nhật mẫu từ các bài học dùng được cho nhiều kênh.
- **Out-of-scope:** Chuyển nội dung, lời đọc hoặc mỹ thuật từ bản v1.4 vào ngách khác.
- **Invariants to preserve:** Kịch bản đã chọn, quyền và tính chính xác của hình, quy trình duyệt độc lập.

## 3. Acceptance criteria

- [x] 1. Lượt phản biện nêu được các điểm mù về diễn xuất, nhịp lộ, thứ tự đọc, điểm nối, nhịp nhiều trang và khả năng dựng.
- [x] 2. Mẫu có nơi ghi nhận xét và bổ sung phần hành trình, trạng thái lộ ô và crop đo trên ảnh thật.
- [x] 3. Luồng Tầng 6 gọi phản biện trước prompt và kiểm lại trên animatic khi có, giữ quyền duyệt theo hồ sơ hiện hành.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc thử cặp trang L01 → L02 trong v1.4 | Bắt được nguy cơ lộ payoff sớm và tách đầu nối khỏi hiệu ứng | L02.K02 phải còn khuất khi vào trang. Kiểm ở mức bố cục trước khi có ảnh và kiểm lại khung đầu/giữa/cuối khi ráp. | Pass |
| 2 | Đối chiếu bố cục và checklist cuối v1.4 | Tách thiết kế dự kiến khỏi crop đã đo trên asset và giữ lựa chọn hình theo từng trang | Mẫu bổ sung hành trình, trạng thái lộ ô và crop/mask sau khi có hình. Đếm 39 trang/100 panel Long và 4 trang/10 panel Short, mốc panel liên tục trên bản thiết kế. | Pass |
| 3 | Rà điểm gọi, chạy Mermaid CLI và kiểm tài liệu | Phản biện nằm trước prompt và có chỗ ghi recheck nếu có animatic | Sơ đồ mới render, hai lần rà có nguồn minh chứng riêng theo trạng thái sản xuất. | Pass |

**Independent review:** Lượt cập nhật quy trình chung. Kiểm duyệt độc lập của từng video theo cổng hiện hành.
