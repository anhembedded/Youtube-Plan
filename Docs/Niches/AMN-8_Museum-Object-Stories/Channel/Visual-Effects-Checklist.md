# Catalog & Bảng Kiểm Hiệu Ứng Thị Giác và Chuyển Động Kỹ Thuật (Visual & Motion Effects Checklist)

| Trường | Giá trị |
| :--- | :--- |
| **Mã tài liệu** | `CH-15` (Bổ sung bộ tiêu chuẩn kênh AMN-8, sau `CH-14`) |
| **Phiên bản** | 1.1 (2026-11-16): Bỏ yêu cầu dùng thẻ hộp `info-card` và `question-card` theo quyết định [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md); chữ trên hình là chữ trơn nhỏ, không hộp; ghi nhận ranh giới bản đồ theo [D-128](../../../Decisions/D-128_map-generation-assistant-boundary.md) · 1.0 (2026-11-11) |
| **Trạng thái** | **Chính thức (Official)** — Bắt buộc áp dụng cho mọi kịch bản và bản dựng video ngắn |
| **Quy định gốc** | [`Editorial-and-Trust.md`](Editorial-and-Trust.md) (`AX-12`, `CH-8`, `CH-11`), Quyết định [`D-029`](../../../Decisions/D-029_subtitles-lower-focal-point-higher.md), [`D-033`](../../../Decisions/D-033_trust-signals-and-c2pa.md), [`D-057`](../../../Decisions/D-057_amn8-video06-crowned-buddha-altarpiece.md), [`D-121`](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md), [`D-128`](../../../Decisions/D-128_map-generation-assistant-boundary.md) |
| **Mục đích** | Chuẩn hóa danh mục 10 hiệu ứng thị giác kỹ thuật cao ("wow", điện ảnh, chuẩn bảo tàng); cung cấp bảng kiểm chi tiết từng giây khi viết timeline kịch bản; **triệt tiêu hoàn toàn hiện tượng hình đứng yên ("dead picture / frozen screen")** |

---

## 1. Nguyên Tắc Cốt Lõi: Quy Tắc Chống Chết Hình (Anti-Freeze Rule)

> [!IMPORTANT]
> **Quy tắc bất khả xâm phạm về chuyển động thị giác:**
> 1. **Thời gian giữ hình tĩnh tối đa $\le 2,5\text{–}3,0\text{ giây}$:** Tuyệt đối không bao giờ để một bức ảnh hiện vật đứng yên bất động suốt hơn 3 giây trên màn hình dọc điện thoại. Người xem lướt video ngắn sẽ lập tức có cảm giác video bị đứng/lỗi ứng dụng và lướt qua nếu hình ảnh bị "đóng băng".
> 2. **Camera luôn thở (Living Camera):** Mọi cảnh quay hiện vật phải có chuyển động camera tinh tế (`R.move()` với độ trôi điểm nhìn sub-pixel hoặc zoom chậm 0,5%–1,2%/giây) để khung hình luôn sống động và có chiều sâu điện ảnh.
> 3. **Nhịp đổi mới thị giác (Visual Pulse):** Mỗi 5–8 giây trên dòng thời gian (timeline), người xem phải được chiêm ngưỡng một biến chuyển thị giác mới: phóng vào chi tiết, quét góc nhìn, bật luồng sáng rọi tiêu điểm, xuất hiện thước đo tỷ lệ, trượt thẻ câu hỏi hoặc chuyển đổi ngữ cảnh lịch sử.

---

## 2. Danh Mục 10 Hiệu Ứng Thị Giác Kỹ Thuật (FX-01 đến FX-10)

### `FX-01` — Ken Burns Động Học Liên Tục (Continuous Micro-Push / Micro-Pull)
- **Bản chất kỹ thuật:** Dùng hàm `R.move(img, keys, t)` với đường cong làm mượt `ease()`. Camera không dừng đột ngột mà luôn trôi nhẹ nhàng từ góc rộng sang góc cận (hoặc lùi chậm rãi). Tỉ lệ co giãn từ `1.0x` đến `1.12x–1.18x`.
- **Cảm giác thị giác ("Wow"):** Tạo cảm giác người xem đang bước chân lại gần pho tượng trong bảo tàng tĩnh lặng, từng chi tiết dần hiện rõ trước mắt.
- **Tham số chuẩn:** Tốc độ biến thiên bán kính khung hình `dz <= 0.04/giây`. Khóa an toàn không để điểm hội tụ rơi vào vùng phụ đề (`FOCUS_Y = 860`).
- **Âm thanh phối hợp:** Không gian nền drone tĩnh lặng hoặc hơi thở âm trầm.

### `FX-02` — Quét Đa Trục Thăng Trầm (Multi-Axis Pan & Tilt Reveal)
- **Bản chất kỹ thuật:** Chuyển động lia máy đồng thời theo trục ngang (Pan) và trục dọc (Tilt) qua nhiều điểm mốc (`keys = [(0, BOX_BASE), (dur, BOX_CROWN)]`).
- **Ứng dụng điển hình:** Quét từ bệ ngai sen đa tầng và lớp rỉ đồng cổ kính phía chân tượng, lướt qua nếp y áo thiền định, bàn tay ấn quyết, vòng ngọc trên ngực, diện mạo trang nghiêm, và vươn tới chóp vương miện nhọn nhiều tầng.
- **Cảm giác thị giác ("Wow"):** Tôn vinh tính hoành tráng và sự đồ sộ của nghệ thuật chạm khắc cổ xưa, dù hiện vật thực tế có thể rất nhỏ gọn.
- **Tham số chuẩn:** Bước chuyển dịch tâm khung hình `dc <= 0.08/giây` để mắt người xem kịp thưởng lãm hoa văn.

### `FX-03` — Vùng Sáng Tiêu Điểm & Làm Dịu Nền (Dynamic Spotlight & Feathered Vignette)
- **Bản chất kỹ thuật:** Hàm `R.spot(fr, box, a, dim=0.6..0.75, pad=24, soft=36)`. Làm tối 60%–75% diện tích nền xung quanh với mặt nạ mềm (Gaussian blur), dồn toàn bộ ánh sáng thị giác vào chi tiết đang được nhắc đến.
- **Ứng dụng điển hình:** Rọi sáng đóa sen bí ẩn trong lòng bàn tay Phật, hoa văn chạm lọng trên vòm lá Bồ đề, vòng cổ vương giả, hoặc vết nứt đồng cổ.
- **Cảm giác thị giác ("Wow"):** Tập trung tuyệt đối sự chú ý của người xem vào "điều ít ai để ý", xóa nhòa sự phân tâm của các chi tiết nền.
- **Âm thanh phối hợp:** Âm thanh chuông sáng nhẹ [`SFX-02_chime-spotlight`](SFX/README.md) hoặc chuông xoay thiền [`SFX-08_singing-bowl`](SFX/README.md).

### `FX-04` — Thước Đo Tỷ Lệ & Khung Kỹ Thuật HUD (Scale HUD & Calipers Bracket)
- **Bản chất kỹ thuật:** Vẽ đồ họa vector bằng Pillow/PIL: đường caliper thẳng đứng màu vàng kim (`GOLD = (222, 180, 90)`) hoặc trắng (`WHITE`), hai đầu có vạch giới hạn (tick marks), mũi tên hai chiều, và chữ số đo chính xác (`H 26.8 CM / 10.5 IN`). Có thể bổ sung hình bóng bàn tay người (`HAND SCALE ≈ 18 CM`) để đối chiếu.
- **Chuẩn căn chỉnh vật lý (Physical Alignment Guard):** Hai vạch giới hạn ngang (ticks) của caliper **bắt buộc phải gióng đúng vào điểm chóp cao nhất (spire pinnacle) và chân đế thấp nhất (pedestal base)** của hiện vật trên màn hình dựa trên toạ độ điểm ảnh thực tế. Tuyệt đối không để vạch thước lơ lửng hay cắt vào giữa thân tượng gây sai lệch trực quan về chiều cao hiện vật ("đo hết chiều cao pho tượng").
- **Khoảng cách an toàn và chống tràn chữ (Clearance & Overflow Guard):** Thước đo thẳng đứng và thẻ thông tin số đo phải đặt ở khoảng trống an toàn bên cạnh, giữ khoảng cách tối thiểu 30 px so với thân tượng và hoa văn trang trí, không bao giờ được đè lên hiện vật (`CS-007`). Chữ trong thẻ số đo phải nằm trọn vẹn trong viền thẻ với đệm lề tối thiểu 12 px; tuyệt đối không tràn chữ ra ngoài khung (`chữ không bị tràn`).
- **Khớp 100% số đo với phụ đề & lời đọc (Number Integrity):** Phụ đề tuyệt đối không được ngắt dòng hay tách cue làm gãy số đo (ví dụ: tách chữ "hai" ở câu trước, "mươi sáu phẩy tám" ở câu sau khiến người xem ngộ nhận là 16.8 cm thay vì 26.8 cm).
- **Ứng dụng điển hình:** Dùng ở phân đoạn nhắc về kích thước thực tế của hiện vật (SC-3).
- **Cảm giác thị giác ("Wow"):** Cung cấp sự kinh ngạc trực quan (Awe factor) khi người xem nhận ra một kiệt tác chi tiết phi thường thực chất "nhỏ hơn gang tay của bạn".
- **Âm thanh phối hợp:** Tiếng gõ thước kỹ thuật [`SFX-04_tick-card`](SFX/README.md).

### `FX-05` — Kính Lúp Vi Mô & Vòng Tròn Phóng Đại (Focus Loupe & Circular Inset)
- **Bản chất kỹ thuật:** Cắt một vùng ảnh siêu phân giải (Super-res crop), áp vào mặt nạ hình tròn bo viền vàng ánh kim 3 px, bóng đổ mềm, kèm đường chỉ dẫn thanh mảnh (leader line) nối từ chi tiết gốc trên hiện vật tới khung tròn phóng đại 2,5x–3,5x.
- **Ứng dụng điển hình:** Phóng to 5 vị Phật thiền định (Dhyani Buddhas) tí hon chạm nổi trên các cánh vương miện, hoặc hoa văn rèn đồng vi mô.
- **Cảm giác thị giác ("Wow"):** Trải nghiệm như một chuyên gia giám định bảo tàng cầm kính lúp soi từng milimét cổ vật.
- **Âm thanh phối hợp:** [`SFX-04_tick-card`](SFX/README.md) khi khung kính lúp xuất hiện.

### `FX-06` — Chia Màn Hình Đối Chiếu & Đồng Bộ Tiêu Điểm (Comparative Split-Screen & Dual Focus Zoom)
- **Tham chiếu hình ảnh chuẩn (`visual-references`):** [`BP-02` (Full-bleed Outpaint)](visual-references/BP-02_16x9-split-outpaint-clean-header.png), [`BP-03` (Archival Plates Outpainted)](visual-references/BP-03_16x9-split-archival-plates-outpaint.png), và [`BP-04` (Anti-Patterns)](visual-references/BP-04_16x9-forbidden-antipatterns.png).
- **Bản chất kỹ thuật:** Dựng khung đôi 50/50 dọc (540x1920 mỗi bên ở 9:16; hoặc 960x1080 mỗi bên ở 16:9) với thanh ngăn cách mảnh màu vàng kim (`GILT`). Bên trái là hiện vật chính, bên phải là hiện vật đối chứng.
- **Cấm đóng khung hộp tem dán & Cấm dùng thước caliper làm nhãn (`D-121` / `BP-02`..`BP-04`):** Tuyệt đối **chỉ vẽ thanh thước đo kỹ thuật `|---|` (`_brackets`) khi cảnh thực sự truyền tham số đo kích thước vật lý (`real_widths`)**. Mọi cảnh đối chiếu đều phải dựng theo **Kiểu 2 (Full-bleed tràn viền `960×1080` mỗi nửa, không đóng khung hộp viền vàng/đen quanh ảnh)**, dùng nhãn chữ `Source Serif 4` sạch trên nền có scrim (`BP-02`, `BP-03`) và mở rộng nền bằng AI (`image-generator`) để không bao giờ lộ dải đen `#000`.
- **Không crop cụt toàn vật ở 16:9 (`BP-01`):** Mọi ảnh đơn dọc/vuông (`4:5`, `3:4`, `1:1`) dùng ở cảnh toàn cảnh không có ý định zoom chi tiết bắt buộc phải mở rộng nền (`outpaint`) từ ánh sáng studio gốc lên `16:9` thay vì cắt mất đỉnh đầu/vành hay chân đế cổ vật.
- **Đồng bộ tiêu điểm phóng đại (Synchronized Dual Focus Zoom):** Khi mở đầu cảnh, cả hai bên hiển thị toàn cảnh; khi lời đọc nhắc đến chi tiết đối chiếu cụ thể nào (ví dụ vương miện hoàng gia vs búi tóc đơn sơ, vòng ngọc vs áo tu mộc mạc), **cả hai khung hình phải đồng thời phóng to (zoom)** vào đúng chi tiết tương ứng đó.
- **Chuyển động liên tục, chống giật rung (Smooth Monotonic Motion):** Toàn bộ tiến trình chuyển động phải chạy qua danh sách keyframe liên tục được nội suy bằng easing; tuyệt đối không dùng rẽ nhánh điều kiện gây nhảy toạ độ tức thời làm hình ảnh bị nảy hay dao động giật cục lên xuống ("ảnh không bị dao động lên xuống").
- **Bảo vệ diện mạo hiện vật (Head Protection):** Các thẻ nhãn thông tin phải nằm ở vùng an toàn trên đỉnh khung hình (y=130..240), cách đỉnh hào quang/vương miện tối thiểu 30 px. Không chèn dòng chữ nằm chắn ngang thân tượng. Khung bên phải phải truyền toạ độ dịch chuyển `ox=540` khi đăng ký vùng bảo vệ để tránh che mặt tượng đối chứng.
- **Ứng dụng điển hình:** Đối lập bức tượng Phật Mathura (Ấn Độ, thế kỷ 2, y tu mộc mạc không vương miện) với tượng Phật Khmer Angkor (thế kỷ 12, vương miện hoàng gia châu báu).
- **Cảm giác thị giác ("Wow"):** Trực quan hóa xung đột tư tưởng / nghịch lý lịch sử ngay trong một khung hình duy nhất với camera chuyển động song hành.
- **Âm thanh phối hợp:** Tiếng vút gió chuyển cảnh [`SFX-01_whoosh-soft`](SFX/README.md) và chime [`SFX-02_chime-spotlight`](SFX/README.md).

### `FX-07` — Thẻ Ngữ Cảnh, Tiến Trình Lịch Sử & Nhận Diện Kênh (Context, Timeline & Signature Badge)
> [!NOTE]
> Theo [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) (2026-11-16): Không dùng thẻ hộp `info-card` làm nhãn trên video AMN-8; chữ trên hình chuyển sang chữ trơn nhỏ, không viền hộp. Dòng tiến trình lịch sử dùng trục thời gian tối giản (``timeline` RulerTimeline`).

- **Bản chất kỹ thuật:** Khung đồ họa kính mờ bán trong suốt (alpha composite), viền đôi màu vàng kim.
- **Trục tiến trình lịch sử (Historical Timeline HUD):** Khi nhắc đến các triều đại, thế kỷ và nghịch lý tôn giáo (ví dụ vua Suryavarman II đền Angkor Wat thờ Vishnu vs vua Jayavarman VII Phật giáo), bắt buộc phải có trục thời gian hiển thị niên đại và chú thích làm rõ truyền thống tôn giáo (ví dụ: `Thần Vishnu: Đấng bảo trợ tối cao của Ấn Độ giáo / Hinduism`).
- **Ứng dụng điển hình:** SC-6 (Tiến trình lịch sử thế kỷ 12), SC-8 (Nhận diện kênh Objects of Asia và mời Follow).
- **Cảm giác thị giác ("Wow"):** Đẳng cấp đồ họa documentary của các đài truyền hình quốc tế (BBC, Discovery, Vox Borders).
- **Âm thanh phối hợp:** [`SFX-05_card-close`](SFX/README.md), [`SFX-04_tick-card`](SFX/README.md) hoặc [`SFX-08_singing-bowl`](SFX/README.md).

### `FX-08` — Bản Đồ Địa Lý Động & Biên Giới Quốc Gia (Animated Geographic Journey & Borders)
- **Tham chiếu hình ảnh & JSON mẫu chuẩn (`visual-references`):** [`BP-05` (Remotion HistoricalMap EN/VI, `v2→v3`, JSON mẫu)](visual-references/README.md#2-danh-mục-ảnh-chuẩn--chống-lặp-lỗi-bp-01--bp-10) và thư mục [`samples/BP-05_remotion-historical-map/`](visual-references/samples/BP-05_remotion-historical-map/BP-05_scene-template.json) (dùng chung cho mọi bản đồ lịch sử nâng cao qua `footage-clip` + `"motions"` theo [`D-171`](../../../Decisions/D-171_pro009-remotion-supplementary-motion-engine.md)).
- **Quy tắc bắt buộc (`[RULE-06-MAP-SELF-EXPLANATORY]`):** Bản đồ **dù tắt tiếng (không có voice) vẫn phải tự giải thích được nó muốn nói điều gì** (qua tiêu đề, phụ đề mục đích/ngữ cảnh, chú giải vùng hoặc tuyến hành trình và dòng nguồn — cấm chỉ thả vài chấm địa danh trơ trọi) và **bắt buộc phải có animation** (lia/đẩy camera `descend_from` / `push`, lộ dần tuyến đường `tracks`, hoặc sáng dần vùng ngữ cảnh `zones`; nghiêm cấm để bản đồ đứng yên).
- **Bản chất kỹ thuật:** Chuyển động lia/phóng cận trên bản đồ địa hình cao độ Natural Earth (`VA-03` / `map-journey`), vẽ cung đường hành trình hoặc vùng sáng ngữ cảnh nối các trạm dừng chân, kết hợp **đường biên giới quốc gia (`ne_10m_admin_0_boundary_lines_land.geojson`)** và nhãn ngữ cảnh khi phù hợp (`border_policy`).
- **Khớp 100% địa danh được nhắc:** Nếu lời đọc nhắc đến địa danh nào (ví dụ: "Thành phố Hồ Chí Minh", "Biên Hòa", "Angkor", "Klukwan", "Sitka"), bản đồ bắt buộc phải có đầy đủ các điểm mốc đó kèm đường vòng cung kết nối hoặc vùng khoanh/chú thích giải thích vai trò của khu vực đó trong câu chuyện.
- **Khớp thời lượng thoại (Narration-Sync):** Bản đồ chỉ hiển thị đúng khoảng thời gian lời đọc nói về vị trí/không gian địa lý; khi lời kể chuyển sang hồ sơ bảo tàng / bộ sưu tập, phải chuyển cảnh ngay sang thẻ hành trình bảo tàng hoặc hiện vật.
- **Ứng dụng điển hình:** Cảnh nguồn gốc lai lịch, bối cảnh môi trường tự nhiên/văn hóa và hành trình lưu lạc của hiện vật (`SC-5` / `SC-7`).
- **Cảm giác thị giác ("Wow"):** Tương tự đồ họa Vox / BBC History — chỉ nhìn lướt khi tắt tiếng đã hiểu ngay mối liên hệ địa lý.
- **Âm thanh phối hợp:** [`SFX-04_tick-card`](SFX/README.md) khi mở bản đồ / tại điểm dừng hoặc [`SFX-03_sea-waves`](SFX/README.md).

### `FX-09` — Thẻ Câu Hỏi Cao Trào Tương Tác (Climax Interactive Question Card — "WOW" Climax)
> [!NOTE]
> Theo [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) (2026-11-16): Không dùng thẻ hộp `question-card`. Câu hỏi cao trào cuối kịch bản được hiển thị bằng chữ trơn viền mảnh, nhỏ, không nền hộp (lớp `title` trong `vidkit`, cỡ cơ sở ~44 px trên khung dọc), tránh che khuất hiện vật.

- **Bản chất kỹ thuật:** Xuất hiện ở phân đoạn cao trào cuối kịch bản (80%–90% thời lượng, trước thẻ bảo tàng). Tác phẩm được lùi nhẹ hoặc làm dịu nền, một tấm thẻ câu hỏi trang trọng trượt lên:
  - Khung viền vàng kim kép, bốn góc có họa tiết góc trang nhã.
  - Tiêu đề câu hỏi suy ngẫm màu vàng kim rực rỡ (`GOLD`).
  - Dòng kêu gọi chia sẻ bình luận màu trắng/kem nhẹ nhàng, trang trọng, tôn trọng người xem.
- **Ứng dụng điển hình:** SC-8 phân đoạn mời người xem chia sẻ góc nhìn về "Đức Phật cõi Báo thân" hoặc nghịch lý đức tin lịch sử.
- **Cảm giác thị giác ("Wow"):** Chấm dứt sự thụ động của người xem, nâng tầm video từ một bài giảng thành một cuộc đối thoại văn hóa sâu sắc.
- **Âm thanh phối hợp:** Tiếng chuông xoay Mật tông ngân vang [`SFX-08_singing-bowl`](SFX/README.md) kết hợp [`SFX-02_chime-spotlight`](SFX/README.md).

### `FX-10` — Thẻ Bảo Tàng Hai Lớp & Âm Vang Lưu Luyến (Two-Layer Museum Card & Wistful Linger)
- **Bản chất kỹ thuật:** Chuẩn hóa theo [`D-033`](../../../Decisions/D-033_trust-signals-and-c2pa.md) và [`Editorial-and-Trust.md §4`](Editorial-and-Trust.md#4-ch-9--năm-dấu-hiệu-tin-cậy-và-quy-tắc-c2pa). Giữ tĩnh trọn vẹn 4 giây cuối (`tail=4`). Phân tách 2 tầng thông tin:
  1. Tầng dữ liệu bảo tàng: Tên hiện vật, chất liệu, kích thước, niên đại, bảo tàng lưu giữ & số định danh, bản quyền ảnh CC0.
  2. Tầng ranh giới biên tập: "Nghiên cứu & biên tập: Objects of Asia", "Giọng đọc: AI", lời hứa kênh và tuyên ngôn biên tập.
- **Cảm giác thị giác ("Wow"):** Khẳng định uy tín học thuật tối thượng, biến video thành một tư liệu bảo tàng số đáng tin cậy.
- **Âm thanh phối hợp:** Theo [D-156](../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md), thẻ kết cuối (`end-card` / `two-layer-card`) **không gắn SFX** (`SFX-05`/`SFX-07` đã bỏ trên toàn kênh AMN-8); chỉ giữ nhạc nền hạ êm dần và room tone (`SFX-25`).

---

## 3. Bảng Kiểm Bắt Buộc Khi Viết Kịch Bản Timeline (Timeline Writing Checklist)

Trước khi kịch bản được gửi cho kiểm độc lập hoặc bắt đầu dựng bản mẫu (`segments.py`), người viết kịch bản và người dựng **bắt buộc phải đối chiếu và đánh dấu đạt** cho toàn bộ 8 tiêu chí kiểm tra dưới đây:

| Mã | Hạng mục kiểm tra | Tiêu chuẩn đạt | Cách khắc phục nếu không đạt |
| :--- | :--- | :--- | :--- |
| **CK-01** | **Chống đóng băng khung hình** | Không có bất kỳ khoảng thời gian nào $\ge 3,0\text{ s}$ mà camera đứng yên 100% | Bổ sung chuyển động trôi chậm (`micro-push`), quét góc (`pan-and-tilt-reveal`) hoặc chuyển động thị giác |
| **CK-02** | **Định danh hiệu ứng từng cảnh** | Cột "Hình và chữ" của mỗi cảnh `SC-n` trong kịch bản phải ghi rõ ít nhất một mã hiệu ứng (`[`micro-push`]` đến `[`two-layer-card`]`, hoặc các hiệu ứng mới của vidkit) | Thêm mã hiệu ứng kỹ thuật tương ứng vào bảng phân cảnh kịch bản |
| **CK-03** | **Điểm nhấn kích thước vật lý** | Cảnh nhắc đến chiều cao/kích thước (thường là SC-3) bắt buộc có thước đo kỹ thuật (`scale-bracket`) | Thiết kế thước đo đồ họa hai bên hiện vật thay vì chỉ dùng dòng chữ đơn điệu |
| **CK-04** | **Chi tiết đặc tả phải có rọi sáng** | Khi giọng đọc nhắc đến hoa văn/bộ phận cụ thể (lá sen, bàn tay, nụ sen, vòng cổ), phải bật tiêu điểm rọi sáng (`spotlight`) hoặc kính lúp (`loupe-inset`) | Thiết lập hàm `R.spot()` đúng tọa độ chi tiết và canh mốc giây theo SRT |
| **CK-05** | **Bản đồ phải tự giải thích khi tắt tiếng & có animation** | Mọi cảnh bản đồ (`map-journey`, `[RULE-06-MAP-SELF-EXPLANATORY]`): (1) dù tắt tiếng người xem vẫn hiểu ngay bản đồ muốn nói điều gì (tiêu đề, phụ đề mục đích, vùng/tuyến giải thích, nguồn); (2) **bắt buộc phải có chuyển động** (`descend_from` / `push`, tuyến `tracks` hoặc vùng sáng `zones`) | Bổ sung `subtitle`/`footer`/`zones` tự giải thích và bật `descend_from` / `push` / `tracks` trong `map-journey` (tuân thủ D-022, D-126) |
| **CK-06** | **Cao trào cuối suy ngẫm** | Cảnh kết thúc từ mốc 80% thời lượng trở đi không được để ảnh tĩnh; có chuyển động nâng tầm và câu hỏi suy ngẫm dưới dạng chữ trơn viền mảnh, nhỏ, không hộp (D-121; không dùng thẻ hộp `question-card`) | Dùng chữ trơn nhỏ (lớp `title`, size ~44 trên khung dọc) trước khi vào thẻ kết bảo tàng (`end-card`/`two-layer-card`) |
| **CK-07** | **Khóa vùng thiêng bảo vệ (`CS-007`)** | Toàn bộ chữ, thước đo, thẻ trượt, kính lúp tuyệt đối không được chạm vào vùng mặt thiêng và vương miện (`BUDDHA.protect`) | Chạy lệnh `python segments.py check` để đảm bảo 0 vi phạm |
| **CK-08** | **Đồng bộ âm thanh tiếng động** | Các hiệu ứng chuyển cảnh/nhấn (`spotlight`, `scale-bracket`) được gán đúng SFX tương ứng; riêng **thẻ kết cuối (`end-card`/`two-layer-card`) không gắn SFX** (`D-156`); không dùng nhãn `info-card`, `question-card` (`D-121`) | Khai báo SFX đúng giây bắt đầu của hiệu ứng trong `scenes.json`, bỏ `SFX-05`/`SFX-07` ở cảnh kết (`D-156`) |
| **CK-09** | **Cỡ chữ & Vùng an toàn `16:9` (`BP-01`)** | Ở khung ngang `1920×1080`, `scenes.json` bắt buộc hạ `"source_size": 14` (~`25 px`) và `"subtitle": {"size": 20, "bottom": 0.89}` (~`35.5 px`); tuyệt đối không để mặc định `size: 48` phóng thành `~85 px` che hiện vật (`BP-04`) | Bổ sung `source_size` và `subtitle` vào từng scene trong `scenes.json` theo [`visual-references/`](visual-references/README.md) |
| **CK-10** | **Mở rộng nền toàn vật `16:9` (`BP-01`)** | Mọi ảnh dọc/vuông (`4:5`, `3:4`, `1:1`) dùng ở cảnh mở đầu hoặc cảnh toàn không có ý định zoom chi tiết phải được mở rộng nền studio bằng **AI `image-generator`** lên `16:9` (giữ nguyên hiện vật, chỉ nối dài nền, bóng đổ và bệ đứng — không dùng blur kéo mép) | Chạy `image-generator` mở rộng nền tự nhiên trước khi đưa vào `pan-and-tilt-reveal` |
| **CK-11** | **Chuẩn Split `split-compare` Kiểu 2 (`BP-02` / `BP-03`)** | Mọi cảnh đối chiếu phải dựng **Kiểu 2 full-bleed tràn viền (`960×1080` mỗi nửa, tuyệt đối không đóng khung viền hộp quanh từng ảnh)**, không để dải đen `#000`, và **chỉ vẽ thước caliper `\|---\|` khi truyền `real_widths`**; nhãn tiêu đề dùng `Source Serif 4` trên scrim (`BP-02` / `BP-03`) | Dựng đĩa đối chiếu `1920×1080` Kiểu 2 tràn viền theo [`BP-02`](visual-references/BP-02_16x9-split-outpaint-clean-header.png) / [`BP-03`](visual-references/BP-03_16x9-split-archival-plates-outpaint.png) |

---

## 4. Bảng Tra Cứu Mã Hiệu Ứng Cho AMN-8

| Cảnh | Nội dung kể | Hiệu ứng kỹ thuật bắt buộc (`FX`) | Âm thanh phối hợp (`SFX`) |
| :--- | :--- | :--- | :--- |
| **SC-1** (Hook) | Đặt câu hỏi vì sao Phật ngồi thiền đội vương miện | `micro-push` (Ken Burns trôi vào cận cảnh) + `pan-and-tilt-reveal` (Quét từ ngực lên vương miện) | `SFX-08` (chuông xoay Mật tông) |
| **SC-2** (Context) | Đối lập tượng Mathura không vương miện | `split-compare` (Đối chiếu phong cách) + Lia xuống nếp áo tu giản dị | `SFX-01` (whoosh chuyển cảnh) |
| **SC-3** (Surface) | Kích thước nhỏ bé 26,8 cm | `scale-bracket` (Thước đo kỹ thuật HUD hai bên hiện vật) + `micro-push` (Lùi nhẹ toàn cảnh) | `SFX-04` (tick thước đo) |
| **SC-4** (Surface) | Vòm lá Bồ đề và nụ sen trong lòng tượng | `spotlight` (Rọi tiêu điểm sáng mềm vào bàn tay nâng nụ sen) | `SFX-02` (chime rọi sáng) |
| **SC-5** (Insight) | Đức Phật cõi Báo thân & quyền uy tinh thần | `pan-and-tilt-reveal` (Lia chậm đa trục từ ngực lên đỉnh vương miện rực rỡ) | `SFX-08` (chuông xoay Mật tông) |
| **SC-6** (Context) | Nghịch lý đền Angkor Wat Hindu vs Phật giáo | `micro-push` (Lia ngang toàn cảnh tháp đá) + Trục thời gian tối giản (`timeline`) | `SFX-01` (whoosh) |
| **SC-7** (Context) | Nơi tìm thấy Nam Bộ & hành trình Paris - Cleveland | `map-journey` (Hành trình địa lý động) + `pan-and-tilt-reveal` (Quét từ bệ ngai sen lên toàn thân) | `SFX-04` (tick hành trình) |
| **SC-8** (Climax) | Suy ngẫm lịch sử đức tin, cõi Báo thân, mời bình luận & kết | `micro-push` (Ken Burns thăng hoa) $\to$ Câu hỏi suy ngẫm chữ trơn (D-121) $\to$ Thẻ kết bảo tàng (`end-card`/`two-layer-card`, 4s) | `SFX-08` (ở câu hỏi; thẻ kết `end-card` không SFX, `D-156`) |

---

## 5. Hệ thống Template Động & Hiệu ứng WebGL Bổ trợ (`PRO-011`, [`D-174`](../../../Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md))

Khi chạy cảnh qua `footage-clip` + `"motions"` với kho [`Channel/visual-assets/`](visual-assets/README.md) (`BG-01..08`, `ORN-01..08`):

| Mã | Tên hiệu ứng / Thành phần | Tác dụng thị giác | Tích hợp |
| :--- | :--- | :--- | :--- |
| **`WEBFX-01`** | Volumetric Spotlight Stage | Luồng tia sáng hình nón + hạt bụi vàng trôi chậm từ đỉnh khung | `Three.js` WebGL trên `ArtifactHeroShowcase` / `TwoObjectComparison` |
| **`WEBFX-02`** | 3D Plinth & Cast Shadow | Bệ đá bảo tàng `C3` nghiêng phối cảnh 2.5D và bóng đổ theo nguồn sáng | `Three.js` WebGL trên `TwoObjectComparison` (`C1`, `C3`) |
| **`WEBFX-03`** | Metallic Specular Sweep | Luồng ánh kim quét mượt ngang qua cổ vật bạc/đồng/sơn mài | `Three.js` shader / normal glow trên `ArtifactHeroShowcase` & `TwoObjectComparison` |
