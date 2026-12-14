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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.5` (`2026-12-14`: nâng cấp **Narrative Connectivity & Expressive Scriptwriting** theo [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md) / [`SRC-593`](../../../../Sources.md), đồng bộ 1:1 với `05b v1.5` & Persona *Natural Amused Storyteller (C)*; thay `T15` bỏ `[firmly]`) · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1 (46 ảnh + 13 clip VF-02..13), 03 v1.3 (HG-1 LOCKED), 04 v1.4` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **v1.5 — Narrative Flow & Expressive Performance (`D-218` · `2026-12-14` · `🟢 PASS QG-5`).** Đồng bộ `1:1` với `05b_VOICE_PRODUCTION.md` (`v1.5`, `1,101` đơn vị đọc theo đếm regex / `95` câu `T01..T95` theo **Natural Amused Storyteller (C)**), đã gen & đo sạch **`95/95` tệp MP3 `Eleven v4` (`428.56 s` thoại thô · `8.19 MiB`)**, giữ nguyên `100%` chứng cứ `[F-n]/[I-n]/[G-n]` & tính tôn trọng tại `B09`, `B17`, `B20–B21`, đã dựng lại timeline `VP-039_en` (`525.96 s` / `8:45.96`).

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log)
<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt | Mục tiêu | Thay đổi | Trạng thái |
| :--- | :--- | :--- | :--- |
| Pass A | Structure, Meaning & Evidence | Kế thừa `VA-47..50` & bỏ ảnh `Le Van Ninh` ở `B14`; đã đối chiếu lại toàn bộ chi tiết khôi phục (`M14` bắn tỉa `F-03`, `M60` trên xe/máy bay `F-08`, `MAT-49` `F-05`, `PT-76` `F-12`, `Central Highlands` `F-10`, `H-21` `F-15`) khớp `02_SOURCE_DOSSIER.md`. | Đã tái kiểm dossier & manifest |
| Pass B | Narrative Craft & Niche Voice | Làm cho từng beat có một phát hiện, bỏ lặp motif `"collection"`, chuyển `B21` thành cầu nhạc ngắn `16s`; giữ `1,140` đơn vị lời / `94` câu / `9:53`. | Đã khóa văn bản ứng viên |
| Pass C | Editorial Refinement & Listening Experience | Nhập `VO_HANDOFF v1.2` + `Eleven v4` vào `05b` (`T01..T94`), bổ sung outro `T95` (`9.68 s`), thay thế `T37`/`T41`/`T75` bỏ `[quietly]` (`2026-12-14`), đồng bộ `04 v1.3` & `06 v3.1` (`8:46 / 526 s`), đo sạch **`95/95`** take TTS thật (`444.16 s` thô / `1,164` đơn vị lời, `0` lỗi giải mã). | Đã khóa `95/95` take TTS đo thật; đồng bộ `VP-039_en` |

- **Bản v1.5 (đã gen & đo thật `95/95` tệp `Eleven v4`):** **`1,101` đơn vị đọc** (`95` câu: `T01..T94` + `T95` outro `9.68 s`), thoại thô đo thật **`428.56 s` (`8.19 MiB`)**, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.2139`; thời lượng dựng trên `VP-039_en` là **`8:45.96` (`525.96 s`)**, bao gồm cụm kết `25 s` (`10 s Selected Sources` + `15 s Native End Screen` kèm `T95`). Không sửa tốc độ hay retime giọng (`D-212`).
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

### Phân đoạn 0 (`SEQ-00`): Opening — The Collection (`0:00 - 0:19`)

#### Beat `B01` (`0:00 - 0:19` · `19s`: `non_vo=3.16s`, `VO=15.84s`) — A war with more than one generation
- **Tín hiệu hình ảnh (Visual Cue):** Cold open: `VA-08` (cận thép `PPSh-41`), `VF-04` (`B-52D` Ubon `1968`), `VF-05b` (rotor `UH-1` trên mây `1967` `CC BY 3.0`), `VA-26` (lướt tủ súng). Cắt bằng tương phản hình khối; mỗi khung tự có không gian, không hộp tên che tựa. Nhãn nguồn/bảo tàng rõ.
- **Tín hiệu âm thanh (Audio Cue):** Mở bằng một pickup nhạc khám phá và hai điểm nhấn hình, không tiếng nổ. VO vào gần như ngay; nhạc đưa liền sang B02.
- **Lời dẫn (Narration):**
  > A submachine gun with roots in the Second World War. `[F-05]` And a bomber designed for the nuclear age. `[F-15]` Both belong to the Vietnam War. `[F-05, F-15]` And there's quite a story between them. Let's begin with a pair of rifles.

---

### Phân đoạn 1 (`SEQ-01`): The Infantry Arsenal (`0:19 - 1:59`)

#### Beat `B02` (`0:19 - 0:47` · `28s`: `non_vo=2.72s`, `VO=25.28s`) — Two rifles, two generations
- **Tín hiệu hình ảnh (Visual Cue):** `VA-26` nguyên khung tủ kính trên giấy `VP-037`; `VA-25` (`M14`) + `M16` tách nền `birefnet-general` hàng 3 `VA-26` đối đầu ngang; `VA-02` (`USAHEC 1966–1971`, `[T2-ILLUSTRATIVE]`) mở ngữ cảnh thử nghiệm `1962` (bỏ `VA-01` `[BAN-06]`). Không đồng nhất hiện vật `M16A1` trong tủ với `AR-15` thử nghiệm; ghi tên/niên đại riêng.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nhịp sáng vừa. Giảm nhạc nhẹ khi vào con người và hồ sơ; không tiếng kim loại mặc định.
- **Lời dẫn (Narration):**
  > Two American rifles, one museum case... and what a contrast. `[F-01, F-03]` The wooden-stock M-fourteen has that familiar traditional rifle shape. `[F-03]` Beside it, the black rifle looks like it's from another age. `[F-01, F-03]` In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. `[F-01]` So their experience is part of this famous rifle's story, too. `[F-01]`

#### Beat `B03` (`0:47 - 1:17` · `30s`: `non_vo=3.04s`, `VO=26.96s`) — When the new rifle met reality
- **Tín hiệu hình ảnh (Visual Cue):** `VA-03` (`1970`, `[T2-ILLUSTRATIVE]`) & `VA-02` với dateline đúng; `VF-10` (bộ binh Sư đoàn 25 `03/1967`) + `VA-25` (`Armémuseum M14 · CC BY-SA 4.0`, bỏ `VA-01` `[BAN-06]`). Con số chỉ hiện nếu dossier xác nhận đúng mẫu; không zoom cấu kiện, không bảng giải pháp kỹ thuật. Kết bằng hai hiện vật cùng tồn tại.
- **Tín hiệu âm thanh (Audio Cue):** Rút percussion, nhường câu kể về phản hồi của người lính. Một nhịp yên trên tài liệu, rồi motif quay lại nhẹ nhàng.
- **Lời dẫn (Narration):**
  > Now, the new rifle certainly looked modern. But its introduction was anything but smooth. `[F-04]` By nineteen sixty-seven, complaints had reached a congressional inquiry. `[F-04]` Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. `[F-04]` Still, that was just one sample, not the whole army. `[F-04]` The newer rifle was revised, but the old M-fourteen wasn't finished yet. It stayed in service, including as a sniper rifle. `[F-03, F-04]`

#### Beat `B04` (`1:17 - 1:37` · `20s`: `non_vo=2.88s`, `VO=17.12s`) — The less familiar rifle
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh `VA-04` (`NARA 530624 · 1968`) lên trước (`0.8 s` quan sát hầm), rồi `VA-28` (`Photo: Rama · CC BY-SA 3.0 fr`) trưng bày nguyên hiện vật. Tên `SKS` chỉ reveal khi narrator gọi tên. Không gợi ý người xem đoán cấu kiện.
- **Tín hiệu âm thanh (Audio Cue):** Match cut từ hình cũ sang ảnh VA-04, nhạc đổi màu nhẹ, không reset cả bài.
- **Lời dẫn (Narration):**
  > Meanwhile, look at this wartime photograph from the other side. `[F-06]` That's not a Kalashnikov. It's an S-K-S, a Soviet-designed carbine also produced in China. `[F-06]` If you know the war mainly through its famous photographs, this one is worth a closer look.

#### Beat `B05` (`1:37 - 1:59` · `22s`: `non_vo=2.24s`, `VO=19.76s`) — A collection, not a replacement chart
- **Tín hiệu hình ảnh (Visual Cue):** VA-27/28 và ảnh VA-05 đã kiểm provenance. Gallery strip mở rộng để thấy nhiều hiện vật cùng chương, ghi thời kỳ có chứng cứ; không thanh so sánh cỡ đạn, trọng lượng, sức mạnh. Không hàm ý ảnh bảo tàng là cùng một đơn vị.
- **Tín hiệu âm thanh (Audio Cue):** Motif hoàn thành một câu nhạc ngắn, chuyển ngay sang hình dáng hiện vật khác ở B06.
- **Lời dẫn (Narration):**
  > The A-K-forty-seven and its Chinese relatives became familiar images of the war. `[F-06]` Yet the S-K-S appears alongside them in the records. `[F-06]` We know both were present, though not their exact proportions year by year. `[G-1]` So appearances can be a little misleading.

---

### Phân đoạn 2 (`SEQ-02`): Beyond the Rifle (`1:59 - 3:24`)

#### Beat `B06` (`1:59 - 2:20` · `21s`: `non_vo=2.04s`, `VO=18.96s`) — An unexpected silhouette
- **Tín hiệu hình ảnh (Visual Cue):** Hero VA-29 nguyên vẹn, bóng đổ mềm trong layout Battlefield Bronze; reveal tên sau câu đầu, rồi VA-11 (`U.S. Army / USAHEC`) ảnh người lính ở bối cảnh thật. Không cận bản lề, không trình diễn.
- **Tín hiệu âm thanh (Audio Cue):** Một điểm nhạc dí dỏm rất nhẹ ở reveal tên; ambience ảnh thật chỉ là designed sound, không giả băng ghi âm.
- **Lời dẫn (Narration):**
  > And this looks rather at home in a hunting display, doesn't it? Except it's a grenade launcher: the American M-seventy-nine. `[F-07]` It appeared in the early nineteen sixties and became a familiar sight in Vietnam. `[F-07]` The wartime photograph tells us more than the museum display alone.

#### Beat `B07` (`2:20 - 2:40` · `20s`: `non_vo=1.28s`, `VO=18.72s`) — More than the individual rifle
- **Tín hiệu hình ảnh (Visual Cue):** VA-09/VF-10 (`M60` bộ binh)/VA-38 và VA-36/10: chuyển bằng cửa sổ ảnh/phim tư liệu và nhãn lực lượng/thời kỳ, không sơ đồ lắp đặt, không chia bảng hiệu năng. VA-37 chỉ dùng khi đủ điều kiện manifest. Giữ tỷ lệ minh họa trung thực.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc có nhịp tiến vừa phải, dùng edit theo phrase nhạc thay vì stinger mỗi tên.
- **Lời dẫn (Narration):**
  > Another familiar sight in photographs of American soldiers, aircraft and armored vehicles is the M-sixty. `[F-08]` On the other side, we find the Soviet-designed R-P-D light machine gun. `[F-08]` Two infantry support weapons, from very different industrial worlds. `[F-08, I-01]`

#### Beat `B08` (`2:40 - 3:02` · `22s`: `non_vo=2.88s`, `VO=19.12s`) — The photograph that breaks the neat categories
- **Tín hiệu hình ảnh (Visual Cue):** VA-50 toàn ảnh lô vũ khí thu giữ Chiến dịch Coburg (1968, PD-USGov), caption captured equipment và ngày; giữ provenance rõ (VA-15 chỉ chụp 1 tiểu liên đơn lẻ nên ưu tiên VA-50). Không khẳng định cùng một đơn vị sử dụng mọi vật trong ảnh. Dùng chính bố cục lộn xộn để phá nhịp gallery đẹp.
- **Tín hiệu âm thanh (Audio Cue):** Bỏ nhịp lật trang. Cho khoảng nhạc thưa và texture phòng triển lãm, hình ảnh đứng độc lập một nhịp.
- **Lời dẫn (Narration):**
  > Now, put those different worlds together in this photograph from nineteen sixty-eight. `[I-01]` Captured equipment of different origins and generations lies in one place. `[I-01]` Well... history rarely sorts itself into neat museum categories, does it? We can't tell who carried each object, but the mix complicates any simple division by nationality. `[I-01]`

#### Beat `B09` (`3:02 - 3:24` · `22s`: `non_vo=3.84s`, `VO=18.16s`) — The objects that outlast the battlefield
- **Tín hiệu hình ảnh (Visual Cue):** VA-30 bảo tàng AHM nguyên hiện vật (không zoom chữ chỉ dẫn); chỉ bổ sung VA-13 nếu crop bối cảnh sạch tuyệt đối không lộ tay thao tác cài mìn, không thương tích. Không biểu đồ tỷ lệ khi mẫu số chưa rõ. Kết yên, không tạo cảnh bẫy.
- **Tín hiệu âm thanh (Audio Cue):** Rút beat nhạc vui; room tone hoặc nhạc thưa. Không âm nổ. Chuyển sang B10 bằng một câu nhạc mới, không đùa ngay sau hậu quả.
- **Lời dẫn (Narration):**
  > Of course, these objects have a much more sobering side. Mines and other explosive hazards also appear in the wartime records. `[F-11]` Military studies document damage to vehicles and harm to people. `[F-11]` They're not simply unusual objects to admire. Their consequences are part of the history too.

---

### Phân đoạn 3 (`SEQ-03`): Weapons of Necessity (`3:24 - 4:28`)

#### Beat `B10` (`3:24 - 3:42` · `18s`: `non_vo=2.48s`, `VO=15.52s`) — An object with a long family history
- **Tín hiệu hình ảnh (Visual Cue):** VA-08 và VA-07 (`contain`, không lộ tên sớm trên bàn giấy `VP-037`, rồi spotlight `VA-07`). Không zoom bộ phận hoặc biến hình cơ khí. Tên K-50M hiện sau khi đã nhìn thấy hai hiện vật nguyên vẹn. Chương này đổi sang micro-story thay vì tiếp tục thẻ.
- **Tín hiệu âm thanh (Audio Cue):** Motif mới thưa, có khoảng quan sát ngắn; không dùng stinger giật gân.
- **Lời dẫn (Narration):**
  > Notice the family resemblance between these two objects? One comes from a Soviet Second World War design. `[F-05]` The other, the K-fifty-M, has a Vietnamese history. `[F-05]` So how did those two histories meet?

#### Beat `B11` (`3:42 - 4:10` · `28s`: `non_vo=2.64s`, `VO=25.36s`) — A journey across borders
- **Tín hiệu hình ảnh (Visual Cue):** Timeline xuất xứ `1941 (PPSh-41) -> Type 50 (PRC) -> 1962 (Z1)` đúng theo dossier `F-05` (không tự thêm năm `"1950"` cho `Type 50` khi nguồn trích chưa ghi). Bàn hồ sơ nhiều lớp `VP-037` với ảnh `VA-08`, `VA-07`; ảnh tài liệu `VA-41` ở beat kế tiếp. Đồ họa tên quốc gia/niên đại, không sơ đồ lắp ghép, không tuyến vận chuyển thực tế. Mỗi nguồn gốc xuất hiện theo lời kể.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc micro-story có một câu nhạc đi qua các mốc, để narrator tự tạo nhịp dí dỏm ở câu family tree, không tiếng công cụ gia công.
- **Lời dẫn (Narration):**
  > Our trail starts with the Soviet P-P-Sh-forty-one. `[F-05]` China later produced a related model, the Type Fifty. `[F-05]` It reached Vietnam, where the Z-One workshop enters the story in nineteen sixty-two. `[F-05]` The records also point to a French influence, the M-A-T-forty-nine. `[F-05]` Soviet, Chinese, French and Vietnamese history. Well... that's quite a family tree, isn't it? `[F-05, I-01]`

#### Beat `B12` (`4:10 - 4:28` · `18s`: `non_vo=2.40s`, `VO=15.60s`) — What the records can tell us
- **Tín hiệu hình ảnh (Visual Cue):** VA-41 chỉ trang/tựa/tên được kiểm, tránh mọi chú giải kỹ thuật; VA-07 hoặc VA-44 nguyên vẹn giữ điểm rơi. Không hiện tài liệu hậu chiến như ảnh thời chiến. Sau nhịp kết, cắt hẳn từ không gian tủ kính sang khung rộng ảnh thiết giáp B13.
- **Tín hiệu âm thanh (Audio Cue):** Kết câu nhạc micro-story bằng khoảng lặng ngắn; J-cut texture không gian rộng cho B13, không âm chiến đấu giả.
- **Lời dẫn (Narration):**
  > There's even a postwar American intelligence guide documenting the K-fifty-M. `[F-05]` The connections are clearer than the production figures; the records leave that number uncertain. `[F-05, G-3]` That's a long journey for something that fits in a museum case. `[I-01]`

---

### Phân đoạn 4 (`SEQ-04`): Armor & Anti-Armor (`4:28 - 5:37`)

#### Beat `B13` (`4:28 - 4:58` · `30s`: `non_vo=2.56s`, `VO=27.44s`) — The scale changes
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16` (`An Lão 1967`, `[T2-ILLUSTRATIVE]`), phim `M113` lội đồng `VF-07`/`VF-07b` + `VA-17` (`1970`, `[T2-ILLUSTRATIVE]`), `VA-18` ảnh bảo tàng Hà Nội ghi rõ hậu chiến & đúng tên `T-54` (`PT-76` giữ ở lời/typography niên đại, không chú thích nhầm `VA-18` thành `PT-76`); dùng người, đường và kiến trúc trong ảnh cho cảm nhận quy mô. Không callout cải tiến hoặc giả cùng địa điểm.
- **Tín hiệu âm thanh (Audio Cue):** Mở phối khí low strings nhẹ; đổi không gian âm thanh bằng phrase dài hơn, không nhạc chiến thắng.
- **Lời dẫn (Narration):**
  > For the next exhibit... we'll need a bigger case. American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. `[F-12]` Armored carriers appear in photographs of American and South Vietnamese forces, too. `[F-12]` Here's something interesting: American developments of the M-one-thirteen drew on South Vietnamese experience. `[F-12]` North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also appear in the later war. `[F-12]`

#### Beat `B14` (`4:58 - 5:19` · `21s`: `non_vo=2.52s`, `VO=18.48s`) — A wall in Hanoi
- **Tín hiệu hình ảnh (Visual Cue):** VA-32 giữ nguyên bức tường bảo tàng Hà Nội, label provenance; chuyển VA-14 (ảnh hiện vật `RPG-7/B41` thu giữ của USAHEC, PD-USGov — KHÔNG phải ảnh Lê Văn Ninh) với chú thích hiện vật chiến trường. Đã bỏ câu hứa ảnh nhân danh Lê Văn Ninh trước TTS do thiếu ảnh PD/CC sạch; không callout bộ phận hoặc trình diễn sử dụng.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hạ nhẹ trên ảnh tư liệu chiến trường, không dùng hit để nhấn khí tài. Dùng nhịp thở ngắn trước B15.
- **Lời dẫn (Narration):**
  > The armored war brings us to another museum display, this time in Hanoi. `[F-09]` The B-forty and B-forty-one sit together. `[F-09]` Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. `[F-09]` Photographs of captured launchers connect them to the wartime record. `[F-09]`

#### Beat `B15` (`5:19 - 5:37` · `18s`: `non_vo=1.92s`, `VO=16.08s`) — Another part of the same history
- **Tín hiệu hình ảnh (Visual Cue):** VA-31 chỉ cỡ tổng quan hoặc VA-12 có provenance; không zoom tem hướng dẫn. Một montage ngắn nối hiện vật với ảnh phương tiện từ B13, rồi cắt sang toàn ảnh pháo binh. Không bản đồ đối đầu.
- **Tín hiệu âm thanh (Audio Cue):** Một bridge nhạc ngắn, không chapter bumper. Nhường chỗ cho không gian công nghiệp.
- **Lời dẫn (Narration):**
  > American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. `[F-10]` The records place this equipment in the Central Highlands in nineteen seventy-two. `[F-10]` Once again, equipment from different countries appears in the same war. `[F-09, F-10, I-01]`

---

### Phân đoạn 5 (`SEQ-05`): The Heavy Arsenal (`5:37 - 6:47`)

#### Beat `B16` (`5:37 - 5:59` · `22s`: `non_vo=0.80s`, `VO=21.20s`) — An industrial history
- **Tín hiệu hình ảnh (Visual Cue):** VA-47 (`NARA CC70294` `105mm M102` Firebase Exodus `1970-06-25`), phim `CH-47` cẩu pháo `VF-08` (`1968`), khẩu đội `VF-11` (`1967`) & `VF-12` (`1968`), không mô phỏng vận hành `[BAN-06]`. Chuyển thẳng sang VA-23.
- **Tín hiệu âm thanh (Audio Cue):** Texture nhạc rộng, ít nhịp hơn. Không thêm âm cơ khí mô phỏng thao tác. Chuyển thẳng sang VA-23.
- **Lời dẫn (Narration):**
  > That pattern turns up again in the history of artillery. American forces used howitzers with roots in the Second World War, joined in nineteen sixty-six by the newer M-one-oh-two. `[F-13]` And behind all that equipment was an enormous amount of transport, manufacturing and human work. `[F-13]` One photograph makes that clear.

#### Beat `B17` (`5:59 - 6:25` · `26s`: `non_vo=6.32s`, `VO=19.68s`) — The people behind the machine
- **Tín hiệu hình ảnh (Visual Cue):** VA-23 nguyên khung ở mức bối cảnh lao động (`1.5 s` im lặng đầu, `2.92 s` ngắm khuôn mặt người thợ trẻ cuối câu), không zoom quá trình bảo trì, không tái dựng thao tác. Đặt tên và dateline giản dị. Đây là điểm yên thị giác, không biến thành thẻ số liệu.
- **Tín hiệu âm thanh (Audio Cue):** Khoảng 1.5s quan sát trước lời (thử theo hình). Nhạc thưa (piano mộc), ambience trung tính; không hiệu ứng cầu nâng hoặc giả âm hiện trường.
- **Lời dẫn (Narration):**
  > Bien Hoa, nineteen sixty-nine. `[F-13]` Look how small the men seem beside that enormous machine. The photograph belongs to the history of the M-one-oh-seven self-propelled gun. `[F-13]` But what draws my attention here is the people. The machine is only part of the story. So is the work that kept it in service. `[F-13, I-01]`

#### Beat `B18` (`6:25 - 6:47` · `22s`: `non_vo=2.32s`, `VO=19.68s`) — The other heavy arsenal
- **Tín hiệu hình ảnh (Visual Cue):** VA-24 toàn hiện vật bảo tàng, nhãn nguồn; timeline hai giai đoạn nếu được F14 xác nhận. Không tuyến tác chiến, tầm bắn hoặc số đạn. Bắt cầu bằng thay đổi khung hình: từ mặt đất trong ảnh sang nền trời ảnh hàng không.
- **Tín hiệu âm thanh (Audio Cue):** Motif nâng dần, không tạo nhạc cao trào bạo lực. Một L-cut nhạc đưa vào B19.
- **Lời dẫn (Narration):**
  > Another exhibit, back in Hanoi, brings a Soviet design into the artillery story: the M-forty-six. `[F-14]` Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. `[F-14]` Different industrial traditions, all part of the same history. `[I-01]`

---

### Phân đoạn 6 (`SEQ-06`): War in the Sky (`6:47 - 7:56`)

#### Beat `B19` (`6:47 - 7:12` · `25s`: `non_vo=2.60s`, `VO=22.40s`) — A familiar soundless image
- **Tín hiệu hình ảnh (Visual Cue):** Phim `VF-05` (`127-R-4819 CC BY 3.0`) & `VF-02` (`1040VI1524`), `VA-48` (`H-21` flightline `1963-02-21` `PD-USGov`), phim `VF-08b` (`UH-1` LZ `03/1968`) + `VA-49` (`AH-1G Cobra` Pleiku `1969-01-16` `PD-USGov`) — đúng tư liệu cho từng thế hệ trực thăng, không dùng Huey thay H-21 hay Cobra. Đổi sang hình full-bleed với đường chân trời thật, không animation cánh quạt giả.
- **Tín hiệu âm thanh (Audio Cue):** Mở dải âm và nhạc sáng rộng, không mô phỏng chuyến bay hay tiếng cánh quạt. Nhịp cắt thoáng hơn.
- **Lời dẫn (Narration):**
  > Above the ground, that variety is just as striking; think of the Huey. `[F-15]` But the helicopter story began earlier. American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. `[F-15]` Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. `[F-15]` Quite a collection of silhouettes, isn't it? `[I-01]`

#### Beat `B20` (`7:12 - 7:40` · `28s`: `non_vo=2.72s`, `VO=25.28s`) — An aircraft from a different age
- **Tín hiệu hình ảnh (Visual Cue):** Phim `VF-04` (`Ubon 1968`) + `VA-40` bảo tàng với nguồn, phim buồng lái `VF-04b` + `VA-20` (`USAF Jan 1967` `[T2-ILLUSTRATIVE]`), `VA-21` hiện vật bảo tàng Hà Nội. Không suy từ màu sơn ra loại cải tiến, không số lượng bom hay sơ đồ đối đầu. Các lớp ảnh/phim rõ niên đại, mở quy mô thị giác thay vì trình diễn hỏa lực.
- **Tín hiệu âm thanh (Audio Cue):** Cho motif mở rộng về phối khí, giữ giọng tự nhiên. Không âm ném bom hoặc tên lửa; tránh nhạc hùng tráng.
- **Lời dẫn (Narration):**
  > And remember that bomber from the beginning? The B-fifty-two was originally built for nuclear deterrence. `[F-15]` In nineteen sixty-five, it took on a different role in conventional bombing over Southeast Asia. `[F-15]` North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. `[F-15]` The wider Cold War had become part of Vietnam's military history. `[I-01]`

#### Beat `B21` (`7:40 - 7:56` · `16s`: `non_vo=9.20s`, `VO=6.80s`) — The sky becomes part of the collection
- **Tín hiệu hình ảnh (Visual Cue):** `VA-20/21` cặp đối ứng toàn khung (`S49`), sau câu ngắn mở `8.9 s` không lời bằng phim `VF-05b` (`CC BY 3.0`) & `VF-13` (`CH-47 1967`, `S50`), không mô phỏng cuộc đối đầu hay dựng bảng số liệu. `H-01` giữ trong `Episode-Research-Notes.md`.
- **Tín hiệu âm thanh (Audio Cue):** Sau câu thoại, để motif `BGM-26` đạt điểm mở rộng trọn vẹn `8.9 s` rồi trở về màu nhạc opening. Đây là một musical bridge, không phải đoạn thuyết minh về tranh luận số liệu.
- **Lời dẫn (Narration):**
  > By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. `[F-15]`

---

### Phân đoạn 7 (`SEQ-07`): Collection Payoff, Sources & End Screen (`7:56 - 8:46`)

#### Beat `B22` (`7:56 - 8:21` · `25s`: `non_vo=5.16s`, `VO=19.84s`) — The collection comes together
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
| AA-22/23 | B01..23 | Đã nhập `VO_HANDOFF v1.2` + `T95` vào `05b` (`T01..T95`), thay thế `T37`/`T41`/`T75` bỏ `[quietly]`, đồng bộ `04 v1.3` & `06 v3.1` (`8:46 / 526 s`) và đạt parity `0` mismatch (`1,164` đơn vị lời / `444.16 s` đo thật `0` lỗi giải mã). |
| AA-24 | B23 | Tách `10s` nguồn và `15s` End Screen, kiểm đọc trên mobile; bổ sung `1` câu outro `T95` gợi ý hướng series (`D-215`) theo chốt Phương án 2 của Owner (`2026-12-13`), không ghi *"coming soon"*. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` — Pass log ghi rõ revision `v1.3`, phạm vi sửa và kết quả tái kiểm.
- [x] `[QG5-CRIT-2]` — Timecode `8:45.96` (`525.96 s`) đồng bộ `1:1` với `04 v1.4` (`🟢 PASS`) & `VP-039_en`; đã gen & đo đủ **`95/95` tệp `T01..T95` (`Eleven v4`)** thật (`428.56 s` thô, `8.19 MiB`, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.2139`, `min gap = 0.34 s`, không retime giọng); phần nghe kiểm `1x` trên bản dựng cuối `VP-039_en` trình 🔴 `HG-3`.
- [x] `[QG5-CRIT-3]` — Đã đối chiếu toàn bộ `F/I/H/G` và các chi tiết khôi phục (`M14` bắn tỉa, `M60` đa nền tảng, `MAT-49`, `PT-76`, `H-21`, `Central Highlands`) với `02_SOURCE_DOSSIER.md`.
- [x] `[QG5-CRIT-4]` — Hướng lịch sử phi thao tác `[BAN-06]`, không bịa tâm lý; loại `VA-01` tháo rời, giữ tôn trọng tại `B09`/`B17`/`B20–B21`.
- [x] `[QG5-CRIT-5]` — Đã cập nhật từ điển phát âm `05b §2` (`MAT-49`, `PT-76`, `H-21`, bỏ `Le Van Ninh`), giữ nguyên cấu hình `Chuck Miller` / `ElevenLabs v4`.
- [x] `[QG5-CRIT-6]` — Opening trực tiếp `0.4s`, gọi đúng `submachine gun`, không mở logo dài.
- [x] `[QG5-CRIT-7]` — Đồng bộ `1:1` `05` `v1.5` & `05b` `v1.5` (`T01..T95` + `D-212`); `strip_voice_tags.py --check --allow="chuckles"` đạt `0` tag lạ, exit `0`.
- [x] `[QG5-CRIT-8]` — `Selected Sources` / `End Screen` tách riêng `10s -> 15s`; bàn giao ghi công từng ảnh & clip `CC BY` sang Tầng 6.
- [x] `[QG5-CRIT-9]` — Đã chạy `check_narration.py --lang en` (`v1.5`, `PASS`) và kiểm nghe các mẫu câu chốt diễn xuất/kỹ thuật (`T06, T10, T26, T35, T37, T46, T48, T51, T55, T84, T88`).
- [x] `[QG5-CRIT-10]` — Hoàn tất `AA-01..24` revalidation sau nâng cấp `v1.5` (`D-218`).
- [x] `[QG5-CRIT-11]` (`D-218` · `Cold Read & Expressive Read` + `8` Chiều Nghệ thuật): Đã thực hiện Cold Read liên tục toàn mạch `T01..T95` và Expressive Read theo Persona **Natural Amused Storyteller (C)**; `78` câu nâng cấp diễn xuất/mạch nối (`68` đổi wording, gồm `T51` `[chuckles]` đã audition đạt `3.76 s`), giữ tôn trọng `B09`/`B17`/`B20–B21`.

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · `D-218`)

- **Cold Read (đọc liên tục `05b §3b` `T01..T95`, bỏ qua Audio Tags & mã beat):** Mạch suy nghĩ chảy thông từ *Opening* (`T01–T05`) sang *Two American rifles* (`T06–T10`), nối đối chiếu *M16/M14* (`T11–T17`), lật sang *SKS* (`T18–T21`), dẫn qua *M79 hunting display* (`T25–T29`), gom thành cảnh *Coburg untidy picture* (`T33–T36`), lắng xuống *hazards & consequences* (`T37–T41`), bật tò mò lại ở *K-50M family tree* (`T42–T54`), bước sang *bigger case* xe tăng (`T55–T59`), gom *pattern* sang pháo binh & con người Biên Hòa (`T66–T79`), bay lên trời & hồi đáp mở đầu *And remember that bomber from the beginning?* (`T80–T90`), rồi khép lại trọn vẹn (`T91–T95`).
- **Expressive Read & 8 Chiều Nghệ thuật:** Lời văn nói tự nhiên (*contractions*, câu hỏi tò mò *Notice the family resemblance?*, ngập ngừng *Well...*, *dry wit* ở `T35`/`T55`) tự tạo diễn xuất trước khi gắn Audio Tags; giữ tuyệt đối nghiêm trang ở `B09` (`T37–T41`), `B17` (`T71–T76`) và `B20–B21`. Audition `[chuckles]` ở `T51` (`3.76 s`) đạt tiếng cười tự nhiên.

**QG-5: 🟢 PASS (TTS ĐO THẬT 95/95 — ĐỒNG BỘ 8:45.96 SANG `VP-039_en` / `HG-3`).** Đã gen và kiểm đủ `95/95` tệp MP3 `Eleven v4` (`428.56 s` thoại thô, `8.19 MiB`, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.2139`, không retime giọng) khớp `05b v1.5` (`95/95`), `long/04 v1.4` (`8:45.96`) và `VP-039_en`. Bản dựng cuối kèm âm nhạc trình Owner kiểm loa điện thoại tại 🔴 `HG-3`.
