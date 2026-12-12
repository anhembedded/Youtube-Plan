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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.0, 03 v1.3 (HG-1 LOCKED), 04 v1.0 (QG-4 PASS)` · `LAST_VALIDATED: 2026-12-12 (editorial revision; revalidation pending)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->


> **v1.1 — Director's Performance & Discovery Pass.** Bản sửa nghệ thuật từ hai file v1.0: ưu tiên trải nghiệm xem, cá tính giọng kể, câu chuyện hiện vật và nhịp điện ảnh. Giữ 8 phân đoạn, 23 beat ID và phạm vi HG-1 đã báo cáo; không giữ cứng thời lượng 12:15 hoặc quota thông số. Không thay đổi voice settings, không xác minh lại fact ledger. Các claim kế thừa cần đối chiếu Source Dossier trước khóa QG-5. Timing mới là ước tính đạo diễn, cần reverse-sync 04 và timeline; chưa phải thời lượng đo từ TTS.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log)
<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt | Mục tiêu | Thay đổi | Trạng thái |
| :--- | :--- | :--- | :--- |
| Pass A | Structure, Meaning & Evidence | Kế thừa trục 6 cụm và ID F/I/H/U từ v1.0; bỏ claim thừa hoặc quá cụ thể. | Đã sửa biên tập, chờ đối chiếu dossier |
| Pass B | Narrative Craft & Niche Voice | Viết lại theo observation-led discovery: nhận diện, micro-story, đổi quy mô và callback. | Đã hoàn thành bản ứng viên |
| Pass C | Editorial Refinement & Listening Experience | Đồng bộ script và 05b, phân bổ thời gian hình/nhạc riêng, chuẩn hóa lời đọc. | Đã kiểm khớp text, chưa nghe audio |

- Bản v1.1: **1309 đơn vị lời ước tính (tách thành phần gạch nối), 95 câu**, VO khoảng **530.7s @ 148 WPM**; hold trước lời 4.8s; quỹ dựng còn lại 93.5s dành cho các hành động hình/nhạc và khoảng thở. Cửa sổ ứng viên **10:54**, gồm 25s cuối phi thoại. Không ép giọng vừa timecode; đo take thực rồi điều chỉnh hình.
- Giữ cấu hình Chuck Miller theo 05b §1. Không dùng kết quả check_narration.py hay strip_voice_tags.py của v1.0 để chứng nhận bản sửa.

### 1.1. Director’s note — trải nghiệm trước, dữ kiện phục vụ trải nghiệm

Mở đầu đưa lời hứa ngay bằng ba thế hệ hình ảnh, không kể lịch sử toàn cuộc chiến. Cụm 1 quen thuộc và trò chuyện; cụm 2 nhiều hình khối, có một nhịp nhẹ nhàng dí dỏm rồi nghiêm lại ở hậu quả chiến tranh; cụm 3 là micro-story về xuất xứ; cụm 4 đổi quy mô bằng ảnh thật; cụm 5 đi từ công nghiệp đến con người; cụm 6 mở rộng không gian; kết bằng callback nhìn lại bộ sưu tập. Không biến sáu chương thành sáu intro giống nhau. Hình ảnh cần thay đổi chức năng (hero / archival / provenance / gallery / context), không chỉ đổi ảnh trên một template.

Narrator là người bạn am hiểu lịch sử: tự nhiên, tò mò, có chút hóm hỉnh ở chi tiết phi bạo lực; câu ngắn/dài thay đổi theo suy nghĩ. Không đọc một chuỗi mã hiệu và không giả ngạc nhiên. Đừng chèn câu hỏi tu từ khi hình và lời đã đủ. Nhạc có motif xuyên tập với biến thể, không đánh dấu mọi lần reveal. T8 chỉ trong phạm vi Q-044 đã báo cáo, không mở rộng sang tái hiện người/sự kiện. Ảnh thật và minh họa tách rõ. Không skeletal animation; không thỏa hiệp chất lượng để dùng lại asset.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)
<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Evidence tags are internal, never spoken. -->

### Phân đoạn 0 (`SEQ-00`): Opening — The Collection (`0:00 - 0:22`)

#### Beat `B01` (`0:00 - 0:22` · `22s`: `non_vo=0.5s`, `VO avail=21.5s`) — A war with more than one generation
- **Tín hiệu hình ảnh (Visual Cue):** Cold open: VA-08 (hiện vật PPSh), VA-40 (B-52D bảo tàng), rồi VA-25/27, VA-39. Cắt bằng tương phản hình khối; mỗi hình tự có không gian, không giả cùng tỷ lệ. Chữ tên tập đi vào trong montage, không intro logo riêng. Nhãn bảo tàng/hậu chiến rõ.
- **Tín hiệu âm thanh (Audio Cue):** Mở bằng một pickup nhạc khám phá và hai điểm nhấn hình, không tiếng nổ. VO vào gần như ngay; nhạc đưa liền sang B02.
- **Lời dẫn (Narration):**
  > A rifle from the Second World War era. `[F-05, F-15]` A bomber built for the nuclear age. `[F-05, F-15]` Both belong in the story of Vietnam. `[F-05, F-15]` And between them is an arsenal that is far more varied than its most famous images suggest. `[I-01]` Here is how that collection came together.

---

### Phân đoạn 1 (`SEQ-01`): The Infantry Arsenal (`0:22 - 2:25`)

#### Beat `B02` (`0:22 - 0:55` · `33s`: `non_vo=0s`, `VO avail=33s`) — Two rifles, two generations
- **Tín hiệu hình ảnh (Visual Cue):** VA-26 nguyên khung tủ kính làm không gian thật; VA-25 nguyên hiện vật và VA-01 mở thời kỳ thử nghiệm. Không đồng nhất hiện vật M16A1 trong tủ với AR-15 thử nghiệm; ghi tên/niên đại riêng. Cho ảnh dẫn sang hồ sơ thử nghiệm, không thanh thông số.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nhịp sáng vừa. Giảm nhạc nhẹ khi vào con người và hồ sơ; không tiếng kim loại mặc định.
- **Lời dẫn (Narration):**
  > These two rifles share a museum display, but they look as if they come from different decades. `[F-01, F-03]` The M-fourteen has the familiar look of a wooden-stock military rifle. `[F-03]` The black rifle beside it belongs to a newer generation. `[F-01, F-03]` In nineteen sixty-two, American researchers tested the early A-R-fifteen in Vietnam. `[F-01]` South Vietnamese soldiers were part of that early story, not simply recipients of equipment chosen elsewhere. `[F-01]`

#### Beat `B03` (`0:55 - 1:30` · `35s`: `non_vo=0s`, `VO avail=35s`) — When the new rifle met reality
- **Tín hiệu hình ảnh (Visual Cue):** VA-02/03 với dateline đúng; chuyển qua trích dẫn ngắn báo cáo nếu xác minh nguyên văn và phạm vi. Con số chỉ hiện nếu dossier xác nhận đúng mẫu; không zoom cấu kiện, không bảng giải pháp kỹ thuật. Kết bằng hai hiện vật cùng tồn tại.
- **Tín hiệu âm thanh (Audio Cue):** Rút percussion, nhường câu kể về phản hồi của người lính. Một nhịp yên trên tài liệu, rồi motif quay lại nhẹ nhàng.
- **Lời dẫn (Narration):**
  > A modern appearance, however, is no guarantee of a smooth introduction. `[I-01]` By nineteen sixty-seven, problems with the M-sixteen had reached a congressional inquiry. `[F-04]` Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. `[F-04]` That is one group of soldiers, not a statistic for the entire war. `[F-04]` The rifle was subsequently revised, while the older M-fourteen remained in service in a different role. `[F-03, F-04]` New equipment did not simply erase the old. `[I-01]`

#### Beat `B04` (`1:30 - 1:56` · `26s`: `non_vo=0.5s`, `VO avail=25.5s`) — The less familiar rifle
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh VA-04 lên trước, giữ bối cảnh/nhãn địa điểm đã kiểm, rồi VA-28 trưng bày nguyên hiện vật. Tên SKS chỉ reveal khi narrator gọi tên. Không gợi ý người xem đoán cấu kiện.
- **Tín hiệu âm thanh (Audio Cue):** Match cut từ hình cũ sang ảnh VA-04, nhạc đổi màu nhẹ, không reset cả bài.
- **Lời dẫn (Narration):**
  > Now turn to this archival photograph from the other side of the war. `[F-06]` The rifle is not the Kalashnikov you might expect. `[F-06]` It is an S-K-S, a Soviet-designed carbine also produced in China. `[F-06]` Its appearance in wartime photographs is a reminder that the Vietnamese arsenal had more than one familiar silhouette. `[F-06, I-01]`

#### Beat `B05` (`1:56 - 2:25` · `29s`: `non_vo=0s`, `VO avail=29s`) — A collection, not a replacement chart
- **Tín hiệu hình ảnh (Visual Cue):** VA-27/28 và ảnh VA-05 đã kiểm provenance. Gallery strip mở rộng để thấy nhiều hiện vật cùng chương, ghi thời kỳ có chứng cứ; không thanh so sánh cỡ đạn, trọng lượng, sức mạnh. Không hàm ý ảnh bảo tàng là cùng một đơn vị.
- **Tín hiệu âm thanh (Audio Cue):** Motif hoàn thành một câu nhạc ngắn, chuyển ngay sang hình dáng hiện vật khác ở B06.
- **Lời dẫn (Narration):**
  > The A-K-forty-seven and its Chinese relatives are among the better-known images of the war. `[F-06]` But the S-K-S belongs in the collection too. `[F-06]` The records we have do not establish exactly how common each was in every year. `[G-1]` So the useful picture is not a neat before-and-after chart, but several families of equipment existing alongside one another. `[F-06, I-01]`

---

### Phân đoạn 2 (`SEQ-02`): Beyond the Rifle (`2:25 - 4:08`)

#### Beat `B06` (`2:25 - 2:52` · `27s`: `non_vo=0s`, `VO avail=27s`) — An unexpected silhouette
- **Tín hiệu hình ảnh (Visual Cue):** Hero VA-29 nguyên vẹn, bóng đổ mềm trong layout Battlefield Bronze; reveal tên sau câu đầu, rồi VA-11 ảnh người lính ở bối cảnh thật. Không cận bản lề, không trình diễn.
- **Tín hiệu âm thanh (Audio Cue):** Một điểm nhạc dí dỏm rất nhẹ ở reveal tên; ambience ảnh thật chỉ là designed sound, không giả băng ghi âm.
- **Lời dẫn (Narration):**
  > At first glance, this one looks remarkably like something from a hunting display. `[F-07]` It is actually the M-seventy-nine, an American grenade launcher. `[F-07]` It was introduced around the beginning of the nineteen sixties and became a familiar piece of Vietnam-era equipment. `[F-07]` A good reminder that the shape of an object does not always tell you its history. `[I-01]`

#### Beat `B07` (`2:52 - 3:18` · `26s`: `non_vo=0s`, `VO avail=26s`) — More than the individual rifle
- **Tín hiệu hình ảnh (Visual Cue):** VA-38/09 và VA-36/10: chuyển bằng cửa sổ ảnh tư liệu và nhãn lực lượng/thời kỳ, không sơ đồ lắp đặt, không chia bảng hiệu năng. VA-37 chỉ dùng khi đủ điều kiện manifest. Giữ tỷ lệ minh họa trung thực.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc có nhịp tiến vừa phải, dùng edit theo phrase nhạc thay vì stinger mỗi tên.
- **Lời dẫn (Narration):**
  > The collection gets broader when we move beyond individual rifles. American photographs repeatedly show the M-sixty machine gun in different military settings. `[F-08]` The Soviet-designed R-P-D appears in records of the opposing forces. `[F-08]` They belong to the same broad category, but each has its own history of production and adoption. `[F-08]`

#### Beat `B08` (`3:18 - 3:44` · `26s`: `non_vo=0.8s`, `VO avail=25.2s`) — The photograph that breaks the neat categories
- **Tín hiệu hình ảnh (Visual Cue):** VA-15 toàn ảnh trước, caption captured equipment và ngày; sau đó một vài cửa sổ crop nguyên hình ngoài nếu hồ sơ xác nhận. Không khẳng định cùng một đơn vị sử dụng mọi vật trong ảnh. Dùng chính bố cục lộn xộn để phá nhịp gallery đẹp.
- **Tín hiệu âm thanh (Audio Cue):** Bỏ nhịp lật trang. Cho khoảng nhạc thưa và texture phòng triển lãm, hình ảnh đứng độc lập một nhịp.
- **Lời dẫn (Narration):**
  > This photograph from nineteen sixty-six makes the collection much less tidy. `[I-01]` It shows captured equipment from different origins and generations gathered in one place. `[I-01]` An arsenal on paper can be sorted into clean columns. A photograph like this is a useful reminder of how complicated the historical record can be. `[I-01]`

#### Beat `B09` (`3:44 - 4:08` · `24s`: `non_vo=0s`, `VO avail=24s`) — The objects that outlast the battlefield
- **Tín hiệu hình ảnh (Visual Cue):** VA-30 chỉ toàn hiện vật khi phù hợp; không zoom chữ chỉ dẫn. VA-13 chỉ nếu crop không lộ chi tiết thao tác, không thương tích; nếu không, dùng tài liệu hoặc ảnh bối cảnh đã kiểm. Không biểu đồ tỷ lệ khi mẫu số chưa rõ. Kết yên, không tạo cảnh bẫy.
- **Tín hiệu âm thanh (Audio Cue):** Rút beat nhạc vui; room tone hoặc nhạc thưa. Không âm nổ. Chuyển sang B10 bằng một câu nhạc mới, không đùa ngay sau hậu quả.
- **Lời dẫn (Narration):**
  > Not everything in this arsenal belongs in a rifle display. `[F-11]` Mines and other explosive hazards formed another part of the war. `[F-11]` Military records describe the damage they caused to vehicles and the people caught around them. `[F-11]` Here, the human consequences matter more than the appearance of the objects.

---

### Phân đoạn 3 (`SEQ-03`): Weapons of Necessity (`4:08 - 5:27`)

#### Beat `B10` (`4:08 - 4:30` · `22s`: `non_vo=1s`, `VO avail=21s`) — An object with a long family history
- **Tín hiệu hình ảnh (Visual Cue):** VA-08 và VA-07 (contain) hoặc VA-44 nếu đạt kiểm nhận diện. Không zoom bộ phận hoặc biến hình cơ khí. Tên K-50M hiện sau khi đã nhìn thấy hai hiện vật nguyên vẹn; tách vùng ảnh và nhãn T8 nếu có. Chương này đổi sang micro-story thay vì tiếp tục thẻ.
- **Tín hiệu âm thanh (Audio Cue):** Motif mới thưa, có khoảng quan sát ngắn; không dùng stinger giật gân.
- **Lời dẫn (Narration):**
  > There is one smaller object in the collection that deserves a closer look. The first silhouette belongs to a Soviet design from the Second World War. `[F-05]` The second is a Vietnamese weapon known as the K-fifty-M. `[F-05]` Its story begins well outside Vietnam. `[F-05]`

#### Beat `B11` (`4:30 - 5:05` · `35s`: `non_vo=0s`, `VO avail=35s`) — A journey across borders
- **Tín hiệu hình ảnh (Visual Cue):** Timeline xuất xứ 1941/1950/1962 chỉ khi dossier xác nhận đúng ý nghĩa từng mốc. VA-08, VA-07 và ảnh tài liệu VA-41 ở mức không có chú giải thao tác (mask nếu cần). Đồ họa tên quốc gia/niên đại, không sơ đồ lắp ghép, không tuyến vận chuyển thực tế. Mỗi nguồn gốc xuất hiện theo lời kể.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc micro-story có một câu nhạc đi qua các mốc, điểm nhấn dí dỏm nhẹ ở câu family tree, không tiếng công cụ gia công.
- **Lời dẫn (Narration):**
  > The story starts with the Soviet P-P-Sh-forty-one. `[F-05]` China later produced a related model known as the Type Fifty. `[F-05]` That design reached Vietnam, where the Z-One workshop became part of the story in nineteen sixty-two. `[F-05]` The historical records also describe an influence from a French design. `[F-05]` Soviet, Chinese, French and Vietnamese history, all connected through one object. `[F-05, I-01]` Quite a family tree for something that fits inside a museum case.

#### Beat `B12` (`5:05 - 5:27` · `22s`: `non_vo=0s`, `VO avail=22s`) — What the records can tell us
- **Tín hiệu hình ảnh (Visual Cue):** VA-41 chỉ trang/tựa/tên được kiểm, tránh mọi chú giải kỹ thuật; VA-07 hoặc VA-44 nguyên vẹn giữ điểm rơi. Không hiện tài liệu hậu chiến như ảnh thời chiến. Sau nhịp kết, cắt hẳn từ không gian tủ kính sang khung rộng ảnh thiết giáp B13.
- **Tín hiệu âm thanh (Audio Cue):** Kết câu nhạc micro-story bằng khoảng lặng ngắn; J-cut texture không gian rộng cho B13, không âm chiến đấu giả.
- **Lời dẫn (Narration):**
  > A postwar American intelligence guide also documents the K-fifty-M. `[F-05]` We can trace its historical connections, even if the available records leave workshop production totals uncertain. `[F-05, G-3]` That is what makes the surviving example interesting: a small piece of a much larger international history. `[I-01]`

---

### Phân đoạn 4 (`SEQ-04`): Armor & Anti-Armor (`5:27 - 6:53`)

#### Beat `B13` (`5:27 - 6:00` · `33s`: `non_vo=0s`, `VO avail=33s`) — The scale changes
- **Tín hiệu hình ảnh (Visual Cue):** VA-16/17 ảnh thật rộng, VA-18 ảnh bảo tàng ghi rõ hậu chiến; dùng người, đường và kiến trúc trong ảnh cho cảm nhận quy mô. Không callout cải tiến hoặc giả cùng địa điểm. Tên từng nhóm hiện trên ảnh, không tạo bảng đối đầu.
- **Tín hiệu âm thanh (Audio Cue):** Mở phối khí low strings nhẹ; đổi không gian âm thanh bằng phrase dài hơn, không nhạc chiến thắng.
- **Lời dẫn (Narration):**
  > Step away from the display cases and the scale of the collection changes completely. American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. `[F-12]` Armored carriers also became familiar in photographs of American and South Vietnamese forces. `[F-12]` The history of the M-one-thirteen includes South Vietnamese experience as well as American developments. `[F-12]` North Vietnamese tanks became part of the picture as the war expanded. `[F-12]`

#### Beat `B14` (`6:00 - 6:30` · `30s`: `non_vo=0.5s`, `VO avail=29.5s`) — A wall in Hanoi
- **Tín hiệu hình ảnh (Visual Cue):** VA-32 giữ nguyên bức tường, label provenance; chuyển VA-14 chỉ sau khi xác nhận danh tính và chú thích. Không callout bộ phận hoặc trình diễn sử dụng. Nếu không xác minh ảnh nhân danh, giữ museum wall và bỏ câu tương ứng trước TTS.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hạ nhẹ trên ảnh con người, không dùng hit để nhấn khí tài. Dùng nhịp thở ngắn trước B15.
- **Lời dẫn (Narration):**
  > There is a small piece of this larger history on a museum wall in Hanoi. `[F-09]` Two anti-tank weapons are displayed together: the B-forty and the B-forty-one. `[F-09]` A wartime photograph connects the latter with soldier Le Van Ninh in nineteen seventy-two. `[F-09]` That connection takes us from an anonymous museum object back to a person in the historical record. `[F-09, I-01]`

#### Beat `B15` (`6:30 - 6:53` · `23s`: `non_vo=0s`, `VO avail=23s`) — Another part of the same history
- **Tín hiệu hình ảnh (Visual Cue):** VA-31 chỉ cỡ tổng quan hoặc VA-12 có provenance; không zoom tem hướng dẫn. Một montage ngắn nối hiện vật với ảnh phương tiện từ B13, rồi cắt sang toàn ảnh pháo binh. Không bản đồ đối đầu.
- **Tín hiệu âm thanh (Audio Cue):** Một bridge nhạc ngắn, không chapter bumper. Nhường chỗ cho không gian công nghiệp.
- **Lời dẫn (Narration):**
  > American and South Vietnamese records also feature the M-seventy-two, another anti-tank weapon. `[F-10]` The examples belong to different forces, yet all are part of the history of armored warfare in Vietnam. `[F-09, F-10]` The next part of the collection takes us from vehicles to the much larger infrastructure behind an army.

---

### Phân đoạn 5 (`SEQ-05`): The Heavy Arsenal (`6:53 - 8:33`)

#### Beat `B16` (`6:53 - 7:23` · `30s`: `non_vo=0s`, `VO avail=30s`) — An industrial history
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh 105mm mới chỉ dùng sau kiểm manifest/nhận diện; nếu chưa có, gộp B16 vào B17 và bỏ claim không có hình hoặc dùng typography tài liệu. Không VA-22/34, không sơ đồ xoay hoặc thông số. Khung rộng tư liệu hậu cần nếu nguồn cho phép, không mô phỏng vận hành.
- **Tín hiệu âm thanh (Audio Cue):** Texture nhạc rộng, ít nhịp hơn. Không thêm âm cơ khí mô phỏng thao tác. Chuyển thẳng sang VA-23.
- **Lời dẫn (Narration):**
  > Artillery has a history that stretches far beyond the gun itself. American forces brought older howitzer designs into Vietnam, including equipment with roots in the Second World War. `[F-13]` A newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. `[F-13]` The photographs and records tell a story of transport, manufacturing and the work required to sustain a modern army. `[F-13]`

#### Beat `B17` (`7:23 - 8:02` · `39s`: `non_vo=1.5s`, `VO avail=37.5s`) — The people behind the machine
- **Tín hiệu hình ảnh (Visual Cue):** VA-23 nguyên khung ở mức bối cảnh lao động, không zoom quá trình bảo trì, không tái dựng thao tác. Đặt tên và dateline giản dị. Nếu dùng VA-46 chỉ minh họa ngoài nguyên vẹn, nhãn Technical reconstruction suốt cảnh, nguồn thật riêng. Đây là điểm yên thị giác, không biến thành thẻ số liệu.
- **Tín hiệu âm thanh (Audio Cue):** 1.5s quan sát trước lời. Nhạc thưa, ambience trung tính; không hiệu ứng cầu nâng hoặc giả âm hiện trường.
- **Lời dẫn (Narration):**
  > This photograph from Bien Hoa in nineteen sixty-nine is worth a moment. `[F-13]` The men beside the enormous artillery equipment give us a sense of its physical scale. `[F-13]` The object belongs to the history of the M-one-oh-seven self-propelled gun. `[F-13]` But the image is also a record of work: the people and facilities needed to keep that equipment in service. `[F-13, I-01]` A museum label can give us a name. This photograph gives us a human perspective.

#### Beat `B18` (`8:02 - 8:33` · `31s`: `non_vo=0s`, `VO avail=31s`) — The other heavy arsenal
- **Tín hiệu hình ảnh (Visual Cue):** VA-24 toàn hiện vật bảo tàng, nhãn nguồn; timeline hai giai đoạn nếu được F14 xác nhận. Không tuyến tác chiến, tầm bắn hoặc số đạn. Bắt cầu bằng thay đổi khung hình: từ mặt đất trong ảnh sang nền trời ảnh hàng không.
- **Tín hiệu âm thanh (Audio Cue):** Motif nâng dần, không tạo nhạc cao trào bạo lực. Một L-cut nhạc đưa vào B19.
- **Lời dẫn (Narration):**
  > North Vietnam had its own heavy artillery, including the Soviet-designed M-forty-six. `[F-14]` The museum example in Hanoi is another reminder of the international origins of the collection. `[F-14]` Vietnamese records place this type of artillery in the fighting of the late sixties and in the final phase of the war. `[F-14]` By then, the gallery has taken us from individual equipment to machines on an industrial scale. `[I-01]`

---

### Phân đoạn 6 (`SEQ-06`): War in the Sky (`8:33 - 10:02`)

#### Beat `B19` (`8:33 - 9:01` · `28s`: `non_vo=0s`, `VO avail=28s`) — A familiar soundless image
- **Tín hiệu hình ảnh (Visual Cue):** VA-39 bảo tàng và VA-19 ảnh bàn giao đúng thời kỳ. Không dùng hình Huey để minh họa H-21/Cobra như thể cùng loại; nếu thiếu ảnh đúng, dùng nhãn timeline hoặc bỏ tên cụ thể. Đổi sang hình full-bleed với đường chân trời thật, không animation cánh quạt giả.
- **Tín hiệu âm thanh (Audio Cue):** Mở dải âm và nhạc sáng rộng, không mô phỏng chuyến bay hay tiếng cánh quạt. Nhịp cắt thoáng hơn.
- **Lời dẫn (Narration):**
  > And then there is the helicopter, one of the most familiar images of the Vietnam War. `[F-15]` American helicopter transports were already arriving in Saigon in nineteen sixty-one. `[F-15]` The Huey later became a familiar sight, and the Cobra joined the aircraft collection in nineteen sixty-seven. `[F-15]` Even this one category contains several generations and quite different types of aircraft. `[F-15, I-01]`

#### Beat `B20` (`9:01 - 9:37` · `36s`: `non_vo=0s`, `VO avail=36s`) — An aircraft from a different age
- **Tín hiệu hình ảnh (Visual Cue):** VA-40 toàn hình bảo tàng với nguồn, VA-20 tư liệu thời chiến, VA-21 hiện vật bảo tàng Hà Nội. Không suy từ màu sơn ra loại cải tiến, không số lượng bom hay sơ đồ đối đầu. Các lớp ảnh rõ niên đại, mở quy mô thị giác thay vì trình diễn hỏa lực.
- **Tín hiệu âm thanh (Audio Cue):** Cho motif mở rộng về phối khí, giữ giọng tự nhiên. Không âm ném bom hoặc tên lửa; tránh nhạc hùng tráng.
- **Lời dẫn (Narration):**
  > The enormous aircraft at Duxford belongs to a very different kind of military history. `[F-15]` The B-fifty-two was originally built for nuclear deterrence. `[F-15]` In nineteen sixty-five, it began a new chapter in conventional bombing over Southeast Asia. `[F-15]` North Vietnam, meanwhile, introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. `[F-15]` The museum collection now includes machines that reflect the wider Cold War as well as Vietnam itself. `[I-01]`

#### Beat `B21` (`9:37 - 10:02` · `25s`: `non_vo=0s`, `VO avail=25s`) — The sky becomes part of the collection
- **Tín hiệu hình ảnh (Visual Cue):** VA-19/20 và VA-21 nếu đúng phạm vi lịch sử, không bảng 3 cột số liệu. H-01 không giải thích bằng giả thuyết đã thành fact; đưa đối chiếu có nguồn và định nghĩa vào Research Notes nếu có thể. Nếu câu về records làm đứt mạch ở bàn đọc, bỏ câu thứ hai và đồng bộ 05b. Trở về layout toàn bộ bộ sưu tập.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc dịu từ không gian rộng về motif mở đầu, không cao trào thống kê, không hold riêng cho số liệu.
- **Lời dẫn (Narration):**
  > By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. `[F-15]` The records of that period differ, and the details deserve a closer look than a single comparison can give them. `[H-01]` For this collection, the important thing is the historical context in which these very different machines appeared.

---

### Phân đoạn 7 (`SEQ-07`): Collection Payoff, Sources & End Screen (`10:02 - 10:54`)

#### Beat `B22` (`10:02 - 10:29` · `27s`: `non_vo=0s`, `VO avail=27s`) — The collection comes together
- **Tín hiệu hình ảnh (Visual Cue):** Callback đúng bố cục opening, nhưng lần này các nhóm và niên đại thật đã có ý nghĩa. Từng nhóm hiện ở vị trí rõ, không loot, không xếp hạng. Chốt bằng một ảnh tư liệu đã xuất hiện (VA-15 hoặc ảnh có provenance mạnh), để người xem thấy lại điều đã khám phá. Sau đó mới chuyển nguồn/end.
- **Tín hiệu âm thanh (Audio Cue):** Motif opening trở lại với phối khí trọn hơn, một khoảng nhìn sau câu cuối. Không lời kết lên gân, không cắt nhạc khi chuyển B23.
- **Lời dẫn (Narration):**
  > A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. `[F-05, F-15]` They all belong in the same history. `[I-01]` The Vietnam War never had just one generation of military equipment. `[I-01]` And once you notice that, those familiar old photographs start to look a little different.

#### Beat `B23` (`10:29 - 10:54` · `25s`: `VO=N/A`) — Selected Sources & End Screen
- **Tín hiệu hình ảnh (Visual Cue):** 10s thẻ nguồn công khai gọn, chia cấp hoặc 2 trạng thái nếu cần đọc; chỉ nguồn thực sự dùng, có định danh và Episode Research Notes. Sau đó 15s End Screen native, giữ vùng sạch cho Subscribe/video đã công khai; không nhồi nguồn và CTA cùng khung.
- **Tín hiệu âm thanh (Audio Cue):** motif kết tiếp tục từ B22, resolve tự nhiên; không fade đột ngột.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** giữ CTA chữ theo CH-9/03_STYLE_GUIDE, ghi công đầy đủ trong mô tả/Research Notes; không hứa tập chưa công khai.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01..24`)

| Mã | Vị trí | Điều cần nghiệm thu | Trạng thái |
| :--- | :--- | :--- | :--- |
| AA-02/03 | Toàn tập | Tên nhóm trước mã hiệu nếu cần, địa danh chỉ dùng khi giúp hiểu; kiểm đúng vùng và tên. | Đã tinh giản, cần bàn đọc |
| AA-07 | B01/04/10/14/17/20/22 | Hình phải thực sự cho thấy điều lời dẫn chỉ ra; caption và thời kỳ không sai. | Chờ preview |
| AA-08/18 | B03/09/17/18 | Giữ phạm vi mẫu 21/30, loại thông số và tỷ lệ không cần thiết, kiểm claim lịch sử với dossier. | Chờ Layer 2 cross-check |
| AA-11 | B04/05/21 | Không giả niềm tin khán giả, không coi hồ sơ chưa đủ là chứng minh mức độ phổ biến. H-01 không dùng làm kết luận. | Đã điều chỉnh biên tập |
| AA-22/23 | B01..22 | Lời sạch và danh mục câu 05b khớp; timing chỉ là dự kiến. | Khớp text; audio pending |
| AA-24 | B23 | 10s nguồn + 15s End Screen dự kiến, kiểm mobile và native zone. | Chờ dựng |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [ ] `[QG5-CRIT-1]` — Pass log mới có ghi rõ trạng thái.
- [ ] `[QG5-CRIT-2]` — Timing kế hoạch khớp 05b; chờ take thật, reverse-sync 04.
- [ ] `[QG5-CRIT-3]` — Tag F/I/H/U/G kế thừa, cần đối chiếu từng claim và cắt nếu không đủ.
- [ ] `[QG5-CRIT-4]` — Không hư cấu tâm lý; giữ lịch sử phi thao tác.
- [ ] `[QG5-CRIT-5]` — Từ điển phát âm cập nhật; chờ nghe.
- [ ] `[QG5-CRIT-6]` — Hook nhanh, title promise rõ; chờ test opening.
- [ ] `[QG5-CRIT-7]` — Text sync kiểm bằng script tạo file; chưa chạy script repo.
- [ ] `[QG5-CRIT-8]` — Nguồn/CTA dự kiến; kiểm quyền và khả năng đọc.
- [ ] `[QG5-CRIT-9]` — Oral syntax: đã viết theo spoken English; chờ check_narration.py và bàn đọc.
- [ ] `[QG5-CRIT-10]` — AA audit: cần xác nhận toàn bộ checklist repo, không dùng số liệu audit v1.0 cho v1.1.

**QG-5: DRAFT / REVALIDATE.** Đây là bản sửa đạo diễn, không phải kết quả nghiệm thu repo. Không tự duyệt HG-2 hoặc mở sản xuất. Bàn đọc có nhạc tạm và xem hình mẫu ở tốc độ 1x trước khi khóa script.
