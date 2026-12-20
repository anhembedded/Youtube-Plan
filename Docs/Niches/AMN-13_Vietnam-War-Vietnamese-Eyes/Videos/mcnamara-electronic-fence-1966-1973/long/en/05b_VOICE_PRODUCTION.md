# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9 · Fast-Track)

- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20`
- **Trạng thái:** 🟡 Draft v1.2 — bổ sung `Audience Knowledge Gap` (ví dụ A/B/C, đường mòn, đài bán dẫn, rào vật lý vs. điện tử, phạm vi dự toán `$1B`); **`3226` từ cách trắng / `272` clip `T01..T272`**; `~22:11.2` thoại thuần `@145.4 WPM` (chưa đo take).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`v1.2` — đồng bộ `1:1` cùng `05b v1.2` ngày `2026-12-20`).

---

## 0. Hợp đồng Giải trí & Giọng kể — v1.1
- Entertainment first: mở bằng nghịch lý để khách tò mò, rồi khám phá con người và cách diễn giải dữ liệu. Hài nhẹ nhằm vào giấy tờ, tên gọi, thiết kế lạ, sự tự tin quá mức vào biểu đồ; không giễu người bị thương, chiến đấu, mìn, bom hoặc người lao động. Không dựng kiểu documentary hùng tráng.
- Điểm nhìn Việt Nam là lựa chọn biên tập, không phải thân phận hư cấu của narrator Chuck Miller. Giữ hai phía có nhân tính, nguồn ghi nhận có khác biệt; không biến câu chuyện thành tuyên bố toàn bộ hệ thống thất bại vì một vật nhỏ.
- Không lặp tag theo khuôn: [conversational] là baseline, [curious]/[observant] để mở khám phá, [dryly]/[lightly amused] cho punchline an toàn, [sober]/[measured] cho nội dung nghiêm túc. [chuckles] chỉ hai điểm thử nghiệm T49/T82, không phải phải cười. Nếu giọng không tự nhiên, thử [dryly] hoặc no tag, giữ nguyên chữ và nghe liên câu.
- Gen từng câu riêng vẫn cần diễn tiến xuyên câu: nghe cụm 3–6 câu liên tục, chỉnh nhịp và intensity bằng take, không reset trọng âm ở mọi điểm cắt. Không ép tiếng cười/nhạc/stinger.
- Ranh giới thoại: T85/T86 và T195/T196 trước đây bị tách tại U.S.; nay là hai câu trọn ý ở mỗi cặp, giữ ID/tên tệp. Cụm fragment cố ý là nhịp nói, không phải lỗi cắt.
- Voice-only pass không xác minh lịch sử. Các đoạn diễn giải chi tiết cách vận hành/đánh lừa hệ thống và tái hiện tấn công đã chuyển sang mức khái quát lịch sử; bỏ lời khẳng định tuyệt đối, số liệu ngân sách không rõ phạm vi, và câu đùa gắn với hậu quả bom đạn. Title gốc giữ làm tên dự án; phương án thận trọng để Owner duyệt nếu nguồn không chứng minh quan hệ nhân quả toàn hệ thống: “The Billion-Dollar Electronic Fence and the Limits of Its Sensors”. Kiểm title, claim ledger/nguồn, lời dẫn 05 và 06b/timeline trước khóa. Không được đánh dấu AA-22/QG-5 PASS chỉ vì hai bảng trong 05b khớp nhau.

---

## 1. Phương án & Cấu hình Giọng đọc (Tham chiếu `EP-06`)

- [x] Giọng đọc AI (cấu hình kế thừa `EP-06`: **ElevenLabs `Chuck Miller · Eleven v4`** — *chỉ tạo audio sau khi Owner duyệt `05_SCRIPT.md` và chi phí credits*).
- [ ] Giọng đọc người thật / Owner tự thu (theo `D-127`).

| Thông số | Giá trị cấu hình đề xuất | Ghi chú |
| :--- | :--- | :--- |
| **Voice Name / ID** | `Chuck Miller` (`HIGUfNOdjuWQwwapnTRW`, mốc `EP-06`: `~145.4 WPM`) | Trầm ấm, tinh mắt, tự nhiên như người bạn kể chuyện lịch sử. |
| **Engine / Model** | **`Eleven v4`** (`English`, `1` câu = `1` file theo `D-212`) | Không dùng `<break>` SSML; allowlist tags giống `EP-06`. |
| **Speed (`WPM`)** | `0.95 – 1.0` (`~145–148 WPM` `basis=effective`) | Đọc rõ địa danh Việt Nam và mã kỹ thuật (`ADSID`, `EC-121`, `IBM 360/65`). |
| **Stability / Similarity / Style** | `Stability 0.55–0.65` · `Similarity 0.75–0.80` · `Style 0.10–0.20` · `Speaker Boost On` | Cấu hình kế thừa, không đổi; xác nhận model thực và trường hỗ trợ trong ElevenLabs trước batch. |
| **Mastering đích** | `-14.0 LUFS (±1.0)` · `True Peak <= -1.0 dBTP` | Chuẩn `03_STYLE_GUIDE.md` §3.2. |

### 1b. AI Voice & Audio Direction Brief
> **Voice & Sonic Identity — Observation-led Discovery × Natural Amused Storyteller (D-218):**
> Talk to one curious friend, not to a classroom. Let observations carry the discovery. Keep the ordinary American English contractions, vary cadence across connected sentences, and allow a small smile at a low-stakes bureaucratic absurdity. The technology is interesting because people interpreted it differently. Never sound amused by violence, suffering, dangerous deception or the consequences of bombing. Move into sober, unhurried speech before those topics; come back to warmer discovery only after the subject changes. No fake personal memories or first-person nationality claims by the AI voice.

- **Sound-first:** 4 lớp Voice / Music / SFX có động cơ / Ambience-room tone; mỗi lớp có quyền im lặng, không ép chạy đồng thời. Giữ chuẩn v-m 12–26 dB (D-138) như quy tắc tham chiếu nội bộ, nghe 1x. SFX thiết kế không giả âm tư liệu chiến tranh. Phần cue đã đổi tại §4 cần đồng bộ lại 06b_AUDIO_DESIGN.md; chưa xác minh kho, quyền asset hoặc mix.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS (`05` / `05b`) | Gợi ý đọc & `/IPA/` | Lưu ý |
| :--- | :--- | :--- | :--- |
| `McNamara` | `McNamara` | `MAK-nuh-mar-uh` (`/ˈmæknəˌmærə/`) | Gợi ý nội bộ; nghe lại với tên riêng trước batch. |
| `Igloo White` / `Dye Marker` | `Igloo White` / `Dye Marker` | `IG-loo WYT` / `DY MAR-ker` | Tự nhiên, rõ phụ âm. |
| `ADSID` | `A-D-S-I-D` | `ay dee es eye dee` | Đọc từng chữ cái rõ gọn (`B06`). |
| `EC-121` / `Batcat` | `E-C-one-twenty-one` / `Batcat` | `ee see WUN TWEN-tee WUN` / `BAT-kat` | Tránh nuốt âm `t`. |
| `Nakhon Phanom` | `Nakhon Phanom` | `nah-KAWN pah-NAWM` | Căn cứ không quân Thái Lan (`B07`). |
| `IBM 360/65` | `I-B-M three-sixty, model sixty-five` | `eye bee em three SIKS-tee, model SIKS-tee FIVE` | Tách rõ `360` và `65` (`B07`). |
| `Khe Sanh` | `Khe Sanh` | `KAY SAHN` | Không đọc thành `kee san` (`B09`). |
| `Truong Son` | `Truong Son` | `TROO-awng SUHN` | Nhẹ nhàng, dễ nghe với khán giả EN (`B10`). |
| `Nguyen Ba Tong` | `Nguyen Ba Tong` | `NWIN bah TAWNG` | Chắc giọng, nhất quán `B12` & `B19`. |
| `U Bo` | `U Bo` | `OO BAW` | Tên trọng điểm `4/1970` (`B12, B20`). |
| `Dong Si Nguyen` | `Dong Si Nguyen` | `DAWNG SEE NWIN` | Trung tướng Tư lệnh Trường Sơn (`B17`). |
| `Melvin Laird` / `Westmoreland` | `Melvin Laird` / `Westmoreland` | `MEL-vin LAIRD` / `WEST-mor-lund` | Tự nhiên chuẩn Mỹ (`B09`). |

---

## 3. Quy ước Điểm dừng & Allowlist Tag (`D-212`)

- **Allowlist `strip_voice_tags.py` (`Eleven v4` · `03_STYLE_GUIDE.md` §4.1):** `--allow="chuckles,conversational,curious,dryly,engaging,intrigued,lightly amused,measured,observant,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly"` (tuyệt đối cấm `[firmly]`, `[quietly]`, `[whisper]`, `[serious]` và mọi `BANNED_TAGS`).
- **Khoảng lặng tách ngoài file TTS (timeline):** mở cold open tối đa 0.5s; trước T09 0.5s; cuối B02 1.0s; sau T48 0.8s; trước T62 1.5s; sau T82 1.0s; đầu B09 1.5s; chuyển B10 1.5s nếu cần; đầu B11 2.0s; trước T140 và T159 mỗi 1.0s nếu cần; trước T183 1.2s; sau T217 1.0s; cuối B18 1.5s; trước T251 2.0s; cuối B20 3.0s. Chỉ giữ khi có ý đồ nghe/hình; không chồng pause nội sinh của take. Tất cả ngoài runtime VO thuần.

---

## 3b. Danh mục Một tệp mỗi câu/nhịp chủ ý (`D-212` — Chữ sạch `0` tag)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | What could a transistor radio possibly have to do with a billion-dollar military project? | `T01_narrator_b01_01.mp3` |
| `T02` | `B01` | Narrator | Back then, a transistor radio was just an ordinary little box for news and music. | `T02_narrator_b01_02.mp3` |
| `T03` | `B01` | Narrator | In nineteen seventy, along the Ho Chi Minh Trail, American aircraft struck an area after electronic sensors reported activity. | `T03_narrator_b01_03.mp3` |
| `T04` | `B01` | Narrator | Not a single highway — a sprawling network of jungle roads and footpaths moving supplies from North to South. | `T04_narrator_b01_04.mp3` |
| `T05` | `B01` | Narrator | The system had picked up a signal. | `T05_narrator_b01_05.mp3` |
| `T06` | `B01` | Narrator | On the screen, that signal looked convincing. | `T06_narrator_b01_06.mp3` |
| `T07` | `B01` | Narrator | But the account describes no trucks being hit. | `T07_narrator_b01_07.mp3` |
| `T08` | `B01` | Narrator | Not every convincing signal tells you what's actually out there. | `T08_narrator_b01_08.mp3` |
| `T09` | `B01` | Narrator | America had built an extraordinary machine to make sense of a forest it couldn't easily see. | `T09_narrator_b01_09.mp3` |
| `T10` | `B01` | Narrator | So what was making the machine so sure of itself? | `T10_narrator_b01_10.mp3` |
| `T11` | `B01` | Narrator | According to Vietnamese accounts, a small engineering crew and a transistor radio were part of the answer. | `T11_narrator_b01_11.mp3` |
| `T12` | `B02` | Narrator | That machine was the grand gamble of Defense Secretary Robert McNamara. | `T12_narrator_b02_01.mp3` |
| `T13` | `B02` | Narrator | He backed an enormously expensive electronic barrier project built around thousands of sensors. | `T13_narrator_b02_02.mp3` |
| `T14` | `B02` | Narrator | It was designed to detect signs of movement and human activity. | `T14_narrator_b02_03.mp3` |
| `T15` | `B02` | Narrator | On paper, even the jungle at night would become easier to read. | `T15_narrator_b02_04.mp3` |
| `T16` | `B02` | Narrator | The Air Force's reported tally of trucks destroyed or damaged rose dramatically from season to season. | `T16_narrator_b02_05.mp3` |
| `T17` | `B02` | Narrator | Yet season after season, the trucks kept rolling. | `T17_narrator_b02_06.mp3` |
| `T18` | `B02` | Narrator | And in nineteen seventy-three, the computers in Thailand were unplugged and shipped home. | `T18_narrator_b02_07.mp3` |
| `T19` | `B02` | Narrator | So how could a little radio become a problem for such an expensive machine? | `T19_narrator_b02_08.mp3` |
| `T20` | `B02` | Narrator | And why did road engineers later describe the strange irony of bombing and road construction? | `T20_narrator_b02_09.mp3` |
| `T21` | `B02` | Narrator | Let's look at this from Vietnam, through both sides of the story: the people reading screens in Thailand, and the people living and working beneath the trees. | `T21_narrator_b02_10.mp3` |
| `T22` | `B02` | Narrator | To see how those two worlds ended up connected, let's start with a Harvard law professor. | `T22_narrator_b02_11.mp3` |
| `T23` | `B03` | Narrator | By early nineteen sixty-six, Operation Rolling Thunder — the bombing campaign against North Vietnam — had been running for almost a year. | `T23_narrator_b03_01.mp3` |
| `T24` | `B03` | Narrator | Thousands of sorties. | `T24_narrator_b03_02.mp3` |
| `T25` | `B03` | Narrator | Bridges, depots, and rail yards hit again and again. | `T25_narrator_b03_03.mp3` |
| `T26` | `B03` | Narrator | Still, men and supplies kept slipping south along the Ho Chi Minh Trail. | `T26_narrator_b03_04.mp3` |
| `T27` | `B03` | Narrator | Inside the Pentagon, McNamara was running out of patience. | `T27_narrator_b03_05.mp3` |
| `T28` | `B03` | Narrator | Before government, he had been president of the Ford Motor Company. | `T28_narrator_b03_06.mp3` |
| `T29` | `B03` | Narrator | He was famously a numbers man: the more he could measure, the more manageable a problem seemed. | `T29_narrator_b03_07.mp3` |
| `T30` | `B04` | Narrator | That January, a Harvard law professor named Roger Fisher pitched a blunt idea: if you can't knock out the road, build a wall across it — a barrier stretching roughly two hundred and fifty kilometers across Vietnam and Laos. | `T30_narrator_b04_01.mp3` |
| `T31` | `B04` | Narrator | The Joint Chiefs of Staff ran the math. | `T31_narrator_b04_02.mp3` |
| `T32` | `B04` | Narrator | Building and holding a physical wall with soldiers would take six or seven Army divisions, and maybe four years. | `T32_narrator_b04_03.mp3` |
| `T33` | `B04` | Narrator | Too slow. | `T33_narrator_b04_04.mp3` |
| `T34` | `B04` | Narrator | Too expensive. | `T34_narrator_b04_05.mp3` |
| `T35` | `B04` | Narrator | So McNamara tossed the question to science. | `T35_narrator_b04_06.mp3` |
| `T36` | `B04` | Narrator | That summer, a group of top American physicists and researchers — codenamed Jason — huddled together for weeks. | `T36_narrator_b04_07.mp3` |
| `T37` | `B04` | Narrator | On August thirtieth, they handed him two conclusions. | `T37_narrator_b04_08.mp3` |
| `T38` | `B04` | Narrator | First, bombing North Vietnam had no measurable, direct effect on its ability to supply the South. | `T38_narrator_b04_09.mp3` |
| `T39` | `B04` | Narrator | Second, a completely different kind of fence could go up in about a year. | `T39_narrator_b04_10.mp3` |
| `T40` | `B04` | Narrator | No six divisions needed. | `T40_narrator_b04_11.mp3` |
| `T41` | `B04` | Narrator | Just mines, aircraft, and electronic devices that knew how to listen. | `T41_narrator_b04_12.mp3` |
| `T42` | `B04` | Narrator | Picture thousands of mechanical ears dropped into the forest — ears that never sleep. | `T42_narrator_b04_13.mp3` |
| `T43` | `B04` | Narrator | The idea was to turn evidence of movement into information that could guide military decisions. | `T43_narrator_b04_14.mp3` |
| `T44` | `B05` | Narrator | In September nineteen sixty-six, Lieutenant General Alfred Starbird took charge under the rather plain name of the Defense Communications Planning Group. | `T44_narrator_b05_01.mp3` |
| `T45` | `B05` | Narrator | A month later, McNamara wrote President Johnson that the barrier would cost roughly a billion dollars to build. | `T45_narrator_b05_02.mp3` |
| `T46` | `B05` | Narrator | That figure was an early project estimate sent to the White House, not a final lifetime bill. | `T46_narrator_b05_03.mp3` |
| `T47` | `B05` | Narrator | By January nineteen sixty-seven, the White House signed National Security Action Memorandum three-fifty-eight, bumping it to top national priority. | `T47_narrator_b05_04.mp3` |
| `T48` | `B05` | Narrator | Then came the codenames — Practice Nine, then Illinois City. | `T48_narrator_b05_05.mp3` |
| `T49` | `B05` | Narrator | Dye Marker for the physical stretch along the D-M-Z. | `T49_narrator_b05_06.mp3` |
| `T50` | `B05` | Narrator | Muscle Shoals for the stretch over Laos. | `T50_narrator_b05_07.mp3` |
| `T51` | `B05` | Narrator | Nothing says top secret quite like rebranding the folder every few months. | `T51_narrator_b05_08.mp3` |
| `T52` | `B05` | Narrator | The idea split into two distinct things: a physical fence of wire and outposts along the border, and a vast electronic listening network dropped from aircraft. | `T52_narrator_b05_09.mp3` |
| `T53` | `B05` | Narrator | Well, after all that paperwork, the name history kept was Igloo White. | `T53_narrator_b05_10.mp3` |
| `T54` | `B05` | Narrator | In Vietnam, it became known by a much simpler name: the McNamara Electronic Fence. | `T54_narrator_b05_11.mp3` |
| `T55` | `B06` | Narrator | Think of it as a network, stretching from the forest to a command room. | `T55_narrator_b06_01.mp3` |
| `T56` | `B06` | Narrator | Before we dive into hardware, imagine hearing a strange noise outside your bedroom at night. | `T56_narrator_b06_02.mp3` |
| `T57` | `B06` | Narrator | Was it the wind? A cat? Someone walking past? | `T57_narrator_b06_03.mp3` |
| `T58` | `B06` | Narrator | You've successfully detected a noise. Congratulations. | `T58_narrator_b06_04.mp3` |
| `T59` | `B06` | Narrator | You still don't know what made it. | `T59_narrator_b06_05.mp3` |
| `T60` | `B06` | Narrator | Layer one sat on the ground: the sensors. | `T60_narrator_b06_06.mp3` |
| `T61` | `B06` | Narrator | There were acoustic sensors and devices designed to detect vibrations, including a detector known as A-D-S-I-D. | `T61_narrator_b06_07.mp3` |
| `T62` | `B06` | Narrator | Imagine finding one of those in a museum today. | `T62_narrator_b06_08.mp3` |
| `T63` | `B06` | Narrator | It looks nothing like our idea of a computer. | `T63_narrator_b06_09.mp3` |
| `T64` | `B06` | Narrator | Some looked remarkably like plants. | `T64_narrator_b06_10.mp3` |
| `T65` | `B06` | Narrator | Soldiers on the trail gave it a fitting nickname: the tropical tree. | `T65_narrator_b06_11.mp3` |
| `T66` | `B06` | Narrator | Others were designed to detect chemical traces associated with human activity. | `T66_narrator_b06_12.mp3` |
| `T67` | `B06` | Narrator | Later Vietnamese accounts described considerable differences in what the devices could detect. | `T67_narrator_b06_13.mp3` |
| `T68` | `B06` | Narrator | Sensors formed part of a much larger surveillance network. | `T68_narrator_b06_14.mp3` |
| `T69` | `B06` | Narrator | The information was meant to help analysts understand movement in the area. | `T69_narrator_b06_15.mp3` |
| `T70` | `B06` | Narrator | But this was also a war involving mines. | `T70_narrator_b06_16.mp3` |
| `T71` | `B06` | Narrator | These devices were not all harmless pieces of electronics. | `T71_narrator_b06_17.mp3` |
| `T72` | `B06` | Narrator | Some explosive devices could maim a person for life. | `T72_narrator_b06_18.mp3` |
| `T73` | `B06` | Narrator | Vietnamese military press later put the cost of an individual tropical tree at roughly two thousand dollars. | `T73_narrator_b06_19.mp3` |
| `T74` | `B07` | Narrator | That brings us to layer two, up in the sky. | `T74_narrator_b07_01.mp3` |
| `T75` | `B07` | Narrator | A sensor on its own could only do so much. | `T75_narrator_b07_02.mp3` |
| `T76` | `B07` | Narrator | Aircraft known as Batcats helped relay information to the larger network. | `T76_narrator_b07_03.mp3` |
| `T77` | `B07` | Narrator | Their crews worked to keep information flowing between the forest and the command center. | `T77_narrator_b07_04.mp3` |
| `T78` | `B07` | Narrator | The program began operating in late nineteen sixty-seven. | `T78_narrator_b07_05.mp3` |
| `T79` | `B07` | Narrator | Layer three was the brain, sitting in northeastern Thailand at Nakhon Phanom Air Base. | `T79_narrator_b07_06.mp3` |
| `T80` | `B07` | Narrator | Ground broke in July nineteen sixty-seven; before the year ended, it was up and running. | `T80_narrator_b07_07.mp3` |
| `T81` | `B07` | Narrator | American records called it the largest building in Southeast Asia at the time — roughly nineteen thousand square meters, according to Vietnamese military press. | `T81_narrator_b07_08.mp3` |
| `T82` | `B07` | Narrator | Remember, this was the nineteen sixties. | `T82_narrator_b07_09.mp3` |
| `T83` | `B07` | Narrator | Computers didn't sit on your desk. You walked into their room. | `T83_narrator_b07_10.mp3` |
| `T84` | `B07` | Narrator | And now, people were asking these enormous machines to make sense of an entire jungle. | `T84_narrator_b07_11.mp3` |
| `T85` | `B07` | Narrator | Inside the Infiltration Surveillance Center of Task Force Alpha worked about four hundred personnel, anchored by two of the most powerful computers of the era: I-B-M three-sixty, model sixty-five mainframes. | `T85_narrator_b07_12.mp3` |
| `T86` | `B07` | Narrator | Every moving signal on the trail lit up the screen like a glowing worm inching along a line. | `T86_narrator_b07_13.mp3` |
| `T87` | `B07` | Narrator | Analysts used the incoming information to support military decisions, including air operations. | `T87_narrator_b07_14.mp3` |
| `T88` | `B07` | Narrator | The aim was to make that process dramatically faster. | `T88_narrator_b07_15.mp3` |
| `T89` | `B08` | Narrator | In nineteen seventy-one, an Air Force officer compared the wired trail to a drugstore pinball machine in the Armed Forces Journal. | `T89_narrator_b08_01.mp3` |
| `T90` | `B08` | Narrator | Engineers even made devices that looked like dog droppings. | `T90_narrator_b08_02.mp3` |
| `T91` | `B08` | Narrator | Well, nature hadn't signed off on that design. | `T91_narrator_b08_03.mp3` |
| `T92` | `B08` | Narrator | The obvious question was whether that disguise actually belonged in the local landscape. | `T92_narrator_b08_04.mp3` |
| `T93` | `B08` | Narrator | Not quite the perfect camouflage, then. | `T93_narrator_b08_05.mp3` |
| `T94` | `B08` | Narrator | But the stakes were no joke. | `T94_narrator_b08_06.mp3` |
| `T95` | `B08` | Narrator | The system soon faced the reality of war. | `T95_narrator_b08_07.mp3` |
| `T96` | `B09` | Narrator | The summer of nineteen sixty-seven saw work begin on the physical barrier. | `T96_narrator_b09_01.mp3` |
| `T97` | `B09` | Narrator | United States Marines were involved in its construction along the D-M-Z. | `T97_narrator_b09_02.mp3` |
| `T98` | `B09` | Narrator | At its western anchor sat Khe Sanh. | `T98_narrator_b09_03.mp3` |
| `T99` | `B09` | Narrator | During heavy fighting at Khe Sanh, the sensor program was adapted to the needs of the siege. | `T99_narrator_b09_04.mp3` |
| `T100` | `B09` | Narrator | American accounts later credited them with helping warn defenders during weeks of siege. | `T100_narrator_b09_05.mp3` |
| `T101` | `B09` | Narrator | The physical wall along the D-M-Z, though, never got finished. | `T101_narrator_b09_06.mp3` |
| `T102` | `B09` | Narrator | On February twenty-ninth, nineteen sixty-eight, Robert McNamara stepped down as Defense Secretary. | `T102_narrator_b09_07.mp3` |
| `T103` | `B09` | Narrator | That summer, Marines dismantled and withdrew from Khe Sanh. | `T103_narrator_b09_08.mp3` |
| `T104` | `B09` | Narrator | In March nineteen sixty-nine, his successor, Melvin Laird, officially shelved the D-M-Z barrier, admitting it hadn't lived up to expectations. | `T104_narrator_b09_09.mp3` |
| `T105` | `B09` | Narrator | You might think the electronic war died right there. | `T105_narrator_b09_10.mp3` |
| `T106` | `B09` | Narrator | It didn't. | `T106_narrator_b09_11.mp3` |
| `T107` | `B09` | Narrator | The half running through Laos actually grew much bigger. | `T107_narrator_b09_12.mp3` |
| `T108` | `B09` | Narrator | On November first, nineteen sixty-eight, Washington halted bombing over North Vietnam. | `T108_narrator_b09_13.mp3` |
| `T109` | `B09` | Narrator | American air operations increasingly turned toward southern Laos. | `T109_narrator_b09_14.mp3` |
| `T110` | `B09` | Narrator | The new campaign was called Commando Hunt — seven back-to-back phases spanning more than three years, rotating with the monsoon. | `T110_narrator_b09_15.mp3` |
| `T111` | `B09` | Narrator | Gunships also became part of the air campaign against the supply network. | `T111_narrator_b09_16.mp3` |
| `T112` | `B09` | Narrator | By October nineteen sixty-nine, Army Chief of Staff William Westmoreland told a military audience that on the battlefield of the future, enemy forces could be located, tracked, and hit almost instantaneously by data links and automated fire control. | `T112_narrator_b09_17.mp3` |
| `T113` | `B09` | Narrator | He spoke as if the future had already arrived — right there on the Ho Chi Minh Trail. | `T113_narrator_b09_18.mp3` |
| `T114` | `B10` | Narrator | Now let's switch seats. | `T114_narrator_b10_01.mp3` |
| `T115` | `B10` | Narrator | Leave the air-conditioned command building in Thailand behind, and let's look at the other side of the story: the Truong Son range. | `T115_narrator_b10_02.mp3` |
| `T116` | `B10` | Narrator | The supply network was born on May nineteenth, nineteen fifty-nine, when Group Five-Fifty-Nine was ordered to open a corridor from North to South. | `T116_narrator_b10_03.mp3` |
| `T117` | `B10` | Narrator | At first, it was just foot trails and porters. | `T117_narrator_b10_04.mp3` |
| `T118` | `B10` | Narrator | From nineteen sixty-one on, it shifted west across the ridge into Laos, widening into a sprawling web of truck roads. | `T118_narrator_b10_05.mp3` |
| `T119` | `B10` | Narrator | One saying associated with life on the trail was to walk without leaving traces, cook without smoke, and speak without a sound. | `T119_narrator_b10_06.mp3` |
| `T120` | `B10` | Narrator | For years, that kept them hidden from eyes in the sky. | `T120_narrator_b10_07.mp3` |
| `T121` | `B10` | Narrator | Now, though, the sky wasn't just watching. | `T121_narrator_b10_08.mp3` |
| `T122` | `B10` | Narrator | It was listening. | `T122_narrator_b10_09.mp3` |
| `T123` | `B11` | Narrator | Now look away from the screens for a moment, and think about the people doing the supply work. | `T123_narrator_b11_01.mp3` |
| `T124` | `B11` | Narrator | Their roads were difficult even in ordinary conditions. | `T124_narrator_b11_02.mp3` |
| `T125` | `B11` | Narrator | And at night, visibility was limited. | `T125_narrator_b11_03.mp3` |
| `T126` | `B11` | Narrator | Under the air campaign, that ordinary work became dangerous. | `T126_narrator_b11_04.mp3` |
| `T127` | `B11` | Narrator | For the crews, the threat was a daily reality. | `T127_narrator_b11_05.mp3` |
| `T128` | `B11` | Narrator | Electronic surveillance added another layer of uncertainty. | `T128_narrator_b11_06.mp3` |
| `T129` | `B11` | Narrator | Air raids made an already difficult job even more dangerous. | `T129_narrator_b11_07.mp3` |
| `T130` | `B11` | Narrator | According to later recollections by trail veterans in Vietnamese military press, those early months hit hard. | `T130_narrator_b11_08.mp3` |
| `T131` | `B11` | Narrator | Convoys were struck. | `T131_narrator_b11_09.mp3` |
| `T132` | `B11` | Narrator | Crews were killed or wounded by an informant nobody could spot. | `T132_narrator_b11_10.mp3` |
| `T133` | `B11` | Narrator | Among the many unfamiliar objects left by the war, a sensor could be difficult to recognize. | `T133_narrator_b11_11.mp3` |
| `T134` | `B11` | Narrator | It didn't explode. | `T134_narrator_b11_12.mp3` |
| `T135` | `B11` | Narrator | It didn't burn. | `T135_narrator_b11_13.mp3` |
| `T136` | `B11` | Narrator | It just stood quietly and listened. | `T136_narrator_b11_14.mp3` |
| `T137` | `B11` | Narrator | Back in Nakhon Phanom, the glowing worms kept crawling across the screens every night, and every morning the reports grew thicker. | `T137_narrator_b11_15.mp3` |
| `T138` | `B11` | Narrator | Darkness had always been the trail's greatest ally. | `T138_narrator_b11_16.mp3` |
| `T139` | `B11` | Narrator | Canopy had always been its camouflage. | `T139_narrator_b11_17.mp3` |
| `T140` | `B11` | Narrator | Now, it looked like both had been stripped away. | `T140_narrator_b11_18.mp3` |
| `T141` | `B12` | Narrator | The sensors could report a signal, but interpreting it was another matter. | `T141_narrator_b12_01.mp3` |
| `T142` | `B12` | Narrator | A microphone hears everything. | `T142_narrator_b12_02.mp3` |
| `T143` | `B12` | Narrator | It cannot always tell what caused a sound. | `T143_narrator_b12_03.mp3` |
| `T144` | `B12` | Narrator | And one of the men who proved it was a young engineer raised in Lang Son named Nguyen Ba Tong. | `T144_narrator_b12_04.mp3` |
| `T145` | `B12` | Narrator | Born in nineteen forty-six, he left school after seventh grade to volunteer for an anti-aircraft unit. | `T145_narrator_b12_05.mp3` |
| `T146` | `B12` | Narrator | In nineteen sixty-eight, while marching south as infantry, his battalion was reassigned on the trail as the Second Battalion of the Ninety-Eighth Engineering Regiment, Group Five-Fifty-Nine. | `T146_narrator_b12_06.mp3` |
| `T147` | `B12` | Narrator | Their job was brutal and relentless: cut bypass roads, clear unexploded ordnance, fill craters, haul out the wounded, and guide trucks past choke points after dark. | `T147_narrator_b12_07.mp3` |
| `T148` | `B12` | Narrator | In nineteen seventy, at a place called U Bo, his unit dealt with unfamiliar devices amid the air campaign. | `T148_narrator_b12_08.mp3` |
| `T149` | `B12` | Narrator | The veterans' account describes the objects as unlike ordinary debris. | `T149_narrator_b12_09.mp3` |
| `T150` | `B12` | Narrator | They were not immediately understood. | `T150_narrator_b12_10.mp3` |
| `T151` | `B12` | Narrator | That was the mystery. | `T151_narrator_b12_11.mp3` |
| `T152` | `B12` | Narrator | The crew approached the discovery with caution. | `T152_narrator_b12_12.mp3` |
| `T153` | `B12` | Narrator | Unexploded ordnance was a real danger. | `T153_narrator_b12_13.mp3` |
| `T154` | `B12` | Narrator | They had reason to take every unfamiliar object seriously. | `T154_narrator_b12_14.mp3` |
| `T155` | `B13` | Narrator | Tong's unit examined what they had discovered. | `T155_narrator_b13_01.mp3` |
| `T156` | `B13` | Narrator | The forest was familiar to them. | `T156_narrator_b13_02.mp3` |
| `T157` | `B13` | Narrator | The object was not. | `T157_narrator_b13_03.mp3` |
| `T158` | `B13` | Narrator | It was something from a different technological world. | `T158_narrator_b13_04.mp3` |
| `T159` | `B13` | Narrator | There was a strange piece of electronics amid a natural landscape. | `T159_narrator_b13_05.mp3` |
| `T160` | `B13` | Narrator | As he later recalled, it was unlike anything the jungle grew. | `T160_narrator_b13_06.mp3` |
| `T161` | `B13` | Narrator | The discovery was reported. | `T161_narrator_b13_07.mp3` |
| `T162` | `B13` | Narrator | The devices were identified as the so-called tropical trees. | `T162_narrator_b13_08.mp3` |
| `T163` | `B13` | Narrator | His unit worked to understand the unfamiliar equipment. | `T163_narrator_b13_09.mp3` |
| `T164` | `B13` | Narrator | For an engineering crew, that raised a very practical question. | `T164_narrator_b13_10.mp3` |
| `T165` | `B13` | Narrator | What was this piece of equipment actually for? | `T165_narrator_b13_11.mp3` |
| `T166` | `B13` | Narrator | Tong later recalled taking an interest in what made the technology work. | `T166_narrator_b13_12.mp3` |
| `T167` | `B13` | Narrator | He wanted to understand what the device could actually tell its operators. | `T167_narrator_b13_13.mp3` |
| `T168` | `B13` | Narrator | The account describes electronics, a battery and components designed to detect signals. | `T168_narrator_b13_14.mp3` |
| `T169` | `B13` | Narrator | Vietnamese veterans' accounts describe equipment intended to remain in place for extended periods. | `T169_narrator_b13_15.mp3` |
| `T170` | `B13` | Narrator | An ear that never slept. | `T170_narrator_b13_16.mp3` |
| `T171` | `B13` | Narrator | Still... only an ear. | `T171_narrator_b13_17.mp3` |
| `T172` | `B13` | Narrator | It could hear a noise. | `T172_narrator_b13_18.mp3` |
| `T173` | `B13` | Narrator | It couldn't see who made it. | `T173_narrator_b13_19.mp3` |
| `T174` | `B14` | Narrator | That difference between a signal and its meaning became important. | `T174_narrator_b14_01.mp3` |
| `T175` | `B14` | Narrator | Could the picture on the screen be misleading? | `T175_narrator_b14_02.mp3` |
| `T176` | `B14` | Narrator | Tong discussed the problem with his commander. | `T176_narrator_b14_03.mp3` |
| `T177` | `B14` | Narrator | Vietnamese accounts describe an attempt to mislead the surveillance network using ordinary equipment. | `T177_narrator_b14_04.mp3` |
| `T178` | `B14` | Narrator | The crucial point was whether the information would be interpreted correctly. | `T178_narrator_b14_05.mp3` |
| `T179` | `B14` | Narrator | The account describes a sustained effort to create misleading readings. | `T179_narrator_b14_06.mp3` |
| `T180` | `B14` | Narrator | The system continued to receive signals. | `T180_narrator_b14_07.mp3` |
| `T181` | `B14` | Narrator | Analysts still had to make sense of them. | `T181_narrator_b14_08.mp3` |
| `T182` | `B14` | Narrator | And a signal was not proof of a truck. | `T182_narrator_b14_09.mp3` |
| `T183` | `B14` | Narrator | Meanwhile, the engineering unit continued its work on the supply network. | `T183_narrator_b14_10.mp3` |
| `T184` | `B14` | Narrator | Vietnamese accounts describe an air attack following the misleading readings. | `T184_narrator_b14_11.mp3` |
| `T185` | `B14` | Narrator | There was real destruction in the forest. | `T185_narrator_b14_12.mp3` |
| `T186` | `B14` | Narrator | For people living and working there, that destruction was a reality. | `T186_narrator_b14_13.mp3` |
| `T187` | `B14` | Narrator | Even inaccurate information could have serious consequences. | `T187_narrator_b14_14.mp3` |
| `T188` | `B14` | Narrator | And the people on the ground still had to live with them. | `T188_narrator_b14_15.mp3` |
| `T189` | `B14` | Narrator | The account says the attack did not hit the trucks it was meant to target. | `T189_narrator_b14_16.mp3` |
| `T190` | `B14` | Narrator | So the distinction is important. | `T190_narrator_b14_17.mp3` |
| `T191` | `B14` | Narrator | A report is not the same thing as an observed outcome. | `T191_narrator_b14_18.mp3` |
| `T192` | `B14` | Narrator | The supply network nevertheless continued operating. | `T192_narrator_b14_19.mp3` |
| `T193` | `B14` | Narrator | The account doesn't tell us precisely what every analyst in Thailand saw. | `T193_narrator_b14_20.mp3` |
| `T194` | `B14` | Narrator | A very confident answer. | `T194_narrator_b14_21.mp3` |
| `T195` | `B14` | Narrator | To the right question? | `T195_narrator_b14_22.mp3` |
| `T196` | `B14` | Narrator | Well, that's another story. | `T196_narrator_b14_23.mp3` |
| `T197` | `B14` | Narrator | There's a familiar Vietnamese expression for turning someone else's advantage back on them. | `T197_narrator_b14_24.mp3` |
| `T198` | `B15` | Narrator | Vietnamese accounts describe other episodes of misleading electronic surveillance. | `T198_narrator_b15_01.mp3` |
| `T199` | `B15` | Narrator | The same broader problem kept returning: what did a signal really mean? | `T199_narrator_b15_02.mp3` |
| `T200` | `B15` | Narrator | Some accounts involve dangerous military deception, which carried serious risks. | `T200_narrator_b15_03.mp3` |
| `T201` | `B15` | Narrator | Others tell of an unexpected connection between bombing and the engineers' roadwork. | `T201_narrator_b15_04.mp3` |
| `T202` | `B15` | Narrator | Road crews needed materials to repair damaged roads. | `T202_narrator_b15_05.mp3` |
| `T203` | `B15` | Narrator | Veterans' accounts describe using material left by the bombing. | `T203_narrator_b15_06.mp3` |
| `T204` | `B15` | Narrator | That was one of the grim ironies of the air campaign. | `T204_narrator_b15_07.mp3` |
| `T205` | `B15` | Narrator | Road crews kept working despite the destruction. | `T205_narrator_b15_08.mp3` |
| `T206` | `B15` | Narrator | One Vietnamese road engineer later described that irony in terms of American help with road construction. | `T206_narrator_b15_09.mp3` |
| `T207` | `B15` | Narrator | It was dark humor from someone describing the realities of war. | `T207_narrator_b15_10.mp3` |
| `T208` | `B15` | Narrator | Other unusual anecdotes survive in veterans' accounts, too. | `T208_narrator_b15_11.mp3` |
| `T209` | `B15` | Narrator | They capture how people tried to make sense of extraordinarily difficult conditions. | `T209_narrator_b15_12.mp3` |
| `T210` | `B15` | Narrator | What about the chemical sensors we mentioned earlier? | `T210_narrator_b15_13.mp3` |
| `T211` | `B15` | Narrator | Vietnamese sources also describe attempts to mislead that part of the detection system. | `T211_narrator_b15_14.mp3` |
| `T212` | `B15` | Narrator | And there is another interesting point: American sources discuss deception as well. | `T212_narrator_b15_15.mp3` |
| `T213` | `B15` | Narrator | An Air Force Association article later reported various forms of interference and misleading sensor readings. | `T213_narrator_b15_16.mp3` |
| `T214` | `B15` | Narrator | Different perspectives. | `T214_narrator_b15_17.mp3` |
| `T215` | `B15` | Narrator | Different records. | `T215_narrator_b15_18.mp3` |
| `T216` | `B15` | Narrator | But a shared problem: the sensors did not always tell the whole story. | `T216_narrator_b15_19.mp3` |
| `T217` | `B16` | Narrator | So what did the scoreboard look like from the American side? | `T217_narrator_b16_01.mp3` |
| `T218` | `B16` | Narrator | If the graph were the whole story, fantastic. | `T218_narrator_b16_02.mp3` |
| `T219` | `B16` | Narrator | Anyone who's worked in an office knows that a beautiful spreadsheet can be very reassuring. | `T219_narrator_b16_03.mp3` |
| `T220` | `B16` | Narrator | Especially if you don't ask too many questions about where the numbers came from. | `T220_narrator_b16_04.mp3` |
| `T221` | `B16` | Narrator | According to Seventh Air Force figures later cited in the Air Force Association journal, the dry season of nineteen sixty-eight to sixty-nine tallied roughly six thousand trucks destroyed or damaged. | `T221_narrator_b16_05.mp3` |
| `T222` | `B16` | Narrator | The next season jumped to ten thousand. | `T222_narrator_b16_06.mp3` |
| `T223` | `B16` | Narrator | Nineteen seventy to seventy-one hit twenty thousand. | `T223_narrator_b16_07.mp3` |
| `T224` | `B16` | Narrator | Every year, a more impressive-looking chart. | `T224_narrator_b16_08.mp3` |
| `T225` | `B16` | Narrator | Reality? | `T225_narrator_b16_09.mp3` |
| `T226` | `B16` | Narrator | Less cooperative. | `T226_narrator_b16_10.mp3` |
| `T227` | `B16` | Narrator | Back in Washington, plenty of people stopped buying it. | `T227_narrator_b16_11.mp3` |
| `T228` | `B16` | Narrator | Senate investigators routinely knocked thirty percent off the Air Force's count. | `T228_narrator_b16_12.mp3` |
| `T229` | `B16` | Narrator | C-I-A and Defense Intelligence Agency analysts went much further — slicing off roughly seventy-five percent. | `T229_narrator_b16_13.mp3` |
| `T230` | `B16` | Narrator | That is a disagreement over estimates, not a count of verified outcomes. | `T230_narrator_b16_14.mp3` |
| `T231` | `B16` | Narrator | Vietnamese military press citing American analyses even pointed to stretches where total trucks claimed destroyed exceeded C-I-A estimates of how many North Vietnam even possessed. | `T231_narrator_b16_15.mp3` |
| `T232` | `B16` | Narrator | Later historians have argued North Vietnamese truck imports roughly tracked reported losses — though even those summaries admit correlation doesn't prove every tally was real. | `T232_narrator_b16_16.mp3` |
| `T233` | `B16` | Narrator | Inside Nakhon Phanom, after all, the glowing worm was just a blip of light. | `T233_narrator_b16_17.mp3` |
| `T234` | `B16` | Narrator | A screen couldn't always tell an analyst what was behind a signal. | `T234_narrator_b16_18.mp3` |
| `T235` | `B17` | Narrator | Meanwhile, out on the ground, the trail didn't shrink. | `T235_narrator_b17_01.mp3` |
| `T236` | `B17` | Narrator | It multiplied. | `T236_narrator_b17_02.mp3` |
| `T237` | `B17` | Narrator | American records themselves noted that at the height of the bombing, engineers were opening one to two new miles of road every single day — roughly one point six to over three kilometers. | `T237_narrator_b17_03.mp3` |
| `T238` | `B17` | Narrator | Damage in one part of the network did not mean the entire network stopped. | `T238_narrator_b17_04.mp3` |
| `T239` | `B17` | Narrator | Road crews continued to adapt and rebuild. | `T239_narrator_b17_05.mp3` |
| `T240` | `B17` | Narrator | Trail Command developed an expanding road network, much of it difficult to observe from the air. | `T240_narrator_b17_06.mp3` |
| `T241` | `B17` | Narrator | Lieutenant General Dong Si Nguyen later recalled the challenges and adaptations of the network. | `T241_narrator_b17_07.mp3` |
| `T242` | `B17` | Narrator | Supply work continued. | `T242_narrator_b17_08.mp3` |
| `T243` | `B17` | Narrator | His account also describes attempts to mislead aerial observation. | `T243_narrator_b17_09.mp3` |
| `T244` | `B17` | Narrator | What appeared to be happening from above could differ from conditions on the ground. | `T244_narrator_b17_10.mp3` |
| `T245` | `B17` | Narrator | Once again, interpreting what people saw was the problem. | `T245_narrator_b17_11.mp3` |
| `T246` | `B18` | Narrator | In March nineteen seventy-two, the last phase of Commando Hunt wrapped up — just as North Vietnam launched its massive nineteen seventy-two offensive across the South. | `T246_narrator_b18_01.mp3` |
| `T247` | `B18` | Narrator | More than three years of glowing charts hadn't stopped ammunition, fuel, or tens of thousands of troops from reaching the front. | `T247_narrator_b18_02.mp3` |
| `T248` | `B18` | Narrator | That same year, the smaller successor program replacing Batcat was canceled. | `T248_narrator_b18_03.mp3` |
| `T249` | `B18` | Narrator | Igloo White faded out over the trail. | `T249_narrator_b18_04.mp3` |
| `T250` | `B18` | Narrator | After the Paris Peace Accords were signed in early nineteen seventy-three, the McNamara Line officially went dark. | `T250_narrator_b18_05.mp3` |
| `T251` | `B18` | Narrator | The giant I-B-M mainframes at Nakhon Phanom were unbolted and flown back to the United States. | `T251_narrator_b18_06.mp3` |
| `T252` | `B18` | Narrator | The building once hailed as the largest in Southeast Asia turned off its lights. | `T252_narrator_b18_07.mp3` |
| `T253` | `B18` | Narrator | But the network out there was still part of the war's history. | `T253_narrator_b18_08.mp3` |
| `T254` | `B18` | Narrator | According to Vietnamese military press, across the war the trail absorbed nearly four million tons of bombs — yet still expanded into a network approaching twenty thousand kilometers, moving over a million tons of cargo and hundreds of thousands of troops south. | `T254_narrator_b18_09.mp3` |
| `T255` | `B19` | Narrator | So back to where we started. | `T255_narrator_b19_01.mp3` |
| `T256` | `B19` | Narrator | How did a little transistor radio become part of the story of a billion-dollar electronic fence? | `T256_narrator_b19_02.mp3` |
| `T257` | `B19` | Narrator | Because collecting information is different from understanding it. | `T257_narrator_b19_03.mp3` |
| `T258` | `B19` | Narrator | It could measure vibration. | `T258_narrator_b19_04.mp3` |
| `T259` | `B19` | Narrator | It could count blips. | `T259_narrator_b19_05.mp3` |
| `T260` | `B19` | Narrator | It could process large amounts of information. | `T260_narrator_b19_06.mp3` |
| `T261` | `B19` | Narrator | But analysts still had to decide what the information meant. | `T261_narrator_b19_07.mp3` |
| `T262` | `B19` | Narrator | And the people on the ground were not passive objects on a screen. | `T262_narrator_b19_08.mp3` |
| `T263` | `B19` | Narrator | They were adapting to a war that changed around them. | `T263_narrator_b19_09.mp3` |
| `T264` | `B19` | Narrator | As for Nguyen Ba Tong — he stayed on the trail. | `T264_narrator_b19_10.mp3` |
| `T265` | `B19` | Narrator | During the nineteen seventy-one Route Nine–Southern Laos campaign, he continued engineering work amid dangerous fighting. | `T265_narrator_b19_11.mp3` |
| `T266` | `B19` | Narrator | He was named a Hero of the Armed Forces that same year, and later rose to Major General and political commissar of the Twelfth Army Corps — the unit carrying the trail's legacy. | `T266_narrator_b19_12.mp3` |
| `T267` | `B20` | Narrator | Today, if you walk into the Vietnam Military History Museum or the Ho Chi Minh Trail Museum, you can still see those tropical trees sitting quietly behind glass — just silent green metal tubes with fanned-out wires. | `T267_narrator_b20_01.mp3` |
| `T268` | `B20` | Narrator | Looking at them, it's hard to picture them as the nervous system of one of the most expensive machines the United States brought to the war. | `T268_narrator_b20_02.mp3` |
| `T269` | `B20` | Narrator | Think back to the story from U Bo. | `T269_narrator_b20_03.mp3` |
| `T270` | `B20` | Narrator | A vast technological project, a very ordinary radio, and the difficult question of what a signal actually meant. | `T270_narrator_b20_04.mp3` |
| `T271` | `B20` | Narrator | When a machine gives us a very confident answer, how do we know it's right? | `T271_narrator_b20_05.mp3` |
| `T272` | `B20` | Narrator | A familiar question, even today, isn't it? | `T272_narrator_b20_06.mp3` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T272` · `AA-22`)

*(Tham chiếu định dạng `EP-06` `tanks-and-armored-vehicles-of-vietnam-war`: đúng `1` câu hoặc nhịp nói chủ ý = `1` khung `` ```text `` riêng, kèm `Chỉ dẫn giọng AI / Diễn xuất` + `Âm thanh nền đi kèm` ngay đầu mỗi Beat, và chỉ dùng Audio Tags trong allowlist `03_STYLE_GUIDE.md` §4.1.)*

### `B01` (`142` từ · `~58.6 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hook ngay T01, tò mò và gọn; T02–T07 giọng bình tĩnh, không cười ở cảnh bom; T08 hỏi tự nhiên, T09 trả một phần lời giải theo ghi nhận Việt Nam.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 thấp, air texture trừu tượng; VO vào trong 0.3–0.5s, không giả tiếng máy bay/bom/radio thực. Nhịp 0.5s trước T09.

**`T01`** -> `T01_narrator_b01_01.mp3`
```text
[curious] What could a transistor radio possibly have to do with a billion-dollar military project?
```

**`T02`** -> `T02_narrator_b01_02.mp3`
```text
[conversational] Back then, a transistor radio was just an ordinary little box for news and music.
```

**`T03`** -> `T03_narrator_b01_03.mp3`
```text
[measured] In nineteen seventy, along the Ho Chi Minh Trail, American aircraft struck an area after electronic sensors reported activity.
```

**`T04`** -> `T04_narrator_b01_04.mp3`
```text
[observant] Not a single highway — a sprawling network of jungle roads and footpaths moving supplies from North to South.
```

**`T05`** -> `T05_narrator_b01_05.mp3`
```text
[conversational] The system had picked up a signal.
```

**`T06`** -> `T06_narrator_b01_06.mp3`
```text
[conversational] On the screen, that signal looked convincing.
```

**`T07`** -> `T07_narrator_b01_07.mp3`
```text
[measured] But the account describes no trucks being hit.
```

**`T08`** -> `T08_narrator_b01_08.mp3`
```text
[thoughtfully] Not every convincing signal tells you what's actually out there.
```

**`T09`** -> `T09_narrator_b01_09.mp3`
```text
[storytelling] America had built an extraordinary machine to make sense of a forest it couldn't easily see.
```

**`T10`** -> `T10_narrator_b01_10.mp3`
```text
[curious] So what was making the machine so sure of itself?
```

**`T11`** -> `T11_narrator_b01_11.mp3`
```text
[intrigued] According to Vietnamese accounts, a small engineering crew and a transistor radio were part of the answer.
```

### `B02` (`156` từ · `~64.4 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đối chiếu kỳ vọng và kết quả; đọc số liệu như thông tin được báo cáo, không lên giọng mừng chiến công. T17–T18 mở câu hỏi, T19 ấm và khách quan.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 giảm dưới VO; tick optional chỉ ở graphic không liên quan thương vong, 1.0s cuối beat.

**`T12`** -> `T12_narrator_b02_01.mp3`
```text
[conversational] That machine was the grand gamble of Defense Secretary Robert McNamara.
```

**`T13`** -> `T13_narrator_b02_02.mp3`
```text
[measured] He backed an enormously expensive electronic barrier project built around thousands of sensors.
```

**`T14`** -> `T14_narrator_b02_03.mp3`
```text
[conversational] It was designed to detect signs of movement and human activity.
```

**`T15`** -> `T15_narrator_b02_04.mp3`
```text
[conversational] On paper, even the jungle at night would become easier to read.
```

**`T16`** -> `T16_narrator_b02_05.mp3`
```text
[measured] The Air Force's reported tally of trucks destroyed or damaged rose dramatically from season to season.
```

**`T17`** -> `T17_narrator_b02_06.mp3`
```text
[conversational] Yet season after season, the trucks kept rolling.
```

**`T18`** -> `T18_narrator_b02_07.mp3`
```text
[measured] And in nineteen seventy-three, the computers in Thailand were unplugged and shipped home.
```

**`T19`** -> `T19_narrator_b02_08.mp3`
```text
[curious] So how could a little radio become a problem for such an expensive machine?
```

**`T20`** -> `T20_narrator_b02_09.mp3`
```text
[curious] And why did road engineers later describe the strange irony of bombing and road construction?
```

**`T21`** -> `T21_narrator_b02_10.mp3`
```text
[warmly] Let's look at this from Vietnam, through both sides of the story: the people reading screens in Thailand, and the people living and working beneath the trees.
```

**`T22`** -> `T22_narrator_b02_11.mp3`
```text
[conversational] To see how those two worlds ended up connected, let's start with a Harvard law professor.
```

### `B03` (`84` từ · `~34.7 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giới thiệu người đứng sau dự án, như kể chuyện với bạn; T27 là nhận xét về cách nhìn số liệu, không tự đọc suy nghĩ nhân vật.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 tiết chế; SFX-27/28 nếu có hành động đồ họa tương ứng.

**`T23`** -> `T23_narrator_b03_01.mp3`
```text
[measured] By early nineteen sixty-six, Operation Rolling Thunder — the bombing campaign against North Vietnam — had been running for almost a year.
```

**`T24`** -> `T24_narrator_b03_02.mp3`
```text
[measured] Thousands of sorties.
```

**`T25`** -> `T25_narrator_b03_03.mp3`
```text
[sober] Bridges, depots, and rail yards hit again and again.
```

**`T26`** -> `T26_narrator_b03_04.mp3`
```text
[measured] Still, men and supplies kept slipping south along the Ho Chi Minh Trail.
```

**`T27`** -> `T27_narrator_b03_05.mp3`
```text
[observant] Inside the Pentagon, McNamara was running out of patience.
```

**`T28`** -> `T28_narrator_b03_06.mp3`
```text
[conversational] Before government, he had been president of the Ford Motor Company.
```

**`T29`** -> `T29_narrator_b03_07.mp3`
```text
[observant] He was famously a numbers man: the more he could measure, the more manageable a problem seemed.
```

### `B04` (`177` từ · `~73.0 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T29–T33 nhịp lập luận tự nhiên; T40 hình dung mạng cảm biến, tránh lên giọng quảng cáo công nghệ quân sự.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24, âm editorial nhẹ tùy hình; không dựng âm theo trình tự hoạt động vũ khí.

**`T30`** -> `T30_narrator_b04_01.mp3`
```text
[storytelling] That January, a Harvard law professor named Roger Fisher pitched a blunt idea: if you can't knock out the road, build a wall across it — a barrier stretching roughly two hundred and fifty kilometers across Vietnam and Laos.
```

**`T31`** -> `T31_narrator_b04_02.mp3`
```text
[conversational] The Joint Chiefs of Staff ran the math.
```

**`T32`** -> `T32_narrator_b04_03.mp3`
```text
[conversational] Building and holding a physical wall with soldiers would take six or seven Army divisions, and maybe four years.
```

**`T33`** -> `T33_narrator_b04_04.mp3`
```text
[measured] Too slow.
```

**`T34`** -> `T34_narrator_b04_05.mp3`
```text
[measured] Too expensive.
```

**`T35`** -> `T35_narrator_b04_06.mp3`
```text
[conversational] So McNamara tossed the question to science.
```

**`T36`** -> `T36_narrator_b04_07.mp3`
```text
[storytelling] That summer, a group of top American physicists and researchers — codenamed Jason — huddled together for weeks.
```

**`T37`** -> `T37_narrator_b04_08.mp3`
```text
[conversational] On August thirtieth, they handed him two conclusions.
```

**`T38`** -> `T38_narrator_b04_09.mp3`
```text
[measured] First, bombing North Vietnam had no measurable, direct effect on its ability to supply the South.
```

**`T39`** -> `T39_narrator_b04_10.mp3`
```text
[conversational] Second, a completely different kind of fence could go up in about a year.
```

**`T40`** -> `T40_narrator_b04_11.mp3`
```text
[dryly] No six divisions needed.
```

**`T41`** -> `T41_narrator_b04_12.mp3`
```text
[measured] Just mines, aircraft, and electronic devices that knew how to listen.
```

**`T42`** -> `T42_narrator_b04_13.mp3`
```text
[curious] Picture thousands of mechanical ears dropped into the forest — ears that never sleep.
```

**`T43`** -> `T43_narrator_b04_14.mp3`
```text
[measured] The idea was to turn evidence of movement into information that could guide military decisions.
```

### `B05` (`165` từ · `~68.1 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T45–T47 setup đổi tên; T48 deadpan nhẹ; T49 [chuckles] thử take cười nhỏ sau punchline, như tự nhận ra nghịch lý tên gọi. Nếu gượng, đọc [dryly].
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24, Paper rustle SFX-28 optional; tránh tick từng mật danh; 0.8s sau T48, không laugh track.

**`T44`** -> `T44_narrator_b05_01.mp3`
```text
[storytelling] In September nineteen sixty-six, Lieutenant General Alfred Starbird took charge under the rather plain name of the Defense Communications Planning Group.
```

**`T45`** -> `T45_narrator_b05_02.mp3`
```text
[measured] A month later, McNamara wrote President Johnson that the barrier would cost roughly a billion dollars to build.
```

**`T46`** -> `T46_narrator_b05_03.mp3`
```text
[measured] That figure was an early project estimate sent to the White House, not a final lifetime bill.
```

**`T47`** -> `T47_narrator_b05_04.mp3`
```text
[conversational] By January nineteen sixty-seven, the White House signed National Security Action Memorandum three-fifty-eight, bumping it to top national priority.
```

**`T48`** -> `T48_narrator_b05_05.mp3`
```text
[conversational] Then came the codenames — Practice Nine, then Illinois City.
```

**`T49`** -> `T49_narrator_b05_06.mp3`
```text
[conversational] Dye Marker for the physical stretch along the D-M-Z.
```

**`T50`** -> `T50_narrator_b05_07.mp3`
```text
[conversational] Muscle Shoals for the stretch over Laos.
```

**`T51`** -> `T51_narrator_b05_08.mp3`
```text
[dryly] Nothing says top secret quite like rebranding the folder every few months.
```

**`T52`** -> `T52_narrator_b05_09.mp3`
```text
[conversational] The idea split into two distinct things: a physical fence of wire and outposts along the border, and a vast electronic listening network dropped from aircraft.
```

**`T53`** -> `T53_narrator_b05_10.mp3`
```text
[chuckles] Well, after all that paperwork, the name history kept was Igloo White.
```

**`T54`** -> `T54_narrator_b05_11.mp3`
```text
[warmly] In Vietnam, it became known by a much simpler name: the McNamara Electronic Fence.
```

### `B06` (`197` từ · `~81.3 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T51–T61 tò mò nhưng trung tính; T62–T64 STRICT NO-HUMOR, T65 trở về measured, không bật hài ngay.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 không tension quá; hạ nhạc trước T62 1.5s, không hiệu ứng mìn hoặc mô phỏng hệ thống.

**`T55`** -> `T55_narrator_b06_01.mp3`
```text
[conversational] Think of it as a network, stretching from the forest to a command room.
```

**`T56`** -> `T56_narrator_b06_02.mp3`
```text
[conversational] Before we dive into hardware, imagine hearing a strange noise outside your bedroom at night.
```

**`T57`** -> `T57_narrator_b06_03.mp3`
```text
[curious] Was it the wind? A cat? Someone walking past?
```

**`T58`** -> `T58_narrator_b06_04.mp3`
```text
[dryly] You've successfully detected a noise. Congratulations.
```

**`T59`** -> `T59_narrator_b06_05.mp3`
```text
[thoughtfully] You still don't know what made it.
```

**`T60`** -> `T60_narrator_b06_06.mp3`
```text
[conversational] Layer one sat on the ground: the sensors.
```

**`T61`** -> `T61_narrator_b06_07.mp3`
```text
[measured] There were acoustic sensors and devices designed to detect vibrations, including a detector known as A-D-S-I-D.
```

**`T62`** -> `T62_narrator_b06_08.mp3`
```text
[conversational] Imagine finding one of those in a museum today.
```

**`T63`** -> `T63_narrator_b06_09.mp3`
```text
[conversational] It looks nothing like our idea of a computer.
```

**`T64`** -> `T64_narrator_b06_10.mp3`
```text
[observant] Some looked remarkably like plants.
```

**`T65`** -> `T65_narrator_b06_11.mp3`
```text
[conversational] Soldiers on the trail gave it a fitting nickname: the tropical tree.
```

**`T66`** -> `T66_narrator_b06_12.mp3`
```text
[measured] Others were designed to detect chemical traces associated with human activity.
```

**`T67`** -> `T67_narrator_b06_13.mp3`
```text
[measured] Later Vietnamese accounts described considerable differences in what the devices could detect.
```

**`T68`** -> `T68_narrator_b06_14.mp3`
```text
[conversational] Sensors formed part of a much larger surveillance network.
```

**`T69`** -> `T69_narrator_b06_15.mp3`
```text
[conversational] The information was meant to help analysts understand movement in the area.
```

**`T70`** -> `T70_narrator_b06_16.mp3`
```text
[sober] But this was also a war involving mines.
```

**`T71`** -> `T71_narrator_b06_17.mp3`
```text
[sober] These devices were not all harmless pieces of electronics.
```

**`T72`** -> `T72_narrator_b06_18.mp3`
```text
[sober] Some explosive devices could maim a person for life.
```

**`T73`** -> `T73_narrator_b06_19.mp3`
```text
[measured] Vietnamese military press later put the cost of an individual tropical tree at roughly two thousand dollars.
```

### `B07` (`207` từ · `~85.4 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T66–T75 tạo cảm giác quy mô qua người và máy tính; T76–T77 đọc khách quan, không tô đậm khả năng tấn công.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 + SFX-55 ù máy tính trừu tượng optional; không dựng countdown hay tiếng tấn công.

**`T74`** -> `T74_narrator_b07_01.mp3`
```text
[conversational] That brings us to layer two, up in the sky.
```

**`T75`** -> `T75_narrator_b07_02.mp3`
```text
[conversational] A sensor on its own could only do so much.
```

**`T76`** -> `T76_narrator_b07_03.mp3`
```text
[measured] Aircraft known as Batcats helped relay information to the larger network.
```

**`T77`** -> `T77_narrator_b07_04.mp3`
```text
[conversational] Their crews worked to keep information flowing between the forest and the command center.
```

**`T78`** -> `T78_narrator_b07_05.mp3`
```text
[measured] The program began operating in late nineteen sixty-seven.
```

**`T79`** -> `T79_narrator_b07_06.mp3`
```text
[conversational] Layer three was the brain, sitting in northeastern Thailand at Nakhon Phanom Air Base.
```

**`T80`** -> `T80_narrator_b07_07.mp3`
```text
[conversational] Ground broke in July nineteen sixty-seven; before the year ended, it was up and running.
```

**`T81`** -> `T81_narrator_b07_08.mp3`
```text
[measured] American records called it the largest building in Southeast Asia at the time — roughly nineteen thousand square meters, according to Vietnamese military press.
```

**`T82`** -> `T82_narrator_b07_09.mp3`
```text
[conversational] Remember, this was the nineteen sixties.
```

**`T83`** -> `T83_narrator_b07_10.mp3`
```text
[lightly amused] Computers didn't sit on your desk. You walked into their room.
```

**`T84`** -> `T84_narrator_b07_11.mp3`
```text
[curious] And now, people were asking these enormous machines to make sense of an entire jungle.
```

**`T85`** -> `T85_narrator_b07_12.mp3`
```text
[conversational] Inside the Infiltration Surveillance Center of Task Force Alpha worked about four hundred personnel, anchored by two of the most powerful computers of the era: I-B-M three-sixty, model sixty-five mainframes.
```

**`T86`** -> `T86_narrator_b07_13.mp3`
```text
[curious] Every moving signal on the trail lit up the screen like a glowing worm inching along a line.
```

**`T87`** -> `T87_narrator_b07_14.mp3`
```text
[measured] Analysts used the incoming information to support military decisions, including air operations.
```

**`T88`** -> `T88_narrator_b07_15.mp3`
```text
[observant] The aim was to make that process dramatically faster.
```

### `B08` (`71` từ · `~29.3 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T78–T81 setup sự khác thường của thiết kế; T82 [chuckles] thoáng, không cười kéo dài; nếu gượng dùng [dryly]. T83–T84 tắt hẳn chất hài.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24, nhạc giảm nhẹ trước T82, 1.0s sau câu, rồi sắc thái trung tính; không tiếng chó/cartoon.

**`T89`** -> `T89_narrator_b08_01.mp3`
```text
[observant] In nineteen seventy-one, an Air Force officer compared the wired trail to a drugstore pinball machine in the Armed Forces Journal.
```

**`T90`** -> `T90_narrator_b08_02.mp3`
```text
[observant] Engineers even made devices that looked like dog droppings.
```

**`T91`** -> `T91_narrator_b08_03.mp3`
```text
[lightly amused] Well, nature hadn't signed off on that design.
```

**`T92`** -> `T92_narrator_b08_04.mp3`
```text
[conversational] The obvious question was whether that disguise actually belonged in the local landscape.
```

**`T93`** -> `T93_narrator_b08_05.mp3`
```text
[chuckles] Not quite the perfect camouflage, then.
```

**`T94`** -> `T94_narrator_b08_06.mp3`
```text
[sober] But the stakes were no joke.
```

**`T95`** -> `T95_narrator_b08_07.mp3`
```text
[measured] The system soon faced the reality of war.
```

### `B09` (`238` từ · `~98.2 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** STRICT NO-HUMOR ở Khe Sanh và chiến sự; T94–T96 là chuyển ý bình tĩnh, không giật gân. T85/T86 là hai câu hoàn chỉnh.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 nhẹ vùng thoại; 1.5s đầu beat, không gunship/jet/bom/shutter ở đoạn chiến sự.

**`T96`** -> `T96_narrator_b09_01.mp3`
```text
[measured] The summer of nineteen sixty-seven saw work begin on the physical barrier.
```

**`T97`** -> `T97_narrator_b09_02.mp3`
```text
[measured] United States Marines were involved in its construction along the D-M-Z.
```

**`T98`** -> `T98_narrator_b09_03.mp3`
```text
[measured] At its western anchor sat Khe Sanh.
```

**`T99`** -> `T99_narrator_b09_04.mp3`
```text
[sober] During heavy fighting at Khe Sanh, the sensor program was adapted to the needs of the siege.
```

**`T100`** -> `T100_narrator_b09_05.mp3`
```text
[sober] American accounts later credited them with helping warn defenders during weeks of siege.
```

**`T101`** -> `T101_narrator_b09_06.mp3`
```text
[measured] The physical wall along the D-M-Z, though, never got finished.
```

**`T102`** -> `T102_narrator_b09_07.mp3`
```text
[measured] On February twenty-ninth, nineteen sixty-eight, Robert McNamara stepped down as Defense Secretary.
```

**`T103`** -> `T103_narrator_b09_08.mp3`
```text
[sober] That summer, Marines dismantled and withdrew from Khe Sanh.
```

**`T104`** -> `T104_narrator_b09_09.mp3`
```text
[conversational] In March nineteen sixty-nine, his successor, Melvin Laird, officially shelved the D-M-Z barrier, admitting it hadn't lived up to expectations.
```

**`T105`** -> `T105_narrator_b09_10.mp3`
```text
[curious] You might think the electronic war died right there.
```

**`T106`** -> `T106_narrator_b09_11.mp3`
```text
[measured] It didn't.
```

**`T107`** -> `T107_narrator_b09_12.mp3`
```text
[conversational] The half running through Laos actually grew much bigger.
```

**`T108`** -> `T108_narrator_b09_13.mp3`
```text
[measured] On November first, nineteen sixty-eight, Washington halted bombing over North Vietnam.
```

**`T109`** -> `T109_narrator_b09_14.mp3`
```text
[measured] American air operations increasingly turned toward southern Laos.
```

**`T110`** -> `T110_narrator_b09_15.mp3`
```text
[measured] The new campaign was called Commando Hunt — seven back-to-back phases spanning more than three years, rotating with the monsoon.
```

**`T111`** -> `T111_narrator_b09_16.mp3`
```text
[sober] Gunships also became part of the air campaign against the supply network.
```

**`T112`** -> `T112_narrator_b09_17.mp3`
```text
[measured] By October nineteen sixty-nine, Army Chief of Staff William Westmoreland told a military audience that on the battlefield of the future, enemy forces could be located, tracked, and hit almost instantaneously by data links and automated fire control.
```

**`T113`** -> `T113_narrator_b09_18.mp3`
```text
[observant] He spoke as if the future had already arrived — right there on the Ho Chi Minh Trail.
```

### `B10` (`121` từ · `~49.9 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T103 mời khán giả đổi góc nhìn; T104 chuyển không gian; đọc thành ngữ T108 tự nhiên, không diễn thành lời nhân vật.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-09 tiết chế hoặc biến thể trung tính; SFX-53 room/forest designed nhẹ, 1.5s trước chuyển cảnh nếu cần.

**`T114`** -> `T114_narrator_b10_01.mp3`
```text
[conversational] Now let's switch seats.
```

**`T115`** -> `T115_narrator_b10_02.mp3`
```text
[conversational] Leave the air-conditioned command building in Thailand behind, and let's look at the other side of the story: the Truong Son range.
```

**`T116`** -> `T116_narrator_b10_03.mp3`
```text
[measured] The supply network was born on May nineteenth, nineteen fifty-nine, when Group Five-Fifty-Nine was ordered to open a corridor from North to South.
```

**`T117`** -> `T117_narrator_b10_04.mp3`
```text
[conversational] At first, it was just foot trails and porters.
```

**`T118`** -> `T118_narrator_b10_05.mp3`
```text
[measured] From nineteen sixty-one on, it shifted west across the ridge into Laos, widening into a sprawling web of truck roads.
```

**`T119`** -> `T119_narrator_b10_06.mp3`
```text
[measured] One saying associated with life on the trail was to walk without leaving traces, cook without smoke, and speak without a sound.
```

**`T120`** -> `T120_narrator_b10_07.mp3`
```text
[measured] For years, that kept them hidden from eyes in the sky.
```

**`T121`** -> `T121_narrator_b10_08.mp3`
```text
[observant] Now, though, the sky wasn't just watching.
```

**`T122`** -> `T122_narrator_b10_09.mp3`
```text
[measured] It was listening.
```

### `B11` (`169` từ · `~69.7 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** STRICT NO-HUMOR toàn beat; kể khó khăn qua người làm việc, không nhập vai vào cuộc tấn công hay đọc như trailer.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** 0.8–2.0s trung tính; BGM-09 giảm hoặc tắt; ambience rừng trừu tượng, không jet/rumble giả.

**`T123`** -> `T123_narrator_b11_01.mp3`
```text
[sober] Now look away from the screens for a moment, and think about the people doing the supply work.
```

**`T124`** -> `T124_narrator_b11_02.mp3`
```text
[sober] Their roads were difficult even in ordinary conditions.
```

**`T125`** -> `T125_narrator_b11_03.mp3`
```text
[sober] And at night, visibility was limited.
```

**`T126`** -> `T126_narrator_b11_04.mp3`
```text
[sober] Under the air campaign, that ordinary work became dangerous.
```

**`T127`** -> `T127_narrator_b11_05.mp3`
```text
[sober] For the crews, the threat was a daily reality.
```

**`T128`** -> `T128_narrator_b11_06.mp3`
```text
[sober] Electronic surveillance added another layer of uncertainty.
```

**`T129`** -> `T129_narrator_b11_07.mp3`
```text
[sober] Air raids made an already difficult job even more dangerous.
```

**`T130`** -> `T130_narrator_b11_08.mp3`
```text
[sober] According to later recollections by trail veterans in Vietnamese military press, those early months hit hard.
```

**`T131`** -> `T131_narrator_b11_09.mp3`
```text
[sober] Convoys were struck.
```

**`T132`** -> `T132_narrator_b11_10.mp3`
```text
[sober] Crews were killed or wounded by an informant nobody could spot.
```

**`T133`** -> `T133_narrator_b11_11.mp3`
```text
[sober] Among the many unfamiliar objects left by the war, a sensor could be difficult to recognize.
```

**`T134`** -> `T134_narrator_b11_12.mp3`
```text
[conversational] It didn't explode.
```

**`T135`** -> `T135_narrator_b11_13.mp3`
```text
[conversational] It didn't burn.
```

**`T136`** -> `T136_narrator_b11_14.mp3`
```text
[conversational] It just stood quietly and listened.
```

**`T137`** -> `T137_narrator_b11_15.mp3`
```text
[measured] Back in Nakhon Phanom, the glowing worms kept crawling across the screens every night, and every morning the reports grew thicker.
```

**`T138`** -> `T138_narrator_b11_16.mp3`
```text
[reflective] Darkness had always been the trail's greatest ally.
```

**`T139`** -> `T139_narrator_b11_17.mp3`
```text
[reflective] Canopy had always been its camouflage.
```

**`T140`** -> `T140_narrator_b11_18.mp3`
```text
[sober] Now, it looked like both had been stripped away.
```

### `B12` (`172` từ · `~71.0 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T130–T133 tò mò về câu hỏi dữ liệu; T134–T143 bình tĩnh, tôn trọng người trong cuộc và nguy hiểm vật liệu nổ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 tiết chế, SFX-53 thấp; 1.0s trước T140 nếu có giá trị nhìn hình.

**`T141`** -> `T141_narrator_b12_01.mp3`
```text
[conversational] The sensors could report a signal, but interpreting it was another matter.
```

**`T142`** -> `T142_narrator_b12_02.mp3`
```text
[conversational] A microphone hears everything.
```

**`T143`** -> `T143_narrator_b12_03.mp3`
```text
[conversational] It cannot always tell what caused a sound.
```

**`T144`** -> `T144_narrator_b12_04.mp3`
```text
[warmly] And one of the men who proved it was a young engineer raised in Lang Son named Nguyen Ba Tong.
```

**`T145`** -> `T145_narrator_b12_05.mp3`
```text
[storytelling] Born in nineteen forty-six, he left school after seventh grade to volunteer for an anti-aircraft unit.
```

**`T146`** -> `T146_narrator_b12_06.mp3`
```text
[measured] In nineteen sixty-eight, while marching south as infantry, his battalion was reassigned on the trail as the Second Battalion of the Ninety-Eighth Engineering Regiment, Group Five-Fifty-Nine.
```

**`T147`** -> `T147_narrator_b12_07.mp3`
```text
[sober] Their job was brutal and relentless: cut bypass roads, clear unexploded ordnance, fill craters, haul out the wounded, and guide trucks past choke points after dark.
```

**`T148`** -> `T148_narrator_b12_08.mp3`
```text
[sober] In nineteen seventy, at a place called U Bo, his unit dealt with unfamiliar devices amid the air campaign.
```

**`T149`** -> `T149_narrator_b12_09.mp3`
```text
[measured] The veterans' account describes the objects as unlike ordinary debris.
```

**`T150`** -> `T150_narrator_b12_10.mp3`
```text
[measured] They were not immediately understood.
```

**`T151`** -> `T151_narrator_b12_11.mp3`
```text
[measured] That was the mystery.
```

**`T152`** -> `T152_narrator_b12_12.mp3`
```text
[sober] The crew approached the discovery with caution.
```

**`T153`** -> `T153_narrator_b12_13.mp3`
```text
[sober] Unexploded ordnance was a real danger.
```

**`T154`** -> `T154_narrator_b12_14.mp3`
```text
[sober] They had reason to take every unfamiliar object seriously.
```

### `B13` (`155` từ · `~64.0 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T144–T158 là quá trình nhận biết một vật lạ, không diễn giải quy trình xử lý. T159–T162 gọn, lật nhận thức ở vế cuối.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 nhẹ, không hit hoặc Foley tái tạo thao tác; 1.0s trước T159 nếu nhịp cần.

**`T155`** -> `T155_narrator_b13_01.mp3`
```text
[measured] Tong's unit examined what they had discovered.
```

**`T156`** -> `T156_narrator_b13_02.mp3`
```text
[conversational] The forest was familiar to them.
```

**`T157`** -> `T157_narrator_b13_03.mp3`
```text
[conversational] The object was not.
```

**`T158`** -> `T158_narrator_b13_04.mp3`
```text
[conversational] It was something from a different technological world.
```

**`T159`** -> `T159_narrator_b13_05.mp3`
```text
[observant] There was a strange piece of electronics amid a natural landscape.
```

**`T160`** -> `T160_narrator_b13_06.mp3`
```text
[observant] As he later recalled, it was unlike anything the jungle grew.
```

**`T161`** -> `T161_narrator_b13_07.mp3`
```text
[conversational] The discovery was reported.
```

**`T162`** -> `T162_narrator_b13_08.mp3`
```text
[conversational] The devices were identified as the so-called tropical trees.
```

**`T163`** -> `T163_narrator_b13_09.mp3`
```text
[measured] His unit worked to understand the unfamiliar equipment.
```

**`T164`** -> `T164_narrator_b13_10.mp3`
```text
[conversational] For an engineering crew, that raised a very practical question.
```

**`T165`** -> `T165_narrator_b13_11.mp3`
```text
[conversational] What was this piece of equipment actually for?
```

**`T166`** -> `T166_narrator_b13_12.mp3`
```text
[observant] Tong later recalled taking an interest in what made the technology work.
```

**`T167`** -> `T167_narrator_b13_13.mp3`
```text
[conversational] He wanted to understand what the device could actually tell its operators.
```

**`T168`** -> `T168_narrator_b13_14.mp3`
```text
[measured] The account describes electronics, a battery and components designed to detect signals.
```

**`T169`** -> `T169_narrator_b13_15.mp3`
```text
[measured] Vietnamese veterans' accounts describe equipment intended to remain in place for extended periods.
```

**`T170`** -> `T170_narrator_b13_16.mp3`
```text
[conversational] An ear that never slept.
```

**`T171`** -> `T171_narrator_b13_17.mp3`
```text
[observant] Still... only an ear.
```

**`T172`** -> `T172_narrator_b13_18.mp3`
```text
[conversational] It could hear a noise.
```

**`T173`** -> `T173_narrator_b13_19.mp3`
```text
[thoughtfully] It couldn't see who made it.
```

### `B14` (`214` từ · `~88.3 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T163–T172 curious/measured; T173–T181 STRICT NO-HUMOR. T182–T186 hồi phục nhẹ, wit nhắm vào cách đọc dữ liệu, không ăn mừng cuộc ném bom.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 đầu beat, hạ hoặc cắt trước T173; 1.2s trước T183; không giả chuỗi máy phát/tuning/đợt bom.

**`T174`** -> `T174_narrator_b14_01.mp3`
```text
[intrigued] That difference between a signal and its meaning became important.
```

**`T175`** -> `T175_narrator_b14_02.mp3`
```text
[curious] Could the picture on the screen be misleading?
```

**`T176`** -> `T176_narrator_b14_03.mp3`
```text
[conversational] Tong discussed the problem with his commander.
```

**`T177`** -> `T177_narrator_b14_04.mp3`
```text
[measured] Vietnamese accounts describe an attempt to mislead the surveillance network using ordinary equipment.
```

**`T178`** -> `T178_narrator_b14_05.mp3`
```text
[conversational] The crucial point was whether the information would be interpreted correctly.
```

**`T179`** -> `T179_narrator_b14_06.mp3`
```text
[measured] The account describes a sustained effort to create misleading readings.
```

**`T180`** -> `T180_narrator_b14_07.mp3`
```text
[conversational] The system continued to receive signals.
```

**`T181`** -> `T181_narrator_b14_08.mp3`
```text
[conversational] Analysts still had to make sense of them.
```

**`T182`** -> `T182_narrator_b14_09.mp3`
```text
[conversational] And a signal was not proof of a truck.
```

**`T183`** -> `T183_narrator_b14_10.mp3`
```text
[measured] Meanwhile, the engineering unit continued its work on the supply network.
```

**`T184`** -> `T184_narrator_b14_11.mp3`
```text
[sober] Vietnamese accounts describe an air attack following the misleading readings.
```

**`T185`** -> `T185_narrator_b14_12.mp3`
```text
[sober] There was real destruction in the forest.
```

**`T186`** -> `T186_narrator_b14_13.mp3`
```text
[sober] For people living and working there, that destruction was a reality.
```

**`T187`** -> `T187_narrator_b14_14.mp3`
```text
[sober] Even inaccurate information could have serious consequences.
```

**`T188`** -> `T188_narrator_b14_15.mp3`
```text
[sober] And the people on the ground still had to live with them.
```

**`T189`** -> `T189_narrator_b14_16.mp3`
```text
[measured] The account says the attack did not hit the trucks it was meant to target.
```

**`T190`** -> `T190_narrator_b14_17.mp3`
```text
[conversational] So the distinction is important.
```

**`T191`** -> `T191_narrator_b14_18.mp3`
```text
[thoughtfully] A report is not the same thing as an observed outcome.
```

**`T192`** -> `T192_narrator_b14_19.mp3`
```text
[measured] The supply network nevertheless continued operating.
```

**`T193`** -> `T193_narrator_b14_20.mp3`
```text
[conversational] The account doesn't tell us precisely what every analyst in Thailand saw.
```

**`T194`** -> `T194_narrator_b14_21.mp3`
```text
[dryly] A very confident answer.
```

**`T195`** -> `T195_narrator_b14_22.mp3`
```text
[curious] To the right question?
```

**`T196`** -> `T196_narrator_b14_23.mp3`
```text
[dryly] Well, that's another story.
```

**`T197`** -> `T197_narrator_b14_24.mp3`
```text
[warmly] There's a familiar Vietnamese expression for turning someone else's advantage back on them.
```

### `B15` (`190` từ · `~78.4 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T187–T202 khách quan, không cười vào hủy hoại, cá chết hoặc nguy hiểm. T195/T196 đọc hai câu hoàn chỉnh; T203–T205 nhấn sự tương đồng hạn chế của nguồn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 biến thể trung tính; ambience nhẹ; không Foley bom, cá hoặc hiệu ứng mô phỏng cách đánh lừa.

**`T198`** -> `T198_narrator_b15_01.mp3`
```text
[conversational] Vietnamese accounts describe other episodes of misleading electronic surveillance.
```

**`T199`** -> `T199_narrator_b15_02.mp3`
```text
[conversational] The same broader problem kept returning: what did a signal really mean?
```

**`T200`** -> `T200_narrator_b15_03.mp3`
```text
[sober] Some accounts involve dangerous military deception, which carried serious risks.
```

**`T201`** -> `T201_narrator_b15_04.mp3`
```text
[observant] Others tell of an unexpected connection between bombing and the engineers' roadwork.
```

**`T202`** -> `T202_narrator_b15_05.mp3`
```text
[conversational] Road crews needed materials to repair damaged roads.
```

**`T203`** -> `T203_narrator_b15_06.mp3`
```text
[measured] Veterans' accounts describe using material left by the bombing.
```

**`T204`** -> `T204_narrator_b15_07.mp3`
```text
[sober] That was one of the grim ironies of the air campaign.
```

**`T205`** -> `T205_narrator_b15_08.mp3`
```text
[measured] Road crews kept working despite the destruction.
```

**`T206`** -> `T206_narrator_b15_09.mp3`
```text
[observant] One Vietnamese road engineer later described that irony in terms of American help with road construction.
```

**`T207`** -> `T207_narrator_b15_10.mp3`
```text
[sober] It was dark humor from someone describing the realities of war.
```

**`T208`** -> `T208_narrator_b15_11.mp3`
```text
[measured] Other unusual anecdotes survive in veterans' accounts, too.
```

**`T209`** -> `T209_narrator_b15_12.mp3`
```text
[thoughtfully] They capture how people tried to make sense of extraordinarily difficult conditions.
```

**`T210`** -> `T210_narrator_b15_13.mp3`
```text
[conversational] What about the chemical sensors we mentioned earlier?
```

**`T211`** -> `T211_narrator_b15_14.mp3`
```text
[measured] Vietnamese sources also describe attempts to mislead that part of the detection system.
```

**`T212`** -> `T212_narrator_b15_15.mp3`
```text
[conversational] And there is another interesting point: American sources discuss deception as well.
```

**`T213`** -> `T213_narrator_b15_16.mp3`
```text
[measured] An Air Force Association article later reported various forms of interference and misleading sensor readings.
```

**`T214`** -> `T214_narrator_b15_17.mp3`
```text
[conversational] Different perspectives.
```

**`T215`** -> `T215_narrator_b15_18.mp3`
```text
[conversational] Different records.
```

**`T216`** -> `T216_narrator_b15_19.mp3`
```text
[thoughtfully] But a shared problem: the sensors did not always tell the whole story.
```

### `B16` (`224` từ · `~92.4 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T206 hỏi, T207 deadpan; T211–T213 ngắt tự nhiên ở chart vs. reality. T214–T219 nghiêm túc về sai số/ước tính, không đọc thành kết quả xác nhận.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10, tick optional nếu có chart, không game scoreboard; 1.0s sau T217.

**`T217`** -> `T217_narrator_b16_01.mp3`
```text
[conversational] So what did the scoreboard look like from the American side?
```

**`T218`** -> `T218_narrator_b16_02.mp3`
```text
[dryly] If the graph were the whole story, fantastic.
```

**`T219`** -> `T219_narrator_b16_03.mp3`
```text
[conversational] Anyone who's worked in an office knows that a beautiful spreadsheet can be very reassuring.
```

**`T220`** -> `T220_narrator_b16_04.mp3`
```text
[dryly] Especially if you don't ask too many questions about where the numbers came from.
```

**`T221`** -> `T221_narrator_b16_05.mp3`
```text
[conversational] According to Seventh Air Force figures later cited in the Air Force Association journal, the dry season of nineteen sixty-eight to sixty-nine tallied roughly six thousand trucks destroyed or damaged.
```

**`T222`** -> `T222_narrator_b16_06.mp3`
```text
[measured] The next season jumped to ten thousand.
```

**`T223`** -> `T223_narrator_b16_07.mp3`
```text
[measured] Nineteen seventy to seventy-one hit twenty thousand.
```

**`T224`** -> `T224_narrator_b16_08.mp3`
```text
[dryly] Every year, a more impressive-looking chart.
```

**`T225`** -> `T225_narrator_b16_09.mp3`
```text
[curious] Reality?
```

**`T226`** -> `T226_narrator_b16_10.mp3`
```text
[dryly] Less cooperative.
```

**`T227`** -> `T227_narrator_b16_11.mp3`
```text
[conversational] Back in Washington, plenty of people stopped buying it.
```

**`T228`** -> `T228_narrator_b16_12.mp3`
```text
[measured] Senate investigators routinely knocked thirty percent off the Air Force's count.
```

**`T229`** -> `T229_narrator_b16_13.mp3`
```text
[measured] C-I-A and Defense Intelligence Agency analysts went much further — slicing off roughly seventy-five percent.
```

**`T230`** -> `T230_narrator_b16_14.mp3`
```text
[measured] That is a disagreement over estimates, not a count of verified outcomes.
```

**`T231`** -> `T231_narrator_b16_15.mp3`
```text
[measured] Vietnamese military press citing American analyses even pointed to stretches where total trucks claimed destroyed exceeded C-I-A estimates of how many North Vietnam even possessed.
```

**`T232`** -> `T232_narrator_b16_16.mp3`
```text
[measured] Later historians have argued North Vietnamese truck imports roughly tracked reported losses — though even those summaries admit correlation doesn't prove every tally was real.
```

**`T233`** -> `T233_narrator_b16_17.mp3`
```text
[conversational] Inside Nakhon Phanom, after all, the glowing worm was just a blip of light.
```

**`T234`** -> `T234_narrator_b16_18.mp3`
```text
[observant] A screen couldn't always tell an analyst what was behind a signal.
```

### `B17` (`130` từ · `~53.6 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T222–T224 tò mò trước quy mô; T225–T232 bình tĩnh, không hô hào trước bom đạn hay diễn tả thao tác đánh lừa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10 sang BGM-25 nhẹ; SFX-53 designed nếu hình cần, không âm tấn công.

**`T235`** -> `T235_narrator_b17_01.mp3`
```text
[conversational] Meanwhile, out on the ground, the trail didn't shrink.
```

**`T236`** -> `T236_narrator_b17_02.mp3`
```text
[conversational] It multiplied.
```

**`T237`** -> `T237_narrator_b17_03.mp3`
```text
[measured] American records themselves noted that at the height of the bombing, engineers were opening one to two new miles of road every single day — roughly one point six to over three kilometers.
```

**`T238`** -> `T238_narrator_b17_04.mp3`
```text
[measured] Damage in one part of the network did not mean the entire network stopped.
```

**`T239`** -> `T239_narrator_b17_05.mp3`
```text
[conversational] Road crews continued to adapt and rebuild.
```

**`T240`** -> `T240_narrator_b17_06.mp3`
```text
[measured] Trail Command developed an expanding road network, much of it difficult to observe from the air.
```

**`T241`** -> `T241_narrator_b17_07.mp3`
```text
[measured] Lieutenant General Dong Si Nguyen later recalled the challenges and adaptations of the network.
```

**`T242`** -> `T242_narrator_b17_08.mp3`
```text
[measured] Supply work continued.
```

**`T243`** -> `T243_narrator_b17_09.mp3`
```text
[measured] His account also describes attempts to mislead aerial observation.
```

**`T244`** -> `T244_narrator_b17_10.mp3`
```text
[conversational] What appeared to be happening from above could differ from conditions on the ground.
```

**`T245`** -> `T245_narrator_b17_11.mp3`
```text
[conversational] Once again, interpreting what people saw was the problem.
```

### `B18` (`166` từ · `~68.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T233–T238 nhịp khép lại; T239/T240 callback đối lập, đọc liền ý và không cười; T241 sober.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 giảm thành room tone; nếu hình máy tắt có thể dùng SFX-55/05 abstract nhỏ, 1.5s cuối beat.

**`T246`** -> `T246_narrator_b18_01.mp3`
```text
[measured] In March nineteen seventy-two, the last phase of Commando Hunt wrapped up — just as North Vietnam launched its massive nineteen seventy-two offensive across the South.
```

**`T247`** -> `T247_narrator_b18_02.mp3`
```text
[measured] More than three years of glowing charts hadn't stopped ammunition, fuel, or tens of thousands of troops from reaching the front.
```

**`T248`** -> `T248_narrator_b18_03.mp3`
```text
[measured] That same year, the smaller successor program replacing Batcat was canceled.
```

**`T249`** -> `T249_narrator_b18_04.mp3`
```text
[conversational] Igloo White faded out over the trail.
```

**`T250`** -> `T250_narrator_b18_05.mp3`
```text
[measured] After the Paris Peace Accords were signed in early nineteen seventy-three, the McNamara Line officially went dark.
```

**`T251`** -> `T251_narrator_b18_06.mp3`
```text
[reflective] The giant I-B-M mainframes at Nakhon Phanom were unbolted and flown back to the United States.
```

**`T252`** -> `T252_narrator_b18_07.mp3`
```text
[reflective] The building once hailed as the largest in Southeast Asia turned off its lights.
```

**`T253`** -> `T253_narrator_b18_08.mp3`
```text
[reflective] But the network out there was still part of the war's history.
```

**`T254`** -> `T254_narrator_b18_09.mp3`
```text
[sober] According to Vietnamese military press, across the war the trail absorbed nearly four million tons of bombs — yet still expanded into a network approaching twenty thousand kilometers, moving over a million tons of cargo and hundreds of thousands of troops south.
```

### `B19` (`137` từ · `~56.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T242–T250 đưa câu hỏi trở lại bằng giọng suy ngẫm chứ không lên lớp; T251–T253 STRICT NO-HUMOR, tôn trọng con người.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-22 tiết chế; 2.0s trước T251, không tiếng nổ hoặc hiệu ứng anh hùng hóa.

**`T255`** -> `T255_narrator_b19_01.mp3`
```text
[warmly] So back to where we started.
```

**`T256`** -> `T256_narrator_b19_02.mp3`
```text
[curious] How did a little transistor radio become part of the story of a billion-dollar electronic fence?
```

**`T257`** -> `T257_narrator_b19_03.mp3`
```text
[conversational] Because collecting information is different from understanding it.
```

**`T258`** -> `T258_narrator_b19_04.mp3`
```text
[conversational] It could measure vibration.
```

**`T259`** -> `T259_narrator_b19_05.mp3`
```text
[conversational] It could count blips.
```

**`T260`** -> `T260_narrator_b19_06.mp3`
```text
[conversational] It could process large amounts of information.
```

**`T261`** -> `T261_narrator_b19_07.mp3`
```text
[reflective] But analysts still had to decide what the information meant.
```

**`T262`** -> `T262_narrator_b19_08.mp3`
```text
[reflective] And the people on the ground were not passive objects on a screen.
```

**`T263`** -> `T263_narrator_b19_09.mp3`
```text
[reflective] They were adapting to a war that changed around them.
```

**`T264`** -> `T264_narrator_b19_10.mp3`
```text
[sober] As for Nguyen Ba Tong — he stayed on the trail.
```

**`T265`** -> `T265_narrator_b19_11.mp3`
```text
[sober] During the nineteen seventy-one Route Nine–Southern Laos campaign, he continued engineering work amid dangerous fighting.
```

**`T266`** -> `T266_narrator_b19_12.mp3`
```text
[measured] He was named a Hero of the Armed Forces that same year, and later rose to Major General and political commissar of the Twelfth Army Corps — the unit carrying the trail's legacy.
```

### `B20` (`111` từ · `~45.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** T254–T257 nhìn hiện vật và nối lại hook; T258 hỏi khán giả như bạn bè, T259 ấm, không CTA mẫu.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-11 + room tone nhẹ; không shutter/click mặc định; 3.0s cuối nếu cần end screen.

**`T267`** -> `T267_narrator_b20_01.mp3`
```text
[warmly] Today, if you walk into the Vietnam Military History Museum or the Ho Chi Minh Trail Museum, you can still see those tropical trees sitting quietly behind glass — just silent green metal tubes with fanned-out wires.
```

**`T268`** -> `T268_narrator_b20_02.mp3`
```text
[reflective] Looking at them, it's hard to picture them as the nervous system of one of the most expensive machines the United States brought to the war.
```

**`T269`** -> `T269_narrator_b20_03.mp3`
```text
[reflective] Think back to the story from U Bo.
```

**`T270`** -> `T270_narrator_b20_04.mp3`
```text
[reflective] A vast technological project, a very ordinary radio, and the difficult question of what a signal actually meant.
```

**`T271`** -> `T271_narrator_b20_05.mp3`
```text
[curious] When a machine gives us a very confident answer, how do we know it's right?
```

**`T272`** -> `T272_narrator_b20_06.mp3`
```text
[warmly] A familiar question, even today, isn't it?
```

---

## 5. Review handoff — v1.2 (`272` clips · `3226` từ · `~22:11.2`)
- T01..T259 giữ nguyên ID/file name; Lời đã sửa ở nhiều T-ID, 3051 từ cách trắng, ~20:59.0 VO thuần ở 145.4 WPM. Runtime thực phải cộng pause và nhịp nghe thực tế; không kéo TTS tới 24:46 cũ.
- 20 beat, 259 dòng manifest và 259 block TTS, text strip tag khớp nhau 1:1; không xác nhận đồng bộ nguồn 05 chưa có.
- Test trước khi gen toàn tập: B01, B05 T45–T50, B08 T78–T84, B06 T61–T65, B16 T206–T219, B20 T254–T259. Nghe cụm có/không [chuckles], chọn theo độ tự nhiên của Chuck Miller; không ép thông số.
- Giữ cấu hình voice/model ID, speed, stability, similarity, style và speaker boost kế thừa. Chưa xác minh model hỗ trợ tags/settings; không chạy TTS, chưa đo phút đọc/mix hoặc tiêu credit.
- Owner/AI production: đồng bộ lời sửa vào 05_SCRIPT.md, sửa chapter/cue tương ứng 06/06b/timeline và kiểm lại nguồn gốc các claim; giữ các T-ID và credit. Chỉ PASS sau duyệt của Owner.
