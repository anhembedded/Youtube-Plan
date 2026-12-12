# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟡 Draft — đã tái kiểm dossier (`VA-47..50`, bỏ ảnh nhân danh `Le Van Ninh`), `reverse-sync 04 v1.1` (`10:54`) & parity `1:1`; chờ bàn đọc `1x` có nhạc tạm và Owner TTS. `1,309` đơn vị lời, `95` câu, cửa sổ `10:54` (candidate).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.1` tái xác minh `2026-12-12`)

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
| **Tốc độ đọc tham chiếu (Speed / WPM)** | `0.95 – 1.0` (`148 WPM` `basis=effective`, vùng chuẩn `130–155 WPM`) | Giữ độ rõ thuật ngữ kỹ thuật lịch sử cho khán giả quốc tế (`ESL-friendly`), tự nhiên hơn ở đoạn đối sánh và lắng sâu ở `B09`, `B17`. |
| **Sắc thái biểu cảm** | Tò mò sáng rõ, trò chuyện có tiết chế (`B01–08, B10–20, B22`); trầm nghiêm túc tại `B09` (hậu quả) & `B17` (con người/lao động); `B21` chuyển nhẹ sang tổng kết. | Giữ đúng tinh thần *Illustrated Field Guide*: tuyệt đối không lên gân trailer, không đọc danh mục, không hóm hỉnh trên thương vong. |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz`, chuẩn đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

Giữ nguyên chữ lịch sử trong phụ đề/đồ họa; phần TTS dùng dạng đã viết trong bảng. Những từ đã bỏ khỏi narration không cần pickup. Cấu hình voice, engine, speed và audio targets giữ nguyên từ v1.0.

| Tên gốc | Dạng đọc TTS | Kiểm nghe |
| :--- | :--- | :--- |
| M14 / M16 / AR-15 | M-fourteen / M-sixteen / A-R-fifteen | Tên đọc tự nhiên, không dồn nhanh. |
| SKS / AK-47 / RPD | S-K-S / A-K-forty-seven / R-P-D | Tách chữ cái. |
| M79 / M60 | M-seventy-nine / M-sixty | Nhấn vừa đủ khi reveal tên. |
| PPSh-41 / K-50M / Z1 | P-P-Sh-forty-one / K-fifty-M / Z-One | pee-pee-esh; kay fifty em; zee one. |
| M48 / M113 / B40 / B41 / M72 | M-forty-eight / M-one-thirteen / B-forty / B-forty-one / M-seventy-two | Tên riêng rõ, không đọc kiểu danh mục. |
| Quang Tri / Bien Hoa / Hanoi / Saigon | Quang Tri / Bien Hoa / Hanoi / Saigon | Giữ text sạch cho tên địa danh Việt theo phát âm chuẩn kênh (`Le Van Ninh` đã bỏ khỏi `B14` trong đợt tái kiểm `v1.1` trước TTS do thiếu ảnh `PD/CC`). |
| M102 / M107 / M-46 | M-one-oh-two / M-one-oh-seven / M-forty-six | Đọc oh tự nhiên. |
| B-52 / S-75 / SAM-2 / Duxford | B-fifty-two / S-seventy-five / SAM-two / Duxford | SAM đọc /sæm/, Duxford /ˈdʌksfərd/. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

Không audio tags chưa kiểm; mỗi câu một file, không retime để ép khung. Bàn đọc theo cụm ý và musical phrase, giữ liên tục cảm xúc giữa các câu. Các khoảng dự kiến nằm ngoài text.

| Beat | Hold trước lời | Cơ hội diễn xuất / dựng |
| :--- | :--- | :--- |
| B01 | 0.5s | Mở bằng một pickup nhạc khám phá và hai điểm nhấn hình, không tiếng nổ. VO vào gần như ngay; nhạc đưa liền sang B02. |
| B04 | 0.5s | Match cut từ hình cũ sang ảnh VA-04, nhạc đổi màu nhẹ, không reset cả bài. |
| B08 | 0.8s | Bỏ nhịp lật trang. Cho khoảng nhạc thưa và texture phòng triển lãm, hình ảnh đứng độc lập một nhịp. |
| B10 | 1s | Motif mới thưa, có khoảng quan sát ngắn; không dùng stinger giật gân. |
| B14 | 0.5s | Nhạc hạ nhẹ trên ảnh con người, không dùng hit để nhấn khí tài. Dùng nhịp thở ngắn trước B15. |
| B17 | 1.5s | 1.5s quan sát trước lời. Nhạc thưa, ambience trung tính; không hiệu ứng cầu nâng hoặc giả âm hiện trường. |
| B23 | 25s phi thoại | 10s nguồn, 15s End Screen, nhạc resolve. |

## 3b. Danh mục Một tệp mỗi câu (`D-212`)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | A rifle from the Second World War era. | `T01_narrator_b01_01.mp3` |
| `T02` | `B01` | Narrator | A bomber built for the nuclear age. | `T02_narrator_b01_02.mp3` |
| `T03` | `B01` | Narrator | Both belong in the story of Vietnam. | `T03_narrator_b01_03.mp3` |
| `T04` | `B01` | Narrator | And between them is an arsenal that is far more varied than its most famous images suggest. | `T04_narrator_b01_04.mp3` |
| `T05` | `B01` | Narrator | Here is how that collection came together. | `T05_narrator_b01_05.mp3` |
| `T06` | `B02` | Narrator | These two rifles share a museum display, but they look as if they come from different decades. | `T06_narrator_b02_01.mp3` |
| `T07` | `B02` | Narrator | The M-fourteen has the familiar look of a wooden-stock military rifle. | `T07_narrator_b02_02.mp3` |
| `T08` | `B02` | Narrator | The black rifle beside it belongs to a newer generation. | `T08_narrator_b02_03.mp3` |
| `T09` | `B02` | Narrator | In nineteen sixty-two, American researchers tested the early A-R-fifteen in Vietnam. | `T09_narrator_b02_04.mp3` |
| `T10` | `B02` | Narrator | South Vietnamese soldiers were part of that early story, not simply recipients of equipment chosen elsewhere. | `T10_narrator_b02_05.mp3` |
| `T11` | `B03` | Narrator | A modern appearance, however, is no guarantee of a smooth introduction. | `T11_narrator_b03_01.mp3` |
| `T12` | `B03` | Narrator | By nineteen sixty-seven, problems with the M-sixteen had reached a congressional inquiry. | `T12_narrator_b03_02.mp3` |
| `T13` | `B03` | Narrator | Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. | `T13_narrator_b03_03.mp3` |
| `T14` | `B03` | Narrator | That is one group of soldiers, not a statistic for the entire war. | `T14_narrator_b03_04.mp3` |
| `T15` | `B03` | Narrator | The rifle was subsequently revised, while the older M-fourteen remained in service in a different role. | `T15_narrator_b03_05.mp3` |
| `T16` | `B03` | Narrator | New equipment did not simply erase the old. | `T16_narrator_b03_06.mp3` |
| `T17` | `B04` | Narrator | Now turn to this archival photograph from the other side of the war. | `T17_narrator_b04_01.mp3` |
| `T18` | `B04` | Narrator | The rifle is not the Kalashnikov you might expect. | `T18_narrator_b04_02.mp3` |
| `T19` | `B04` | Narrator | It is an S-K-S, a Soviet-designed carbine also produced in China. | `T19_narrator_b04_03.mp3` |
| `T20` | `B04` | Narrator | Its appearance in wartime photographs is a reminder that the Vietnamese arsenal had more than one familiar silhouette. | `T20_narrator_b04_04.mp3` |
| `T21` | `B05` | Narrator | The A-K-forty-seven and its Chinese relatives are among the better-known images of the war. | `T21_narrator_b05_01.mp3` |
| `T22` | `B05` | Narrator | But the S-K-S belongs in the collection too. | `T22_narrator_b05_02.mp3` |
| `T23` | `B05` | Narrator | The records we have do not establish exactly how common each was in every year. | `T23_narrator_b05_03.mp3` |
| `T24` | `B05` | Narrator | So the useful picture is not a neat before-and-after chart, but several families of equipment existing alongside one another. | `T24_narrator_b05_04.mp3` |
| `T25` | `B06` | Narrator | At first glance, this one looks remarkably like something from a hunting display. | `T25_narrator_b06_01.mp3` |
| `T26` | `B06` | Narrator | It is actually the M-seventy-nine, an American grenade launcher. | `T26_narrator_b06_02.mp3` |
| `T27` | `B06` | Narrator | It was introduced around the beginning of the nineteen sixties and became a familiar piece of Vietnam-era equipment. | `T27_narrator_b06_03.mp3` |
| `T28` | `B06` | Narrator | A good reminder that the shape of an object does not always tell you its history. | `T28_narrator_b06_04.mp3` |
| `T29` | `B07` | Narrator | The collection gets broader when we move beyond individual rifles. | `T29_narrator_b07_01.mp3` |
| `T30` | `B07` | Narrator | American photographs repeatedly show the M-sixty machine gun in different military settings. | `T30_narrator_b07_02.mp3` |
| `T31` | `B07` | Narrator | The Soviet-designed R-P-D appears in records of the opposing forces. | `T31_narrator_b07_03.mp3` |
| `T32` | `B07` | Narrator | They belong to the same broad category, but each has its own history of production and adoption. | `T32_narrator_b07_04.mp3` |
| `T33` | `B08` | Narrator | This photograph from nineteen sixty-eight makes the collection much less tidy. | `T33_narrator_b08_01.mp3` |
| `T34` | `B08` | Narrator | It shows captured equipment from different origins and generations gathered in one place. | `T34_narrator_b08_02.mp3` |
| `T35` | `B08` | Narrator | An arsenal on paper can be sorted into clean columns. | `T35_narrator_b08_03.mp3` |
| `T36` | `B08` | Narrator | A photograph like this is a useful reminder of how complicated the historical record can be. | `T36_narrator_b08_04.mp3` |
| `T37` | `B09` | Narrator | Not everything in this arsenal belongs in a rifle display. | `T37_narrator_b09_01.mp3` |
| `T38` | `B09` | Narrator | Mines and other explosive hazards formed another part of the war. | `T38_narrator_b09_02.mp3` |
| `T39` | `B09` | Narrator | Military records describe the damage they caused to vehicles and the people caught around them. | `T39_narrator_b09_03.mp3` |
| `T40` | `B09` | Narrator | Here, the human consequences matter more than the appearance of the objects. | `T40_narrator_b09_04.mp3` |
| `T41` | `B10` | Narrator | There is one smaller object in the collection that deserves a closer look. | `T41_narrator_b10_01.mp3` |
| `T42` | `B10` | Narrator | The first silhouette belongs to a Soviet design from the Second World War. | `T42_narrator_b10_02.mp3` |
| `T43` | `B10` | Narrator | The second is a Vietnamese weapon known as the K-fifty-M. | `T43_narrator_b10_03.mp3` |
| `T44` | `B10` | Narrator | Its story begins well outside Vietnam. | `T44_narrator_b10_04.mp3` |
| `T45` | `B11` | Narrator | The story starts with the Soviet P-P-Sh-forty-one. | `T45_narrator_b11_01.mp3` |
| `T46` | `B11` | Narrator | China later produced a related model known as the Type Fifty. | `T46_narrator_b11_02.mp3` |
| `T47` | `B11` | Narrator | That design reached Vietnam, where the Z-One workshop became part of the story in nineteen sixty-two. | `T47_narrator_b11_03.mp3` |
| `T48` | `B11` | Narrator | The historical records also describe an influence from a French design. | `T48_narrator_b11_04.mp3` |
| `T49` | `B11` | Narrator | Soviet, Chinese, French and Vietnamese history, all connected through one object. | `T49_narrator_b11_05.mp3` |
| `T50` | `B11` | Narrator | Quite a family tree for something that fits inside a museum case. | `T50_narrator_b11_06.mp3` |
| `T51` | `B12` | Narrator | A postwar American intelligence guide also documents the K-fifty-M. | `T51_narrator_b12_01.mp3` |
| `T52` | `B12` | Narrator | We can trace its historical connections, even if the available records leave workshop production totals uncertain. | `T52_narrator_b12_02.mp3` |
| `T53` | `B12` | Narrator | That is what makes the surviving example interesting: a small piece of a much larger international history. | `T53_narrator_b12_03.mp3` |
| `T54` | `B13` | Narrator | Step away from the display cases and the scale of the collection changes completely. | `T54_narrator_b13_01.mp3` |
| `T55` | `B13` | Narrator | American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. | `T55_narrator_b13_02.mp3` |
| `T56` | `B13` | Narrator | Armored carriers also became familiar in photographs of American and South Vietnamese forces. | `T56_narrator_b13_03.mp3` |
| `T57` | `B13` | Narrator | The history of the M-one-thirteen includes South Vietnamese experience as well as American developments. | `T57_narrator_b13_04.mp3` |
| `T58` | `B13` | Narrator | North Vietnamese tanks became part of the picture as the war expanded. | `T58_narrator_b13_05.mp3` |
| `T59` | `B14` | Narrator | There is a small piece of this larger history on a museum wall in Hanoi. | `T59_narrator_b14_01.mp3` |
| `T60` | `B14` | Narrator | Two anti-tank weapons are displayed together: the B-forty and the B-forty-one. | `T60_narrator_b14_02.mp3` |
| `T61` | `B14` | Narrator | Vietnamese military records place the B-forty-one in fierce fighting at Quang Tri in nineteen seventy-two. | `T61_narrator_b14_03.mp3` |
| `T62` | `B14` | Narrator | Archival photographs of captured launchers also anchor these museum pieces in the wartime record. | `T62_narrator_b14_04.mp3` |
| `T63` | `B15` | Narrator | American and South Vietnamese records also feature the M-seventy-two, another anti-tank weapon. | `T63_narrator_b15_01.mp3` |
| `T64` | `B15` | Narrator | The examples belong to different forces, yet all are part of the history of armored warfare in Vietnam. | `T64_narrator_b15_02.mp3` |
| `T65` | `B15` | Narrator | The next part of the collection takes us from vehicles to the much larger infrastructure behind an army. | `T65_narrator_b15_03.mp3` |
| `T66` | `B16` | Narrator | Artillery has a history that stretches far beyond the gun itself. | `T66_narrator_b16_01.mp3` |
| `T67` | `B16` | Narrator | American forces brought older howitzer designs into Vietnam, including equipment with roots in the Second World War. | `T67_narrator_b16_02.mp3` |
| `T68` | `B16` | Narrator | A newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. | `T68_narrator_b16_03.mp3` |
| `T69` | `B16` | Narrator | The photographs and records tell a story of transport, manufacturing and the work required to sustain a modern army. | `T69_narrator_b16_04.mp3` |
| `T70` | `B17` | Narrator | This photograph from Bien Hoa in nineteen sixty-nine is worth a moment. | `T70_narrator_b17_01.mp3` |
| `T71` | `B17` | Narrator | The men beside the enormous artillery equipment give us a sense of its physical scale. | `T71_narrator_b17_02.mp3` |
| `T72` | `B17` | Narrator | The object belongs to the history of the M-one-oh-seven self-propelled gun. | `T72_narrator_b17_03.mp3` |
| `T73` | `B17` | Narrator | But the image is also a record of work: the people and facilities needed to keep that equipment in service. | `T73_narrator_b17_04.mp3` |
| `T74` | `B17` | Narrator | A museum label can give us a name. | `T74_narrator_b17_05.mp3` |
| `T75` | `B17` | Narrator | This photograph gives us a human perspective. | `T75_narrator_b17_06.mp3` |
| `T76` | `B18` | Narrator | North Vietnam had its own heavy artillery, including the Soviet-designed M-forty-six. | `T76_narrator_b18_01.mp3` |
| `T77` | `B18` | Narrator | The museum example in Hanoi is another reminder of the international origins of the collection. | `T77_narrator_b18_02.mp3` |
| `T78` | `B18` | Narrator | Vietnamese records place this type of artillery in the fighting of the late sixties and in the final phase of the war. | `T78_narrator_b18_03.mp3` |
| `T79` | `B18` | Narrator | By then, the gallery has taken us from individual equipment to machines on an industrial scale. | `T79_narrator_b18_04.mp3` |
| `T80` | `B19` | Narrator | And then there is the helicopter, one of the most familiar images of the Vietnam War. | `T80_narrator_b19_01.mp3` |
| `T81` | `B19` | Narrator | American helicopter transports were already arriving in Saigon in nineteen sixty-one. | `T81_narrator_b19_02.mp3` |
| `T82` | `B19` | Narrator | The Huey later became a familiar sight, and the Cobra joined the aircraft collection in nineteen sixty-seven. | `T82_narrator_b19_03.mp3` |
| `T83` | `B19` | Narrator | Even this one category contains several generations and quite different types of aircraft. | `T83_narrator_b19_04.mp3` |
| `T84` | `B20` | Narrator | The enormous aircraft at Duxford belongs to a very different kind of military history. | `T84_narrator_b20_01.mp3` |
| `T85` | `B20` | Narrator | The B-fifty-two was originally built for nuclear deterrence. | `T85_narrator_b20_02.mp3` |
| `T86` | `B20` | Narrator | In nineteen sixty-five, it began a new chapter in conventional bombing over Southeast Asia. | `T86_narrator_b20_03.mp3` |
| `T87` | `B20` | Narrator | North Vietnam, meanwhile, introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. | `T87_narrator_b20_04.mp3` |
| `T88` | `B20` | Narrator | The museum collection now includes machines that reflect the wider Cold War as well as Vietnam itself. | `T88_narrator_b20_05.mp3` |
| `T89` | `B21` | Narrator | By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. | `T89_narrator_b21_01.mp3` |
| `T90` | `B21` | Narrator | The records of that period differ, and the details deserve a closer look than a single comparison can give them. | `T90_narrator_b21_02.mp3` |
| `T91` | `B21` | Narrator | For this collection, the important thing is the historical context in which these very different machines appeared. | `T91_narrator_b21_03.mp3` |
| `T92` | `B22` | Narrator | A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. | `T92_narrator_b22_01.mp3` |
| `T93` | `B22` | Narrator | They all belong in the same history. | `T93_narrator_b22_02.mp3` |
| `T94` | `B22` | Narrator | The Vietnam War never had just one generation of military equipment. | `T94_narrator_b22_03.mp3` |
| `T95` | `B22` | Narrator | And once you notice that, those familiar old photographs start to look a little different. | `T95_narrator_b22_04.mp3` |

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` — AA-22)

### `B01` (`0:00 – 0:22` · `46` đơn vị lời ≈ `18.6s` · `VO avail=21.5s`)
```text
A rifle from the Second World War era. A bomber built for the nuclear age. Both belong in the story of Vietnam. And between them is an arsenal that is far more varied than its most famous images suggest. Here is how that collection came together.
```

### `B02` (`0:22 – 0:55` · `70` đơn vị lời ≈ `28.4s` · `VO avail=33s`)
```text
These two rifles share a museum display, but they look as if they come from different decades. The M-fourteen has the familiar look of a wooden-stock military rifle. The black rifle beside it belongs to a newer generation. In nineteen sixty-two, American researchers tested the early A-R-fifteen in Vietnam. South Vietnamese soldiers were part of that early story, not simply recipients of equipment chosen elsewhere.
```

### `B03` (`0:55 – 1:30` · `74` đơn vị lời ≈ `30.0s` · `VO avail=35s`)
```text
A modern appearance, however, is no guarantee of a smooth introduction. By nineteen sixty-seven, problems with the M-sixteen had reached a congressional inquiry. Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. That is one group of soldiers, not a statistic for the entire war. The rifle was subsequently revised, while the older M-fourteen remained in service in a different role. New equipment did not simply erase the old.
```

### `B04` (`1:30 – 1:56` · `54` đơn vị lời ≈ `21.9s` · `VO avail=25.5s`)
```text
Now turn to this archival photograph from the other side of the war. The rifle is not the Kalashnikov you might expect. It is an S-K-S, a Soviet-designed carbine also produced in China. Its appearance in wartime photographs is a reminder that the Vietnamese arsenal had more than one familiar silhouette.
```

### `B05` (`1:56 – 2:25` · `64` đơn vị lời ≈ `25.9s` · `VO avail=29s`)
```text
The A-K-forty-seven and its Chinese relatives are among the better-known images of the war. But the S-K-S belongs in the collection too. The records we have do not establish exactly how common each was in every year. So the useful picture is not a neat before-and-after chart, but several families of equipment existing alongside one another.
```

### `B06` (`2:25 – 2:52` · `59` đơn vị lời ≈ `23.9s` · `VO avail=27s`)
```text
At first glance, this one looks remarkably like something from a hunting display. It is actually the M-seventy-nine, an American grenade launcher. It was introduced around the beginning of the nineteen sixties and became a familiar piece of Vietnam-era equipment. A good reminder that the shape of an object does not always tell you its history.
```

### `B07` (`2:52 – 3:18` · `53` đơn vị lời ≈ `21.5s` · `VO avail=26s`)
```text
The collection gets broader when we move beyond individual rifles. American photographs repeatedly show the M-sixty machine gun in different military settings. The Soviet-designed R-P-D appears in records of the opposing forces. They belong to the same broad category, but each has its own history of production and adoption.
```

### `B08` (`3:18 – 3:44` · `51` đơn vị lời ≈ `20.7s` · `VO avail=25.2s`)
```text
This photograph from nineteen sixty-eight makes the collection much less tidy. It shows captured equipment from different origins and generations gathered in one place. An arsenal on paper can be sorted into clean columns. A photograph like this is a useful reminder of how complicated the historical record can be.
```

### `B09` (`3:44 – 4:08` · `48` đơn vị lời ≈ `19.5s` · `VO avail=24s`)
```text
Not everything in this arsenal belongs in a rifle display. Mines and other explosive hazards formed another part of the war. Military records describe the damage they caused to vehicles and the people caught around them. Here, the human consequences matter more than the appearance of the objects.
```

### `B10` (`4:08 – 4:30` · `44` đơn vị lời ≈ `17.8s` · `VO avail=21s`)
```text
There is one smaller object in the collection that deserves a closer look. The first silhouette belongs to a Soviet design from the Second World War. The second is a Vietnamese weapon known as the K-fifty-M. Its story begins well outside Vietnam.
```

### `B11` (`4:30 – 5:05` · `74` đơn vị lời ≈ `30.0s` · `VO avail=35s`)
```text
The story starts with the Soviet P-P-Sh-forty-one. China later produced a related model known as the Type Fifty. That design reached Vietnam, where the Z-One workshop became part of the story in nineteen sixty-two. The historical records also describe an influence from a French design. Soviet, Chinese, French and Vietnamese history, all connected through one object. Quite a family tree for something that fits inside a museum case.
```

### `B12` (`5:05 – 5:27` · `44` đơn vị lời ≈ `17.8s` · `VO avail=22s`)
```text
A postwar American intelligence guide also documents the K-fifty-M. We can trace its historical connections, even if the available records leave workshop production totals uncertain. That is what makes the surviving example interesting: a small piece of a much larger international history.
```

### `B13` (`5:27 – 6:00` · `68` đơn vị lời ≈ `27.6s` · `VO avail=33s`)
```text
Step away from the display cases and the scale of the collection changes completely. American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. Armored carriers also became familiar in photographs of American and South Vietnamese forces. The history of the M-one-thirteen includes South Vietnamese experience as well as American developments. North Vietnamese tanks became part of the picture as the war expanded.
```

### `B14` (`6:00 – 6:30` · `62` đơn vị lời ≈ `25.1s` · `VO avail=29.5s`)
```text
There is a small piece of this larger history on a museum wall in Hanoi. Two anti-tank weapons are displayed together: the B-forty and the B-forty-one. Vietnamese military records place the B-forty-one in fierce fighting at Quang Tri in nineteen seventy-two. Archival photographs of captured launchers also anchor these museum pieces in the wartime record.
```

### `B15` (`6:30 – 6:53` · `51` đơn vị lời ≈ `20.7s` · `VO avail=23s`)
```text
American and South Vietnamese records also feature the M-seventy-two, another anti-tank weapon. The examples belong to different forces, yet all are part of the history of armored warfare in Vietnam. The next part of the collection takes us from vehicles to the much larger infrastructure behind an army.
```

### `B16` (`6:53 – 7:23` · `62` đơn vị lời ≈ `25.1s` · `VO avail=30s`)
```text
Artillery has a history that stretches far beyond the gun itself. American forces brought older howitzer designs into Vietnam, including equipment with roots in the Second World War. A newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. The photographs and records tell a story of transport, manufacturing and the work required to sustain a modern army.
```

### `B17` (`7:23 – 8:02` · `78` đơn vị lời ≈ `31.6s` · `VO avail=37.5s`)
```text
This photograph from Bien Hoa in nineteen sixty-nine is worth a moment. The men beside the enormous artillery equipment give us a sense of its physical scale. The object belongs to the history of the M-one-oh-seven self-propelled gun. But the image is also a record of work: the people and facilities needed to keep that equipment in service. A museum label can give us a name. This photograph gives us a human perspective.
```

### `B18` (`8:02 – 8:33` · `67` đơn vị lời ≈ `27.2s` · `VO avail=31s`)
```text
North Vietnam had its own heavy artillery, including the Soviet-designed M-forty-six. The museum example in Hanoi is another reminder of the international origins of the collection. Vietnamese records place this type of artillery in the fighting of the late sixties and in the final phase of the war. By then, the gallery has taken us from individual equipment to machines on an industrial scale.
```

### `B19` (`8:33 – 9:01` · `59` đơn vị lời ≈ `23.9s` · `VO avail=28s`)
```text
And then there is the helicopter, one of the most familiar images of the Vietnam War. American helicopter transports were already arriving in Saigon in nineteen sixty-one. The Huey later became a familiar sight, and the Cobra joined the aircraft collection in nineteen sixty-seven. Even this one category contains several generations and quite different types of aircraft.
```

### `B20` (`9:01 – 9:37` · `76` đơn vị lời ≈ `30.8s` · `VO avail=36s`)
```text
The enormous aircraft at Duxford belongs to a very different kind of military history. The B-fifty-two was originally built for nuclear deterrence. In nineteen sixty-five, it began a new chapter in conventional bombing over Southeast Asia. North Vietnam, meanwhile, introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. The museum collection now includes machines that reflect the wider Cold War as well as Vietnam itself.
```

### `B21` (`9:37 – 10:02` · `54` đơn vị lời ≈ `21.9s` · `VO avail=25s`)
```text
By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. The records of that period differ, and the details deserve a closer look than a single comparison can give them. For this collection, the important thing is the historical context in which these very different machines appeared.
```

### `B22` (`10:02 – 10:29` · `51` đơn vị lời ≈ `20.7s` · `VO avail=27s`)
```text
A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. They all belong in the same history. The Vietnam War never had just one generation of military equipment. And once you notice that, those familiar old photographs start to look a little different.
```

B23 (`10:29 – 10:54`): VO=N/A.

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả |
| :--- | :--- |
| Calculated | 1309 đơn vị lời / 95 câu, khoảng 530.7s @148 WPM; 4.8s hold trước lời, 25s cuối phi thoại, 93.5s còn lại cho nhịp hình/nhạc. Tổng cửa sổ ứng viên 10:54. |
| Proxy voice | Unmeasured — chỉ dùng WPM tham chiếu cũ. |
| Configured voice | Pending Owner TTS. |
| Listening review | Pending; nghe cả câu riêng và mạch nối chương ở 1x. |

**Bàn giao:** Đã đối khớp `long/04 v1.1` (`10:54`) & tái kiểm dossier/manifest (`46` tệp). Giữ nguyên quy tắc không `retime` giọng vừa timecode — sau khi Owner chạy bàn đọc `1x` có nhạc tạm & sinh audio take thật, đồng bộ `06_STORYBOARD` và `timeline.json` theo thời lượng đo thực tế rồi mới chốt `🟢 Pass (QG-5)`. Không tự ghi `QG-5 PASS`.
