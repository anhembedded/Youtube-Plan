# AMN-13: Videos và dự án video

**Thuật ngữ:** [Vocabulary §4](../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md).

## At a glance
- **Việc:** mục lục các dự án dựng vidkit của ngách AMN-13; mỗi dự án có mã `VP-nnn` vĩnh viễn, một dãy số chung cho cả repo.
- **Không làm:** chép nội dung kịch bản hay kết quả (nằm trong thư mục từng video).
- **Giới hạn:** VP-012 đã có 27 tệp giọng được Owner chấp nhận và phụ đề nháp; cảnh dựng chưa hoàn tất.
- **Xong khi:** mọi dự án của ngách có hàng ở bảng dưới.
- **Tiếp theo:** căn phụ đề và dựng bản dài.
- **Tiếp theo:** số dự án mới lấy theo dãy chung toàn kho bằng `video-new`.

## Hồ sơ biên tập đang mở

| Video | Phạm vi | Trạng thái |
| :--- | :--- | :--- |
| [The Strategic Hamlet Program](strategic-hamlet-program-1962-1963/01_EDITORIAL_DIRECTION.md) | Tập 1 · Cơ chế chương trình · 8–10 phút | Đã duyệt Tầng 1 · Chờ duyệt lại Tầng 2 |
| [The Fence Around the Village](the-fence-around-the-village/01_EDITORIAL_DIRECTION.md) | Tập 2 · Đời sống cư dân · 8–10 phút | Đã mở hồ sơ · Chờ lập Tầng 1 |
| [Who Controlled the Village?](who-controlled-the-village/01_EDITORIAL_DIRECTION.md) | Tập 3 · Kết quả chiến lược · 8–10 phút | Đã mở hồ sơ · Chờ lập Tầng 1 |

## 1. Dự án video
| ID | Video | Bản | Thư mục dự án | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| VP-005 | `gulf-of-tonkin-1964` | tiếng Việt | [`gulf-of-tonkin-1964/produce/VP-005_vi/`](gulf-of-tonkin-1964/produce/VP-005_vi/README.md) | đã khai; `scenes.json` nháp cho SC-4 và SC-5 dùng FX-17; chờ giọng và phụ đề |
| VP-011 | `gulf-of-tonkin-1964` | en | [`gulf-of-tonkin-1964/produce/VP-011_en/`](gulf-of-tonkin-1964/produce/VP-011_en/README.md) | just made by `video-new`, not built |
| VP-012 | `gulf-of-tonkin-1964` | long en | [`gulf-of-tonkin-1964/produce/VP-012_en/`](gulf-of-tonkin-1964/produce/VP-012_en/README.md) | Bản dựng chuẩn 27 beat thuần tư liệu đã xuất `build/gulf-of-tonkin-1964.mp4` và 46 contact sheets |
| VP-013 | `gulf-of-tonkin-1964` | long en (A/B AI visual) | [`gulf-of-tonkin-1964/produce/VP-013_en/`](gulf-of-tonkin-1964/produce/VP-013_en/README.md) | Bản dựng đối chiếu A/B tích hợp 14 tranh minh họa AI (`VA-81`..`VA-94`) và hiệu ứng động, đã xuất `build/gulf-of-tonkin-1964.mp4` |
