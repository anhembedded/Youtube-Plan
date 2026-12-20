# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9 · Fast-Track)

- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20`
- **Trạng thái:** 🟡 Draft `v1.8` — Re-segmented `1:1` từ [`05_SCRIPT.md`](05_SCRIPT.md) `v1.8` (*Entertainment-First / Preserve Creative Value Pass*); **`2614` từ / `239` clip `T01..T239`** (`53` có tag / `186` không tag, `22%` tag ratio); `~18:00.7` VO thuần @`145.4 WPM` (mốc tạm *Chuck Miller*, chưa đo `Michael Tran`). QG-5/HG OPEN.
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`v1.8` — **đủ `2` CTA**: Early Soft CTA trong `B02` + Closing CTA trong `B22`; `B21` bỏ qua để truy vết).

---

## 0. Hợp đồng Diễn xuất & Bảo toàn Giá trị Giải trí (`v1.8`)

- **Preserve Entertainment Value (`QUALITY_GATES §2b.3`):** Giữ nguyên độ duyên, nhịp đối lập, dry wit (`B05` filing cabinet, `B07` computer office, `B08` pinball/dog droppings, `B13` museum label, `B16` spreadsheet) và góc nhìn Việt Nam xuyên suốt `B02`, `B05`, `B10`, `B12`, `B13`, `B14`, `B17`, `B19`. Không chèn disclaimer lặp trong VO.
- **Performance-First, Audio Tags Second:** Audio Tags là chỉ đạo diễn xuất tùy chọn (`22%` câu có tag), không phải nhãn cảm xúc bắt buộc. Cho phép câu không tag, tag đầu câu và tag tự nhiên bằng tiếng Anh. `0` `BANNED_TAGS`.
- **Sentence-Level Production, Paragraph-Level Performance (`D-212`):** Một câu/nhịp chủ ý = một file `.mp3`. Khi gen hoặc nghe duyệt, kiểm cụm `3–6` câu liên tiếp để giữ mạch năng lượng; truyền `previous_text` / `next_text` nếu model/endpoint thực tế hỗ trợ (không nhúng context vào lời nói).
- **Strict `NO-HUMOR ZONE`:** `B09`, `B11`, `B19` giữ giọng điềm tĩnh, nhân văn (`[calm, measured]`, `[sober]`, `[warmly]`, `[reflective]`).
- **Lằn ranh chi phí:** Chưa chạy batch TTS; chỉ tiêu credits sau khi Owner duyệt `v1.8` và nghe audition.

---

## 1. Phương án & Cấu hình Giọng đọc (Owner chốt `2026-12-20`)

- [x] Giọng đọc AI: **`Michael Tran Vietnamese-American Voice` (`EliyIyR0jlrh5WJTn4Vz`) · `Eleven v4`** (chính). Dự phòng: **`Viet Doan` (`tbLKqwAlNrjiwWmLpxI7`)**.
- [ ] Giọng đọc người thật / Owner tự thu (theo `D-127`).

| Thông số | Giá trị cấu hình | Ghi chú |
| :--- | :--- | :--- |
| **Voice Name / ID (Chính)** | **`Michael Tran Vietnamese-American Voice`** (`EliyIyR0jlrh5WJTn4Vz`) | Nam Việt–Mỹ, Owner chọn từ bản audition `01_michael-tran_test1_hook-drywit-chuckles.mp3`. |
| **Voice Dự phòng (*Optional*)** | `Viet Doan` (`tbLKqwAlNrjiwWmLpxI7`) | Nam 30s, Việt–Anh trầm tĩnh. |
| **Engine / Model** | **`Eleven v4`** (English, 1 file / T-ID theo `D-212`) | Không dùng SSML `<break>`. Không mặc định gửi `Speed`, `Style`, `Speaker Boost` khi chưa xác nhận hỗ trợ trên v4. |
| **Mốc WPM tham chiếu** | `~145.4 WPM` (*Chuck Miller* `EP-06`) | Thời lượng thật bắt buộc đo từ take `Michael Tran`. |
| **Mastering đích** | `-14.0 LUFS (±1.0)` · `True Peak <= -1.0 dBTP` | Chuẩn `03_STYLE_GUIDE.md` §3.2. |

---

## 2. Từ điển Phiên âm & Audition Việt ngữ (`[RULE-05-PRONUNCIATION]`)

| Tên / Cụm từ | Dạng ghi TTS | Gợi ý đọc / `/IPA/` | Beat |
| :--- | :--- | :--- | :--- |
| `McNamara` | `McNamara` | `MAK-nuh-mar-uh` (`/ˈmæknəˌmærə/`) | `B02–B05, B09` |
| `Igloo White` / `Dye Marker` | `Igloo White` / `Dye Marker` | `IG-loo WYT` / `DY MAR-ker` | `B05, B07, B16` |
| `Nakhon Phanom` | `Nakhon Phanom` | `nah-KAWN pah-NAWM` | `B07` |
| `IBM System 360 Model 65` | (dùng nguyên lời trong `05`) | Kiểm phát âm số `360 / 65` | `B07` |
| `Khe Sanh` | `Khe Sanh` | `KAY SAHN` | `B09` |
| `Commando Hunt` | `Commando Hunt` | chuẩn Anh Mỹ | `B09, B18` |
| `Trường Sơn` | `Trường Sơn` | audition riêng với `Michael Tran` | `B02, B10, B12, B13, B15, B17, B19, B20` |
| `Nguyễn Bá Tòng` | `Nguyễn Bá Tòng` | audition riêng với `Michael Tran` | `B01, B11, B12, B14, B19` |
| `U Bò` | `U Bò` | audition riêng với `Michael Tran` | `B12` |
| `hàng rào điện tử McNamara` | `hàng rào điện tử McNamara` | audition riêng với `Michael Tran` | `B05` |
| `cây nhiệt đới` | `cây nhiệt đới` | audition riêng với `Michael Tran` | `B06` |
| `chiến công` | `chiến công` | audition riêng với `Michael Tran` | `B12` |
| `gậy ông đập lưng ông` | `gậy ông đập lưng ông` | audition riêng với `Michael Tran` | `B14` |
| `Đồng Sĩ Nguyên` | `Đồng Sĩ Nguyên` | audition riêng với `Michael Tran` | `B17` |
| `Cựu chiến binh Việt Nam` | `Cựu chiến binh Việt Nam` | audition riêng với `Michael Tran` | `B14` |

---

## 3. Quy ước Điểm dừng & Đồng bộ (`D-212`)

- **Không chồng khoảng lặng:** Mọi hold (`0.8s..3.0s`) đặt ngoài file TTS theo `video-retime` và đồng bộ `06`/`06b` sau khi có take thật.
- **Bản cũ đã thu hồi:** Mã `T01..T273` và `SIL-01..35` của `v1.6.2` **không còn hiệu lực** cho lời thoại `v1.8`.
- **Kiểm chứng bắt buộc trước batch:** Chạy `strip_voice_tags.py` + `check_voice_sync.py --script 05_SCRIPT.md --clean-sec4 --require-expressive --max-tag-ratio 0.85`.

---

## 3b. Danh mục Một tệp mỗi câu/nhịp chủ ý (`D-212` — Chữ sạch `0` tag)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | A transistor radio. | `T01_narrator_b01_01.mp3` |
| `T02` | `B01` | Narrator | The kind you bought to listen to the news, catch a song, and annoy everyone else in the house. | `T02_narrator_b01_02.mp3` |
| `T03` | `B01` | Narrator | And on the other side? | `T03_narrator_b01_03.mp3` |
| `T04` | `B01` | Narrator | An American military project with an initial price estimate of about a billion dollars. | `T04_narrator_b01_04.mp3` |
| `T05` | `B01` | Narrator | Those are two very different shopping budgets. | `T05_narrator_b01_05.mp3` |
| `T06` | `B01` | Narrator | But in a story remembered by Vietnamese engineer Nguyễn Bá Tòng, a little radio became part of an episode in which America's electronic surveillance system was misled. | `T06_narrator_b01_06.mp3` |
| `T07` | `B01` | Narrator | The bombs fell. | `T07_narrator_b01_07.mp3` |
| `T08` | `B01` | Narrator | His story says the supply traffic carried on. | `T08_narrator_b01_08.mp3` |
| `T09` | `B01` | Narrator | I love the sheer absurdity of those two objects being in the same story. | `T09_narrator_b01_09.mp3` |
| `T10` | `B01` | Narrator | One belongs on a kitchen shelf. | `T10_narrator_b01_10.mp3` |
| `T11` | `B01` | Narrator | The other belonged to one of the most ambitious military experiments of the nineteen sixties. | `T11_narrator_b01_11.mp3` |
| `T12` | `B01` | Narrator | So how on earth did they meet in the mountains of Vietnam and Laos? | `T12_narrator_b01_12.mp3` |
| `T13` | `B01` | Narrator | Well, it starts with a man who had rather a lot of confidence in numbers. | `T13_narrator_b01_13.mp3` |
| `T14` | `B02` | Narrator | Meet Robert McNamara, America's secretary of defense. | `T14_narrator_b02_01.mp3` |
| `T15` | `B02` | Narrator | In nineteen sixty-six, he was backing a barrier project that would use electronics to help interrupt the movement of people and supplies from North Vietnam to the South. | `T15_narrator_b02_02.mp3` |
| `T16` | `B02` | Narrator | The larger proposal came with that eye-watering billion-dollar estimate. | `T16_narrator_b02_03.mp3` |
| `T17` | `B02` | Narrator | Imagine hearing the pitch. | `T17_narrator_b02_04.mp3` |
| `T18` | `B02` | Narrator | Instead of simply looking at the forest, what if you could get information about what was happening inside it, from somewhere else entirely? | `T18_narrator_b02_05.mp3` |
| `T19` | `B02` | Narrator | For the nineteen sixties, that was a striking idea. | `T19_narrator_b02_06.mp3` |
| `T20` | `B02` | Narrator | I'm Vietnamese, and when I tell this story, I want to take you to both sides — the people reading screens in Thailand, and the people living beneath the trees of Trường Sơn. | `T20_narrator_b02_07.mp3` |
| `T21` | `B02` | Narrator | If you enjoy discovering history this way, come along for more. | `T21_narrator_b02_08.mp3` |
| `T22` | `B02` | Narrator | Subscribe to Where They Stood. | `T22_narrator_b02_09.mp3` |
| `T23` | `B02` | Narrator | Right. | `T23_narrator_b02_10.mp3` |
| `T24` | `B02` | Narrator | First, we need to understand why Washington was looking for a new answer in the first place. | `T24_narrator_b02_11.mp3` |
| `T25` | `B03` | Narrator | By early nineteen sixty-six, Operation Rolling Thunder, the American bombing campaign against North Vietnam, had been going on for almost a year. | `T25_narrator_b03_01.mp3` |
| `T26` | `B03` | Narrator | Bridges and infrastructure had been hit repeatedly. | `T26_narrator_b03_02.mp3` |
| `T27` | `B03` | Narrator | Yet supplies were still moving south. | `T27_narrator_b03_03.mp3` |
| `T28` | `B03` | Narrator | Now, McNamara hadn't always worked at the Pentagon. | `T28_narrator_b03_04.mp3` |
| `T29` | `B03` | Narrator | Before that, he had been president of the Ford Motor Company. | `T29_narrator_b03_05.mp3` |
| `T30` | `B03` | Narrator | A man with plenty of experience in a world where measuring performance mattered. | `T30_narrator_b03_06.mp3` |
| `T31` | `B03` | Narrator | And honestly, I understand the attraction. | `T31_narrator_b03_07.mp3` |
| `T32` | `B03` | Narrator | If a problem looks enormous, start putting numbers on it. | `T32_narrator_b03_08.mp3` |
| `T33` | `B03` | Narrator | At least now you have something you can put in a meeting. | `T33_narrator_b03_09.mp3` |
| `T34` | `B03` | Narrator | The trouble was that a forest doesn't behave like a factory. | `T34_narrator_b03_10.mp3` |
| `T35` | `B03` | Narrator | It doesn't come with a production dashboard. | `T35_narrator_b03_11.mp3` |
| `T36` | `B03` | Narrator | Nevertheless, Washington was about to try something remarkably ambitious: turning a vast landscape into something people could read. | `T36_narrator_b03_12.mp3` |
| `T37` | `B04` | Narrator | One of the people who proposed a barrier was Roger Fisher, a Harvard law professor. | `T37_narrator_b04_01.mp3` |
| `T38` | `B04` | Narrator | Not quite the profession you might expect to find at the beginning of this particular story. | `T38_narrator_b04_02.mp3` |
| `T39` | `B04` | Narrator | Look at the map. | `T39_narrator_b04_03.mp3` |
| `T40` | `B04` | Narrator | Vietnam is long and narrow, but the supply network extends through Laos next door. | `T40_narrator_b04_04.mp3` |
| `T41` | `B04` | Narrator | That is a lot more geography than the word trail suggests. | `T41_narrator_b04_05.mp3` |
| `T42` | `B04` | Narrator | McNamara also brought in a group of researchers called JASON. | `T42_narrator_b04_06.mp3` |
| `T43` | `B04` | Narrator | Physicists and other scientists were now looking at a problem the existing bombing campaign hadn't solved. | `T43_narrator_b04_07.mp3` |
| `T44` | `B04` | Narrator | In a later assessment, in nineteen sixty-seven, JASON found no measurable effect on Hanoi's ability to support military operations in the South. | `T44_narrator_b04_08.mp3` |
| `T45` | `B04` | Narrator | All that effort, and the underlying problem was still there. | `T45_narrator_b04_09.mp3` |
| `T46` | `B04` | Narrator | So let's imagine the shift in thinking. | `T46_narrator_b04_10.mp3` |
| `T47` | `B04` | Narrator | Not just a barrier across the land, but electronics gathering information about the land. | `T47_narrator_b04_11.mp3` |
| `T48` | `B04` | Narrator | A whole new layer of technology. | `T48_narrator_b04_12.mp3` |
| `T49` | `B04` | Narrator | Naturally, the idea needed a name. | `T49_narrator_b04_13.mp3` |
| `T50` | `B04` | Narrator | Or several. | `T50_narrator_b04_14.mp3` |
| `T51` | `B05` | Narrator | In September nineteen sixty-six, Lieutenant General Alfred Starbird was put in charge of developing the barrier proposal. | `T51_narrator_b05_01.mp3` |
| `T52` | `B05` | Narrator | And then came the names. | `T52_narrator_b05_02.mp3` |
| `T53` | `B05` | Narrator | Practice Nine. | `T53_narrator_b05_03.mp3` |
| `T54` | `B05` | Narrator | Illinois City. | `T54_narrator_b05_04.mp3` |
| `T55` | `B05` | Narrator | Dye Marker. | `T55_narrator_b05_05.mp3` |
| `T56` | `B05` | Narrator | Muscle Shoals. | `T56_narrator_b05_06.mp3` |
| `T57` | `B05` | Narrator | Apparently, the filing cabinet was having quite a year. | `T57_narrator_b05_07.mp3` |
| `T58` | `B05` | Narrator | The one to remember is Igloo White, the electronic surveillance program. | `T58_narrator_b05_08.mp3` |
| `T59` | `B05` | Narrator | The physical barrier and the electronic network were two parts of the broader idea. | `T59_narrator_b05_09.mp3` |
| `T60` | `B05` | Narrator | In Vietnamese, we often call this hàng rào điện tử McNamara. | `T60_narrator_b05_10.mp3` |
| `T61` | `B05` | Narrator | Literally, the McNamara electronic fence. | `T61_narrator_b05_11.mp3` |
| `T62` | `B05` | Narrator | Now, if you've spent the last few minutes picturing a giant electric fence stretching across a mountain range, I hate to disappoint you. | `T62_narrator_b05_12.mp3` |
| `T63` | `B05` | Narrator | That's not quite what we're looking at. | `T63_narrator_b05_13.mp3` |
| `T64` | `B05` | Narrator | In fact, one of the peculiar objects at the heart of this story looks less like part of a fence and more like something you'd find growing beside it. | `T64_narrator_b05_14.mp3` |
| `T65` | `B06` | Narrator | Let's play a little game. | `T65_narrator_b06_01.mp3` |
| `T66` | `B06` | Narrator | You're in bed. | `T66_narrator_b06_02.mp3` |
| `T67` | `B06` | Narrator | Something makes a noise outside. | `T67_narrator_b06_03.mp3` |
| `T68` | `B06` | Narrator | What was that? | `T68_narrator_b06_04.mp3` |
| `T69` | `B06` | Narrator | A cat? | `T69_narrator_b06_05.mp3` |
| `T70` | `B06` | Narrator | The wind? | `T70_narrator_b06_06.mp3` |
| `T71` | `B06` | Narrator | Someone walking past? | `T71_narrator_b06_07.mp3` |
| `T72` | `B06` | Narrator | You've successfully established that something happened. | `T72_narrator_b06_08.mp3` |
| `T73` | `B06` | Narrator | Congratulations. | `T73_narrator_b06_09.mp3` |
| `T74` | `B06` | Narrator | You are now the proud owner of a mystery. | `T74_narrator_b06_10.mp3` |
| `T75` | `B06` | Narrator | Electronic sensors are devices that detect changes around them. | `T75_narrator_b06_11.mp3` |
| `T76` | `B06` | Narrator | And some of the ones used in this project didn't look much like the electronics we'd recognize today. | `T76_narrator_b06_12.mp3` |
| `T77` | `B06` | Narrator | Have a look at this. | `T77_narrator_b06_13.mp3` |
| `T78` | `B06` | Narrator | Vietnamese veterans called them cây nhiệt đới. | `T78_narrator_b06_14.mp3` |
| `T79` | `B06` | Narrator | Tropical trees. | `T79_narrator_b06_15.mp3` |
| `T80` | `B06` | Narrator | A rather poetic name for an object that had absolutely no business growing in a forest. | `T80_narrator_b06_16.mp3` |
| `T81` | `B06` | Narrator | These weren't the only unusual devices people encountered during the war. | `T81_narrator_b06_17.mp3` |
| `T82` | `B06` | Narrator | Explosive mines were also a danger, and the distinction mattered enormously to the people on the ground. | `T82_narrator_b06_18.mp3` |
| `T83` | `B06` | Narrator | But the electronic readings themselves had to go somewhere. | `T83_narrator_b06_19.mp3` |
| `T84` | `B06` | Narrator | And that is where the scale of the whole experiment gets interesting. | `T84_narrator_b06_20.mp3` |
| `T85` | `B07` | Narrator | Across the Mekong from Laos, in Nakhon Phanom, Thailand, was the center of Igloo White. | `T85_narrator_b07_01.mp3` |
| `T86` | `B07` | Narrator | Look at that room. | `T86_narrator_b07_02.mp3` |
| `T87` | `B07` | Narrator | Task Force Alpha had about four hundred Air Force personnel and two enormous IBM mainframes, the System Three-Sixty Model Sixty-Five. | `T87_narrator_b07_03.mp3` |
| `T88` | `B07` | Narrator | If your first computer was a laptop, this might take a moment to process. | `T88_narrator_b07_04.mp3` |
| `T89` | `B07` | Narrator | Back when the computer had an office. | `T89_narrator_b07_05.mp3` |
| `T90` | `B07` | Narrator | You just hoped for a chair. | `T90_narrator_b07_06.mp3` |
| `T91` | `B07` | Narrator | Aircraft helped carry information to the network. | `T91_narrator_b07_07.mp3` |
| `T92` | `B07` | Narrator | The people in the center had their displays and their readings, but they didn't have a live picture of the entire forest. | `T92_narrator_b07_08.mp3` |
| `T93` | `B07` | Narrator | They were trying to make sense of a distant place through a screen. | `T93_narrator_b07_09.mp3` |
| `T94` | `B07` | Narrator | To someone in the nineteen sixties, the whole setup must have looked remarkably futuristic. | `T94_narrator_b07_10.mp3` |
| `T95` | `B07` | Narrator | And there are some wonderfully peculiar ideas hiding in the history of that futuristic project. | `T95_narrator_b07_11.mp3` |
| `T96` | `B08` | Narrator | An American officer in nineteen seventy-one compared the electronic network to a pinball machine. | `T96_narrator_b08_01.mp3` |
| `T97` | `B08` | Narrator | You know, the arcade game with flashing lights and a score that keeps going up. | `T97_narrator_b08_02.mp3` |
| `T98` | `B08` | Narrator | Keep that image of a scoreboard in mind. | `T98_narrator_b08_03.mp3` |
| `T99` | `B08` | Narrator | We'll come back to it. | `T99_narrator_b08_04.mp3` |
| `T100` | `B08` | Narrator | And then there's a design proposal that deserves its own little moment. | `T100_narrator_b08_05.mp3` |
| `T101` | `B08` | Narrator | A later American Air Force magazine article describes an idea for sensors shaped like dog droppings. | `T101_narrator_b08_06.mp3` |
| `T102` | `B08` | Narrator | Yes. | `T102_narrator_b08_07.mp3` |
| `T103` | `B08` | Narrator | That's what the engineers were considering. | `T103_narrator_b08_08.mp3` |
| `T104` | `B08` | Narrator | The proposal was reportedly abandoned when it became clear that the disguise didn't fit the trail. | `T104_narrator_b08_09.mp3` |
| `T105` | `B08` | Narrator | The article even says there weren't dogs there. | `T105_narrator_b08_10.mp3` |
| `T106` | `B08` | Narrator | Imagine having to put that in the project cancellation email. | `T106_narrator_b08_11.mp3` |
| `T107` | `B08` | Narrator | That particular idea went nowhere. | `T107_narrator_b08_12.mp3` |
| `T108` | `B08` | Narrator | The larger project, however, was moving forward. | `T108_narrator_b08_13.mp3` |
| `T109` | `B08` | Narrator | And the war was taking a very different turn. | `T109_narrator_b08_14.mp3` |
| `T110` | `B09` | Narrator | Work on the physical barrier began in nineteen sixty-seven. | `T110_narrator_b09_01.mp3` |
| `T111` | `B09` | Narrator | Heavy fighting around Khe Sanh complicated the effort, and American accounts describe the surveillance program being used in that broader conflict. | `T111_narrator_b09_02.mp3` |
| `T112` | `B09` | Narrator | Then, in nineteen sixty-eight, McNamara left office. | `T112_narrator_b09_03.mp3` |
| `T113` | `B09` | Narrator | The physical barrier along the demilitarized zone, the area separating North and South Vietnam, was never completed as originally envisioned. | `T113_narrator_b09_04.mp3` |
| `T114` | `B09` | Narrator | By the following year that part of the plan had been shelved. | `T114_narrator_b09_05.mp3` |
| `T115` | `B09` | Narrator | You might think that's the end of the story. | `T115_narrator_b09_06.mp3` |
| `T116` | `B09` | Narrator | But no. | `T116_narrator_b09_07.mp3` |
| `T117` | `B09` | Narrator | The electronics had a life of their own. | `T117_narrator_b09_08.mp3` |
| `T118` | `B09` | Narrator | The American air campaign Commando Hunt focused on disrupting the supply network in Laos. | `T118_narrator_b09_09.mp3` |
| `T119` | `B09` | Narrator | Electronic surveillance became part of that effort. | `T119_narrator_b09_10.mp3` |
| `T120` | `B09` | Narrator | So the fence that never became the wall people originally imagined survived in another form. | `T120_narrator_b09_11.mp3` |
| `T121` | `B09` | Narrator | We've spent quite a while looking at that world from the American side of the screen. | `T121_narrator_b09_12.mp3` |
| `T122` | `B09` | Narrator | Let's go somewhere else. | `T122_narrator_b09_13.mp3` |
| `T123` | `B10` | Narrator | Trường Sơn. | `T123_narrator_b10_01.mp3` |
| `T124` | `B10` | Narrator | That's the name I want you to remember. | `T124_narrator_b10_02.mp3` |
| `T125` | `B10` | Narrator | It's the mountain range associated with this whole network, and in Vietnam it carries a meaning far beyond geography. | `T125_narrator_b10_03.mp3` |
| `T126` | `B10` | Narrator | In English, the Ho Chi Minh Trail sounds like one little path. | `T126_narrator_b10_04.mp3` |
| `T127` | `B10` | Narrator | Look at this landscape, though. | `T127_narrator_b10_05.mp3` |
| `T128` | `B10` | Narrator | We're talking about a network of routes across mountains and forests, extending into Laos. | `T128_narrator_b10_06.mp3` |
| `T129` | `B10` | Narrator | Group Five-Fifty-Nine was established in nineteen fifty-nine to develop the supply corridor. | `T129_narrator_b10_07.mp3` |
| `T130` | `B10` | Narrator | Over the years, the network grew. | `T130_narrator_b10_08.mp3` |
| `T131` | `B10` | Narrator | But for Vietnamese people, Trường Sơn brings to mind more than a transport organization. | `T131_narrator_b10_09.mp3` |
| `T132` | `B10` | Narrator | It also evokes the generations of people who worked there, the roads they maintained, and the memories they brought home. | `T132_narrator_b10_10.mp3` |
| `T133` | `B10` | Narrator | For a moment, forget the computer room. | `T133_narrator_b10_11.mp3` |
| `T134` | `B10` | Narrator | Just look at the land. | `T134_narrator_b10_12.mp3` |
| `T135` | `B11` | Narrator | A road doesn't repair itself. | `T135_narrator_b11_01.mp3` |
| `T136` | `B11` | Narrator | Somebody has to go out and do the work, and in the middle of a war that very ordinary job becomes anything but ordinary. | `T136_narrator_b11_02.mp3` |
| `T137` | `B11` | Narrator | Vietnamese veterans describe damaged roads, dangerous conditions, colleagues who were killed or wounded, and unfamiliar objects left in the landscape. | `T137_narrator_b11_03.mp3` |
| `T138` | `B11` | Narrator | They didn't have the luxury of walking past a problem and waiting for someone else to deal with it. | `T138_narrator_b11_04.mp3` |
| `T139` | `B11` | Narrator | One of those men was the engineer we met at the beginning of our story. | `T139_narrator_b11_05.mp3` |
| `T140` | `B11` | Narrator | Nguyễn Bá Tòng. | `T140_narrator_b11_06.mp3` |
| `T141` | `B11` | Narrator | And it was his recollection of an electronic device that eventually brought us back to our little transistor radio. | `T141_narrator_b11_07.mp3` |
| `T142` | `B12` | Narrator | Tòng was serving with a Trường Sơn engineering unit in nineteen seventy, at a place called U Bò. | `T142_narrator_b12_01.mp3` |
| `T143` | `B12` | Narrator | His later recollection describes something rather unexpected among the objects his unit encountered in an area affected by bombing. | `T143_narrator_b12_02.mp3` |
| `T144` | `B12` | Narrator | It wasn't what they had expected to find. | `T144_narrator_b12_03.mp3` |
| `T145` | `B12` | Narrator | It looked like a strange object that belonged in the forest, and yet it clearly didn't. | `T145_narrator_b12_04.mp3` |
| `T146` | `B12` | Narrator | If you grew up reading Vietnamese accounts of the war, you'll recognize the word chiến công, a wartime achievement. | `T146_narrator_b12_05.mp3` |
| `T147` | `B12` | Narrator | But those accounts often have a smaller, more surprising story somewhere inside them. | `T147_narrator_b12_06.mp3` |
| `T148` | `B12` | Narrator | Take away the big historical title for a moment, and here are ordinary people confronted with something entirely unfamiliar. | `T148_narrator_b12_07.mp3` |
| `T149` | `B12` | Narrator | Today, we have the advantage of knowing what we're looking at. | `T149_narrator_b12_08.mp3` |
| `T150` | `B12` | Narrator | Let's have a closer look. | `T150_narrator_b12_09.mp3` |
| `T151` | `B13` | Narrator | One thing I appreciate about museums is the little label. | `T151_narrator_b13_01.mp3` |
| `T152` | `B13` | Narrator | Name. | `T152_narrator_b13_02.mp3` |
| `T153` | `B13` | Narrator | Date. | `T153_narrator_b13_03.mp3` |
| `T154` | `B13` | Narrator | What it does. | `T154_narrator_b13_04.mp3` |
| `T155` | `B13` | Narrator | Somebody has done all the difficult thinking for you. | `T155_narrator_b13_05.mp3` |
| `T156` | `B13` | Narrator | Excellent service, really. | `T156_narrator_b13_06.mp3` |
| `T157` | `B13` | Narrator | Now look at this strange-looking object without reading the label. | `T157_narrator_b13_07.mp3` |
| `T158` | `B13` | Narrator | What would you call it? | `T158_narrator_b13_08.mp3` |
| `T159` | `B13` | Narrator | The men in Trường Sơn had a name for these devices: tropical trees. | `T159_narrator_b13_09.mp3` |
| `T160` | `B13` | Narrator | And Tòng's recollection describes his unit encountering one of these unfamiliar pieces of electronic surveillance equipment. | `T160_narrator_b13_10.mp3` |
| `T161` | `B13` | Narrator | The peculiar appearance, the Vietnamese nickname, the enormous computer network on the other side. | `T161_narrator_b13_11.mp3` |
| `T162` | `B13` | Narrator | All those pieces from the beginning of our story are finally coming together. | `T162_narrator_b13_12.mp3` |
| `T163` | `B13` | Narrator | There's just one missing. | `T163_narrator_b13_13.mp3` |
| `T164` | `B13` | Narrator | And unlike this thing, you wouldn't need a museum label to recognize it. | `T164_narrator_b13_14.mp3` |
| `T165` | `B14` | Narrator | The radio. | `T165_narrator_b14_01.mp3` |
| `T166` | `B14` | Narrator | Remember the radio from the beginning? | `T166_narrator_b14_02.mp3` |
| `T167` | `B14` | Narrator | In the story Tòng later told, which was published by a Vietnamese veterans' publication, an ordinary transistor radio became part of his unit's attempt to mislead the electronic surveillance system. | `T167_narrator_b14_03.mp3` |
| `T168` | `B14` | Narrator | The result, according to his recollection? | `T168_narrator_b14_04.mp3` |
| `T169` | `B14` | Narrator | American bombing, while the supply traffic continued elsewhere. | `T169_narrator_b14_05.mp3` |
| `T170` | `B14` | Narrator | Think back to that room in Thailand. | `T170_narrator_b14_06.mp3` |
| `T171` | `B14` | Narrator | All those machines, all that ambition. | `T171_narrator_b14_07.mp3` |
| `T172` | `B14` | Narrator | And here, in the story of a Vietnamese road crew, a little piece of consumer electronics had made its way into the picture. | `T172_narrator_b14_08.mp3` |
| `T173` | `B14` | Narrator | There's a Vietnamese expression I think fits the irony rather nicely: gậy ông đập lưng ông. | `T173_narrator_b14_09.mp3` |
| `T174` | `B14` | Narrator | Literally, your own stick hits you in the back. | `T174_narrator_b14_10.mp3` |
| `T175` | `B14` | Narrator | In English, you'd probably just say your plan backfired. | `T175_narrator_b14_11.mp3` |
| `T176` | `B14` | Narrator | Of all the things you'd expect to find in the story of a vast electronic surveillance project, who would pick a little radio? | `T176_narrator_b14_12.mp3` |
| `T177` | `B14` | Narrator | And Vietnamese recollections from the trail have another kind of irony in them. | `T177_narrator_b14_13.mp3` |
| `T178` | `B14` | Narrator | One that doesn't involve electronics at all. | `T178_narrator_b14_14.mp3` |
| `T179` | `B15` | Narrator | Some veterans describe road crews making use of stone left behind by the very destruction around them. | `T179_narrator_b15_01.mp3` |
| `T180` | `B15` | Narrator | In a place where road materials were needed and the roads had to keep functioning, there's a rather grim irony in that. | `T180_narrator_b15_02.mp3` |
| `T181` | `B15` | Narrator | That's one of the things that strikes me when I read Vietnamese recollections of Trường Sơn. | `T181_narrator_b15_03.mp3` |
| `T182` | `B15` | Narrator | So much of the story isn't about spectacular machinery. | `T182_narrator_b15_04.mp3` |
| `T183` | `B15` | Narrator | It's about doing an ordinary job in circumstances that were anything but ordinary. | `T183_narrator_b15_05.mp3` |
| `T184` | `B15` | Narrator | What's particularly interesting is that we're not only hearing about unreliable information from Vietnam. | `T184_narrator_b15_06.mp3` |
| `T185` | `B15` | Narrator | An American air-power history also acknowledges that the surveillance network received misleading readings. | `T185_narrator_b15_07.mp3` |
| `T186` | `B15` | Narrator | So let's return to that pinball machine. | `T186_narrator_b15_08.mp3` |
| `T187` | `B15` | Narrator | Remember the flashing lights and the score going up? | `T187_narrator_b15_09.mp3` |
| `T188` | `B15` | Narrator | Well, there's a scoreboard in this story too. | `T188_narrator_b15_10.mp3` |
| `T189` | `B15` | Narrator | And it's rather impressive. | `T189_narrator_b15_11.mp3` |
| `T190` | `B16` | Narrator | Six thousand. | `T190_narrator_b16_01.mp3` |
| `T191` | `B16` | Narrator | Ten thousand. | `T191_narrator_b16_02.mp3` |
| `T192` | `B16` | Narrator | Twenty thousand. | `T192_narrator_b16_03.mp3` |
| `T193` | `B16` | Narrator | Those were the successive figures Seventh Air Force reported for trucks destroyed or damaged over three dry seasons. | `T193_narrator_b16_04.mp3` |
| `T194` | `B16` | Narrator | Not a bad-looking graph, is it? | `T194_narrator_b16_05.mp3` |
| `T195` | `B16` | Narrator | The sort of graph that gets an approving nod in a meeting before anyone opens the spreadsheet. | `T195_narrator_b16_06.mp3` |
| `T196` | `B16` | Narrator | But look at the label. | `T196_narrator_b16_07.mp3` |
| `T197` | `B16` | Narrator | Reported destroyed or damaged. | `T197_narrator_b16_08.mp3` |
| `T198` | `B16` | Narrator | These were estimates for the broader campaign, not a tally that could simply be credited to Igloo White. | `T198_narrator_b16_09.mp3` |
| `T199` | `B16` | Narrator | And those reports had their doubters. | `T199_narrator_b16_10.mp3` |
| `T200` | `B16` | Narrator | A later American air-power history describes congressional staff reducing the claims by around thirty percent, while intelligence analysts applied a much larger reduction of roughly seventy-five percent. | `T200_narrator_b16_11.mp3` |
| `T201` | `B16` | Narrator | Quite a difference of opinion for people looking at the same war. | `T201_narrator_b16_12.mp3` |
| `T202` | `B16` | Narrator | None of those figures gives us a perfect count. | `T202_narrator_b16_13.mp3` |
| `T203` | `B16` | Narrator | But the part that interests me is what's happening beyond the chart. | `T203_narrator_b16_14.mp3` |
| `T204` | `B16` | Narrator | If we put those numbers aside, what was happening to the network itself? | `T204_narrator_b16_15.mp3` |
| `T205` | `B17` | Narrator | It was still growing. | `T205_narrator_b17_01.mp3` |
| `T206` | `B17` | Narrator | Vietnamese commander Đồng Sĩ Nguyên later recalled the extraordinary difficulty of maintaining the network. | `T206_narrator_b17_02.mp3` |
| `T207` | `B17` | Narrator | The roads kept changing as people tried to keep them functioning. | `T207_narrator_b17_03.mp3` |
| `T208` | `B17` | Narrator | That's an aspect of Trường Sơn I wish more people outside Vietnam knew about. | `T208_narrator_b17_04.mp3` |
| `T209` | `B17` | Narrator | When we talk about the trail, we're often talking about a single line on a map. | `T209_narrator_b17_05.mp3` |
| `T210` | `B17` | Narrator | But a single line leaves out most of the story. | `T210_narrator_b17_06.mp3` |
| `T211` | `B17` | Narrator | There were people behind every bit of work that kept it going. | `T211_narrator_b17_07.mp3` |
| `T212` | `B17` | Narrator | The bombing did real damage, and the human cost was real. | `T212_narrator_b17_08.mp3` |
| `T213` | `B17` | Narrator | Neither of those truths disappears just because the network continued. | `T213_narrator_b17_09.mp3` |
| `T214` | `B17` | Narrator | The computer room and the road crews were operating in the same war. | `T214_narrator_b17_10.mp3` |
| `T215` | `B17` | Narrator | The extraordinary thing is how different that war looked depending on which side of the screen you were standing on. | `T215_narrator_b17_11.mp3` |
| `T216` | `B18` | Narrator | By nineteen seventy-two, Commando Hunt was coming to an end. | `T216_narrator_b18_01.mp3` |
| `T217` | `B18` | Narrator | The electronic program was also winding down as America's role in the war changed. | `T217_narrator_b18_02.mp3` |
| `T218` | `B18` | Narrator | Then came January nineteen seventy-three and the Paris Peace Accords. | `T218_narrator_b18_03.mp3` |
| `T219` | `B18` | Narrator | American military involvement was drawing to a close, although Vietnam's war wasn't over. | `T219_narrator_b18_04.mp3` |
| `T220` | `B18` | Narrator | The machines eventually fell silent. | `T220_narrator_b18_05.mp3` |
| `T221` | `B18` | Narrator | But the memories of the people who had encountered them didn't. | `T221_narrator_b18_06.mp3` |
| `T222` | `B18` | Narrator | And that brings us to a photograph I think is worth looking at. | `T222_narrator_b18_07.mp3` |
| `T223` | `B19` | Narrator | Here is Nguyễn Bá Tòng beside one of those remarkable objects in a museum. | `T223_narrator_b19_01.mp3` |
| `T224` | `B19` | Narrator | He went on to receive the title Hero of the People's Armed Forces and later became a major general. | `T224_narrator_b19_02.mp3` |
| `T225` | `B19` | Narrator | The strange little object beside him is part of the history he lived through. | `T225_narrator_b19_03.mp3` |
| `T226` | `B19` | Narrator | I find that picture rather moving. | `T226_narrator_b19_04.mp3` |
| `T227` | `B19` | Narrator | We've spent so much time looking at photographs of equipment, huge computer rooms and impressive charts. | `T227_narrator_b19_05.mp3` |
| `T228` | `B19` | Narrator | Here, finally, is the human being whose recollection gave us our story. | `T228_narrator_b19_06.mp3` |
| `T229` | `B19` | Narrator | For me, that's what gives an ordinary object its power. | `T229_narrator_b19_07.mp3` |
| `T230` | `B19` | Narrator | It can take us somewhere, if we know whose story it belongs to. | `T230_narrator_b19_08.mp3` |
| `T231` | `B20` | Narrator | So we end up with two objects. | `T231_narrator_b20_01.mp3` |
| `T232` | `B20` | Narrator | A tropical tree that wasn't a tree. | `T232_narrator_b20_02.mp3` |
| `T233` | `B20` | Narrator | And a radio that wandered into a rather unexpected chapter of history. | `T233_narrator_b20_03.mp3` |
| `T234` | `B20` | Narrator | Remember that noise outside your bedroom? | `T234_narrator_b20_04.mp3` |
| `T235` | `B20` | Narrator | Turns out hearing something and knowing what it means are two very different things. | `T235_narrator_b20_05.mp3` |
| `T236` | `B20` | Narrator | The next time a beautifully formatted chart assures you everything is going exactly according to plan, spare a thought for that little radio in Trường Sơn. | `T236_narrator_b20_06.mp3` |
| `T237` | `B20` | Narrator | I know I will. | `T237_narrator_b20_07.mp3` |
| `T238` | `B22` | Narrator | If you'd like to discover more stories through Vietnamese eyes, subscribe to Where They Stood. | `T238_narrator_b22_01.mp3` |
| `T239` | `B22` | Narrator | I'll see you in the next one. | `T239_narrator_b22_02.mp3` |

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` · `0` tag)

### Beat `B01` — U Bo — Two Objects, Two Worlds (`SEQ-01`)
- **Ý đồ:** Một radio đời thường xuất hiện cạnh một dự án khổng lồ; mở nghịch lý và giới thiệu người kể chuyện thực sự ngay trong phút đầu.
- **Âm thanh / Khoảng lặng (`06b`):** Mở bằng chất âm radio trừu tượng rất ngắn, rồi rút hẳn khi lời vào. Nhạc tò mò tiết chế. Hold ~1s trên hai vật trước câu hỏi; không thêm tiếng bom, động cơ hoặc giọng radio giả lịch sử. Trên cú cắt đối lập radio / quy mô dự án, giữ 0.8–1s trước “Those are two very different shopping budgets.” Radio là hình minh họa, không âm phát thanh gốc.

**`T01`** (B01) -> `T01_narrator_b01_01.mp3`
```text
[conversational, intrigued] A transistor radio.
```

**`T02`** (B01) -> `T02_narrator_b01_02.mp3`
```text
[lightly amused] The kind you bought to listen to the news, catch a song, [chuckles] and annoy everyone else in the house.
```

**`T03`** (B01) -> `T03_narrator_b01_03.mp3`
```text
[curious] And on the other side?
```

**`T04`** (B01) -> `T04_narrator_b01_04.mp3`
```text
[storytelling] An American military project with an initial price estimate of about a billion dollars.
```

**`T05`** (B01) -> `T05_narrator_b01_05.mp3`
```text
[dryly, with a slight smile] Those are two very different shopping budgets.
```

**`T06`** (B01) -> `T06_narrator_b01_06.mp3`
```text
[thoughtfully, storytelling] But in a story remembered by Vietnamese engineer Nguyễn Bá Tòng, a little radio became part of an episode in which America's electronic surveillance system was misled.
```

**`T07`** (B01) -> `T07_narrator_b01_07.mp3`
```text
[measured] The bombs fell.
```

**`T08`** (B01) -> `T08_narrator_b01_08.mp3`
```text
[curious, restrained] His story says the supply traffic carried on.
```

**`T09`** (B01) -> `T09_narrator_b01_09.mp3`
```text
[warmly, lightly amused] I love the sheer absurdity of those two objects being in the same story.
```

**`T10`** (B01) -> `T10_narrator_b01_10.mp3`
```text
[conversational] One belongs on a kitchen shelf.
```

**`T11`** (B01) -> `T11_narrator_b01_11.mp3`
```text
[with quiet fascination] The other belonged to one of the most ambitious military experiments of the nineteen sixties.
```

**`T12`** (B01) -> `T12_narrator_b01_12.mp3`
```text
[genuinely curious] So how on earth did they meet in the mountains of Vietnam and Laos?
```

**`T13`** (B01) -> `T13_narrator_b01_13.mp3`
```text
[wryly] Well, it starts with a man who had rather a lot of confidence in numbers.
```

### Beat `B02` — A Billion-Dollar Proposal — What Was the Bet? (`SEQ-01`)
- **Ý đồ:** Cung cấp giá trị sớm: giải thích quy mô, thời điểm và lời hứa; thiết lập góc nhìn kênh, CTA nhẹ rồi chuyển sang nguồn gốc.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc có nhịp nhẹ, hạ đủ để nghe rõ cụm initial estimate. CTA liền mạch, không sting, không animation subscribe phủ hình. Hold ~0.8s trước khi quay về 1966.

**`T14`** (B02) -> `T14_narrator_b02_01.mp3`
```text
Meet Robert McNamara, America's secretary of defense.
```

**`T15`** (B02) -> `T15_narrator_b02_02.mp3`
```text
In nineteen sixty-six, he was backing a barrier project that would use electronics to help interrupt the movement of people and supplies from North Vietnam to the South.
```

**`T16`** (B02) -> `T16_narrator_b02_03.mp3`
```text
The larger proposal came with that eye-watering billion-dollar estimate.
```

**`T17`** (B02) -> `T17_narrator_b02_04.mp3`
```text
[lightly amused] Imagine hearing the pitch.
```

**`T18`** (B02) -> `T18_narrator_b02_05.mp3`
```text
Instead of simply looking at the forest, what if you could get information about what was happening inside it, from somewhere else entirely?
```

**`T19`** (B02) -> `T19_narrator_b02_06.mp3`
```text
[thoughtfully] For the nineteen sixties, that was a striking idea.
```

**`T20`** (B02) -> `T20_narrator_b02_07.mp3`
```text
[warmly, sincere] I'm Vietnamese, and when I tell this story, I want to take you to both sides — the people reading screens in Thailand, and the people living beneath the trees of Trường Sơn.
```

**`T21`** (B02) -> `T21_narrator_b02_08.mp3`
```text
[warm, conversational] If you enjoy discovering history this way, come along for more.
```

**`T22`** (B02) -> `T22_narrator_b02_09.mp3`
```text
[warmly] Subscribe to Where They Stood.
```

**`T23`** (B02) -> `T23_narrator_b02_10.mp3`
```text
[conversational] Right.
```

**`T24`** (B02) -> `T24_narrator_b02_11.mp3`
```text
First, we need to understand why Washington was looking for a new answer in the first place.
```

### Beat `B03` — The Problem That Wouldn't Go Away (`SEQ-02`)
- **Ý đồ:** Khán giả hiểu tại sao ý tưởng có sức hấp dẫn trước khi phán xét; đưa con người, bối cảnh và giới hạn nhận thức thay vì chế nhạo.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc giảm độ bận ở nhắc chiến tranh, không dùng teletype mặc định. Một khoảng nhìn ảnh 1.5s không VO ở cuối.

**`T25`** (B03) -> `T25_narrator_b03_01.mp3`
```text
[calm, serious] By early nineteen sixty-six, Operation Rolling Thunder, the American bombing campaign against North Vietnam, had been going on for almost a year.
```

**`T26`** (B03) -> `T26_narrator_b03_02.mp3`
```text
Bridges and infrastructure had been hit repeatedly.
```

**`T27`** (B03) -> `T27_narrator_b03_03.mp3`
```text
Yet supplies were still moving south.
```

**`T28`** (B03) -> `T28_narrator_b03_04.mp3`
```text
[conversational] Now, McNamara hadn't always worked at the Pentagon.
```

**`T29`** (B03) -> `T29_narrator_b03_05.mp3`
```text
Before that, he had been president of the Ford Motor Company.
```

**`T30`** (B03) -> `T30_narrator_b03_06.mp3`
```text
A man with plenty of experience in a world where measuring performance mattered.
```

**`T31`** (B03) -> `T31_narrator_b03_07.mp3`
```text
[warmly, wryly] And honestly, I understand the attraction.
```

**`T32`** (B03) -> `T32_narrator_b03_08.mp3`
```text
If a problem looks enormous, start putting numbers on it.
```

**`T33`** (B03) -> `T33_narrator_b03_09.mp3`
```text
[dryly] At least now you have something you can put in a meeting.
```

**`T34`** (B03) -> `T34_narrator_b03_10.mp3`
```text
[lightly amused] The trouble was that a forest doesn't behave like a factory.
```

**`T35`** (B03) -> `T35_narrator_b03_11.mp3`
```text
[deadpan] It doesn't come with a production dashboard.
```

**`T36`** (B03) -> `T36_narrator_b03_12.mp3`
```text
Nevertheless, Washington was about to try something remarkably ambitious: turning a vast landscape into something people could read.
```

### Beat `B04` — Scientists Enter the Picture (`SEQ-02`)
- **Ý đồ:** Chuyển từ vấn đề sang một lựa chọn thực sự, không đọc lịch sử theo kiểu danh sách; làm rõ JASON là nhóm nghiên cứu.
- **Âm thanh / Khoảng lặng (`06b`):** BGM chuyển sắc tò mò, không tick theo chữ. Hold ngắn ~1s để mắt so sánh hai hình. Sau câu “Naturally, the idea needed a name. Or several.” để cut thẳng sang B05, không chèn transition graphic thừa.

**`T37`** (B04) -> `T37_narrator_b04_01.mp3`
```text
One of the people who proposed a barrier was Roger Fisher, a Harvard law professor.
```

**`T38`** (B04) -> `T38_narrator_b04_02.mp3`
```text
[lightly amused] Not quite the profession you might expect to find at the beginning of this particular story.
```

**`T39`** (B04) -> `T39_narrator_b04_03.mp3`
```text
[curious, engaging] Look at the map.
```

**`T40`** (B04) -> `T40_narrator_b04_04.mp3`
```text
Vietnam is long and narrow, but the supply network extends through Laos next door.
```

**`T41`** (B04) -> `T41_narrator_b04_05.mp3`
```text
[observant] That is a lot more geography than the word trail suggests.
```

**`T42`** (B04) -> `T42_narrator_b04_06.mp3`
```text
McNamara also brought in a group of researchers called JASON.
```

**`T43`** (B04) -> `T43_narrator_b04_07.mp3`
```text
Physicists and other scientists were now looking at a problem the existing bombing campaign hadn't solved.
```

**`T44`** (B04) -> `T44_narrator_b04_08.mp3`
```text
In a later assessment, in nineteen sixty-seven, JASON found no measurable effect on Hanoi's ability to support military operations in the South.
```

**`T45`** (B04) -> `T45_narrator_b04_09.mp3`
```text
All that effort, and the underlying problem was still there.
```

**`T46`** (B04) -> `T46_narrator_b04_10.mp3`
```text
So let's imagine the shift in thinking.
```

**`T47`** (B04) -> `T47_narrator_b04_11.mp3`
```text
Not just a barrier across the land, but electronics gathering information about the land.
```

**`T48`** (B04) -> `T48_narrator_b04_12.mp3`
```text
A whole new layer of technology.
```

**`T49`** (B04) -> `T49_narrator_b04_13.mp3`
```text
[conversational] Naturally, the idea needed a name.
```

**`T50`** (B04) -> `T50_narrator_b04_14.mp3`
```text
[deadpan] Or several.
```

### Beat `B05` — A Name for Every Folder (`SEQ-02`)
- **Ý đồ:** Nhịp vui sau giải thích, nhưng kết thúc bằng orientation quan trọng: physical barrier không đồng nghĩa Igloo White.
- **Âm thanh / Khoảng lặng (`06b`):** Một nhịp giấy rất khẽ nếu hình có động tác mở hồ sơ, nghỉ 0.8–1s sau joke; nhạc thưa, không laugh track. Cuối beat chỉ cho thấy silhouette/chi tiết một vật, giữ reveal đầy đủ cho B06.

**`T51`** (B05) -> `T51_narrator_b05_01.mp3`
```text
In September nineteen sixty-six, Lieutenant General Alfred Starbird was put in charge of developing the barrier proposal.
```

**`T52`** (B05) -> `T52_narrator_b05_02.mp3`
```text
[lightly amused] And then came the names.
```

**`T53`** (B05) -> `T53_narrator_b05_03.mp3`
```text
Practice Nine.
```

**`T54`** (B05) -> `T54_narrator_b05_04.mp3`
```text
Illinois City.
```

**`T55`** (B05) -> `T55_narrator_b05_05.mp3`
```text
Dye Marker.
```

**`T56`** (B05) -> `T56_narrator_b05_06.mp3`
```text
Muscle Shoals.
```

**`T57`** (B05) -> `T57_narrator_b05_07.mp3`
```text
[chuckles] Apparently, the filing cabinet was having quite a year.
```

**`T58`** (B05) -> `T58_narrator_b05_08.mp3`
```text
[soft chuckle] The one to remember is Igloo White, the electronic surveillance program.
```

**`T59`** (B05) -> `T59_narrator_b05_09.mp3`
```text
The physical barrier and the electronic network were two parts of the broader idea.
```

**`T60`** (B05) -> `T60_narrator_b05_10.mp3`
```text
In Vietnamese, we often call this hàng rào điện tử McNamara.
```

**`T61`** (B05) -> `T61_narrator_b05_11.mp3`
```text
Literally, the McNamara electronic fence.
```

**`T62`** (B05) -> `T62_narrator_b05_12.mp3`
```text
[warm, lightly amused] Now, if you've spent the last few minutes picturing a giant electric fence stretching across a mountain range, I hate to disappoint you.
```

**`T63`** (B05) -> `T63_narrator_b05_13.mp3`
```text
[deadpan] That's not quite what we're looking at.
```

**`T64`** (B05) -> `T64_narrator_b05_14.mp3`
```text
In fact, one of the peculiar objects at the heart of this story looks less like part of a fence and more like something you'd find growing beside it.
```

### Beat `B06` — The Difference Between Hearing and Seeing (`SEQ-03`)
- **Ý đồ:** Khán giả tham gia bằng thử nghiệm vô hại, tự phát hiện ý nghĩa của dữ liệu; đưa thuật ngữ dễ hiểu, không kỹ thuật vận hành.
- **Âm thanh / Khoảng lặng (`06b`):** Dùng một tiếng động gia đình nguyên bản, không nhận dạng được nguồn, rồi chừa ~2s để đoán. Không dùng hiệu ứng nhí nhố khi quay lại chiến tranh; cue nhạc xuống trung tính trước vùng nhạy cảm. Chừa khoảng 2s sau “What was that?”; trước “Have a look at this” cho hiện vật vào khung rồi giữ ~1.5s. Không để joke đè lên phần mìn.

**`T65`** (B06) -> `T65_narrator_b06_01.mp3`
```text
[playful, conversational] Let's play a little game.
```

**`T66`** (B06) -> `T66_narrator_b06_02.mp3`
```text
You're in bed.
```

**`T67`** (B06) -> `T67_narrator_b06_03.mp3`
```text
Something makes a noise outside.
```

**`T68`** (B06) -> `T68_narrator_b06_04.mp3`
```text
[curious] What was that?
```

**`T69`** (B06) -> `T69_narrator_b06_05.mp3`
```text
[curious] A cat?
```

**`T70`** (B06) -> `T70_narrator_b06_06.mp3`
```text
[curious] The wind?
```

**`T71`** (B06) -> `T71_narrator_b06_07.mp3`
```text
[curious, lowering energy] Someone walking past?
```

**`T72`** (B06) -> `T72_narrator_b06_08.mp3`
```text
[dryly] You've successfully established that something happened.
```

**`T73`** (B06) -> `T73_narrator_b06_09.mp3`
```text
[deadpan, slight chuckle] Congratulations.
```

**`T74`** (B06) -> `T74_narrator_b06_10.mp3`
```text
[lightly amused] You are now the proud owner of a mystery.
```

**`T75`** (B06) -> `T75_narrator_b06_11.mp3`
```text
Electronic sensors are devices that detect changes around them.
```

**`T76`** (B06) -> `T76_narrator_b06_12.mp3`
```text
And some of the ones used in this project didn't look much like the electronics we'd recognize today.
```

**`T77`** (B06) -> `T77_narrator_b06_13.mp3`
```text
[intrigued] Have a look at this.
```

**`T78`** (B06) -> `T78_narrator_b06_14.mp3`
```text
Vietnamese veterans called them cây nhiệt đới.
```

**`T79`** (B06) -> `T79_narrator_b06_15.mp3`
```text
Tropical trees.
```

**`T80`** (B06) -> `T80_narrator_b06_16.mp3`
```text
[warmly, amused] A rather poetic name for an object that had absolutely no business growing in a forest.
```

**`T81`** (B06) -> `T81_narrator_b06_17.mp3`
```text
These weren't the only unusual devices people encountered during the war.
```

**`T82`** (B06) -> `T82_narrator_b06_18.mp3`
```text
Explosive mines were also a danger, and the distinction mattered enormously to the people on the ground.
```

**`T83`** (B06) -> `T83_narrator_b06_19.mp3`
```text
But the electronic readings themselves had to go somewhere.
```

**`T84`** (B06) -> `T84_narrator_b06_20.mp3`
```text
And that is where the scale of the whole experiment gets interesting.
```

### Beat `B07` — A Computer With Its Own Building (`SEQ-03`)
- **Ý đồ:** Đổi tầm nhìn từ vật nhỏ sang một môi trường làm việc khổng lồ; khán giả thấy giới hạn màn hình thời kỳ đó.
- **Âm thanh / Khoảng lặng (`06b`):** BGM-25 hoặc cue industrial restraint sau audition; âm máy tính tổng hợp nhẹ và mang tính gợi không gian. Cho hình tiết lộ computer room ~1.5s trước punchline. Không giữ hum đều xuyên chương. Trước “Look at that room”, ảnh toàn màn hình phải hiện đủ rõ; sau câu đùa hold ngắn, không cười giả.

**`T85`** (B07) -> `T85_narrator_b07_01.mp3`
```text
Across the Mekong from Laos, in Nakhon Phanom, Thailand, was the center of Igloo White.
```

**`T86`** (B07) -> `T86_narrator_b07_02.mp3`
```text
[with quiet fascination] Look at that room.
```

**`T87`** (B07) -> `T87_narrator_b07_03.mp3`
```text
Task Force Alpha had about four hundred Air Force personnel and two enormous IBM mainframes, the System Three-Sixty Model Sixty-Five.
```

**`T88`** (B07) -> `T88_narrator_b07_04.mp3`
```text
[lightly amused] If your first computer was a laptop, this might take a moment to process.
```

**`T89`** (B07) -> `T89_narrator_b07_05.mp3`
```text
[dryly] Back when the computer had an office.
```

**`T90`** (B07) -> `T90_narrator_b07_06.mp3`
```text
[chuckles] You just hoped for a chair.
```

**`T91`** (B07) -> `T91_narrator_b07_07.mp3`
```text
Aircraft helped carry information to the network.
```

**`T92`** (B07) -> `T92_narrator_b07_08.mp3`
```text
The people in the center had their displays and their readings, but they didn't have a live picture of the entire forest.
```

**`T93`** (B07) -> `T93_narrator_b07_09.mp3`
```text
They were trying to make sense of a distant place through a screen.
```

**`T94`** (B07) -> `T94_narrator_b07_10.mp3`
```text
To someone in the nineteen sixties, the whole setup must have looked remarkably futuristic.
```

**`T95`** (B07) -> `T95_narrator_b07_11.mp3`
```text
And there are some wonderfully peculiar ideas hiding in the history of that futuristic project.
```

### Beat `B08` — Seriously? That Was a Design Proposal? (`SEQ-03`)
- **Ý đồ:** Một câu chuyện hài tỉnh bơ cho thấy trí tưởng tượng kỹ sư và bối cảnh địa phương; không biến thành giai thoại sai về thiết bị đã triển khai.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc nhẹ có thể giảm xuống ngay trước punchline; hold 1s sau câu. Hạ hoàn toàn màu hài trước B09; không shutter, fart, boing hoặc laugh track. Gieo motif pinball bằng hình trò chơi không liên hệ thương vong; không giảng lại sau punchline. Card PROPOSED / ABANDONED giữ rõ tới cuối cảnh.

**`T96`** (B08) -> `T96_narrator_b08_01.mp3`
```text
[curious, storytelling] An American officer in nineteen seventy-one compared the electronic network to a pinball machine.
```

**`T97`** (B08) -> `T97_narrator_b08_02.mp3`
```text
You know, the arcade game with flashing lights and a score that keeps going up.
```

**`T98`** (B08) -> `T98_narrator_b08_03.mp3`
```text
Keep that image of a scoreboard in mind.
```

**`T99`** (B08) -> `T99_narrator_b08_04.mp3`
```text
We'll come back to it.
```

**`T100`** (B08) -> `T100_narrator_b08_05.mp3`
```text
[lightly amused] And then there's a design proposal that deserves its own little moment.
```

**`T101`** (B08) -> `T101_narrator_b08_06.mp3`
```text
A later American Air Force magazine article describes an idea for sensors shaped like dog droppings.
```

**`T102`** (B08) -> `T102_narrator_b08_07.mp3`
```text
[deadpan] Yes.
```

**`T103`** (B08) -> `T103_narrator_b08_08.mp3`
```text
[dryly] That's what the engineers were considering.
```

**`T104`** (B08) -> `T104_narrator_b08_09.mp3`
```text
The proposal was reportedly abandoned when it became clear that the disguise didn't fit the trail.
```

**`T105`** (B08) -> `T105_narrator_b08_10.mp3`
```text
[amused, incredulous] The article even says there weren't dogs there.
```

**`T106`** (B08) -> `T106_narrator_b08_11.mp3`
```text
[chuckles, wryly] Imagine having to put that in the project cancellation email.
```

**`T107`** (B08) -> `T107_narrator_b08_12.mp3`
```text
[deadpan] That particular idea went nowhere.
```

**`T108`** (B08) -> `T108_narrator_b08_13.mp3`
```text
The larger project, however, was moving forward.
```

**`T109`** (B08) -> `T109_narrator_b08_14.mp3`
```text
[measured, shifting tone] And the war was taking a very different turn.
```

### Beat `B09` — The Wall That Didn't Become the Whole Story (`SEQ-03`)
- **Ý đồ:** Giải quyết số phận phần hàng rào vật lý sớm, chuyển sang điện tử; tránh nhầm thời điểm kết thúc.
- **Âm thanh / Khoảng lặng (`06b`):** [STRICT NO-HUMOR ZONE] Chuyển nhạc trung tính, không drone dọa nạt hoặc tiếng máy bay giả; 2s hình không VO trước khi kể thay đổi chính sách.

**`T110`** (B09) -> `T110_narrator_b09_01.mp3`
```text
[calm, measured] Work on the physical barrier began in nineteen sixty-seven.
```

**`T111`** (B09) -> `T111_narrator_b09_02.mp3`
```text
[sober] Heavy fighting around Khe Sanh complicated the effort, and American accounts describe the surveillance program being used in that broader conflict.
```

**`T112`** (B09) -> `T112_narrator_b09_03.mp3`
```text
Then, in nineteen sixty-eight, McNamara left office.
```

**`T113`** (B09) -> `T113_narrator_b09_04.mp3`
```text
[measured] The physical barrier along the demilitarized zone, the area separating North and South Vietnam, was never completed as originally envisioned.
```

**`T114`** (B09) -> `T114_narrator_b09_05.mp3`
```text
By the following year that part of the plan had been shelved.
```

**`T115`** (B09) -> `T115_narrator_b09_06.mp3`
```text
You might think that's the end of the story.
```

**`T116`** (B09) -> `T116_narrator_b09_07.mp3`
```text
[calm, measured] But no.
```

**`T117`** (B09) -> `T117_narrator_b09_08.mp3`
```text
The electronics had a life of their own.
```

**`T118`** (B09) -> `T118_narrator_b09_09.mp3`
```text
The American air campaign Commando Hunt focused on disrupting the supply network in Laos.
```

**`T119`** (B09) -> `T119_narrator_b09_10.mp3`
```text
Electronic surveillance became part of that effort.
```

**`T120`** (B09) -> `T120_narrator_b09_11.mp3`
```text
So the fence that never became the wall people originally imagined survived in another form.
```

**`T121`** (B09) -> `T121_narrator_b09_12.mp3`
```text
We've spent quite a while looking at that world from the American side of the screen.
```

**`T122`** (B09) -> `T122_narrator_b09_13.mp3`
```text
[warmly, reflective] Let's go somewhere else.
```

### Beat `B10` — Across the Mekong — Trường Sơn (`SEQ-04`)
- **Ý đồ:** Đưa điểm nhìn Việt Nam thành trải nghiệm không gian và con người; mở chương bằng hình và âm thanh thay vì câu hỏi mới.
- **Âm thanh / Khoảng lặng (`06b`):** 2–3s đoạn không thoại; room tone hoặc ambience rừng được ghi là thiết kế, không radio chiến trường giả. Motif nhạc mở ấm dần, không nhạc chiến thắng. Sau “Just look at the land”, để 3–4s cảnh núi/rừng với âm nhạc và ambience, không đọc thêm.

**`T123`** (B10) -> `T123_narrator_b10_01.mp3`
```text
[warmly, unhurried] Trường Sơn.
```

**`T124`** (B10) -> `T124_narrator_b10_02.mp3`
```text
[warm, conversational] That's the name I want you to remember.
```

**`T125`** (B10) -> `T125_narrator_b10_03.mp3`
```text
It's the mountain range associated with this whole network, and in Vietnam it carries a meaning far beyond geography.
```

**`T126`** (B10) -> `T126_narrator_b10_04.mp3`
```text
[observant] In English, the Ho Chi Minh Trail sounds like one little path.
```

**`T127`** (B10) -> `T127_narrator_b10_05.mp3`
```text
Look at this landscape, though.
```

**`T128`** (B10) -> `T128_narrator_b10_06.mp3`
```text
We're talking about a network of routes across mountains and forests, extending into Laos.
```

**`T129`** (B10) -> `T129_narrator_b10_07.mp3`
```text
Group Five-Fifty-Nine was established in nineteen fifty-nine to develop the supply corridor.
```

**`T130`** (B10) -> `T130_narrator_b10_08.mp3`
```text
Over the years, the network grew.
```

**`T131`** (B10) -> `T131_narrator_b10_09.mp3`
```text
But for Vietnamese people, Trường Sơn brings to mind more than a transport organization.
```

**`T132`** (B10) -> `T132_narrator_b10_10.mp3`
```text
It also evokes the generations of people who worked there, the roads they maintained, and the memories they brought home.
```

**`T133`** (B10) -> `T133_narrator_b10_11.mp3`
```text
[reflective] For a moment, forget the computer room.
```

**`T134`** (B10) -> `T134_narrator_b10_12.mp3`
```text
[warmly, unhurried] Just look at the land.
```

### Beat `B11` — Work That Had to Continue (`SEQ-04`)
- **Ý đồ:** Khoảng lặng cảm xúc, cho thấy stakes con người; không lặp luận điểm bằng lời giảng.
- **Âm thanh / Khoảng lặng (`06b`):** [STRICT NO-HUMOR ZONE] Nhạc thưa/rút về room tone khi đề cập mất mát. Hai đoạn không thoại dự kiến ~2s và ~1.5s; không tiếng nổ giả, không nhạc ép bi kịch.

**`T135`** (B11) -> `T135_narrator_b11_01.mp3`
```text
[calm, measured] A road doesn't repair itself.
```

**`T136`** (B11) -> `T136_narrator_b11_02.mp3`
```text
Somebody has to go out and do the work, and in the middle of a war that very ordinary job becomes anything but ordinary.
```

**`T137`** (B11) -> `T137_narrator_b11_03.mp3`
```text
[sober, respectful] Vietnamese veterans describe damaged roads, dangerous conditions, colleagues who were killed or wounded, and unfamiliar objects left in the landscape.
```

**`T138`** (B11) -> `T138_narrator_b11_04.mp3`
```text
They didn't have the luxury of walking past a problem and waiting for someone else to deal with it.
```

**`T139`** (B11) -> `T139_narrator_b11_05.mp3`
```text
One of those men was the engineer we met at the beginning of our story.
```

**`T140`** (B11) -> `T140_narrator_b11_06.mp3`
```text
[warmly, measured] Nguyễn Bá Tòng.
```

**`T141`** (B11) -> `T141_narrator_b11_07.mp3`
```text
And it was his recollection of an electronic device that eventually brought us back to our little transistor radio.
```

### Beat `B12` — Meet Nguyễn Bá Tòng (`SEQ-05`)
- **Ý đồ:** Trả lại chủ thể đã gieo ở mở đầu; giới thiệu ngắn, rõ vì sao lời kể của ông quan trọng, không hư cấu tâm lý.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc discovery trở lại rất nhẹ, không trailer hit. Có khoảng thở 1s trước tên người; nghe kiểm phát âm Nguyễn Bá Tòng và U Bò.

**`T142`** (B12) -> `T142_narrator_b12_01.mp3`
```text
Tòng was serving with a Trường Sơn engineering unit in nineteen seventy, at a place called U Bò.
```

**`T143`** (B12) -> `T143_narrator_b12_02.mp3`
```text
His later recollection describes something rather unexpected among the objects his unit encountered in an area affected by bombing.
```

**`T144`** (B12) -> `T144_narrator_b12_03.mp3`
```text
It wasn't what they had expected to find.
```

**`T145`** (B12) -> `T145_narrator_b12_04.mp3`
```text
It looked like a strange object that belonged in the forest, and yet it clearly didn't.
```

**`T146`** (B12) -> `T146_narrator_b12_05.mp3`
```text
If you grew up reading Vietnamese accounts of the war, you'll recognize the word chiến công, a wartime achievement.
```

**`T147`** (B12) -> `T147_narrator_b12_06.mp3`
```text
But those accounts often have a smaller, more surprising story somewhere inside them.
```

**`T148`** (B12) -> `T148_narrator_b12_07.mp3`
```text
Take away the big historical title for a moment, and here are ordinary people confronted with something entirely unfamiliar.
```

**`T149`** (B12) -> `T149_narrator_b12_08.mp3`
```text
Today, we have the advantage of knowing what we're looking at.
```

**`T150`** (B12) -> `T150_narrator_b12_09.mp3`
```text
Let's have a closer look.
```

### Beat `B13` — The Museum Label That Wasn't There (`SEQ-05`)
- **Ý đồ:** Visual reveal: cảm nhận sự khác biệt giữa hiện vật đã có chú thích và sự không chắc chắn khi gặp vật lạ; không kể chi tiết kỹ thuật.
- **Âm thanh / Khoảng lặng (`06b`):** Để hình tự kể 2s trước lời mở; room tone nhẹ nếu cần, nhạc giữ tò mò. Dứt câu cuối bằng ngắt để cut sang radio. Reveal tên hiện vật sau câu “What would you call it?” và 1.5–2s nhìn; không phơi đáp án trước câu hỏi.

**`T151`** (B13) -> `T151_narrator_b13_01.mp3`
```text
[lightly amused] One thing I appreciate about museums is the little label.
```

**`T152`** (B13) -> `T152_narrator_b13_02.mp3`
```text
Name.
```

**`T153`** (B13) -> `T153_narrator_b13_03.mp3`
```text
Date.
```

**`T154`** (B13) -> `T154_narrator_b13_04.mp3`
```text
What it does.
```

**`T155`** (B13) -> `T155_narrator_b13_05.mp3`
```text
[dryly] Somebody has done all the difficult thinking for you.
```

**`T156`** (B13) -> `T156_narrator_b13_06.mp3`
```text
[chuckles] Excellent service, really.
```

**`T157`** (B13) -> `T157_narrator_b13_07.mp3`
```text
[curious] Now look at this strange-looking object without reading the label.
```

**`T158`** (B13) -> `T158_narrator_b13_08.mp3`
```text
[genuinely curious] What would you call it?
```

**`T159`** (B13) -> `T159_narrator_b13_09.mp3`
```text
The men in Trường Sơn had a name for these devices: tropical trees.
```

**`T160`** (B13) -> `T160_narrator_b13_10.mp3`
```text
And Tòng's recollection describes his unit encountering one of these unfamiliar pieces of electronic surveillance equipment.
```

**`T161`** (B13) -> `T161_narrator_b13_11.mp3`
```text
The peculiar appearance, the Vietnamese nickname, the enormous computer network on the other side.
```

**`T162`** (B13) -> `T162_narrator_b13_12.mp3`
```text
All those pieces from the beginning of our story are finally coming together.
```

**`T163`** (B13) -> `T163_narrator_b13_13.mp3`
```text
There's just one missing.
```

**`T164`** (B13) -> `T164_narrator_b13_14.mp3`
```text
And unlike this thing, you wouldn't need a museum label to recognize it.
```

### Beat `B14` — The Radio Returns — The Account, Not a Verdict (`SEQ-05`)
- **Ý đồ:** Payoff chính: đưa giai thoại đúng mức chứng cứ, đủ rõ và có sự tương phản; không giảng lại nguyên lý hay mô phỏng quy trình đánh lừa.
- **Âm thanh / Khoảng lặng (`06b`):** Âm radio abstract reprise ngắn, rồi rút khi chuyển sang hệ quả. Giữ 1.5–2s sau câu kể kết quả; không fake broadcast, tiếng bom, stinger thắng lợi hay cue hài trong đoạn tổn hại. Cắt về radio đúng câu “The radio.”, sau khoảng nghỉ lấy lại motif ở B01. Tục ngữ giải nghĩa ngắn, không dùng cue triumphant.

**`T165`** (B14) -> `T165_narrator_b14_01.mp3`
```text
[intrigued] The radio.
```

**`T166`** (B14) -> `T166_narrator_b14_02.mp3`
```text
[warm, conversational] Remember the radio from the beginning?
```

**`T167`** (B14) -> `T167_narrator_b14_03.mp3`
```text
In the story Tòng later told, which was published by a Vietnamese veterans' publication, an ordinary transistor radio became part of his unit's attempt to mislead the electronic surveillance system.
```

**`T168`** (B14) -> `T168_narrator_b14_04.mp3`
```text
The result, according to his recollection?
```

**`T169`** (B14) -> `T169_narrator_b14_05.mp3`
```text
American bombing, while the supply traffic continued elsewhere.
```

**`T170`** (B14) -> `T170_narrator_b14_06.mp3`
```text
Think back to that room in Thailand.
```

**`T171`** (B14) -> `T171_narrator_b14_07.mp3`
```text
All those machines, all that ambition.
```

**`T172`** (B14) -> `T172_narrator_b14_08.mp3`
```text
And here, in the story of a Vietnamese road crew, a little piece of consumer electronics had made its way into the picture.
```

**`T173`** (B14) -> `T173_narrator_b14_09.mp3`
```text
[warmly, amused] There's a Vietnamese expression I think fits the irony rather nicely: gậy ông đập lưng ông.
```

**`T174`** (B14) -> `T174_narrator_b14_10.mp3`
```text
[lightly amused] Literally, your own stick hits you in the back.
```

**`T175`** (B14) -> `T175_narrator_b14_11.mp3`
```text
In English, you'd probably just say your plan backfired.
```

**`T176`** (B14) -> `T176_narrator_b14_12.mp3`
```text
[chuckles, observant] Of all the things you'd expect to find in the story of a vast electronic surveillance project, who would pick a little radio?
```

**`T177`** (B14) -> `T177_narrator_b14_13.mp3`
```text
And Vietnamese recollections from the trail have another kind of irony in them.
```

**`T178`** (B14) -> `T178_narrator_b14_14.mp3`
```text
One that doesn't involve electronics at all.
```

### Beat `B15` — People, Not Just Gadgets (`SEQ-05`)
- **Ý đồ:** Mở rộng câu chuyện từ nghịch lý radio đến công việc và suy nghĩ của con người; nối hai nguồn thay vì nhồi mẹo chiến trường.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc trung tính ấm, không sử dụng SFX nổ hoặc máy phát. ~1.5s cho ảnh đường và người lao động tự kể; không punchline trên hậu quả chiến tranh. Kết bằng motif pinball quay lại, dẫn trực tiếp vào 3 con số B16.

**`T179`** (B15) -> `T179_narrator_b15_01.mp3`
```text
Some veterans describe road crews making use of stone left behind by the very destruction around them.
```

**`T180`** (B15) -> `T180_narrator_b15_02.mp3`
```text
In a place where road materials were needed and the roads had to keep functioning, there's a rather grim irony in that.
```

**`T181`** (B15) -> `T181_narrator_b15_03.mp3`
```text
That's one of the things that strikes me when I read Vietnamese recollections of Trường Sơn.
```

**`T182`** (B15) -> `T182_narrator_b15_04.mp3`
```text
So much of the story isn't about spectacular machinery.
```

**`T183`** (B15) -> `T183_narrator_b15_05.mp3`
```text
It's about doing an ordinary job in circumstances that were anything but ordinary.
```

**`T184`** (B15) -> `T184_narrator_b15_06.mp3`
```text
What's particularly interesting is that we're not only hearing about unreliable information from Vietnam.
```

**`T185`** (B15) -> `T185_narrator_b15_07.mp3`
```text
An American air-power history also acknowledges that the surveillance network received misleading readings.
```

**`T186`** (B15) -> `T186_narrator_b15_08.mp3`
```text
So let's return to that pinball machine.
```

**`T187`** (B15) -> `T187_narrator_b15_09.mp3`
```text
Remember the flashing lights and the score going up?
```

**`T188`** (B15) -> `T188_narrator_b15_10.mp3`
```text
Well, there's a scoreboard in this story too.
```

**`T189`** (B15) -> `T189_narrator_b15_11.mp3`
```text
And it's rather impressive.
```

### Beat `B16` — The Scoreboard on Paper (`SEQ-06`)
- **Ý đồ:** Payoff tuyến kết quả: để khán giả đọc con số trước, phát hiện khoảng cách giữa reported/verified; dùng joke văn phòng, không châm biếm thương vong.
- **Âm thanh / Khoảng lặng (`06b`):** BGM thưa, bỏ tick từng số. ~2s cho khán giả nhìn chart trước câu hỏi. Sau câu đùa không SFX; nhạc lắng như một lần phát hiện. Giữ khoảng ngừng sau 3 con số, không đọc label trước khi người xem thấy. Motif scoreboard quay lại vừa đủ để hiểu callback.

**`T190`** (B16) -> `T190_narrator_b16_01.mp3`
```text
[measured] Six thousand.
```

**`T191`** (B16) -> `T191_narrator_b16_02.mp3`
```text
[measured] Ten thousand.
```

**`T192`** (B16) -> `T192_narrator_b16_03.mp3`
```text
[measured] Twenty thousand.
```

**`T193`** (B16) -> `T193_narrator_b16_04.mp3`
```text
Those were the successive figures Seventh Air Force reported for trucks destroyed or damaged over three dry seasons.
```

**`T194`** (B16) -> `T194_narrator_b16_05.mp3`
```text
[dryly, slight smile] Not a bad-looking graph, is it?
```

**`T195`** (B16) -> `T195_narrator_b16_06.mp3`
```text
[chuckles, wryly] The sort of graph that gets an approving nod in a meeting before anyone opens the spreadsheet.
```

**`T196`** (B16) -> `T196_narrator_b16_07.mp3`
```text
But look at the label.
```

**`T197`** (B16) -> `T197_narrator_b16_08.mp3`
```text
Reported destroyed or damaged.
```

**`T198`** (B16) -> `T198_narrator_b16_09.mp3`
```text
These were estimates for the broader campaign, not a tally that could simply be credited to Igloo White.
```

**`T199`** (B16) -> `T199_narrator_b16_10.mp3`
```text
And those reports had their doubters.
```

**`T200`** (B16) -> `T200_narrator_b16_11.mp3`
```text
A later American air-power history describes congressional staff reducing the claims by around thirty percent, while intelligence analysts applied a much larger reduction of roughly seventy-five percent.
```

**`T201`** (B16) -> `T201_narrator_b16_12.mp3`
```text
[dryly] Quite a difference of opinion for people looking at the same war.
```

**`T202`** (B16) -> `T202_narrator_b16_13.mp3`
```text
None of those figures gives us a perfect count.
```

**`T203`** (B16) -> `T203_narrator_b16_14.mp3`
```text
But the part that interests me is what's happening beyond the chart.
```

**`T204`** (B16) -> `T204_narrator_b16_15.mp3`
```text
If we put those numbers aside, what was happening to the network itself?
```

### Beat `B17` — The Network Beyond the Numbers (`SEQ-06`)
- **Ý đồ:** Mở rộng từ scoreboard đến lịch sử, không khẳng định phiến diện mọi biện pháp vô hiệu. Trả motif bản đồ và con người.
- **Âm thanh / Khoảng lặng (`06b`):** Motif Trường Sơn trở lại, dùng phần nhạc có chiều sâu chứ không triumph. 2s non-VO tư liệu người và đường trước chuyển 1972.

**`T205`** (B17) -> `T205_narrator_b17_01.mp3`
```text
[observant] It was still growing.
```

**`T206`** (B17) -> `T206_narrator_b17_02.mp3`
```text
Vietnamese commander Đồng Sĩ Nguyên later recalled the extraordinary difficulty of maintaining the network.
```

**`T207`** (B17) -> `T207_narrator_b17_03.mp3`
```text
The roads kept changing as people tried to keep them functioning.
```

**`T208`** (B17) -> `T208_narrator_b17_04.mp3`
```text
That's an aspect of Trường Sơn I wish more people outside Vietnam knew about.
```

**`T209`** (B17) -> `T209_narrator_b17_05.mp3`
```text
When we talk about the trail, we're often talking about a single line on a map.
```

**`T210`** (B17) -> `T210_narrator_b17_06.mp3`
```text
But a single line leaves out most of the story.
```

**`T211`** (B17) -> `T211_narrator_b17_07.mp3`
```text
There were people behind every bit of work that kept it going.
```

**`T212`** (B17) -> `T212_narrator_b17_08.mp3`
```text
The bombing did real damage, and the human cost was real.
```

**`T213`** (B17) -> `T213_narrator_b17_09.mp3`
```text
Neither of those truths disappears just because the network continued.
```

**`T214`** (B17) -> `T214_narrator_b17_10.mp3`
```text
The computer room and the road crews were operating in the same war.
```

**`T215`** (B17) -> `T215_narrator_b17_11.mp3`
```text
The extraordinary thing is how different that war looked depending on which side of the screen you were standing on.
```

### Beat `B18` — The Machines Go Quiet (`SEQ-06`)
- **Ý đồ:** Khép tiến trình thời gian, cho cảm xúc chuyển từ ồn ào công nghệ sang lịch sử con người; không đọc thêm danh sách số liệu.
- **Âm thanh / Khoảng lặng (`06b`):** BGM lắng từ industrial motif về texture thưa; 2s không lời khi thiết bị biến khỏi hình. Không card-close. Từ câu “The machines eventually fell silent”, hạ dần texture công nghiệp, cho nhạc thưa và 2s không lời.

**`T216`** (B18) -> `T216_narrator_b18_01.mp3`
```text
By nineteen seventy-two, Commando Hunt was coming to an end.
```

**`T217`** (B18) -> `T217_narrator_b18_02.mp3`
```text
The electronic program was also winding down as America's role in the war changed.
```

**`T218`** (B18) -> `T218_narrator_b18_03.mp3`
```text
[sober, measured] Then came January nineteen seventy-three and the Paris Peace Accords.
```

**`T219`** (B18) -> `T219_narrator_b18_04.mp3`
```text
American military involvement was drawing to a close, although Vietnam's war wasn't over.
```

**`T220`** (B18) -> `T220_narrator_b18_05.mp3`
```text
[reflective] The machines eventually fell silent.
```

**`T221`** (B18) -> `T221_narrator_b18_06.mp3`
```text
[warmly, reflective] But the memories of the people who had encountered them didn't.
```

**`T222`** (B18) -> `T222_narrator_b18_07.mp3`
```text
And that brings us to a photograph I think is worth looking at.
```

### Beat `B19` — The Man in the Photograph (`SEQ-07`)
- **Ý đồ:** Khép tuyến Nguyễn Bá Tòng và định vị nhân văn, không tạo giật gân hoặc suy đoán ngày vinh danh.
- **Âm thanh / Khoảng lặng (`06b`):** [STRICT NO-HUMOR ZONE] Nhạc ấm trung tính, không epic/hùng tráng; chừa 2s trên ảnh. Không hiệu ứng giả ghi âm nhân vật. Nếu ảnh chưa cleared, không thu các câu phụ thuộc ảnh; thay bằng tư liệu xác minh được và viết lại anchor B18/B19 trước TTS.

**`T223`** (B19) -> `T223_narrator_b19_01.mp3`
```text
Here is Nguyễn Bá Tòng beside one of those remarkable objects in a museum.
```

**`T224`** (B19) -> `T224_narrator_b19_02.mp3`
```text
He went on to receive the title Hero of the People's Armed Forces and later became a major general.
```

**`T225`** (B19) -> `T225_narrator_b19_03.mp3`
```text
The strange little object beside him is part of the history he lived through.
```

**`T226`** (B19) -> `T226_narrator_b19_04.mp3`
```text
[warmly, sincere] I find that picture rather moving.
```

**`T227`** (B19) -> `T227_narrator_b19_05.mp3`
```text
We've spent so much time looking at photographs of equipment, huge computer rooms and impressive charts.
```

**`T228`** (B19) -> `T228_narrator_b19_06.mp3`
```text
[warmly, reflective] Here, finally, is the human being whose recollection gave us our story.
```

**`T229`** (B19) -> `T229_narrator_b19_07.mp3`
```text
For me, that's what gives an ordinary object its power.
```

**`T230`** (B19) -> `T230_narrator_b19_08.mp3`
```text
[reflective] It can take us somewhere, if we know whose story it belongs to.
```

### Beat `B20` — One Object, A Different Way to See It (`SEQ-07`)
- **Ý đồ:** Kết bằng trải nghiệm và một phản chiếu có cá tính, không rao giảng; trả callback tiếng động đời thường một lần, chừa hình kết.
- **Âm thanh / Khoảng lặng (`06b`):** Nhạc reprise motif mở hơi ấm, nhường khoảng thở sau câu kết. Hold dự kiến ~3s; không shutter, card close hay âm đóng sách mặc định. Dùng tiếng động đời thường rất khẽ từ B06 (nếu phù hợp), callback không lặp đoạn giải thích; kết bằng hình 3s trước CTA.

**`T231`** (B20) -> `T231_narrator_b20_01.mp3`
```text
So we end up with two objects.
```

**`T232`** (B20) -> `T232_narrator_b20_02.mp3`
```text
A tropical tree that wasn't a tree.
```

**`T233`** (B20) -> `T233_narrator_b20_03.mp3`
```text
And a radio that wandered into a rather unexpected chapter of history.
```

**`T234`** (B20) -> `T234_narrator_b20_04.mp3`
```text
[warmly, amused] Remember that noise outside your bedroom?
```

**`T235`** (B20) -> `T235_narrator_b20_05.mp3`
```text
[dryly, with a slight smile] Turns out hearing something and knowing what it means are two very different things.
```

**`T236`** (B20) -> `T236_narrator_b20_06.mp3`
```text
[lightly amused, reflective] The next time a beautifully formatted chart assures you everything is going exactly according to plan, spare a thought for that little radio in Trường Sơn.
```

**`T237`** (B20) -> `T237_narrator_b20_07.mp3`
```text
[chuckles warmly] I know I will.
```

### Beat `B22` — Closing CTA — Native End Screen (`SEQ-07`)
- **Ý đồ:** CTA riêng sau kết cảm xúc; nghỉ ngắn trước khi mời theo dõi, không bóp phần kết hoặc kéo dài bằng thoại.
- **Âm thanh / Khoảng lặng (`06b`):** BGM-11 hoặc reprise đã audition, fade tự nhiên. Không SFX. Giữ phần end screen không thoại theo bản dựng và yêu cầu nền tảng.

**`T238`** (B22) -> `T238_narrator_b22_01.mp3`
```text
[warm, conversational] If you'd like to discover more stories through Vietnamese eyes, subscribe to Where They Stood.
```

**`T239`** (B22) -> `T239_narrator_b22_02.mp3`
```text
[warmly] I'll see you in the next one.
```

---

## 4b. Hồ sơ Diễn xuất Có Tag (`EXPRESSIVE_TAGGED` · Eleven v4 Performance-First)

> **Ghi chú:** `53/239` câu (`22%`) gắn chỉ đạo diễn xuất ngắn tự nhiên. Strip toàn bộ `[...]` phải khớp **`1:1`** với `§3b` và `§4`.

```tsv
id	payload
T01	[conversational] A transistor radio.
T02	The kind you bought to listen to the news, catch a song, and annoy everyone else in the house.
T03	[curious] And on the other side?
T04	An American military project with an initial price estimate of about a billion dollars.
T05	Those are two very different shopping budgets.
T06	But in a story remembered by Vietnamese engineer Nguyễn Bá Tòng, a little radio became part of an episode in which America's electronic surveillance system was misled.
T07	The bombs fell.
T08	His story says the supply traffic carried on.
T09	I love the sheer absurdity of those two objects being in the same story.
T10	One belongs on a kitchen shelf.
T11	The other belonged to one of the most ambitious military experiments of the nineteen sixties.
T12	[curious] So how on earth did they meet in the mountains of Vietnam and Laos?
T13	[thoughtfully] Well, it starts with a man who had rather a lot of confidence in numbers.
T14	[conversational] Meet Robert McNamara, America's secretary of defense.
T15	In nineteen sixty-six, he was backing a barrier project that would use electronics to help interrupt the movement of people and supplies from North Vietnam to the South.
T16	The larger proposal came with that eye-watering billion-dollar estimate.
T17	Imagine hearing the pitch.
T18	[curious] Instead of simply looking at the forest, what if you could get information about what was happening inside it, from somewhere else entirely?
T19	For the nineteen sixties, that was a striking idea.
T20	[warmly] I'm Vietnamese, and when I tell this story, I want to take you to both sides — the people reading screens in Thailand, and the people living beneath the trees of Trường Sơn.
T21	If you enjoy discovering history this way, come along for more.
T22	[warmly] Subscribe to Where They Stood.
T23	Right.
T24	First, we need to understand why Washington was looking for a new answer in the first place.
T25	By early nineteen sixty-six, Operation Rolling Thunder, the American bombing campaign against North Vietnam, had been going on for almost a year.
T26	Bridges and infrastructure had been hit repeatedly.
T27	Yet supplies were still moving south.
T28	Now, McNamara hadn't always worked at the Pentagon.
T29	Before that, he had been president of the Ford Motor Company.
T30	A man with plenty of experience in a world where measuring performance mattered.
T31	And honestly, I understand the attraction.
T32	If a problem looks enormous, start putting numbers on it.
T33	At least now you have something you can put in a meeting.
T34	The trouble was that a forest doesn't behave like a factory.
T35	It doesn't come with a production dashboard.
T36	[thoughtfully] Nevertheless, Washington was about to try something remarkably ambitious: turning a vast landscape into something people could read.
T37	One of the people who proposed a barrier was Roger Fisher, a Harvard law professor.
T38	Not quite the profession you might expect to find at the beginning of this particular story.
T39	Look at the map.
T40	Vietnam is long and narrow, but the supply network extends through Laos next door.
T41	That is a lot more geography than the word trail suggests.
T42	McNamara also brought in a group of researchers called JASON.
T43	Physicists and other scientists were now looking at a problem the existing bombing campaign hadn't solved.
T44	In a later assessment, in nineteen sixty-seven, JASON found no measurable effect on Hanoi's ability to support military operations in the South.
T45	All that effort, and the underlying problem was still there.
T46	So let's imagine the shift in thinking.
T47	Not just a barrier across the land, but electronics gathering information about the land.
T48	A whole new layer of technology.
T49	Naturally, the idea needed a name.
T50	Or several.
T51	In September nineteen sixty-six, Lieutenant General Alfred Starbird was put in charge of developing the barrier proposal.
T52	And then came the names.
T53	Practice Nine.
T54	Illinois City.
T55	Dye Marker.
T56	Muscle Shoals.
T57	[lightly amused] Apparently, the filing cabinet was having quite a year.
T58	The one to remember is Igloo White, the electronic surveillance program.
T59	The physical barrier and the electronic network were two parts of the broader idea.
T60	In Vietnamese, we often call this hàng rào điện tử McNamara.
T61	Literally, the McNamara electronic fence.
T62	Now, if you've spent the last few minutes picturing a giant electric fence stretching across a mountain range, I hate to disappoint you.
T63	That's not quite what we're looking at.
T64	In fact, one of the peculiar objects at the heart of this story looks less like part of a fence and more like something you'd find growing beside it.
T65	[conversational] Let's play a little game.
T66	You're in bed.
T67	Something makes a noise outside.
T68	[curious] What was that?
T69	[curious] A cat?
T70	[curious] The wind?
T71	[curious] Someone walking past?
T72	You've successfully established that something happened.
T73	Congratulations.
T74	You are now the proud owner of a mystery.
T75	Electronic sensors are devices that detect changes around them.
T76	And some of the ones used in this project didn't look much like the electronics we'd recognize today.
T77	Have a look at this.
T78	[intrigued] Vietnamese veterans called them cây nhiệt đới.
T79	[intrigued] Tropical trees.
T80	A rather poetic name for an object that had absolutely no business growing in a forest.
T81	These weren't the only unusual devices people encountered during the war.
T82	Explosive mines were also a danger, and the distinction mattered enormously to the people on the ground.
T83	But the electronic readings themselves had to go somewhere.
T84	And that is where the scale of the whole experiment gets interesting.
T85	Across the Mekong from Laos, in Nakhon Phanom, Thailand, was the center of Igloo White.
T86	Look at that room.
T87	Task Force Alpha had about four hundred Air Force personnel and two enormous IBM mainframes, the System Three-Sixty Model Sixty-Five.
T88	If your first computer was a laptop, this might take a moment to process.
T89	Back when the computer had an office.
T90	[lightly amused] You just hoped for a chair.
T91	Aircraft helped carry information to the network.
T92	The people in the center had their displays and their readings, but they didn't have a live picture of the entire forest.
T93	They were trying to make sense of a distant place through a screen.
T94	To someone in the nineteen sixties, the whole setup must have looked remarkably futuristic.
T95	And there are some wonderfully peculiar ideas hiding in the history of that futuristic project.
T96	[curious] An American officer in nineteen seventy-one compared the electronic network to a pinball machine.
T97	You know, the arcade game with flashing lights and a score that keeps going up.
T98	Keep that image of a scoreboard in mind.
T99	We'll come back to it.
T100	And then there's a design proposal that deserves its own little moment.
T101	[deadpan] A later American Air Force magazine article describes an idea for sensors shaped like dog droppings.
T102	Yes.
T103	That's what the engineers were considering.
T104	The proposal was reportedly abandoned when it became clear that the disguise didn't fit the trail.
T105	The article even says there weren't dogs there.
T106	[deadpan] Imagine having to put that in the project cancellation email.
T107	That particular idea went nowhere.
T108	The larger project, however, was moving forward.
T109	And the war was taking a very different turn.
T110	[calm, measured] Work on the physical barrier began in nineteen sixty-seven.
T111	Heavy fighting around Khe Sanh complicated the effort, and American accounts describe the surveillance program being used in that broader conflict.
T112	Then, in nineteen sixty-eight, McNamara left office.
T113	The physical barrier along the demilitarized zone, the area separating North and South Vietnam, was never completed as originally envisioned.
T114	By the following year that part of the plan had been shelved.
T115	You might think that's the end of the story.
T116	But no.
T117	The electronics had a life of their own.
T118	The American air campaign Commando Hunt focused on disrupting the supply network in Laos.
T119	Electronic surveillance became part of that effort.
T120	So the fence that never became the wall people originally imagined survived in another form.
T121	We've spent quite a while looking at that world from the American side of the screen.
T122	[reflective] Let's go somewhere else.
T123	[warm, conversational] Trường Sơn.
T124	That's the name I want you to remember.
T125	It's the mountain range associated with this whole network, and in Vietnam it carries a meaning far beyond geography.
T126	In English, the Ho Chi Minh Trail sounds like one little path.
T127	Look at this landscape, though.
T128	We're talking about a network of routes across mountains and forests, extending into Laos.
T129	Group Five-Fifty-Nine was established in nineteen fifty-nine to develop the supply corridor.
T130	Over the years, the network grew.
T131	But for Vietnamese people, Trường Sơn brings to mind more than a transport organization.
T132	It also evokes the generations of people who worked there, the roads they maintained, and the memories they brought home.
T133	For a moment, forget the computer room.
T134	[thoughtfully] Just look at the land.
T135	[calm, measured] A road doesn't repair itself.
T136	Somebody has to go out and do the work, and in the middle of a war that very ordinary job becomes anything but ordinary.
T137	[sober] Vietnamese veterans describe damaged roads, dangerous conditions, colleagues who were killed or wounded, and unfamiliar objects left in the landscape.
T138	They didn't have the luxury of walking past a problem and waiting for someone else to deal with it.
T139	One of those men was the engineer we met at the beginning of our story.
T140	Nguyễn Bá Tòng.
T141	[reflective] And it was his recollection of an electronic device that eventually brought us back to our little transistor radio.
T142	[warm, conversational] Tòng was serving with a Trường Sơn engineering unit in nineteen seventy, at a place called U Bò.
T143	His later recollection describes something rather unexpected among the objects his unit encountered in an area affected by bombing.
T144	It wasn't what they had expected to find.
T145	It looked like a strange object that belonged in the forest, and yet it clearly didn't.
T146	If you grew up reading Vietnamese accounts of the war, you'll recognize the word chiến công, a wartime achievement.
T147	But those accounts often have a smaller, more surprising story somewhere inside them.
T148	Take away the big historical title for a moment, and here are ordinary people confronted with something entirely unfamiliar.
T149	Today, we have the advantage of knowing what we're looking at.
T150	Let's have a closer look.
T151	[lightly amused] One thing I appreciate about museums is the little label.
T152	Name.
T153	Date.
T154	What it does.
T155	Somebody has done all the difficult thinking for you.
T156	[lightly amused] Excellent service, really.
T157	Now look at this strange-looking object without reading the label.
T158	[curious] What would you call it?
T159	[intrigued] The men in Trường Sơn had a name for these devices: tropical trees.
T160	And Tòng's recollection describes his unit encountering one of these unfamiliar pieces of electronic surveillance equipment.
T161	The peculiar appearance, the Vietnamese nickname, the enormous computer network on the other side.
T162	All those pieces from the beginning of our story are finally coming together.
T163	There's just one missing.
T164	[thoughtfully] And unlike this thing, you wouldn't need a museum label to recognize it.
T165	The radio.
T166	[curious] Remember the radio from the beginning?
T167	In the story Tòng later told, which was published by a Vietnamese veterans' publication, an ordinary transistor radio became part of his unit's attempt to mislead the electronic surveillance system.
T168	[curious] The result, according to his recollection?
T169	American bombing, while the supply traffic continued elsewhere.
T170	Think back to that room in Thailand.
T171	All those machines, all that ambition.
T172	And here, in the story of a Vietnamese road crew, a little piece of consumer electronics had made its way into the picture.
T173	[thoughtfully] There's a Vietnamese expression I think fits the irony rather nicely: gậy ông đập lưng ông.
T174	Literally, your own stick hits you in the back.
T175	In English, you'd probably just say your plan backfired.
T176	[curious] Of all the things you'd expect to find in the story of a vast electronic surveillance project, who would pick a little radio?
T177	And Vietnamese recollections from the trail have another kind of irony in them.
T178	[thoughtfully] One that doesn't involve electronics at all.
T179	Some veterans describe road crews making use of stone left behind by the very destruction around them.
T180	In a place where road materials were needed and the roads had to keep functioning, there's a rather grim irony in that.
T181	That's one of the things that strikes me when I read Vietnamese recollections of Trường Sơn.
T182	So much of the story isn't about spectacular machinery.
T183	It's about doing an ordinary job in circumstances that were anything but ordinary.
T184	What's particularly interesting is that we're not only hearing about unreliable information from Vietnam.
T185	An American air-power history also acknowledges that the surveillance network received misleading readings.
T186	[curious] So let's return to that pinball machine.
T187	[curious] Remember the flashing lights and the score going up?
T188	Well, there's a scoreboard in this story too.
T189	And it's rather impressive.
T190	[conversational] Six thousand.
T191	Ten thousand.
T192	Twenty thousand.
T193	Those were the successive figures Seventh Air Force reported for trucks destroyed or damaged over three dry seasons.
T194	[curious] Not a bad-looking graph, is it?
T195	[dryly] The sort of graph that gets an approving nod in a meeting before anyone opens the spreadsheet.
T196	But look at the label.
T197	Reported destroyed or damaged.
T198	These were estimates for the broader campaign, not a tally that could simply be credited to Igloo White.
T199	And those reports had their doubters.
T200	A later American air-power history describes congressional staff reducing the claims by around thirty percent, while intelligence analysts applied a much larger reduction of roughly seventy-five percent.
T201	Quite a difference of opinion for people looking at the same war.
T202	None of those figures gives us a perfect count.
T203	But the part that interests me is what's happening beyond the chart.
T204	[curious] If we put those numbers aside, what was happening to the network itself?
T205	It was still growing.
T206	Vietnamese commander Đồng Sĩ Nguyên later recalled the extraordinary difficulty of maintaining the network.
T207	The roads kept changing as people tried to keep them functioning.
T208	That's an aspect of Trường Sơn I wish more people outside Vietnam knew about.
T209	When we talk about the trail, we're often talking about a single line on a map.
T210	But a single line leaves out most of the story.
T211	There were people behind every bit of work that kept it going.
T212	The bombing did real damage, and the human cost was real.
T213	Neither of those truths disappears just because the network continued.
T214	The computer room and the road crews were operating in the same war.
T215	[thoughtfully] The extraordinary thing is how different that war looked depending on which side of the screen you were standing on.
T216	By nineteen seventy-two, Commando Hunt was coming to an end.
T217	The electronic program was also winding down as America's role in the war changed.
T218	Then came January nineteen seventy-three and the Paris Peace Accords.
T219	American military involvement was drawing to a close, although Vietnam's war wasn't over.
T220	The machines eventually fell silent.
T221	But the memories of the people who had encountered them didn't.
T222	[thoughtfully] And that brings us to a photograph I think is worth looking at.
T223	[warmly] Here is Nguyễn Bá Tòng beside one of those remarkable objects in a museum.
T224	He went on to receive the title Hero of the People's Armed Forces and later became a major general.
T225	The strange little object beside him is part of the history he lived through.
T226	I find that picture rather moving.
T227	We've spent so much time looking at photographs of equipment, huge computer rooms and impressive charts.
T228	Here, finally, is the human being whose recollection gave us our story.
T229	For me, that's what gives an ordinary object its power.
T230	[reflective] It can take us somewhere, if we know whose story it belongs to.
T231	[conversational] So we end up with two objects.
T232	A tropical tree that wasn't a tree.
T233	And a radio that wandered into a rather unexpected chapter of history.
T234	[conversational] Remember that noise outside your bedroom?
T235	Turns out hearing something and knowing what it means are two very different things.
T236	The next time a beautifully formatted chart assures you everything is going exactly according to plan, spare a thought for that little radio in Trường Sơn.
T237	[warmly] I know I will.
T238	[warmly] If you'd like to discover more stories through Vietnamese eyes, subscribe to Where They Stood.
T239	I'll see you in the next one.
```
