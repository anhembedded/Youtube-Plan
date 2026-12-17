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
| [What Vietnam Teaches Its Children About the War](how-vietnam-explains-victory-1975/01_EDITORIAL_DIRECTION.md) | Standalone · Ký ức hậu chiến & Triết lý quân sự (`DUAL-SPLIT`: Long `16:9` thời lượng tự nhiên + Short `9:16`) | `⏸️ BACKLOG — DEFERRED` ([D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md), `2026-12-12`): giữ nguyên `QG-1 CONDITIONAL PASS (v1.1)` + [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md), tạm hoãn Layer 2 để ưu tiên series 10 video tăng trưởng kênh |
| [Ấp chiến lược: Có thể ép buộc con người trở nên tự do?](strategic-hamlets-loyalty-by-fence/01_EDITORIAL_DIRECTION.md) | Standalone `Channel-vi/` (`Track VI`) · Philosophical History Essay (`LONG-FIT`: `16:9`, ~14 phút) | `🟢 HG-1 PASS` ([03](strategic-hamlets-loyalty-by-fence/long/03_DIRECTOR_BLUEPRINT.md) `v1.1` + [D-198](../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) `Accepted`), `🟢 QG-4` ([04 v1.1](strategic-hamlets-loyalty-by-fence/long/04_STORY_ARCHITECTURE.md)) & `🟢 QG-5` ([05](strategic-hamlets-loyalty-by-fence/long/vi/05_SCRIPT.md), [05b](strategic-hamlets-loyalty-by-fence/long/vi/05b_VOICE_PRODUCTION.md)); sẵn sàng mở Tầng 6 (`write-storyboard`) |

### Series 10 Video Ưu tiên Thử nghiệm (`D-215`, `Track EN`)

Triết lý: *Military History as Entertainment, Discovery and Understanding* ([D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md) · [Topic-Pool](../topic-pool/Topic-Pool.md) · [Cố vấn gốc](../Idea/Military-Encyclopedia-and-Content-Pillars/Advisory.md)). Thời lượng thử chỉ để hình dung format, không phải quota cứng (`D-163`).

| Thứ tự | Video | Trụ cột & Thời lượng thử | Trạng thái |
| :---: | :--- | :--- | :--- |
| **01** | [The Weapons of the Vietnam War Explained](weapons-of-the-vietnam-war-explained/TRACKING.md) | 01 · Military Encyclopedia | `long/en` (`VP-039_en`, `08:46`) đã dựng xong & Owner xác nhận đã đăng (`2026-12-14`); `short/en` (`VP-040_en`, `63.10 s`) đạt `🟢 QG-6 PASS` & `🟢 QG-7 PASS`, đang chờ Owner duyệt `🔴 HG-2`. |
| **02** | [The Vietnam War Explained Through Its Major Battles](vietnam-war-explained-through-major-battles/TRACKING.md) | 02 · Battle Timeline (`15–25 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #2 |
| **03** | [The Helicopters of the Vietnam War Explained (`EP-03`)](every-type-of-vietnam-war-helicopter-explained/TRACKING.md) | 01 · Military Encyclopedia (`8–12 phút`) | `🟢 QG-7 PASS` + **`🟢 HG-2 Approved (SRC-610)`** — `short/en` (`VP-044_short_en`) **`🟢 PASS HG-3`** (`SRC-611`); `long/en` (`VP-045_en`) đã dựng xong **`--quality final` `1080p`** (`464.321 s`, `b78d7370d5ee`, `78.93 MiB`, `-14.6 LUFS / -1.1 dBTP`, `0` FLAG, `S01` chia 3 màn hình + toàn cảnh khí tài `BP-07`), đang chờ Owner kiểm **`🔴 HG-3`**. |
| **04** | [The Armies of the Vietnam War Explained](armies-of-the-vietnam-war-explained/TRACKING.md) | 01 · Military Encyclopedia (`8–12 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #4 |
| **05** | [Two Different Ways of Fighting the Vietnam War](two-different-ways-of-fighting-vietnam-war/TRACKING.md) | 03 · Military Analysis (`10–15 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #5 |
| **06** | [The Tanks and Armored Vehicles of the Vietnam War](tanks-and-armored-vehicles-of-vietnam-war/TRACKING.md) | 01 · Military Encyclopedia (`8–12 phút`) | 🟢 **Đã dựng `--quality final` & Publish Pack (`VP-041_en` & `VP-042_en`)** · 🟡 Chờ Owner kiểm điện thoại 🔴 **`HG-3`** (`2026-12-16`): [`long/en`](tanks-and-armored-vehicles-of-vietnam-war/long/en/08_FINAL_QC.md) (`468.50 s`, `08b76728eb8c`, `109.77 MiB`, `-14.5 LUFS / -1.0 dBTP`, `3` thumbnail `16:9`) & [`short/en`](tanks-and-armored-vehicles-of-vietnam-war/short/en/08_FINAL_QC.md) (`58.80 s`, `06cb26b68e16`, `10.33 MiB`, `-14.2 LUFS / -1.1 dBTP`, `cover_9x16.jpg`). |
| **07** | [The Vietnam War Explained in Maps](vietnam-war-explained-in-maps/TRACKING.md) | 02 · Battle Timeline (`12–18 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #7 |
| **08** | [The Military Doctrines of the Vietnam War](military-doctrines-of-the-vietnam-war/TRACKING.md) | 03 · Military Analysis (`10–15 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #8 |
| **09** | [What Soldiers Carried in the Vietnam War](what-soldiers-carried-in-the-vietnam-war/TRACKING.md) | 01 · Military Encyclopedia (`8–12 phút`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #9 |
| **10** | [What Does It Mean to Win a War?](what-does-it-mean-to-win-a-war/TRACKING.md) | 04 · Memory & Philosophy / Analysis (`Theo nội dung`) | `⚪ QG-0 PASS` — Đã khởi tạo, xếp hàng #10 |
| **11** | [How Landing Zones Became Traps for Helicopters in the Vietnam War](helicopter-landing-zones-as-traps-vietnam-war/TRACKING.md) *(tên làm việc)* | 03 · Military Analysis *(giả thuyết)* (Long gợi ý `7–8 phút` + Short `45–60 s`) · ngoài series `D-215` | `⚪ QG-0 PASS` — Đã khởi tạo theo yêu cầu Owner (`SRC-642`) |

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
| VP-037 | `weapons-of-the-vietnam-war-explained` | en | [Bản thử mỹ thuật chuyển động](weapons-of-the-vietnam-war-explained/long/en/art-direction-review/VP-037_motion-study/README.md) | 174 giây, bốn trích đoạn đã nghiệm thu mỹ thuật *Historical Editorial Cinema*. |
| VP-038 | `weapons-of-the-vietnam-war-explained` | en | [`VP-038_footage-pilot`](weapons-of-the-vietnam-war-explained/long/en/art-direction-review/VP-038_footage-pilot/asset-register.md) | 135.5 giây, ba trích đoạn ghép footage lịch sử (`D-216`) + `BGM-23/25/26` + `SFX-51/52`, đã duyệt `HG-2`. |
| VP-039 | `weapons-of-the-vietnam-war-explained` | en (Long) | [`weapons-of-the-vietnam-war-explained/produce/VP-039_en/`](weapons-of-the-vietnam-war-explained/produce/VP-039_en/README.md) | Bản dựng chính thức `1920×1080` (`30 fps`, `8:46 / 526 s`, `54` shot, `95/95` TTS `Chuck Miller`, `13` archival clips `VF-02..13`, `sha256_12: c0bd091b9938`); Owner xác nhận đã đăng (`2026-12-14`). |
| VP-040 | `weapons-of-the-vietnam-war-explained` | short en (`9:16`) | [`weapons-of-the-vietnam-war-explained/produce/VP-040_en/`](weapons-of-the-vietnam-war-explained/produce/VP-040_en/asset-register.md) | Short phễu `1080×1920` (`30 fps`, `63.10 s`, `11` shot, `12/12` TTS `Chuck Miller`); hoàn tất `🟢 QG-6 PASS` + `🟢 QG-7 PASS`, chờ Owner duyệt 🔴 `HG-2` trước khi render Tầng 8. |
| VP-041 | `tanks-and-armored-vehicles-of-vietnam-war` | short en (`9:16`) | [`tanks-and-armored-vehicles-of-vietnam-war/produce/VP-041_en/`](tanks-and-armored-vehicles-of-vietnam-war/produce/VP-041_en/asset-register.md) | Bản dựng Short `--quality final` `1080×1920` (`30 fps`, `58.80 s`, `10.33 MiB`, `sha256_12: 06cb26b68e16`, `-14.2 LUFS / -1.1 dBTP`, `0` FLAG, `cover_9x16.jpg`, `Publish-Pack`), **chờ Owner kiểm `🔴 HG-3`**. |
| VP-042 | `tanks-and-armored-vehicles-of-vietnam-war` | long en (`16:9`) | [`tanks-and-armored-vehicles-of-vietnam-war/produce/VP-042_en/`](tanks-and-armored-vehicles-of-vietnam-war/produce/VP-042_en/asset-register.md) | Bản dựng Long `--quality final` `1920×1080` (`30 fps`, `468.50 s / 7:48.50`, `109.77 MiB` ở `build/` ngoài git `D-056`, `sha256_12: 08b76728eb8c`, `-14.5 LUFS / -1.0 dBTP`, `3` thumbnail `16:9`, `Publish-Pack`), **chờ Owner kiểm `🔴 HG-3`**. |
| VP-044 | `every-type-of-vietnam-war-helicopter-explained` | short en (`9:16`) | [`every-type-of-vietnam-war-helicopter-explained/produce/VP-044_short_en/`](every-type-of-vietnam-war-helicopter-explained/produce/VP-044_short_en/README.md) | Bản dựng Short `1080×1920` (`30 fps`, `52.70 s`, `sha256_12: 7348dee9e471`, `0` FLAG), **`🟢 PASS HG-3` (`SRC-611`) — Sẵn sàng đăng YouTube Shorts & Facebook Reels**. |
| VP-045 | `every-type-of-vietnam-war-helicopter-explained` | long en (`16:9`) | [`every-type-of-vietnam-war-helicopter-explained/produce/VP-045_en/`](every-type-of-vietnam-war-helicopter-explained/produce/VP-045_en/project.json) | Bản dựng Long `1920×1080` (`30 fps`, `457.33 s` / `07:37`, `80.79 MiB`, `sha256_12: 9ec20332b818`, `-14.7 LUFS`, `0` FLAG / `0` warning), **chờ Owner kiểm `🔴 HG-3`**. |
