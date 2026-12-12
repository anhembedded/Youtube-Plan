# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟢 Sẵn sàng tiền kỳ (`QG-5 PASS` sau đối chiếu `AA-22`/`AA-23` · **`1,371` từ đọc mở gạch nối (`1,207` từ ghép) @ `148 WPM` = `555.8 s` VO + `29.0 s` khoảng lặng = `12:15` cửa sổ** · *Chờ Owner cấp phép/chạy TTS tại Tầng 8*)
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, `Pass C`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Quyết định chọn nhà cung cấp/thu âm thuộc về Owner):
- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp chuẩn `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** — hoặc giọng người thật do Owner chọn trước Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất:
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` *(mẫu tốc độ hiệu dụng đo ở tập trước của `AMN-13`: `~144–148 WPM`)* | Trầm, điềm tĩnh, thông minh nhưng không khô; hợp persona *Observation-led Discovery & Illustrated Curiosity* của Trụ cột `01`. |
| **Engine / Model & Ngôn ngữ** | `ElevenLabs` · English (`en`) *(chưa dùng audio tags `[ ]` cho tới khi kiểm thử model thực tế ở Tầng 8)* | Giữ text sạch hoàn toàn và dùng dấu câu (`,`, `.`, `—`) + chia file theo từng câu (`D-212`) để điều khiển nhịp thở chuẩn xác. |
| **Tốc độ đọc tham chiếu (Speed / WPM)** | `0.95 – 1.0` (`148 WPM` `basis=effective`, vùng chuẩn `130–155 WPM`) | Giữ độ rõ thuật ngữ kỹ thuật lịch sử cho khán giả quốc tế (`ESL-friendly`), tự nhiên hơn ở đoạn đối sánh và lắng sâu ở `B09`, `B21`. |
| **Sắc thái biểu cảm** | Tò mò sáng rõ, trò chuyện có tiết chế (`B01–08, B10–20, B22`); trầm nghiêm túc tại `B09` (mìn) & `B21` (thống kê `12/1972`). | Giữ đúng tinh thần *Illustrated Field Guide*: tuyệt đối không lên gân trailer, không đọc danh mục, không hóm hỉnh trên thương vong. |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz`, chuẩn đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

*Phụ đề `.srt` và đồ họa trên khung hình giữ tên chuẩn lịch sử (kèm dấu tiếng Việt ở nhãn nhân danh nếu có). Văn bản `TTS` dưới đây đã chuẩn hóa số/năm/ký hiệu thành chữ đọc trực tiếp để tránh model đọc sai số thập phân hay năm; không nhúng tag điều khiển chưa xác minh.*

| Thuật ngữ / Tên gốc trong `05` | Chữ viết trong `TTS` (`05b`) | Hướng dẫn đọc / `/IPA/` tham khảo | Cơ sở & Mục cần nghe kiểm tại Tầng 8 |
| :--- | :--- | :--- | :--- |
| `M14` / `M16A1` / `AR-15` | `M-fourteen`, `M-sixteen-A-one`, `A-R-fifteen` | `/ɛm fɔːrˈtiːn/`, `/ɛm sɪksˈtiːn eɪ wʌn/`, `/eɪ ɑːr fɪfˈtiːn/` | Đọc từng chữ cái `A-R` rõ ràng, không dính chữ; nghe lại ở `B02–B03`. |
| `7.62mm` / `5.56mm` / `7.62x39mm` | `seven-point-six-two millimeter`, `five-point-five-six millimeter`, `seven-point-six-two by thirty-nine millimeter` | Nói liền mạch chữ số thập phân | Tránh đọc tắt `mm`; nghe lại ở `B02–B07`. |
| `AK-47` / `SKS` / `RPD` | `A-K-forty-seven`, `S-K-S`, `R-P-D` | `/eɪ keɪ/`, `/ɛs keɪ ɛs/`, `/ɑːr piː diː/` | Đọc tách từng chữ cái, không đọc thành từ ghép. |
| `PPSh-41` / `K-50M` / `Z1` / `MAT-49` | `P-P-Sh-forty-one`, `K-Fifty-M`, `Z-One`, `M-A-T-forty-nine` | `pee-pee-esh FORTY-one`, `kay FIFTY em`, `zee WUN`, `em ay tee FORTY-nine` | Trọng âm rơi vào chữ số cuối; tránh để `PPSh` bị đọc nuốt âm `Sh` ở `B11`. |
| `M18A1 Claymore` / `M79` / `M72 LAW` | `M-eighteen-A-one`, `Claymore`, `M-seventy-nine`, `M-seventy-two Law` | `/ˈkleɪmɔːr/`, `/lɔː/` | `LAW` đọc như từ `"Law"` thường trong tiếng Anh Mỹ (`B15`). |
| `M48A3` / `M113` / `PT-76` / `T-54` | `M-forty-eight-A-three`, `M-one-thirteen`, `P-T-seventy-six`, `T-fifty-four` | Đọc tách mã chữ cái + số hàng chục | `M113` đọc *"M one-thirteen"* gọn tai (`B13`). |
| `B40` / `B41` / `RPG-7` | `B-forty`, `B-forty-one`, `R-P-G-seven` | `/biː ˈfɔːrti/`, `/ɑːr piː dʒiː ˈsɛvən/` | Giữ rõ khoảng ngắt giữa chữ và số (`B14`). |
| `Le Van Ninh` | `Le Van Ninh` | `lay vahn ning` (`/leɪ væn nɪŋ/`) | Chiến sĩ `B41` Quảng Trị `1972`; kiểm lại phát âm tiếng Việt ở `B14`. |
| `Saigon` / `Hanoi` | `Saigon`, `Hanoi` | `sigh-GON` (`/saɪˈɡɒn/`), `ha-NOY` (`/hæˈnɔɪ/`) | Địa danh quen thuộc với giọng EN chuẩn (`B14, B17–21`). |
| `M102` / `M107` / `M-46` | `M-one-oh-two`, `M-one-oh-seven`, `M-forty-six` | `em wun oh TOO`, `em wun oh SEV-en` | Đọc `"oh"` thay `"zero"` theo thói quen đọc mã quân sự tự nhiên (`B16–18`). |
| `Duxford` / `S-75` / `SAM-2` / `Linebacker II` | `Duxford`, `S-seventy-five`, `SAM-two`, `Linebacker Two` | `/ˈdʌksfərd/`, `/sæm tuː/` | `SAM` đọc thành tiếng `"sam"` (`/sæm/`, không đánh vần `S-A-M`) vì có cặp `"S-seventy-five... or SAM-two"` (`B20`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp `video-retime` (`D-212`)

- **Kiểm soát văn bản TTS sạch (`[RULE-05-AI-DELIVERY]`):**
  - Không chèn `[pause]`, `<break>`, hay audio tags `[ ]` vào các khối chữ; điều chỉnh nhịp bằng dấu câu tự nhiên và tách thành **89 tệp âm thanh rời theo từng câu (`T01..T89`, D-212)** để khâu dựng đặt chính xác `start` trên track `voice` của `timeline.json`.
- **Bảng ghi chú `video-retime` (đặt ngoài phần chữ TTS):**

| Khoảng lặng / Hold | Vị trí (`Beat` & Thời điểm) | Thời lượng | Mục đích & Nền âm thanh đi kèm |
| :--- | :--- | :---: | :--- |
| **Hold 1** | Đầu **`B01`** (`0:00.0 – 0:03.0`) | **`3.0 s`** | Mắt người xem tự bắt tương phản `4` hiện vật đa thời kỳ trong editorial montage (`VO` bắt đầu ở `0:03.0`). |
| **Hold 2** | Đầu **`B10`** (`4:35.0 – 4:37.0`) | **`2.0 s`** | Im lặng đối sánh hình dáng `PPSh-41` vs `K-50M` trước khi mở micro-story xưởng `Z1`. |
| **Hold 3** | Đầu **`B17`** (`8:30.0 – 8:32.0`) | **`2.0 s`** | Dừng nhìn ảnh tư liệu `175mm M107` tại Biên Hòa (`1969`) trên nền ambience nhẹ. |
| **Hold 4** | Đầu **`B21`** (`10:55.0 – 10:57.0`) | **`2.0 s`** | Cho mắt người xem đọc bảng đối chiếu `3` nguồn số liệu `12/1972` trước khi narrator giải thích. |
| **End-Card Window** | **`B23`** (`11:55.0 – 12:15.0`) | **`20.0 s`** | `VO=N/A`: `10 s` `Selected Sources` + `10 s` kênh End Screen bên trái, chừa vùng phải sạch cho nút Subscribe. |

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — `T01..T89`)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | Side by side, these objects barely look like they belong to the same war. | `T01_narrator_opening_contrast.mp3` |
| `T02` | `B01` | Narrator | Some started in the nineteen forties. | `T02_narrator_nineteen_forties.mp3` |
| `T03` | `B01` | Narrator | Others were built for nuclear deterrence. | `T03_narrator_nuclear_deterrence.mp3` |
| `T04` | `B01` | Narrator | Together, they tell the story of how the Vietnam War changed. | `T04_narrator_how_war_changed.mp3` |
| `T05` | `B02` | Narrator | Start in the early nineteen sixties, with two American rifles sharing one display case. | `T05_narrator_two_rifles_case.mp3` |
| `T06` | `B02` | Narrator | The M-fourteen—heavy walnut stock, seven-point-six-two millimeter rounds—still looked rooted in World War Two. | `T06_narrator_m14_walnut.mp3` |
| `T07` | `B02` | Narrator | Right beside it sits a shorter black-and-alloy rifle. | `T07_narrator_shorter_alloy_rifle.mp3` |
| `T08` | `B02` | Narrator | In nineteen sixty-two, Pentagon researchers tested the early A-R-fifteen in Vietnam. | `T08_narrator_arpa_ar15_1962.mp3` |
| `T09` | `B02` | Narrator | Congressional records note they partly wanted a lighter rifle for South Vietnamese soldiers. | `T09_narrator_lighter_arvn_need.mp3` |
| `T10` | `B02` | Narrator | In that report, their average build stood at five feet and ninety pounds. | `T10_narrator_five_feet_ninety.mp3` |
| `T11` | `B03` | Narrator | On paper, its smaller five-point-five-six millimeter round weighed roughly half as much, letting patrols carry more ammunition. | `T11_narrator_556_half_weight.mp3` |
| `T12` | `B03` | Narrator | Yet training manuals don't decide what happens in mud. | `T12_narrator_manuals_vs_mud.mp3` |
| `T13` | `B03` | Narrator | In October nineteen sixty-seven, a Congressional inquiry investigated widespread rifle jams. | `T13_narrator_house_inquiry_1967.mp3` |
| `T14` | `B03` | Narrator | Inspectors blamed a nineteen sixty-three ball-powder switch and missing cleaning kits. | `T14_narrator_ball_powder_kits.mp3` |
| `T15` | `B03` | Narrator | Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. | `T15_narrator_21_of_30_jams.mp3` |
| `T16` | `B03` | Narrator | Chrome-lined chambers fixed most failures on the M-sixteen-A-one, while tuned M-fourteens stayed on as sniper rifles. | `T16_narrator_m16a1_chrome_m14.mp3` |
| `T17` | `B04` | Narrator | Across the lines, popular memory pictures every Vietnamese fighter carrying an A-K-forty-seven. | `T17_narrator_ak47_popular_memory.mp3` |
| `T18` | `B04` | Narrator | Archival photos from the sixties tell a wider story. | `T18_narrator_archival_wider_story.mp3` |
| `T19` | `B04` | Narrator | Right beside the Kalashnikov came a semi-automatic carbine holding ten rounds internally, with a folding bayonet beneath its barrel. | `T19_narrator_carbine_ten_rounds.mp3` |
| `T20` | `B04` | Narrator | Known as the S-K-S, or Type Fifty-six carbine, it armed local guerrillas and regular battalions alike. | `T20_narrator_sks_type56_carbine.mp3` |
| `T21` | `B05` | Narrator | Set it beside the curved-magazine A-K-forty-seven—Soviet models and Chinese copies—and one supply rule stands out. | `T21_narrator_ak47_supply_rule.mp3` |
| `T22` | `B05` | Narrator | Intelligence guides list the standard A-K at four-point-three kilograms with thirty rounds. | `T22_narrator_ak_weight_30rnds.mp3` |
| `T23` | `B05` | Narrator | Open files don't record year-by-year ratios between those two rifles. | `T23_narrator_no_yearly_ratios.mp3` |
| `T24` | `B05` | Narrator | What they prove is logistics: both fired the exact same seven-point-six-two by thirty-nine millimeter round. | `T24_narrator_shared_762x39.mp3` |
| `T25` | `B06` | Narrator | Between a hand grenade and a mortar sat an awkward distance. | `T25_narrator_grenade_mortar_gap.mp3` |
| `T26` | `B06` | Narrator | America's answer looked, honestly, like an oversized single-barrel hunting shotgun. | `T26_narrator_shotgun_comparison.mp3` |
| `T27` | `B06` | Narrator | Designed from nineteen fifty-two, the forty-millimeter M-seventy-nine hinged open to launch one explosive round far beyond throwing range. | `T27_narrator_m79_1952_hinge.mp3` |
| `T28` | `B06` | Narrator | Issued widely from nineteen sixty-one, it looks quaint on a museum wall—yet Vietnam made it standard squad gear for the first time. | `T28_narrator_m79_1961_standard.mp3` |
| `T29` | `B07` | Narrator | Sustained squad fire pulled both sides toward belt-fed machine guns. | `T29_narrator_belt_fed_pull.mp3` |
| `T30` | `B07` | Narrator | Allied troops relied on one multi-role seven-point-six-two millimeter gun—the M-sixty—mounted on bipods, helicopter doors, and armored carriers. | `T30_narrator_m60_platforms.mp3` |
| `T31` | `B07` | Narrator | Facing them, squads carried the Soviet-designed R-P-D light machine gun with a hundred-round belt drum. | `T31_narrator_rpd_100rnd_drum.mp3` |
| `T32` | `B07` | Narrator | Crucially, that drum carried the same cartridge as the S-K-S and A-K. | `T32_narrator_rpd_shared_round.mp3` |
| `T33` | `B08` | Narrator | Examine a nineteen sixty-six photograph of captured field gear, and neat national charts dissolve fast. | `T33_narrator_1966_captured_mix.mp3` |
| `T34` | `B08` | Narrator | Fighters carried Soviet patterns built in Chinese factories, World War Two holdovers, and captured American rifles together. | `T34_narrator_mixed_inventory.mp3` |
| `T35` | `B08` | Narrator | Clean uniformity rarely survived the jungle—helping spark one of the war's oddest hybrids. | `T35_narrator_spark_oddest_hybrid.mp3` |
| `T36` | `B09` | Narrator | One weapon class never fit a rifle rack. | `T36_narrator_no_rifle_rack.mp3` |
| `T37` | `B09` | Narrator | Curved olive Claymore mines, stamped 'Front Toward Enemy,' guarded night perimeters. | `T37_narrator_claymore_perimeter.mp3` |
| `T38` | `B09` | Narrator | Meanwhile, an Army study estimated Viet Cong mines and traps caused around seventy percent of surveyed vehicle losses and twenty percent of casualties. | `T38_narrator_cmh_mine_stats.mp3` |
| `T39` | `B10` | Narrator | Pause on these two outlines. | `T39_narrator_pause_two_outlines.mp3` |
| `T40` | `B10` | Narrator | Above hangs a full-length Soviet submachine gun from World War Two, wooden stock intact. | `T40_narrator_ppsh41_above.mp3` |
| `T41` | `B10` | Narrator | Below sits a lighter nineteen sixty-two Vietnamese firearm clearly sharing the same barrel shroud. | `T41_narrator_k50m_below.mp3` |
| `T42` | `B10` | Narrator | How did one jungle submachine gun gather design DNA from three different countries? | `T42_narrator_three_countries_q.mp3` |
| `T43` | `B11` | Narrator | The trail crosses three nations and one small workshop. | `T43_narrator_trail_workshop.mp3` |
| `T44` | `B11` | Narrator | Soviet factories first built the P-P-Sh-forty-one around a heavy seventy-one-round drum. | `T44_narrator_ppsh_71_drum.mp3` |
| `T45` | `B11` | Narrator | China later built its own copy, the Type Fifty, which reached Vietnam. | `T45_narrator_type50_china.mp3` |
| `T46` | `B11` | Narrator | In nineteen sixty-two, North Vietnam's Z-One workshop trimmed about seventy-six millimeters off the barrel shroud. | `T46_narrator_z1_1962_trim.mp3` |
| `T47` | `B11` | Narrator | Engineers chose a thirty-five-round curved magazine and borrowed a sliding wire stock from France's M-A-T-forty-nine. | `T47_narrator_35rnd_mat49_stock.mp3` |
| `T48` | `B12` | Narrator | That hybrid origin isn't postwar folklore. | `T48_narrator_not_folklore.mp3` |
| `T49` | `B12` | Narrator | Page eighty-one of the American Defense Intelligence Agency's recognition guide records the K-Fifty-M alongside its foreign ancestors. | `T49_narrator_dia_p81_record.mp3` |
| `T50` | `B12` | Narrator | Open records still leave workshop production totals unconfirmed. | `T50_narrator_z1_totals_gap.mp3` |
| `T51` | `B12` | Narrator | Yet as one surviving object, it captures an army adapting imported hardware just before armored columns arrived. | `T51_narrator_adapting_before_armor.mp3` |
| `T52` | `B13` | Narrator | By the mid-nineteen sixties, foot soldiers shared roads with steel. | `T52_narrator_roads_with_steel.mp3` |
| `T53` | `B13` | Narrator | American Marines landed M-forty-eight-A-three medium tanks along the central coast in March nineteen sixty-five. | `T53_narrator_m48a3_mar_1965.mp3` |
| `T54` | `B13` | Narrator | A year later, Army units bolted gun shields onto open M-one-thirteen carriers—copied directly from South Vietnamese crews in nineteen sixty-three. | `T54_narrator_m113_acav_arvn.mp3` |
| `T55` | `B13` | Narrator | From nineteen sixty-eight onward, North Vietnamese columns committed amphibious P-T-seventy-six and T-fifty-four tanks. | `T55_narrator_pt76_t54_1968.mp3` |
| `T56` | `B14` | Narrator | Heavy armor pushed shoulder-fired anti-tank rocket launchers onto every front. | `T56_narrator_anti_tank_front.mp3` |
| `T57` | `B14` | Narrator | On one Hanoi museum wall, that shift sits inches apart. | `T57_narrator_hanoi_wall_shift.mp3` |
| `T58` | `B14` | Narrator | Above hangs the straight-tubed B-forty—the Soviet R-P-G-two issued from nineteen sixty-five. | `T58_narrator_b40_above_1965.mp3` |
| `T59` | `B14` | Narrator | Below sits its flared-tail successor, the B-forty-one or R-P-G-seven—photographed with soldier Le Van Ninh near the northern border in nineteen seventy-two. | `T59_narrator_b41_le_van_ninh.mp3` |
| `T60` | `B15` | Narrator | Facing those tanks, American and South Vietnamese squads carried a disposable sixty-six-millimeter telescoping tube called the M-seventy-two Law. | `T60_narrator_m72_law_tube.mp3` |
| `T61` | `B15` | Narrator | In May nineteen seventy-two across the Central Highlands, South Vietnam's Twenty-Third Division trained crews to meet advancing armor. | `T61_narrator_23rd_div_highlands.mp3` |
| `T62` | `B15` | Narrator | Yet shoulder launchers reached only hundreds of meters—while heavier duels raged miles behind them. | `T62_narrator_bridge_heavy_duels.mp3` |
| `T63` | `B16` | Narrator | Until now, almost every weapon here rode on a soldier's shoulder. | `T63_narrator_on_soldiers_shoulder.mp3` |
| `T64` | `B16` | Narrator | Artillery turned the war into industrial logistics. | `T64_narrator_industrial_logistics.mp3` |
| `T65` | `B16` | Narrator | Early batteries towed World War Two howitzers before shifting in March nineteen sixty-six to the lighter M-one-oh-two. | `T65_narrator_m102_mar_1966.mp3` |
| `T66` | `B16` | Narrator | Shedding weight let helicopters sling-load it onto hilltops, where its carriage spun three hundred sixty degrees. | `T66_narrator_m102_360_spin.mp3` |
| `T67` | `B17` | Narrator | At heavier calibers, industrial limits looked like pure physical labor. | `T67_narrator_limits_physical_labor.mp3` |
| `T68` | `B17` | Narrator | Outside Saigon in nineteen sixty-nine, crews stood beside the massive detached tube of an M-one-oh-seven one-seventy-five-millimeter self-propelled gun. | `T68_narrator_m107_1969_saigon.mp3` |
| `T69` | `B17` | Narrator | Its one-hundred-seventy-four-pound shells flew past thirty kilometers. | `T69_narrator_174lb_past_30km.mp3` |
| `T70` | `B17` | Narrator | Intense pressure wore tubes out after roughly three hundred maximum-charge shots, forcing engineers to cut barrel swaps from six hours down to two. | `T70_narrator_300_rounds_2hr.mp3` |
| `T71` | `B18` | Narrator | Answering across the artillery zone was North Vietnam's long-barreled one-thirty-millimeter M-forty-six towed gun. | `T71_narrator_m46_130mm_gun.mp3` |
| `T72` | `B18` | Narrator | Reaching well beyond twenty kilometers, it shelled positions near the northern demilitarized zone from nineteen sixty-eight onward. | `T72_narrator_130mm_dmz_1968.mp3` |
| `T73` | `B18` | Narrator | In April nineteen seventy-five, Vietnamese records report eighty-nine shells struck an airbase north of Saigon. | `T73_narrator_89_shells_apr75.mp3` |
| `T74` | `B18` | Narrator | Runways closed and over twenty aircraft burned—where artillery touched the sky. | `T74_narrator_artillery_met_sky.mp3` |
| `T75` | `B19` | Narrator | No machine defined daily Vietnam photography quite like the helicopter. | `T75_narrator_helicopter_imagery.mp3` |
| `T76` | `B19` | Narrator | Thirty-two American H-twenty-one transports reached Saigon in December nineteen sixty-one, before the open-door Huey became the main troop carrier. | `T76_narrator_h21_1961_huey.mp3` |
| `T77` | `B19` | Narrator | Dedicated Cobra gunships followed in September nineteen sixty-seven. | `T77_narrator_cobra_sept_1967.mp3` |
| `T78` | `B19` | Narrator | Yet rotorcraft worked just above the treetops, far below Cold War aircraft flying miles overhead. | `T78_narrator_below_cold_war_jets.mp3` |
| `T79` | `B20` | Narrator | That dark underside at the Duxford museum marks a dramatic conversion. | `T79_narrator_duxford_underside.mp3` |
| `T80` | `B20` | Narrator | Built for nuclear deterrence, B-fifty-two bombers were reconfigured for conventional bombs in nineteen sixty-five. | `T80_narrator_b52_1965_reconfig.mp3` |
| `T81` | `B20` | Narrator | Modified Big Belly planes carried up to one hundred eight bombs, logging over one hundred twenty-six thousand sorties. | `T81_narrator_big_belly_108.mp3` |
| `T82` | `B20` | Narrator | Rising to meet them was North Vietnam's S-seventy-five missile—or SAM-two—which scored its first downing in July nineteen sixty-five. | `T82_narrator_sam2_july_1965.mp3` |
| `T83` | `B21` | Narrator | In December nineteen seventy-two, both systems clashed over northern skies—leaving sharply different counts. | `T83_narrator_dec1972_counts.mp3` |
| `T84` | `B21` | Narrator | Air Force records list fifteen B-fifty-twos lost across eleven days of Linebacker Two. | `T84_narrator_usaf_15_b52.mp3` |
| `T85` | `B21` | Narrator | Vietnamese press reports cite twenty-seven, while Hanoi's National Museum of History cites twenty-nine of thirty-four aircraft total. | `T85_narrator_vn_27_29_records.mp3` |
| `T86` | `B21` | Narrator | Historians point to different counting windows and damage rules. | `T86_narrator_counting_rules.mp3` |
| `T87` | `B22` | Narrator | Put this entire gallery side by side, and one truth stays clear. | `T87_narrator_gallery_truth.mp3` |
| `T88` | `B22` | Narrator | These weapons didn't arrive from a single decade, and they didn't move in only one direction. | `T88_narrator_not_one_direction.mp3` |
| `T89` | `B22` | Narrator | From adapted nineteen forties submachine guns to high-altitude missiles, every object records how armies pushed old designs and new hardware to fit one war. | `T89_narrator_fit_one_war.mp3` |

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` — Kiểm khớp `AA-22`)

*(Ghi chú: Tầng 8 tạo `T01..T89` từ bảng `§3b`; các khối dưới giữ sạch 100% mã nguồn/thẻ diễn xuất để kiểm tự động qua `strip_voice_tags.py`.)*

### `B01` (`0:00.0 – 0:20.0` · `non_vo=3.0s` + `37` từ = `15.0s` trong `17s` khả dụng)
```text
Side by side, these objects barely look like they belong to the same war. Some started in the nineteen forties. Others were built for nuclear deterrence. Together, they tell the story of how the Vietnam War changed.
```

### `B02` (`0:20.0 – 0:55.0` · `83` từ = `33.6s` trong `35s` khả dụng)
```text
Start in the early nineteen sixties, with two American rifles sharing one display case. The M-fourteen—heavy walnut stock, seven-point-six-two millimeter rounds—still looked rooted in World War Two. Right beside it sits a shorter black-and-alloy rifle. In nineteen sixty-two, Pentagon researchers tested the early A-R-fifteen in Vietnam. Congressional records note they partly wanted a lighter rifle for South Vietnamese soldiers. In that report, their average build stood at five feet and ninety pounds.
```

### `B03` (`0:55.0 – 1:35.0` · `86` từ = `34.9s` trong `40s` khả dụng)
```text
On paper, its smaller five-point-five-six millimeter round weighed roughly half as much, letting patrols carry more ammunition. Yet training manuals don't decide what happens in mud. In October nineteen sixty-seven, a Congressional inquiry investigated widespread rifle jams. Inspectors blamed a nineteen sixty-three ball-powder switch and missing cleaning kits. Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. Chrome-lined chambers fixed most failures on the M-sixteen-A-one, while tuned M-fourteens stayed on as sniper rifles.
```

### `B04` (`1:35.0 – 2:05.0` · `63` từ = `25.5s` trong `30s` khả dụng)
```text
Across the lines, popular memory pictures every Vietnamese fighter carrying an A-K-forty-seven. Archival photos from the sixties tell a wider story. Right beside the Kalashnikov came a semi-automatic carbine holding ten rounds internally, with a folding bayonet beneath its barrel. Known as the S-K-S, or Type Fifty-six carbine, it armed local guerrillas and regular battalions alike.
```

### `B05` (`2:05.0 – 2:35.0` · `67` từ = `27.2s` trong `30s` khả dụng)
```text
Set it beside the curved-magazine A-K-forty-seven—Soviet models and Chinese copies—and one supply rule stands out. Intelligence guides list the standard A-K at four-point-three kilograms with thirty rounds. Open files don't record year-by-year ratios between those two rifles. What they prove is logistics: both fired the exact same seven-point-six-two by thirty-nine millimeter round.
```

### `B06` (`2:35.0 – 3:10.0` · `68` từ = `27.6s` trong `35s` khả dụng)
```text
Between a hand grenade and a mortar sat an awkward distance. America's answer looked, honestly, like an oversized single-barrel hunting shotgun. Designed from nineteen fifty-two, the forty-millimeter M-seventy-nine hinged open to launch one explosive round far beyond throwing range. Issued widely from nineteen sixty-one, it looks quaint on a museum wall—yet Vietnam made it standard squad gear for the first time.
```

### `B07` (`3:10.0 – 3:45.0` · `69` từ = `28.0s` trong `35s` khả dụng)
```text
Sustained squad fire pulled both sides toward belt-fed machine guns. Allied troops relied on one multi-role seven-point-six-two millimeter gun—the M-sixty—mounted on bipods, helicopter doors, and armored carriers. Facing them, squads carried the Soviet-designed R-P-D light machine gun with a hundred-round belt drum. Crucially, that drum carried the same cartridge as the S-K-S and A-K.
```

### `B08` (`3:45.0 – 4:15.0` · `47` từ = `19.1s` trong `30s` khả dụng)
```text
Examine a nineteen sixty-six photograph of captured field gear, and neat national charts dissolve fast. Fighters carried Soviet patterns built in Chinese factories, World War Two holdovers, and captured American rifles together. Clean uniformity rarely survived the jungle—helping spark one of the war's oddest hybrids.
```

### `B09` (`4:15.0 – 4:35.0` · `43` từ = `17.4s` trong `20s` khả dụng)
```text
One weapon class never fit a rifle rack. Curved olive Claymore mines, stamped 'Front Toward Enemy,' guarded night perimeters. Meanwhile, an Army study estimated Viet Cong mines and traps caused around seventy percent of surveyed vehicle losses and twenty percent of casualties.
```

### `B10` (`4:35.0 – 5:05.0` · `non_vo=2.0s` + `48` từ = `19.5s` trong `28s` khả dụng)
```text
Pause on these two outlines. Above hangs a full-length Soviet submachine gun from World War Two, wooden stock intact. Below sits a lighter nineteen sixty-two Vietnamese firearm clearly sharing the same barrel shroud. How did one jungle submachine gun gather design DNA from three different countries?
```

### `B11` (`5:05.0 – 5:45.0` · `77` từ = `31.2s` trong `40s` khả dụng)
```text
The trail crosses three nations and one small workshop. Soviet factories first built the P-P-Sh-forty-one around a heavy seventy-one-round drum. China later built its own copy, the Type Fifty, which reached Vietnam. In nineteen sixty-two, North Vietnam's Z-One workshop trimmed about seventy-six millimeters off the barrel shroud. Engineers chose a thirty-five-round curved magazine and borrowed a sliding wire stock from France's M-A-T-forty-nine.
```

### `B12` (`5:45.0 – 6:15.0` · `51` từ = `20.7s` trong `30s` khả dụng)
```text
That hybrid origin isn't postwar folklore. Page eighty-one of the American Defense Intelligence Agency's recognition guide records the K-Fifty-M alongside its foreign ancestors. Open records still leave workshop production totals unconfirmed. Yet as one surviving object, it captures an army adapting imported hardware just before armored columns arrived.
```

### `B13` (`6:15.0 – 6:50.0` · `73` từ = `29.6s` trong `35s` khả dụng)
```text
By the mid-nineteen sixties, foot soldiers shared roads with steel. American Marines landed M-forty-eight-A-three medium tanks along the central coast in March nineteen sixty-five. A year later, Army units bolted gun shields onto open M-one-thirteen carriers—copied directly from South Vietnamese crews in nineteen sixty-three. From nineteen sixty-eight onward, North Vietnamese columns committed amphibious P-T-seventy-six and T-fifty-four tanks.
```

### `B14` (`6:50.0 – 7:25.0` · `69` từ = `28.0s` trong `35s` khả dụng)
```text
Heavy armor pushed shoulder-fired anti-tank rocket launchers onto every front. On one Hanoi museum wall, that shift sits inches apart. Above hangs the straight-tubed B-forty—the Soviet R-P-G-two issued from nineteen sixty-five. Below sits its flared-tail successor, the B-forty-one or R-P-G-seven—photographed with soldier Le Van Ninh near the northern border in nineteen seventy-two.
```

### `B15` (`7:25.0 – 7:55.0` · `57` từ = `23.1s` trong `30s` khả dụng)
```text
Facing those tanks, American and South Vietnamese squads carried a disposable sixty-six-millimeter telescoping tube called the M-seventy-two Law. In May nineteen seventy-two across the Central Highlands, South Vietnam's Twenty-Third Division trained crews to meet advancing armor. Yet shoulder launchers reached only hundreds of meters—while heavier duels raged miles behind them.
```

### `B16` (`7:55.0 – 8:30.0` · `56` từ = `22.7s` trong `35s` khả dụng)
```text
Until now, almost every weapon here rode on a soldier's shoulder. Artillery turned the war into industrial logistics. Early batteries towed World War Two howitzers before shifting in March nineteen sixty-six to the lighter M-one-oh-two. Shedding weight let helicopters sling-load it onto hilltops, where its carriage spun three hundred sixty degrees.
```

### `B17` (`8:30.0 – 9:10.0` · `non_vo=2.0s` + `71` từ = `28.8s` trong `38s` khả dụng)
```text
At heavier calibers, industrial limits looked like pure physical labor. Outside Saigon in nineteen sixty-nine, crews stood beside the massive detached tube of an M-one-oh-seven one-seventy-five-millimeter self-propelled gun. Its one-hundred-seventy-four-pound shells flew past thirty kilometers. Intense pressure wore tubes out after roughly three hundred maximum-charge shots, forcing engineers to cut barrel swaps from six hours down to two.
```

### `B18` (`9:10.0 – 9:45.0` · `65` từ = `26.4s` trong `35s` khả dụng)
```text
Answering across the artillery zone was North Vietnam's long-barreled one-thirty-millimeter M-forty-six towed gun. Reaching well beyond twenty kilometers, it shelled positions near the northern demilitarized zone from nineteen sixty-eight onward. In April nineteen seventy-five, Vietnamese records report eighty-nine shells struck an airbase north of Saigon. Runways closed and over twenty aircraft burned—where artillery touched the sky.
```

### `B19` (`9:45.0 – 10:15.0` · `58` từ = `23.5s` trong `30s` khả dụng)
```text
No machine defined daily Vietnam photography quite like the helicopter. Thirty-two American H-twenty-one transports reached Saigon in December nineteen sixty-one, before the open-door Huey became the main troop carrier. Dedicated Cobra gunships followed in September nineteen sixty-seven. Yet rotorcraft worked just above the treetops, far below Cold War aircraft flying miles overhead.
```

### `B20` (`10:15.0 – 10:55.0` · `71` từ = `28.8s` trong `40s` khả dụng)
```text
That dark underside at the Duxford museum marks a dramatic conversion. Built for nuclear deterrence, B-fifty-two bombers were reconfigured for conventional bombs in nineteen sixty-five. Modified Big Belly planes carried up to one hundred eight bombs, logging over one hundred twenty-six thousand sorties. Rising to meet them was North Vietnam's S-seventy-five missile—or SAM-two—which scored its first downing in July nineteen sixty-five.
```

### `B21` (`10:55.0 – 11:30.0` · `non_vo=2.0s` + `59` từ = `23.9s` trong `33s` khả dụng)
```text
In December nineteen seventy-two, both systems clashed over northern skies—leaving sharply different counts. Air Force records list fifteen B-fifty-twos lost across eleven days of Linebacker Two. Vietnamese press reports cite twenty-seven, while Hanoi's National Museum of History cites twenty-nine of thirty-four aircraft total. Historians point to different counting windows and damage rules.
```

### `B22` (`11:30.0 – 11:55.0` · `53` từ = `21.5s` trong `25s` khả dụng)
```text
Put this entire gallery side by side, and one truth stays clear. These weapons didn't arrive from a single decade, and they didn't move in only one direction. From adapted nineteen forties submachine guns to high-altitude missiles, every object records how armies pushed old designs and new hardware to fit one war.
```

*(Beat `B23` `11:55.0 – 12:15.0` `20.0s`: Không có lời đọc — `VO=N/A` dành cho `Selected Sources` và `End Screen`.)*

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| **Thời lượng tính (`Calculated`)** | **`555.8 s` lời + `29.0 s` khoảng lặng tách riêng = `584.8 s` hoạt động trong cửa sổ `735 s` (`12:15`)** | `05_SCRIPT.md` (`1,371` từ đọc mở gạch nối / `1,207` từ ghép @ `148 WPM` `basis=effective`); toàn bộ `22/22` beat có lời đều thấp hơn `VO avail`. |
| **Giọng thử (`Proxy voice`)** | *Chưa đo (Unmeasured)* | Không sinh audio thử tự động; dùng thông số `148 WPM` đo từ giọng cấu hình cùng kênh làm cơ sở lập kế hoạch. |
| **Giọng đúng cấu hình (`Configured voice`)** | *Chưa đo (Pending Owner TTS)* | Chờ Owner duyệt gói tiền kỳ `HG-2` rồi xuất `T01..T89` tại Tầng 8 (`validate-production`). |
| **Nghe kiểm tra (`Listening review`)** | *Pending audio generation* | Bàn giao kiểm thực tế phát âm tiếng Việt/mã quân sự (`Le Van Ninh`, `P-P-Sh`, `M-one-oh-seven`, `SAM-two`) ở Tầng 8 trước `HG-3`. |

**Bàn giao phụ thuộc được phép:**
- **Tầng 6 (`write-storyboard`):** Chuyển `non_vo` (`3s`, `2s`, `2s`, `2s`, `20s`) và khoảng đệm tự nhiên trong từng beat thành thời lượng shot thực tế, giữ `B23` sạch phụ đề/đồ họa phía phải cho nút Subscribe (`AA-24`).
- **Tầng 8 (`validate-production`):** Owner chọn/thu giọng cho `T01..T89` (`D-212`), đo độ dài từng tệp `.mp3`, kiểm phát âm `§2` khi nghe audio thật và xác nhận `-14.0 LUFS (±1.0)` trước `HG-3`.
