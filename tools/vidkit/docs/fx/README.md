# vidkit — Danh mục hiệu ứng (FX)

**Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Hợp đồng:** [`Effect`](../modules/core.md), [fx.md](../modules/README.md). Quyết định: [D-078](../../../../Docs/Decisions/D-078_vidkit-fx-catalog.md).

## At a glance
- **Việc:** danh mục duy nhất của mọi hiệu ứng trong bộ công cụ: mỗi hiệu ứng có mã `FX-nn` vĩnh viễn (không dùng lại, không đánh số lại), một lớp, và một hàng ở bảng dưới.
- **Không làm:** nêu quy tắc của kênh hay ngách (ví dụ "cảnh nào phải có hiệu ứng nào", CH-15 của AMN-8): đó là bộ quy tắc của gói ngách (D-076, D-077).
- **Giới hạn:** bảng là đăng ký, có thể rộng hơn năm cột (quy tắc tài liệu 14). Test `test_effect_index.py` bắt máy việc bảng và mã lệch nhau.
- **Xong khi:** mọi hiệu ứng ở trạng thái "đã cài" có lớp, ví dụ chạy được, ảnh vàng (VK-13) và test; hiệu ứng "dự kiến" chưa có lớp.
- **Chờ:** owner xem clip mẫu của các hiệu ứng mới (đã cài đủ FX-01 đến FX-18) ở EPIC-009P.
- **Tiếp theo:** thêm hiệu ứng mới khi cần (một hàng mới, một class, một ảnh vàng) theo thứ tự bảng.

Clip demo của từng hiệu ứng (có tiếng động): [demos/fx](../../demos/fx/README.md).

## 1. Danh mục
Cột "Loại": `motion` (đưa hệ số phóng theo thời gian cho lớp ảnh), `layer` (một lớp vẽ trên cảnh), `transition` (trộn hai khung). "Động": hiệu ứng có chuyển động theo thời gian hay không (VK-15). "Mã CH-15" chỉ để tra chéo sang danh mục hiệu ứng của kênh AMN-8, không phải ràng buộc.

| ID | Tên | Lớp | Loại | Động | Trạng thái | Mã CH-15 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FX-01 | Micro push | `MicroPush` | motion | có | đã cài | FX-01 |
| FX-02 | Pan and tilt reveal | `PanTiltReveal` | layer | có | đã cài | FX-02 |
| FX-03 | Spotlight | `Spotlight` | layer | có | đã cài | FX-03 |
| FX-04 | Scale bracket | `ScaleBracket` | layer | có | đã cài | FX-04 |
| FX-05 | Loupe inset | `Loupe` | layer | có | đã cài | FX-05 |
| FX-06 | Split compare | `SplitCompare` | layer | có | đã cài | FX-06 |
| FX-07 | Info card | `InfoCard` | layer | có | đã cài | FX-07 |
| FX-08 | Map journey | `MapJourney` | layer | có | đã cài | FX-08 |
| FX-09 | Question card | `QuestionCard` | layer | có | đã cài | FX-09 |
| FX-10 | Two-layer card | `TwoLayerCard` | layer | có | đã cài | FX-10 |
| FX-11 | Crossfade | `Crossfade` | transition | có | đã cài | — |
| FX-12 | Soft open | `SoftOpen` | transition | có | đã cài | — |
| FX-13 | Wipe | `Wipe` | transition | có | đã cài | — |
| FX-14 | Subtitles | `SubtitleLayer` | layer | có | đã cài | — |
| FX-15 | Timeline | `Timeline` | layer | có | đã cài | — |
| FX-16 | Detail grid | `DetailGrid` | layer | có | đã cài | — |
| FX-17 | Footage clip | `FootageLayer` | layer | có | đã cài | — |
| FX-18 | Moving tracks | `TrackAnimation` | overlay | có | đã cài | — |
| FX-19 | Source tag | `SourceTag` | layer | có | đã cài | — |
| FX-20 | Dateline | `Dateline` | layer | có | đã cài | — |
| FX-21 | End card | `EndCard` | layer | có | đã cài | — |
| FX-22 | Object caption | `ObjectCaption` | layer | có | đã cài | — |
| FX-23 | Mini map | `MiniMap` | layer | có | đã cài | — |
| FX-24 | Document highlight | `DocumentHighlight` | overlay | có | đã cài | — |
| FX-25 | Artillery flash | `ArtilleryFlash` | overlay | có | đã cài | — |

Ghi chú: tên và số thứ tự của FX-01 đến FX-10 giữ trùng danh mục của kênh AMN-8 để tra chéo cho dễ, nhưng bộ công cụ chỉ cài phần **kỹ thuật chung** của mỗi hiệu ứng (ví dụ thẻ có chữ và bản đồ có tuyến); nội dung riêng của kênh (chữ trong thẻ, quy tắc "bản đồ không vẽ biên giới", VK-17) là dữ liệu hay quy tắc của gói ngách.

## 2. Thêm một hiệu ứng mới
1. Chọn ID kế tiếp (số lớn nhất trong bảng cộng một) và thêm một hàng, trạng thái "dự kiến".
2. Viết lớp: kế thừa lớp cổng của nó (`Motion`, `Layer` hay `Transition`) và `Effect`; khai báo `fx_id` và `title`; docstring có ví dụ chạy được; mọi giả định là tham số có mặc định (D-076); vị trí và cỡ tính theo `Theme` (không số 1080, 1920).
3. Đăng ký tên vào sổ đăng ký hiệu ứng khi `project` ghép (VK-14); không sửa `core` hay `scene`.
4. Thêm ảnh vàng (VK-13) và test; hợp đồng chung chạy tự động lên lớp mới.
5. Đổi hàng thành "đã cài" và điền tên lớp: test bảng-so-với-mã sẽ đỏ cho đến khi khớp.
