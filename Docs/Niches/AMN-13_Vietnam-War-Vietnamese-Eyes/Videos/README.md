# AMN-13: Videos và dự án video

**Thuật ngữ:** [Vocabulary §4](../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md).

## At a glance
- **Việc:** mục lục các dự án dựng vidkit của ngách AMN-13; mỗi dự án có mã `VP-nnn` vĩnh viễn, một dãy số chung cho cả repo.
- **Không làm:** chép nội dung kịch bản hay kết quả (nằm trong thư mục từng video).
- **Giới hạn:** VP-012 đã có 27 tệp giọng được Owner chấp nhận và phụ đề nháp; cảnh dựng chưa hoàn tất.
- **Xong khi:** mọi dự án của ngách có hàng ở bảng dưới.
- **Tiếp theo:** căn phụ đề và dựng bản dài.
- **Tiếp theo:** số dự án mới lấy theo dãy chung toàn kho bằng `video-new`.

## Mở một video AMN-13 mới

Khởi tạo bằng [`init_video.py`](../../../Documentary-System/scripts/init_video.py) theo [mẫu video của hệ thống](../../../Documentary-System/niche-template/videos/_video-template/README.md) và bộ mẫu V3 (`WORKFLOW_01..08`). Hồ sơ khởi tạo dẫn đến [luật ngách](../rules/), khóa rõ **Format Profile (`SHORT-ONLY` / `LONG-FIT` / `DUAL-SPLIT`)** ngay tại Tầng 1, và mỗi gói xuất bản nhận [mẫu Research Notes](../Channel/Episode-Research-Notes.template.md). Kiểm các sản phẩm bàn giao theo [CH-9](../rules/02_EVIDENCE_RULES.md#5-công-khai-chứng-cứ-cho-khán-giả-ch-9) và [chuẩn CTA](../rules/03_STYLE_GUIDE.md#13-cta-và-màn-hình-kết-cho-phim-dài).

## Hồ sơ biên tập đang mở

| Video | Phạm vi | Trạng thái |
| :--- | :--- | :--- |
| [The Strategic Hamlet Program](strategic-hamlet-program-1962-1963/01_EDITORIAL_DIRECTION.md) | Tập 1 · Cơ chế chương trình · 8–10 phút | Bản dài EN (`VP-014_en`) đã qua [`HG-3`](strategic-hamlet-program-1962-1963/long/en/08_FINAL_QC.md) (Owner duyệt 2026-11-22, chờ đăng); các nhánh `short/` & `long/vi` chờ khởi động theo V3 |
| [The Fence Around the Village](the-fence-around-the-village/01_EDITORIAL_DIRECTION.md) | Tập 2 · Đời sống cư dân · 8–10 phút | Bản dài EN (`VP-016_en`) đã dựng xong `1080p` (`426.77 s`, chờ Owner kiểm điện thoại `HG-3`); bản dài VI xong kịch bản `05`, chờ rà soát & Tầng 6–8 V3 |
| [Who Controlled the Village?](who-controlled-the-village/01_EDITORIAL_DIRECTION.md) | Tập 3 · Kết quả chiến lược · Thời lượng tự nhiên (`16:9`, `D-163`) | Bản dài EN (`VP-021_en` · `Pass F+`) đã dựng `--quality final` (`533.63 s` / `8:53.63`, `-14.5 LUFS`, `0` FLAG, `sha256_12: 043c62bb16fd`), đang chờ Owner kiểm điện thoại `HG-3` |
| [What Vietnam Teaches Its Children About the War](how-vietnam-explains-victory-1975/01_EDITORIAL_DIRECTION.md) | Standalone · Ký ức hậu chiến & Triết lý quân sự (`DUAL-SPLIT`: Long `16:9` thời lượng tự nhiên + Short `9:16`) | `🟡 CONDITIONAL PASS (QG-1)` (`v1.1` theo Owner Review `SRC-529`, [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md)): đã khóa hướng `Track EN` (`Evidentiary T4/T1` + `Illustrative T8 CED-01`); giữ nguyên lịch ưu tiên cho tới khi Owner kích hoạt Tầng 2 |
| [Ấp chiến lược: Có thể ép buộc con người trở nên tự do?](strategic-hamlets-loyalty-by-fence/01_EDITORIAL_DIRECTION.md) | Standalone `Channel-vi/` (`Track VI`) · Philosophical History Essay (`LONG-FIT`: `16:9`, ~14 phút) | `🟢 HG-1 PASS` ([03](strategic-hamlets-loyalty-by-fence/long/03_DIRECTOR_BLUEPRINT.md) `v1.1` + [D-198](../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) `Accepted`), `🟢 QG-4` ([04 v1.1](strategic-hamlets-loyalty-by-fence/long/04_STORY_ARCHITECTURE.md)) & `🟢 QG-5` ([05](strategic-hamlets-loyalty-by-fence/long/vi/05_SCRIPT.md), [05b](strategic-hamlets-loyalty-by-fence/long/vi/05b_VOICE_PRODUCTION.md)); sẵn sàng mở Tầng 6 (`write-storyboard`) |

Cách kết và CTA dùng chung cho ba tập nằm ở [định hướng series §0.6](strategic-hamlet-program-1962-1963/01_EDITORIAL_DIRECTION.md#06-cách-kết-và-dẫn-xem-tiếp).

## 1. Dự án video
| ID | Video | Bản | Thư mục dự án | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| VP-005 | `gulf-of-tonkin-1964` | tiếng Việt | [`gulf-of-tonkin-1964/produce/VP-005_vi/`](gulf-of-tonkin-1964/produce/VP-005_vi/README.md) | đã khai; `scenes.json` nháp cho SC-4 và SC-5 dùng `footage-clip`; chờ giọng và phụ đề |
| VP-011 | `gulf-of-tonkin-1964` | en | [`gulf-of-tonkin-1964/produce/VP-011_en/`](gulf-of-tonkin-1964/produce/VP-011_en/README.md) | just made by `video-new`, not built |
| VP-012 | `gulf-of-tonkin-1964` | long en | [`gulf-of-tonkin-1964/produce/VP-012_en/`](gulf-of-tonkin-1964/produce/VP-012_en/README.md) | Bản dựng chuẩn 27 beat thuần tư liệu đã xuất `build/gulf-of-tonkin-1964.mp4` và 46 contact sheets |
| VP-013 | `gulf-of-tonkin-1964` | long en (A/B AI visual) | [`gulf-of-tonkin-1964/produce/VP-013_en/`](gulf-of-tonkin-1964/produce/VP-013_en/README.md) | Bản dựng đối chiếu A/B tích hợp 14 tranh minh họa AI (`VA-81`..`VA-94`) và hiệu ứng động, đã xuất `build/gulf-of-tonkin-1964.mp4` |
| VP-014 | `strategic-hamlet-program-1962-1963` | en | [`strategic-hamlet-program-1962-1963/produce/VP-014_en/`](strategic-hamlet-program-1962-1963/produce/VP-014_en/README.md) | 16 cảnh, 92 bố cục, bản cuối 8:22.73 (`506.73 s`), đã ký `HG-3` (2026-11-22), chờ đăng |
| VP-016 | `the-fence-around-the-village` | en | [`the-fence-around-the-village/produce/VP-016_en/`](the-fence-around-the-village/produce/VP-016_en/README.md) | Bản dựng `1080p` hoàn chỉnh (`426.77 s`, `-14.4 LUFS`, `0` FLAG), chờ Owner kiểm điện thoại `HG-3` |
| VP-017 | `gulf-of-tonkin-1964` | tiếng Việt (2D Comic Spike) | [`gulf-of-tonkin-1964/produce/VP-017_vi/`](gulf-of-tonkin-1964/produce/VP-017_vi/README.md) | `EPIC-020` · đang dựng gói spike tiếng Việt |
| VP-021 | `who-controlled-the-village` | en | [`who-controlled-the-village/produce/VP-021_en/`](who-controlled-the-village/produce/VP-021_en/README.md) | Bản dựng `1080p` hoàn chỉnh (`Pass F+` · `533.63 s` / `8:53.63`, `-14.5 LUFS`, `-1.4 dBTP`, `0` FLAG, `sha256_12: 043c62bb16fd`, `0` `c2pa`), chờ Owner kiểm điện thoại `HG-3` |
| VP-025 | `who-controlled-the-village` | vi | [`who-controlled-the-village/produce/VP-025_vi/`](who-controlled-the-village/produce/VP-025_vi/README.md) | just made by `video-new`, not built |
