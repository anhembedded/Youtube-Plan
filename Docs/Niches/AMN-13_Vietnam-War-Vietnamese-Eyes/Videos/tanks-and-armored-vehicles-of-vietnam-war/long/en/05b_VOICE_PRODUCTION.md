# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15
- **Trạng thái:** 🟢 Pass (QG-5 + Đã gen & đo `70/70` audio TTS thật) — Đồng bộ `1:1` với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.0`, `931` đơn vị đọc / `846` token cách trắng / `70` câu `T01..T70`, **`384.08 s` (`6:24.08`)**, `0` lỗi giải mã, `B21` `VO=N/A`).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, đồng bộ `1:1` với `§3b`/`§4`).

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & ElevenLabs AI Parameters)

- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp `AMN-13 Track EN`: **ElevenLabs `Chuck Miller · Eleven v4`** — hoặc giọng người thật do Owner chọn ở Tầng 8; *quyết định chi phí/tạo audio trả phí do Owner duyệt*).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách (`EP-06` — *Machines with Character*) |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` (`HIGUfNOdjuWQwwapnTRW`, mốc thực tế `EP-06`: `~145.4 WPM`) | Trầm ấm, tinh mắt, tự nhiên như người bạn hiểu lịch sử; giữ chất kể chuyện nối tiếp từ `EP-01`. |
| **Engine / Model & Ngôn ngữ** | **`Eleven v4`** (`English` · dùng `§4` có Audio Tags thuộc allowlist hoặc `§3b` sạch `0` tag theo `D-212`; không dùng `<break>` SSML) | Giữ cấu hình đã audition trên kênh (`03_STYLE_GUIDE.md` §4.1); `1` câu = `1` file (`TR-11`). |
| **Speed (`WPM`)** | `0.95 – 1.0` (`148 WPM` `basis=effective`, vùng `130–155 WPM`) | Rõ từng mã xe và địa danh Việt Nam cho khán giả quốc tế; không tăng tốc ép vừa timecode. |
| **Stability / Similarity / Style** | `Stability 0.55–0.65` · `Similarity 0.75–0.80` · `Style 0.10–0.20` · `Speaker Boost On` | Đủ mở cho *dry wit* & *deadpan* ở các đoạn phi bạo lực mà vẫn giữ đồng nhất `70` file rời `D-212`. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess; mix cuối `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> **Voice & Sonic Identity (`EP-06 Long — Machines with Character`):**
> Speak like an observant, knowledgeable historical companion walking the viewer through real armored vehicles—not reading museum plaques or military spec sheets. Let your dry wit surface naturally on visual quirks and paperwork mix-ups (`B01`, `B03`, `B10`, `B19`), never rushing the punchlines. Whenever the record turns to casualties, combat danger, or grief (`B07`, Hue in `B11`, `B12`, Sheridan blast in `B13`, `B15–B17`, `B20`), drop humor cleanly after a neutral breath and read with calm, grounded respect. Since all 11 archival clips (`VF-01..11`) are silent, never expect or fake synchronized engine, track, radio, or gunfire sounds.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS (`05` / `05b`) | Gợi ý đọc & `/IPA/` | Lưu ý kiểm nghe |
| :--- | :--- | :--- | :--- |
| `M50 Ontos` / `M48A3` | `M-fifty Ontos` / `M-forty-eight-A-three` | `em FIF-ty ON-tohs` (`/ˈɒntɒs/`), `em FOR-ty AYT ay THREE` | Nhấn `ON-tohs`; tách rõ `A-three` (`B01, B17`). |
| `M41` / `M41-A1` | `M-forty-one` / `M-forty-one-A-one` | `em FOR-ty WUN ay WUN` | Phân biệt rõ biến thể (`B05`). |
| `M113` / `ACAV` / `M114` | `M-one-thirteen` / `A-C-A-V` / `M-one-fourteen` | `em WUN thur-TEEN`, `ay see ay VEE`, `em WUN for-TEEN` | Đọc từng chữ cái `A-C-A-V` (`B07`). |
| `LVTP-5` / `M551` | `L-V-T-P-five` / `M-five-fifty-one` | `el vee tee pee FYV`, `em FYV FIF-ty WUN` | Giữ `L-V-T-P-five` gọn đều (`B12, B13`). |
| `PT-76` / `BTR-50` / `K-63` / `T-54` / `T-55` | `P-T-seventy-six` / `B-T-R-fifty` / `K-sixty-three` / `T-fifty-four` / `T-fifty-five` | `pee tee SEV-en-ty SIKS`, `bee tee ar FIF-ty`, `kay SIKS-ty THREE` | Đọc rõ phụ âm đầu (`B14, B16, B17`). |
| `Ap Bac` / `Da Nang` / `Hue` | `Ap Bac` / `Da Nang` / `Hue` | `AHP BAHK` (`/ɑːp bɑːk/`), `dah NAHNG` (`/dɑː ˈnɑːŋ/`), `HWAY` (`/hweɪ/`) | Tránh đọc `Hue` thành `hyoo` (`B04, B07, B11`). |
| `Lang Vei` / `Se Pon` / `Van Kieu` | `Lang Vei` / `Se Pon` / `Van Kieu` | `LAHNG VAY`, `SAY PAWN`, `VAHN KYOO` | Nhấn tự nhiên, không vấp ở `B14`. |
| `Ben Het` / `Ben Hai` / `Quang Tri` | `Ben Het` / `Ben Hai` / `Quang Tri` | `BEN HET`, `BEN HY`, `KWAHNG TREE` | Phân biệt rõ `Ben Het` vs `Ben Hai` (`B15, B16, B17`). |
| `William Weise` / `Okinawa` | `William Weise` / `Okinawa` | `WIL-yum WYSS` (`/waɪs/`), `oh-kee-NAH-wah` | Đọc `Weise` âm `wyss`, không thành `wayz` (`B12, B19`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Allowlist Tag (`D-212`)

- **Allowlist `strip_voice_tags.py` (`Eleven v4` · `03_STYLE_GUIDE.md` §4.1):**
  `--allow="chuckles,conversational,curious,dryly,engaging,intrigued,lightly amused,measured,observant,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly"` (`BANNED_TAGS` bị cấm `100%`).
- **`§3b` giữ `100%` chữ sạch (`0` tag)** làm baseline `D-212`; `§4` tách **mỗi câu một khung `` ```text `` riêng (`T01..T70`)**.
- **Khoảng lặng `video-retime` tách ngoài file thu (`start` trên `timeline.json`):**
  - `[Ghi chú dựng — Cold Open]`: `1.5 s` hình `VF-11` chạy trước `T01` + `1.5 s` nhịp phản ứng ngắn (`B01`).
  - `[Ghi chú dựng — Deadpan MACOV]`: `1.0 s` nhìn số liệu `MACOV` trước `T09` (`B03`).
  - `[Ghi chú dựng — Neutral Shift Ap Bac]`: **`2.0 s` nhịp chuyển trung tính hoàn toàn** đầu `B07` (`Ấp Bắc`) trước `T19`.
  - `[Ghi chú dựng — Deadpan M114]`: `1.0 s` nhịp rơi trước câu cuối `T32` (`B10`).
  - `[Ghi chú dựng — Neutral Shift Sheridan]`: **`2.0 s` nhịp chuyển trung tính** ngắt hẳn câu `$300k` (`T42`) khỏi sự cố `15/2/1969` (`T43`) trong `B13`.
  - `[Ghi chú dựng — Archival Look CIA]`: `1.0 s` nhìn văn kiện `CIA L-4878` (`B14`).
  - `[Ghi chú dựng — Museum Linger]`: `3.0 s` nhìn tĩnh cuối trên hiện vật bảo tàng cuối `B20` trước khi sang `Selected Sources` (`11 s` không lời `B21`) $\rightarrow$ `End Screen` (`15 s` `B22`).

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (`Delivery Cue`) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | Narrator | Well... that's certainly one way to stand out in a parking lot. | `T01_narrator_b01_01.mp3` | Ngạc nhiên hóm nhẹ trước `VF-11` |
| `T02` | `B01` | Narrator | Meet the M-fifty Ontos — an armored tracked vehicle carrying six heavy recoilless rifles. | `T02_narrator_b01_02.mp3` | Tò mò, giới thiệu chức năng rõ |
| `T03` | `B01` | Narrator | Marines originally fielded it to hunt enemy tanks. | `T03_narrator_b01_03.mp3` | Trò chuyện tự nhiên, trả sớm vai trò |
| `T04` | `B02` | Narrator | Yet helicopters and infantry weren't the whole war. | `T04_narrator_b02_01.mp3` | Mở rộng khung nhìn |
| `T05` | `B02` | Narrator | American, South Vietnamese, and North Vietnamese forces all sent very different armor into the mud. | `T05_narrator_b02_02.mp3` | Kể mạch lạc qua 3 nhóm lực lượng |
| `T06` | `B02` | Narrator | So why did early planners doubt tanks belonged here at all? | `T06_narrator_b02_03.mp3` | Hỏi tò mò dẫn vào `SEQ-02` |
| `T07` | `B03` | Narrator | Before sixty-five, American armor schools barely taught Vietnam, leaving early tanks parked behind. | `T07_narrator_b03_01.mp3` | Giọng kể dẫn nhập lịch sử |
| `T08` | `B03` | Narrator | Then a nineteen sixty-seven survey rated terrain sixty-one percent workable dry, and forty-six wet — with organic support. | `T08_narrator_b03_02.mp3` | Quan sát rõ điều kiện khảo sát |
| `T09` | `B03` | Narrator | Fair enough... though the mud disagreed. | `T09_narrator_b03_03.mp3` | *Dry wit* ngắn, nhẹ nhàng |
| `T10` | `B04` | Narrator | Marine M-forty-eight tanks landed at Da Nang in nineteen sixty-five, followed by Army units. | `T10_narrator_b04_01.mp3` | Kể nhịp vừa |
| `T11` | `B04` | Narrator | In nineteen seventy-one, South Vietnam's Twentieth Armor converted to them. | `T11_narrator_b04_02.mp3` | Điềm tĩnh chuyển sang phía VNCH |
| `T12` | `B04` | Narrator | American records noted a genuine hurdle: Vietnamese had no ready term for its ballistic computer, briefly translating it as an adding machine. | `T12_narrator_b04_03.mp3` | Tôn trọng rào cản ngôn ngữ kỹ thuật |
| `T13` | `B05` | Narrator | Beside the heavy Pattons stood the lighter M-forty-one. | `T13_narrator_b05_01.mp3` | Trò chuyện nối cảnh |
| `T14` | `B05` | Narrator | South Vietnam fielded five squadrons by late nineteen sixty-five, from Saigon to Laos. | `T14_narrator_b05_02.mp3` | Rõ mốc thời kỳ |
| `T15` | `B05` | Narrator | Yet North Vietnamese units also captured an M-forty-one-A-one to train crews. | `T15_narrator_b05_03.mp3` | Bất ngờ có tiết chế |
| `T16` | `B06` | Narrator | North Vietnam didn't wait for American tanks to land. | `T16_narrator_b06_01.mp3` | Cuốn hút, đổi điểm nhìn |
| `T17` | `B06` | Narrator | In October nineteen fifty-nine, it founded its first tank regiment, the Two-oh-Two. | `T17_narrator_b06_02.mp3` | Rõ mốc `1959` |
| `T18` | `B06` | Narrator | That was nearly six years before Marines landed their Pattons at Da Nang. | `T18_narrator_b06_03.mp3` | Nhấn khoảng cách `6` năm |
| `T19` | `B07` | Narrator | Still, heavy tanks couldn't carry infantry across flooded rice fields. | `T19_narrator_b07_01.mp3` | Nhịp trung tính chuyển địa hình |
| `T20` | `B07` | Narrator | That job fell to an aluminum carrier: the M-one-thirteen. | `T20_narrator_b07_02.mp3` | Giới thiệu chức năng gọn |
| `T21` | `B07` | Narrator | At Ap Bac in early nineteen sixty-three, at least fourteen gunners were killed. | `T21_narrator_b07_03.mp3` | Nghiêm trang (`[STRICT NO-HUMOR ZONE]`) |
| `T22` | `B07` | Narrator | So South Vietnamese regiments added forty-six armor shields — creating the design American units later called A-C-A-V. | `T22_narrator_b07_04.mp3` | Tôn trọng động cơ bảo vệ sinh mạng |
| `T23` | `B08` | Narrator | Shields weren't the only improvisation. | `T23_narrator_b08_01.mp3` | Tách mạch sang thán phục tháo vát |
| `T24` | `B08` | Narrator | Official American histories describe South Vietnamese mechanics between nineteen sixty-three and sixty-five maintaining over ninety percent readiness. | `T24_narrator_b08_02.mp3` | Rõ quy gán & giai đoạn `63–65` |
| `T25` | `B08` | Narrator | Without standard recovery trucks or spare shipments, field ingenuity kept broken metal moving. | `T25_narrator_b08_03.mp3` | Ấm áp, không mô tả kỹ thuật sửa |
| `T26` | `B09` | Narrator | Years later, on a very different front in Laos, North Vietnamese crews faced their own mechanical wall. | `T26_narrator_b09_01.mp3` | Kể chuyện song hành rõ thời kỳ |
| `T27` | `B09` | Narrator | During the nineteen sixty-nine march, severe track and wheel failures crippled nearly the entire unit. | `T27_narrator_b09_02.mp3` | Chắc gọn, không nhồi `%` phụ |
| `T28` | `B09` | Narrator | Yet Vietnamese armor accounts record crews and support trucks still getting ten of eleven tanks there. | `T28_narrator_b09_03.mp3` | Thán phục sự bền bỉ `10/11` |
| `T29` | `B10` | Narrator | Not every carrier kept rolling, though. | `T29_narrator_b10_01.mp3` | Nối tự nhiên sang `M114` |
| `T30` | `B10` | Narrator | While the M-one-thirteen thrived, the newer M-one-fourteen scout vehicle bogged down climbing muddy banks. | `T30_narrator_b10_02.mp3` | Quan sát tương phản |
| `T31` | `B10` | Narrator | South Vietnam replaced theirs in nineteen sixty-four. | `T31_narrator_b10_03.mp3` | Rõ mốc thực địa |
| `T32` | `B10` | Narrator | The American Army finally dropped it in nineteen seventy-three. Paperwork took a little longer. | `T32_narrator_b10_04.mp3` | *Deadpan* ở câu cuối |
| `T33` | `B11` | Narrator | That returns us to our six-barreled curiosity. | `T33_narrator_b11_01.mp3` | *Callback* gọn về `Ontos` |
| `T34` | `B11` | Narrator | Built for anti-tank battalions, Marines shrank Ontos units by late nineteen sixty-seven. | `T34_narrator_b11_02.mp3` | Nêu thực tế biên chế |
| `T35` | `B11` | Narrator | Then came Hue in February nineteen sixty-eight. | `T35_narrator_b11_03.mp3` | Hạ tông trung tính trước Huế |
| `T36` | `B11` | Narrator | During intense street battles, Marine leaders counted on it to clear paths through masonry walls. | `T36_narrator_b11_04.mp3` | Nghiêm túc (`[NO-HUMOR ZONE]`) |
| `T37` | `B12` | Narrator | Or look at this forty-five short-ton Marine landing tractor. | `T37_narrator_b12_01.mp3` | Tò mò trước hình `LVTP-5` |
| `T38` | `B12` | Narrator | Notice where those Marines are sitting? Right on the roof. | `T38_narrator_b12_02.mp3` | Chỉ mắt xem hình `VA-14` |
| `T39` | `B12` | Narrator | A photograph alone can't prove each rider's motive. | `T39_narrator_b12_03.mp3` | Khách quan phạm vi chứng cứ |
| `T40` | `B12` | Narrator | Yet Marine Brigadier General William Weise recalled troops avoided riding inside because fuel tanks ran beneath the floor in mine-heavy terrain. | `T40_narrator_b12_04.mp3` | Trang trọng, quy gán đúng `Weise` |
| `T41` | `B13` | Narrator | Then there was the M-five-fifty-one Sheridan. | `T41_narrator_b13_01.mp3` | Giới thiệu chuyển xe mới |
| `T42` | `B13` | Narrator | When commanders earlier saw it lacking main ammunition, one called it a three-hundred-thousand-dollar machine gun platform. | `T42_narrator_b13_02.mp3` | Châm nhẹ phê bình hành chính `1966` |
| `T43` | `B13` | Narrator | That procurement joke ended fast in combat. | `T43_narrator_b13_03.mp3` | Ngắt trung tính trước sự cố |
| `T44` | `B13` | Narrator | On February fifteenth, nineteen sixty-nine, its first action triggered a devastating blast from combustible shell casings. | `T44_narrator_b13_04.mp3` | Nghiêm trang (`[STRICT NO-HUMOR ZONE]`) |
| `T45` | `B13` | Narrator | Other crews later praised its canister firepower, yet that first shock shook unit confidence. | `T45_narrator_b13_05.mp3` | Lắng lại tôn trọng |
| `T46` | `B14` | Narrator | Meanwhile, heavy steel had already crossed from North Vietnam. | `T46_narrator_b14_01.mp3` | Chuyển rộng sang `SEQ-05` |
| `T47` | `B14` | Narrator | In nineteen sixty-seven, Battalion One-Ninety-Eight drove twenty-two P-T-seventy-six tanks south. | `T47_narrator_b14_02.mp3` | Dẫn hành trình đường dài |
| `T48` | `B14` | Narrator | Before Lang Vei in February nineteen sixty-eight, local Van Kieu villagers built bamboo rafts and carried shells across the Se Pon River. | `T48_narrator_b14_03.mp3` | Ấm áp, nhấn vai trò nhân dân |
| `T49` | `B14` | Narrator | Weeks later, declassified C-I-A photo analysts spotted those tracks and three tanks. | `T49_narrator_b14_04.mp3` | Đối chứng hồ sơ giải mật |
| `T50` | `B15` | Narrator | A year later came Ben Het, March nineteen sixty-nine. | `T50_narrator_b15_01.mp3` | Chắc, nghiêm túc (`[STRICT NO-HUMOR ZONE]`) |
| `T51` | `B15` | Narrator | People often call it the war's only tank-on-tank battle. | `T51_narrator_b15_02.mp3` | Đặt ngộ nhận phổ biến |
| `T52` | `B15` | Narrator | Both American and Vietnamese records confirm losses on both sides, including two American tankers killed. | `T52_narrator_b15_03.mp3` | Trang trọng thương vong hai phía |
| `T53` | `B15` | Narrator | It was only the sole clash involving American tanks. | `T53_narrator_b15_04.mp3` | Chốt rõ phạm vi nhận định |
| `T54` | `B16` | Narrator | After nineteen seventy-one, North Vietnam mechanized Regiment Two-oh-Two with Soviet B-T-R-fifty and Chinese K-sixty-three carriers. | `T54_narrator_b16_01.mp3` | Kể mạch lạc, đa dạng mẫu xe |
| `T55` | `B16` | Narrator | Like American designs, amphibious steel had real limits. | `T55_narrator_b16_02.mp3` | Quan sát đối xứng |
| `T56` | `B16` | Narrator | Crossing the Ben Hai River in April nineteen seventy-two, many vehicles ran aground and suffered bombing in the open. | `T56_narrator_b16_03.mp3` | Nghiêm túc phản chứng thực địa |
| `T57` | `B17` | Narrator | Across Quang Tri that same spring, medium tanks collided. | `T57_narrator_b17_01.mp3` | Mở cảnh Quảng Trị `1972` |
| `T58` | `B17` | Narrator | North Vietnam's thirty-six-ton T-fifty-four and T-fifty-five tanks met South Vietnamese M-forty-eight-A-threes. | `T58_narrator_b17_02.mp3` | Giữ đúng biến thể hai nguồn |
| `T59` | `B17` | Narrator | Both sides' records confirm steep losses — far from an infantry-only war. | `T59_narrator_b17_03.mp3` | Điềm tĩnh, tôn trọng tổn thất |
| `T60` | `B18` | Narrator | By nineteen seventy-five, North Vietnam concentrated over five hundred armored vehicles. | `T60_narrator_b18_01.mp3` | Quy mô lịch sử cuối chiến tranh |
| `T61` | `B18` | Narrator | On April thirtieth, tank Three-Ninety, tank Eight-Forty-Three, and carrier R-Fifteen reached Independence Palace in Saigon. | `T61_narrator_b18_02.mp3` | Kể lịch sử không lên gân |
| `T62` | `B18` | Narrator | Today they stand in museums, leaving one question: what actually kept hundreds of machines running? | `T62_narrator_b18_03.mp3` | Cầu nối về hậu cần `B19` |
| `T63` | `B19` | Narrator | Even America's vast supply chain only met fifty to sixty percent of armor spare demands. | `T63_narrator_b19_01.mp3` | Bất ngờ từ con số `F-21` |
| `T64` | `B19` | Narrator | Mechanics filled the rest by stripping wrecks and scrounging Saigon depots. | `T64_narrator_b19_02.mp3` | Sinh động chuyện thực tế |
| `T65` | `B19` | Narrator | And after the war, auditors opened twenty-six acres of containers in Okinawa lacking inventory lists. | `T65_narrator_b19_03.mp3` | Nhấn nhẹ chi tiết trớ trêu |
| `T66` | `B19` | Narrator | The parts were there. The inventory was not. | `T66_narrator_b19_04.mp3` | *Callback* giấy tờ sắc gọn |
| `T67` | `B20` | Narrator | In the end, steel never crossed Vietnam by itself. | `T67_narrator_b20_01.mp3` | Hạ tông lắng sâu |
| `T68` | `B20` | Narrator | From mud-caked American Pattons to mechanics on both Vietnamese sides, human grit kept metal moving. | `T68_narrator_b20_02.mp3` | Ấm áp, tôn trọng con người |
| `T69` | `B20` | Narrator | A tank looks impressive in a museum. Keeping it alive is another story. | `T69_narrator_b20_03.mp3` | Kết đọng dư âm nhân văn |
| `T70` | `B22` | Narrator | Next, see what infantry carried beside this armor in our Weapons episode. | `T70_narrator_b22_01.mp3` | Nhẹ nhàng dẫn sang `EP-01` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T70` · `AA-22`)

*(Đúng `1` câu = `1` khung `` ```text `` riêng, dùng duy nhất các tag đã duyệt trong `03_STYLE_GUIDE.md` §4.1; `B21` không lời đặt ngoài khung.)*

### `B01` (`0:00–0:22` · `34` từ · `~13.8 s` @148 WPM · `VO avail=19 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Để hình `VF-11` mở `1.5 s`, bật nét ngạc nhiên duyên ở `T01` rồi giới thiệu chức năng `Ontos` rõ chữ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** `curious pulse` gọn nhẹ (`0` giả âm thanh động cơ/súng đồng bộ trên `VF-11` câm).

**`T01`** -> `T01_narrator_b01_01.mp3`
```text
[lightly amused] Well... that's certainly one way to stand out in a parking lot.
```

**`T02`** -> `T02_narrator_b01_02.mp3`
```text
[curious] Meet the M-fifty Ontos — an armored tracked vehicle carrying six heavy recoilless rifles.
```

**`T03`** -> `T03_narrator_b01_03.mp3`
```text
[conversational] Marines originally fielded it to hunt enemy tanks.
```

### `B02` (`0:22–0:42` · `34` từ · `~13.8 s` @148 WPM · `VO avail=19 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở rộng tự nhiên sang 3 lực lượng rồi chốt câu hỏi mở vào `SEQ-02`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif mở rộng phối khí nhẹ qua `VF-01`, `VA-23`, `VA-19/15`.

**`T04`** -> `T04_narrator_b02_01.mp3`
```text
[engaging] Yet helicopters and infantry weren't the whole war.
```

**`T05`** -> `T05_narrator_b02_02.mp3`
```text
[storytelling] American, South Vietnamese, and North Vietnamese forces all sent very different armor into the mud.
```

**`T06`** -> `T06_narrator_b02_03.mp3`
```text
[curious] So why did early planners doubt tanks belonged here at all?
```

### `B03` (`0:42–1:06` · `40` từ · `~16.2 s` @148 WPM · `VO avail=22 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ nhịp rõ con số `MACOV` và nét *dry wit* tỉnh queo ở `T09`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng nhẹ `1 s` trước `T09` để mắt đọc số trên `VF-07`.

**`T07`** -> `T07_narrator_b03_01.mp3`
```text
[conversational] Before sixty-five, American armor schools barely taught Vietnam, leaving early tanks parked behind.
```

**`T08`** -> `T08_narrator_b03_02.mp3`
```text
[observant] Then a nineteen sixty-seven survey rated terrain sixty-one percent workable dry, and forty-six wet — with organic support.
```

**`T09`** -> `T09_narrator_b03_03.mp3`
```text
[dryly] Fair enough... though the mud disagreed.
```

### `B04` (`1:06–1:34` · `50` từ · `~20.3 s` @148 WPM · `VO avail=27 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tôn trọng hoàn toàn chuyện từ vựng `adding machine` (`T12`), tuyệt đối không đọc với giọng giễu cợt.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nền vừa phải qua `VF-05` -> `VA-01` -> `VA-23`.

**`T10`** -> `T10_narrator_b04_01.mp3`
```text
[storytelling] Marine M-forty-eight tanks landed at Da Nang in nineteen sixty-five, followed by Army units.
```

**`T11`** -> `T11_narrator_b04_02.mp3`
```text
[conversational] In nineteen seventy-one, South Vietnam's Twentieth Armor converted to them.
```

**`T12`** -> `T12_narrator_b04_03.mp3`
```text
[measured] American records noted a genuine hurdle: Vietnamese had no ready term for its ballistic computer, briefly translating it as an adding machine.
```

### `B05` (`1:34–1:56` · `39` từ · `~15.8 s` @148 WPM · `VO avail=21 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhấn tự nhiên sự bất ngờ của mẫu `M41` đi qua hai phía.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Âm sắc gọn nhẹ chuyển qua `VA-06`, `VA-07`, `VA-08`.

**`T13`** -> `T13_narrator_b05_01.mp3`
```text
[conversational] Beside the heavy Pattons stood the lighter M-forty-one.
```

**`T14`** -> `T14_narrator_b05_02.mp3`
```text
[measured] South Vietnam fielded five squadrons by late nineteen sixty-five, from Saigon to Laos.
```

**`T15`** -> `T15_narrator_b05_03.mp3`
```text
[intrigued] Yet North Vietnamese units also captured an M-forty-one-A-one to train crews.
```

### `B06` (`1:56–2:20` · `37` từ · `~15.0 s` @148 WPM · `VO avail=22 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng kể mở rộng bất ngờ lịch sử `1959` (`T16–T18`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Đổi texture nhạc thoáng tinh tế cho nhánh Việt Nam.

**`T16`** -> `T16_narrator_b06_01.mp3`
```text
[engaging] North Vietnam didn't wait for American tanks to land.
```

**`T17`** -> `T17_narrator_b06_02.mp3`
```text
[measured] In October nineteen fifty-nine, it founded its first tank regiment, the Two-oh-Two.
```

**`T18`** -> `T18_narrator_b06_03.mp3`
```text
[observant] That was nearly six years before Marines landed their Pattons at Da Nang.
```

### `B07` (`2:20–2:50` · `55` từ · `~22.3 s` @148 WPM · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** `[STRICT NO-HUMOR ZONE]` — giữ `2 s` chuyển tông trung tính trước `T19`, đọc trang nghiêm thương vong Ấp Bắc (`T21`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ nhạc nền mỏng nhẹ, không gõ nhịp vui.

**`T19`** -> `T19_narrator_b07_01.mp3`
```text
[measured] Still, heavy tanks couldn't carry infantry across flooded rice fields.
```

**`T20`** -> `T20_narrator_b07_02.mp3`
```text
[conversational] That job fell to an aluminum carrier: the M-one-thirteen.
```

**`T21`** -> `T21_narrator_b07_03.mp3`
```text
[sober] At Ap Bac in early nineteen sixty-three, at least fourteen gunners were killed.
```

**`T22`** -> `T22_narrator_b07_04.mp3`
```text
[sober] So South Vietnamese regiments added forty-six armor shields — creating the design American units later called A-C-A-V.
```

### `B08` (`2:50–3:20` · `37` từ · `~15.0 s` @148 WPM · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tách hẳn sang niềm thán phục con người (`T23–T25`), không biến thành pha trò hay hướng dẫn sửa xe.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc dây nhẹ ấm lên ở `T25`.

**`T23`** -> `T23_narrator_b08_01.mp3`
```text
[observant] Shields weren't the only improvisation.
```

**`T24`** -> `T24_narrator_b08_02.mp3`
```text
[measured] Official American histories describe South Vietnamese mechanics between nineteen sixty-three and sixty-five maintaining over ninety percent readiness.
```

**`T25`** -> `T25_narrator_b08_03.mp3`
```text
[warmly] Without standard recovery trucks or spare shipments, field ingenuity kept broken metal moving.
```

### `B09` (`3:20–3:52` · `49` từ · `~19.9 s` @148 WPM · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ nhịp kể trân trọng câu chuyện `10/11` xe bên phía QĐNDVN (`T26–T28`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Tiếp mạch nhạc dây điềm đạm trên ảnh chi tiết `VA-19`.

**`T26`** -> `T26_narrator_b09_01.mp3`
```text
[storytelling] Years later, on a very different front in Laos, North Vietnamese crews faced their own mechanical wall.
```

**`T27`** -> `T27_narrator_b09_02.mp3`
```text
[measured] During the nineteen sixty-nine march, severe track and wheel failures crippled nearly the entire unit.
```

**`T28`** -> `T28_narrator_b09_03.mp3`
```text
[engaging] Yet Vietnamese armor accounts record crews and support trucks still getting ten of eleven tanks there.
```

### `B10` (`3:52–4:18` · `47` từ · `~19.1 s` @148 WPM · `VO avail=24 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Quay lại nét *deadpan* nhẹ về độ trễ `1964 -> 1973` ở `T32`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dừng ngắn `1 s` trước câu *Paperwork took a little longer.*

**`T29`** -> `T29_narrator_b10_01.mp3`
```text
[conversational] Not every carrier kept rolling, though.
```

**`T30`** -> `T30_narrator_b10_02.mp3`
```text
[observant] While the M-one-thirteen thrived, the newer M-one-fourteen scout vehicle bogged down climbing muddy banks.
```

**`T31`** -> `T31_narrator_b10_03.mp3`
```text
[measured] South Vietnam replaced theirs in nineteen sixty-four.
```

**`T32`** -> `T32_narrator_b10_04.mp3`
```text
[dryly] The American Army finally dropped it in nineteen seventy-three. Paperwork took a little longer.
```

### `B11` (`4:18–4:48` · `45` từ · `~18.2 s` @148 WPM · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** *Callback* gọn về `Ontos` rồi hạ hẳn giọng trước Huế `1968` (`T35–T36` `[NO-HUMOR ZONE]`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chuyển màu nhạc sang nghiêm túc khi vào `VA-11` Huế `2/1968`.

**`T33`** -> `T33_narrator_b11_01.mp3`
```text
[engaging] That returns us to our six-barreled curiosity.
```

**`T34`** -> `T34_narrator_b11_02.mp3`
```text
[conversational] Built for anti-tank battalions, Marines shrank Ontos units by late nineteen sixty-seven.
```

**`T35`** -> `T35_narrator_b11_03.mp3`
```text
[measured] Then came Hue in February nineteen sixty-eight.
```

**`T36`** -> `T36_narrator_b11_04.mp3`
```text
[sober] During intense street battles, Marine leaders counted on it to clear paths through masonry walls.
```

### `B12` (`4:48–5:22` · `51` từ · `~20.7 s` @148 WPM · `VO avail=32 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tò mò nghiêm túc dẫn vào ảnh `VA-14`, giữ khách quan `T39` và tôn trọng ở `T40`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** `0` nhịp nhạc đùa giỡn trên `VA-14`.

**`T37`** -> `T37_narrator_b12_01.mp3`
```text
[curious] Or look at this forty-five short-ton Marine landing tractor.
```

**`T38`** -> `T38_narrator_b12_02.mp3`
```text
[observant] Notice where those Marines are sitting? Right on the roof.
```

**`T39`** -> `T39_narrator_b12_03.mp3`
```text
[measured] A photograph alone can't prove each rider's motive.
```

**`T40`** -> `T40_narrator_b12_04.mp3`
```text
[sober] Yet Marine Brigadier General William Weise recalled troops avoided riding inside because fuel tanks ran beneath the floor in mine-heavy terrain.
```

### `B13` (`5:22–6:02` · `66` từ · `~26.8 s` @148 WPM · `VO avail=37 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tách hẳn châm biếm mua sắm `$300k` (`T42`) khỏi sự cố `15/2/1969` (`T43–T45`) qua `2 s` nghỉ trung tính.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Ngắt nhạc hài ở cuối `T42`; nền tĩnh trầm khi chuyển sang `VA-16/17` (`0` tiếng nổ giả).

**`T41`** -> `T41_narrator_b13_01.mp3`
```text
[conversational] Then there was the M-five-fifty-one Sheridan.
```

**`T42`** -> `T42_narrator_b13_02.mp3`
```text
[dryly] When commanders earlier saw it lacking main ammunition, one called it a three-hundred-thousand-dollar machine gun platform.
```

**`T43`** -> `T43_narrator_b13_03.mp3`
```text
[measured] That procurement joke ended fast in combat.
```

**`T44`** -> `T44_narrator_b13_04.mp3`
```text
[sober] On February fifteenth, nineteen sixty-nine, its first action triggered a devastating blast from combustible shell casings.
```

**`T45`** -> `T45_narrator_b13_05.mp3`
```text
[solemnly] Other crews later praised its canister firepower, yet that first shock shook unit confidence.
```

### `B14` (`6:02–6:40` · `63` từ · `~25.5 s` @148 WPM · `VO avail=36 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở rộng tự nhiên sang câu chuyện Làng Vây, ấm áp khi nhắc bà con Vân Kiều và rõ nét ở bằng chứng `CIA` (`T49`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Âm thanh giấy hồ sơ khẽ mở tại `SRC-622` (`1 s` dừng nhìn văn kiện).

**`T46`** -> `T46_narrator_b14_01.mp3`
```text
[storytelling] Meanwhile, heavy steel had already crossed from North Vietnam.
```

**`T47`** -> `T47_narrator_b14_02.mp3`
```text
[measured] In nineteen sixty-seven, Battalion One-Ninety-Eight drove twenty-two P-T-seventy-six tanks south.
```

**`T48`** -> `T48_narrator_b14_03.mp3`
```text
[warmly] Before Lang Vei in February nineteen sixty-eight, local Van Kieu villagers built bamboo rafts and carried shells across the Se Pon River.
```

**`T49`** -> `T49_narrator_b14_04.mp3`
```text
[intrigued] Weeks later, declassified C-I-A photo analysts spotted those tracks and three tanks.
```

### `B15` (`6:40–7:10` · `45` từ · `~18.2 s` @148 WPM · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** `[STRICT NO-HUMOR ZONE]` — bình tĩnh, tôn trọng `2` kíp Mỹ tử trận và lính tăng QĐNDVN tại Bến Hét.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc trầm giữ đều trên ảnh `VA-18`.

**`T50`** -> `T50_narrator_b15_01.mp3`
```text
[sober] A year later came Ben Het, March nineteen sixty-nine.
```

**`T51`** -> `T51_narrator_b15_02.mp3`
```text
[measured] People often call it the war's only tank-on-tank battle.
```

**`T52`** -> `T52_narrator_b15_03.mp3`
```text
[solemnly] Both American and Vietnamese records confirm losses on both sides, including two American tankers killed.
```

**`T53`** -> `T53_narrator_b15_04.mp3`
```text
[measured] It was only the sole clash involving American tanks.
```

### `B16` (`7:10–7:40` · `51` từ · `~20.7 s` @148 WPM · `VO avail=29 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Điềm đạm trình bày `K-63/BTR-50` và phản chứng mắc cạn Bến Hải `4/1972` (`[NO-HUMOR ZONE]`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nền vừa phải, rõ chuyển mốc `1971 -> 1972`.

**`T54`** -> `T54_narrator_b16_01.mp3`
```text
[conversational] After nineteen seventy-one, North Vietnam mechanized Regiment Two-oh-Two with Soviet B-T-R-fifty and Chinese K-sixty-three carriers.
```

**`T55`** -> `T55_narrator_b16_02.mp3`
```text
[observant] Like American designs, amphibious steel had real limits.
```

**`T56`** -> `T56_narrator_b16_03.mp3`
```text
[sober] Crossing the Ben Hai River in April nineteen seventy-two, many vehicles ran aground and suffered bombing in the open.
```

### `B17` (`7:40–8:09` · `42` từ · `~17.0 s` @148 WPM · `VO avail=27 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** `[NO-HUMOR ZONE]` — giữ chính xác biến thể và tổn thất hai phía ở Quảng Trị `1972`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dàn dây đều đặn không bi lụy hóa.

**`T57`** -> `T57_narrator_b17_01.mp3`
```text
[measured] Across Quang Tri that same spring, medium tanks collided.
```

**`T58`** -> `T58_narrator_b17_02.mp3`
```text
[storytelling] North Vietnam's thirty-six-ton T-fifty-four and T-fifty-five tanks met South Vietnamese M-forty-eight-A-threes.
```

**`T59`** -> `T59_narrator_b17_03.mp3`
```text
[sober] Both sides' records confirm steep losses — far from an infantry-only war.
```

### `B18` (`8:09–8:39` · `46` từ · `~18.6 s` @148 WPM · `VO avail=28 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Kể trang nhã các hiện vật `1975`, nhẹ nhàng dẫn về câu hỏi hậu cần (`T62`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** `0` nhạc chiến thắng; chuyển mượt sang âm sắc tò mò ấm của chặng kết.

**`T60`** -> `T60_narrator_b18_01.mp3`
```text
[measured] By nineteen seventy-five, North Vietnam concentrated over five hundred armored vehicles.
```

**`T61`** -> `T61_narrator_b18_02.mp3`
```text
[storytelling] On April thirtieth, tank Three-Ninety, tank Eight-Forty-Three, and carrier R-Fifteen reached Independence Palace in Saigon.
```

**`T62`** -> `T62_narrator_b18_03.mp3`
```text
[thoughtfully] Today they stand in museums, leaving one question: what actually kept hundreds of machines running?
```

### `B19` (`8:39–9:11` · `50` từ · `~20.3 s` @148 WPM · `VO avail=30 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** *Reprise* nhẹ nhàng, nhịp *callback* gọn sắc ở `T66` mà không cười lớn hay chế giễu người lính.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif mở đầu quay lại êm nhẹ, chừa nửa nhịp trước `T66`.

**`T63`** -> `T63_narrator_b19_01.mp3`
```text
[conversational] Even America's vast supply chain only met fifty to sixty percent of armor spare demands.
```

**`T64`** -> `T64_narrator_b19_02.mp3`
```text
[engaging] Mechanics filled the rest by stripping wrecks and scrounging Saigon depots.
```

**`T65`** -> `T65_narrator_b19_03.mp3`
```text
[observant] And after the war, auditors opened twenty-six acres of containers in Okinawa lacking inventory lists.
```

**`T66`** -> `T66_narrator_b19_04.mp3`
```text
[dryly] The parts were there. The inventory was not.
```

### `B20` (`9:11–9:39` · `38` từ · `~15.4 s` @148 WPM · `VO avail=25 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tắt hẳn chất hài; ấm áp, điềm tĩnh và có dư âm trên khung hình cuối (`T67–T69`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Dàn dây mộc ấm, giữ `3.0 s` cuối lặng lời trên ảnh bảo tàng.

**`T67`** -> `T67_narrator_b20_01.mp3`
```text
[reflective] In the end, steel never crossed Vietnam by itself.
```

**`T68`** -> `T68_narrator_b20_02.mp3`
```text
[warmly] From mud-caked American Pattons to mechanics on both Vietnamese sides, human grit kept metal moving.
```

**`T69`** -> `T69_narrator_b20_03.mp3`
```text
[warmly] A tank looks impressive in a museum. Keeping it alive is another story.
```

### `B21` (`9:39–9:50` · `0` từ · `VO=N/A`, `11 s` `Selected Sources`)
- **Chỉ dẫn:** Beat không lời (`VO=N/A`) dành `11 s` đọc bảng **`Selected Sources`**.

### `B22` (`9:50–10:05` · `12` từ · `~4.9 s` @148 WPM · `VO avail=9 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Câu mời ngắn tự nhiên nối sang `EP-01` trên End Screen.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc kết giảm dần sạch về `-inf` ở `4 s` cuối.

**`T70`** -> `T70_narrator_b22_01.mp3`
```text
[warmly] Next, see what infantry carried beside this armor in our Weapons episode.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | **`~377.4 s` VO tính toán** (`931` từ đọc @ `148 WPM effective`) + `55.0 s non_vo` = **`~432.4 s` (`~7:12.4`)** | Nằm dưới trần nháp `1,019` từ của `long/04 v1.1` (`0` beat vượt trần). |
| Giọng đúng cấu hình (`Đã gen & đo`) | **`384.08 s` / `6:24.08` (`70/70` file · `7.08 MiB`)** | Đã tạo bằng ElevenLabs `Chuck Miller · eleven_v4` (`HIGUfNOdjuWQwwapnTRW`, Flow `DCbKnfPIriImk2z2nHZM`, được Owner duyệt `2026-12-15`) tại `assets/audio/`. Tổng VO đo thật theo từng beat: `B01=13.52s`, `B02=13.28s`, `B03=18.08s`, `B04=20.16s`, `B05=15.12s`, `B06=13.76s`, `B07=22.32s`, `B08=17.76s`, `B09=19.44s`, `B10=19.12s`, `B11=18.64s`, `B12=19.04s`, `B13=28.32s`, `B14=26.40s`, `B15=19.12s`, `B16=20.24s`, `B17=17.44s`, `B18=21.36s`, `B19=20.24s`, `B20=16.00s`, `B21=0.00s (N/A)`, `B22=4.72s`. |
| Kiểm tra kỹ thuật âm thanh | **PASS (`0` lỗi · `0` outlier ZCR)** | `ffprobe / ffmpeg -v error`: `0` lỗi giải mã (`44100 Hz mono`); `volumedetect`: `mean_volume` `[-27.9, -21.9] dB`, `max_volume` `[-13.3, -3.2] dB`; `0.5s` ZCR toàn tập `82` file cao nhất `0.4559` (`T49_narrator_b14_04.mp3`, `outliers=[]`). |
| Nghe kiểm tra trên timeline | Đã kiểm `60–90 s` ở Tầng 6 & kiểm toàn bài `1x` ở Tầng 8 | Căn `timeline.json` (`VP-042_en`) trực tiếp theo `384.08 s` VO thật + khoảng nghỉ tự nhiên/nhịp lặng (`0` *retime* ép giọng, `0` độn cảnh tĩnh). |

**Bàn giao Tầng 6 (`VP-042_en`):** `70/70` tệp `T01..T70` đã có sẵn tại [`../../assets/audio/`](../../assets/audio/) để gắn trực tiếp vào `timeline.json` của `long/06_VISUAL_STORYBOARD.md`.
