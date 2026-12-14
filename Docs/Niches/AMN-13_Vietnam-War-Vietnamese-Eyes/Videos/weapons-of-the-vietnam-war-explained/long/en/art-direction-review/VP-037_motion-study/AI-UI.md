# Asset UI tạo bằng ImageGen

Ba ảnh nền bên dưới được tạo bằng công cụ ImageGen tích hợp ngày 2026-12-12 cho bản thử VP-037. Ảnh gốc được lưu cùng các tấm đồ họa dùng trong timeline. Tư liệu hiện vật, nhãn, nguồn ảnh và phụ đề được dựng riêng. Các cảnh có nền AI mang nhãn nhỏ “Illustrative AI texture”.

| Asset gốc | Cảnh dùng | Tấm đưa vào timeline |
| :--- | :--- | :--- |
| [Vải olive và giấy cotton](ai-ui/editorial-imagegen.png) | S03, S06, mặt giấy các thẻ S25–S27 | Nền mở, nền so vật liệu và vùng giấy của bốn thẻ |
| [Giấy hồ sơ nhiều lớp](ai-ui/archival-imagegen.png) | S25–S27, S51 | Nền hồ sơ và nền hồi đáp |
| [Sân khấu đèn hổ phách](ai-ui/exhibition-imagegen.png) | S29 | Nền trưng bày |

## Prompt đã dùng

### Vải olive và giấy cotton

> Generate a new 16:9 wide text-free raster UI background for a premium museum documentary title sequence, original ornamental stationery. Design a continuous dark desaturated olive cloth binding flush left from x=0 to x=125 of a 1280x720 composition, with very fine blind-embossed undulating curves that resemble printing ornament without geographical meaning. Across all remaining canvas, a photoreal warm ivory cotton rag paper, finely nuanced material, faint foxing limited to outermost edges, warm lateral raking illumination, art-directed restrained museum editorial look. Near the very bottom use an understated translucent layered deckle-paper shadow, kept below the bottom 8 percent. Keep x=160..630 y=90..540 smooth and bright for dark typography, and the right visually quiet underneath a photograph overlaid later. Full bleed, straight-on flat scan, edges aligned. No text, letters, stamps, historic maps, borders on the right, objects, photographs, people, weapons, diagrams, or logos. This is only the decorative graphic substrate.

### Giấy hồ sơ nhiều lớp

> Generate a new wide 16:9 original text-free archival desk UI substrate for a prestige museum film. A photoreal top-down still-life of matte age-toned wheat parchment over a worn olive-brown conservation desk, soft directional upper-left lighting, authentic paper fibers, shallow layered deckle edges and delicate drift of patina. The middle 88 percent must remain a single even, clean, warm camel-parchment area with no intersections or dark patches, designed to receive separate cards and photographs in compositing. Limit the layered paper edge details to bottom right corner and far upper right edge, cropped in from outside frame. A restrained editorial art direction, not a scrapbook. No text, letters, diagrams, stamps, cards across the center, maps, photos, writing utensils, humans, weapons, mannequins, or logos. Decorative material background only. Fill the frame with the surface, no perspective tilt.

### Sân khấu đèn hổ phách

> Create an original premium documentary UI background plate, 16:9 landscape, empty black-charcoal museum exhibition room abstracted into matte charcoal wall and floor, subdued cinematic darkness with subtle near-black cloth texture and real photographic material. A single restrained warm amber volumetric gallery light falls from the top right toward the empty center, diffuses across fine dust almost imperceptibly and leaves the lower quarter nearly charcoal so ivory subtitles will read. Lighting is localized, textured and dimensional, gentle, no blown highlight. A delicate floor reflection at bottom and slight vignetting, no visible boundaries suggesting an object. Empty foreground and center with clean continuous composition for a separate mounted photo laid on top later. No text, lettering, people, subjects, weaponry, logos, photographs, frames, placeholder boxes, grid, render markup or UI controls.

## Đối chiếu

[Mục trước và sau khi dùng UI AI](../acceptance.html#ai-ui) đặt ảnh trích từ bản dựng trước và bản dùng các asset trên cạnh nhau. Phần đối chiếu bảy mẫu Owner tiếp tục dùng khung của bản hiện tại.

Đã đối chiếu bản byte của hai vùng ảnh trích trong thẻ PPSh-41 và K-50M. Thay mặt giấy giữ nguyên pixel của hai vùng ảnh và kênh alpha của bốn thẻ. Track hình, giọng, nhạc và SFX giữ nguyên nội dung.
