# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Helicopters of the Vietnam War Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟢 Đã gen đủ `71/71` tệp `.mp3` + `1` mẫu Audition C (`v1.2` · `0` sai lệch `AA-22` & sạch `strip_voice_tags.py`; đo thực tế **`401.36 s` @ `156.1 WPM`**; chờ Owner nghe `1x` / chọn Audition C & dựng `vidkit` Tầng 8)
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.2`, `1044` từ (đếm khoảng trắng), tham chiếu trần `10:40` / `B01..B17`, dựng thật theo Natural Runtime)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & ElevenLabs AI Parameters)

### Phương án Giọng đọc (Quyết định chọn nhà cung cấp/thu âm thuộc về Owner):
- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp chuẩn `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** — hoặc giọng người thật do Owner chọn trước Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho ElevenLabs (`Chuck Miller` · *Historical Aviation Adventure*):
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller - Deep, Raspy, American` (`HIGUfNOdjuWQwwapnTRW`) | Trầm, điềm tĩnh, sáng và tò mò tự nhiên; hợp giọng phiêu lưu lịch sử hàng không của `EP-03`. |
| **Engine / Model** | **`Eleven v4`** (`§4` dùng Audio Tags allowlist hoặc gen từ chữ sạch `§3b`; không dùng `<break>` SSML) | Giữ `0` tag lạ trong bảng gốc `§3b` (`D-212`). |
| **Speed (`WPM`)** | **`0.95 – 1.0`** (`~148 WPM` `basis=effective`, dải `130–155 WPM` tại `03_STYLE_GUIDE.md` §4.2) | Đọc rõ mã máy bay, địa danh Việt Nam và khoảng nghỉ tự nhiên. |
| **Stability / Similarity / Style** | Stability **`0.55–0.65`** · Similarity **`0.75–0.80`** · Style **`0.10–0.20`** · Speaker Boost **`On`** | Cho phép lên xuống nhẹ ở `B02/B07/B11` và giữ sự trang nghiêm ở `B12/B16`. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp `03_STYLE_GUIDE.md` §3.2. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Dùng khi gen hoặc chỉ đạo thu âm toàn tập `EP-03` — không đưa vào văn bản TTS):*
> **Voice & Sonic Identity (`EP-03 — Natural Amused Storyteller / Historical Aviation Adventure`):**
> Speak like an observant aviation-history companion sharing discoveries across real archival photographs and wartime film (`~148 WPM`). Let the Flying Banana (`B02`), Loach (`B07`), and Skycrane (`B11`) earn a light smile naturally from the wording itself, never caricatured jokes. Use conversational momentum and semantic bridges across `B04–B06` and `B09–B10`. Drop into quiet, unadorned restraint for Charles Kelly's radio reply (`B12`) and rescue limits (`B13`). Never smile or joke about casualties, rescue missions, maintenance hardships, or April 1975 (`B12–B16`). Carry the thought across ellipsis pauses (`T43` is one single take unit).

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Lưu ý kiểm nghe (`§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| `H-21 Shawnee` | `H-twenty-one Shawnee` | `aych TWEN-ty WUN shaw-NEE` (`/ˌeɪtʃ ˌtwɛnti ˈwʌn ʃɔːˈniː/`) | Tách rõ `H` trước `twenty-one` (`B02, B03`). |
| `UH-34 Choctaw` | `U-H-thirty-four Choctaw` | `yoo aych THUR-tee FOR CHOK-taw` (`/ˌjuː eɪtʃ ˌθɜːrti ˈfɔːr ˈtʃɒktɔː/`) | Không nuốt âm `Choctaw` (`B03, B10`). |
| `UH-1D` / `UH-1H` / `Huey` | `U-H-one-D` / `U-H-one-H` / `Huey` | `yoo aych WUN DEE` / `AYCH` / `HYOO-ee` (`/ˈhjuːi/`) | Tách dứt chữ cái cuối `D` và `H` khi đối chiếu ở `B05`. |
| `OH-6A Cayuse` / `Loach` | `O-H-six-A Cayuse` / `Loach` | `oh aych SIKS AY ky-YOOS` (`/kaɪˈjuːs/`), `LOHCH` (`/loʊtʃ/`) | Kiểm phát âm `Cayuse` (`ky-YOOS`, 2 âm tiết) ở `B07`. |
| `AH-1G Cobra` | `A-H-one-G Cobra` | `ay aych WUN JEE KOH-bruh` (`/ˈkoʊbrə/`) | Rõ cặp `A-H` và `G` (`B08`). |
| `CH-46` / `CH-47` / `CH-53` / `CH-54 Tarhe` | `C-H-forty-six` / `forty-seven` / `fifty-three` / `fifty-four Tarhe` | `see aych ... TAR-hee` (`/ˈtɑːrhiː/`) | Kiểm phát âm `Tarhe` ở `B11` khi nghe `1x`. |
| `HH-3E` / `HH-53` | `H-H-three-E` / `H-H-fifty-three` | `aych aych THREE EE` / `FIF-ty THREE` | Đọc rõ hai chữ `H` ở `B13`. |
| `Mi-4` / `Mi-6` | `Mi-four` / `Mi-six` | `mee FOR` / `mee SIKS` (`/miː fɔːr/`) | Đọc vần `mee`, không đọc `M-I` hay `"my"` (`B15`). |
| `Saigon` / `Soc Trang` / `Khe Sanh` / `Vinh Long` / `Gia Lam` | `Saigon` / `Soc Trang` / `Khe Sanh` / `Vinh Long` / `Gia Lam` | `sigh-GON`, `sok TRANG`, `kay SAHN`, `ving LAWNG`, `zyah LAHM` | Kiểm độ tự nhiên từng địa danh Việt Nam khi nghe `1x` (`B02, B03, B10, B12, B15`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- **Chuẩn tag `Eleven v4` (`strip_voice_tags.py`):** `§3b` giữ `71/71` câu sạch `0` tag (`--allow=""`); `§4` chỉ dùng danh sách allowlist chuẩn của kênh: **`conversational,curious,dryly,engaging,firmly,intrigued,lightly amused,matter-of-fact,measured,observant,quietly,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly`** (`0` `BANNED_TAGS`, `0` `<break>`). Tag `[chuckles]` **không** đưa vào bảng production `§4` và được tách riêng ở **§5b (Audition C)** cho tới khi Owner nghe chọn & validator cho phép.
- **Câu có dấu ba chấm (`...`):** `T43` (`And then there's this one... well, it looks as though somebody forgot to put the cabin on.`) là **một đơn vị TTS duy nhất** theo D-212, không tách đôi.
- **Khoảng lặng tách ngoài file thu (`D-212` `timeline.json` `start` & Natural Runtime):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chừa 1.5 s chuyển động VF-01/VA-32 mở màn trong B01 và chừa 1.5 s nhìn khung VA-31/VA-29 ở đầu B11 trước khi gọi tên.`
  - `[Ghi chú dựng — Khoảng lặng 2]: Chừa 1.0 s quan sát ảnh đối chiếu mũi hẹp VA-12 vs VA-05 tại B08.`
  - `[Ghi chú dựng — Khoảng lặng 3]: Giữ ~2.0 s khoảng lặng hữu cơ sau câu nói của Charles Kelly ở B12 trước câu kết beat.`
  - `[Ghi chú dựng — Khoảng lặng 4]: Tách 10 s Selected Sources + 15 s Native End Screen ở B17 (căn độ dài thực tế theo Natural Runtime của nhạc kết).`

---

## 3b. Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T71`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | `Narrator` | `A flying banana, a flying crane, and the unmistakable Huey.` | `T01_narrator_flying_banana_flying_crane.mp3` | `curious` |
| `T02` | `B01` | `Narrator` | `An unlikely lineup, but all three flew in the Vietnam War; enormous Soviet-built helicopters flew in the north, too.` | `T02_narrator_unlikely_lineup_but_all.mp3` | `lightly amused` |
| `T03` | `B01` | `Narrator` | `So how did such different machines end up in the same war?` | `T03_narrator_how_did_such_different.mp3` | `intrigued` |
| `T04` | `B02` | `Narrator` | `Let's start with the Banana, back in Saigon before the Huey became so familiar.` | `T04_narrator_lets_start_with_the.mp3` | `storytelling` |
| `T05` | `B02` | `Narrator` | `In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam.` | `T05_narrator_december_nineteen_sixtyone_the.mp3` | `storytelling` |
| `T06` | `B02` | `Narrator` | `Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana.` | `T06_narrator_their_aircraft_was_the.mp3` | `storytelling` |
| `T07` | `B02` | `Narrator` | `Well, that curved body rather explains the nickname, with a large rotor at each end and a piston engine inside.` | `T07_narrator_well_that_curved_body.mp3` | `lightly amused` |
| `T08` | `B02` | `Narrator` | `It certainly had a memorable shape, but its time with the Army in Vietnam was short.` | `T08_narrator_certainly_had_memorable_shape.mp3` | `reflective` |
| `T09` | `B03` | `Narrator` | `The tropical heat didn't help: those early helicopters struggled to lift heavy loads.` | `T09_narrator_the_tropical_heat_didnt.mp3` | `matter-of-fact` |
| `T10` | `B03` | `Narrator` | `By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.` | `T10_narrator_june_nineteen_sixtyfour_the.mp3` | `matter-of-fact` |
| `T11` | `B03` | `Narrator` | `You might expect that to be the end of the piston era, but another piston helicopter stayed.` | `T11_narrator_you_might_expect_that.mp3` | `curious` |
| `T12` | `B03` | `Narrator` | `The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.` | `T12_narrator_the_marines_brought_their.mp3` | `storytelling` |
| `T13` | `B03` | `Narrator` | `Some even went to South Vietnam's Air Force, a story we'll come back to later.` | `T13_narrator_some_even_went_south.mp3` | `warmly` |
| `T14` | `B04` | `Narrator` | `Meanwhile, the Huey's big innovation was something you couldn't see from the outside.` | `T14_narrator_meanwhile_the_hueys_big.mp3` | `conversational` |
| `T15` | `B04` | `Narrator` | `A gas turbine gave it more power without the weight of a comparable piston engine.` | `T15_narrator_gas_turbine_gave_more.mp3` | `conversational` |
| `T16` | `B04` | `Narrator` | `That was the engine at the heart of the U-H-one Iroquois, or Huey.` | `T16_narrator_that_was_the_engine.mp3` | `conversational` |
| `T17` | `B04` | `Narrator` | `Depending on the version, it could carry troops, serve as a gunship, or fly as an ambulance.` | `T17_narrator_depending_the_version_could.mp3` | `conversational` |
| `T18` | `B05` | `Narrator` | `Now put two later Hueys side by side and try to tell them apart.` | `T18_narrator_now_put_two_later.mp3` | `curious` |
| `T19` | `B05` | `Narrator` | `They look remarkably similar, but Army tests in the Central Highlands in nineteen sixty-seven tell a different story.` | `T19_narrator_they_look_remarkably_similar.mp3` | `measured` |
| `T20` | `B05` | `Narrator` | `In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds.` | `T20_narrator_one_set_test_conditions.mp3` | `measured` |
| `T21` | `B05` | `Narrator` | `Under those same conditions, the newer U-H-one-H recorded more than a thousand pounds.` | `T21_narrator_under_those_same_conditions.mp3` | `measured` |
| `T22` | `B05` | `Narrator` | `So much for judging a helicopter by its silhouette.` | `T22_narrator_much_for_judging_helicopter.mp3` | `dryly` |
| `T23` | `B06` | `Narrator` | `Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force.` | `T23_narrator_hueys_flew_with_american.mp3` | `conversational` |
| `T24` | `B06` | `Narrator` | `No wonder that familiar silhouette turns up across the allied fleets.` | `T24_narrator_wonder_that_familiar_silhouette.mp3` | `conversational` |
| `T25` | `B06` | `Narrator` | `But not every job called for a Huey.` | `T25_narrator_but_not_every_job.mp3` | `intrigued` |
| `T26` | `B07` | `Narrator` | `For a start, meet this little fellow with its almost egg-shaped body.` | `T26_narrator_for_start_meet_this.mp3` | `lightly amused` |
| `T27` | `B07` | `Narrator` | `The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters.` | `T27_narrator_the_ohsixa_cayuse_nicknamed.mp3` | `storytelling` |
| `T28` | `B07` | `Narrator` | `It arrived in nineteen sixty-six, built for observation rather than carrying a cabin full of troops.` | `T28_narrator_arrived_nineteen_sixtysix_built.mp3` | `storytelling` |
| `T29` | `B07` | `Narrator` | `Quite a change from those roomy Hueys, and the shapes only get more interesting.` | `T29_narrator_quite_change_from_those.mp3` | `curious` |
| `T30` | `B08` | `Narrator` | `The Cobra took helicopter design in another direction entirely.` | `T30_narrator_the_cobra_took_helicopter.mp3` | `observant` |
| `T31` | `B08` | `Narrator` | `From the front, the A-H-one-G is so narrow it almost looks as if you're seeing it edge-on.` | `T31_narrator_from_the_front_the.mp3` | `observant` |
| `T32` | `B08` | `Narrator` | `Instead of sitting side by side, the two crew members sat one behind the other.` | `T32_narrator_instead_sitting_side_side.mp3` | `observant` |
| `T33` | `B08` | `Narrator` | `It entered combat in nineteen sixty-seven as a purpose-built attack helicopter.` | `T33_narrator_entered_combat_nineteen_sixtyseven.mp3` | `matter-of-fact` |
| `T34` | `B08` | `Narrator` | `The Marines later took an interest in twin-engine Sea Cobras for their own operating conditions.` | `T34_narrator_the_marines_later_took.mp3` | `matter-of-fact` |
| `T35` | `B09` | `Narrator` | `From that narrow cockpit, let's turn to aircraft that could carry loads much larger than their own cabins.` | `T35_narrator_from_that_narrow_cockpit.mp3` | `engaging` |
| `T36` | `B09` | `Narrator` | `That's the C-H-forty-seven Chinook, and the wartime footage gives you a sense of its scale.` | `T36_narrator_thats_the_chfortyseven_chinook.mp3` | `engaging` |
| `T37` | `B09` | `Narrator` | `Watch the loads hanging beneath it as the aircraft crosses the landscape.` | `T37_narrator_watch_the_loads_hanging.mp3` | `observant` |
| `T38` | `B09` | `Narrator` | `The helicopter had become part of an airborne supply line.` | `T38_narrator_the_helicopter_had_become.mp3` | `reflective` |
| `T39` | `B10` | `Narrator` | `The Marines had a similar-looking machine, but its story took a different turn.` | `T39_narrator_the_marines_had_similarlooking.mp3` | `measured` |
| `T40` | `B10` | `Narrator` | `Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh.` | `T40_narrator_their_chfortysix_sea_knight.mp3` | `measured` |
| `T41` | `B10` | `Narrator` | `But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region.` | `T41_narrator_but_structural_problems_nineteen.mp3` | `measured` |
| `T42` | `B10` | `Narrator` | `And those old Choctaws we met earlier came back to help fill the gap while the newer aircraft were being modified.` | `T42_narrator_and_those_old_choctaws.mp3` | `storytelling` |
| `T43` | `B11` | `Narrator` | `And then there's this one... well, it looks as though somebody forgot to put the cabin on.` | `T43_narrator_and_then_theres_this.mp3` | `lightly amused` |
| `T44` | `B11` | `Narrator` | `That's the C-H-fifty-four Tarhe, or Skycrane, and just look at the crewman standing beneath it.` | `T44_narrator_thats_the_chfiftyfour_tarhe.mp3` | `curious` |
| `T45` | `B11` | `Narrator` | `That unusual aircraft carried everything from heavy equipment to detachable hospital pods.` | `T45_narrator_that_unusual_aircraft_carried.mp3` | `engaging` |
| `T46` | `B11` | `Narrator` | `And the Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.` | `T46_narrator_and_the_marines_chfiftythree.mp3` | `engaging` |
| `T47` | `B12` | `Narrator` | `But not everything lifted into the air was equipment.` | `T47_narrator_but_not_everything_lifted.mp3` | `quietly` |
| `T48` | `B12` | `Narrator` | `Beginning in nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade.` | `T48_narrator_beginning_nineteen_sixtytwo_army.mp3` | `sober` |
| `T49` | `B12` | `Narrator` | `Roughly half were Vietnamese troops and civilians.` | `T49_narrator_roughly_half_were_vietnamese.mp3` | `measured` |
| `T50` | `B12` | `Narrator` | `On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire.` | `T50_narrator_july_first_nineteen_sixtyfour.mp3` | `sober` |
| `T51` | `B12` | `Narrator` | `Kelly's reply over the radio was simply: When I have your wounded.` | `T51_narrator_kellys_reply_over_the.mp3` | `quietly` |
| `T52` | `B12` | `Narrator` | `He was killed soon afterward while carrying out that rescue mission.` | `T52_narrator_was_killed_soon_afterward.mp3` | `reflective` |
| `T53` | `B13` | `Narrator` | `For other rescue crews, reaching people far from their bases posed a different problem.` | `T53_narrator_for_other_rescue_crews.mp3` | `thoughtfully` |
| `T54` | `B13` | `Narrator` | `The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had only so much fuel.` | `T54_narrator_the_air_forces_hhthreee.mp3` | `thoughtfully` |
| `T55` | `B13` | `Narrator` | `So came an extraordinary idea: what if a helicopter could refuel in the air?` | `T55_narrator_came_extraordinary_idea_what.mp3` | `intrigued` |
| `T56` | `B13` | `Narrator` | `In December nineteen sixty-five, Major Harry Dunn took part in a test that helped make that idea a reality.` | `T56_narrator_december_nineteen_sixtyfive_major.mp3` | `storytelling` |
| `T57` | `B13` | `Narrator` | `And this later photograph gives you a sense of just how unusual those aircraft looked alongside a tanker.` | `T57_narrator_and_this_later_photograph.mp3` | `storytelling` |
| `T58` | `B13` | `Narrator` | `Even then, some rescue missions remained beyond their reach.` | `T58_narrator_even_then_some_rescue.mp3` | `reflective` |
| `T59` | `B14` | `Narrator` | `And remember those helicopters handed over to South Vietnam's Air Force, which had its own challenge keeping them in the air?` | `T59_narrator_and_remember_those_helicopters.mp3` | `conversational` |
| `T60` | `B14` | `Narrator` | `As American forces withdrew, South Vietnamese crews inherited large fleets of Hueys and Chinooks.` | `T60_narrator_american_forces_withdrew_south.mp3` | `observant` |
| `T61` | `B14` | `Narrator` | `But by May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation.` | `T61_narrator_but_may_nineteen_seventyone.mp3` | `observant` |
| `T62` | `B14` | `Narrator` | `Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet.` | `T62_narrator_later_shortages_spare_parts.mp3` | `measured` |
| `T63` | `B15` | `Narrator` | `And what about the helicopters in North Vietnam, which we see less often in familiar footage?` | `T63_narrator_and_what_about_the.mp3` | `curious` |
| `T64` | `B15` | `Narrator` | `North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.` | `T64_narrator_north_vietnams_nine_hundred.mp3` | `curious` |
| `T65` | `B15` | `Narrator` | `Just look at the giant Mi-six in this museum photograph, a glimpse of that less familiar part of the war.` | `T65_narrator_just_look_the_giant.mp3` | `curious` |
| `T66` | `B15` | `Narrator` | `Vietnamese accounts describe them carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.` | `T66_narrator_vietnamese_accounts_describe_them.mp3` | `storytelling` |
| `T67` | `B15` | `Narrator` | `Those accounts tell us a great deal, but the sources for this episode don't establish a complete wartime flight total.` | `T67_narrator_those_accounts_tell_great.mp3` | `matter-of-fact` |
| `T68` | `B16` | `Narrator` | `In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others.` | `T68_narrator_april_nineteen_seventyfive_some.mp3` | `sober` |
| `T69` | `B16` | `Narrator` | `It's a very different image from those early photographs of Flying Bananas.` | `T69_narrator_its_very_different_image.mp3` | `reflective` |
| `T70` | `B16` | `Narrator` | `The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war.` | `T70_narrator_the_banana_the_huey.mp3` | `reflective` |
| `T71` | `B16` | `Narrator` | `Different machines, different jobs, and people trying to keep them flying.` | `T71_narrator_different_machines_different_jobs.mp3` | `warmly` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T71` · `AA-22`)

### `B01` (`0:00–0:30` · `41` từ ≈ `16.6 s` · `VO avail=23 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T01 curious ba hình dáng; T02 lightly amused mỉm ở 'unlikely lineup'; T03 intrigued hỏi mở thật, không trailer.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu hàng không trên VF-01, tắt âm gốc.

**`T01`** -> `T01_narrator_flying_banana_flying_crane.mp3` *(`curious`)*
```text
[curious] A flying banana, a flying crane, and the unmistakable Huey.
```

**`T02`** -> `T02_narrator_unlikely_lineup_but_all.mp3` *(`lightly amused`)*
```text
[lightly amused] An unlikely lineup, but all three flew in the Vietnam War; enormous Soviet-built helicopters flew in the north, too.
```

**`T03`** -> `T03_narrator_how_did_such_different.mp3` *(`intrigued`)*
```text
[intrigued] So how did such different machines end up in the same war?
```

### `B02` (`0:30–1:10` · `79` từ ≈ `32.0 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T04–06 storytelling liền mạch; T07 lightly amused nhấn 'rather explains' (Audition C riêng); T08 hạ nhẹ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc khám phá đầu 1960 nhẹ nhàng; chừa nhịp nhìn VA-01.

**`T04`** -> `T04_narrator_lets_start_with_the.mp3` *(`storytelling`)*
```text
[storytelling] Let's start with the Banana, back in Saigon before the Huey became so familiar.
```

**`T05`** -> `T05_narrator_december_nineteen_sixtyone_the.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam.
```

**`T06`** -> `T06_narrator_their_aircraft_was_the.mp3` *(`storytelling`)*
```text
[storytelling] Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana.
```

**`T07`** -> `T07_narrator_well_that_curved_body.mp3` *(`lightly amused`)*
```text
[lightly amused] Well, that curved body rather explains the nickname, with a large rotor at each end and a piston engine inside.
```

**`T08`** -> `T08_narrator_certainly_had_memorable_shape.mp3` *(`reflective`)*
```text
[reflective] It certainly had a memorable shape, but its time with the Army in Vietnam was short.
```

### `B03` (`1:10–1:50` · `78` từ ≈ `31.6 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T09–10 matter-of-fact; T11 curious đổi kỳ vọng ở 'but'; T12 storytelling; T13 warmly gieo VNAF.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút percussion bớt dày khi nói giới hạn nhiệt ẩm; chuyển map nhẹ.

**`T09`** -> `T09_narrator_the_tropical_heat_didnt.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] The tropical heat didn't help: those early helicopters struggled to lift heavy loads.
```

**`T10`** -> `T10_narrator_june_nineteen_sixtyfour_the.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.
```

**`T11`** -> `T11_narrator_you_might_expect_that.mp3` *(`curious`)*
```text
[curious] You might expect that to be the end of the piston era, but another piston helicopter stayed.
```

**`T12`** -> `T12_narrator_the_marines_brought_their.mp3` *(`storytelling`)*
```text
[storytelling] The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.
```

**`T13`** -> `T13_narrator_some_even_went_south.mp3` *(`warmly`)*
```text
[warmly] Some even went to South Vietnam's Air Force, a story we'll come back to later.
```

### `B04` (`1:50–2:25` · `58` từ ≈ `23.5 s` · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T14–17 conversational tự nhiên, nhấn 'couldn't see', không đọc như catalogue.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Bật tầng nhạc sáng hơn trên VF-01/VF-02.

**`T14`** -> `T14_narrator_meanwhile_the_hueys_big.mp3` *(`conversational`)*
```text
[conversational] Meanwhile, the Huey's big innovation was something you couldn't see from the outside.
```

**`T15`** -> `T15_narrator_gas_turbine_gave_more.mp3` *(`conversational`)*
```text
[conversational] A gas turbine gave it more power without the weight of a comparable piston engine.
```

**`T16`** -> `T16_narrator_that_was_the_engine.mp3` *(`conversational`)*
```text
[conversational] That was the engine at the heart of the U-H-one Iroquois, or Huey.
```

**`T17`** -> `T17_narrator_depending_the_version_could.mp3` *(`conversational`)*
```text
[conversational] Depending on the version, it could carry troops, serve as a gunship, or fly as an ambulance.
```

### `B05` (`2:25–3:05` · `73` từ ≈ `29.6 s` · `VO avail=34 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T18 curious mời so sánh; T19–21 measured rõ 184 vs >1,000 lb; T22 dryly understatement nhẹ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chậm lại nửa nhịp ở 184 lb rồi mở ở 1,063 lb trên VF-06.

**`T18`** -> `T18_narrator_now_put_two_later.mp3` *(`curious`)*
```text
[curious] Now put two later Hueys side by side and try to tell them apart.
```

**`T19`** -> `T19_narrator_they_look_remarkably_similar.mp3` *(`measured`)*
```text
[measured] They look remarkably similar, but Army tests in the Central Highlands in nineteen sixty-seven tell a different story.
```

**`T20`** -> `T20_narrator_one_set_test_conditions.mp3` *(`measured`)*
```text
[measured] In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds.
```

**`T21`** -> `T21_narrator_under_those_same_conditions.mp3` *(`measured`)*
```text
[measured] Under those same conditions, the newer U-H-one-H recorded more than a thousand pounds.
```

**`T22`** -> `T22_narrator_much_for_judging_helicopter.mp3` *(`dryly`)*
```text
[dryly] So much for judging a helicopter by its silhouette.
```

### `B06` (`3:05–3:30` · `36` từ ≈ `14.6 s` · `VO avail=21 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T23–24 conversational nối ý 'familiar silhouette'; T25 intrigued mở sang B07.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc mở rộng không gian địa lý qua VF-09/VF-08/VA-06.

**`T23`** -> `T23_narrator_hueys_flew_with_american.mp3` *(`conversational`)*
```text
[conversational] Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force.
```

**`T24`** -> `T24_narrator_wonder_that_familiar_silhouette.mp3` *(`conversational`)*
```text
[conversational] No wonder that familiar silhouette turns up across the allied fleets.
```

**`T25`** -> `T25_narrator_but_not_every_job.mp3` *(`intrigued`)*
```text
[intrigued] But not every job called for a Huey.
```

### `B07` (`3:30–4:05` · `56` từ ≈ `22.7 s` · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T26 lightly amused tự nhiên với thân trứng; T27–28 storytelling; T29 curious mở sang Cobra.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc detective nhẹ (BGM-24) trên VA-10/VA-09.

**`T26`** -> `T26_narrator_for_start_meet_this.mp3` *(`lightly amused`)*
```text
[lightly amused] For a start, meet this little fellow with its almost egg-shaped body.
```

**`T27`** -> `T27_narrator_the_ohsixa_cayuse_nicknamed.mp3` *(`storytelling`)*
```text
[storytelling] The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters.
```

**`T28`** -> `T28_narrator_arrived_nineteen_sixtysix_built.mp3` *(`storytelling`)*
```text
[storytelling] It arrived in nineteen sixty-six, built for observation rather than carrying a cabin full of troops.
```

**`T29`** -> `T29_narrator_quite_change_from_those.mp3` *(`curious`)*
```text
[curious] Quite a change from those roomy Hueys, and the shapes only get more interesting.
```

### `B08` (`4:05–4:50` · `67` từ ≈ `27.2 s` · `VO avail=38 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T30–32 observant thưởng thức độ hẹp; T33–34 matter-of-fact vai trò tác chiến.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng ngắn quan sát split VA-12 vs VA-05.

**`T30`** -> `T30_narrator_the_cobra_took_helicopter.mp3` *(`observant`)*
```text
[observant] The Cobra took helicopter design in another direction entirely.
```

**`T31`** -> `T31_narrator_from_the_front_the.mp3` *(`observant`)*
```text
[observant] From the front, the A-H-one-G is so narrow it almost looks as if you're seeing it edge-on.
```

**`T32`** -> `T32_narrator_instead_sitting_side_side.mp3` *(`observant`)*
```text
[observant] Instead of sitting side by side, the two crew members sat one behind the other.
```

**`T33`** -> `T33_narrator_entered_combat_nineteen_sixtyseven.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] It entered combat in nineteen sixty-seven as a purpose-built attack helicopter.
```

**`T34`** -> `T34_narrator_the_marines_later_took.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] The Marines later took an interest in twin-engine Sea Cobras for their own operating conditions.
```

### `B09` (`4:50–5:25` · `55` từ ≈ `22.3 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T35–36 engaging đổi quy mô; T37 observant 'Watch' theo clip thật; T38 reflective nối hậu cần.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Tăng tầng trầm cơ khí BGM-25 trên VF-04/VF-10.

**`T35`** -> `T35_narrator_from_that_narrow_cockpit.mp3` *(`engaging`)*
```text
[engaging] From that narrow cockpit, let's turn to aircraft that could carry loads much larger than their own cabins.
```

**`T36`** -> `T36_narrator_thats_the_chfortyseven_chinook.mp3` *(`engaging`)*
```text
[engaging] That's the C-H-forty-seven Chinook, and the wartime footage gives you a sense of its scale.
```

**`T37`** -> `T37_narrator_watch_the_loads_hanging.mp3` *(`observant`)*
```text
[observant] Watch the loads hanging beneath it as the aircraft crosses the landscape.
```

**`T38`** -> `T38_narrator_the_helicopter_had_become.mp3` *(`reflective`)*
```text
[reflective] The helicopter had become part of an airborne supply line.
```

### `B10` (`5:25–5:55` · `61` từ ≈ `24.7 s` · `VO avail=26 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T39–41 measured khách quan sự cố 1967; T42 storytelling callback Choctaw, không đùa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ tầng trầm về nhạc thực tế rõ chữ trên VA-16.

**`T39`** -> `T39_narrator_the_marines_had_similarlooking.mp3` *(`measured`)*
```text
[measured] The Marines had a similar-looking machine, but its story took a different turn.
```

**`T40`** -> `T40_narrator_their_chfortysix_sea_knight.mp3` *(`measured`)*
```text
[measured] Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh.
```

**`T41`** -> `T41_narrator_but_structural_problems_nineteen.mp3` *(`measured`)*
```text
[measured] But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region.
```

**`T42`** -> `T42_narrator_and_those_old_choctaws.mp3` *(`storytelling`)*
```text
[storytelling] And those old Choctaws we met earlier came back to help fill the gap while the newer aircraft were being modified.
```

### `B11` (`5:55–6:35` · `55` từ ≈ `22.3 s` · `VO avail=32 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T43 lightly amused (production dùng tag hợp lệ; Audition C [chuckles] tách riêng ở §5b); T44 curious; T45–46 engaging.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc mở rộng không gian BGM-26 tôn kích thước VA-31/VA-29/VA-30/VA-19.

**`T43`** -> `T43_narrator_and_then_theres_this.mp3` *(`lightly amused`)*
```text
[lightly amused] And then there's this one... well, it looks as though somebody forgot to put the cabin on.
```

**`T44`** -> `T44_narrator_thats_the_chfiftyfour_tarhe.mp3` *(`curious`)*
```text
[curious] That's the C-H-fifty-four Tarhe, or Skycrane, and just look at the crewman standing beneath it.
```

**`T45`** -> `T45_narrator_that_unusual_aircraft_carried.mp3` *(`engaging`)*
```text
[engaging] That unusual aircraft carried everything from heavy equipment to detachable hospital pods.
```

**`T46`** -> `T46_narrator_and_the_marines_chfiftythree.mp3` *(`engaging`)*
```text
[engaging] And the Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.
```

### `B12` (`6:35–7:25` · `81` từ ≈ `32.8 s` · `VO avail=42 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T47 quietly chuyển sắc thái; T48–50 sober/measured; T51 quietly nguyên văn giọng narrator (0 diễn Kelly); T52 reflective.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10 nhẹ ở S33–34, rút tắt hoàn toàn trước khoảng lặng sạch S35.

**`T47`** -> `T47_narrator_but_not_everything_lifted.mp3` *(`quietly`)*
```text
[quietly] But not everything lifted into the air was equipment.
```

**`T48`** -> `T48_narrator_beginning_nineteen_sixtytwo_army.mp3` *(`sober`)*
```text
[sober] Beginning in nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade.
```

**`T49`** -> `T49_narrator_roughly_half_were_vietnamese.mp3` *(`measured`)*
```text
[measured] Roughly half were Vietnamese troops and civilians.
```

**`T50`** -> `T50_narrator_july_first_nineteen_sixtyfour.mp3` *(`sober`)*
```text
[sober] On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire.
```

**`T51`** -> `T51_narrator_kellys_reply_over_the.mp3` *(`quietly`)*
```text
[quietly] Kelly's reply over the radio was simply: When I have your wounded.
```

**`T52`** -> `T52_narrator_was_killed_soon_afterward.mp3` *(`reflective`)*
```text
[reflective] He was killed soon afterward while carrying out that rescue mission.
```

### `B13` (`7:25–8:15` · `87` từ ≈ `35.3 s` · `VO avail=44 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T53–54 thoughtfully; T55 intrigued; T56–57 storytelling tiết chế; T58 reflective thừa nhận giới hạn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-26 hồi phục nhẹ sau silence rồi hạ thẳng ở T58.

**`T53`** -> `T53_narrator_for_other_rescue_crews.mp3` *(`thoughtfully`)*
```text
[thoughtfully] For other rescue crews, reaching people far from their bases posed a different problem.
```

**`T54`** -> `T54_narrator_the_air_forces_hhthreee.mp3` *(`thoughtfully`)*
```text
[thoughtfully] The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had only so much fuel.
```

**`T55`** -> `T55_narrator_came_extraordinary_idea_what.mp3` *(`intrigued`)*
```text
[intrigued] So came an extraordinary idea: what if a helicopter could refuel in the air?
```

**`T56`** -> `T56_narrator_december_nineteen_sixtyfive_major.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-five, Major Harry Dunn took part in a test that helped make that idea a reality.
```

**`T57`** -> `T57_narrator_and_this_later_photograph.mp3` *(`storytelling`)*
```text
[storytelling] And this later photograph gives you a sense of just how unusual those aircraft looked alongside a tanker.
```

**`T58`** -> `T58_narrator_even_then_some_rescue.mp3` *(`reflective`)*
```text
[reflective] Even then, some rescue missions remained beyond their reach.
```

### `B14` (`8:15–8:55` · `68` từ ≈ `27.6 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T59 conversational hồi đáp B03/B06; T60–61 observant; T62 measured.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở trầm BGM-25 (0:00–0:45) rõ chữ trên VA-15/VA-02/VA-06.

**`T59`** -> `T59_narrator_and_remember_those_helicopters.mp3` *(`conversational`)*
```text
[conversational] And remember those helicopters handed over to South Vietnam's Air Force, which had its own challenge keeping them in the air?
```

**`T60`** -> `T60_narrator_american_forces_withdrew_south.mp3` *(`observant`)*
```text
[observant] As American forces withdrew, South Vietnamese crews inherited large fleets of Hueys and Chinooks.
```

**`T61`** -> `T61_narrator_but_may_nineteen_seventyone.mp3` *(`observant`)*
```text
[observant] But by May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation.
```

**`T62`** -> `T62_narrator_later_shortages_spare_parts.mp3` *(`measured`)*
```text
[measured] Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet.
```

### `B15` (`8:55–9:40` · `87` từ ≈ `35.3 s` · `VO avail=39 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T63–65 curious bình đẳng Bắc–Nam; T66 storytelling nhấn 'even'; T67 matter-of-fact giới hạn U-01.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp trầm điềm tĩnh trên bản đồ Bắc Bộ, Mi-4 (VA-23), Mi-6 (VA-25/24).

**`T63`** -> `T63_narrator_and_what_about_the.mp3` *(`curious`)*
```text
[curious] And what about the helicopters in North Vietnam, which we see less often in familiar footage?
```

**`T64`** -> `T64_narrator_north_vietnams_nine_hundred.mp3` *(`curious`)*
```text
[curious] North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.
```

**`T65`** -> `T65_narrator_just_look_the_giant.mp3` *(`curious`)*
```text
[curious] Just look at the giant Mi-six in this museum photograph, a glimpse of that less familiar part of the war.
```

**`T66`** -> `T66_narrator_vietnamese_accounts_describe_them.mp3` *(`storytelling`)*
```text
[storytelling] Vietnamese accounts describe them carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.
```

**`T67`** -> `T67_narrator_those_accounts_tell_great.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Those accounts tell us a great deal, but the sources for this episode don't establish a complete wartime flight total.
```

### `B16` (`9:40–10:15` · `62` từ ≈ `25.1 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T68 sober tôn trọng 1975; T69–70 reflective callback; T71 warmly kết vào con người.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-11 take3 êm dịu trên VA-27/VA-28 và callback.

**`T68`** -> `T68_narrator_april_nineteen_seventyfive_some.mp3` *(`sober`)*
```text
[sober] In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others.
```

**`T69`** -> `T69_narrator_its_very_different_image.mp3` *(`reflective`)*
```text
[reflective] It's a very different image from those early photographs of Flying Bananas.
```

**`T70`** -> `T70_narrator_the_banana_the_huey.mp3` *(`reflective`)*
```text
[reflective] The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war.
```

**`T71`** -> `T71_narrator_different_machines_different_jobs.mp3` *(`warmly`)*
```text
[warmly] Different machines, different jobs, and people trying to keep them flying.
```

### `B17` (`10:15–10:40` · `VO=N/A`)
- Không có lời dẫn; tách `~10 s` *Selected Sources* + `~15 s` *Native End Screen* trên nhạc kết êm (Natural Runtime ở Tầng 8).


---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính (`v1.2`) | `423.2 s` thoại (`1044` từ @ `148 WPM effective`, trong `519 s` cửa sổ VO; `10:40` chỉ là mốc trần tham khảo) | Đếm khoảng trắng trên `long/en/05_SCRIPT.md v1.2`. |
| Thời lượng & WPM đo thực tế | **`401.36 s` thoại thực** (`156.1 WPM` across `1,044` từ; `16/16` beat đạt `63–90%` dưới trần VO avail) | Đo `ffprobe` trọn `71` tệp [`assets/audio/`](../../assets/audio/) (`-24.3 LUFS` thô, `LRA 4.5 LU`, Flow `mKQGwuptQ8JE2THFry8e`). |
| Đổi mới so với `v1.1` | `47/71` đơn vị đổi wording (`964` -> `1044` từ); `24/71` câu giữ nguyên nguyên văn | Đối chiếu trực tiếp `v1.1` vs `v1.2`. |
| Tình trạng tệp `.mp3` | **`71/71` tệp đã tạo & tải về** ([`assets/audio/`](../../assets/audio/)) + mẫu Audition C `T43` (`6.00 s` vs gốc `5.52 s`) | Model `eleven_v4`, `Chuck Miller` (`HIGUfNOdjuWQwwapnTRW`), `1` take/câu theo duyệt của Owner. |
| Nghe kiểm tra `1x` | Pending `1x` Owner ear check (đã kiểm `transcript` Audition C `T43` sạch `[chuckles]`) | Chờ Owner nghe kiểm tên riêng & chọn `[chuckles]` vs `[lightly amused]` ở `T43` trước khi đóng `timeline.json`. |

### 5b. Audition C Riêng — Thử nghiệm `[chuckles]` (Không phải bản production `§4`)
*(Chỉ gen riêng để Owner nghe so sánh với bản `[lightly amused]` cùng wording; không đưa vào `§4` trừ khi được nghe duyệt & bổ sung allowlist):*

- **Ưu tiên 1 — `T43` (`B11`):**
```audition
[lightly amused] And then there's this one... [chuckles] well, it looks as though somebody forgot to put the cabin on.
```
- **Tùy chọn tham chiếu — `T07` (`B02`):** giữ nguyên wording `T07`, chỉ thử tách riêng nếu muốn so với `[lightly amused]`:
```audition
[lightly amused] Well, that curved body rather explains the nickname, with a large rotor at each end and a piston engine inside.
```

**Bàn giao phụ thuộc được phép:** `05b Long v1.2` khớp `71/71` câu của `long/en/05_SCRIPT.md v1.2` (`AA-22` `0` mismatch, `strip_voice_tags.py` `exit 0`). Sẵn sàng sinh `71` tệp + tối đa `1–2` take Audition C ngay khi Owner mở khóa đăng nhập ElevenLabs / duyệt `HG-2`.
