# EPIC-044 — Vidkit hỗ trợ dynamic comic và chuyển cảnh theo hành động

- **Status:** 🟡 In progress (5/6, 044F đã có candidate chờ Owner xem)
- **Origin:** Owner yêu cầu viết epic để chat khác triển khai FX Vidkit, sau đó cập nhật timeline Pilot theo API đã bàn giao.
- **North star:** [Storyboard Pilot 01, §5.7 Cue sheet](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md).
- **Phases:** Bỏ Charter riêng vì Owner đã chốt phạm vi. Bỏ Discover riêng vì bản dựng hiện tại và code cho phép tái hiện trực tiếp. Kiểm rủi ro trong 044A, 044C và 044D. 044A chốt contract trước khi các task implementation chuyển Ready.
- **Tracking:** [TRACKING.md](TRACKING.md).
- **Dependencies:** [EPIC-042D](../EPIC-042_amn15-complete-pilot01-ecosystem/completed/EPIC-042D_implement-pro014-comic-panel-grammar-in-vidkit.md) đã giao module comic làm nền. 044F đồng bộ kết quả với [EPIC-042F](../EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md).

## 1. Phạm vi đã chốt

1. Khả năng cần phát triển là inset giữ crop và bố cục nội dung trong hệ tọa độ panel khi panel đổi vị trí hoặc kích thước. Hiện polygon resize ảnh theo toàn canvas, rồi mới áp mask, khiến các cue phải chuẩn bị ảnh đăng ký sẵn theo canvas. [Code polygon](../../../tools/vidkit/vidkit/comic/impl/polygon_panel.py)
2. Tận dụng keyframe, mask và các FX hiện có. Thử occlusion theo vật thể ở TR-09 hoặc TR-23 và mở đáp án ở TR-32. Chỉ thêm API nếu fixture cho thấy giới hạn cụ thể và clip chứng minh giá trị dựng. [Danh mục Vidkit FX](../../../tools/vidkit/docs/fx/KEYS.md)
3. Choreography theo cue của Pilot. Giữ mặt, hành động, thoại và khoảng học đọc được. [Storyboard](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md)

## 2. Mục tiêu kiểm được

| Hạng mục | Hiện trạng | Khi hoàn thành |
| --- | --- | --- |
| Inset | Cần ảnh đăng ký theo canvas cho placement động | 1 fixture dùng ảnh thường, ít nhất 3 trạng thái, có regression legacy |
| Occlusion và Recall | Có phương án cut/reveal đã dùng; cấu hình mới cần được chứng minh | 2 ca A/B, mỗi ca chốt JSON hoặc fallback cùng lý do |
| Bàn giao | Timeline đang chạy bản mốc v2.14 slow holds | API/schema/fixture/test có revision trên main; 1 candidate Pilot đầy đủ có tiếng và A/B cho cue đổi |

## 3. Task

| ID | Nội dung và loại task | Phụ thuộc | Risk | Trạng thái |
| --- | --- | --- | --- | --- |
| [044A](completed/EPIC-044A_design-fx-contract.md) | Chốt contract FX và ca tái hiện (Design · High) | — | 🟡 | ✅ Done (2026-12-09) |
| [044B](completed/EPIC-044B_panel-local-placement.md) | Inset giữ đúng bố cục nội dung khi di chuyển (Execution · High) | A | 🟡 | ✅ Done (2026-12-09) |
| [044C](completed/EPIC-044C_motivated-occlusion.md) | Cửa hoặc cột che hình để chuyển cảnh đúng trục (Execution · High) | A | 🟡 | ✅ Done (2026-12-09) |
| [044D](completed/EPIC-044D_recall-paper-reveal.md) | Recall mở đáp án đúng lúc và giữ đủ thời gian đọc (Execution · High) | A | 🟡 | ✅ Done (2026-12-09) |
| [044E](completed/EPIC-044E_verify-and-handoff.md) | API, ví dụ JSON và clip mẫu đã kiểm trên main (Review · Medium) | B, C, D | 🟡 | ✅ Done (2026-12-09) |
| [044F](incomplete/EPIC-044F_migrate-pilot-timeline.md) | Timeline Pilot 01 chạy bằng API đã bàn giao (Execution · High) | E | 🟡 | 🟡 In progress. Đã có candidate có tiếng và A/B, chờ Owner xem. |

## 4. Điều kiện bàn giao

| Giai đoạn | Kết quả | Bằng chứng |
| --- | --- | --- |
| Contract | A chốt schema thực tế và điều kiện mở FX mới | Repro, fixture và DoR cho B/C/D |
| Vidkit | B–E hoàn thành trước khi chat dựng nhận API | Revision main, docs, JSON chạy được, test và clip 1080p |
| Pilot | F tích hợp theo cue, đưa Owner xem candidate | Video có tiếng, A/B và frame review; giữ baseline để đối chiếu |

## 5. Ngoài phạm vi

Phát triển renderer mới, hệ audio bus mới, regenerate artwork, skeletal animation, thay thoại và cập nhật Companion Booklet hay Passive Listening.

## Bàn giao giữa hai chat

- **Chat Vidkit** nhận 044A–044E. Bắt đầu bằng 044A, rồi triển khai theo contract đã chốt. Giao revision trên main, schema, ví dụ JSON chạy được, test và clip có tiếng.
- **Chat dựng Pilot** nhận 044F sau khi có giao phẩm 044E. Đổi timeline theo revision thực tế và xuất candidate cùng clip A/B.

## Notes

- **2026-12-10** — 044F gỡ lỗi tên và phạm vi asset register, đã dựng VP-027 và MP4 toàn tập. [QC, bản xem và A/B](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic044f/QC.md)

- **2026-12-10** — Tạo epic và đặt 044A Ready.
- **2026-12-09** — 044A xong: contract `VK-175..176` và tiêu chí rẽ nhánh C/D ở `comic.md` §4.6; 044B–D Ready.
- **2026-12-09** — 044B xong: `placement: panel` và hình học mở/thu (`VK-175..176`) trên main.
- **2026-12-09** — 044C, 044D xong: cả hai bằng cấu hình có sẵn, không thêm API; công thức ở `USAGE.md`.
- **2026-12-09** — 044E xong: bàn giao `Docs/Evidence/EPIC-044/Handoff.md`, ba clip, một lỗi tìm thấy và đã sửa. 044F thuộc chat dựng Pilot: register VP-026_en đang lỗi (56 vấn đề `video-check`, đỏ sẵn trước epic) và chưa có matte cho TR-09/TR-23.
