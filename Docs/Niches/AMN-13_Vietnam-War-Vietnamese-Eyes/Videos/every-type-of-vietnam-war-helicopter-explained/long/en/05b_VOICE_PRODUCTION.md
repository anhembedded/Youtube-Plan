# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Helicopters of the Vietnam War Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟢 Sẵn sàng thu âm (`v1.1` · `71/71` câu `0` sai lệch `AA-22` & sạch `strip_voice_tags.py`; chờ gen TTS & nghe kiểm `1x`)
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.1`, `964` từ (đếm khoảng trắng), đồng bộ `10:40` / `B01..B17`)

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
> Speak like an aviation-history enthusiast sharing discoveries with a friend. Let the Flying Banana, Loach and Skycrane earn a small smile through their shapes, not exaggerated jokes. Use a warm, moving rhythm in the Huey and Chinook chapters. For Kelly and the rescue crews, become simple and restrained; quote Kelly in your own narrator voice, without reenactment. Treat Vietnamese aviation history with the same curiosity as the American aircraft. End warmly with the people behind the machines. Carry the thought across sentence boundaries: the inline tags are suggestions, not a demand to reset the emotional delivery on every take.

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
| `T01` | `B01` | `Narrator` | `A flying banana, a flying crane, and the unmistakable Huey.` | `T01_narrator_most_vietnam_war_photos.mp3` | `curious` |
| `T02` | `B01` | `Narrator` | `All of them flew in the Vietnam War, alongside enormous Soviet-built helicopters in the north.` | `T02_narrator_yet_the_wars_skies.mp3` | `observant` |
| `T03` | `B01` | `Narrator` | `Once you start looking beyond the Huey, the variety of these machines is quite remarkable.` | `T03_narrator_behind_every_strange_shape.mp3` | `engaging` |
| `T04` | `B02` | `Narrator` | `Let's go back to Saigon, before the Huey became the familiar image of the war.` | `T04_narrator_before_the_huey_ever.mp3` | `storytelling` |
| `T05` | `B02` | `Narrator` | `In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam.` | `T05_narrator_december_nineteen_sixtyone_the.mp3` | `storytelling` |
| `T06` | `B02` | `Narrator` | `Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana.` | `T06_narrator_crews_quickly_nicknamed_its.mp3` | `lightly amused` |
| `T07` | `B02` | `Narrator` | `Its curved body carried a piston engine and two large rotors.` | `T07_narrator_powered_single_piston_engine.mp3` | `observant` |
| `T08` | `B02` | `Narrator` | `It was a distinctive arrival, but its time with the Army in Vietnam was short.` | `T08_narrator_yet_within_three_years.mp3` | `intrigued` |
| `T09` | `B03` | `Narrator` | `The tropical heat made life difficult for those early helicopters, which struggled to lift heavy loads.` | `T09_narrator_tropical_heat_and_humidity.mp3` | `conversational` |
| `T10` | `B03` | `Narrator` | `By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.` | `T10_narrator_june_nineteen_sixtyfour_the.mp3` | `matter-of-fact` |
| `T11` | `B03` | `Narrator` | `But here's the interesting part: another piston helicopter stayed.` | `T11_narrator_yet_piston_aircraft_did.mp3` | `curious` |
| `T12` | `B03` | `Narrator` | `The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.` | `T12_narrator_marine_corps_uhthirtyfour_choctaws.mp3` | `storytelling` |
| `T13` | `B03` | `Narrator` | `Some went to South Vietnam's Air Force, whose own helicopter story was just beginning.` | `T13_narrator_before_long_marines_began.mp3` | `observant` |
| `T14` | `B04` | `Narrator` | `The big change in the Huey was something you couldn't see from outside.` | `T14_narrator_what_transformed_helicopter_flight.mp3` | `engaging` |
| `T15` | `B04` | `Narrator` | `A gas turbine engine offered more power without the weight of a comparable piston engine.` | `T15_narrator_compared_with_bulky_piston.mp3` | `conversational` |
| `T16` | `B04` | `Narrator` | `That was the engine at the heart of the U-H-one Iroquois, or Huey.` | `T16_narrator_built_around_was_the.mp3` | `storytelling` |
| `T17` | `B04` | `Narrator` | `Different versions carried troops, served as gunships, or flew as ambulances.` | `T17_narrator_wide_sliding_doors_and.mp3` | `observant` |
| `T18` | `B05` | `Narrator` | `Put two later Hueys side by side and they look remarkably similar.` | `T18_narrator_from_the_outside_stretched.mp3` | `observant` |
| `T19` | `B05` | `Narrator` | `But Army tests in the Central Highlands in nineteen sixty-seven tell a different story.` | `T19_narrator_yet_nineteen_sixtyseven_army.mp3` | `intrigued` |
| `T20` | `B05` | `Narrator` | `In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds.` | `T20_narrator_hovering_out_ground_effect.mp3` | `measured` |
| `T21` | `B05` | `Narrator` | `The newer U-H-one-H recorded more than a thousand pounds under the same conditions.` | `T21_narrator_replacing_its_engine_created.mp3` | `measured` |
| `T22` | `B05` | `Narrator` | `Almost the same silhouette, a very different result.` | `T22_narrator_the_outer_silhouette_stayed.mp3` | `thoughtfully` |
| `T23` | `B06` | `Narrator` | `Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force.` | `T23_narrator_soon_hueys_carried_american.mp3` | `conversational` |
| `T24` | `B06` | `Narrator` | `It became a familiar sight across the allied fleets.` | `T24_narrator_active_american_army_inventories.mp3` | `observant` |
| `T25` | `B06` | `Narrator` | `But not every job called for a Huey.` | `T25_narrator_yet_one_utility_frame.mp3` | `curious` |
| `T26` | `B07` | `Narrator` | `Take a look at this little helicopter, with its almost egg-shaped body.` | `T26_narrator_for_lowaltitude_reconnaissance_crews.mp3` | `curious` |
| `T27` | `B07` | `Narrator` | `The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters.` | `T27_narrator_following_earlier_glassbubble_scouts.mp3` | `lightly amused` |
| `T28` | `B07` | `Narrator` | `It arrived in nineteen sixty-six as an aircraft built for observation rather than carrying a cabin full of troops.` | `T28_narrator_arriving_nineteen_sixtysix_its.mp3` | `conversational` |
| `T29` | `B07` | `Narrator` | `A rather different sight from those roomy Hueys.` | `T29_narrator_small_nimble_and_stripped.mp3` | `observant` |
| `T30` | `B08` | `Narrator` | `The Cobra took helicopter design in another direction entirely.` | `T30_narrator_when_commanders_needed_dedicated.mp3` | `engaging` |
| `T31` | `B08` | `Narrator` | `From the front, the A-H-one-G almost seems to disappear into its own silhouette.` | `T31_narrator_look_straight_the_ahoneg.mp3` | `curious` |
| `T32` | `B08` | `Narrator` | `Its two crew members sat one behind the other, instead of side by side.` | `T32_narrator_instead_seating_two_pilots.mp3` | `observant` |
| `T33` | `B08` | `Narrator` | `The Cobra entered combat in nineteen sixty-seven as a purpose-built attack helicopter.` | `T33_narrator_entering_combat_nineteen_sixtyseven.mp3` | `storytelling` |
| `T34` | `B08` | `Narrator` | `The Marines later developed an interest in twin-engine Sea Cobras for their own operating conditions.` | `T34_narrator_the_marines_later_tested.mp3` | `matter-of-fact` |
| `T35` | `B09` | `Narrator` | `Now imagine an aircraft carrying something much larger than its own cabin.` | `T35_narrator_once_helicopters_moved_people.mp3` | `storytelling` |
| `T36` | `B09` | `Narrator` | `That's where the C-H-forty-seven Chinook comes into the picture.` | `T36_narrator_lead_heavylift_duties_fell.mp3` | `engaging` |
| `T37` | `B09` | `Narrator` | `In wartime footage, you can see loads hanging beneath the aircraft as it crosses the landscape.` | `T37_narrator_hovering_above_red_clay.mp3` | `observant` |
| `T38` | `B09` | `Narrator` | `The helicopter had become part of an airborne supply line.` | `T38_narrator_watching_them_lift_turned.mp3` | `thoughtfully` |
| `T39` | `B10` | `Narrator` | `The Marines had a similar-looking machine with a rather different story.` | `T39_narrator_heavy_lifting_pushed_metal.mp3` | `curious` |
| `T40` | `B10` | `Narrator` | `Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh.` | `T40_narrator_the_marines_twinrotor_chfortysix.mp3` | `conversational` |
| `T41` | `B10` | `Narrator` | `But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region.` | `T41_narrator_yet_nineteen_sixtyseven_structural.mp3` | `sober` |
| `T42` | `B10` | `Narrator` | `While the newer aircraft were being modified, the old Choctaws came back to help fill the gap.` | `T42_narrator_while_engineers_modified_three.mp3` | `storytelling` |
| `T43` | `B11` | `Narrator` | `And then there's this one, which looks as though someone forgot to put the cabin on.` | `T43_narrator_and_one_machine_solved.mp3` | `lightly amused` |
| `T44` | `B11` | `Narrator` | `That's the C-H-fifty-four Tarhe, or Skycrane, towering over the crewman in this photograph.` | `T44_narrator_beside_crewman_vietnam_runway.mp3` | `observant` |
| `T45` | `B11` | `Narrator` | `It carried everything from heavy equipment to detachable hospital pods.` | `T45_narrator_built_hoist_more_than.mp3` | `engaging` |
| `T46` | `B11` | `Narrator` | `The Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.` | `T46_narrator_nearby_marine_chfiftythree_sea.mp3` | `conversational` |
| `T47` | `B12` | `Narrator` | `Not everything lifted into the air was equipment.` | `T47_narrator_saving_lives_mattered_even.mp3` | `quietly` |
| `T48` | `B12` | `Narrator` | `From nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade.` | `T48_narrator_starting_nineteen_sixtytwo_army.mp3` | `warmly` |
| `T49` | `B12` | `Narrator` | `Roughly half were Vietnamese troops and civilians.` | `T49_narrator_roughly_half_were_south.mp3` | `measured` |
| `T50` | `B12` | `Narrator` | `On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire.` | `T50_narrator_july_first_nineteen_sixtyfour.mp3` | `sober` |
| `T51` | `B12` | `Narrator` | `Kelly's reply over the radio was simply: When I have your wounded.` | `T51_narrator_over_the_radio_kelly.mp3` | `quietly` |
| `T52` | `B12` | `Narrator` | `He was killed soon afterward while carrying out that rescue mission.` | `T52_narrator_moments_later_gunfire_killed.mp3` | `somber` |
| `T53` | `B13` | `Narrator` | `Other rescue crews faced a different problem: how to reach people far from their bases.` | `T53_narrator_farther_north_air_force.mp3` | `thoughtfully` |
| `T54` | `B13` | `Narrator` | `The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had to contend with limited fuel.` | `T54_narrator_heavy_hhthreee_and_hhfiftythree.mp3` | `conversational` |
| `T55` | `B13` | `Narrator` | `An idea emerged that sounded extraordinary at the time: refuel a helicopter in the air.` | `T55_narrator_skeptics_warned_helicopter_could.mp3` | `intrigued` |
| `T56` | `B13` | `Narrator` | `In December nineteen sixty-five, Major Harry Dunn took part in a test that helped turn that idea into reality.` | `T56_narrator_december_nineteen_sixtyfive_major.mp3` | `storytelling` |
| `T57` | `B13` | `Narrator` | `This later photograph shows just how unusual the resulting aircraft looked alongside a tanker.` | `T57_narrator_refueling_helped_air_force.mp3` | `observant` |
| `T58` | `B13` | `Narrator` | `Even with that achievement, some rescue missions remained beyond their reach.` | `T58_narrator_yet_over_hanoi_and.mp3` | `sober` |
| `T59` | `B14` | `Narrator` | `Remember those helicopters handed over to South Vietnam's Air Force?` | `T59_narrator_receiving_aircraft_was_only.mp3` | `reflective` |
| `T60` | `B14` | `Narrator` | `As American forces withdrew, Vietnamese crews inherited large fleets of Hueys and Chinooks.` | `T60_narrator_american_units_withdrew_vietnamese.mp3` | `storytelling` |
| `T61` | `B14` | `Narrator` | `By May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation.` | `T61_narrator_yet_air_force_reviews.mp3` | `intrigued` |
| `T62` | `B14` | `Narrator` | `Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet.` | `T62_narrator_once_spare_parts_tightened.mp3` | `measured` |
| `T63` | `B15` | `Narrator` | `And what about the helicopters on the other side of Vietnam?` | `T63_narrator_north_vietnams_skies_saw.mp3` | `curious` |
| `T64` | `B15` | `Narrator` | `North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.` | `T64_narrator_formed_gia_lam_nineteen.mp3` | `storytelling` |
| `T65` | `B15` | `Narrator` | `The giant Mi-six in this museum photograph is a useful reminder of a part of the war rarely seen in familiar footage.` | `T65_narrator_vietnamese_records_and_declassified.mp3` | `observant` |
| `T66` | `B15` | `Narrator` | `Vietnamese accounts describe their work carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.` | `T66_narrator_instead_mass_assaults_they.mp3` | `engaging` |
| `T67` | `B15` | `Narrator` | `The sources available for this episode do not establish a complete wartime flight total.` | `T67_narrator_complete_wartime_sortie_totals.mp3` | `measured` |
| `T68` | `B16` | `Narrator` | `In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others.` | `T68_narrator_april_nineteen_seventyfive_evacuated.mp3` | `quietly` |
| `T69` | `B16` | `Narrator` | `It's a very different image from those early photographs of Flying Bananas.` | `T69_narrator_single_helicopter_shape_conquered.mp3` | `reflective` |
| `T70` | `B16` | `Narrator` | `The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war.` | `T70_narrator_from_the_bent_flying.mp3` | `thoughtfully` |
| `T71` | `B16` | `Narrator` | `Different machines, different jobs, and people trying to keep them flying.` | `T71_narrator_military_histories_reflect_heat.mp3` | `warmly` |

---

**Hướng dẫn dùng revision:** Giữ các filename/T-ID gốc để không phá tham chiếu pipeline. Tên slug cũ chỉ là ID ổn định; không dùng lại audio v1.0 cho câu đã sửa. Copy trực tiếp từng khung text ở §4, gồm tag trong ngoặc vuông; tag không phải lời đọc. Các take liền nhau phải được nghe nối ở 1x để tránh nhịp đọc rời rạc.

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T71` · `AA-22`)

### `B01` (`0:00–0:30` · `40` từ ≈ `16.2 s` · `VO avail=23 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Vào thẳng ba hình dáng như đang chia sẻ phát hiện thú vị; nhấn nhẹ Flying Banana và flying crane, không lên giọng trailer.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu hàng không trên VF-01, tắt âm gốc.

**`T01`** -> `T01_narrator_most_vietnam_war_photos.mp3` *(`curious`)*
```text
[curious] A flying banana, a flying crane, and the unmistakable Huey.
```

**`T02`** -> `T02_narrator_yet_the_wars_skies.mp3` *(`observant`)*
```text
[observant] All of them flew in the Vietnam War, alongside enormous Soviet-built helicopters in the north.
```

**`T03`** -> `T03_narrator_behind_every_strange_shape.mp3` *(`engaging`)*
```text
[engaging] Once you start looking beyond the Huey, the variety of these machines is quite remarkable.
```

### `B02` (`0:30–1:10` · `70` từ ≈ `28.4 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp kể ấm và gọn; thoáng nét hóm nhẹ trên "the Flying Banana".
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc khám phá đầu 1960 nhẹ nhàng; chừa nhịp nhìn toàn cảnh VA-01.

**`T04`** -> `T04_narrator_before_the_huey_ever.mp3` *(`storytelling`)*
```text
[storytelling] Let's go back to Saigon, before the Huey became the familiar image of the war.
```

**`T05`** -> `T05_narrator_december_nineteen_sixtyone_the.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam.
```

**`T06`** -> `T06_narrator_crews_quickly_nicknamed_its.mp3` *(`lightly amused`)*
```text
[lightly amused] Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana.
```

**`T07`** -> `T07_narrator_powered_single_piston_engine.mp3` *(`observant`)*
```text
[observant] Its curved body carried a piston engine and two large rotors.
```

**`T08`** -> `T08_narrator_yet_within_three_years.mp3` *(`intrigued`)*
```text
[intrigued] It was a distinctive arrival, but its time with the Army in Vietnam was short.
```

### `B03` (`1:10–1:50` · `72` từ ≈ `29.2 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Rành mạch, không kịch tính hóa; chuyển tông hơi tò mò ở câu cuối gieo mạch VNAF.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút percussion bớt dày khi nói về giới hạn nhiệt ẩm; chuyển map nhẹ.

**`T09`** -> `T09_narrator_tropical_heat_and_humidity.mp3` *(`conversational`)*
```text
[conversational] The tropical heat made life difficult for those early helicopters, which struggled to lift heavy loads.
```

**`T10`** -> `T10_narrator_june_nineteen_sixtyfour_the.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.
```

**`T11`** -> `T11_narrator_yet_piston_aircraft_did.mp3` *(`curious`)*
```text
[curious] But here's the interesting part: another piston helicopter stayed.
```

**`T12`** -> `T12_narrator_marine_corps_uhthirtyfour_choctaws.mp3` *(`storytelling`)*
```text
[storytelling] The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years.
```

**`T13`** -> `T13_narrator_before_long_marines_began.mp3` *(`observant`)*
```text
[observant] Some went to South Vietnam's Air Force, whose own helicopter story was just beginning.
```

### `B04` (`1:50–2:25` · `52` từ ≈ `21.1 s` · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở sáng rõ ở từ "gas turbine engine"; giữ nhịp trò chuyện tự nhiên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Bật tầng nhạc sáng hơn trên chuỗi VF-01/VF-02.

**`T14`** -> `T14_narrator_what_transformed_helicopter_flight.mp3` *(`engaging`)*
```text
[engaging] The big change in the Huey was something you couldn't see from outside.
```

**`T15`** -> `T15_narrator_compared_with_bulky_piston.mp3` *(`conversational`)*
```text
[conversational] A gas turbine engine offered more power without the weight of a comparable piston engine.
```

**`T16`** -> `T16_narrator_built_around_was_the.mp3` *(`storytelling`)*
```text
[storytelling] That was the engine at the heart of the U-H-one Iroquois, or Huey.
```

**`T17`** -> `T17_narrator_wide_sliding_doors_and.mp3` *(`observant`)*
```text
[observant] Different versions carried troops, served as gunships, or flew as ambulances.
```

### `B05` (`2:25–3:05` · `66` từ ≈ `26.8 s` · `VO avail=34 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ vẻ ngạc nhiên điềm tĩnh như mở một hồ sơ thử nghiệm thật.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chậm lại nửa nhịp ở 184 lb rồi mở nhẹ ở 1,063 lb.

**`T18`** -> `T18_narrator_from_the_outside_stretched.mp3` *(`observant`)*
```text
[observant] Put two later Hueys side by side and they look remarkably similar.
```

**`T19`** -> `T19_narrator_yet_nineteen_sixtyseven_army.mp3` *(`intrigued`)*
```text
[intrigued] But Army tests in the Central Highlands in nineteen sixty-seven tell a different story.
```

**`T20`** -> `T20_narrator_hovering_out_ground_effect.mp3` *(`measured`)*
```text
[measured] In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds.
```

**`T21`** -> `T21_narrator_replacing_its_engine_created.mp3` *(`measured`)*
```text
[measured] The newer U-H-one-H recorded more than a thousand pounds under the same conditions.
```

**`T22`** -> `T22_narrator_the_outer_silhouette_stayed.mp3` *(`thoughtfully`)*
```text
[thoughtfully] Almost the same silhouette, a very different result.
```

### `B06` (`3:05–3:30` · `34` từ ≈ `13.8 s` · `VO avail=21 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đều nhịp, rõ tên các lực lượng; chốt ngắn chuyển sang chuyên môn hóa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc mở rộng không gian địa lý qua VF-09/VF-08/VA-06.

**`T23`** -> `T23_narrator_soon_hueys_carried_american.mp3` *(`conversational`)*
```text
[conversational] Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force.
```

**`T24`** -> `T24_narrator_active_american_army_inventories.mp3` *(`observant`)*
```text
[observant] It became a familiar sight across the allied fleets.
```

**`T25`** -> `T25_narrator_yet_one_utility_frame.mp3` *(`curious`)*
```text
[curious] But not every job called for a Huey.
```

### `B07` (`3:30–4:05` · `53` từ ≈ `21.5 s` · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhẹ, linh hoạt, quan sát trực giác hình dáng giọt nước của Loach.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc gọn thanh, chừa không gian cho ảnh VA-09/VA-10.

**`T26`** -> `T26_narrator_for_lowaltitude_reconnaissance_crews.mp3` *(`curious`)*
```text
[curious] Take a look at this little helicopter, with its almost egg-shaped body.
```

**`T27`** -> `T27_narrator_following_earlier_glassbubble_scouts.mp3` *(`lightly amused`)*
```text
[lightly amused] The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters.
```

**`T28`** -> `T28_narrator_arriving_nineteen_sixtysix_its.mp3` *(`conversational`)*
```text
[conversational] It arrived in nineteen sixty-six as an aircraft built for observation rather than carrying a cabin full of troops.
```

**`T29`** -> `T29_narrator_small_nimble_and_stripped.mp3` *(`observant`)*
```text
[observant] A rather different sight from those roomy Hueys.
```

### `B08` (`4:05–4:50` · `63` từ ≈ `25.5 s` · `VO avail=38 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mời quan sát dáng hẹp trên VA-12; nói tự nhiên về hai ghế nối tiếp, không đọc thước đo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng ngắn 1 s quan sát khung chia đôi VA-12 vs VA-05.

**`T30`** -> `T30_narrator_when_commanders_needed_dedicated.mp3` *(`engaging`)*
```text
[engaging] The Cobra took helicopter design in another direction entirely.
```

**`T31`** -> `T31_narrator_look_straight_the_ahoneg.mp3` *(`curious`)*
```text
[curious] From the front, the A-H-one-G almost seems to disappear into its own silhouette.
```

**`T32`** -> `T32_narrator_instead_seating_two_pilots.mp3` *(`observant`)*
```text
[observant] Its two crew members sat one behind the other, instead of side by side.
```

**`T33`** -> `T33_narrator_entering_combat_nineteen_sixtyseven.mp3` *(`storytelling`)*
```text
[storytelling] The Cobra entered combat in nineteen sixty-seven as a purpose-built attack helicopter.
```

**`T34`** -> `T34_narrator_the_marines_later_tested.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] The Marines later developed an interest in twin-engine Sea Cobras for their own operating conditions.
```

### `B09` (`4:50–5:25` · `47` từ ≈ `19.1 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng trầm vừa, rộng thoáng; để chuyển động Chinook dẫn trước 1–2 s.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Tăng tầng trầm cơ khí trên VF-04/VF-10, giữ chất phiêu lưu.

**`T35`** -> `T35_narrator_once_helicopters_moved_people.mp3` *(`storytelling`)*
```text
[storytelling] Now imagine an aircraft carrying something much larger than its own cabin.
```

**`T36`** -> `T36_narrator_lead_heavylift_duties_fell.mp3` *(`engaging`)*
```text
[engaging] That's where the C-H-forty-seven Chinook comes into the picture.
```

**`T37`** -> `T37_narrator_hovering_above_red_clay.mp3` *(`observant`)*
```text
[observant] In wartime footage, you can see loads hanging beneath the aircraft as it crosses the landscape.
```

**`T38`** -> `T38_narrator_watching_them_lift_turned.mp3` *(`thoughtfully`)*
```text
[thoughtfully] The helicopter had become part of an airborne supply line.
```

### `B10` (`5:25–5:55` · `55` từ ≈ `22.3 s` · `VO avail=26 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tò mò rồi nghiêm túc khi kể sự cố năm 1967; callback chiếc Choctaw với sắc thái khám phá, không bi kịch hóa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ tầng trầm về nhạc thực tế rõ chữ trên VA-16.

**`T39`** -> `T39_narrator_heavy_lifting_pushed_metal.mp3` *(`curious`)*
```text
[curious] The Marines had a similar-looking machine with a rather different story.
```

**`T40`** -> `T40_narrator_the_marines_twinrotor_chfortysix.mp3` *(`conversational`)*
```text
[conversational] Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh.
```

**`T41`** -> `T41_narrator_yet_nineteen_sixtyseven_structural.mp3` *(`sober`)*
```text
[sober] But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region.
```

**`T42`** -> `T42_narrator_while_engineers_modified_three.mp3` *(`storytelling`)*
```text
[storytelling] While the newer aircraft were being modified, the old Choctaws came back to help fill the gap.
```

### `B11` (`5:55–6:35` · `49` từ ≈ `19.9 s` · `VO avail=32 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Ngạc nhiên kiềm chế trước quy mô rỗng bụng của CH-54 sau 1.5 s lặng nhìn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp trống thưa tôn lên kích thước thật của VA-17.

**`T43`** -> `T43_narrator_and_one_machine_solved.mp3` *(`lightly amused`)*
```text
[lightly amused] And then there's this one, which looks as though someone forgot to put the cabin on.
```

**`T44`** -> `T44_narrator_beside_crewman_vietnam_runway.mp3` *(`observant`)*
```text
[observant] That's the C-H-fifty-four Tarhe, or Skycrane, towering over the crewman in this photograph.
```

**`T45`** -> `T45_narrator_built_hoist_more_than.mp3` *(`engaging`)*
```text
[engaging] It carried everything from heavy equipment to detachable hospital pods.
```

**`T46`** -> `T46_narrator_nearby_marine_chfiftythree_sea.mp3` *(`conversational`)*
```text
[conversational] The Marines' C-H-fifty-three Sea Stallion could even recover other helicopters.
```

### `B12` (`6:35–7:25` · `79` từ ≈ `32.0 s` · `VO avail=42 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển hẳn sang giọng trầm, tôn kính nhưng tuyệt đối không sến hay giả radio; giữ 1.5–2 s lặng sau câu nói của Charles Kelly.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút nhạc xuống piano/dây mộc giản dị; tuyệt đối 0 giả nhiễu radio.

**`T47`** -> `T47_narrator_saving_lives_mattered_even.mp3` *(`quietly`)*
```text
[quietly] Not everything lifted into the air was equipment.
```

**`T48`** -> `T48_narrator_starting_nineteen_sixtytwo_army.mp3` *(`warmly`)*
```text
[warmly] From nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade.
```

**`T49`** -> `T49_narrator_roughly_half_were_south.mp3` *(`measured`)*
```text
[measured] Roughly half were Vietnamese troops and civilians.
```

**`T50`** -> `T50_narrator_july_first_nineteen_sixtyfour.mp3` *(`sober`)*
```text
[sober] On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire.
```

**`T51`** -> `T51_narrator_over_the_radio_kelly.mp3` *(`quietly`)*
```text
[quietly] Kelly's reply over the radio was simply: When I have your wounded.
```

**`T52`** -> `T52_narrator_moments_later_gunfire_killed.mp3` *(`somber`)*
```text
[somber] He was killed soon afterward while carrying out that rescue mission.
```

### `B13` (`7:25–8:15` · `88` từ ≈ `35.7 s` · `VO avail=44 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tò mò trước ý tưởng cứu hộ xa, ấm áp khi kể Harry Dunn; hạ giọng ở giới hạn cứu hộ, không giật gân.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc mở nhẹ trên ảnh VA-20 rồi hạ tự nhiên ở câu giới hạn cứu hộ.

**`T53`** -> `T53_narrator_farther_north_air_force.mp3` *(`thoughtfully`)*
```text
[thoughtfully] Other rescue crews faced a different problem: how to reach people far from their bases.
```

**`T54`** -> `T54_narrator_heavy_hhthreee_and_hhfiftythree.mp3` *(`conversational`)*
```text
[conversational] The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had to contend with limited fuel.
```

**`T55`** -> `T55_narrator_skeptics_warned_helicopter_could.mp3` *(`intrigued`)*
```text
[intrigued] An idea emerged that sounded extraordinary at the time: refuel a helicopter in the air.
```

**`T56`** -> `T56_narrator_december_nineteen_sixtyfive_major.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-five, Major Harry Dunn took part in a test that helped turn that idea into reality.
```

**`T57`** -> `T57_narrator_refueling_helped_air_force.mp3` *(`observant`)*
```text
[observant] This later photograph shows just how unusual the resulting aircraft looked alongside a tanker.
```

**`T58`** -> `T58_narrator_yet_over_hanoi_and.mp3` *(`sober`)*
```text
[sober] Even with that achievement, some rescue missions remained beyond their reach.
```

### `B14` (`8:15–8:55` · `55` từ ≈ `22.3 s` · `VO avail=35 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Điềm tĩnh, phản tư khi hồi đáp mạch VNAF từ B03/B06.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Âm sắc phản tư rõ chữ trên VA-06/VA-15 và thẻ 6,000 trang.

**`T59`** -> `T59_narrator_receiving_aircraft_was_only.mp3` *(`reflective`)*
```text
[reflective] Remember those helicopters handed over to South Vietnam's Air Force?
```

**`T60`** -> `T60_narrator_american_units_withdrew_vietnamese.mp3` *(`storytelling`)*
```text
[storytelling] As American forces withdrew, Vietnamese crews inherited large fleets of Hueys and Chinooks.
```

**`T61`** -> `T61_narrator_yet_air_force_reviews.mp3` *(`intrigued`)*
```text
[intrigued] By May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation.
```

**`T62`** -> `T62_narrator_once_spare_parts_tightened.mp3` *(`measured`)*
```text
[measured] Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet.
```

### `B15` (`8:55–9:40` · `79` từ ≈ `32.0 s` · `VO avail=39 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tò mò thật sự trước nhánh trực thăng ít quen thuộc; nói giới hạn nguồn U-01 nhẹ nhàng, không đọc báo cáo tình báo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp khám phá điềm tĩnh qua ảnh bảo tàng T6 VA-23..25 và bản đồ.

**`T63`** -> `T63_narrator_north_vietnams_skies_saw.mp3` *(`curious`)*
```text
[curious] And what about the helicopters on the other side of Vietnam?
```

**`T64`** -> `T64_narrator_formed_gia_lam_nineteen.mp3` *(`storytelling`)*
```text
[storytelling] North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters.
```

**`T65`** -> `T65_narrator_vietnamese_records_and_declassified.mp3` *(`observant`)*
```text
[observant] The giant Mi-six in this museum photograph is a useful reminder of a part of the war rarely seen in familiar footage.
```

**`T66`** -> `T66_narrator_instead_mass_assaults_they.mp3` *(`engaging`)*
```text
[engaging] Vietnamese accounts describe their work carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one.
```

**`T67`** -> `T67_narrator_complete_wartime_sortie_totals.mp3` *(`measured`)*
```text
[measured] The sources available for this episode do not establish a complete wartime flight total.
```

### `B16` (`9:40–10:15` · `62` từ ≈ `25.1 s` · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Ấm áp, gợi nhớ hình dáng mở đầu; câu cuối nói về con người như lời chia sẻ, không lên gân giảng đạo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif Opening quay lại êm nhẹ trên VA-27/VA-28 và callback hình.

**`T68`** -> `T68_narrator_april_nineteen_seventyfive_evacuated.mp3` *(`quietly`)*
```text
[quietly] In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others.
```

**`T69`** -> `T69_narrator_single_helicopter_shape_conquered.mp3` *(`reflective`)*
```text
[reflective] It's a very different image from those early photographs of Flying Bananas.
```

**`T70`** -> `T70_narrator_from_the_bent_flying.mp3` *(`thoughtfully`)*
```text
[thoughtfully] The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war.
```

**`T71`** -> `T71_narrator_military_histories_reflect_heat.mp3` *(`warmly`)*
```text
[warmly] Different machines, different jobs, and people trying to keep them flying.
```

### `B17` (`10:15–10:40` · `VO=N/A`)
- Không có lời dẫn; tách hoàn toàn `10 s` *Selected Sources* + `15 s` *Native End Screen* trên nhạc kết êm.


---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | `390.8 s` thoại + `121.0 s` khoảng lặng/tail tham chiếu = `511.8 s` | `964` từ @ 148 WPM; giữ cửa sổ Architecture 10:40 để revalidation, không ép lấp thời gian dư. |
| Giọng thử | Chưa đo | Chưa gen audio thử. |
| Giọng đúng cấu hình | Chưa đo | Tạo lại take đã sửa trong 71 tệp T01..T71. |
| Nghe kiểm tra | Chưa nghe | Bàn đọc 1x với nhạc và footage; kiểm phát âm, nối câu, sắc thái, không retime ép thời lượng. |

**Bàn giao:** Giữ cấu hình ElevenLabs ở §1 từ Owner; kiểm thực tế model/tag trên ElevenLabs khi gen thử. Đã kiểm chứng xong `verify_aa22.py` (`71/71` `0` sai lệch), `strip_voice_tags.py` (`exit 0`, 100% allowlist hợp lệ) và `check_narration.py` trên `long/en/05_SCRIPT.md` (`v1.1` **`🟢 Pass (QG-5)`**). Chuyển Tầng 6 dựng storyboard & Tầng 8 đo/nghe `1x` thật cho `71` tệp `T01..T71`. `B17` không lời.
