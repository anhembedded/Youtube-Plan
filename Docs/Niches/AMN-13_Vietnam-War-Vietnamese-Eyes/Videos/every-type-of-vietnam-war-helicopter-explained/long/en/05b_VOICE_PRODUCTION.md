# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Helicopters of the Vietnam War Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟡 Draft *(Văn bản khóa `71/71` câu `T01..T71`, chờ gen TTS & nghe kiểm `1x`)*
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, `1030` đơn vị lời, đồng bộ `10:40` / `B01..B17`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & ElevenLabs AI Parameters)

### Phương án Giọng đọc (Quyết định chọn nhà cung cấp/thu âm thuộc về Owner):
- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp chuẩn `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** — hoặc giọng người thật do Owner chọn trước Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho ElevenLabs (`Chuck Miller` · *Historical Aviation Adventure*):
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` *(chuẩn đo tập trước `~148 WPM effective`)* | Trầm, điềm tĩnh, sáng và tò mò tự nhiên; hợp giọng phiêu lưu lịch sử hàng không của `EP-03`. |
| **Engine / Model** | **`Eleven v4`** (`§4` dùng Audio Tags allowlist hoặc gen từ chữ sạch `§3b`; không dùng `<break>` SSML) | Giữ `0` tag lạ trong bảng gốc `§3b` (`D-212`). |
| **Speed (`WPM`)** | **`0.95 – 1.0`** (`~148 WPM` `basis=effective`, dải `130–155 WPM` tại `03_STYLE_GUIDE.md` §4.2) | Đọc rõ mã máy bay, địa danh Việt Nam và khoảng nghỉ tự nhiên. |
| **Stability / Similarity / Style** | Stability **`0.55–0.65`** · Similarity **`0.75–0.80`** · Style **`0.10–0.20`** · Speaker Boost **`On`** | Cho phép lên xuống nhẹ ở `B02/B07/B11` và giữ sự trang nghiêm ở `B12/B16`. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp `03_STYLE_GUIDE.md` §3.2. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Dùng khi gen hoặc chỉ đạo thu âm toàn tập `EP-03` — không đưa vào văn bản TTS):*
> **Voice & Sonic Identity (`EP-03 — Historical Aviation Adventure Documentary`):**
> Speak like an observant aviation historian guiding viewers across real archival photographs and wartime film (`~148 WPM`). Open warmly with quiet curiosity on the silhouettes, keep technical labels effortless (`H-twenty-one`, `U-H-one-D`, `C-H-forty-seven`), enjoy the visual contrast of the `"Flying Banana"` (`B02`), the tiny `"Loach"` (`B07`), and the towering `"Skycrane"` (`B11`), drop into restrained, unadorned stillness on Charles Kelly's radio reply (`B12`) and the `1972` limits (`B13`), treat both South and North Vietnamese aviation records with even, unhurried clarity (`B14–B15`), and end in quiet reflection (`B16`). **Strictly avoid:** encyclopedic monotony, breathless hype, fake radio static, or dramatic war clichés.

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

- **Chuẩn tag `Eleven v4` (`strip_voice_tags.py`):** `§3b` giữ `71/71` câu sạch `0` tag (`--allow=""`); `§4` chỉ dùng danh sách allowlist chuẩn của kênh: **`conversational,curious,dryly,engaging,firmly,intrigued,lightly amused,matter-of-fact,measured,observant,quietly,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly`** (`0` `BANNED_TAGS`, `0` `<break>`).
- **Khoảng lặng tách ngoài file thu (`D-212` `timeline.json` `start`):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chừa 1.5 s chuyển động VF-01/VF-04 mở màn trong B01 và chừa 1.5 s nhìn khung rỗng VA-17 ở đầu B11 trước khi gọi tên.`
  - `[Ghi chú dựng — Khoảng lặng 2]: Chừa 1.0 s quan sát ảnh đối chiếu mũi hẹp VA-12 vs VA-05 tại B08.`
  - `[Ghi chú dựng — Khoảng lặng 3]: Giữ 2.0 s khoảng lặng hữu cơ sau câu nói của Charles Kelly ở B12 trước câu kết beat.`
  - `[Ghi chú dựng — Khoảng lặng 4]: Giữ trọn 25.0 s đuôi B17 không lời (10 s Selected Sources + 15 s Native End Screen).`

---

## 3b. Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T71`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | `Narrator` | `Most Vietnam War photos show the Huey.` | `T01_narrator_most_vietnam_war_photos.mp3` | `curious` |
| `T02` | `B01` | `Narrator` | `Yet the war's skies also carried bent twin-rotor transports, hollow-bodied cranes, and Soviet-built lifters over North Vietnam.` | `T02_narrator_yet_the_wars_skies.mp3` | `observant` |
| `T03` | `B01` | `Narrator` | `Behind every strange shape sat shifting roles, tropical climate limits, and the crews who kept them flying.` | `T03_narrator_behind_every_strange_shape.mp3` | `thoughtfully` |
| `T04` | `B02` | `Narrator` | `Before the Huey ever dominated Vietnam, American helicopter aviation arrived in Saigon in a stranger form.` | `T04_narrator_before_the_huey_ever.mp3` | `storytelling` |
| `T05` | `B02` | `Narrator` | `In December nineteen sixty-one, the transport ship Core unloaded two American Army companies flying the H-twenty-one Shawnee.` | `T05_narrator_december_nineteen_sixtyone_the.mp3` | `storytelling` |
| `T06` | `B02` | `Narrator` | `Crews quickly nicknamed its curved twin-rotor body the Flying Banana.` | `T06_narrator_crews_quickly_nicknamed_its.mp3` | `lightly amused` |
| `T07` | `B02` | `Narrator` | `Powered by a single piston engine spinning two huge rotors, it looked revolutionary at arrival.` | `T07_narrator_powered_single_piston_engine.mp3` | `observant` |
| `T08` | `B02` | `Narrator` | `Yet within three years, the Army pulled it out.` | `T08_narrator_yet_within_three_years.mp3` | `matter-of-fact` |
| `T09` | `B03` | `Narrator` | `Tropical heat and humidity hit early piston engines hard, draining lifting power in dense lowland air.` | `T09_narrator_tropical_heat_and_humidity.mp3` | `matter-of-fact` |
| `T10` | `B03` | `Narrator` | `By June nineteen sixty-four, the American Army retired the H-twenty-one from combat in Vietnam.` | `T10_narrator_june_nineteen_sixtyfour_the.mp3` | `matter-of-fact` |
| `T11` | `B03` | `Narrator` | `Yet piston aircraft did not fail everywhere.` | `T11_narrator_yet_piston_aircraft_did.mp3` | `matter-of-fact` |
| `T12` | `B03` | `Narrator` | `Marine Corps U-H-thirty-four Choctaws reached Soc Trang in April nineteen sixty-two and served for seven years.` | `T12_narrator_marine_corps_uhthirtyfour_choctaws.mp3` | `storytelling` |
| `T13` | `B03` | `Narrator` | `Before long, Marines began handing Choctaws to South Vietnam's Air Force—a shift that would matter later.` | `T13_narrator_before_long_marines_began.mp3` | `observant` |
| `T14` | `B04` | `Narrator` | `What transformed helicopter flight was hidden beneath the cowling: a compact gas turbine engine.` | `T14_narrator_what_transformed_helicopter_flight.mp3` | `engaging` |
| `T15` | `B04` | `Narrator` | `Compared with bulky piston blocks, the turbine delivered far greater power without heavy iron overhead.` | `T15_narrator_compared_with_bulky_piston.mp3` | `conversational` |
| `T16` | `B04` | `Narrator` | `Built around it was the U-H-one Iroquois, universally nicknamed the Huey.` | `T16_narrator_built_around_was_the.mp3` | `conversational` |
| `T17` | `B04` | `Narrator` | `Wide sliding doors and a modular cabin let engineers stretch one basic design into a troop carrier, gunship, and ambulance.` | `T17_narrator_wide_sliding_doors_and.mp3` | `observant` |
| `T18` | `B05` | `Narrator` | `From the outside, stretched Hueys looked nearly identical.` | `T18_narrator_from_the_outside_stretched.mp3` | `observant` |
| `T19` | `B05` | `Narrator` | `Yet nineteen sixty-seven Army tests in the hot Central Highlands exposed a dramatic gap.` | `T19_narrator_yet_nineteen_sixtyseven_army.mp3` | `intrigued` |
| `T20` | `B05` | `Narrator` | `Hovering out of ground effect at ninety-five degrees, an earlier U-H-one-D could hoist only one hundred eighty-four pounds—barely one soldier.` | `T20_narrator_hovering_out_ground_effect.mp3` | `intrigued` |
| `T21` | `B05` | `Narrator` | `Replacing its engine created the U-H-one-H, lifting over one thousand sixty pounds in the same trial.` | `T21_narrator_replacing_its_engine_created.mp3` | `matter-of-fact` |
| `T22` | `B05` | `Narrator` | `The outer silhouette stayed familiar while its inner capability transformed.` | `T22_narrator_the_outer_silhouette_stayed.mp3` | `thoughtfully` |
| `T23` | `B06` | `Narrator` | `Soon Hueys carried American, Australian, and South Korean units, while hundreds transferred to South Vietnam's Air Force.` | `T23_narrator_soon_hueys_carried_american.mp3` | `conversational` |
| `T24` | `B06` | `Narrator` | `Active American Army inventories alone still held over four thousand Hueys near the war's end.` | `T24_narrator_active_american_army_inventories.mp3` | `matter-of-fact` |
| `T25` | `B06` | `Narrator` | `Yet one utility frame could not shoulder every specialized role.` | `T25_narrator_yet_one_utility_frame.mp3` | `thoughtfully` |
| `T26` | `B07` | `Narrator` | `For low-altitude reconnaissance, crews moved away from roomy transports toward something built solely to see.` | `T26_narrator_for_lowaltitude_reconnaissance_crews.mp3` | `observant` |
| `T27` | `B07` | `Narrator` | `Following earlier glass-bubble scouts came the O-H-six-A Cayuse, widely nicknamed the Loach.` | `T27_narrator_following_earlier_glassbubble_scouts.mp3` | `lightly amused` |
| `T28` | `B07` | `Narrator` | `Arriving in nineteen sixty-six, its teardrop fuselage weighed just over one thousand one hundred fifty pounds empty.` | `T28_narrator_arriving_nineteen_sixtysix_its.mp3` | `matter-of-fact` |
| `T29` | `B07` | `Narrator` | `Small, nimble, and stripped of troop benches, it opened a chapter where mission dictated every curve of aluminum.` | `T29_narrator_small_nimble_and_stripped.mp3` | `curious` |
| `T30` | `B08` | `Narrator` | `When commanders needed a dedicated armed escort, designers took the opposite path—and shaved the Huey's width down.` | `T30_narrator_when_commanders_needed_dedicated.mp3` | `observant` |
| `T31` | `B08` | `Narrator` | `Look straight at the A-H-one-G Cobra from the front.` | `T31_narrator_look_straight_the_ahoneg.mp3` | `observant` |
| `T32` | `B08` | `Narrator` | `Instead of seating two pilots side by side, its tandem cockpit narrowed the fuselage to thirty-six inches wide.` | `T32_narrator_instead_seating_two_pilots.mp3` | `observant` |
| `T33` | `B08` | `Narrator` | `Entering combat in nineteen sixty-seven, the Cobra became the war's first purpose-built attack helicopter.` | `T33_narrator_entering_combat_nineteen_sixtyseven.mp3` | `matter-of-fact` |
| `T34` | `B08` | `Narrator` | `The Marines later tested twin-engine Sea Cobras to reduce single-engine risks over water and jungle.` | `T34_narrator_the_marines_later_tested.mp3` | `matter-of-fact` |
| `T35` | `B09` | `Narrator` | `Once helicopters moved people, armies asked them to haul heavy loads across roadless terrain.` | `T35_narrator_once_helicopters_moved_people.mp3` | `storytelling` |
| `T36` | `B09` | `Narrator` | `Lead heavy-lift duties fell to the twin-rotor C-H-forty-seven Chinook.` | `T36_narrator_lead_heavylift_duties_fell.mp3` | `storytelling` |
| `T37` | `B09` | `Narrator` | `Hovering above red clay landing zones, Chinooks carried artillery pieces, fuel bladders, and timber slung beneath their bellies.` | `T37_narrator_hovering_above_red_clay.mp3` | `observant` |
| `T38` | `B09` | `Narrator` | `Watching them lift turned helicopter operations from light shuttle flights into an airborne supply line.` | `T38_narrator_watching_them_lift_turned.mp3` | `thoughtfully` |
| `T39` | `B10` | `Narrator` | `Heavy lifting pushed metal to its limits.` | `T39_narrator_heavy_lifting_pushed_metal.mp3` | `sober` |
| `T40` | `B10` | `Narrator` | `The Marines' twin-rotor C-H-forty-six Sea Knight carried vital supply runs around northern bases like Khe Sanh.` | `T40_narrator_the_marines_twinrotor_chfortysix.mp3` | `matter-of-fact` |
| `T41` | `B10` | `Narrator` | `Yet in nineteen sixty-seven, structural and gearbox cracks cut Marine lift capacity in that corps nearly in half.` | `T41_narrator_yet_nineteen_sixtyseven_structural.mp3` | `sober` |
| `T42` | `B10` | `Narrator` | `While engineers modified three hundred twenty-five aircraft, aging Choctaws returned to bridge the gap.` | `T42_narrator_while_engineers_modified_three.mp3` | `matter-of-fact` |
| `T43` | `B11` | `Narrator` | `And one machine solved oversized cargo by removing the fuselage cabin altogether.` | `T43_narrator_and_one_machine_solved.mp3` | `curious` |
| `T44` | `B11` | `Narrator` | `Beside a crewman on a Vietnam runway, the C-H-fifty-four Tarhe—the Skycrane—looks like a flying steel bridge.` | `T44_narrator_beside_crewman_vietnam_runway.mp3` | `observant` |
| `T45` | `B11` | `Narrator` | `Built to hoist more than its own empty weight, it slung heavy artillery, bulldozers, and detachable hospital pods.` | `T45_narrator_built_hoist_more_than.mp3` | `observant` |
| `T46` | `B11` | `Narrator` | `Nearby, Marine C-H-fifty-three Sea Stallions hauled downed helicopters back out of remote valleys.` | `T46_narrator_nearby_marine_chfiftythree_sea.mp3` | `conversational` |
| `T47` | `B12` | `Narrator` | `Saving lives mattered even more.` | `T47_narrator_saving_lives_mattered_even.mp3` | `quietly` |
| `T48` | `B12` | `Narrator` | `Starting in nineteen sixty-two, Army Dust Off medical crews carried nearly nine hundred thousand patients over the next decade.` | `T48_narrator_starting_nineteen_sixtytwo_army.mp3` | `measured` |
| `T49` | `B12` | `Narrator` | `Roughly half were South Vietnamese troops and civilians.` | `T49_narrator_roughly_half_were_south.mp3` | `measured` |
| `T50` | `B12` | `Narrator` | `On July first, nineteen sixty-four, near Vinh Long, a ground adviser ordered Major Charles Kelly to pull out under heavy fire.` | `T50_narrator_july_first_nineteen_sixtyfour.mp3` | `sober` |
| `T51` | `B12` | `Narrator` | `Over the radio, Kelly answered simply: When I have your wounded.` | `T51_narrator_over_the_radio_kelly.mp3` | `solemnly` |
| `T52` | `B12` | `Narrator` | `Moments later, gunfire killed him in the cockpit, sealing Dust Off's reputation for the rest of the war.` | `T52_narrator_moments_later_gunfire_killed.mp3` | `somber` |
| `T53` | `B13` | `Narrator` | `Farther north, Air Force rescue teams faced a harder barrier: distance.` | `T53_narrator_farther_north_air_force.mp3` | `measured` |
| `T54` | `B13` | `Narrator` | `Heavy H-H-three-E and H-H-fifty-three crews could wait over hostile ground only until fuel ran low.` | `T54_narrator_heavy_hhthreee_and_hhfiftythree.mp3` | `measured` |
| `T55` | `B13` | `Narrator` | `Skeptics warned a helicopter could break apart behind a four-engine tanker's wake.` | `T55_narrator_skeptics_warned_helicopter_could.mp3` | `measured` |
| `T56` | `B13` | `Narrator` | `In December nineteen sixty-five, Major Harry Dunn proved it could ride that wake like a boat until the refueling probe locked.` | `T56_narrator_december_nineteen_sixtyfive_major.mp3` | `engaging` |
| `T57` | `B13` | `Narrator` | `Refueling helped Air Force units rescue over thirty-eight hundred people across Southeast Asia.` | `T57_narrator_refueling_helped_air_force.mp3` | `matter-of-fact` |
| `T58` | `B13` | `Narrator` | `Yet over Hanoi and Haiphong's dense defenses in nineteen seventy-two, they recorded zero saves.` | `T58_narrator_yet_over_hanoi_and.mp3` | `sober` |
| `T59` | `B14` | `Narrator` | `Receiving aircraft was only half the challenge for South Vietnam's Air Force.` | `T59_narrator_receiving_aircraft_was_only.mp3` | `sober` |
| `T60` | `B14` | `Narrator` | `As American units withdrew, Vietnamese crews inherited massive fleets of Hueys and Chinooks.` | `T60_narrator_american_units_withdrew_vietnamese.mp3` | `matter-of-fact` |
| `T61` | `B14` | `Narrator` | `Yet Air Force reviews record that by May nineteen seventy-one, nearly six thousand pages of helicopter maintenance manuals remained untranslated.` | `T61_narrator_yet_air_force_reviews.mp3` | `reflective` |
| `T62` | `B14` | `Narrator` | `Once spare parts tightened after nineteen seventy-three, half the Huey fleet could sit grounded at times, turning paper bottlenecks into empty skies.` | `T62_narrator_once_spare_parts_tightened.mp3` | `reflective` |
| `T63` | `B15` | `Narrator` | `North Vietnam's skies saw different work.` | `T63_narrator_north_vietnams_skies_saw.mp3` | `curious` |
| `T64` | `B15` | `Narrator` | `Formed at Gia Lam in nineteen fifty-nine, the Nine-Nineteenth Transport Regiment flew Soviet-built Mi-fours and giant Mi-six Hooks.` | `T64_narrator_formed_gia_lam_nineteen.mp3` | `matter-of-fact` |
| `T65` | `B15` | `Narrator` | `Vietnamese records and declassified CIA reports confirm fourteen Mi-four crews and seven Mi-six crews in early nineteen sixty-six.` | `T65_narrator_vietnamese_records_and_declassified.mp3` | `matter-of-fact` |
| `T66` | `B15` | `Narrator` | `Instead of mass assaults, they hauled radar onto peaks, lifted damaged MiG jets from bombed airfields, and sealed flooded dikes in nineteen seventy-one.` | `T66_narrator_instead_mass_assaults_they.mp3` | `observant` |
| `T67` | `B15` | `Narrator` | `Complete wartime sortie totals remain absent from open archives—these survivors now rest in Hanoi museums.` | `T67_narrator_complete_wartime_sortie_totals.mp3` | `measured` |
| `T68` | `B16` | `Narrator` | `By April nineteen seventy-five, evacuated South Vietnamese helicopters were pushed off crowded American carrier decks to clear landing space.` | `T68_narrator_april_nineteen_seventyfive_evacuated.mp3` | `quietly` |
| `T69` | `B16` | `Narrator` | `No single helicopter shape conquered Vietnam.` | `T69_narrator_single_helicopter_shape_conquered.mp3` | `reflective` |
| `T70` | `B16` | `Narrator` | `From the bent Flying Banana and hollow Skycrane to the Huey and Hanoi's cargo lifters, each aircraft answered a different sky.` | `T70_narrator_from_the_bent_flying.mp3` | `reflective` |
| `T71` | `B16` | `Narrator` | `As military histories reflect, heat, engineering, and maintenance shaped every flight.` | `T71_narrator_military_histories_reflect_heat.mp3` | `thoughtfully` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T71` · `AA-22`)

### `B01` (`0:00–0:30` · `41` từ ≈ `16.6 s` · `VO avail=23 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Vào tự nhiên, tò mò sáng rõ; nhấn nhẹ sự tương phản nhiều hình dáng trực thăng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu hàng không trên VF-01, tắt âm gốc.

**`T01`** -> `T01_narrator_most_vietnam_war_photos.mp3` *(`curious`)*
```text
[curious] Most Vietnam War photos show the Huey.
```

**`T02`** -> `T02_narrator_yet_the_wars_skies.mp3` *(`observant`)*
```text
[observant] Yet the war's skies also carried bent twin-rotor transports, hollow-bodied cranes, and Soviet-built lifters over North Vietnam.
```

**`T03`** -> `T03_narrator_behind_every_strange_shape.mp3` *(`thoughtfully`)*
```text
[thoughtfully] Behind every strange shape sat shifting roles, tropical climate limits, and the crews who kept them flying.
```

### `B02` (`0:30–1:10` · `67` từ ≈ `27.2 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp kể ấm và gọn; thoáng nét hóm nhẹ trên "the Flying Banana".
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc khám phá đầu 1960 nhẹ nhàng; chừa nhịp nhìn toàn cảnh VA-01.

**`T04`** -> `T04_narrator_before_the_huey_ever.mp3` *(`storytelling`)*
```text
[storytelling] Before the Huey ever dominated Vietnam, American helicopter aviation arrived in Saigon in a stranger form.
```

**`T05`** -> `T05_narrator_december_nineteen_sixtyone_the.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-one, the transport ship Core unloaded two American Army companies flying the H-twenty-one Shawnee.
```

**`T06`** -> `T06_narrator_crews_quickly_nicknamed_its.mp3` *(`lightly amused`)*
```text
[lightly amused] Crews quickly nicknamed its curved twin-rotor body the Flying Banana.
```

**`T07`** -> `T07_narrator_powered_single_piston_engine.mp3` *(`observant`)*
```text
[observant] Powered by a single piston engine spinning two huge rotors, it looked revolutionary at arrival.
```

**`T08`** -> `T08_narrator_yet_within_three_years.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Yet within three years, the Army pulled it out.
```

### `B03` (`1:10–1:50` · `70` từ ≈ `28.4 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Rành mạch, không kịch tính hóa; chuyển tông hơi tò mò ở câu cuối gieo mạch VNAF.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút percussion bớt dày khi nói về giới hạn nhiệt ẩm; chuyển map nhẹ.

**`T09`** -> `T09_narrator_tropical_heat_and_humidity.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Tropical heat and humidity hit early piston engines hard, draining lifting power in dense lowland air.
```

**`T10`** -> `T10_narrator_june_nineteen_sixtyfour_the.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] By June nineteen sixty-four, the American Army retired the H-twenty-one from combat in Vietnam.
```

**`T11`** -> `T11_narrator_yet_piston_aircraft_did.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Yet piston aircraft did not fail everywhere.
```

**`T12`** -> `T12_narrator_marine_corps_uhthirtyfour_choctaws.mp3` *(`storytelling`)*
```text
[storytelling] Marine Corps U-H-thirty-four Choctaws reached Soc Trang in April nineteen sixty-two and served for seven years.
```

**`T13`** -> `T13_narrator_before_long_marines_began.mp3` *(`observant`)*
```text
[observant] Before long, Marines began handing Choctaws to South Vietnam's Air Force—a shift that would matter later.
```

### `B04` (`1:50–2:25` · `60` từ ≈ `24.3 s` · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở sáng rõ ở từ "gas turbine engine"; giữ nhịp trò chuyện tự nhiên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Bật tầng nhạc sáng hơn trên chuỗi VF-01/VF-02.

**`T14`** -> `T14_narrator_what_transformed_helicopter_flight.mp3` *(`engaging`)*
```text
[engaging] What transformed helicopter flight was hidden beneath the cowling: a compact gas turbine engine.
```

**`T15`** -> `T15_narrator_compared_with_bulky_piston.mp3` *(`conversational`)*
```text
[conversational] Compared with bulky piston blocks, the turbine delivered far greater power without heavy iron overhead.
```

**`T16`** -> `T16_narrator_built_around_was_the.mp3` *(`conversational`)*
```text
[conversational] Built around it was the U-H-one Iroquois, universally nicknamed the Huey.
```

**`T17`** -> `T17_narrator_wide_sliding_doors_and.mp3` *(`observant`)*
```text
[observant] Wide sliding doors and a modular cabin let engineers stretch one basic design into a troop carrier, gunship, and ambulance.
```

### `B05` (`2:25–3:05` · `69` từ ≈ `28.0 s` · `VO avail=34 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ vẻ ngạc nhiên điềm tĩnh như mở một hồ sơ thử nghiệm thật.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chậm lại nửa nhịp ở 184 lb rồi mở nhẹ ở 1,063 lb.

**`T18`** -> `T18_narrator_from_the_outside_stretched.mp3` *(`observant`)*
```text
[observant] From the outside, stretched Hueys looked nearly identical.
```

**`T19`** -> `T19_narrator_yet_nineteen_sixtyseven_army.mp3` *(`intrigued`)*
```text
[intrigued] Yet nineteen sixty-seven Army tests in the hot Central Highlands exposed a dramatic gap.
```

**`T20`** -> `T20_narrator_hovering_out_ground_effect.mp3` *(`intrigued`)*
```text
[intrigued] Hovering out of ground effect at ninety-five degrees, an earlier U-H-one-D could hoist only one hundred eighty-four pounds—barely one soldier.
```

**`T21`** -> `T21_narrator_replacing_its_engine_created.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Replacing its engine created the U-H-one-H, lifting over one thousand sixty pounds in the same trial.
```

**`T22`** -> `T22_narrator_the_outer_silhouette_stayed.mp3` *(`thoughtfully`)*
```text
[thoughtfully] The outer silhouette stayed familiar while its inner capability transformed.
```

### `B06` (`3:05–3:30` · `42` từ ≈ `17.0 s` · `VO avail=21 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đều nhịp, rõ tên các lực lượng; chốt ngắn chuyển sang chuyên môn hóa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc mở rộng không gian địa lý qua VF-09/VF-08/VA-06.

**`T23`** -> `T23_narrator_soon_hueys_carried_american.mp3` *(`conversational`)*
```text
[conversational] Soon Hueys carried American, Australian, and South Korean units, while hundreds transferred to South Vietnam's Air Force.
```

**`T24`** -> `T24_narrator_active_american_army_inventories.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Active American Army inventories alone still held over four thousand Hueys near the war's end.
```

**`T25`** -> `T25_narrator_yet_one_utility_frame.mp3` *(`thoughtfully`)*
```text
[thoughtfully] Yet one utility frame could not shoulder every specialized role.
```

### `B07` (`3:30–4:05` · `62` từ ≈ `25.1 s` · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhẹ, linh hoạt, quan sát trực giác hình dáng giọt nước của Loach.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc gọn thanh, chừa không gian cho ảnh VA-09/VA-10.

**`T26`** -> `T26_narrator_for_lowaltitude_reconnaissance_crews.mp3` *(`observant`)*
```text
[observant] For low-altitude reconnaissance, crews moved away from roomy transports toward something built solely to see.
```

**`T27`** -> `T27_narrator_following_earlier_glassbubble_scouts.mp3` *(`lightly amused`)*
```text
[lightly amused] Following earlier glass-bubble scouts came the O-H-six-A Cayuse, widely nicknamed the Loach.
```

**`T28`** -> `T28_narrator_arriving_nineteen_sixtysix_its.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Arriving in nineteen sixty-six, its teardrop fuselage weighed just over one thousand one hundred fifty pounds empty.
```

**`T29`** -> `T29_narrator_small_nimble_and_stripped.mp3` *(`curious`)*
```text
[curious] Small, nimble, and stripped of troop benches, it opened a chapter where mission dictated every curve of aluminum.
```

### `B08` (`4:05–4:50` · `74` từ ≈ `30.0 s` · `VO avail=38 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mời nhìn thẳng mũi hẹp 36 inch trên VA-12 rồi giải thích điềm tĩnh.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng ngắn 1 s quan sát khung chia đôi VA-12 vs VA-05.

**`T30`** -> `T30_narrator_when_commanders_needed_dedicated.mp3` *(`observant`)*
```text
[observant] When commanders needed a dedicated armed escort, designers took the opposite path—and shaved the Huey's width down.
```

**`T31`** -> `T31_narrator_look_straight_the_ahoneg.mp3` *(`observant`)*
```text
[observant] Look straight at the A-H-one-G Cobra from the front.
```

**`T32`** -> `T32_narrator_instead_seating_two_pilots.mp3` *(`observant`)*
```text
[observant] Instead of seating two pilots side by side, its tandem cockpit narrowed the fuselage to thirty-six inches wide.
```

**`T33`** -> `T33_narrator_entering_combat_nineteen_sixtyseven.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Entering combat in nineteen sixty-seven, the Cobra became the war's first purpose-built attack helicopter.
```

**`T34`** -> `T34_narrator_the_marines_later_tested.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] The Marines later tested twin-engine Sea Cobras to reduce single-engine risks over water and jungle.
```

### `B09` (`4:50–5:25` · `56` từ ≈ `22.7 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng trầm vừa, rộng thoáng; để chuyển động Chinook dẫn trước 1–2 s.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Tăng tầng trầm cơ khí trên VF-04/VF-10, giữ chất phiêu lưu.

**`T35`** -> `T35_narrator_once_helicopters_moved_people.mp3` *(`storytelling`)*
```text
[storytelling] Once helicopters moved people, armies asked them to haul heavy loads across roadless terrain.
```

**`T36`** -> `T36_narrator_lead_heavylift_duties_fell.mp3` *(`storytelling`)*
```text
[storytelling] Lead heavy-lift duties fell to the twin-rotor C-H-forty-seven Chinook.
```

**`T37`** -> `T37_narrator_hovering_above_red_clay.mp3` *(`observant`)*
```text
[observant] Hovering above red clay landing zones, Chinooks carried artillery pieces, fuel bladders, and timber slung beneath their bellies.
```

**`T38`** -> `T38_narrator_watching_them_lift_turned.mp3` *(`thoughtfully`)*
```text
[thoughtfully] Watching them lift turned helicopter operations from light shuttle flights into an airborne supply line.
```

### `B10` (`5:25–5:55` · `55` từ ≈ `22.3 s` · `VO avail=26 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Khách quan, rành mạch khi kể sự cố hộp số 1967, không bi kịch hóa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ tầng trầm về nhạc thực tế rõ chữ trên VA-16.

**`T39`** -> `T39_narrator_heavy_lifting_pushed_metal.mp3` *(`sober`)*
```text
[sober] Heavy lifting pushed metal to its limits.
```

**`T40`** -> `T40_narrator_the_marines_twinrotor_chfortysix.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] The Marines' twin-rotor C-H-forty-six Sea Knight carried vital supply runs around northern bases like Khe Sanh.
```

**`T41`** -> `T41_narrator_yet_nineteen_sixtyseven_structural.mp3` *(`sober`)*
```text
[sober] Yet in nineteen sixty-seven, structural and gearbox cracks cut Marine lift capacity in that corps nearly in half.
```

**`T42`** -> `T42_narrator_while_engineers_modified_three.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] While engineers modified three hundred twenty-five aircraft, aging Choctaws returned to bridge the gap.
```

### `B11` (`5:55–6:35` · `61` từ ≈ `24.7 s` · `VO avail=32 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Ngạc nhiên kiềm chế trước quy mô rỗng bụng của CH-54 sau 1.5 s lặng nhìn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp trống thưa tôn lên kích thước thật của VA-17.

**`T43`** -> `T43_narrator_and_one_machine_solved.mp3` *(`curious`)*
```text
[curious] And one machine solved oversized cargo by removing the fuselage cabin altogether.
```

**`T44`** -> `T44_narrator_beside_crewman_vietnam_runway.mp3` *(`observant`)*
```text
[observant] Beside a crewman on a Vietnam runway, the C-H-fifty-four Tarhe—the Skycrane—looks like a flying steel bridge.
```

**`T45`** -> `T45_narrator_built_hoist_more_than.mp3` *(`observant`)*
```text
[observant] Built to hoist more than its own empty weight, it slung heavy artillery, bulldozers, and detachable hospital pods.
```

**`T46`** -> `T46_narrator_nearby_marine_chfiftythree_sea.mp3` *(`conversational`)*
```text
[conversational] Nearby, Marine C-H-fifty-three Sea Stallions hauled downed helicopters back out of remote valleys.
```

### `B12` (`6:35–7:25` · `82` từ ≈ `33.2 s` · `VO avail=42 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển hẳn sang giọng trầm, tôn kính nhưng tuyệt đối không sến hay giả radio; giữ 1.5–2 s lặng sau câu nói của Charles Kelly.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút nhạc xuống piano/dây mộc giản dị; tuyệt đối 0 giả nhiễu radio.

**`T47`** -> `T47_narrator_saving_lives_mattered_even.mp3` *(`quietly`)*
```text
[quietly] Saving lives mattered even more.
```

**`T48`** -> `T48_narrator_starting_nineteen_sixtytwo_army.mp3` *(`measured`)*
```text
[measured] Starting in nineteen sixty-two, Army Dust Off medical crews carried nearly nine hundred thousand patients over the next decade.
```

**`T49`** -> `T49_narrator_roughly_half_were_south.mp3` *(`measured`)*
```text
[measured] Roughly half were South Vietnamese troops and civilians.
```

**`T50`** -> `T50_narrator_july_first_nineteen_sixtyfour.mp3` *(`sober`)*
```text
[sober] On July first, nineteen sixty-four, near Vinh Long, a ground adviser ordered Major Charles Kelly to pull out under heavy fire.
```

**`T51`** -> `T51_narrator_over_the_radio_kelly.mp3` *(`solemnly`)*
```text
[solemnly] Over the radio, Kelly answered simply: When I have your wounded.
```

**`T52`** -> `T52_narrator_moments_later_gunfire_killed.mp3` *(`somber`)*
```text
[somber] Moments later, gunfire killed him in the cockpit, sealing Dust Off's reputation for the rest of the war.
```

### `B13` (`7:25–8:15` · `86` từ ≈ `34.9 s` · `VO avail=44 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp mạo hiểm kỹ thuật tiết chế ở Harry Dunn, rồi hạ chắc và thành thực ở "recorded zero saves".
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc nâng nhẹ trên ảnh VA-20 (4K) rồi hạ thẳng ở câu giới hạn 1972.

**`T53`** -> `T53_narrator_farther_north_air_force.mp3` *(`measured`)*
```text
[measured] Farther north, Air Force rescue teams faced a harder barrier: distance.
```

**`T54`** -> `T54_narrator_heavy_hhthreee_and_hhfiftythree.mp3` *(`measured`)*
```text
[measured] Heavy H-H-three-E and H-H-fifty-three crews could wait over hostile ground only until fuel ran low.
```

**`T55`** -> `T55_narrator_skeptics_warned_helicopter_could.mp3` *(`measured`)*
```text
[measured] Skeptics warned a helicopter could break apart behind a four-engine tanker's wake.
```

**`T56`** -> `T56_narrator_december_nineteen_sixtyfive_major.mp3` *(`engaging`)*
```text
[engaging] In December nineteen sixty-five, Major Harry Dunn proved it could ride that wake like a boat until the refueling probe locked.
```

**`T57`** -> `T57_narrator_refueling_helped_air_force.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Refueling helped Air Force units rescue over thirty-eight hundred people across Southeast Asia.
```

**`T58`** -> `T58_narrator_yet_over_hanoi_and.mp3` *(`sober`)*
```text
[sober] Yet over Hanoi and Haiphong's dense defenses in nineteen seventy-two, they recorded zero saves.
```

### `B14` (`8:15–8:55` · `67` từ ≈ `27.2 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Điềm tĩnh, phản tư khi hồi đáp mạch VNAF từ B03/B06.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Âm sắc phản tư rõ chữ trên VA-06/VA-15 và thẻ 6,000 trang.

**`T59`** -> `T59_narrator_receiving_aircraft_was_only.mp3` *(`sober`)*
```text
[sober] Receiving aircraft was only half the challenge for South Vietnam's Air Force.
```

**`T60`** -> `T60_narrator_american_units_withdrew_vietnamese.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] As American units withdrew, Vietnamese crews inherited massive fleets of Hueys and Chinooks.
```

**`T61`** -> `T61_narrator_yet_air_force_reviews.mp3` *(`reflective`)*
```text
[reflective] Yet Air Force reviews record that by May nineteen seventy-one, nearly six thousand pages of helicopter maintenance manuals remained untranslated.
```

**`T62`** -> `T62_narrator_once_spare_parts_tightened.mp3` *(`reflective`)*
```text
[reflective] Once spare parts tightened after nineteen seventy-three, half the Huey fleet could sit grounded at times, turning paper bottlenecks into empty skies.
```

### `B15` (`8:55–9:40` · `81` từ ≈ `32.8 s` · `VO avail=39 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Bình đẳng, minh bạch khi đối chiếu Trung đoàn 919 và giải mật CIA, đọc nhẹ phần thiếu số liệu U-01.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp khám phá điềm tĩnh qua ảnh bảo tàng T6 VA-23..25 và bản đồ.

**`T63`** -> `T63_narrator_north_vietnams_skies_saw.mp3` *(`curious`)*
```text
[curious] North Vietnam's skies saw different work.
```

**`T64`** -> `T64_narrator_formed_gia_lam_nineteen.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Formed at Gia Lam in nineteen fifty-nine, the Nine-Nineteenth Transport Regiment flew Soviet-built Mi-fours and giant Mi-six Hooks.
```

**`T65`** -> `T65_narrator_vietnamese_records_and_declassified.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Vietnamese records and declassified CIA reports confirm fourteen Mi-four crews and seven Mi-six crews in early nineteen sixty-six.
```

**`T66`** -> `T66_narrator_instead_mass_assaults_they.mp3` *(`observant`)*
```text
[observant] Instead of mass assaults, they hauled radar onto peaks, lifted damaged MiG jets from bombed airfields, and sealed flooded dikes in nineteen seventy-one.
```

**`T67`** -> `T67_narrator_complete_wartime_sortie_totals.mp3` *(`measured`)*
```text
[measured] Complete wartime sortie totals remain absent from open archives—these survivors now rest in Hanoi museums.
```

### `B16` (`9:40–10:15` · `57` từ ≈ `23.1 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Lắng sâu, gợi nhớ hình dáng mở đầu mà không lên gân giảng đạo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif Opening quay lại êm nhẹ trên VA-27/VA-28 và callback hình.

**`T68`** -> `T68_narrator_april_nineteen_seventyfive_evacuated.mp3` *(`quietly`)*
```text
[quietly] By April nineteen seventy-five, evacuated South Vietnamese helicopters were pushed off crowded American carrier decks to clear landing space.
```

**`T69`** -> `T69_narrator_single_helicopter_shape_conquered.mp3` *(`reflective`)*
```text
[reflective] No single helicopter shape conquered Vietnam.
```

**`T70`** -> `T70_narrator_from_the_bent_flying.mp3` *(`reflective`)*
```text
[reflective] From the bent Flying Banana and hollow Skycrane to the Huey and Hanoi's cargo lifters, each aircraft answered a different sky.
```

**`T71`** -> `T71_narrator_military_histories_reflect_heat.mp3` *(`thoughtfully`)*
```text
[thoughtfully] As military histories reflect, heat, engineering, and maintenance shaped every flight.
```

### `B17` (`10:15–10:40` · `VO=N/A`)
- Không có lời dẫn; tách hoàn toàn `10 s` *Selected Sources* + `15 s` *Native End Screen* trên nhạc kết êm.


---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | `417.6 s` thoại + `121.0 s` khoảng lặng/tail = `538.6 s` (`~9.0 m`, gọn trong khung `10:40 / 640 s`) | `1030` từ @ `148 words/min (effective)` trên `long/en/05_SCRIPT.md` `v1.0` & `long/04 v1.1`. |
| Giọng thử | Chưa đo | Chưa gen audio thử (`pending ElevenLabs / Owner take`). |
| Giọng đúng cấu hình | Chưa đo | Chờ tạo `71` tệp `T01..T71` ở Tầng 6/8. |
| Nghe kiểm tra | Chưa nghe (`pending 1x listening check`) | Chuyển kiểm tra thực tế ở bàn đọc `1x` / Tầng 8 trước `HG-3`. |

**Bàn giao phụ thuộc được phép:** Chuyển sang Tầng 6 (`write-storyboard`) rà `AO-01..07` theo yêu cầu `04 v1.1`, gắn nhãn `source-tag` & `T6`, tách `10 s` *Selected Sources* + `15 s` *Native End Screen* ở `B17`, và chuyển Tầng 8 đo/nghe `1x` bộ `71` tệp `T01..T71`.
