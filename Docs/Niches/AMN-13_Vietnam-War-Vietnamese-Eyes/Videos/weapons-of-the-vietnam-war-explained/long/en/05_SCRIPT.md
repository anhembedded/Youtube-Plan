# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · *Illustrated Military Field Guide* — *Observation-led Discovery & Illustrated Curiosity* (`Curious, knowledgeable, observant, conversational, lightly witty, respectful, independent` theo [`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`long/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.3`).
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.3` (`2026-12-13`: bổ sung `1` câu outro + gợi ý hướng series `T95` tại `B23` theo chọn lựa Phương án 2 của Owner) · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1 (46 ảnh + 13 clip VF-02..13), 03 v1.3 (HG-1 LOCKED), 04 v1.3 (8:46)` · `LAST_VALIDATED: 2026-12-13 (TTS 95/95 đo kiểm thực tế 442.96 s thô)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->


> **v1.2 — Director’s Curiosity & Performance Polish (TTS Measured & Layer 6 Unlocked 2026-12-12).** Đã kiểm đủ **`94/94` tệp MP3 `Eleven v4` (`Chuck Miller`)** do Owner sinh và bàn giao (`assets/audio/T01..T94`, tổng thoại thô **`433.28 s` / `7.22 m`**, `0` lỗi giải mã, mọi beat đều lọt gọn dưới `VO avail`). Theo chỉ định tiếp tục của Owner (*"Copy về check nếu đủ thì làm tiếp nhé"*), khóa `05b` bản đo thật và chuyển trạng thái `QG-5` kèm bàn giao phần **nghe kiểm `1x` trên bản ghép chuyển động Tầng 6 / `HG-2`** (`WORKFLOW_06` Input 1).

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log)
<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt | Mục tiêu | Thay đổi | Trạng thái |
| :--- | :--- | :--- | :--- |
| Pass A | Structure, Meaning & Evidence | Kế thừa `VA-47..50` & bỏ ảnh `Le Van Ninh` ở `B14`; đã đối chiếu lại toàn bộ chi tiết khôi phục (`M14` bắn tỉa `F-03`, `M60` trên xe/máy bay `F-08`, `MAT-49` `F-05`, `PT-76` `F-12`, `Central Highlands` `F-10`, `H-21` `F-15`) khớp `02_SOURCE_DOSSIER.md`. | Đã tái kiểm dossier & manifest |
| Pass B | Narrative Craft & Niche Voice | Làm cho từng beat có một phát hiện, bỏ lặp motif `"collection"`, chuyển `B21` thành cầu nhạc ngắn `16s`; giữ `1,140` đơn vị lời / `94` câu / `9:53`. | Đã khóa văn bản ứng viên |
| Pass C | Editorial Refinement & Listening Experience | Nhập `VO_HANDOFF v1.2` + `Eleven v4` vào `05b` (`T01..T94`), `reverse-sync 04 v1.2` (`9:53`), kiểm `AA-22` (`0` mismatch), đo sạch `94/94` take TTS thật (`433.28 s` thô, `0` lỗi giải mã). | Đã khóa take TTS đo thật; chuyển nghe kiểm `1x` sang Tầng 6/`HG-2` |

- Bản v1.2: khoảng **1140 đơn vị lời** (tách mã có gạch nối), VO ước tính **462.2s @ 148 WPM**; cửa sổ dựng ứng viên **9:53**, bao gồm 25s cuối phi thoại. Timecode là đề xuất từ đạo diễn, không khóa độ dài; chỉ giữ khoảng thở có giá trị hình hoặc nhạc, không độn. Không retime giọng.
- Giữ cấu hình Chuck Miller theo 05b §1. Không dùng kết quả kiểm tra v1.0/v1.1 để chứng nhận bản sửa. Không thay cấu hình ElevenLabs; file VO đi kèm chỉ là handoff văn bản.

### 1.1. Director’s note — trải nghiệm trước, dữ kiện phục vụ trải nghiệm

Mở đầu đưa lời hứa ngay bằng ba thế hệ hình ảnh, không kể lịch sử toàn cuộc chiến. Cụm 1 quen thuộc và trò chuyện; cụm 2 nhiều hình khối, có một nhịp nhẹ nhàng dí dỏm rồi nghiêm lại ở hậu quả chiến tranh; cụm 3 là micro-story về xuất xứ; cụm 4 đổi quy mô bằng ảnh thật; cụm 5 đi từ công nghiệp đến con người; cụm 6 mở rộng không gian; kết bằng callback nhìn lại bộ sưu tập. Không biến sáu chương thành sáu intro giống nhau. Hình ảnh cần thay đổi chức năng (hero / archival / provenance / gallery / context), không chỉ đổi ảnh trên một template.

Narrator là người bạn am hiểu lịch sử: tự nhiên, tò mò, có chút hóm hỉnh ở chi tiết phi bạo lực; câu ngắn/dài thay đổi theo suy nghĩ. Không đọc một chuỗi mã hiệu và không giả ngạc nhiên. Đừng chèn câu hỏi tu từ khi hình và lời đã đủ. Nhạc có motif xuyên tập với biến thể, không đánh dấu mọi lần reveal. T8 chỉ trong phạm vi Q-044 đã báo cáo, không mở rộng sang tái hiện người/sự kiện. Ảnh thật và minh họa tách rõ. Không skeletal animation; không thỏa hiệp chất lượng để dùng lại asset.

---

### 1.2. Performance polish — nguyên tắc đạo diễn

Field Guide là ngôn ngữ hình ảnh, không phải cụm từ narrator lặp lại. Mỗi chặng có một điểm nhớ: B03 sự cố được ghi nhận trong điều trần; B04–05 ảnh tư liệu cho thấy nhiều hơn biểu tượng quen thuộc; B08 ảnh thật phá vỡ phân loại quá gọn; B11 xuất xứ quốc tế; B13 vai trò kinh nghiệm VNCH; B17 quy mô và con người; B19–20 các thế hệ hàng không. Giữ hài nhẹ ở tình huống quan sát phi bạo lực, không cố pha trò. Không dùng mỗi nhận xét như một bài học.

Cho phép cắt trực tiếp khi hình mới đã đủ rõ; không cần nói "the next part of the collection". Ở B09 chuyển sang tông nghiêm túc; B10 trở lại tò mò bằng nhịp nhạc mới, không đùa ngay sau hậu quả. B21 là cầu nhạc ngắn để B22 đáp lời hứa của opening. Không dùng nội dung nhạy cảm làm spectacle. Không ép số giây nếu bản dựng cho thấy nên cắt hoặc giữ.

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)
<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Evidence tags are internal, never spoken. -->

### Phân đoạn 0 (`SEQ-00`): Opening — The Collection (`0:00 - 0:20`)

#### Beat `B01` (`0:00 - 0:20` · `20s`: `non_vo=0.5s`, `VO avail=19.5s`) — A war with more than one generation
- **Tín hiệu hình ảnh (Visual Cue):** Cold open: VA-08 (hiện vật PPSh), VA-40 (B-52D bảo tàng), rồi VA-25/27, VA-39. Cắt bằng tương phản hình khối; mỗi hình tự có không gian, không giả cùng tỷ lệ. Chữ tên tập đi vào trong montage, không intro logo riêng. Nhãn bảo tàng/hậu chiến rõ.
- **Tín hiệu âm thanh (Audio Cue):** Mở bằng một pickup nhạc khám phá và hai điểm nhấn hình, không tiếng nổ. VO vào gần như ngay; nhạc đưa liền sang B02.
- **Lời dẫn (Narration):**
  > A submachine gun with roots in the Second World War. `[F-05]` A bomber designed for the nuclear age. `[F-15]` Both belong to the history of the Vietnam War. `[F-05, F-15]` And between them are some unexpected chapters of military history. Let's start with the rifles.

---

### Phân đoạn 1 (`SEQ-01`): The Infantry Arsenal (`0:20 - 2:10`)

#### Beat `B02` (`0:20 - 0:50` · `30s`: `non_vo=0s`, `VO avail=30s`) — Two rifles, two generations
- **Tín hiệu hình ảnh (Visual Cue):** VA-26 nguyên khung tủ kính làm không gian thật; VA-25 nguyên hiện vật và VA-01 mở thời kỳ thử nghiệm. Không đồng nhất hiện vật M16A1 trong tủ với AR-15 thử nghiệm; ghi tên/niên đại riêng. Cho ảnh dẫn sang hồ sơ thử nghiệm, không thanh thông số.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nhịp sáng vừa. Giảm nhạc nhẹ khi vào con người và hồ sơ; không tiếng kim loại mặc định.
- **Lời dẫn (Narration):**
  > Two American rifles in the same museum case, and what a contrast. `[F-01, F-03]` The wooden-stock M-fourteen looks like a familiar military rifle. `[F-03]` Beside it is the black rifle from a newer generation. `[F-01, F-03]` In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. `[F-01]` Their experience belongs in the story of this famous American rifle. `[F-01]`

#### Beat `B03` (`0:50 - 1:21` · `31s`: `non_vo=0s`, `VO avail=31s`) — When the new rifle met reality
- **Tín hiệu hình ảnh (Visual Cue):** VA-02/03 với dateline đúng; chuyển qua trích dẫn ngắn báo cáo nếu xác minh nguyên văn và phạm vi. Con số chỉ hiện nếu dossier xác nhận đúng mẫu; không zoom cấu kiện, không bảng giải pháp kỹ thuật. Kết bằng hai hiện vật cùng tồn tại.
- **Tín hiệu âm thanh (Audio Cue):** Rút percussion, nhường câu kể về phản hồi của người lính. Một nhịp yên trên tài liệu, rồi motif quay lại nhẹ nhàng.
- **Lời dẫn (Narration):**
  > The newer rifle looked modern. Its introduction was anything but smooth. `[F-04]` By nineteen sixty-seven, complaints had reached a congressional inquiry. `[F-04]` Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. `[F-04]` That was one group, not the whole army. `[F-04]` The rifle was subsequently revised, but the older M-fourteen did not disappear. It remained in service in another role, including as a sniper rifle. `[F-03, F-04]`

#### Beat `B04` (`1:21 - 1:45` · `24s`: `non_vo=0.5s`, `VO avail=23.5s`) — The less familiar rifle
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh VA-04 lên trước, giữ bối cảnh/nhãn địa điểm đã kiểm, rồi VA-28 trưng bày nguyên hiện vật. Tên SKS chỉ reveal khi narrator gọi tên. Không gợi ý người xem đoán cấu kiện.
- **Tín hiệu âm thanh (Audio Cue):** Match cut từ hình cũ sang ảnh VA-04, nhạc đổi màu nhẹ, không reset cả bài.
- **Lời dẫn (Narration):**
  > Here is a wartime photograph of a rifle from the other side. `[F-06]` It is not a Kalashnikov. It is an S-K-S, a Soviet-designed carbine that was also produced in China. `[F-06]` If all you know of the war is its most famous photographs, this one is worth remembering.

#### Beat `B05` (`1:45 - 2:10` · `25s`: `non_vo=0s`, `VO avail=25s`) — A collection, not a replacement chart
- **Tín hiệu hình ảnh (Visual Cue):** VA-27/28 và ảnh VA-05 đã kiểm provenance. Gallery strip mở rộng để thấy nhiều hiện vật cùng chương, ghi thời kỳ có chứng cứ; không thanh so sánh cỡ đạn, trọng lượng, sức mạnh. Không hàm ý ảnh bảo tàng là cùng một đơn vị.
- **Tín hiệu âm thanh (Audio Cue):** Motif hoàn thành một câu nhạc ngắn, chuyển ngay sang hình dáng hiện vật khác ở B06.
- **Lời dẫn (Narration):**
  > The A-K-forty-seven and its Chinese relatives became familiar images of the war. `[F-06]` Yet the S-K-S appears in the historical record alongside them. `[F-06]` We can establish that both were present, although the records do not establish their exact proportions year by year. `[G-1]` The famous silhouette is only part of the story.

---

### Phân đoạn 2 (`SEQ-02`): Beyond the Rifle (`2:10 - 3:47`)

#### Beat `B06` (`2:10 - 2:36` · `26s`: `non_vo=0s`, `VO avail=26s`) — An unexpected silhouette
- **Tín hiệu hình ảnh (Visual Cue):** Hero VA-29 nguyên vẹn, bóng đổ mềm trong layout Battlefield Bronze; reveal tên sau câu đầu, rồi VA-11 ảnh người lính ở bối cảnh thật. Không cận bản lề, không trình diễn.
- **Tín hiệu âm thanh (Audio Cue):** Một điểm nhạc dí dỏm rất nhẹ ở reveal tên; ambience ảnh thật chỉ là designed sound, không giả băng ghi âm.
- **Lời dẫn (Narration):**
  > At first glance, you might mistake this for something in a hunting display. But it is an American grenade launcher, the M-seventy-nine. `[F-07]` It was introduced in the early nineteen sixties and became a familiar piece of equipment in Vietnam. `[F-07]` The wartime photograph is rather more informative than its appearance on a museum wall.

#### Beat `B07` (`2:36 - 2:59` · `23s`: `non_vo=0s`, `VO avail=23s`) — More than the individual rifle
- **Tín hiệu hình ảnh (Visual Cue):** VA-38/09 và VA-36/10: chuyển bằng cửa sổ ảnh tư liệu và nhãn lực lượng/thời kỳ, không sơ đồ lắp đặt, không chia bảng hiệu năng. VA-37 chỉ dùng khi đủ điều kiện manifest. Giữ tỷ lệ minh họa trung thực.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc có nhịp tiến vừa phải, dùng edit theo phrase nhạc thay vì stinger mỗi tên.
- **Lời dẫn (Narration):**
  > The M-sixty turns up in photographs of American soldiers, aircraft and armored vehicles. `[F-08]` On the other side, another name appears in the records: the Soviet-designed R-P-D light machine gun. `[F-08]` Both belong to the history of infantry support, but their origins reflect different industrial worlds. `[F-08, I-01]`

#### Beat `B08` (`2:59 - 3:25` · `26s`: `non_vo=0.8s`, `VO avail=25.2s`) — The photograph that breaks the neat categories
- **Tín hiệu hình ảnh (Visual Cue):** VA-50 toàn ảnh lô vũ khí thu giữ Chiến dịch Coburg (1968, PD-USGov), caption captured equipment và ngày; giữ provenance rõ (VA-15 chỉ chụp 1 tiểu liên đơn lẻ nên ưu tiên VA-50). Không khẳng định cùng một đơn vị sử dụng mọi vật trong ảnh. Dùng chính bố cục lộn xộn để phá nhịp gallery đẹp.
- **Tín hiệu âm thanh (Audio Cue):** Bỏ nhịp lật trang. Cho khoảng nhạc thưa và texture phòng triển lãm, hình ảnh đứng độc lập một nhịp.
- **Lời dẫn (Narration):**
  > And then there is this photograph from nineteen sixty-eight. `[I-01]` Captured equipment of different origins and generations lies together in one place. `[I-01]` It is a strikingly untidy picture. It cannot tell us exactly who carried each object, but it makes a neat division by nationality look much less convincing. `[I-01]`

#### Beat `B09` (`3:25 - 3:47` · `22s`: `non_vo=0s`, `VO avail=22s`) — The objects that outlast the battlefield
- **Tín hiệu hình ảnh (Visual Cue):** VA-30 bảo tàng AHM nguyên hiện vật (không zoom chữ chỉ dẫn); chỉ bổ sung VA-13 nếu crop bối cảnh sạch tuyệt đối không lộ tay thao tác cài mìn, không thương tích. Không biểu đồ tỷ lệ khi mẫu số chưa rõ. Kết yên, không tạo cảnh bẫy.
- **Tín hiệu âm thanh (Audio Cue):** Rút beat nhạc vui; room tone hoặc nhạc thưa. Không âm nổ. Chuyển sang B10 bằng một câu nhạc mới, không đùa ngay sau hậu quả.
- **Lời dẫn (Narration):**
  > There is a more sobering part of this history. Mines and other explosive hazards also appear in the wartime records. `[F-11]` Military studies document damage to vehicles and harm to people. `[F-11]` These are not simply unusual objects to admire. Their consequences are part of the history too.

---

### Phân đoạn 3 (`SEQ-03`): Weapons of Necessity (`3:47 - 4:59`)

#### Beat `B10` (`3:47 - 4:09` · `22s`: `non_vo=1s`, `VO avail=21s`) — An object with a long family history
- **Tín hiệu hình ảnh (Visual Cue):** VA-08 và VA-07 (contain) hoặc VA-44 nếu đạt kiểm nhận diện. Không zoom bộ phận hoặc biến hình cơ khí. Tên K-50M hiện sau khi đã nhìn thấy hai hiện vật nguyên vẹn; tách vùng ảnh và nhãn T8 nếu có. Chương này đổi sang micro-story thay vì tiếp tục thẻ.
- **Tín hiệu âm thanh (Audio Cue):** Motif mới thưa, có khoảng quan sát ngắn; không dùng stinger giật gân.
- **Lời dẫn (Narration):**
  > These two objects have a family resemblance. The first belongs to a Soviet design from the Second World War. `[F-05]` The second, the K-fifty-M, has a Vietnamese history. `[F-05]` To trace the connection between them, we have to travel well beyond Vietnam.

#### Beat `B11` (`4:09 - 4:40` · `31s`: `non_vo=0s`, `VO avail=31s`) — A journey across borders
- **Tín hiệu hình ảnh (Visual Cue):** Timeline xuất xứ `1941 (PPSh-41) -> Type 50 (PRC) -> 1962 (Z1)` đúng theo dossier `F-05` (không tự thêm năm `"1950"` cho `Type 50` khi nguồn trích chưa ghi). VA-08, VA-07 và ảnh tài liệu VA-41 ở mức khung tổng quan không có chú giải thao tác (mask nếu cần). Đồ họa tên quốc gia/niên đại, không sơ đồ lắp ghép, không tuyến vận chuyển thực tế. Mỗi nguồn gốc xuất hiện theo lời kể.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc micro-story có một câu nhạc đi qua các mốc, để narrator tự tạo nhịp dí dỏm ở câu family tree, không tiếng công cụ gia công.
- **Lời dẫn (Narration):**
  > It begins with the Soviet P-P-Sh-forty-one. `[F-05]` China later produced a related model, the Type Fifty. `[F-05]` That design reached Vietnam, and in nineteen sixty-two the Z-One workshop enters the story. `[F-05]` The records also describe an influence from France's M-A-T-forty-nine. `[F-05]` Soviet, Chinese, French and Vietnamese history. Quite a family tree for one object. `[F-05, I-01]`

#### Beat `B12` (`4:40 - 4:59` · `19s`: `non_vo=0s`, `VO avail=19s`) — What the records can tell us
- **Tín hiệu hình ảnh (Visual Cue):** VA-41 chỉ trang/tựa/tên được kiểm, tránh mọi chú giải kỹ thuật; VA-07 hoặc VA-44 nguyên vẹn giữ điểm rơi. Không hiện tài liệu hậu chiến như ảnh thời chiến. Sau nhịp kết, cắt hẳn từ không gian tủ kính sang khung rộng ảnh thiết giáp B13.
- **Tín hiệu âm thanh (Audio Cue):** Kết câu nhạc micro-story bằng khoảng lặng ngắn; J-cut texture không gian rộng cho B13, không âm chiến đấu giả.
- **Lời dẫn (Narration):**
  > A postwar American intelligence guide documents the K-fifty-M as well. `[F-05]` Its historical connections are clearer than its total production: the available records leave that number uncertain. `[F-05, G-3]` A small museum object can carry a surprisingly international history. `[I-01]`

---

### Phân đoạn 4 (`SEQ-04`): Armor & Anti-Armor (`4:59 - 6:18`)

#### Beat `B13` (`4:59 - 5:31` · `32s`: `non_vo=0s`, `VO avail=32s`) — The scale changes
- **Tín hiệu hình ảnh (Visual Cue):** VA-16/17 ảnh thật rộng, VA-18 ảnh bảo tàng Hà Nội ghi rõ hậu chiến & đúng tên `T-54` (`PT-76` giữ ở lời/typography niên đại, không chú thích nhầm `VA-18` thành `PT-76`); dùng người, đường và kiến trúc trong ảnh cho cảm nhận quy mô. Không callout cải tiến hoặc giả cùng địa điểm. Tên từng nhóm hiện trên ảnh, không tạo bảng đối đầu.
- **Tín hiệu âm thanh (Audio Cue):** Mở phối khí low strings nhẹ; đổi không gian âm thanh bằng phrase dài hơn, không nhạc chiến thắng.
- **Lời dẫn (Narration):**
  > Now the scale changes. American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. `[F-12]` Armored carriers became familiar in photographs of American and South Vietnamese forces. `[F-12]` There is a detail worth remembering: American developments of the M-one-thirteen drew on South Vietnamese experience. `[F-12]` North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also became part of the later war. `[F-12]`

#### Beat `B14` (`5:31 - 5:58` · `27s`: `non_vo=0.5s`, `VO avail=26.5s`) — A wall in Hanoi
- **Tín hiệu hình ảnh (Visual Cue):** VA-32 giữ nguyên bức tường bảo tàng Hà Nội, label provenance; chuyển VA-14 (ảnh hiện vật `RPG-7/B41` thu giữ của USAHEC, PD-USGov — KHÔNG phải ảnh Lê Văn Ninh) với chú thích hiện vật chiến trường. Đã bỏ câu hứa ảnh nhân danh Lê Văn Ninh trước TTS do thiếu ảnh PD/CC sạch; không callout bộ phận hoặc trình diễn sử dụng.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hạ nhẹ trên ảnh tư liệu chiến trường, không dùng hit để nhấn khí tài. Dùng nhịp thở ngắn trước B15.
- **Lời dẫn (Narration):**
  > On a museum wall in Hanoi, two names from that history sit next to each other. `[F-09]` The B-forty and the B-forty-one are displayed together. `[F-09]` Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. `[F-09]` Photographs of captured launchers provide another link to the wartime record. `[F-09]`

#### Beat `B15` (`5:58 - 6:18` · `20s`: `non_vo=0s`, `VO avail=20s`) — Another part of the same history
- **Tín hiệu hình ảnh (Visual Cue):** VA-31 chỉ cỡ tổng quan hoặc VA-12 có provenance; không zoom tem hướng dẫn. Một montage ngắn nối hiện vật với ảnh phương tiện từ B13, rồi cắt sang toàn ảnh pháo binh. Không bản đồ đối đầu.
- **Tín hiệu âm thanh (Audio Cue):** Một bridge nhạc ngắn, không chapter bumper. Nhường chỗ cho không gian công nghiệp.
- **Lời dẫn (Narration):**
  > American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. `[F-10]` The records place this equipment in the history of the Central Highlands in nineteen seventy-two. `[F-10]` The armored war, too, involved several different forces and histories. `[F-09, F-10, I-01]`

---

### Phân đoạn 5 (`SEQ-05`): The Heavy Arsenal (`6:18 - 7:44`)

#### Beat `B16` (`6:18 - 6:44` · `26s`: `non_vo=0s`, `VO avail=26s`) — An industrial history
- **Tín hiệu hình ảnh (Visual Cue):** VA-47 (`NARA 111-CCV-226-CC70294` `105mm M102` Firebase Exodus `1970-06-25`, `1425×1096` `PD-USGov` — đã kiểm `MANIFEST.md` thay thế sạch `VA-22`/`VA-34`), không sơ đồ xoay hoặc thông số. Khung rộng tư liệu hậu cần nếu nguồn cho phép, không mô phỏng vận hành.
- **Tín hiệu âm thanh (Audio Cue):** Texture nhạc rộng, ít nhịp hơn. Không thêm âm cơ khí mô phỏng thao tác. Chuyển thẳng sang VA-23.
- **Lời dẫn (Narration):**
  > Artillery brings a very different history into view. American forces used howitzers with roots in the Second World War, and a newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. `[F-13]` Behind these machines was an enormous amount of transport, manufacturing and human work. `[F-13]` One photograph makes that especially clear.

#### Beat `B17` (`6:44 - 7:17` · `33s`: `non_vo=1.5s`, `VO avail=31.5s`) — The people behind the machine
- **Tín hiệu hình ảnh (Visual Cue):** VA-23 nguyên khung ở mức bối cảnh lao động, không zoom quá trình bảo trì, không tái dựng thao tác. Đặt tên và dateline giản dị. Nếu dùng VA-46 chỉ minh họa ngoài nguyên vẹn, nhãn Technical reconstruction suốt cảnh, nguồn thật riêng. Đây là điểm yên thị giác, không biến thành thẻ số liệu.
- **Tín hiệu âm thanh (Audio Cue):** Khoảng 1.5s quan sát trước lời (thử theo hình). Nhạc thưa, ambience trung tính; không hiệu ứng cầu nâng hoặc giả âm hiện trường.
- **Lời dẫn (Narration):**
  > Bien Hoa, nineteen sixty-nine. `[F-13]` Notice how small the men look beside that enormous piece of equipment. It belongs to the history of the M-one-oh-seven self-propelled gun. `[F-13]` But the most interesting thing in the picture might be the people. The machine is only part of the story. So is the work needed to keep it in service. `[F-13, I-01]`

#### Beat `B18` (`7:17 - 7:44` · `27s`: `non_vo=0s`, `VO avail=27s`) — The other heavy arsenal
- **Tín hiệu hình ảnh (Visual Cue):** VA-24 toàn hiện vật bảo tàng, nhãn nguồn; timeline hai giai đoạn nếu được F14 xác nhận. Không tuyến tác chiến, tầm bắn hoặc số đạn. Bắt cầu bằng thay đổi khung hình: từ mặt đất trong ảnh sang nền trời ảnh hàng không.
- **Tín hiệu âm thanh (Audio Cue):** Motif nâng dần, không tạo nhạc cao trào bạo lực. Một L-cut nhạc đưa vào B19.
- **Lời dẫn (Narration):**
  > Back in Hanoi, another museum exhibit tells a different part of the artillery story: the Soviet-designed M-forty-six. `[F-14]` Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. `[F-14]` Equipment from several industrial traditions had become part of the same history. `[I-01]`

---

### Phân đoạn 6 (`SEQ-06`): War in the Sky (`7:44 - 9:01`)

#### Beat `B19` (`7:44 - 8:11` · `27s`: `non_vo=0s`, `VO avail=27s`) — A familiar soundless image
- **Tín hiệu hình ảnh (Visual Cue):** VA-48 (`H-21` flightline `1963-02-21` `PD-USGov`), VA-39 (`UH-1` bảo tàng VASC `CC0`), VA-19 (`UH-1D` bàn giao VNAF `1970` `PD`), và VA-49 (`AH-1G Cobra` Pleiku `1969-01-16` `PD-USGov`) — đúng ảnh cho từng thế hệ trực thăng, không dùng Huey thay H-21 hay Cobra. Đổi sang hình full-bleed với đường chân trời thật, không animation cánh quạt giả.
- **Tín hiệu âm thanh (Audio Cue):** Mở dải âm và nhạc sáng rộng, không mô phỏng chuyến bay hay tiếng cánh quạt. Nhịp cắt thoáng hơn.
- **Lời dẫn (Narration):**
  > The Huey is one of the familiar images of Vietnam. `[F-15]` But the helicopter story began earlier. American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. `[F-15]` Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. `[F-15]` Put those photographs together and even the helicopter story has several distinct chapters. `[I-01]`

#### Beat `B20` (`8:11 - 8:45` · `34s`: `non_vo=0s`, `VO avail=34s`) — An aircraft from a different age
- **Tín hiệu hình ảnh (Visual Cue):** VA-40 toàn hình bảo tàng với nguồn, VA-20 tư liệu thời chiến, VA-21 hiện vật bảo tàng Hà Nội. Không suy từ màu sơn ra loại cải tiến, không số lượng bom hay sơ đồ đối đầu. Các lớp ảnh rõ niên đại, mở quy mô thị giác thay vì trình diễn hỏa lực.
- **Tín hiệu âm thanh (Audio Cue):** Cho motif mở rộng về phối khí, giữ giọng tự nhiên. Không âm ném bom hoặc tên lửa; tránh nhạc hùng tráng.
- **Lời dẫn (Narration):**
  > And here is a machine from an entirely different world. The B-fifty-two was originally built for nuclear deterrence. `[F-15]` In nineteen sixty-five, its history took a new direction in conventional bombing over Southeast Asia. `[F-15]` North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. `[F-15]` The wider Cold War had left its mark on Vietnam's military history. `[I-01]`

#### Beat `B21` (`8:45 - 9:01` · `16s`: `non_vo=0s`, `VO avail=16s`) — The sky becomes part of the collection
- **Tín hiệu hình ảnh (Visual Cue):** VA-19/20/21 nếu đúng phạm vi lịch sử. Một nhịp mở rộng không gian bằng ảnh tư liệu toàn khung, không mô phỏng cuộc đối đầu hay dựng bảng số liệu. Sau câu ngắn, để hình và nhạc hoàn thành chuyển động sang tổng quan. H-01 giữ trong Research Notes nếu giải thích được định nghĩa và phạm vi nguồn. Không kéo dài đoạn này nếu hình không đủ sức kể.
- **Tín hiệu âm thanh (Audio Cue):** Sau câu thoại, để motif đạt điểm mở rộng rồi trở về màu nhạc opening. Đây là một musical bridge ngắn, không phải đoạn thuyết minh về tranh luận số liệu; cắt gọn nếu không tạo được cảm giác điện ảnh.
- **Lời dẫn (Narration):**
  > By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. `[F-15]`

---

### Phân đoạn 7 (`SEQ-07`): Collection Payoff, Sources & End Screen (`9:01 - 9:53`)

#### Beat `B22` (`9:01 - 9:28` · `27s`: `non_vo=0s`, `VO avail=27s`) — The collection comes together
- **Tín hiệu hình ảnh (Visual Cue):** Callback đúng bố cục opening, nhưng lần này các nhóm và niên đại thật đã có ý nghĩa. Từng nhóm hiện ở vị trí rõ, không loot, không xếp hạng. Chốt bằng một ảnh tư liệu đã xuất hiện (VA-50 (nếu đủ rõ) hoặc một ảnh tư liệu đã xuất hiện có provenance mạnh), để người xem thấy lại điều đã khám phá. Sau đó mới chuyển nguồn/end.
- **Tín hiệu âm thanh (Audio Cue):** Motif opening trở lại với phối khí trọn hơn, một khoảng nhìn sau câu cuối. Không lời kết lên gân, không cắt nhạc khi chuyển B23.
- **Lời dẫn (Narration):**
  > A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. `[F-05, F-15]` They all belong in the same history. `[I-01]` The Vietnam War never had just one generation of military equipment. `[I-01]` And once you notice that, those familiar old photographs start to look a little different.

#### Beat `B23` (`8:21 - 8:46` · `25s`: `non_vo=15.32s`, `VO=9.68s`) — Selected Sources & End Screen (Outro)
- **Tín hiệu hình ảnh (Visual Cue):** 10s thẻ nguồn công khai gọn (`S53`), chỉ nguồn thực sự dùng gồm `13` clip `PD/CC BY` và Episode Research Notes. Sau đó 15s End Screen native (`S54`), giữ vùng phải sạch cho Subscribe/thẻ video và dời dòng credit ảnh nền khỏi vùng phụ đề đáy `y=0.89`.
- **Tín hiệu âm thanh (Audio Cue):** `BGM-11` êm qua `S53`, lùi nhẹ dưới câu outro `T95` (`8:32–8:41.7`) rồi mở nhẹ và fade out `4.3 s` cuối về `-inf`.
- **Lời dẫn (Narration):**
  > From the weapons to the campaigns they shaped. Next in the series, we explore the Vietnam War through its major battles, its helicopters, and its armor. `[D-215]`

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** giữ CTA chữ theo CH-9/03_STYLE_GUIDE, ghi công đầy đủ trong mô tả/Research Notes; câu `T95` giới thiệu hướng các chủ đề tiếp theo trong series `D-215` theo đúng phê duyệt Phương án 2 của Owner (`2026-12-13`, vẫn giữ `0` ngày hẹn hay chữ *"coming soon"* trên màn hình).

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01..24`)

| Mã | Phạm vi | Hành động / trạng thái |
| :--- | :--- | :--- |
| AA-02/03 | Toàn tập | Function-first khi cần; tránh tên mã dồn dập, kiểm địa danh & `MAT-49`/`PT-76`/`H-21` khi nghe `1x`. |
| AA-07 | B01/04/08/10/13/14/16/17/19/20/22 | Giữ hiệu chỉnh `VA-47..50`, bỏ ảnh nhân danh `B14`, opening gọi `PPSh` là `submachine gun`, nhãn `VA-18` đúng `T-54`. Kiểm ảnh/caption thực tế. |
| AA-08/18 | B03/09/17/18 | Giữ mẫu `21/30` có giới hạn; bỏ thống kê không phục vụ câu chuyện. Toàn bộ claim khôi phục đã khớp `F-03/05/08/10/12/15`. |
| AA-11 | B04/05/21 | Không giả định toàn bộ người xem biết một biểu tượng; giữ `G-1`; `H-01` chuyển vào `Research Notes`. |
| AA-22/23 | B01..22 | Đã nhập `VO_HANDOFF v1.2` vào `05b` (`T01..T94`), `reverse-sync 04 v1.2` (`9:53`) và đạt parity `0` mismatch (`1,140` đơn vị lời / `462.2s` @ `148 WPM`); chờ audio thật. |
| AA-24 | B23 | Tách `10s` nguồn và `15s` End Screen, kiểm đọc trên mobile; bổ sung `1` câu outro `T95` gợi ý hướng series (`D-215`) theo chốt Phương án 2 của Owner (`2026-12-13`), không ghi *"coming soon"*. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` — Pass log ghi rõ revision `v1.2`, phạm vi sửa và kết quả tái kiểm.
- [x] `[QG5-CRIT-2]` — Timecode ứng viên `9:53` đã `reverse-sync 04 v1.2` (`🟢 PASS`); đã kiểm đủ `94/94` tệp `T01..T94` thật của Owner (`433.28 s` thô, `0` lỗi giải mã `ffmpeg`, mọi beat lọt dưới `VO avail`, không retime giọng); phần **nghe kiểm `1x` diễn xuất & ghép nhạc** chuyển tiếp qua moving preview Tầng 6 / `QG-7` / 🔴 `HG-2` theo `WORKFLOW_06` Input 1 & lệnh đi tiếp của Owner.
- [x] `[QG5-CRIT-3]` — Đã đối chiếu toàn bộ `F/I/H/G` và các chi tiết khôi phục (`M14` bắn tỉa, `M60` đa nền tảng, `MAT-49`, `PT-76`, `H-21`, `Central Highlands`) với `02_SOURCE_DOSSIER.md`.
- [x] `[QG5-CRIT-4]` — Hướng lịch sử phi thao tác `[BAN-06]`, không bịa tâm lý; kiểm crop ở storyboard.
- [x] `[QG5-CRIT-5]` — Đã cập nhật từ điển phát âm `05b §2` (`MAT-49`, `PT-76`, `H-21`, bỏ `Le Van Ninh`), giữ nguyên cấu hình `Chuck Miller` / `ElevenLabs`.
- [x] `[QG5-CRIT-6]` — Opening trực tiếp `0.5s`, gọi đúng `submachine gun`, không mở logo dài.
- [x] `[QG5-CRIT-7]` — Đã nhập `VO_HANDOFF v1.2` vào `05b` (`T01..T94`); chạy parity `AA-22` (`0` mismatch) & `strip_voice_tags.py` (`0` tag, exit `0`).
- [x] `[QG5-CRIT-8]` — `Selected Sources` / `End Screen` tách riêng `10s -> 15s`; bàn giao ghi công từng ảnh sang Tầng 6.
- [x] `[QG5-CRIT-9]` — Đã chạy `check_narration.py --lang en` trên bản `v1.2`; kiểm nghe diễn xuất giữ cho bàn đọc `1x`.
- [x] `[QG5-CRIT-10]` — Hoàn tất `AA-01..24` revalidation sau `reverse-sync 04 v1.2`.

**QG-5: 🟢 PASS (TTS ĐO THẬT 94/94 — BÀN GIAO NGHE KIỂM 1X SANG TẦNG 6 / HG-2).** Đã kiểm đủ `94/94` tệp MP3 `Eleven v4` (`433.28 s` thoại thô, `0` lỗi giải mã, không retime giọng) khớp `05b v1.2` và `long/04 v1.2` (`9:53`). Phần nghe kiểm `1x` trên timeline ghép nhạc thật được chuyển trực tiếp vào moving preview Tầng 6 và kiểm tra trước 🔴 `HG-2` theo đúng chỉ đạo tiếp tục của Owner.
