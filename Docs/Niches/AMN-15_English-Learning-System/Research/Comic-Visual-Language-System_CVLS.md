# Comic Visual Language System (`CVLS`) — Ngôn ngữ Thị giác Truyện tranh Động (`AMN-15`)

| Trường | Giá trị |
| :--- | :--- |
| **Mã hệ thống** | `CVLS-01` (*Comic Visual Language System*, song hành cùng [Character Bible `v0.2`](../Channel/Zodiac-Universe_Character-Bible.md) và mỹ thuật [`ZUP-01`](Character-Universe_Zodiac-Urban-Pop_ZUP01.md)) |
| **Phiên bản & Ngày** | `0.2` (`2026-12-03` — nâng cấp quy trình sản xuất lên **Master-Frame-First & Layer Decomposition** theo [SRC-551](../../../README.md#7-source-register)) |
| **Trạng thái** | **Proposed Visual Grammar (`Research/`)** — lưu theo [D-206](../../../Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) ([SRC-549](../../../README.md#7-source-register)); kiểm chứng thực tế qua **Spike `S-2` (`15–20s` `Gemma × Cap`)** ([S2_cvls-coffee-spill-spike.md](S2_cvls-coffee-spill-spike.md)) trước khi mở sản xuất hay xây thư viện mở rộng |
| **Liên kết** | [Creative Vision (`2026-12-03`)](Creative-Vision-and-Animation-Direction.md) · [Character Consistency Bible (`v1.1`)](../Channel/visual-references/Character-Consistency-Bible.md) · [Visual References (`BP-01..BP-28`)](../Channel/visual-references/README.md) · [D-175](../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) · [D-204](../../../Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) · [D-206](../../../Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) |

---

## 1. Mục đích & Đích đến Sản phẩm (*Level 3 trên hạ tầng Level 2*)

`AMN-15` không làm trình chiếu ảnh tĩnh pan/zoom đơn điệu (*Level 1 — Illustrated Story*), cũng không gánh chi phí hoạt hình xương khớp hay vẽ từng khung toàn thân truyền thống. Đích đến là:

- **Trải nghiệm đầu ra (*Level 3 — Expressive Comic Animation*):** Toàn bộ khung hình (cách chia ô, bong bóng thoại, ký hiệu cảm xúc, đường tốc độ, ánh sáng, sự thay đổi màu sắc, khoảng lặng và typography) cùng tham gia kể chuyện và truyền tải cảm xúc.
- **Hạ tầng sản xuất (*Level 2 — Master-Frame-First & Layer Decomposition*, [D-207](../../../Decisions/D-207_vidkit-comic-module-and-character-bundles.md)):** Sinh từng nhịp dưới dạng **Master Frame `16:9` đồng nhất toàn cảnh** (khóa ánh sáng, phối cảnh bàn ghế, ánh mắt tương tác và độ dày nét mực giữa mọi nhân vật), sau đó tách các lớp chuyển động (`tách ô đa giác`, `tách bong bóng thoại`, `tách tiền cảnh + bù nền`) để tạo chuyển động `2.5D` nhẹ, hiệu ứng hình học bằng mã (`vidkit.comic`) và lồng âm thanh/diễn xuất sitcom (`CH-6`) — **không ghép các sprite nhân vật + đạo cụ rời rạc lên nền trống**.
- **Vai trò sư phạm cốt lõi (`Meaning Through Experience`):** Khi video học chính không có lời dẫn tiếng Việt (`No Vietnamese Narration`), `CVLS` đóng vai trò **"bộ phụ đề thị giác"** giúp người học `A2→B1` phân biệt ngay sắc thái câu nói (*ngạc nhiên, mỉa mai, lưỡng lự, lỡ tay, nghĩa ẩn dụ*) mà không cần dịch nghĩa.

---

## 2. Ba Quy tắc Chặn Rủi ro Bắt buộc của `CVLS`

Để tránh quá tải nhận thức cho người học ngoại ngữ, lệch chuẩn độ tuổi hoặc vượt ngân sách thời gian `C3`, mọi cảnh áp dụng `CVLS` phải tuân thủ 3 rào chắn sau:

1. **Quy tắc Tách nhịp Nghe – Nhìn (*Split-Attention Guard* cho `A2→B1`, bảo vệ `A38`, `AX-2`, `AX-5`, `R-44`):**
   - Khác với truyện giấy nơi người đọc tự dừng mắt, người xem video phải nghe tiếng Anh theo thời gian thực.
   - **Trước hoặc sau câu thoại mục tiêu (`0.3–0.8s`):** Được phép bung hiệu ứng thị giác mạnh (*chia ô chéo, `Impact Frame`, chữ tượng thanh `SPLASH!`, chuyển cảnh ẩn dụ*).
   - **Ngay trong lúc nhân vật phát âm cụm câu mục tiêu (*Target Phrase*):** Màn hình phải thu gọn về **1 tiêu điểm rõ ràng** (biểu cảm khuôn mặt/cử chỉ nhân vật + tối đa `1` bong bóng thoại hoặc `1` ký hiệu cảm xúc bổ trợ trực tiếp cho câu nói). Tuyệt đối không nổ nhiều ô nhỏ hay chạy chữ hiệu ứng tranh quyền chú ý với giọng đọc.
2. **Quy tắc Giải phẫu Người lớn & Không Chibi hóa (`C5`, `R-47`, [SRC-86](../../../README.md#7-source-register)):**
   - Ngay cả trong khung hài kịch hay hoảng loạn, nhân vật vẫn giữ tỷ lệ người trưởng thành `7.25–7.75` đầu và số đo gốc tại [Character-Consistency-Bible.md](../Channel/visual-references/Character-Consistency-Bible.md) (`22–32` tuổi).
   - **Cấm biến hình sang đầu to thân nhỏ (*chibi / super-deformed*)** để tránh làm hỏng nhận diện IP và tránh rủi ro bị hệ thống phân loại nhầm gần nội dung trẻ em (*Made for Kids*).
3. **Quy tắc Nguyên bản `100%` & Kiểm soát Chi phí Cảnh Ẩn dụ (`C1`, `C3`, `R-42`, [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)):**
   - Tuyệt đối không tải, chép bố cục hoặc đưa trang truyện/phim thương mại bên ngoài vào quy trình tạo ảnh (`C1`). Mọi mẫu tham chiếu thị giác tự dựng trên `6` nhân vật của `AMN-15` (`BP-01..BP-28`).
   - Khi tách nền nhân vật (`alpha cutout`), bọc viền mực đen đậm hoặc viền sticker mỏng theo phong cách `ZUP-01` để triệt tiêu lỗi lem viền ở tóc xoăn (`Rio`), tóc nhuộm hai màu (`Gemma`) hoặc áo tua rua (`Archer`).
   - Giới hạn các tranh **ẩn dụ vẽ riêng một lần (`Symbolic Metaphor`) tối đa `1–2` khung đắt giá mỗi tập** (chỉ dành cho thành ngữ/cụm trừu tượng như *"drowning in work"*); phần lớn thời lượng phải tái sử dụng kho tư thế, biểu cảm và lớp hiệu ứng thủ tục.

---

## 3. Sáu Nhóm Ngữ pháp Thị giác Truyện tranh (*Comic Visual Grammars*)

### 3.1 Panel Grammar — Ngôn ngữ chia khung (`CVLS-P`)
Trên video, các khung truyện không đứng yên như trang in mà có thể trượt mở, đẩy nhau, chồng lớp hoặc bung ra toàn màn hình:

| Kỹ thuật | Mô tả hình học | Chức năng kể chuyện & sư phạm |
| :--- | :--- | :--- |
| **Sequential Panel Reveal** | Từng ô xuất hiện lần lượt theo trật tự thời gian (`1 → 2 → 3`) | Kiểm soát thứ tự tiếp nhận `Intention → Action → Consequence` (`QA-6`) |
| **Confrontation Split** | Đường cắt chéo chia đôi màn hình, hai gương mặt đối diện | Tranh luận, bất đồng quan điểm, hiểu lầm hai chiều (xem mẫu `BP-10`) |
| **Inset Panel** | Ô cận cảnh nhỏ đè lên khung cảnh rộng | Nhấn vào ánh mắt, bàn tay, tin nhắn điện thoại hoặc vật chứng nhỏ |
| **Panel Breaking** | Lớp nhân vật/đạo cụ tách nền vươn ra ngoài viền khung truyện | Cảm xúc bùng nổ, giật mình hoặc câu cảm thán mạnh |
| **Rapid Micro-panels** | Chuỗi ô nhỏ dồn dập *trước* nhịp thoại | Diễn tả suy nghĩ rối bời, hoảng hốt hoặc chuẩn bị cho cú ngã |
| **Full Bleed** | Xóa toàn bộ khung viền, hình tràn `100%` màn hình | Khoảnh khắc điện ảnh, lắng đọng cảm xúc hoặc hội thoại tự nhiên |

### 3.2 Emotional Grammar — Ký hiệu biểu đạt cảm xúc (`CVLS-E` / *Visual Morphemes*)
Kết hợp biểu cảm gương mặt với các ký hiệu đồ họa ngắn gọn để làm rõ thái độ đằng sau cùng một câu tiếng Anh (ví dụ phân biệt `4` sắc thái của *"Seriously?"*):

| Trạng thái | Tín hiệu thị giác đặc trưng | Ví dụ câu tiếng Anh hỗ trợ trực tiếp |
| :--- | :--- | :--- |
| **Anger / Annoyance** | Tông nền ấm/đỏ gắt, ký hiệu gân giận góc trán, nét viền sắc | *"Are you kidding me?"*, *"Cut it out."* |
| **Shock / Realization** | Đường tia hội tụ hoặc tia lóe trắng ở đồng tử, hậu cảnh tối sập hoặc biến mất | *"Wait a second..."*, *"No way!"*, *"It just clicked!"* |
| **Embarrassment / Guilt** | Vệt ửng hồng/gạch chéo má, giọt mồ hôi, ánh mắt né sang bên | *"Oh no! I didn't mean to!"*, *"My bad..."* |
| **Despair / Exhaustion** | Đường sọc dọc tối phía trên, rút bão hòa sang tông lạnh nặng nề | *"I'm worn out."*, *"I can't take this anymore."* |
| **Excitement** | Mắt bắt sáng, hạt sao/halftone nổ nhẹ, màu nền tươi bùng lên | *"Count me in!"*, *"That's amazing!"* |
| **Deadpan** | Nền phẳng trống, gương mặt đứng yên vô cảm, **cắt đột ngột nhạc nền (`BGM cut`)** | *"That wasn't part of the plan."*, *"Good thing I brought a spare laptop."* |
| **Confusion / Hesitation** | Dấu hỏi nghiêng, đường xoắn nhẹ, khung hơi nghiêng nhẹ | *"Wait—what do you mean?"*, *"Let me think..."* |
| **Warmth / Affection** | Ánh sáng vàng dịu, biên khung mềm, hạt sáng lơ lửng | *"Happens to the best of us."*, *"Want some company?"* |

### 3.3 Speech & Typography Grammar — Ngôn ngữ lời thoại & chữ tượng thanh (`CVLS-S`, `CVLS-T`)
Không hiển thị mọi câu thoại thành phụ đề giống nhau; chỉ bật bong bóng thoại cho các câu trọng tâm hoặc câu mang điểm nhấn diễn xuất, còn lại giữ nhịp hội thoại điện ảnh:

| Loại lời thoại | Hình dáng bong bóng & chữ | Chuyển động (`Animation`) |
| :--- | :--- | :--- |
| **Normal Speech** | Viền bầu dục sạch, đuôi nhọn trỏ về người nói | `Scale-in` êm (`120–160 ms`) khớp đầu câu |
| **Shout / Panic** | Viền gai nhọn (*spiky burst*), chữ in đậm lớn hơn | `Pop-in` nảy nhanh + rung nhẹ `2–3` khung đầu |
| **Whisper / Aside** | Viền nét đứt (*dashed*), cỡ chữ nhỏ gọn | `Fade-in` nhẹ, độ đục hơi dịu |
| **Hesitation** | Bong bóng lượn mềm hoặc tách cụm có dấu `...` | Chữ hiện ngắt nhịp theo đúng khoảng ngập ngừng của giọng đọc |
| **Inner Thought** | Đám mây hoặc khung chữ nhật không đuôi nhọn | Hiện dần êm kèm tiếng hiệu ứng nhẹ |
| **Deadpan / Sarcasm** | Không trang trí màu mè; giữ khung chữ tối giản hoặc không hiện chữ, nhường trọn cho gương mặt tĩnh & ngữ điệu khô | Đứng im tuyệt đối |
| **Comic SFX (`CVLS-T`)** | Chữ vẽ cách điệu (`SPLASH!`, `CRASH!`, `WHOOSH!`, `PING!`) | Bung theo hướng lực vật lý ở nhịp va chạm, biến mất trước câu thoại chính |

### 3.4 Motion Grammar — Ngôn ngữ chuyển động không cần xương (`CVLS-M`)
- **Speed Lines & Radial Focus:** Đường tốc độ song song hoặc hướng tâm tạo cảm giác lao nhanh/chấn động mà nhân vật chỉ cần `1` tư thế chủ chốt.
- **Motion Trails & Afterimage:** Vệt cong theo quỹ đạo bàn tay/chiếc cốc rơi hoặc bóng mờ lưu lại sau cú xoay người nhanh.
- **Impact Frame:** `2–4` khung hình đảo tương phản đen–trắng/màu nhấn ngay điểm va chạm (`cốc chạm bàn`, `cánh cửa đập`).
- **Dutch Tilt & Screen Shake:** Xoay nghiêng góc máy (`3°–8°`) khi mất kiểm soát; rung máy ngắn (`150–250 ms`) khi có chấn động vật lý.
- **Freeze Frame:** Đóng băng khung hình kèm nhãn hoặc nhịp im lặng để tạo điểm rơi hài hước.

### 3.5 Lighting & Color Grammar — Ánh sáng & màu sắc tâm lý (`CVLS-L`, `CVLS-C`, `CVLS-A`)
- **Isolation Spotlight:** Tối sập hậu cảnh, giữ luồng sáng tách riêng nhân vật đang bối rối hoặc tự vấn.
- **Hard Shadow & Neon Rim Light:** Bóng đổ gắt cho khoảnh khắc căng thẳng/bí ẩn (`Rio`, `Cap`); viền sáng neon cho cảnh phố đêm/năng lượng đô thị (`Gemma`, `Leo` — xem `BP-13`, `BP-16`).
- **Memory / Flashback Wash:** Hạ độ bão hòa và làm dịu tương phản khi nhắc lại chuyện cũ (*Point-of-View Stories* `F05`).
- **Color Drop:** Rút toàn bộ màu cảnh về xám/trắng, chỉ giữ lại `1` màu nhấn duy nhất ngay khoảnh khắc sốc hoặc ngượng chín mặt.
- **Atmospheric Layers (`CVLS-A`):** Mưa, hơi nước cốc cà phê, hạt bụi nắng chiều, khói nhẹ tạo chiều sâu sống động cho cảnh tĩnh.

### 3.6 Symbolic Grammar — Ẩn dụ hình ảnh phục vụ *Natural English* (`CVLS-V`)
Chuyển thành ngữ hoặc cách nói bóng gió tiếng Anh thành `1` khung cảnh tưởng tượng ngắn (`1.5–2.5s`) đặt đối lập với thực tế (*Fantasy vs. Reality*):
- *Ví dụ:* `Cap` nói *"I'm drowning in work."* → Cắt nhanh `1.5s` sang khung tưởng tượng `Cap` chìm nghỉm giữa biển giấy tờ, chỉ còn cánh tay cầm ly cà phê giơ lên khỏi mặt giấy → Cắt về thực tế `Cap` ngồi thẳng lưng trước chồng hồ sơ trên bàn. Người học hiểu tức thì sắc thái của *"drowning in work"* mà không cần một chữ dịch tiếng Việt.
- Các mô-típ tiêu biểu: *Shattered Glass* (vỡ mộng), *Stone Petrification* (đứng hình vì sốc), *Soul Drifting* (kiệt sức), *Tangled Wires* (hiểu lầm *wires crossed*), *Fantasy vs. Reality*.

---

## 4. Chữ ký Đạo diễn theo Từng Nhân vật (*Character Visual Signatures*)

Mỗi nhân vật trong `6` người có một bảng "gia vị thị giác" ưu tiên riêng để cá tính bộc lộ ngay trong ngôn ngữ khung hình (đây là gợi ý đạo diễn linh hoạt đặt ở cấu hình ngách, **không** khóa cứng thành khuôn bắt buộc ở mọi câu thoại):

| Nhân vật | Nhịp dựng & Ngôn ngữ hiệu ứng đặc trưng | Màu nhấn hiệu ứng |
| :--- | :--- | :--- |
| **`CHR-01` Gemma** | Chia ô bất đối xứng, *sticker/star burst*, nét vẽ graffiti tinh nghịch, *pink glitch* ngắn khi nảy ý tưởng hoặc luống cuống | Hot Pink `#FF299D` · Acid Lime |
| **`CHR-02` Cap** | Khung cân đối hình học, đường chia thẳng sắc, sơ đồ logic trong suy nghĩ, zoom chậm, **khoảng lặng tắt nhạc (*deadpan*)** | Slate / Warm Amber tối giản |
| **`CHR-03` Rio** | Tương phản sáng–tối mạnh, cắt cận đôi mắt (*Inset Panel*), chuyển tông tím/đêm mượt, khung tĩnh giàu ẩn ý | Deep Violet / Burgundy |
| **`CHR-04` Leo** | *Halftone burst*, chữ động bản lớn, ánh đèn *spotlight* / tia vàng, *freeze-frame* kiểu bìa đĩa hip-hop | Solar Yellow `#FFCF00` · Cyan |
| **`CHR-05` Archer** | Khung rộng điện ảnh (*Full Bleed*), hạt bụi nắng/gió nhẹ, bóng đổ hoàng hôn ấm, nhịp mở chậm vững chãi | Warm Ochre / Terracotta |
| **`CHR-06` Libby** | Dấu hỏi mềm, bong bóng chữ ngập ngừng (`...`), các lựa chọn nhỏ trôi quanh đầu khi phân vân, *pastel wash* dịu | Soft Lilac / Silver |

---

## 5. Phân tầng Kỹ thuật trong `vidkit` + `Remotion` (`D-076`, `D-175`)

### 5.1 Phân biệt 4 loại tài nguyên (tránh trộn lẫn code và mỹ thuật)
1. **Effect Reference:** Tài liệu mô tả ý đồ đạo diễn (tài liệu này) — dùng cho biên kịch và họa sĩ storyboard.
2. **Reusable Procedural Component:** Hiệu ứng hình học và chữ được lập trình bằng mã (`chia ô, viền khung, bong bóng thoại, đường tốc độ, rung máy, spotlight, đổi màu`) — viết `1` lần, truyền tham số dùng lại nhiều tập; tuyệt đối không chứa tên nhân vật hay luật riêng của `AMN-15` trong lõi công cụ ([D-076](../../../README.md)).
3. **Reusable Illustrated Overlay:** Bộ tệp `PNG/SVG` tách nền dùng chung của ngách (`giọt mồ hôi, dấu hỏi, gân giận, sao lấp lánh, vệt nước bắn, khói tách cà phê`).
4. **Scene-Specific Performance & Metaphor Asset:** Các tư thế/biểu cảm nhân vật trích xuất chuẩn hóa theo [Character-Consistency-Bible.md](../Channel/visual-references/Character-Consistency-Bible.md), đạo cụ riêng của tập và tối đa `1–2` tranh ẩn dụ mỗi tập.

### 5.2 Cấu trúc `7` lớp ghép cảnh chuẩn (*Scene Layer Stack*)
1. `Layer 07` — **Typography & Speech Bubbles** (bong bóng thoại SVG, chữ `SFX` tượng thanh)
2. `Layer 06` — **Comic FX & Emotional Symbols** (*speed lines*, *manpu* PNG, *panel borders*)
3. `Layer 05` — **Lighting & Color Treatment** (*spotlight*, *color drop*, *vignette*, *rim tint*)
4. `Layer 04` — **Foreground Occlusion & Atmosphere** (vật cản tiền cảnh mờ, hạt mưa/bụi/hơi nước)
5. `Layer 03` — **Characters & Expressions** (nhân vật tách nền + lớp mặt/tay thay thế; có thể đặt vượt lên trên viền ô khi dùng *Panel Breaking*)
6. `Layer 02` — **Props & Independent Objects** (ly cà phê, laptop, cửa kính chuyển động tách rời nhân vật)
7. `Layer 01` — **Environment & Background** (nền quán cà phê/phố đô thị mở rộng biên cho camera pan/zoom)
- **Trục thời gian âm thanh:** `Voice Acting (ElevenLabs Dialogue) + SFX + BGM` điều khiển trực tiếp điểm rơi của cả `7` lớp.

### 5.3 Phân vai giữa `vidkit` Python và `Remotion` (`VK-91`) để không nghẽn Render
Theo số đo tại [D-175](../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) (`Remotion = 222 ms/khung`) và [D-205](../../../Decisions/D-205_vidkit-scene-cache-syntax-infra.md):
- **`vidkit` Python gốc** đảm nhận: ghép toàn bộ tập, chuẩn hóa âm thanh `-14 LUFS`, phụ đề mềm/đốt ([D-185](../../../Decisions/D-185_mkv-master-and-format-specific-subtitles.md)), đệm khung theo cảnh (`VK-145..148`), và dựng trực tiếp các cảnh `1` khung (*Full Bleed*) chỉ cần *parallax*, zoom/shake, hạt môi trường (`VK-133`) hoặc chỉnh màu (`VK-129`).
- **`Remotion` qua cầu nối `VK-91`** chỉ gọi chọn lọc cho các cảnh thật sự cần đồ họa truyện tranh động phức tạp: **chia khung đa giác động (`CVLS-P`), *Panel Breaking*, bong bóng thoại biến hình (`CVLS-S`), chữ `SFX` cong/nổ (`CVLS-T`) và đường tốc độ vector (`CVLS-M`)**.

### 5.4 Tập con Tối thiểu cho Bước Kiểm chứng (`Minimum Viable CVLS` — chưa xây 10 Engine)
Bảng mã tham chiếu dài hạn gồm `10` nhóm (`CVLS-P` Panel, `CVLS-S` Speech, `CVLS-E` Emotion, `CVLS-M` Motion, `CVLS-L` Lighting, `CVLS-C` Color, `CVLS-T` Typography, `CVLS-V` Metaphor, `CVLS-X` Transition, `CVLS-A` Atmosphere). **Tuy nhiên, nghiêm cấm xây dựng 10 phân hệ phần mềm trước khi có video kiểm chứng.** Ở [Spike `S-2` (`15–20s`)](S2_cvls-coffee-spill-spike.md), chỉ cài đặt tập tối thiểu gồm:
1. `3` bố cục khung (`Full Bleed`, `Diagonal/Inset Split`, `Panel Breaking`).
2. `3` kiểu bóng thoại/chữ (`Panic/Shout Bubble`, `Deadpan Minimal/No-bubble`, `Comic SFX "SPLASH!"`).
3. `3` hiệu ứng cảm xúc & màu (`Radial Speed Lines`, `Pink/Red Embarrassment Color Shift + Sweat Drop`, `Deadpan BGM Cut`).
