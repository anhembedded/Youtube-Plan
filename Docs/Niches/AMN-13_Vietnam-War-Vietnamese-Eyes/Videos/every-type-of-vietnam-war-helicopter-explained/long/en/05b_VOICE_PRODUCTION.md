# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Helicopters of the Vietnam War Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟡 QC Pending — `ARTIFACT_VERSION: 1.3` (*Modern Wit & Visual Comedy Pass*). Đã sync `05_SCRIPT.md` `v1.3`, gen lại `23/71` T-ID (`Eleven v4` Flow `oFYloOWSilGLXkXoeYTO`, giữ `48/71` take v1.2) và đo `ffprobe` trọn `71` tệp (`394.64 s` @ `154.0 WPM`). Chờ Owner nghe & duyệt QC review.
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) `v1.3` (đã đồng bộ trọn `71/71` câu, `1,013` từ đếm khoảng trắng trên §3b `05b`; giữ `T01..T71`, `B01..B17`).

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
> **Voice & Sonic Identity (`EP-03 — Witty Aviation History Companion`):**
> Speak like a knowledgeable American friend who genuinely enjoys discovering odd aircraft alongside the viewer. Use an understated shopping-list reaction (B01), a visual nickname observation (B02), a spot-the-difference challenge and a short modern analogy (B05), a breakfast callback (B07), a portrait-mode observation (B08), and a moving-company analogy (B09). Let the Skycrane reveal land with deadpan restraint (B11). Do not play every line for laughs: alternate plain explanation, curiosity, surprise and warmth. Let the footage lead where it supplies the joke; never explain the punchline. Keep B10 technical problems, B12–B14 rescue and maintenance hardship, and B16 April 1975 entirely free of comedy; the B15 size observation is gentle wonder, not ridicule. Preserve Kelly's exact quoted reply in T51. Do not make up dialogue or thoughts, mimic another creator's voice, or add laugh tracks. Use only the current production allowlist; audition [chuckles] separately as specified in §5b.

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
- **Câu có dấu ba chấm (`...`):** `T43` (`If you're waiting for the rest of the helicopter... that's it.`) là **một đơn vị TTS duy nhất** theo D-212, không tách đôi.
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
| `T02` | `B01` | `Narrator` | `No, that's not a shopping list: all three flew in the Vietnam War, and the north had enormous Soviet-built helicopters too.` | `T02_narrator_unlikely_lineup_but_all.mp3` | `lightly amused` |
| `T03` | `B01` | `Narrator` | `So how did such different machines end up in the same war?` | `T03_narrator_how_did_such_different.mp3` | `intrigued` |
| `T04` | `B02` | `Narrator` | `Before the Huey became so familiar, the Banana was already in Saigon.` | `T04_narrator_lets_start_with_the.mp3` | `storytelling` |
| `T05` | `B02` | `Narrator` | `In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam.` | `T05_narrator_december_nineteen_sixtyone_the.mp3` | `storytelling` |
| `T06` | `B02` | `Narrator` | `Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana.` | `T06_narrator_their_aircraft_was_the.mp3` | `storytelling` |
| `T07` | `B02` | `Narrator` | `For once, the nickname needs no explanation: curved body, a rotor at each end, and a piston engine inside.` | `T07_narrator_well_that_curved_body.mp3` | `lightly amused` |
| `T08` | `B02` | `Narrator` | `It certainly had a memorable shape, but its time with the Army in Vietnam was short.` | `T08_narrator_certainly_had_memorable_shape.mp3` | `reflective` |
| `T09` | `B03` | `Narrator` | `The tropical heat didn't help: those early helicopters struggled to lift heavy loads.` | `T09_narrator_the_tropical_heat_didnt.mp3` | `matter-of-fact` |
| `T10` | `B03` | `Narrator` | `By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.` | `T10_narrator_june_nineteen_sixtyfour_the.mp3` | `matter-of-fact` |
| `T11` | `B03` | `Narrator` | `But piston-powered helicopters weren't done with Vietnam just yet.` | `T11_narrator_you_might_expect_that.mp3` | `curious` |
| `T12` | `B03` | `Narrator` | `The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.` | `T12_narrator_the_marines_brought_their.mp3` | `storytelling` |
| `T13` | `B03` | `Narrator` | `Some even went to South Vietnam's Air Force, a story we'll come back to later.` | `T13_narrator_some_even_went_south.mp3` | `warmly` |
| `T14` | `B04` | `Narrator` | `The Huey's big change, though, was hidden under the skin.` | `T14_narrator_meanwhile_the_hueys_big.mp3` | `conversational` |
| `T15` | `B04` | `Narrator` | `A gas turbine gave it more power without the weight of a comparable piston engine.` | `T15_narrator_gas_turbine_gave_more.mp3` | `conversational` |
| `T16` | `B04` | `Narrator` | `That was the engine at the heart of the U-H-one Iroquois, or Huey.` | `T16_narrator_that_was_the_engine.mp3` | `conversational` |
| `T17` | `B04` | `Narrator` | `Depending on the version, it could carry troops, serve as a gunship, or fly as an ambulance.` | `T17_narrator_depending_the_version_could.mp3` | `conversational` |
| `T18` | `B05` | `Narrator` | `Spot the difference between these two later Hueys — and no, that's not the same picture twice.` | `T18_narrator_now_put_two_later.mp3` | `lightly amused` |
| `T19` | `B05` | `Narrator` | `They look remarkably similar, but Army tests in the Central Highlands in nineteen sixty-seven tell a different story.` | `T19_narrator_they_look_remarkably_similar.mp3` | `measured` |
| `T20` | `B05` | `Narrator` | `In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds.` | `T20_narrator_one_set_test_conditions.mp3` | `measured` |
| `T21` | `B05` | `Narrator` | `Under those same conditions, the newer U-H-one-H recorded more than a thousand pounds.` | `T21_narrator_under_those_same_conditions.mp3` | `measured` |
| `T22` | `B05` | `Narrator` | `Same profile picture, very different performance.` | `T22_narrator_much_for_judging_helicopter.mp3` | `dryly` |
| `T23` | `B06` | `Narrator` | `Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force.` | `T23_narrator_hueys_flew_with_american.mp3` | `conversational` |
| `T24` | `B06` | `Narrator` | `No wonder that familiar silhouette turns up across the allied fleets.` | `T24_narrator_wonder_that_familiar_silhouette.mp3` | `conversational` |
| `T25` | `B06` | `Narrator` | `But a Huey wasn't the answer to every job.` | `T25_narrator_but_not_every_job.mp3` | `intrigued` |
| `T26` | `B07` | `Narrator` | `We've had a banana, and now an egg — apparently we're doing breakfast.` | `T26_narrator_for_start_meet_this.mp3` | `lightly amused` |
| `T27` | `B07` | `Narrator` | `The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters.` | `T27_narrator_the_ohsixa_cayuse_nicknamed.mp3` | `storytelling` |
| `T28` | `B07` | `Narrator` | `It arrived in nineteen sixty-six, built for observation rather than carrying a cabin full of troops.` | `T28_narrator_arrived_nineteen_sixtysix_built.mp3` | `storytelling` |
| `T29` | `B07` | `Narrator` | `That little round body is about as far from our next helicopter as you can get.` | `T29_narrator_quite_change_from_those.mp3` | `curious` |
| `T30` | `B08` | `Narrator` | `Meet the Cobra, which took helicopter design in the opposite direction.` | `T30_narrator_the_cobra_took_helicopter.mp3` | `observant` |
| `T31` | `B08` | `Narrator` | `From the front, the A-H-one-G looks as if someone switched the helicopter to portrait mode.` | `T31_narrator_from_the_front_the.mp3` | `lightly amused` |
| `T32` | `B08` | `Narrator` | `Instead of sitting side by side, the two crew members sat one behind the other.` | `T32_narrator_instead_sitting_side_side.mp3` | `observant` |
| `T33` | `B08` | `Narrator` | `It entered combat in nineteen sixty-seven as a purpose-built attack helicopter.` | `T33_narrator_entered_combat_nineteen_sixtyseven.mp3` | `matter-of-fact` |
| `T34` | `B08` | `Narrator` | `The Marines later took an interest in twin-engine Sea Cobras for their own operating conditions.` | `T34_narrator_the_marines_later_took.mp3` | `matter-of-fact` |
| `T35` | `B09` | `Narrator` | `Now go from two seats in a row to something that looks like a moving company with rotors.` | `T35_narrator_from_that_narrow_cockpit.mp3` | `engaging` |
| `T36` | `B09` | `Narrator` | `That's the C-H-forty-seven Chinook, and the wartime footage gives you a sense of its scale.` | `T36_narrator_thats_the_chfortyseven_chinook.mp3` | `engaging` |
| `T37` | `B09` | `Narrator` | `Look at the cargo hanging underneath — not everything fits in the cabin.` | `T37_narrator_watch_the_loads_hanging.mp3` | `observant` |
| `T38` | `B09` | `Narrator` | `That wasn't just an impressive sight; it was part of an airborne supply line.` | `T38_narrator_the_helicopter_had_become.mp3` | `reflective` |
| `T39` | `B10` | `Narrator` | `The Marines had their own similar-looking transport helicopter, but its story took a different turn.` | `T39_narrator_the_marines_had_similarlooking.mp3` | `measured` |
| `T40` | `B10` | `Narrator` | `Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh.` | `T40_narrator_their_chfortysix_sea_knight.mp3` | `measured` |
| `T41` | `B10` | `Narrator` | `But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region.` | `T41_narrator_but_structural_problems_nineteen.mp3` | `measured` |
| `T42` | `B10` | `Narrator` | `Remember those old Choctaws, which came back to help fill the gap while the newer aircraft were being modified?` | `T42_narrator_and_those_old_choctaws.mp3` | `storytelling` |
| `T43` | `B11` | `Narrator` | `If you're waiting for the rest of the helicopter... that's it.` | `T43_narrator_and_then_theres_this.mp3` | `lightly amused` |
| `T44` | `B11` | `Narrator` | `That's the C-H-fifty-four Tarhe, or Skycrane, and just look at the crewman standing beneath it.` | `T44_narrator_thats_the_chfiftyfour_tarhe.mp3` | `curious` |
| `T45` | `B11` | `Narrator` | `That unusual design let it carry heavy equipment and even detachable hospital pods.` | `T45_narrator_that_unusual_aircraft_carried.mp3` | `engaging` |
| `T46` | `B11` | `Narrator` | `And the Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.` | `T46_narrator_and_the_marines_chfiftythree.mp3` | `engaging` |
| `T47` | `B12` | `Narrator` | `But not everything lifted into the air was equipment.` | `T47_narrator_but_not_everything_lifted.mp3` | `solemnly` |
| `T48` | `B12` | `Narrator` | `Beginning in nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade.` | `T48_narrator_beginning_nineteen_sixtytwo_army.mp3` | `sober` |
| `T49` | `B12` | `Narrator` | `Roughly half were Vietnamese troops and civilians.` | `T49_narrator_roughly_half_were_vietnamese.mp3` | `measured` |
| `T50` | `B12` | `Narrator` | `On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire.` | `T50_narrator_july_first_nineteen_sixtyfour.mp3` | `sober` |
| `T51` | `B12` | `Narrator` | `Kelly's reply over the radio was simply: When I have your wounded.` | `T51_narrator_kellys_reply_over_the.mp3` | `solemnly` |
| `T52` | `B12` | `Narrator` | `He was killed soon afterward while carrying out that rescue mission.` | `T52_narrator_was_killed_soon_afterward.mp3` | `reflective` |
| `T53` | `B13` | `Narrator` | `For other rescue crews, reaching people far from their bases posed a different problem.` | `T53_narrator_for_other_rescue_crews.mp3` | `thoughtfully` |
| `T54` | `B13` | `Narrator` | `The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had only so much fuel.` | `T54_narrator_the_air_forces_hhthreee.mp3` | `thoughtfully` |
| `T55` | `B13` | `Narrator` | `So came an extraordinary idea: what if a helicopter could refuel in the air?` | `T55_narrator_came_extraordinary_idea_what.mp3` | `intrigued` |
| `T56` | `B13` | `Narrator` | `In December nineteen sixty-five, Major Harry Dunn took part in a test that helped make that idea a reality.` | `T56_narrator_december_nineteen_sixtyfive_major.mp3` | `storytelling` |
| `T57` | `B13` | `Narrator` | `And this later photograph gives you a sense of just how unusual those aircraft looked alongside a tanker.` | `T57_narrator_and_this_later_photograph.mp3` | `storytelling` |
| `T58` | `B13` | `Narrator` | `Even then, some rescue missions remained beyond their reach.` | `T58_narrator_even_then_some_rescue.mp3` | `reflective` |
| `T59` | `B14` | `Narrator` | `Remember those Choctaws that went to South Vietnam's Air Force?` | `T59_narrator_and_remember_those_helicopters.mp3` | `conversational` |
| `T60` | `B14` | `Narrator` | `As American forces withdrew, South Vietnamese crews inherited large fleets of Hueys and Chinooks.` | `T60_narrator_american_forces_withdrew_south.mp3` | `observant` |
| `T61` | `B14` | `Narrator` | `But by May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation.` | `T61_narrator_but_may_nineteen_seventyone.mp3` | `observant` |
| `T62` | `B14` | `Narrator` | `Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet.` | `T62_narrator_later_shortages_spare_parts.mp3` | `measured` |
| `T63` | `B15` | `Narrator` | `There's another fleet we see less often in familiar footage: North Vietnam's.` | `T63_narrator_and_what_about_the.mp3` | `curious` |
| `T64` | `B15` | `Narrator` | `North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.` | `T64_narrator_north_vietnams_nine_hundred.mp3` | `curious` |
| `T65` | `B15` | `Narrator` | `Just look at the Mi-six in this museum photograph — big feels like an understatement.` | `T65_narrator_just_look_the_giant.mp3` | `curious` |
| `T66` | `B15` | `Narrator` | `Vietnamese accounts describe them carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.` | `T66_narrator_vietnamese_accounts_describe_them.mp3` | `storytelling` |
| `T67` | `B15` | `Narrator` | `We can document those roles, but not a complete wartime flight total from the sources we have.` | `T67_narrator_those_accounts_tell_great.mp3` | `matter-of-fact` |
| `T68` | `B16` | `Narrator` | `In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others.` | `T68_narrator_april_nineteen_seventyfive_some.mp3` | `sober` |
| `T69` | `B16` | `Narrator` | `It's a very different image from those early photographs of Flying Bananas.` | `T69_narrator_its_very_different_image.mp3` | `reflective` |
| `T70` | `B16` | `Narrator` | `The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war.` | `T70_narrator_the_banana_the_huey.mp3` | `reflective` |
| `T71` | `B16` | `Narrator` | `Different machines, different jobs, and people trying to keep them flying.` | `T71_narrator_different_machines_different_jobs.mp3` | `warmly` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T71` · `AA-22`)

### `B01` (`0:00–0:30` · `43` từ ≈ `17.4 s` · `VO avail=23 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T01 curious ba hình dáng; T02 lightly amused, nhấn 'shopping list' như lời bình tự nhiên; T03 đặt câu hỏi khám phá, không trailer.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu hàng không trên VF-01, tắt âm gốc.

**`T01`** -> `T01_narrator_flying_banana_flying_crane.mp3` *(`curious`)*
```text
[curious] A flying banana, a flying crane, and the unmistakable Huey.
```

**`T02`** -> `T02_narrator_unlikely_lineup_but_all.mp3` *(`lightly amused`)*
```text
[lightly amused] No, that's not a shopping list: all three flew in the Vietnam War, and the north had enormous Soviet-built helicopters too.
```

**`T03`** -> `T03_narrator_how_did_such_different.mp3` *(`intrigued`)*
```text
[intrigued] So how did such different machines end up in the same war?
```

### `B02` (`0:30–1:10` · `76` từ ≈ `30.8 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T04–06 storytelling; T07 lightly amused, để mắt thấy dáng cong trước rồi mới nhận xét; T08 hạ nhẹ, không kéo tiếng cười sang giới hạn thực địa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc khám phá đầu 1960 nhẹ nhàng; chừa nhịp nhìn VA-01.

**`T04`** -> `T04_narrator_lets_start_with_the.mp3` *(`storytelling`)*
```text
[storytelling] Before the Huey became so familiar, the Banana was already in Saigon.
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
[lightly amused] For once, the nickname needs no explanation: curved body, a rotor at each end, and a piston engine inside.
```

**`T08`** -> `T08_narrator_certainly_had_memorable_shape.mp3` *(`reflective`)*
```text
[reflective] It certainly had a memorable shape, but its time with the Army in Vietnam was short.
```

### `B03` (`1:10–1:50` · `70` từ ≈ `28.4 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T09–10 matter-of-fact; T11 curious lật kỳ vọng; T12–13 nối về Choctaw và VNAF, không pha trò về giới hạn tải.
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
[curious] But piston-powered helicopters weren't done with Vietnam just yet.
```

**`T12`** -> `T12_narrator_the_marines_brought_their.mp3` *(`storytelling`)*
```text
[storytelling] The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.
```

**`T13`** -> `T13_narrator_some_even_went_south.mp3` *(`warmly`)*
```text
[warmly] Some even went to South Vietnam's Air Force, a story we'll come back to later.
```

### `B04` (`1:50–2:25` · `55` từ ≈ `22.3 s` · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T14–17 conversational, nhấn 'hidden under the skin'; không đọc như catalogue.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Bật tầng nhạc sáng hơn trên VF-01/VF-02.

**`T14`** -> `T14_narrator_meanwhile_the_hueys_big.mp3` *(`conversational`)*
```text
[conversational] The Huey's big change, though, was hidden under the skin.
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
- **Chỉ dẫn giọng AI / Diễn xuất:** T18 như lời mời chơi spot the difference; T19–21 measured rõ điều kiện test 184 vs >1,000 lb; T22 deadpan, rơi nhẹ ở 'performance'.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chậm lại nửa nhịp ở 184 lb rồi mở ở 1,063 lb trên VF-06.

**`T18`** -> `T18_narrator_now_put_two_later.mp3` *(`lightly amused`)*
```text
[lightly amused] Spot the difference between these two later Hueys — and no, that's not the same picture twice.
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
[dryly] Same profile picture, very different performance.
```

### `B06` (`3:05–3:30` · `37` từ ≈ `15.0 s` · `VO avail=21 s`)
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
[intrigued] But a Huey wasn't the answer to every job.
```

### `B07` (`3:30–4:05` · `59` từ ≈ `23.9 s` · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T26 lightly amused: callback banana → egg, không làm giọng hoạt hình; T27–28 kể chức năng; T29 chuyển bằng tương phản hình dáng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc detective nhẹ (BGM-24) trên VA-10/VA-09.

**`T26`** -> `T26_narrator_for_start_meet_this.mp3` *(`lightly amused`)*
```text
[lightly amused] We've had a banana, and now an egg — apparently we're doing breakfast.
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
[curious] That little round body is about as far from our next helicopter as you can get.
```

### `B08` (`4:05–4:50` · `67` từ ≈ `27.2 s` · `VO avail=38 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T30–32 đối chiếu hình trước, T31 lightly amused ở 'portrait mode'; T33–34 matter-of-fact về vai trò lịch sử, không đùa trên tác chiến.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng ngắn quan sát split VA-12 vs VA-05.

**`T30`** -> `T30_narrator_the_cobra_took_helicopter.mp3` *(`observant`)*
```text
[observant] Meet the Cobra, which took helicopter design in the opposite direction.
```

**`T31`** -> `T31_narrator_from_the_front_the.mp3` *(`lightly amused`)*
```text
[lightly amused] From the front, the A-H-one-G looks as if someone switched the helicopter to portrait mode.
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

### `B09` (`4:50–5:25` · `60` từ ≈ `24.3 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T35–36 engaging đổi quy mô, liên tưởng moving company nhẹ; T37 quan sát tải trong footage thật; T38 reflective, không giễu cợt công việc hậu cần.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Tăng tầng trầm cơ khí BGM-25 trên VF-04/VF-10.

**`T35`** -> `T35_narrator_from_that_narrow_cockpit.mp3` *(`engaging`)*
```text
[engaging] Now go from two seats in a row to something that looks like a moving company with rotors.
```

**`T36`** -> `T36_narrator_thats_the_chfortyseven_chinook.mp3` *(`engaging`)*
```text
[engaging] That's the C-H-forty-seven Chinook, and the wartime footage gives you a sense of its scale.
```

**`T37`** -> `T37_narrator_watch_the_loads_hanging.mp3` *(`observant`)*
```text
[observant] Look at the cargo hanging underneath — not everything fits in the cabin.
```

**`T38`** -> `T38_narrator_the_helicopter_had_become.mp3` *(`reflective`)*
```text
[reflective] That wasn't just an impressive sight; it was part of an airborne supply line.
```

### `B10` (`5:25–5:55` · `61` từ ≈ `24.7 s` · `VO avail=26 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T39–41 measured về vấn đề kết cấu; T42 storytelling hồi đáp Choctaw, hoàn toàn không đùa trên khó khăn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ tầng trầm về nhạc thực tế rõ chữ trên VA-16.

**`T39`** -> `T39_narrator_the_marines_had_similarlooking.mp3` *(`measured`)*
```text
[measured] The Marines had their own similar-looking transport helicopter, but its story took a different turn.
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
[storytelling] Remember those old Choctaws, which came back to help fill the gap while the newer aircraft were being modified?
```

### `B11` (`5:55–6:35` · `50` từ ≈ `20.3 s` · `VO avail=32 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T43 lightly amused, khoảng ngưng trước 'that's it' để hình tự trả lời (Audition C [chuckles] tách riêng); T44–46 tò mò trước quy mô và công năng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc mở rộng không gian BGM-26 tôn kích thước VA-31/VA-29/VA-30/VA-19.

**`T43`** -> `T43_narrator_and_then_theres_this.mp3` *(`lightly amused`)*
```text
[lightly amused] If you're waiting for the rest of the helicopter... that's it.
```

**`T44`** -> `T44_narrator_thats_the_chfiftyfour_tarhe.mp3` *(`curious`)*
```text
[curious] That's the C-H-fifty-four Tarhe, or Skycrane, and just look at the crewman standing beneath it.
```

**`T45`** -> `T45_narrator_that_unusual_aircraft_carried.mp3` *(`engaging`)*
```text
[engaging] That unusual design let it carry heavy equipment and even detachable hospital pods.
```

**`T46`** -> `T46_narrator_and_the_marines_chfiftythree.mp3` *(`engaging`)*
```text
[engaging] And the Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.
```

### `B12` (`6:35–7:25` · `81` từ ≈ `32.8 s` · `VO avail=42 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T47 solemnly chuyển sắc thái; T48–50 sober/measured; T51 solemnly nguyên văn giọng narrator (0 diễn Kelly); T52 reflective.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** BGM-10 nhẹ ở S33–34, rút tắt hoàn toàn trước khoảng lặng sạch S35.

**`T47`** -> `T47_narrator_but_not_everything_lifted.mp3` *(`solemnly`)*
```text
[solemnly] But not everything lifted into the air was equipment.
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

**`T51`** -> `T51_narrator_kellys_reply_over_the.mp3` *(`solemnly`)*
```text
[solemnly] Kelly's reply over the radio was simply: When I have your wounded.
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

### `B14` (`8:15–8:55` · `57` từ ≈ `23.1 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T59 hồi đáp Choctaw, T60–61 kể rõ số liệu, T62 measured; không đùa trên khó khăn bảo trì hay dịch thuật.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở trầm BGM-25 (0:00–0:45) rõ chữ trên VA-15/VA-02/VA-06.

**`T59`** -> `T59_narrator_and_remember_those_helicopters.mp3` *(`conversational`)*
```text
[conversational] Remember those Choctaws that went to South Vietnam's Air Force?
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

### `B15` (`8:55–9:40` · `75` từ ≈ `30.4 s` · `VO avail=39 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T63–64 curious bình đẳng Bắc–Nam; T65 curious nhấn 'understatement' với sự thán phục kích thước; T66–67 storytelling/matter-of-fact, giữ giới hạn nguồn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp trầm điềm tĩnh trên bản đồ Bắc Bộ, Mi-4 (VA-23), Mi-6 (VA-25/24).

**`T63`** -> `T63_narrator_and_what_about_the.mp3` *(`curious`)*
```text
[curious] There's another fleet we see less often in familiar footage: North Vietnam's.
```

**`T64`** -> `T64_narrator_north_vietnams_nine_hundred.mp3` *(`curious`)*
```text
[curious] North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.
```

**`T65`** -> `T65_narrator_just_look_the_giant.mp3` *(`curious`)*
```text
[curious] Just look at the Mi-six in this museum photograph — big feels like an understatement.
```

**`T66`** -> `T66_narrator_vietnamese_accounts_describe_them.mp3` *(`storytelling`)*
```text
[storytelling] Vietnamese accounts describe them carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.
```

**`T67`** -> `T67_narrator_those_accounts_tell_great.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] We can document those roles, but not a complete wartime flight total from the sources we have.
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
| Thời lượng tính (`v1.3`) | `410.7 s` thoại (`1013` từ @ `148 WPM effective`); `10:40` chỉ là cửa sổ tham chiếu | Đếm khoảng trắng §3b; từng beat không vượt VO avail ở 148 WPM; chưa đo take mới. |
| Baseline `v1.2` (lịch sử, không phải phép đo v1.3) | `401.36 s` thoại thực, `156.1 WPM` trên `1,044` từ | File đầu vào báo `ffprobe` 71 tệp; chưa kiểm độc lập audio. |
| Đổi mới so với `v1.2` | `23/71` T-ID đổi lời/tag; `48/71` giữ nguyên lời và tag | Đối chiếu bản đầu vào với §3b/§4 mới. |
| Thời lượng & WPM đo thực tế (`v1.3`) | **`394.88 s` thoại thực** (`153.9 WPM` trên `1,013` từ TTS `§3b`; `23` take mới + `48` take v1.2) | Đo `ffprobe` trọn `71/71` tệp [`assets/audio/`](../../assets/audio/) (`Flow oFYloOWSilGLXkXoeYTO`, `T43=3.60 s` `[lightly amused]`). |
| Nghe kiểm tra `1x` | Pending | Chưa audition bản v1.3; kiểm cả tên riêng, nhịp cười, continuity giữa take và ranh giới nghiêm túc. |
| AA-22 | §3b = §4 sau bóc tag (`71/71`); `05_SCRIPT v1.3` parity synced | Chạy lại kiểm chứng cục bộ; chờ Owner duyệt QC review. |

### 5b. Audition C Riêng — Thử nghiệm `[chuckles]` (Không phải bản production `§4`)

`[chuckles]` vẫn ngoài allowlist của dossier EP-03. Không chuyển vào production trước khi Owner nghe và validator cho phép. Audition C cũ T43 (`6.00 s` so với `5.52 s` production) là dữ liệu v1.2, không khớp wording mới. Chỉ thử nếu cần; không quota tiếng cười.

- **Ưu tiên 1 — `T43` (`B11`):**
```audition
[lightly amused] If you're waiting for the rest of the helicopter... [chuckles] that's it.
```
- **Tùy chọn 2 — `T26` (`B07`):**
```audition
[lightly amused] We've had a banana, and now an egg — [chuckles] apparently we're doing breakfast.
```

---

## 6. Editorial Revision Handoff — v1.3

### 6.1. Tham chiếu cách kể đương đại (review 2026-12-15)

- [Mustard](https://www.youtube.com/@MustardChannel): tham chiếu gần nhất về lịch sử kỹ thuật giải trí, phát hiện thú vị và trình bày đẹp; dùng humor tiết chế trên thiết kế và ngoại hình.
- [OverSimplified — phân tích Prohibition](https://refs.video/channels/oversimplified): phối hợp lời và visual gag; áp dụng nguyên lý setup → nhìn thấy → payoff, không sao chép lời, nhân vật hay âm thanh.
- [Historically — phân tích định dạng](https://dna.seedflows.ai/channel/heyhistorically): liên tưởng Internet và running gag; ở EP-03 dùng câu đùa breakfast và cách diễn đạt đời thường, không dựng thoại lịch sử giả.
- [History Matters](https://www.youtube.com/@HistoryMatters): câu hỏi dễ hiểu dẫn đến phát hiện bất ngờ; dùng ở phép so sánh hai Huey.
- [Know Your Meme — ví dụ meme so sánh năm 2026](https://knowyourmeme.com/photos/3247709): tham chiếu ngữ pháp meme spot-the-difference, không dùng ảnh/clip gốc. Đây là ví dụ lưu hành, không phải bằng chứng đang top trend.

Phạm vi: tham khảo mô tả kênh, ví dụ và phân tích công khai; chưa xem toàn bộ video, chưa đo retention, không khẳng định các câu meme của EP-03 đang viral. Lời mới là sáng tác riêng, không phải trích dẫn của creator.

### 6.2. Chỉ đạo hình ảnh / âm thanh đi cùng lời mới (không phải shot list)

| Điểm | Cơ chế giải trí | Gợi ý thực hiện |
| :--- | :--- | :--- |
| B01–B02 / T02, T07 | Visual list + quan sát | Để từng hình dáng tự xuất hiện; không minh họa giỏ hàng hoặc dựng ảnh lịch sử giả. |
| B05 / T18–T22 | Spot-the-difference + payoff | Hai ảnh đúng biến thể, cùng góc nếu có; chỉ công bố khác biệt sau nhịp nhìn. Nếu tư liệu không đủ giống, dùng câu trung tính và đồng bộ lại §3b/§4. Không bỏ điều kiện phép thử. |
| B07 / T26 | Callback banana → egg | Gợi lại hình Banana ngắn nếu có ích, rồi thấy dáng Loach; không cần sticker đồ ăn nếu làm loãng bản sắc. |
| B08 / T31 | Modern analogy | Hình chính diện Cobra dẫn trước lời 'portrait mode'; không cần clip app hoặc meme có bản quyền. |
| B09 / T35 | Scale contrast | Đổi từ cockpit hẹp sang Chinook, để kích thước tạo thú vị; không đùa trên người gặp nguy hiểm hoặc tổn thất. |
| B11 / T43 | Delayed reveal + deadpan | Nhìn toàn hình Skycrane trước lời chốt; ngưng tự nhiên, không thêm tiếng cười thu sẵn. |
| B12–B14, B16 | Respect / human stakes | Giữ nguyên chất nghiêm túc. T51 quote Kelly nguyên văn; không dùng comedic music, meme hoặc punchline. |
| B15 / T65 | Wonder | Ảnh bảo tàng Mi-six rõ nguồn; sự thán phục kích thước, không biến lực lượng hoặc dân tộc thành đối tượng đùa. |

### 6.3. Change manifest — chỉ gen lại các T-ID sau sau khi duyệt wording

| T-ID | Beat | Wording cũ → mới (mới = §3b/§4) | Tag mới |
| :--- | :--- | :--- | :--- |
| `T02` | `B01` | An unlikely lineup, but all three flew in the Vietnam War; enormous Soviet-built helicopters flew in the north, too. → No, that's not a shopping list: all three flew in the Vietnam War, and the north had enormous Soviet-built helicopters too. | `lightly amused` |
| `T04` | `B02` | Let's start with the Banana, back in Saigon before the Huey became so familiar. → Before the Huey became so familiar, the Banana was already in Saigon. | `storytelling` |
| `T07` | `B02` | Well, that curved body rather explains the nickname, with a large rotor at each end and a piston engine inside. → For once, the nickname needs no explanation: curved body, a rotor at each end, and a piston engine inside. | `lightly amused` |
| `T11` | `B03` | You might expect that to be the end of the piston era, but another piston helicopter stayed. → But piston-powered helicopters weren't done with Vietnam just yet. | `curious` |
| `T14` | `B04` | Meanwhile, the Huey's big innovation was something you couldn't see from the outside. → The Huey's big change, though, was hidden under the skin. | `conversational` |
| `T18` | `B05` | Now put two later Hueys side by side and try to tell them apart. → Spot the difference between these two later Hueys — and no, that's not the same picture twice. | `lightly amused` |
| `T22` | `B05` | So much for judging a helicopter by its silhouette. → Same profile picture, very different performance. | `dryly` |
| `T25` | `B06` | But not every job called for a Huey. → But a Huey wasn't the answer to every job. | `intrigued` |
| `T26` | `B07` | For a start, meet this little fellow with its almost egg-shaped body. → We've had a banana, and now an egg — apparently we're doing breakfast. | `lightly amused` |
| `T29` | `B07` | Quite a change from those roomy Hueys, and the shapes only get more interesting. → That little round body is about as far from our next helicopter as you can get. | `curious` |
| `T30` | `B08` | The Cobra took helicopter design in another direction entirely. → Meet the Cobra, which took helicopter design in the opposite direction. | `observant` |
| `T31` | `B08` | From the front, the A-H-one-G is so narrow it almost looks as if you're seeing it edge-on. → From the front, the A-H-one-G looks as if someone switched the helicopter to portrait mode. | `lightly amused` |
| `T35` | `B09` | From that narrow cockpit, let's turn to aircraft that could carry loads much larger than their own cabins. → Now go from two seats in a row to something that looks like a moving company with rotors. | `engaging` |
| `T37` | `B09` | Watch the loads hanging beneath it as the aircraft crosses the landscape. → Look at the cargo hanging underneath — not everything fits in the cabin. | `observant` |
| `T38` | `B09` | The helicopter had become part of an airborne supply line. → That wasn't just an impressive sight; it was part of an airborne supply line. | `reflective` |
| `T39` | `B10` | The Marines had a similar-looking machine, but its story took a different turn. → The Marines had their own similar-looking transport helicopter, but its story took a different turn. | `measured` |
| `T42` | `B10` | And those old Choctaws we met earlier came back to help fill the gap while the newer aircraft were being modified. → Remember those old Choctaws, which came back to help fill the gap while the newer aircraft were being modified? | `storytelling` |
| `T43` | `B11` | And then there's this one... well, it looks as though somebody forgot to put the cabin on. → If you're waiting for the rest of the helicopter... that's it. | `lightly amused` |
| `T45` | `B11` | That unusual aircraft carried everything from heavy equipment to detachable hospital pods. → That unusual design let it carry heavy equipment and even detachable hospital pods. | `engaging` |
| `T59` | `B14` | And remember those helicopters handed over to South Vietnam's Air Force, which had its own challenge keeping them in the air? → Remember those Choctaws that went to South Vietnam's Air Force? | `conversational` |
| `T63` | `B15` | And what about the helicopters in North Vietnam, which we see less often in familiar footage? → There's another fleet we see less often in familiar footage: North Vietnam's. | `curious` |
| `T65` | `B15` | Just look at the giant Mi-six in this museum photograph, a glimpse of that less familiar part of the war. → Just look at the Mi-six in this museum photograph — big feels like an understatement. | `curious` |
| `T67` | `B15` | Those accounts tell us a great deal, but the sources for this episode don't establish a complete wartime flight total. → We can document those roles, but not a complete wartime flight total from the sources we have. | `matter-of-fact` |

**Bàn giao:** Sync lời sạch của `23` T-ID vào `long/en/05_SCRIPT.md` v1.3, giữ mã chứng cứ từ các câu tương ứng, cập nhật số từ/AA-22/AA-23/QG-5. Không thay đổi nội dung sự kiện ngoài phạm vi wording/ẩn dụ; xác minh nguồn gốc trước khi PASS. Giữ toàn bộ 71 T-ID, tên MP3, cấu hình ElevenLabs và quy trình D-212. Chỉ gen lại các take đổi sau duyệt, audition riêng nếu cần, nghe liền mạch cả tập, đo duration thực và retime timeline theo Natural Runtime; không ép giọng hoặc độn footage để đạt 10:40. Nếu đổi câu theo tư liệu thật, cập nhật đồng thời cả hai file và manifest.
