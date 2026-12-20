# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9 · Fast-Track)

- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20`
- **Trạng thái:** 🟡 Draft (Chưa gen TTS) — Đồng bộ `1:1` với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.0`, **`3602` từ cách trắng** / **`259` câu `T01..T259`**, ước lượng **`~24:46.4`** thoại thuần ở `145.4 WPM` đo thật từ `EP-06` `Chuck Miller · eleven_v4`).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, đồng bộ `1:1` với `§3b`/`§4`).

---

## 1. Phương án & Cấu hình Giọng đọc (Tham chiếu `EP-06`)

- [x] Giọng đọc AI (cấu hình kế thừa `EP-06`: **ElevenLabs `Chuck Miller · Eleven v4`** — *chỉ tạo audio sau khi Owner duyệt `05_SCRIPT.md` và chi phí credits*).
- [ ] Giọng đọc người thật / Owner tự thu (theo `D-127`).

| Thông số | Giá trị cấu hình đề xuất | Ghi chú |
| :--- | :--- | :--- |
| **Voice Name / ID** | `Chuck Miller` (`HIGUfNOdjuWQwwapnTRW`, mốc `EP-06`: `~145.4 WPM`) | Trầm ấm, tinh mắt, tự nhiên như người bạn kể chuyện lịch sử. |
| **Engine / Model** | **`Eleven v4`** (`English`, `1` câu = `1` file theo `D-212`) | Không dùng `<break>` SSML; allowlist tags giống `EP-06`. |
| **Speed (`WPM`)** | `0.95 – 1.0` (`~145–148 WPM` `basis=effective`) | Đọc rõ địa danh Việt Nam và mã kỹ thuật (`ADSID`, `EC-121`, `IBM 360/65`). |
| **Stability / Similarity / Style** | `Stability 0.55–0.65` · `Similarity 0.75–0.80` · `Style 0.10–0.20` · `Speaker Boost On` | Đồng nhất xuyên suốt trên `259` file rời `D-212`. |
| **Mastering đích** | `-14.0 LUFS (±1.0)` · `True Peak <= -1.0 dBTP` | Chuẩn `03_STYLE_GUIDE.md` §3.2. |

### 1b. AI Voice & Audio Direction Brief
> **Voice & Sonic Identity (`McNamara Electronic Fence — Long 16:9`):**
> Speak like a sharp, curious, slightly amused historian walking a friend through an absurd Cold War duel between billion-dollar electronics and jungle ingenuity. Let dry wit land cleanly on codename soup (`B05`), the drugstore pinball quote and dog-droppings sensor (`B08`), the airmail rock quarry (`B15`), and the inflated scoreboard (`B16`). Whenever the story enters `[STRICT NO-HUMOR ZONE]` (`B06` mines, `B09` Khe Sanh, `B11` early 1968 convoy strikes, `B19` March 1971 Route 9), drop all irony after a quiet breath and speak with calm, dignified restraint.

- **Thiết kế nhạc & hiệu ứng âm thanh đi kèm:** Xem chi tiết `4` lớp âm thanh, bảng phối `BGM/SFX` theo từng `SEQ-01..07` và `4` prompt SFX đặc thù cần tạo mới (`SFX-53..56`: rừng đêm Trường Sơn, đài bán dẫn dò sóng, ù máy tính `IBM 360`, máy phát điện nhỏ) tại [`06b_AUDIO_DESIGN.md`](06b_AUDIO_DESIGN.md).

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS (`05` / `05b`) | Gợi ý đọc & `/IPA/` | Lưu ý |
| :--- | :--- | :--- | :--- |
| `McNamara` | `McNamara` | `MAK-nuh-mar-uh` (`/ˈmæknəˌmærə/`) | Rõ âm `nar-uh`. |
| `Igloo White` / `Dye Marker` | `Igloo White` / `Dye Marker` | `IG-loo WYT` / `DY MAR-ker` | Tự nhiên, rõ phụ âm. |
| `ADSID` | `A-D-S-I-D` | `ay dee es eye dee` | Đọc từng chữ cái rõ gọn (`B06`). |
| `EC-121` / `Batcat` | `E-C-one-twenty-one` / `Batcat` | `ee see WUN TWEN-tee WUN` / `BAT-kat` | Tránh nuốt âm `t`. |
| `Nakhon Phanom` | `Nakhon Phanom` | `nah-KAWN pah-NAWM` | Căn cứ không quân Thái Lan (`B07`). |
| `IBM 360/65` | `I-B-M three-sixty, model sixty-five` | `eye bee em three SIKS-tee` | Tách rõ `360` và `65` (`B07`). |
| `Khe Sanh` | `Khe Sanh` | `KAY SAHN` | Không đọc thành `kee san` (`B09`). |
| `Truong Son` | `Truong Son` | `TROO-awng SUHN` | Nhẹ nhàng, dễ nghe với khán giả EN (`B10`). |
| `Nguyen Ba Tong` | `Nguyen Ba Tong` | `NWIN bah TAWNG` | Chắc giọng, nhất quán `B12` & `B19`. |
| `U Bo` | `U Bo` | `OO BAW` | Tên trọng điểm `4/1970` (`B12, B20`). |
| `Dong Si Nguyen` | `Dong Si Nguyen` | `DAWNG SEE NWIN` | Trung tướng Tư lệnh Trường Sơn (`B17`). |
| `Melvin Laird` / `Westmoreland` | `Melvin Laird` / `Westmoreland` | `MEL-vin LAIRD` / `WEST-mor-lund` | Tự nhiên chuẩn Mỹ (`B09`). |

---

## 3. Quy ước Điểm dừng & Allowlist Tag (`D-212`)

- **Allowlist `strip_voice_tags.py` (`Eleven v4` · `03_STYLE_GUIDE.md` §4.1):** `--allow="chuckles,conversational,curious,dryly,engaging,intrigued,lightly amused,measured,observant,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly"` (tuyệt đối cấm `[firmly]`, `[quietly]`, `[whisper]`, `[serious]` và mọi `BANNED_TAGS`).
- **Khoảng lặng tách ngoài file thu (`start` trên `timeline.json`):** `1.5 s` cold open đầu `B01`; `1.0 s` cuối `B02`; `0.8 s` deadpan `B05`; `1.5 s` trung tính trước mìn `B06`; `1.0 s` deadpan sau phân chó `B08`; `1.5 s` trung tính trước Khe Sanh `B09`; `1.5 s` thở chuyển sang Trường Sơn `B10`; **`2.0 s` trung tính đầu `B11`**; `1.0 s` trước lúc bổ đôi `B13`; `1.2 s` trước *not a single truck* `B14`; `1.0 s` sau *four claimed, one believed* `B16`; `1.5 s` cuối `B18`; **`2.0 s` trung tính trước 3/1971 `B19`**; `3.0 s` nhìn hiện vật bảo tàng cuối `B20`.

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | April nineteen seventy. | `T01_narrator_b01_01.mp3` |
| `T02` | `B01` | Narrator | Along the Ho Chi Minh Trail, American warplanes flew three straight bombing runs over a patch of jungle. | `T02_narrator_b01_02.mp3` |
| `T03` | `B01` | Narrator | Dead on target. | `T03_narrator_b01_03.mp3` |
| `T04` | `B01` | Narrator | Right on the coordinates. | `T04_narrator_b01_04.mp3` |
| `T05` | `B01` | Narrator | And they didn't hit a single truck. | `T05_narrator_b01_05.mp3` |
| `T06` | `B01` | Narrator | Not because the pilots missed, and not because someone fat-fingered a map. | `T06_narrator_b01_06.mp3` |
| `T07` | `B01` | Narrator | They bombed that empty patch of trees because America's billion-dollar electronic listening machine told them to. | `T07_narrator_b01_07.mp3` |
| `T08` | `B01` | Narrator | And the people feeding that machine exactly what it wanted to hear? | `T08_narrator_b01_08.mp3` |
| `T09` | `B01` | Narrator | A small Vietnamese engineering crew... with a transistor radio. | `T09_narrator_b01_09.mp3` |
| `T10` | `B02` | Narrator | That machine was the grand gamble of Defense Secretary Robert McNamara. | `T10_narrator_b02_01.mp3` |
| `T11` | `B02` | Narrator | Impatient with traditional bombing, he bet nearly a billion dollars a year on technology: around twenty thousand electronic sensors scattered across the jungle floor. | `T11_narrator_b02_02.mp3` |
| `T12` | `B02` | Narrator | Designed to hear rolling tires, pick up footsteps, even sniff ammonia from human urine. | `T12_narrator_b02_03.mp3` |
| `T13` | `B02` | Narrator | On paper, night and jungle canopy would never hide a convoy again. | `T13_narrator_b02_04.mp3` |
| `T14` | `B02` | Narrator | The Air Force's tally of trucks destroyed or damaged climbed every dry season — six thousand, then ten thousand, then twenty thousand. | `T14_narrator_b02_05.mp3` |
| `T15` | `B02` | Narrator | Yet season after season, the trucks kept rolling. | `T15_narrator_b02_06.mp3` |
| `T16` | `B02` | Narrator | And in nineteen seventy-three, the computers in Thailand were unplugged and shipped home. | `T16_narrator_b02_07.mp3` |
| `T17` | `B02` | Narrator | So how did a humble transistor radio end up giving orders to a billion-dollar machine? | `T17_narrator_b02_08.mp3` |
| `T18` | `B02` | Narrator | And why, under relentless bombing, did engineers on the trail sometimes hope the planes would hit a specific ridge of rock? | `T18_narrator_b02_09.mp3` |
| `T19` | `B02` | Narrator | Telling this from Vietnam, I want to walk you through both sides of that wire — the command room in Thailand, and the crews working in the dark beneath the trees. | `T19_narrator_b02_10.mp3` |
| `T20` | `B02` | Narrator | It starts in early nineteen sixty-six, with a law professor from Harvard. | `T20_narrator_b02_11.mp3` |
| `T21` | `B03` | Narrator | By early nineteen sixty-six, Operation Rolling Thunder — the bombing campaign against North Vietnam — had been running for almost a year. | `T21_narrator_b03_01.mp3` |
| `T22` | `B03` | Narrator | Thousands of sorties. | `T22_narrator_b03_02.mp3` |
| `T23` | `B03` | Narrator | Bridges, depots, and rail yards hit again and again. | `T23_narrator_b03_03.mp3` |
| `T24` | `B03` | Narrator | Still, men and supplies kept slipping south along the Ho Chi Minh Trail. | `T24_narrator_b03_04.mp3` |
| `T25` | `B03` | Narrator | Inside the Pentagon, McNamara was running out of patience. | `T25_narrator_b03_05.mp3` |
| `T26` | `B03` | Narrator | Before government, he had been president of the Ford Motor Company. | `T26_narrator_b03_06.mp3` |
| `T27` | `B03` | Narrator | He was famously a numbers man — convinced that if you could measure a problem, you could calculate it, and if you could calculate it, you could solve it. | `T27_narrator_b03_07.mp3` |
| `T28` | `B04` | Narrator | That January, a Harvard law professor named Roger Fisher pitched a blunt idea: if you can't knock out the road, build a wall across it — a barrier stretching roughly two hundred and fifty kilometers across Vietnam and Laos. | `T28_narrator_b04_01.mp3` |
| `T29` | `B04` | Narrator | The Joint Chiefs of Staff ran the math. | `T29_narrator_b04_02.mp3` |
| `T30` | `B04` | Narrator | Building and holding a physical wall with soldiers would take six or seven Army divisions, and maybe four years. | `T30_narrator_b04_03.mp3` |
| `T31` | `B04` | Narrator | Too slow. | `T31_narrator_b04_04.mp3` |
| `T32` | `B04` | Narrator | Too expensive. | `T32_narrator_b04_05.mp3` |
| `T33` | `B04` | Narrator | So McNamara tossed the question to science. | `T33_narrator_b04_06.mp3` |
| `T34` | `B04` | Narrator | That summer, a group of top American physicists and researchers — codenamed Jason — huddled together for weeks. | `T34_narrator_b04_07.mp3` |
| `T35` | `B04` | Narrator | On August thirtieth, they handed him two conclusions. | `T35_narrator_b04_08.mp3` |
| `T36` | `B04` | Narrator | First, bombing North Vietnam had no measurable, direct effect on its ability to supply the South. | `T36_narrator_b04_09.mp3` |
| `T37` | `B04` | Narrator | Second, a completely different kind of fence could go up in about a year. | `T37_narrator_b04_10.mp3` |
| `T38` | `B04` | Narrator | No six divisions needed. | `T38_narrator_b04_11.mp3` |
| `T39` | `B04` | Narrator | Just mines, aircraft, and electronic devices that knew how to listen. | `T39_narrator_b04_12.mp3` |
| `T40` | `B04` | Narrator | Picture thousands of mechanical ears dropped into the forest — ears that never sleep. | `T40_narrator_b04_13.mp3` |
| `T41` | `B04` | Narrator | A tire rolls past, boots crunch nearby, the ear phones home, and the bombers arrive. | `T41_narrator_b04_14.mp3` |
| `T42` | `B05` | Narrator | On September fifteenth, nineteen sixty-six, Army Lieutenant General Alfred Starbird took charge under a wonderfully dull cover name: the Defense Communications Planning Group. | `T42_narrator_b05_01.mp3` |
| `T43` | `B05` | Narrator | A month later, McNamara wrote President Johnson that the barrier would cost roughly a billion dollars to build. | `T43_narrator_b05_02.mp3` |
| `T44` | `B05` | Narrator | By January nineteen sixty-seven, the White House signed National Security Action Memorandum three-fifty-eight, bumping it to top national priority. | `T44_narrator_b05_03.mp3` |
| `T45` | `B05` | Narrator | Then came the codenames — Practice Nine, then Illinois City. | `T45_narrator_b05_04.mp3` |
| `T46` | `B05` | Narrator | Dye Marker for the physical stretch along the D-M-Z. | `T46_narrator_b05_05.mp3` |
| `T47` | `B05` | Narrator | Muscle Shoals for the stretch over Laos. | `T47_narrator_b05_06.mp3` |
| `T48` | `B05` | Narrator | Nothing says top secret quite like rebranding the folder every few months — which, if nothing else, kept the filing cabinet guessing. | `T48_narrator_b05_07.mp3` |
| `T49` | `B05` | Narrator | The name history actually kept was for the tech inside: Igloo White. | `T49_narrator_b05_08.mp3` |
| `T50` | `B05` | Narrator | The Vietnamese gave it something far simpler — the McNamara Electronic Fence. | `T50_narrator_b05_09.mp3` |
| `T51` | `B06` | Narrator | To understand how the fence actually worked, just picture three layers. | `T51_narrator_b06_01.mp3` |
| `T52` | `B06` | Narrator | Layer one sat on the ground: the sensors. | `T52_narrator_b06_02.mp3` |
| `T53` | `B06` | Narrator | They came in different shapes, from small acoustic bugs hanging on parachutes in the canopy to the workhorse of the whole system — an air-delivered seismic detector known as A-D-S-I-D. | `T53_narrator_b06_03.mp3` |
| `T54` | `B06` | Narrator | Nearly eighty centimeters long, over eleven kilos heavy. | `T54_narrator_b06_04.mp3` |
| `T55` | `B06` | Narrator | Dropped from the sky, its spike slammed into the dirt, leaving a bundle of antennas camouflaged like weeds. | `T55_narrator_b06_05.mp3` |
| `T56` | `B06` | Narrator | From a distance, it looked like a stubby young banana plant. | `T56_narrator_b06_06.mp3` |
| `T57` | `B06` | Narrator | Soldiers on the trail gave it a fitting nickname: the tropical tree. | `T57_narrator_b06_07.mp3` |
| `T58` | `B06` | Narrator | Alongside the listening spikes came chemical sniffers built to catch traces of ammonia in human urine. | `T58_narrator_b06_08.mp3` |
| `T59` | `B06` | Narrator | Later Vietnamese accounts described a single tropical tree picking up footsteps from twenty-five to thirty-five meters, and trucks from two hundred to three hundred. | `T59_narrator_b06_09.mp3` |
| `T60` | `B06` | Narrator | Aircraft dropped them in strings of five or six along a road. | `T60_narrator_b06_10.mp3` |
| `T61` | `B06` | Narrator | When a convoy rolled past, the sensors fired in order — turning sound and vibration into direction and speed. | `T61_narrator_b06_11.mp3` |
| `T62` | `B06` | Narrator | And to make sure those ears had something to hear, planes scattered millions of tiny mines around them. | `T62_narrator_b06_12.mp3` |
| `T63` | `B06` | Narrator | Some were scarcely bigger than a pill, built mostly to snap loudly enough to wake a nearby sensor. | `T63_narrator_b06_13.mp3` |
| `T64` | `B06` | Narrator | Others were strong enough to maim a person for life. | `T64_narrator_b06_14.mp3` |
| `T65` | `B06` | Narrator | According to People's Army newspaper figures, each tropical tree cost roughly two thousand dollars. | `T65_narrator_b06_15.mp3` |
| `T66` | `B07` | Narrator | That brings us to layer two, up in the sky. | `T66_narrator_b07_01.mp3` |
| `T67` | `B07` | Narrator | Those little sensors didn't have the radio muscle to shout across borders. | `T67_narrator_b07_02.mp3` |
| `T68` | `B07` | Narrator | So four-engine Air Force E-C-one-twenty-one aircraft — codenamed Batcat — flew slow circles overhead around the clock, eight hours a shift. | `T68_narrator_b07_03.mp3` |
| `T69` | `B07` | Narrator | Crammed with relay gear and seventeen or eighteen crew, their entire job was catching whispers from the jungle and passing them along. | `T69_narrator_b07_04.mp3` |
| `T70` | `B07` | Narrator | The first Batcat started flying shifts on November twenty-fifth, nineteen sixty-seven. | `T70_narrator_b07_05.mp3` |
| `T71` | `B07` | Narrator | Layer three was the brain, sitting in northeastern Thailand at Nakhon Phanom Air Base. | `T71_narrator_b07_06.mp3` |
| `T72` | `B07` | Narrator | Ground broke in July nineteen sixty-seven; before the year ended, it was up and running. | `T72_narrator_b07_07.mp3` |
| `T73` | `B07` | Narrator | American records called it the largest building in Southeast Asia at the time — roughly nineteen thousand square meters, according to Vietnamese military press. | `T73_narrator_b07_08.mp3` |
| `T74` | `B07` | Narrator | Inside the Infiltration Surveillance Center of Task Force Alpha worked about four hundred personnel, anchored by two of the most powerful computers of the era: I-B-M three-sixty, model sixty-five mainframes. | `T74_narrator_b07_09.mp3` |
| `T75` | `B07` | Narrator | Every moving signal on the trail lit up the screen like a glowing worm inching along a line. | `T75_narrator_b07_10.mp3` |
| `T76` | `B07` | Narrator | The computers calculated where that worm would be minutes later, radioed the coordinates to strike aircraft, and sent bombs down before the convoy even arrived. | `T76_narrator_b07_11.mp3` |
| `T77` | `B07` | Narrator | One Vietnamese defense history puts the whole loop — from twig snap to bomb run — at roughly five minutes. | `T77_narrator_b07_12.mp3` |
| `T78` | `B08` | Narrator | In nineteen seventy-one, an Air Force officer summed up the mood to the Armed Forces Journal with one memorable line: "We wired the Ho Chi Minh Trail like a drugstore pinball machine — and we plugged it in every night." Confidence ran so high that engineers tried all sorts of ideas. | `T78_narrator_b08_01.mp3` |
| `T79` | `B08` | Narrator | Engineers even built a sensor disguised as dog droppings, meant to sit right on the trail and blend in. | `T79_narrator_b08_02.mp3` |
| `T80` | `B08` | Narrator | Slight catch. | `T80_narrator_b08_03.mp3` |
| `T81` | `B08` | Narrator | Nobody checked if there were actually any dogs walking the Ho Chi Minh Trail. | `T81_narrator_b08_04.mp3` |
| `T82` | `B08` | Narrator | There weren't. | `T82_narrator_b08_05.mp3` |
| `T83` | `B08` | Narrator | Still, back in late nineteen sixty-seven, nobody was laughing. | `T83_narrator_b08_06.mp3` |
| `T84` | `B08` | Narrator | The machine was plugged in, and its first real test was about to begin. | `T84_narrator_b08_07.mp3` |
| `T85` | `B09` | Narrator | In the summer of nineteen sixty-seven, U.S. | `T85_narrator_b09_01.mp3` |
| `T86` | `B09` | Narrator | Marines began clearing earth and stringing wire for Dye Marker along the D-M-Z. | `T86_narrator_b09_02.mp3` |
| `T87` | `B09` | Narrator | At its western anchor sat Khe Sanh. | `T87_narrator_b09_03.mp3` |
| `T88` | `B09` | Narrator | When heavy fighting broke out around the base in January nineteen sixty-eight, sensors meant for the barrier were dropped around the perimeter instead. | `T88_narrator_b09_04.mp3` |
| `T89` | `B09` | Narrator | American accounts later credited them with helping warn defenders during weeks of siege. | `T89_narrator_b09_05.mp3` |
| `T90` | `B09` | Narrator | The physical wall along the D-M-Z, though, never got finished. | `T90_narrator_b09_06.mp3` |
| `T91` | `B09` | Narrator | On February twenty-ninth, nineteen sixty-eight, Robert McNamara stepped down as Defense Secretary. | `T91_narrator_b09_07.mp3` |
| `T92` | `B09` | Narrator | That summer, Marines dismantled and withdrew from Khe Sanh. | `T92_narrator_b09_08.mp3` |
| `T93` | `B09` | Narrator | In March nineteen sixty-nine, his successor, Melvin Laird, officially shelved the D-M-Z barrier, admitting it hadn't lived up to expectations. | `T93_narrator_b09_09.mp3` |
| `T94` | `B09` | Narrator | You might think the electronic war died right there. | `T94_narrator_b09_10.mp3` |
| `T95` | `B09` | Narrator | It didn't. | `T95_narrator_b09_11.mp3` |
| `T96` | `B09` | Narrator | The half running through Laos actually grew much bigger. | `T96_narrator_b09_12.mp3` |
| `T97` | `B09` | Narrator | On November first, nineteen sixty-eight, Washington halted bombing over North Vietnam. | `T97_narrator_b09_13.mp3` |
| `T98` | `B09` | Narrator | Hundreds of aircraft suddenly needed targets, and two weeks later, they pivoted onto the strip of southern Laos where the trail ran. | `T98_narrator_b09_14.mp3` |
| `T99` | `B09` | Narrator | The new campaign was called Commando Hunt — seven back-to-back phases spanning more than three years, rotating with the monsoon. | `T99_narrator_b09_15.mp3` |
| `T100` | `B09` | Narrator | Alongside the sensors came gunships like the A-C-one-thirty and A-C-one-nineteen-K, hunting trucks at night with forty-millimeter cannons circling overhead. | `T100_narrator_b09_16.mp3` |
| `T101` | `B09` | Narrator | By October nineteen sixty-nine, Army Chief of Staff William Westmoreland told a military audience that on the battlefield of the future, enemy forces could be located, tracked, and hit almost instantaneously by data links and automated fire control. | `T101_narrator_b09_17.mp3` |
| `T102` | `B09` | Narrator | He spoke as if the future had already arrived — right there on the Ho Chi Minh Trail. | `T102_narrator_b09_18.mp3` |
| `T103` | `B10` | Narrator | Now let's switch seats. | `T103_narrator_b10_01.mp3` |
| `T104` | `B10` | Narrator | Step out of that air-conditioned command building in Thailand, cross the Mekong River, and drop into the dark jungle along the Truong Son range. | `T104_narrator_b10_02.mp3` |
| `T105` | `B10` | Narrator | The supply network was born on May nineteenth, nineteen fifty-nine, when Group Five-Fifty-Nine was ordered to open a corridor from North to South. | `T105_narrator_b10_03.mp3` |
| `T106` | `B10` | Narrator | At first, it was just foot trails and porters. | `T106_narrator_b10_04.mp3` |
| `T107` | `B10` | Narrator | From nineteen sixty-one on, it shifted west across the ridge into Laos, widening into a sprawling web of truck roads. | `T107_narrator_b10_05.mp3` |
| `T108` | `B10` | Narrator | Soldiers along the trail lived by a simple rule: walk without leaving tracks, cook without smoke, speak without a sound. | `T108_narrator_b10_06.mp3` |
| `T109` | `B10` | Narrator | For years, that kept them hidden from eyes in the sky. | `T109_narrator_b10_07.mp3` |
| `T110` | `B10` | Narrator | Now, though, the sky wasn't just watching. | `T110_narrator_b10_08.mp3` |
| `T111` | `B10` | Narrator | It was listening. | `T111_narrator_b10_09.mp3` |
| `T112` | `B11` | Narrator | Picture driving a supply truck loaded with ammunition in early nineteen sixty-eight. | `T112_narrator_b11_01.mp3` |
| `T113` | `B11` | Narrator | Headlights blacked out. | `T113_narrator_b11_02.mp3` |
| `T114` | `B11` | Narrator | Only a dim blackout lamp brushing the mud beneath your bumper. | `T114_narrator_b11_03.mp3` |
| `T115` | `B11` | Narrator | You're trying to clear a choke point before sunrise. | `T115_narrator_b11_04.mp3` |
| `T116` | `B11` | Narrator | You hear planes, but you can't see them. | `T116_narrator_b11_05.mp3` |
| `T117` | `B11` | Narrator | What you don't know is that a few dozen meters away, a leafless green stick tucked in the brush just recorded your engine. | `T117_narrator_b11_06.mp3` |
| `T118` | `B11` | Narrator | Minutes later, bombs drop onto the very stretch of road ahead of you. | `T118_narrator_b11_07.mp3` |
| `T119` | `B11` | Narrator | According to later recollections by trail veterans in Vietnamese military press, those early months hit hard. | `T119_narrator_b11_08.mp3` |
| `T120` | `B11` | Narrator | Convoys were struck. | `T120_narrator_b11_09.mp3` |
| `T121` | `B11` | Narrator | Crews were killed or wounded by an informant nobody could spot. | `T121_narrator_b11_10.mp3` |
| `T122` | `B11` | Narrator | Because American planes dropped everything — demolition bombs, cluster munitions, delayed-action bombs, magnetic mines, leaflets — a plastic tube sticking out of the dirt barely registered. | `T122_narrator_b11_11.mp3` |
| `T123` | `B11` | Narrator | It didn't explode. | `T123_narrator_b11_12.mp3` |
| `T124` | `B11` | Narrator | It didn't burn. | `T124_narrator_b11_13.mp3` |
| `T125` | `B11` | Narrator | It just stood quietly and listened. | `T125_narrator_b11_14.mp3` |
| `T126` | `B11` | Narrator | Back in Nakhon Phanom, the glowing worms kept crawling across the screens every night, and every morning the reports grew thicker. | `T126_narrator_b11_15.mp3` |
| `T127` | `B11` | Narrator | Darkness had always been the trail's greatest ally. | `T127_narrator_b11_16.mp3` |
| `T128` | `B11` | Narrator | Canopy had always been its camouflage. | `T128_narrator_b11_17.mp3` |
| `T129` | `B11` | Narrator | Now, it looked like both had been stripped away. | `T129_narrator_b11_18.mp3` |
| `T130` | `B12` | Narrator | There was just one flaw the scientists of Jason and the officers in Thailand hadn't priced in. | `T130_narrator_b12_01.mp3` |
| `T131` | `B12` | Narrator | A microphone hears everything. | `T131_narrator_b12_02.mp3` |
| `T132` | `B12` | Narrator | It cannot tell what is real from what is staged. | `T132_narrator_b12_03.mp3` |
| `T133` | `B12` | Narrator | And one of the men who proved it was a young engineer raised in Lang Son named Nguyen Ba Tong. | `T133_narrator_b12_04.mp3` |
| `T134` | `B12` | Narrator | Born in nineteen forty-six, he left school after seventh grade to volunteer for an anti-aircraft unit. | `T134_narrator_b12_05.mp3` |
| `T135` | `B12` | Narrator | In nineteen sixty-eight, while marching south as infantry, his battalion was reassigned on the trail as the Second Battalion of the Ninety-Eighth Engineering Regiment, Group Five-Fifty-Nine. | `T135_narrator_b12_06.mp3` |
| `T136` | `B12` | Narrator | Their job was brutal and relentless: cut bypass roads, clear unexploded ordnance, fill craters, haul out the wounded, and guide trucks past choke points after dark. | `T136_narrator_b12_07.mp3` |
| `T137` | `B12` | Narrator | On April third, nineteen seventy — at a choke point called U Bo — American strike planes and B-fifty-twos hammered the area in three waves. | `T137_narrator_b12_08.mp3` |
| `T138` | `B12` | Narrator | Around five in the afternoon, two F-four Phantoms swept over and dropped four objects about two hundred meters from his unit's observation post. | `T138_narrator_b12_09.mp3` |
| `T139` | `B12` | Narrator | No explosion. | `T139_narrator_b12_10.mp3` |
| `T140` | `B12` | Narrator | Silence. | `T140_narrator_b12_11.mp3` |
| `T141` | `B12` | Narrator | Their platoon leader ordered a check — with one strict warning: leave every piece of metal behind. | `T141_narrator_b12_12.mp3` |
| `T142` | `B12` | Narrator | Whatever had just dropped could be a magnetic or delayed-action bomb. | `T142_narrator_b12_13.mp3` |
| `T143` | `B12` | Narrator | One knife, one iron shovel nearby, and it could blow. | `T143_narrator_b12_14.mp3` |
| `T144` | `B13` | Narrator | Tong and his squad crept out, following the drop line. | `T144_narrator_b13_01.mp3` |
| `T145` | `B13` | Narrator | No craters. | `T145_narrator_b13_02.mp3` |
| `T146` | `B13` | Narrator | No tail fins. | `T146_narrator_b13_03.mp3` |
| `T147` | `B13` | Narrator | Just shattered trunks from the afternoon raids. | `T147_narrator_b13_04.mp3` |
| `T148` | `B13` | Narrator | Then he spotted it: a strange, leafless green shaft standing upright, bristling with stiff wires like antennas. | `T148_narrator_b13_05.mp3` |
| `T149` | `B13` | Narrator | He had no idea what it was — only that no jungle grew one of those. | `T149_narrator_b13_06.mp3` |
| `T150` | `B13` | Narrator | He sent word back. | `T150_narrator_b13_07.mp3` |
| `T151` | `B13` | Narrator | The order came fast: those are tropical trees — find every single one and tie the antennas down so they can't pick up sound. | `T151_narrator_b13_08.mp3` |
| `T152` | `B13` | Narrator | Tong tore his own undershirt into strips and wrapped each antenna cluster tight. | `T152_narrator_b13_09.mp3` |
| `T153` | `B13` | Narrator | One, two, three, four. | `T153_narrator_b13_10.mp3` |
| `T154` | `B13` | Narrator | All four devices secured before seven that evening — just as the first truck of the night convoy groaned up the ridge. | `T154_narrator_b13_11.mp3` |
| `T155` | `B13` | Narrator | The next day, Tong did something daring. | `T155_narrator_b13_12.mp3` |
| `T156` | `B13` | Narrator | He split one of the tubes open to see what made it tick. | `T156_narrator_b13_13.mp3` |
| `T157` | `B13` | Narrator | Inside, as he later described it, were three layers of electronics encased in hard resin, a heavy battery pack, and a microphone wired to four antennas — one pointing straight up, three fanned out. | `T157_narrator_b13_14.mp3` |
| `T158` | `B13` | Narrator | Vietnamese veterans' press later listed that captured unit at roughly one point two meters tall, weighing nearly eight and a half kilos, with a battery good for over two months. | `T158_narrator_b13_15.mp3` |
| `T159` | `B13` | Narrator | An ear that never slept. | `T159_narrator_b13_16.mp3` |
| `T160` | `B13` | Narrator | Still... only an ear. | `T160_narrator_b13_17.mp3` |
| `T161` | `B13` | Narrator | It could hear a noise. | `T161_narrator_b13_18.mp3` |
| `T162` | `B13` | Narrator | It couldn't see who made it. | `T162_narrator_b13_19.mp3` |
| `T163` | `B14` | Narrator | And right there, an audacious thought clicked into place. | `T163_narrator_b14_01.mp3` |
| `T164` | `B14` | Narrator | If this ear only listens... why not tell it a story? | `T164_narrator_b14_02.mp3` |
| `T165` | `B14` | Narrator | Tong pitched the idea to his commander. | `T165_narrator_b14_03.mp3` |
| `T166` | `B14` | Narrator | They carried three of the captured sensors back to their original spots, unwound the cloth strips, and set them beside a small portable generator and a transistor radio. | `T166_narrator_b14_04.mp3` |
| `T167` | `B14` | Narrator | Then they waited. | `T167_narrator_b14_05.mp3` |
| `T168` | `B14` | Narrator | At seven each evening — right when real convoys started rolling — they fired up the generator and turned the radio on until ten. | `T168_narrator_b14_06.mp3` |
| `T169` | `B14` | Narrator | Night one. | `T169_narrator_b14_07.mp3` |
| `T170` | `B14` | Narrator | Night two. | `T170_narrator_b14_08.mp3` |
| `T171` | `B14` | Narrator | Night three. | `T171_narrator_b14_09.mp3` |
| `T172` | `B14` | Narrator | While those three American sensors dutifully beamed fake noise back to Thailand, the rest of the unit quietly carved a brand-new bypass road three hundred meters away. | `T172_narrator_b14_10.mp3` |
| `T173` | `B14` | Narrator | On day five, an O-V-ten spotter plane circled low and fired a smoke rocket right onto the sensors. | `T173_narrator_b14_11.mp3` |
| `T174` | `B14` | Narrator | Ten minutes later, four F-fours and F-one-oh-fives screamed in. | `T174_narrator_b14_12.mp3` |
| `T175` | `B14` | Narrator | High-explosive bombs, anti-personnel canisters, defoliation. | `T175_narrator_b14_13.mp3` |
| `T176` | `B14` | Narrator | Then a second wave. | `T176_narrator_b14_14.mp3` |
| `T177` | `B14` | Narrator | Then a third. | `T177_narrator_b14_15.mp3` |
| `T178` | `B14` | Narrator | Three full bombing raids hammered an empty patch of forest. | `T178_narrator_b14_16.mp3` |
| `T179` | `B14` | Narrator | No trucks. | `T179_narrator_b14_17.mp3` |
| `T180` | `B14` | Narrator | No soldiers. | `T180_narrator_b14_18.mp3` |
| `T181` | `B14` | Narrator | That night, the real convoy rolled quietly past, three hundred meters away. | `T181_narrator_b14_19.mp3` |
| `T182` | `B14` | Narrator | Back in Nakhon Phanom, the glowing worm blinked out right on schedule. | `T182_narrator_b14_20.mp3` |
| `T183` | `B14` | Narrator | Mission accomplished on paper. | `T183_narrator_b14_21.mp3` |
| `T184` | `B14` | Narrator | Down in the mud? | `T184_narrator_b14_22.mp3` |
| `T185` | `B14` | Narrator | They hadn't scratched a single truck. | `T185_narrator_b14_23.mp3` |
| `T186` | `B14` | Narrator | There's an old Vietnamese saying for a moment like that: using your opponent's own stick to hit them back. | `T186_narrator_b14_24.mp3` |
| `T187` | `B15` | Narrator | U Bo wasn't the only place it happened. | `T187_narrator_b15_01.mp3` |
| `T188` | `B15` | Narrator | Once crews across the trail figured out how the tropical tree worked, they started playing the billion-dollar system like an instrument. | `T188_narrator_b15_02.mp3` |
| `T189` | `B15` | Narrator | Sometimes they planted sensors near anti-aircraft batteries, made noise, and waited for strike planes to dive straight into a prepared trap. | `T189_narrator_b15_03.mp3` |
| `T190` | `B15` | Narrator | Even better — and this is the detail that makes historians grin — road crews desperately needed crushed rock to reinforce muddy stretches. | `T190_narrator_b15_04.mp3` |
| `T191` | `B15` | Narrator | In solid stone ridges, all they had were picks and shovels, and blasting charges risked giving away their position. | `T191_narrator_b15_05.mp3` |
| `T192` | `B15` | Narrator | So engineers simply carried a tropical tree up to the exact rocky cliff they wanted broken, unwrapped the antennas, and tied beside it a small engine, a radio... or sometimes even a live rat kept rustling around. | `T192_narrator_b15_06.mp3` |
| `T193` | `B15` | Narrator | A few hours later, U.S. bombers did the heavy excavation. | `T193_narrator_b15_07.mp3` |
| `T194` | `B15` | Narrator | Afterward, engineers and youth volunteers walked out and gathered fresh gravel for the road. | `T194_narrator_b15_08.mp3` |
| `T195` | `B15` | Narrator | One senior Vietnamese road engineer later joked about it as getting American help with road construction — basically outsourcing the excavation to the U.S. | `T195_narrator_b15_09.mp3` |
| `T196` | `B15` | Narrator | Air Force. | `T196_narrator_b15_10.mp3` |
| `T197` | `B15` | Narrator | Occasionally, a decoy lured bombs into a stretch of stream... and crews called the stunned fish dinner. | `T197_narrator_b15_11.mp3` |
| `T198` | `B15` | Narrator | That is why, bizarre as it sounds, there were afternoons under the bombs when trail crews genuinely hoped the jets would show up. | `T198_narrator_b15_12.mp3` |
| `T199` | `B15` | Narrator | And when they learned the chemical sniffers hunted ammonia in human urine? | `T199_narrator_b15_13.mp3` |
| `T200` | `B15` | Narrator | Word spread fast: use bottles and buckets, carry them well away from camp, and leave them in empty clearings, on rock ridges, or near gun pits. | `T200_narrator_b15_14.mp3` |
| `T201` | `B15` | Narrator | Remarkably, American sources noted the same game. | `T201_narrator_b15_15.mp3` |
| `T202` | `B15` | Narrator | An Air Force Association article later reported that North Vietnamese forces damaged sensors, spoofed readings, herded wildlife down trails, and even hung buckets of urine in trees to fool the people sniffers. | `T202_narrator_b15_16.mp3` |
| `T203` | `B15` | Narrator | Two sides. | `T203_narrator_b15_17.mp3` |
| `T204` | `B15` | Narrator | Two completely separate sets of records. | `T204_narrator_b15_18.mp3` |
| `T205` | `B15` | Narrator | Telling the exact same story. | `T205_narrator_b15_19.mp3` |
| `T206` | `B16` | Narrator | So what did the scoreboard look like from the American side? | `T206_narrator_b16_01.mp3` |
| `T207` | `B16` | Narrator | Honestly... fantastic. | `T207_narrator_b16_02.mp3` |
| `T208` | `B16` | Narrator | According to Seventh Air Force figures later cited in the Air Force Association journal, the dry season of nineteen sixty-eight to sixty-nine tallied roughly six thousand trucks destroyed or damaged. | `T208_narrator_b16_03.mp3` |
| `T209` | `B16` | Narrator | The next season jumped to ten thousand. | `T209_narrator_b16_04.mp3` |
| `T210` | `B16` | Narrator | Nineteen seventy to seventy-one hit twenty thousand. | `T210_narrator_b16_05.mp3` |
| `T211` | `B16` | Narrator | Every year, a prettier chart. | `T211_narrator_b16_06.mp3` |
| `T212` | `B16` | Narrator | Reality? | `T212_narrator_b16_07.mp3` |
| `T213` | `B16` | Narrator | Less cooperative. | `T213_narrator_b16_08.mp3` |
| `T214` | `B16` | Narrator | Back in Washington, plenty of people stopped buying it. | `T214_narrator_b16_09.mp3` |
| `T215` | `B16` | Narrator | Senate investigators routinely knocked thirty percent off the Air Force's count. | `T215_narrator_b16_10.mp3` |
| `T216` | `B16` | Narrator | C-I-A and Defense Intelligence Agency analysts went much further — slicing off roughly seventy-five percent. | `T216_narrator_b16_11.mp3` |
| `T217` | `B16` | Narrator | Four trucks claimed; one believed. | `T217_narrator_b16_12.mp3` |
| `T218` | `B16` | Narrator | Vietnamese military press citing American analyses even pointed to stretches where total trucks claimed destroyed exceeded C-I-A estimates of how many North Vietnam even possessed. | `T218_narrator_b16_13.mp3` |
| `T219` | `B16` | Narrator | Later historians have argued North Vietnamese truck imports roughly tracked reported losses — though even those summaries admit correlation doesn't prove every tally was real. | `T219_narrator_b16_14.mp3` |
| `T220` | `B16` | Narrator | Inside Nakhon Phanom, after all, the glowing worm was just a blip of light. | `T220_narrator_b16_15.mp3` |
| `T221` | `B16` | Narrator | It didn't wear a nametag telling anyone whether it was a convoy carrying shells... or a transistor radio running off a generator. | `T221_narrator_b16_16.mp3` |
| `T222` | `B17` | Narrator | Meanwhile, out on the ground, the trail didn't shrink. | `T222_narrator_b17_01.mp3` |
| `T223` | `B17` | Narrator | It multiplied. | `T223_narrator_b17_02.mp3` |
| `T224` | `B17` | Narrator | American records themselves noted that at the height of the bombing, engineers were opening one to two new miles of road every single day — roughly one point six to over three kilometers. | `T224_narrator_b17_03.mp3` |
| `T225` | `B17` | Narrator | Bomb one stretch, a bypass appeared. | `T225_narrator_b17_04.mp3` |
| `T226` | `B17` | Narrator | Expose an old road, a new one was already waiting. | `T226_narrator_b17_05.mp3` |
| `T227` | `B17` | Narrator | And quietly, Trail Command built something aerial eyes struggled to spot at all: the "closed road" network along the western Truong Son — routes cut completely beneath thick canopy, camouflaged tightly enough for trucks to roll in broad daylight. | `T227_narrator_b17_06.mp3` |
| `T228` | `B17` | Narrator | Lieutenant General Dong Si Nguyen, who commanded the trail, later recalled how they paired it with deception by nineteen seventy-two. | `T228_narrator_b17_07.mp3` |
| `T229` | `B17` | Narrator | Supply trucks ran by day under the trees. | `T229_narrator_b17_08.mp3` |
| `T230` | `B17` | Narrator | Meanwhile, on the exposed old roads at night, crews lined up car batteries wired to dim bulbs, spaced just like convoy blackout lamps. | `T230_narrator_b17_09.mp3` |
| `T231` | `B17` | Narrator | From above, it looked like a busy column heading south. | `T231_narrator_b17_10.mp3` |
| `T232` | `B17` | Narrator | Planes duly bombed the batteries. | `T232_narrator_b17_11.mp3` |
| `T233` | `B18` | Narrator | In March nineteen seventy-two, the last phase of Commando Hunt wrapped up — just as North Vietnam launched its massive nineteen seventy-two offensive across the South. | `T233_narrator_b18_01.mp3` |
| `T234` | `B18` | Narrator | More than three years of glowing charts hadn't stopped ammunition, fuel, or tens of thousands of troops from reaching the front. | `T234_narrator_b18_02.mp3` |
| `T235` | `B18` | Narrator | That same year, the smaller successor program replacing Batcat was canceled. | `T235_narrator_b18_03.mp3` |
| `T236` | `B18` | Narrator | Igloo White faded out over the trail. | `T236_narrator_b18_04.mp3` |
| `T237` | `B18` | Narrator | After the Paris Peace Accords were signed in early nineteen seventy-three, the McNamara Line officially went dark. | `T237_narrator_b18_05.mp3` |
| `T238` | `B18` | Narrator | The giant I-B-M mainframes at Nakhon Phanom were unbolted and flown back to the United States. | `T238_narrator_b18_06.mp3` |
| `T239` | `B18` | Narrator | The building once hailed as the largest in Southeast Asia turned off its lights. | `T239_narrator_b18_07.mp3` |
| `T240` | `B18` | Narrator | The road outside didn't. | `T240_narrator_b18_08.mp3` |
| `T241` | `B18` | Narrator | According to Vietnamese military press, across the war the trail absorbed nearly four million tons of bombs — yet still expanded into a network approaching twenty thousand kilometers, moving over a million tons of cargo and hundreds of thousands of troops south. | `T241_narrator_b18_09.mp3` |
| `T242` | `B19` | Narrator | So back to where we started. | `T242_narrator_b19_01.mp3` |
| `T243` | `B19` | Narrator | How did a roughly billion-dollar electronic fence end up taking orders from a transistor radio? | `T243_narrator_b19_02.mp3` |
| `T244` | `B19` | Narrator | Because it was built on a belief that everything in war can be measured, counted, and calculated. | `T244_narrator_b19_03.mp3` |
| `T245` | `B19` | Narrator | It could measure vibration. | `T245_narrator_b19_04.mp3` |
| `T246` | `B19` | Narrator | It could count blips. | `T246_narrator_b19_05.mp3` |
| `T247` | `B19` | Narrator | It could predict where a glowing worm might creep in five minutes. | `T247_narrator_b19_06.mp3` |
| `T248` | `B19` | Narrator | It couldn't measure an engineer willing to crack open a strange tube in the mud just to understand it. | `T248_narrator_b19_07.mp3` |
| `T249` | `B19` | Narrator | It couldn't calculate three nights of quiet patience beside a buzzing radio. | `T249_narrator_b19_08.mp3` |
| `T250` | `B19` | Narrator | And it never saw the new roads opening beneath its own ears. | `T250_narrator_b19_09.mp3` |
| `T251` | `B19` | Narrator | As for Nguyen Ba Tong — he stayed on the trail. | `T251_narrator_b19_10.mp3` |
| `T252` | `B19` | Narrator | In March nineteen seventy-one, during the fierce Route Nine–Southern Laos campaign, he hauled a pack of explosives up to blast a burning ammo truck off the road so the convoy behind could get through. | `T252_narrator_b19_11.mp3` |
| `T253` | `B19` | Narrator | He was named a Hero of the Armed Forces that same year, and later rose to Major General and political commissar of the Twelfth Army Corps — the unit carrying the trail's legacy. | `T253_narrator_b19_12.mp3` |
| `T254` | `B20` | Narrator | Today, if you walk into the Vietnam Military History Museum or the Ho Chi Minh Trail Museum, you can still see those tropical trees sitting quietly behind glass — just silent green metal tubes with fanned-out wires. | `T254_narrator_b20_01.mp3` |
| `T255` | `B20` | Narrator | Looking at them, it's hard to picture them as the nervous system of one of the most expensive machines the United States brought to the war. | `T255_narrator_b20_02.mp3` |
| `T256` | `B20` | Narrator | Next time you see one, picture an afternoon in April nineteen seventy at a choke point called U Bo. | `T256_narrator_b20_03.mp3` |
| `T257` | `B20` | Narrator | Nearly a billion dollars a year to hear every sound in the jungle... outsmarted by a little fake noise coming off a transistor radio. | `T257_narrator_b20_04.mp3` |
| `T258` | `B20` | Narrator | So what really decided a duel like that — the machine, or the minds trying to read each other across it? | `T258_narrator_b20_05.mp3` |
| `T259` | `B20` | Narrator | Let us know in the comments. | `T259_narrator_b20_06.mp3` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T259` · `AA-22`)

*(Tham chiếu định dạng `EP-06` `tanks-and-armored-vehicles-of-vietnam-war`: đúng `1` câu = `1` khung `` ```text `` riêng, kèm `Chỉ dẫn giọng AI / Diễn xuất` + `Âm thanh nền đi kèm` ngay đầu mỗi Beat, và chỉ dùng Audio Tags trong allowlist `03_STYLE_GUIDE.md` §4.1.)*

### `B01` (`84` từ · `~34.7 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở 1.5 s lạnh không lời; vào giọng sắc gọn, hé nghịch lý ở hai câu cuối với nét ngạc nhiên duyên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 (curious adventure) + SFX-14 (jet far) + SFX-19 (3 distant thuds) + SFX-17 (radio static) + SFX-54 (transistor tuning); giữ 1.5 s đầu trước T01.

**`T01`** -> `T01_narrator_b01_01.mp3`
```text
[engaging] April nineteen seventy.
```

**`T02`** -> `T02_narrator_b01_02.mp3`
```text
[conversational] Along the Ho Chi Minh Trail, American warplanes flew three straight bombing runs over a patch of jungle.
```

**`T03`** -> `T03_narrator_b01_03.mp3`
```text
[conversational] Dead on target.
```

**`T04`** -> `T04_narrator_b01_04.mp3`
```text
[conversational] Right on the coordinates.
```

**`T05`** -> `T05_narrator_b01_05.mp3`
```text
[conversational] And they didn't hit a single truck.
```

**`T06`** -> `T06_narrator_b01_06.mp3`
```text
[lightly amused] Not because the pilots missed, and not because someone fat-fingered a map.
```

**`T07`** -> `T07_narrator_b01_07.mp3`
```text
[conversational] They bombed that empty patch of trees because America's billion-dollar electronic listening machine told them to.
```

**`T08`** -> `T08_narrator_b01_08.mp3`
```text
[curious] And the people feeding that machine exactly what it wanted to hear?
```

**`T09`** -> `T09_narrator_b01_09.mp3`
```text
[conversational] A small Vietnamese engineering crew... with a transistor radio.
```

### `B02` (`183` từ · `~75.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Kể dồn nhịp khi nâng con số 6k -> 10k -> 20k, bật câu hỏi tò mò rõ chữ, hạ ấm ở câu định vị kể từ Việt Nam.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 nền nhẹ -16 dB + SFX-04 (tick đếm số liệu); rút nhạc 1.0 s cuối trước khi quay về năm 1966.

**`T10`** -> `T10_narrator_b02_01.mp3`
```text
[storytelling] That machine was the grand gamble of Defense Secretary Robert McNamara.
```

**`T11`** -> `T11_narrator_b02_02.mp3`
```text
[measured] Impatient with traditional bombing, he bet nearly a billion dollars a year on technology: around twenty thousand electronic sensors scattered across the jungle floor.
```

**`T12`** -> `T12_narrator_b02_03.mp3`
```text
[conversational] Designed to hear rolling tires, pick up footsteps, even sniff ammonia from human urine.
```

**`T13`** -> `T13_narrator_b02_04.mp3`
```text
[conversational] On paper, night and jungle canopy would never hide a convoy again.
```

**`T14`** -> `T14_narrator_b02_05.mp3`
```text
[measured] The Air Force's tally of trucks destroyed or damaged climbed every dry season — six thousand, then ten thousand, then twenty thousand.
```

**`T15`** -> `T15_narrator_b02_06.mp3`
```text
[conversational] Yet season after season, the trucks kept rolling.
```

**`T16`** -> `T16_narrator_b02_07.mp3`
```text
[measured] And in nineteen seventy-three, the computers in Thailand were unplugged and shipped home.
```

**`T17`** -> `T17_narrator_b02_08.mp3`
```text
[curious] So how did a humble transistor radio end up giving orders to a billion-dollar machine?
```

**`T18`** -> `T18_narrator_b02_09.mp3`
```text
[curious] And why, under relentless bombing, did engineers on the trail sometimes hope the planes would hit a specific ridge of rock?
```

**`T19`** -> `T19_narrator_b02_10.mp3`
```text
[warmly] Telling this from Vietnam, I want to walk you through both sides of that wire — the command room in Thailand, and the crews working in the dark beneath the trees.
```

**`T20`** -> `T20_narrator_b02_11.mp3`
```text
[measured] It starts in early nineteen sixty-six, with a law professor from Harvard.
```

### `B03` (`96` từ · `~39.6 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng kể chuyện khách quan, nhẹ nhàng giới thiệu McNamara như 'con người của những con số'.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 (light wit detective) lùi nền -18 dB + SFX-27 (teletype nhẹ) + SFX-28 (paper rustle).

**`T21`** -> `T21_narrator_b03_01.mp3`
```text
[storytelling] By early nineteen sixty-six, Operation Rolling Thunder — the bombing campaign against North Vietnam — had been running for almost a year.
```

**`T22`** -> `T22_narrator_b03_02.mp3`
```text
[measured] Thousands of sorties.
```

**`T23`** -> `T23_narrator_b03_03.mp3`
```text
[conversational] Bridges, depots, and rail yards hit again and again.
```

**`T24`** -> `T24_narrator_b03_04.mp3`
```text
[conversational] Still, men and supplies kept slipping south along the Ho Chi Minh Trail.
```

**`T25`** -> `T25_narrator_b03_05.mp3`
```text
[conversational] Inside the Pentagon, McNamara was running out of patience.
```

**`T26`** -> `T26_narrator_b03_06.mp3`
```text
[conversational] Before government, he had been president of the Ford Motor Company.
```

**`T27`** -> `T27_narrator_b03_07.mp3`
```text
[conversational] He was famously a numbers man — convinced that if you could measure a problem, you could calculate it, and if you could calculate it, you could solve it.
```

### `B04` (`177` từ · `~73.0 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Rõ phép tính sư đoàn vs. khoa học gia; nhấn sắc câu hình dung 'mechanical ears'.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 + SFX-46 (route draw DMZ ~250 km) + SFX-30 (key tap phép tính) + SFX-16 (ping khô ở 'mechanical ears').

**`T28`** -> `T28_narrator_b04_01.mp3`
```text
[storytelling] That January, a Harvard law professor named Roger Fisher pitched a blunt idea: if you can't knock out the road, build a wall across it — a barrier stretching roughly two hundred and fifty kilometers across Vietnam and Laos.
```

**`T29`** -> `T29_narrator_b04_02.mp3`
```text
[conversational] The Joint Chiefs of Staff ran the math.
```

**`T30`** -> `T30_narrator_b04_03.mp3`
```text
[conversational] Building and holding a physical wall with soldiers would take six or seven Army divisions, and maybe four years.
```

**`T31`** -> `T31_narrator_b04_04.mp3`
```text
[conversational] Too slow.
```

**`T32`** -> `T32_narrator_b04_05.mp3`
```text
[conversational] Too expensive.
```

**`T33`** -> `T33_narrator_b04_06.mp3`
```text
[conversational] So McNamara tossed the question to science.
```

**`T34`** -> `T34_narrator_b04_07.mp3`
```text
[conversational] That summer, a group of top American physicists and researchers — codenamed Jason — huddled together for weeks.
```

**`T35`** -> `T35_narrator_b04_08.mp3`
```text
[conversational] On August thirtieth, they handed him two conclusions.
```

**`T36`** -> `T36_narrator_b04_09.mp3`
```text
[conversational] First, bombing North Vietnam had no measurable, direct effect on its ability to supply the South.
```

**`T37`** -> `T37_narrator_b04_10.mp3`
```text
[conversational] Second, a completely different kind of fence could go up in about a year.
```

**`T38`** -> `T38_narrator_b04_11.mp3`
```text
[conversational] No six divisions needed.
```

**`T39`** -> `T39_narrator_b04_12.mp3`
```text
[conversational] Just mines, aircraft, and electronic devices that knew how to listen.
```

**`T40`** -> `T40_narrator_b04_13.mp3`
```text
[measured] Picture thousands of mechanical ears dropped into the forest — ears that never sleep.
```

**`T41`** -> `T41_narrator_b04_14.mp3`
```text
[conversational] A tire rolls past, boots crunch nearby, the ear phones home, and the bombers arrive.
```

### `B05` (`132` từ · `~54.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ nhịp mỉa mai nhẹ (dry wit) ở chuỗi đổi mật danh và câu 'kept the filing cabinet guessing'; nghỉ 0.8 s trước tên cuối.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 + SFX-04 (card tick mỗi mật danh) + SFX-28 (lật hồ sơ); deadpan 0.8 s trước 'McNamara Electronic Fence'.

**`T42`** -> `T42_narrator_b05_01.mp3`
```text
[lightly amused] On September fifteenth, nineteen sixty-six, Army Lieutenant General Alfred Starbird took charge under a wonderfully dull cover name: the Defense Communications Planning Group.
```

**`T43`** -> `T43_narrator_b05_02.mp3`
```text
[measured] A month later, McNamara wrote President Johnson that the barrier would cost roughly a billion dollars to build.
```

**`T44`** -> `T44_narrator_b05_03.mp3`
```text
[measured] By January nineteen sixty-seven, the White House signed National Security Action Memorandum three-fifty-eight, bumping it to top national priority.
```

**`T45`** -> `T45_narrator_b05_04.mp3`
```text
[conversational] Then came the codenames — Practice Nine, then Illinois City.
```

**`T46`** -> `T46_narrator_b05_05.mp3`
```text
[conversational] Dye Marker for the physical stretch along the D-M-Z.
```

**`T47`** -> `T47_narrator_b05_06.mp3`
```text
[conversational] Muscle Shoals for the stretch over Laos.
```

**`T48`** -> `T48_narrator_b05_07.mp3`
```text
[lightly amused] Nothing says top secret quite like rebranding the folder every few months — which, if nothing else, kept the filing cabinet guessing.
```

**`T49`** -> `T49_narrator_b05_08.mp3`
```text
[conversational] The name history actually kept was for the tech inside: Igloo White.
```

**`T50`** -> `T50_narrator_b05_09.mp3`
```text
[conversational] The Vietnamese gave it something far simpler — the McNamara Electronic Fence.
```

### `B06` (`229` từ · `~94.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giải thích rõ chức năng 'cây nhiệt đới' theo Function-First; CHUYỂN HẲN sang sober/measured ở đoạn mìn sát thương ([STRICT NO-HUMOR ZONE]).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 (industrial weight) + SFX-16 (sensor ping theo thứ tự); 1.5 s nhịp trung tính và hạ nhạc trước đoạn mìn sát thương.

**`T51`** -> `T51_narrator_b06_01.mp3`
```text
[storytelling] To understand how the fence actually worked, just picture three layers.
```

**`T52`** -> `T52_narrator_b06_02.mp3`
```text
[conversational] Layer one sat on the ground: the sensors.
```

**`T53`** -> `T53_narrator_b06_03.mp3`
```text
[conversational] They came in different shapes, from small acoustic bugs hanging on parachutes in the canopy to the workhorse of the whole system — an air-delivered seismic detector known as A-D-S-I-D.
```

**`T54`** -> `T54_narrator_b06_04.mp3`
```text
[observant] Nearly eighty centimeters long, over eleven kilos heavy.
```

**`T55`** -> `T55_narrator_b06_05.mp3`
```text
[conversational] Dropped from the sky, its spike slammed into the dirt, leaving a bundle of antennas camouflaged like weeds.
```

**`T56`** -> `T56_narrator_b06_06.mp3`
```text
[conversational] From a distance, it looked like a stubby young banana plant.
```

**`T57`** -> `T57_narrator_b06_07.mp3`
```text
[conversational] Soldiers on the trail gave it a fitting nickname: the tropical tree.
```

**`T58`** -> `T58_narrator_b06_08.mp3`
```text
[conversational] Alongside the listening spikes came chemical sniffers built to catch traces of ammonia in human urine.
```

**`T59`** -> `T59_narrator_b06_09.mp3`
```text
[observant] Later Vietnamese accounts described a single tropical tree picking up footsteps from twenty-five to thirty-five meters, and trucks from two hundred to three hundred.
```

**`T60`** -> `T60_narrator_b06_10.mp3`
```text
[conversational] Aircraft dropped them in strings of five or six along a road.
```

**`T61`** -> `T61_narrator_b06_11.mp3`
```text
[conversational] When a convoy rolled past, the sensors fired in order — turning sound and vibration into direction and speed.
```

**`T62`** -> `T62_narrator_b06_12.mp3`
```text
[observant] And to make sure those ears had something to hear, planes scattered millions of tiny mines around them.
```

**`T63`** -> `T63_narrator_b06_13.mp3`
```text
[conversational] Some were scarcely bigger than a pill, built mostly to snap loudly enough to wake a nearby sensor.
```

**`T64`** -> `T64_narrator_b06_14.mp3`
```text
[sober] Others were strong enough to maim a person for life.
```

**`T65`** -> `T65_narrator_b06_15.mp3`
```text
[observant] According to People's Army newspaper figures, each tropical tree cost roughly two thousand dollars.
```

### `B07` (`222` từ · `~91.6 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tạo cảm giác quy mô công nghiệp (Batcat trên trời, tòa nhà lớn nhất Đông Nam Á, IBM 360/65 và vòng lặp 5 phút).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 + SFX-14 (plane pass xa) + nền SFX-55 (IBM 360 hum) + SFX-11 (radar hum) + SFX-32 (clock tick 5 phút).

**`T66`** -> `T66_narrator_b07_01.mp3`
```text
[engaging] That brings us to layer two, up in the sky.
```

**`T67`** -> `T67_narrator_b07_02.mp3`
```text
[conversational] Those little sensors didn't have the radio muscle to shout across borders.
```

**`T68`** -> `T68_narrator_b07_03.mp3`
```text
[conversational] So four-engine Air Force E-C-one-twenty-one aircraft — codenamed Batcat — flew slow circles overhead around the clock, eight hours a shift.
```

**`T69`** -> `T69_narrator_b07_04.mp3`
```text
[conversational] Crammed with relay gear and seventeen or eighteen crew, their entire job was catching whispers from the jungle and passing them along.
```

**`T70`** -> `T70_narrator_b07_05.mp3`
```text
[measured] The first Batcat started flying shifts on November twenty-fifth, nineteen sixty-seven.
```

**`T71`** -> `T71_narrator_b07_06.mp3`
```text
[conversational] Layer three was the brain, sitting in northeastern Thailand at Nakhon Phanom Air Base.
```

**`T72`** -> `T72_narrator_b07_07.mp3`
```text
[measured] Ground broke in July nineteen sixty-seven; before the year ended, it was up and running.
```

**`T73`** -> `T73_narrator_b07_08.mp3`
```text
[measured] American records called it the largest building in Southeast Asia at the time — roughly nineteen thousand square meters, according to Vietnamese military press.
```

**`T74`** -> `T74_narrator_b07_09.mp3`
```text
[conversational] Inside the Infiltration Surveillance Center of Task Force Alpha worked about four hundred personnel, anchored by two of the most powerful computers of the era: I-B-M three-sixty, model sixty-five mainframes.
```

**`T75`** -> `T75_narrator_b07_10.mp3`
```text
[conversational] Every moving signal on the trail lit up the screen like a glowing worm inching along a line.
```

**`T76`** -> `T76_narrator_b07_11.mp3`
```text
[conversational] The computers calculated where that worm would be minutes later, radioed the coordinates to strike aircraft, and sent bombs down before the convoy even arrived.
```

**`T77`** -> `T77_narrator_b07_12.mp3`
```text
[conversational] One Vietnamese defense history puts the whole loop — from twig snap to bomb run — at roughly five minutes.
```

### `B08` (`111` từ · `~45.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Bật nét thích thú trước câu 'pinball machine', giữ deadpan tỉnh queo ở hai câu chốt không có chó.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 sáng nhẹ + NGẮT SẠCH nhạc 1.0 s deadpan ngay sau 'There weren't.' trước khi đổi tông sang cuối 1967.

**`T78`** -> `T78_narrator_b08_01.mp3`
```text
[lightly amused] In nineteen seventy-one, an Air Force officer summed up the mood to the Armed Forces Journal with one memorable line: "We wired the Ho Chi Minh Trail like a drugstore pinball machine — and we plugged it in every night." Confidence ran so high that engineers tried all sorts of ideas.
```

**`T79`** -> `T79_narrator_b08_02.mp3`
```text
[lightly amused] Engineers even built a sensor disguised as dog droppings, meant to sit right on the trail and blend in.
```

**`T80`** -> `T80_narrator_b08_03.mp3`
```text
[dryly] Slight catch.
```

**`T81`** -> `T81_narrator_b08_04.mp3`
```text
[conversational] Nobody checked if there were actually any dogs walking the Ho Chi Minh Trail.
```

**`T82`** -> `T82_narrator_b08_05.mp3`
```text
[dryly] There weren't.
```

**`T83`** -> `T83_narrator_b08_06.mp3`
```text
[measured] Still, back in late nineteen sixty-seven, nobody was laughing.
```

**`T84`** -> `T84_narrator_b08_07.mp3`
```text
[conversational] The machine was plugged in, and its first real test was about to begin.
```

### `B09` (`262` từ · `~108.1 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** 1.5 s trung tính điềm tĩnh trước Khe Sanh ([STRICT NO-HUMOR ZONE]); sau đó nâng nhịp dứt khoát khi chuyển sang Commando Hunt & Westmoreland.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** 1.5 s trung tính + SFX-45 (drone low) + SFX-51 (shutter Khe Sanh); sau đó nâng BGM-25 + SFX-14 (AC-130/119K).

**`T85`** -> `T85_narrator_b09_01.mp3`
```text
[storytelling] In the summer of nineteen sixty-seven, U.S.
```

**`T86`** -> `T86_narrator_b09_02.mp3`
```text
[conversational] Marines began clearing earth and stringing wire for Dye Marker along the D-M-Z.
```

**`T87`** -> `T87_narrator_b09_03.mp3`
```text
[measured] At its western anchor sat Khe Sanh.
```

**`T88`** -> `T88_narrator_b09_04.mp3`
```text
[sober] When heavy fighting broke out around the base in January nineteen sixty-eight, sensors meant for the barrier were dropped around the perimeter instead.
```

**`T89`** -> `T89_narrator_b09_05.mp3`
```text
[sober] American accounts later credited them with helping warn defenders during weeks of siege.
```

**`T90`** -> `T90_narrator_b09_06.mp3`
```text
[conversational] The physical wall along the D-M-Z, though, never got finished.
```

**`T91`** -> `T91_narrator_b09_07.mp3`
```text
[measured] On February twenty-ninth, nineteen sixty-eight, Robert McNamara stepped down as Defense Secretary.
```

**`T92`** -> `T92_narrator_b09_08.mp3`
```text
[measured] That summer, Marines dismantled and withdrew from Khe Sanh.
```

**`T93`** -> `T93_narrator_b09_09.mp3`
```text
[measured] In March nineteen sixty-nine, his successor, Melvin Laird, officially shelved the D-M-Z barrier, admitting it hadn't lived up to expectations.
```

**`T94`** -> `T94_narrator_b09_10.mp3`
```text
[conversational] You might think the electronic war died right there.
```

**`T95`** -> `T95_narrator_b09_11.mp3`
```text
[conversational] It didn't.
```

**`T96`** -> `T96_narrator_b09_12.mp3`
```text
[conversational] The half running through Laos actually grew much bigger.
```

**`T97`** -> `T97_narrator_b09_13.mp3`
```text
[measured] On November first, nineteen sixty-eight, Washington halted bombing over North Vietnam.
```

**`T98`** -> `T98_narrator_b09_14.mp3`
```text
[conversational] Hundreds of aircraft suddenly needed targets, and two weeks later, they pivoted onto the strip of southern Laos where the trail ran.
```

**`T99`** -> `T99_narrator_b09_15.mp3`
```text
[conversational] The new campaign was called Commando Hunt — seven back-to-back phases spanning more than three years, rotating with the monsoon.
```

**`T100`** -> `T100_narrator_b09_16.mp3`
```text
[measured] Alongside the sensors came gunships like the A-C-one-thirty and A-C-one-nineteen-K, hunting trucks at night with forty-millimeter cannons circling overhead.
```

**`T101`** -> `T101_narrator_b09_17.mp3`
```text
[measured] By October nineteen sixty-nine, Army Chief of Staff William Westmoreland told a military audience that on the battlefield of the future, enemy forces could be located, tracked, and hit almost instantaneously by data links and automated fire control.
```

**`T102`** -> `T102_narrator_b09_18.mp3`
```text
[conversational] He spoke as if the future had already arrived — right there on the Ho Chi Minh Trail.
```

### `B10` (`121` từ · `~49.9 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Thả chậm nhịp để khán giả bước qua sông Mekong sang rừng tối Trường Sơn; đọc câu thành ngữ bình tĩnh, giàu hình ảnh.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chuyển hẳn sang BGM-09 (tense build) + SFX-52 (air swell qua Mekong) + SFX-53 (rừng đêm Trường Sơn) + SFX-42 (wind).

**`T103`** -> `T103_narrator_b10_01.mp3`
```text
[engaging] Now let's switch seats.
```

**`T104`** -> `T104_narrator_b10_02.mp3`
```text
[conversational] Step out of that air-conditioned command building in Thailand, cross the Mekong River, and drop into the dark jungle along the Truong Son range.
```

**`T105`** -> `T105_narrator_b10_03.mp3`
```text
[measured] The supply network was born on May nineteenth, nineteen fifty-nine, when Group Five-Fifty-Nine was ordered to open a corridor from North to South.
```

**`T106`** -> `T106_narrator_b10_04.mp3`
```text
[conversational] At first, it was just foot trails and porters.
```

**`T107`** -> `T107_narrator_b10_05.mp3`
```text
[measured] From nineteen sixty-one on, it shifted west across the ridge into Laos, widening into a sprawling web of truck roads.
```

**`T108`** -> `T108_narrator_b10_06.mp3`
```text
[conversational] Soldiers along the trail lived by a simple rule: walk without leaving tracks, cook without smoke, speak without a sound.
```

**`T109`** -> `T109_narrator_b10_07.mp3`
```text
[conversational] For years, that kept them hidden from eyes in the sky.
```

**`T110`** -> `T110_narrator_b10_08.mp3`
```text
[conversational] Now, though, the sky wasn't just watching.
```

**`T111`** -> `T111_narrator_b10_09.mp3`
```text
[conversational] It was listening.
```

### `B11` (`191` từ · `~78.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** [STRICT NO-HUMOR ZONE] 2.0 s nhịp trung tính hoàn toàn đầu beat; giọng trầm tĩnh, chân thực, tôn trọng người lái xe trong đêm bom.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-09 hạ nền + SFX-53 (rừng đêm) + SFX-14 (plane pass xa) + SFX-50 (distant rumble); 0 hiệu ứng giật gân.

**`T112`** -> `T112_narrator_b11_01.mp3`
```text
[measured] Picture driving a supply truck loaded with ammunition in early nineteen sixty-eight.
```

**`T113`** -> `T113_narrator_b11_02.mp3`
```text
[measured] Headlights blacked out.
```

**`T114`** -> `T114_narrator_b11_03.mp3`
```text
[somber] Only a dim blackout lamp brushing the mud beneath your bumper.
```

**`T115`** -> `T115_narrator_b11_04.mp3`
```text
[somber] You're trying to clear a choke point before sunrise.
```

**`T116`** -> `T116_narrator_b11_05.mp3`
```text
[somber] You hear planes, but you can't see them.
```

**`T117`** -> `T117_narrator_b11_06.mp3`
```text
[somber] What you don't know is that a few dozen meters away, a leafless green stick tucked in the brush just recorded your engine.
```

**`T118`** -> `T118_narrator_b11_07.mp3`
```text
[measured] Minutes later, bombs drop onto the very stretch of road ahead of you.
```

**`T119`** -> `T119_narrator_b11_08.mp3`
```text
[sober] According to later recollections by trail veterans in Vietnamese military press, those early months hit hard.
```

**`T120`** -> `T120_narrator_b11_09.mp3`
```text
[measured] Convoys were struck.
```

**`T121`** -> `T121_narrator_b11_10.mp3`
```text
[sober] Crews were killed or wounded by an informant nobody could spot.
```

**`T122`** -> `T122_narrator_b11_11.mp3`
```text
[measured] Because American planes dropped everything — demolition bombs, cluster munitions, delayed-action bombs, magnetic mines, leaflets — a plastic tube sticking out of the dirt barely registered.
```

**`T123`** -> `T123_narrator_b11_12.mp3`
```text
[measured] It didn't explode.
```

**`T124`** -> `T124_narrator_b11_13.mp3`
```text
[measured] It didn't burn.
```

**`T125`** -> `T125_narrator_b11_14.mp3`
```text
[measured] It just stood quietly and listened.
```

**`T126`** -> `T126_narrator_b11_15.mp3`
```text
[measured] Back in Nakhon Phanom, the glowing worms kept crawling across the screens every night, and every morning the reports grew thicker.
```

**`T127`** -> `T127_narrator_b11_16.mp3`
```text
[measured] Darkness had always been the trail's greatest ally.
```

**`T128`** -> `T128_narrator_b11_17.mp3`
```text
[measured] Canopy had always been its camouflage.
```

**`T129`** -> `T129_narrator_b11_18.mp3`
```text
[measured] Now, it looked like both had been stripped away.
```

### `B12` (`208` từ · `~85.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Gần gũi khi giới thiệu Nguyễn Bá Tòng; tăng dần căng thẳng tới cảnh 2 chiếc F-4 thả 4 vật im lặng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 (curious adventure) + nền SFX-53 + SFX-14 (F-4 lướt nhanh) rồi LẶNG 1.0 s đúng chữ 'No explosion. Silence.'.

**`T130`** -> `T130_narrator_b12_01.mp3`
```text
[storytelling] There was just one flaw the scientists of Jason and the officers in Thailand hadn't priced in.
```

**`T131`** -> `T131_narrator_b12_02.mp3`
```text
[conversational] A microphone hears everything.
```

**`T132`** -> `T132_narrator_b12_03.mp3`
```text
[conversational] It cannot tell what is real from what is staged.
```

**`T133`** -> `T133_narrator_b12_04.mp3`
```text
[conversational] And one of the men who proved it was a young engineer raised in Lang Son named Nguyen Ba Tong.
```

**`T134`** -> `T134_narrator_b12_05.mp3`
```text
[measured] Born in nineteen forty-six, he left school after seventh grade to volunteer for an anti-aircraft unit.
```

**`T135`** -> `T135_narrator_b12_06.mp3`
```text
[measured] In nineteen sixty-eight, while marching south as infantry, his battalion was reassigned on the trail as the Second Battalion of the Ninety-Eighth Engineering Regiment, Group Five-Fifty-Nine.
```

**`T136`** -> `T136_narrator_b12_07.mp3`
```text
[sober] Their job was brutal and relentless: cut bypass roads, clear unexploded ordnance, fill craters, haul out the wounded, and guide trucks past choke points after dark.
```

**`T137`** -> `T137_narrator_b12_08.mp3`
```text
[measured] On April third, nineteen seventy — at a choke point called U Bo — American strike planes and B-fifty-twos hammered the area in three waves.
```

**`T138`** -> `T138_narrator_b12_09.mp3`
```text
[measured] Around five in the afternoon, two F-four Phantoms swept over and dropped four objects about two hundred meters from his unit's observation post.
```

**`T139`** -> `T139_narrator_b12_10.mp3`
```text
[conversational] No explosion.
```

**`T140`** -> `T140_narrator_b12_11.mp3`
```text
[conversational] Silence.
```

**`T141`** -> `T141_narrator_b12_12.mp3`
```text
[conversational] Their platoon leader ordered a check — with one strict warning: leave every piece of metal behind.
```

**`T142`** -> `T142_narrator_b12_13.mp3`
```text
[conversational] Whatever had just dropped could be a magnetic or delayed-action bomb.
```

**`T143`** -> `T143_narrator_b12_14.mp3`
```text
[conversational] One knife, one iron shovel nearby, and it could blow.
```

### `B13` (`226` từ · `~93.3 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hồi hộp gọn khi quấn ăng-ten, đổi sang tò mò sáng khi bổ đôi xem ruột thiết bị (nghỉ 1.0 s trước lúc mở).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-23 + SFX-28 (cloth wrap) + SFX-12 (hit low khi bổ đôi); giữ SFX-53 đêm rừng rất nhẹ.

**`T144`** -> `T144_narrator_b13_01.mp3`
```text
[storytelling] Tong and his squad crept out, following the drop line.
```

**`T145`** -> `T145_narrator_b13_02.mp3`
```text
[conversational] No craters.
```

**`T146`** -> `T146_narrator_b13_03.mp3`
```text
[conversational] No tail fins.
```

**`T147`** -> `T147_narrator_b13_04.mp3`
```text
[conversational] Just shattered trunks from the afternoon raids.
```

**`T148`** -> `T148_narrator_b13_05.mp3`
```text
[conversational] Then he spotted it: a strange, leafless green shaft standing upright, bristling with stiff wires like antennas.
```

**`T149`** -> `T149_narrator_b13_06.mp3`
```text
[conversational] He had no idea what it was — only that no jungle grew one of those.
```

**`T150`** -> `T150_narrator_b13_07.mp3`
```text
[conversational] He sent word back.
```

**`T151`** -> `T151_narrator_b13_08.mp3`
```text
[conversational] The order came fast: those are tropical trees — find every single one and tie the antennas down so they can't pick up sound.
```

**`T152`** -> `T152_narrator_b13_09.mp3`
```text
[conversational] Tong tore his own undershirt into strips and wrapped each antenna cluster tight.
```

**`T153`** -> `T153_narrator_b13_10.mp3`
```text
[conversational] One, two, three, four.
```

**`T154`** -> `T154_narrator_b13_11.mp3`
```text
[conversational] All four devices secured before seven that evening — just as the first truck of the night convoy groaned up the ridge.
```

**`T155`** -> `T155_narrator_b13_12.mp3`
```text
[conversational] The next day, Tong did something daring.
```

**`T156`** -> `T156_narrator_b13_13.mp3`
```text
[conversational] He split one of the tubes open to see what made it tick.
```

**`T157`** -> `T157_narrator_b13_14.mp3`
```text
[conversational] Inside, as he later described it, were three layers of electronics encased in hard resin, a heavy battery pack, and a microphone wired to four antennas — one pointing straight up, three fanned out.
```

**`T158`** -> `T158_narrator_b13_15.mp3`
```text
[observant] Vietnamese veterans' press later listed that captured unit at roughly one point two meters tall, weighing nearly eight and a half kilos, with a battery good for over two months.
```

**`T159`** -> `T159_narrator_b13_16.mp3`
```text
[conversational] An ear that never slept.
```

**`T160`** -> `T160_narrator_b13_17.mp3`
```text
[intrigued] Still... only an ear.
```

**`T161`** -> `T161_narrator_b13_18.mp3`
```text
[conversational] It could hear a noise.
```

**`T162`** -> `T162_narrator_b13_19.mp3`
```text
[intrigued] It couldn't see who made it.
```

### `B14` (`225` từ · `~92.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Cao trào đấu trí & payoff câu hỏi 1: đếm nhịp 'Night one / two / three', bung cảm xúc nhẹ ở câu chốt 'Mission accomplished on paper' + thành ngữ Việt.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 sáng rõ + SFX-56 (máy phát nhỏ) + SFX-54 (transistor radio bật) + SFX-14 (OV-10/F-4) + SFX-19 (3 đợt bom xa); 1.2 s trước 'not a single truck'.

**`T163`** -> `T163_narrator_b14_01.mp3`
```text
[intrigued] And right there, an audacious thought clicked into place.
```

**`T164`** -> `T164_narrator_b14_02.mp3`
```text
[curious] If this ear only listens... why not tell it a story?
```

**`T165`** -> `T165_narrator_b14_03.mp3`
```text
[conversational] Tong pitched the idea to his commander.
```

**`T166`** -> `T166_narrator_b14_04.mp3`
```text
[conversational] They carried three of the captured sensors back to their original spots, unwound the cloth strips, and set them beside a small portable generator and a transistor radio.
```

**`T167`** -> `T167_narrator_b14_05.mp3`
```text
[conversational] Then they waited.
```

**`T168`** -> `T168_narrator_b14_06.mp3`
```text
[conversational] At seven each evening — right when real convoys started rolling — they fired up the generator and turned the radio on until ten.
```

**`T169`** -> `T169_narrator_b14_07.mp3`
```text
[conversational] Night one.
```

**`T170`** -> `T170_narrator_b14_08.mp3`
```text
[conversational] Night two.
```

**`T171`** -> `T171_narrator_b14_09.mp3`
```text
[conversational] Night three.
```

**`T172`** -> `T172_narrator_b14_10.mp3`
```text
[measured] While those three American sensors dutifully beamed fake noise back to Thailand, the rest of the unit quietly carved a brand-new bypass road three hundred meters away.
```

**`T173`** -> `T173_narrator_b14_11.mp3`
```text
[conversational] On day five, an O-V-ten spotter plane circled low and fired a smoke rocket right onto the sensors.
```

**`T174`** -> `T174_narrator_b14_12.mp3`
```text
[conversational] Ten minutes later, four F-fours and F-one-oh-fives screamed in.
```

**`T175`** -> `T175_narrator_b14_13.mp3`
```text
[sober] High-explosive bombs, anti-personnel canisters, defoliation.
```

**`T176`** -> `T176_narrator_b14_14.mp3`
```text
[conversational] Then a second wave.
```

**`T177`** -> `T177_narrator_b14_15.mp3`
```text
[conversational] Then a third.
```

**`T178`** -> `T178_narrator_b14_16.mp3`
```text
[conversational] Three full bombing raids hammered an empty patch of forest.
```

**`T179`** -> `T179_narrator_b14_17.mp3`
```text
[conversational] No trucks.
```

**`T180`** -> `T180_narrator_b14_18.mp3`
```text
[conversational] No soldiers.
```

**`T181`** -> `T181_narrator_b14_19.mp3`
```text
[measured] That night, the real convoy rolled quietly past, three hundred meters away.
```

**`T182`** -> `T182_narrator_b14_20.mp3`
```text
[conversational] Back in Nakhon Phanom, the glowing worm blinked out right on schedule.
```

**`T183`** -> `T183_narrator_b14_21.mp3`
```text
[dryly] Mission accomplished on paper.
```

**`T184`** -> `T184_narrator_b14_22.mp3`
```text
[curious] Down in the mud?
```

**`T185`** -> `T185_narrator_b14_23.mp3`
```text
[lightly amused] They hadn't scratched a single truck.
```

**`T186`** -> `T186_narrator_b14_24.mp3`
```text
[warmly] There's an old Vietnamese saying for a moment like that: using your opponent's own stick to hit them back.
```

### `B15` (`309` từ · `~127.5 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng hóm tự nhiên, tinh mắt khi kể mẹo phá đá lấy đá rải đường, vớt cá suối và xô nước tiểu; chuyển khách quan ở đối chiếu nguồn Mỹ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-24 + SFX-54 + SFX-56 + SFX-19 (bom xa phá đá) + SFX-44 (stream vớt cá) + SFX-28 (trích Air Force Association).

**`T187`** -> `T187_narrator_b15_01.mp3`
```text
[engaging] U Bo wasn't the only place it happened.
```

**`T188`** -> `T188_narrator_b15_02.mp3`
```text
[conversational] Once crews across the trail figured out how the tropical tree worked, they started playing the billion-dollar system like an instrument.
```

**`T189`** -> `T189_narrator_b15_03.mp3`
```text
[dryly] Sometimes they planted sensors near anti-aircraft batteries, made noise, and waited for strike planes to dive straight into a prepared trap.
```

**`T190`** -> `T190_narrator_b15_04.mp3`
```text
[conversational] Even better — and this is the detail that makes historians grin — road crews desperately needed crushed rock to reinforce muddy stretches.
```

**`T191`** -> `T191_narrator_b15_05.mp3`
```text
[conversational] In solid stone ridges, all they had were picks and shovels, and blasting charges risked giving away their position.
```

**`T192`** -> `T192_narrator_b15_06.mp3`
```text
[conversational] So engineers simply carried a tropical tree up to the exact rocky cliff they wanted broken, unwrapped the antennas, and tied beside it a small engine, a radio... or sometimes even a live rat kept rustling around.
```

**`T193`** -> `T193_narrator_b15_07.mp3`
```text
[conversational] A few hours later, U.S. bombers did the heavy excavation.
```

**`T194`** -> `T194_narrator_b15_08.mp3`
```text
[conversational] Afterward, engineers and youth volunteers walked out and gathered fresh gravel for the road.
```

**`T195`** -> `T195_narrator_b15_09.mp3`
```text
[lightly amused] One senior Vietnamese road engineer later joked about it as getting American help with road construction — basically outsourcing the excavation to the U.S.
```

**`T196`** -> `T196_narrator_b15_10.mp3`
```text
[conversational] Air Force.
```

**`T197`** -> `T197_narrator_b15_11.mp3`
```text
[lightly amused] Occasionally, a decoy lured bombs into a stretch of stream... and crews called the stunned fish dinner.
```

**`T198`** -> `T198_narrator_b15_12.mp3`
```text
[conversational] That is why, bizarre as it sounds, there were afternoons under the bombs when trail crews genuinely hoped the jets would show up.
```

**`T199`** -> `T199_narrator_b15_13.mp3`
```text
[curious] And when they learned the chemical sniffers hunted ammonia in human urine?
```

**`T200`** -> `T200_narrator_b15_14.mp3`
```text
[conversational] Word spread fast: use bottles and buckets, carry them well away from camp, and leave them in empty clearings, on rock ridges, or near gun pits.
```

**`T201`** -> `T201_narrator_b15_15.mp3`
```text
[conversational] Remarkably, American sources noted the same game.
```

**`T202`** -> `T202_narrator_b15_16.mp3`
```text
[conversational] An Air Force Association article later reported that North Vietnamese forces damaged sensors, spoofed readings, herded wildlife down trails, and even hung buckets of urine in trees to fool the people sniffers.
```

**`T203`** -> `T203_narrator_b15_17.mp3`
```text
[warmly] Two sides.
```

**`T204`** -> `T204_narrator_b15_18.mp3`
```text
[conversational] Two completely separate sets of records.
```

**`T205`** -> `T205_narrator_b15_19.mp3`
```text
[conversational] Telling the exact same story.
```

### `B16` (`191` từ · `~78.8 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Deadpan sắc gọn ở 'Honestly... fantastic.' và 'Reality? Less cooperative.'; giữ tốc độ chắc khi đối chiếu CIA/DIA cắt 75%.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10 (office night) + SFX-04 (đếm cột 6k/10k/20k) + SFX-27 (report stack); 1.0 s deadpan sau 'Four trucks claimed; one believed.'.

**`T206`** -> `T206_narrator_b16_01.mp3`
```text
[curious] So what did the scoreboard look like from the American side?
```

**`T207`** -> `T207_narrator_b16_02.mp3`
```text
[dryly] Honestly... fantastic.
```

**`T208`** -> `T208_narrator_b16_03.mp3`
```text
[observant] According to Seventh Air Force figures later cited in the Air Force Association journal, the dry season of nineteen sixty-eight to sixty-nine tallied roughly six thousand trucks destroyed or damaged.
```

**`T209`** -> `T209_narrator_b16_04.mp3`
```text
[observant] The next season jumped to ten thousand.
```

**`T210`** -> `T210_narrator_b16_05.mp3`
```text
[observant] Nineteen seventy to seventy-one hit twenty thousand.
```

**`T211`** -> `T211_narrator_b16_06.mp3`
```text
[conversational] Every year, a prettier chart.
```

**`T212`** -> `T212_narrator_b16_07.mp3`
```text
[curious] Reality?
```

**`T213`** -> `T213_narrator_b16_08.mp3`
```text
[dryly] Less cooperative.
```

**`T214`** -> `T214_narrator_b16_09.mp3`
```text
[conversational] Back in Washington, plenty of people stopped buying it.
```

**`T215`** -> `T215_narrator_b16_10.mp3`
```text
[observant] Senate investigators routinely knocked thirty percent off the Air Force's count.
```

**`T216`** -> `T216_narrator_b16_11.mp3`
```text
[observant] C-I-A and Defense Intelligence Agency analysts went much further — slicing off roughly seventy-five percent.
```

**`T217`** -> `T217_narrator_b16_12.mp3`
```text
[conversational] Four trucks claimed; one believed.
```

**`T218`** -> `T218_narrator_b16_13.mp3`
```text
[conversational] Vietnamese military press citing American analyses even pointed to stretches where total trucks claimed destroyed exceeded C-I-A estimates of how many North Vietnam even possessed.
```

**`T219`** -> `T219_narrator_b16_14.mp3`
```text
[conversational] Later historians have argued North Vietnamese truck imports roughly tracked reported losses — though even those summaries admit correlation doesn't prove every tally was real.
```

**`T220`** -> `T220_narrator_b16_15.mp3`
```text
[conversational] Inside Nakhon Phanom, after all, the glowing worm was just a blip of light.
```

**`T221`** -> `T221_narrator_b16_16.mp3`
```text
[intrigued] It didn't wear a nametag telling anyone whether it was a convoy carrying shells... or a transistor radio running off a generator.
```

### `B17` (`165` từ · `~68.1 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Ngạc nhiên thích thú trước quy mô mạng đường kín & ắc quy giả đèn xe ban đêm của Tướng Đồng Sĩ Nguyên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10 chuyển nhẹ sang BGM-25 + SFX-46 (mở đường mới) + SFX-53 nhẹ + SFX-14/SFX-19 xa ở câu chốt.

**`T222`** -> `T222_narrator_b17_01.mp3`
```text
[storytelling] Meanwhile, out on the ground, the trail didn't shrink.
```

**`T223`** -> `T223_narrator_b17_02.mp3`
```text
[conversational] It multiplied.
```

**`T224`** -> `T224_narrator_b17_03.mp3`
```text
[measured] American records themselves noted that at the height of the bombing, engineers were opening one to two new miles of road every single day — roughly one point six to over three kilometers.
```

**`T225`** -> `T225_narrator_b17_04.mp3`
```text
[conversational] Bomb one stretch, a bypass appeared.
```

**`T226`** -> `T226_narrator_b17_05.mp3`
```text
[conversational] Expose an old road, a new one was already waiting.
```

**`T227`** -> `T227_narrator_b17_06.mp3`
```text
[conversational] And quietly, Trail Command built something aerial eyes struggled to spot at all: the "closed road" network along the western Truong Son — routes cut completely beneath thick canopy, camouflaged tightly enough for trucks to roll in broad daylight.
```

**`T228`** -> `T228_narrator_b17_07.mp3`
```text
[measured] Lieutenant General Dong Si Nguyen, who commanded the trail, later recalled how they paired it with deception by nineteen seventy-two.
```

**`T229`** -> `T229_narrator_b17_08.mp3`
```text
[conversational] Supply trucks ran by day under the trees.
```

**`T230`** -> `T230_narrator_b17_09.mp3`
```text
[dryly] Meanwhile, on the exposed old roads at night, crews lined up car batteries wired to dim bulbs, spaced just like convoy blackout lamps.
```

**`T231`** -> `T231_narrator_b17_10.mp3`
```text
[conversational] From above, it looked like a busy column heading south.
```

**`T232`** -> `T232_narrator_b17_11.mp3`
```text
[dryly] Planes duly bombed the batteries.
```

### `B18` (`158` từ · `~65.2 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Điềm tĩnh, khép lại thời kỳ 1972–1973; hạ giọng ấm dần khi tòa nhà lớn nhất Đông Nam Á tắt đèn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-25 hạ dần về SFX-55 nhẹ -> SFX-05 (tắt đèn IBM 1973) -> 1.5 s lặng SFX-25.

**`T233`** -> `T233_narrator_b18_01.mp3`
```text
[storytelling] In March nineteen seventy-two, the last phase of Commando Hunt wrapped up — just as North Vietnam launched its massive nineteen seventy-two offensive across the South.
```

**`T234`** -> `T234_narrator_b18_02.mp3`
```text
[measured] More than three years of glowing charts hadn't stopped ammunition, fuel, or tens of thousands of troops from reaching the front.
```

**`T235`** -> `T235_narrator_b18_03.mp3`
```text
[conversational] That same year, the smaller successor program replacing Batcat was canceled.
```

**`T236`** -> `T236_narrator_b18_04.mp3`
```text
[conversational] Igloo White faded out over the trail.
```

**`T237`** -> `T237_narrator_b18_05.mp3`
```text
[measured] After the Paris Peace Accords were signed in early nineteen seventy-three, the McNamara Line officially went dark.
```

**`T238`** -> `T238_narrator_b18_06.mp3`
```text
[conversational] The giant I-B-M mainframes at Nakhon Phanom were unbolted and flown back to the United States.
```

**`T239`** -> `T239_narrator_b18_07.mp3`
```text
[conversational] The building once hailed as the largest in Southeast Asia turned off its lights.
```

**`T240`** -> `T240_narrator_b18_08.mp3`
```text
[conversational] The road outside didn't.
```

**`T241`** -> `T241_narrator_b18_09.mp3`
```text
[sober] According to Vietnamese military press, across the war the trail absorbed nearly four million tons of bombs — yet still expanded into a network approaching twenty thousand kilometers, moving over a million tons of cargo and hundreds of thousands of troops south.
```

### `B19` (`179` từ · `~73.9 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tổng kết bình tĩnh, sâu sắc 2 câu hỏi đầu phim; CHÈN 2.0 s TRUNG TÍNH trước tháng 3/1971 ([STRICT NO-HUMOR ZONE]), đọc trang trọng tôn kính.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-22 (solemn strings) lắng sâu; 2.0 s trung tính trước 3/1971, không tiếng nổ giật gân.

**`T242`** -> `T242_narrator_b19_01.mp3`
```text
[warmly] So back to where we started.
```

**`T243`** -> `T243_narrator_b19_02.mp3`
```text
[curious] How did a roughly billion-dollar electronic fence end up taking orders from a transistor radio?
```

**`T244`** -> `T244_narrator_b19_03.mp3`
```text
[conversational] Because it was built on a belief that everything in war can be measured, counted, and calculated.
```

**`T245`** -> `T245_narrator_b19_04.mp3`
```text
[conversational] It could measure vibration.
```

**`T246`** -> `T246_narrator_b19_05.mp3`
```text
[conversational] It could count blips.
```

**`T247`** -> `T247_narrator_b19_06.mp3`
```text
[conversational] It could predict where a glowing worm might creep in five minutes.
```

**`T248`** -> `T248_narrator_b19_07.mp3`
```text
[conversational] It couldn't measure an engineer willing to crack open a strange tube in the mud just to understand it.
```

**`T249`** -> `T249_narrator_b19_08.mp3`
```text
[conversational] It couldn't calculate three nights of quiet patience beside a buzzing radio.
```

**`T250`** -> `T250_narrator_b19_09.mp3`
```text
[conversational] And it never saw the new roads opening beneath its own ears.
```

**`T251`** -> `T251_narrator_b19_10.mp3`
```text
[conversational] As for Nguyen Ba Tong — he stayed on the trail.
```

**`T252`** -> `T252_narrator_b19_11.mp3`
```text
[sober] In March nineteen seventy-one, during the fierce Route Nine–Southern Laos campaign, he hauled a pack of explosives up to blast a burning ammo truck off the road so the convoy behind could get through.
```

**`T253`** -> `T253_narrator_b19_12.mp3`
```text
[solemnly] He was named a Hero of the Armed Forces that same year, and later rose to Major General and political commissar of the Twelfth Army Corps — the unit carrying the trail's legacy.
```

### `B20` (`133` từ · `~54.9 s` @145.4 WPM)
- **Chỉ dẫn giọng AI / Diễn xuất:** Ấm áp, dư âm nhẹ trước tủ kính bảo tàng; mở câu hỏi kết tự nhiên mời khán giả bình luận.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-11 (reflective end) + SFX-25 (museum quiet) + SFX-51 (shutter nhẹ) + SFX-05 (khép thẻ); giữ 3.0 s cuối sang Selected Sources / End Screen.

**`T254`** -> `T254_narrator_b20_01.mp3`
```text
[reflective] Today, if you walk into the Vietnam Military History Museum or the Ho Chi Minh Trail Museum, you can still see those tropical trees sitting quietly behind glass — just silent green metal tubes with fanned-out wires.
```

**`T255`** -> `T255_narrator_b20_02.mp3`
```text
[reflective] Looking at them, it's hard to picture them as the nervous system of one of the most expensive machines the United States brought to the war.
```

**`T256`** -> `T256_narrator_b20_03.mp3`
```text
[reflective] Next time you see one, picture an afternoon in April nineteen seventy at a choke point called U Bo.
```

**`T257`** -> `T257_narrator_b20_04.mp3`
```text
[reflective] Nearly a billion dollars a year to hear every sound in the jungle... outsmarted by a little fake noise coming off a transistor radio.
```

**`T258`** -> `T258_narrator_b20_05.mp3`
```text
[warmly] So what really decided a duel like that — the machine, or the minds trying to read each other across it?
```

**`T259`** -> `T259_narrator_b20_06.mp3`
```text
[warmly] Let us know in the comments.
```
