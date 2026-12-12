# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟡 Draft — đã nhập `VO_HANDOFF` `v1.2`, tái tạo `94` tệp `D-212`, đối chiếu dossier & `reverse-sync 04 v1.2`; chờ bàn đọc `1x` với nhạc tạm và Owner TTS. `1,140` đơn vị lời, `94` câu, cửa sổ `9:53` (`~462.2s` VO @ `148 WPM`).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.2`, tái xác minh `2026-12-12`)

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
| **Sắc thái biểu cảm** | Tò mò sáng rõ, trò chuyện có tiết chế (`B01–08, B10–20, B22`); trầm nghiêm túc tại `B09` (hậu quả) & `B17` (con người/lao động); `B21` là câu nối ngắn dẫn sang callback `B22`. | Giữ đúng tinh thần *Illustrated Field Guide*: tuyệt đối không lên gân trailer, không đọc danh mục, không hóm hỉnh trên thương vong. |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz`, chuẩn đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

Giữ nguyên chữ lịch sử trong phụ đề/đồ họa; phần TTS dùng dạng đã viết trong bảng. Giữ nguyên cấu hình `Chuck Miller`, `ElevenLabs`, `148 WPM` và audio targets hiện hành; đã bổ sung `MAT-49`, `PT-76` và `H-21` được đưa lại trong `v1.2`.

| Tên gốc | Dạng đọc TTS | Kiểm nghe |
| :--- | :--- | :--- |
| M14 / M16 / AR-15 | M-fourteen / M-sixteen / A-R-fifteen | Tên đọc tự nhiên, không dồn nhanh. |
| SKS / AK-47 / RPD | S-K-S / A-K-forty-seven / R-P-D | Tách chữ cái. |
| M79 / M60 | M-seventy-nine / M-sixty | Nhấn vừa đủ khi reveal tên. |
| PPSh-41 / K-50M / Z1 / MAT-49 | P-P-Sh-forty-one / K-fifty-M / Z-One / M-A-T-forty-nine | pee-pee-esh; kay fifty em; zee one; em ay tee forty-nine. |
| M48 / M113 / PT-76 / T-54 | M-forty-eight / M-one-thirteen / P-T-seventy-six / T-fifty-four | Nhấn rõ từng mã xe bọc thép/xe tăng, giữ mạch câu tự nhiên. |
| B40 / B41 / M72 | B-forty / B-forty-one / M-seventy-two | Tên riêng rõ, không đọc kiểu danh mục. |
| Quang Tri / Bien Hoa / Hanoi / Saigon | Quang Tri / Bien Hoa / Hanoi / Saigon | Giữ text sạch cho tên địa danh Việt theo phát âm chuẩn kênh (`Le Van Ninh` đã bỏ trước TTS do thiếu ảnh `PD/CC`). |
| M102 / M107 / M-46 | M-one-oh-two / M-one-oh-seven / M-forty-six | Đọc oh tự nhiên. |
| H-21 / Huey / Cobra | H-twenty-one / Huey / Cobra | Tách `H-twenty-one` rõ ràng, không lướt nhanh sang `nineteen sixty-one`. |
| B-52 / S-75 / SAM-2 | B-fifty-two / S-seventy-five / SAM-two | SAM đọc `/sæm/`, dứt câu rõ ở `B21`. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

Không audio tags chưa kiểm; mỗi câu một file, không retime để ép khung. Bàn đọc theo cụm ý và musical phrase, giữ liên tục cảm xúc giữa các câu. Các khoảng dự kiến nằm ngoài text.

| Beat | Hold trước lời | Cơ hội diễn xuất / dựng |
| :--- | :--- | :--- |
| B01 | 0.5s | Mở bằng pickup nhạc khám phá và hai điểm nhấn hình, không tiếng nổ. VO vào gần như ngay; nhạc đưa liền sang B02. |
| B04 | 0.5s | Match cut từ hình cũ sang ảnh VA-04, nhạc đổi màu nhẹ, không reset cả bài. |
| B08 | 0.8s | Bỏ nhịp lật trang. Cho khoảng nhạc thưa và texture phòng triển lãm trên VA-50, hình ảnh đứng độc lập một nhịp. |
| B10 | 1s | Motif mới thưa, có khoảng quan sát ngắn; không dùng stinger giật gân. |
| B14 | 0.5s | Nhạc hạ nhẹ trên ảnh tư liệu chiến trường, không dùng hit để nhấn khí tài. Dùng nhịp thở ngắn trước B15. |
| B17 | 1.5s | Khoảng 1.5s quan sát trước lời (thử theo hình VA-23). Nhạc thưa, ambience trung tính; không hiệu ứng cầu nâng hoặc giả âm hiện trường. |
| B23 | 25s phi thoại | 10s thẻ nguồn sạch, 15s End Screen native tách biệt, nhạc resolve. |

## 3b. Danh mục Một tệp mỗi câu (`D-212`)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | A submachine gun with roots in the Second World War. | `T01_narrator_b01_01.mp3` |
| `T02` | `B01` | Narrator | A bomber designed for the nuclear age. | `T02_narrator_b01_02.mp3` |
| `T03` | `B01` | Narrator | Both belong to the history of the Vietnam War. | `T03_narrator_b01_03.mp3` |
| `T04` | `B01` | Narrator | And between them are some unexpected chapters of military history. | `T04_narrator_b01_04.mp3` |
| `T05` | `B01` | Narrator | Let's start with the rifles. | `T05_narrator_b01_05.mp3` |
| `T06` | `B02` | Narrator | Two American rifles in the same museum case, and what a contrast. | `T06_narrator_b02_01.mp3` |
| `T07` | `B02` | Narrator | The wooden-stock M-fourteen looks like a familiar military rifle. | `T07_narrator_b02_02.mp3` |
| `T08` | `B02` | Narrator | Beside it is the black rifle from a newer generation. | `T08_narrator_b02_03.mp3` |
| `T09` | `B02` | Narrator | In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. | `T09_narrator_b02_04.mp3` |
| `T10` | `B02` | Narrator | Their experience belongs in the story of this famous American rifle. | `T10_narrator_b02_05.mp3` |
| `T11` | `B03` | Narrator | The newer rifle looked modern. | `T11_narrator_b03_01.mp3` |
| `T12` | `B03` | Narrator | Its introduction was anything but smooth. | `T12_narrator_b03_02.mp3` |
| `T13` | `B03` | Narrator | By nineteen sixty-seven, complaints had reached a congressional inquiry. | `T13_narrator_b03_03.mp3` |
| `T14` | `B03` | Narrator | Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. | `T14_narrator_b03_04.mp3` |
| `T15` | `B03` | Narrator | That was one group, not the whole army. | `T15_narrator_b03_05.mp3` |
| `T16` | `B03` | Narrator | The rifle was subsequently revised, but the older M-fourteen did not disappear. | `T16_narrator_b03_06.mp3` |
| `T17` | `B03` | Narrator | It remained in service in another role, including as a sniper rifle. | `T17_narrator_b03_07.mp3` |
| `T18` | `B04` | Narrator | Here is a wartime photograph of a rifle from the other side. | `T18_narrator_b04_01.mp3` |
| `T19` | `B04` | Narrator | It is not a Kalashnikov. | `T19_narrator_b04_02.mp3` |
| `T20` | `B04` | Narrator | It is an S-K-S, a Soviet-designed carbine that was also produced in China. | `T20_narrator_b04_03.mp3` |
| `T21` | `B04` | Narrator | If all you know of the war is its most famous photographs, this one is worth remembering. | `T21_narrator_b04_04.mp3` |
| `T22` | `B05` | Narrator | The A-K-forty-seven and its Chinese relatives became familiar images of the war. | `T22_narrator_b05_01.mp3` |
| `T23` | `B05` | Narrator | Yet the S-K-S appears in the historical record alongside them. | `T23_narrator_b05_02.mp3` |
| `T24` | `B05` | Narrator | We can establish that both were present, although the records do not establish their exact proportions year by year. | `T24_narrator_b05_03.mp3` |
| `T25` | `B05` | Narrator | The famous silhouette is only part of the story. | `T25_narrator_b05_04.mp3` |
| `T26` | `B06` | Narrator | At first glance, you might mistake this for something in a hunting display. | `T26_narrator_b06_01.mp3` |
| `T27` | `B06` | Narrator | But it is an American grenade launcher, the M-seventy-nine. | `T27_narrator_b06_02.mp3` |
| `T28` | `B06` | Narrator | It was introduced in the early nineteen sixties and became a familiar piece of equipment in Vietnam. | `T28_narrator_b06_03.mp3` |
| `T29` | `B06` | Narrator | The wartime photograph is rather more informative than its appearance on a museum wall. | `T29_narrator_b06_04.mp3` |
| `T30` | `B07` | Narrator | The M-sixty turns up in photographs of American soldiers, aircraft and armored vehicles. | `T30_narrator_b07_01.mp3` |
| `T31` | `B07` | Narrator | On the other side, another name appears in the records: the Soviet-designed R-P-D light machine gun. | `T31_narrator_b07_02.mp3` |
| `T32` | `B07` | Narrator | Both belong to the history of infantry support, but their origins reflect different industrial worlds. | `T32_narrator_b07_03.mp3` |
| `T33` | `B08` | Narrator | And then there is this photograph from nineteen sixty-eight. | `T33_narrator_b08_01.mp3` |
| `T34` | `B08` | Narrator | Captured equipment of different origins and generations lies together in one place. | `T34_narrator_b08_02.mp3` |
| `T35` | `B08` | Narrator | It is a strikingly untidy picture. | `T35_narrator_b08_03.mp3` |
| `T36` | `B08` | Narrator | It cannot tell us exactly who carried each object, but it makes a neat division by nationality look much less convincing. | `T36_narrator_b08_04.mp3` |
| `T37` | `B09` | Narrator | There is a more sobering part of this history. | `T37_narrator_b09_01.mp3` |
| `T38` | `B09` | Narrator | Mines and other explosive hazards also appear in the wartime records. | `T38_narrator_b09_02.mp3` |
| `T39` | `B09` | Narrator | Military studies document damage to vehicles and harm to people. | `T39_narrator_b09_03.mp3` |
| `T40` | `B09` | Narrator | These are not simply unusual objects to admire. | `T40_narrator_b09_04.mp3` |
| `T41` | `B09` | Narrator | Their consequences are part of the history too. | `T41_narrator_b09_05.mp3` |
| `T42` | `B10` | Narrator | These two objects have a family resemblance. | `T42_narrator_b10_01.mp3` |
| `T43` | `B10` | Narrator | The first belongs to a Soviet design from the Second World War. | `T43_narrator_b10_02.mp3` |
| `T44` | `B10` | Narrator | The second, the K-fifty-M, has a Vietnamese history. | `T44_narrator_b10_03.mp3` |
| `T45` | `B10` | Narrator | To trace the connection between them, we have to travel well beyond Vietnam. | `T45_narrator_b10_04.mp3` |
| `T46` | `B11` | Narrator | It begins with the Soviet P-P-Sh-forty-one. | `T46_narrator_b11_01.mp3` |
| `T47` | `B11` | Narrator | China later produced a related model, the Type Fifty. | `T47_narrator_b11_02.mp3` |
| `T48` | `B11` | Narrator | That design reached Vietnam, and in nineteen sixty-two the Z-One workshop enters the story. | `T48_narrator_b11_03.mp3` |
| `T49` | `B11` | Narrator | The records also describe an influence from France's M-A-T-forty-nine. | `T49_narrator_b11_04.mp3` |
| `T50` | `B11` | Narrator | Soviet, Chinese, French and Vietnamese history. | `T50_narrator_b11_05.mp3` |
| `T51` | `B11` | Narrator | Quite a family tree for one object. | `T51_narrator_b11_06.mp3` |
| `T52` | `B12` | Narrator | A postwar American intelligence guide documents the K-fifty-M as well. | `T52_narrator_b12_01.mp3` |
| `T53` | `B12` | Narrator | Its historical connections are clearer than its total production: the available records leave that number uncertain. | `T53_narrator_b12_02.mp3` |
| `T54` | `B12` | Narrator | A small museum object can carry a surprisingly international history. | `T54_narrator_b12_03.mp3` |
| `T55` | `B13` | Narrator | Now the scale changes. | `T55_narrator_b13_01.mp3` |
| `T56` | `B13` | Narrator | American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. | `T56_narrator_b13_02.mp3` |
| `T57` | `B13` | Narrator | Armored carriers became familiar in photographs of American and South Vietnamese forces. | `T57_narrator_b13_03.mp3` |
| `T58` | `B13` | Narrator | There is a detail worth remembering: American developments of the M-one-thirteen drew on South Vietnamese experience. | `T58_narrator_b13_04.mp3` |
| `T59` | `B13` | Narrator | North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also became part of the later war. | `T59_narrator_b13_05.mp3` |
| `T60` | `B14` | Narrator | On a museum wall in Hanoi, two names from that history sit next to each other. | `T60_narrator_b14_01.mp3` |
| `T61` | `B14` | Narrator | The B-forty and the B-forty-one are displayed together. | `T61_narrator_b14_02.mp3` |
| `T62` | `B14` | Narrator | Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. | `T62_narrator_b14_03.mp3` |
| `T63` | `B14` | Narrator | Photographs of captured launchers provide another link to the wartime record. | `T63_narrator_b14_04.mp3` |
| `T64` | `B15` | Narrator | American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. | `T64_narrator_b15_01.mp3` |
| `T65` | `B15` | Narrator | The records place this equipment in the history of the Central Highlands in nineteen seventy-two. | `T65_narrator_b15_02.mp3` |
| `T66` | `B15` | Narrator | The armored war, too, involved several different forces and histories. | `T66_narrator_b15_03.mp3` |
| `T67` | `B16` | Narrator | Artillery brings a very different history into view. | `T67_narrator_b16_01.mp3` |
| `T68` | `B16` | Narrator | American forces used howitzers with roots in the Second World War, and a newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. | `T68_narrator_b16_02.mp3` |
| `T69` | `B16` | Narrator | Behind these machines was an enormous amount of transport, manufacturing and human work. | `T69_narrator_b16_03.mp3` |
| `T70` | `B16` | Narrator | One photograph makes that especially clear. | `T70_narrator_b16_04.mp3` |
| `T71` | `B17` | Narrator | Bien Hoa, nineteen sixty-nine. | `T71_narrator_b17_01.mp3` |
| `T72` | `B17` | Narrator | Notice how small the men look beside that enormous piece of equipment. | `T72_narrator_b17_02.mp3` |
| `T73` | `B17` | Narrator | It belongs to the history of the M-one-oh-seven self-propelled gun. | `T73_narrator_b17_03.mp3` |
| `T74` | `B17` | Narrator | But the most interesting thing in the picture might be the people. | `T74_narrator_b17_04.mp3` |
| `T75` | `B17` | Narrator | The machine is only part of the story. | `T75_narrator_b17_05.mp3` |
| `T76` | `B17` | Narrator | So is the work needed to keep it in service. | `T76_narrator_b17_06.mp3` |
| `T77` | `B18` | Narrator | Back in Hanoi, another museum exhibit tells a different part of the artillery story: the Soviet-designed M-forty-six. | `T77_narrator_b18_01.mp3` |
| `T78` | `B18` | Narrator | Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. | `T78_narrator_b18_02.mp3` |
| `T79` | `B18` | Narrator | Equipment from several industrial traditions had become part of the same history. | `T79_narrator_b18_03.mp3` |
| `T80` | `B19` | Narrator | The Huey is one of the familiar images of Vietnam. | `T80_narrator_b19_01.mp3` |
| `T81` | `B19` | Narrator | But the helicopter story began earlier. | `T81_narrator_b19_02.mp3` |
| `T82` | `B19` | Narrator | American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. | `T82_narrator_b19_03.mp3` |
| `T83` | `B19` | Narrator | Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. | `T83_narrator_b19_04.mp3` |
| `T84` | `B19` | Narrator | Put those photographs together and even the helicopter story has several distinct chapters. | `T84_narrator_b19_05.mp3` |
| `T85` | `B20` | Narrator | And here is a machine from an entirely different world. | `T85_narrator_b20_01.mp3` |
| `T86` | `B20` | Narrator | The B-fifty-two was originally built for nuclear deterrence. | `T86_narrator_b20_02.mp3` |
| `T87` | `B20` | Narrator | In nineteen sixty-five, its history took a new direction in conventional bombing over Southeast Asia. | `T87_narrator_b20_03.mp3` |
| `T88` | `B20` | Narrator | North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. | `T88_narrator_b20_04.mp3` |
| `T89` | `B20` | Narrator | The wider Cold War had left its mark on Vietnam's military history. | `T89_narrator_b20_05.mp3` |
| `T90` | `B21` | Narrator | By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. | `T90_narrator_b21_01.mp3` |
| `T91` | `B22` | Narrator | A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. | `T91_narrator_b22_01.mp3` |
| `T92` | `B22` | Narrator | They all belong in the same history. | `T92_narrator_b22_02.mp3` |
| `T93` | `B22` | Narrator | The Vietnam War never had just one generation of military equipment. | `T93_narrator_b22_03.mp3` |
| `T94` | `B22` | Narrator | And once you notice that, those familiar old photographs start to look a little different. | `T94_narrator_b22_04.mp3` |

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` — AA-22)

### `B01` (`0:00–0:20` · `41` đơn vị lời ≈ `16.6s` · `VO avail=19.5s`)
```text
A submachine gun with roots in the Second World War. A bomber designed for the nuclear age. Both belong to the history of the Vietnam War. And between them are some unexpected chapters of military history. Let's start with the rifles.
```

### `B02` (`0:20–0:50` · `65` đơn vị lời ≈ `26.4s` · `VO avail=30s`)
```text
Two American rifles in the same museum case, and what a contrast. The wooden-stock M-fourteen looks like a familiar military rifle. Beside it is the black rifle from a newer generation. In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. Their experience belongs in the story of this famous American rifle.
```

### `B03` (`0:50–1:21` · `65` đơn vị lời ≈ `26.4s` · `VO avail=31s`)
```text
The newer rifle looked modern. Its introduction was anything but smooth. By nineteen sixty-seven, complaints had reached a congressional inquiry. Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. That was one group, not the whole army. The rifle was subsequently revised, but the older M-fourteen did not disappear. It remained in service in another role, including as a sniper rifle.
```

### `B04` (`1:21–1:45` · `50` đơn vị lời ≈ `20.3s` · `VO avail=23.5s`)
```text
Here is a wartime photograph of a rifle from the other side. It is not a Kalashnikov. It is an S-K-S, a Soviet-designed carbine that was also produced in China. If all you know of the war is its most famous photographs, this one is worth remembering.
```

### `B05` (`1:45–2:10` · `55` đơn vị lời ≈ `22.3s` · `VO avail=25s`)
```text
The A-K-forty-seven and its Chinese relatives became familiar images of the war. Yet the S-K-S appears in the historical record alongside them. We can establish that both were present, although the records do not establish their exact proportions year by year. The famous silhouette is only part of the story.
```

### `B06` (`2:10–2:36` · `55` đơn vị lời ≈ `22.3s` · `VO avail=26s`)
```text
At first glance, you might mistake this for something in a hunting display. But it is an American grenade launcher, the M-seventy-nine. It was introduced in the early nineteen sixties and became a familiar piece of equipment in Vietnam. The wartime photograph is rather more informative than its appearance on a museum wall.
```

### `B07` (`2:36–2:59` · `48` đơn vị lời ≈ `19.5s` · `VO avail=23s`)
```text
The M-sixty turns up in photographs of American soldiers, aircraft and armored vehicles. On the other side, another name appears in the records: the Soviet-designed R-P-D light machine gun. Both belong to the history of infantry support, but their origins reflect different industrial worlds.
```

### `B08` (`2:59–3:25` · `49` đơn vị lời ≈ `19.9s` · `VO avail=25.2s`)
```text
And then there is this photograph from nineteen sixty-eight. Captured equipment of different origins and generations lies together in one place. It is a strikingly untidy picture. It cannot tell us exactly who carried each object, but it makes a neat division by nationality look much less convincing.
```

### `B09` (`3:25–3:47` · `46` đơn vị lời ≈ `18.6s` · `VO avail=22s`)
```text
There is a more sobering part of this history. Mines and other explosive hazards also appear in the wartime records. Military studies document damage to vehicles and harm to people. These are not simply unusual objects to admire. Their consequences are part of the history too.
```

### `B10` (`3:47–4:09` · `42` đơn vị lời ≈ `17.0s` · `VO avail=21s`)
```text
These two objects have a family resemblance. The first belongs to a Soviet design from the Second World War. The second, the K-fifty-M, has a Vietnamese history. To trace the connection between them, we have to travel well beyond Vietnam.
```

### `B11` (`4:09–4:40` · `61` đơn vị lời ≈ `24.7s` · `VO avail=31s`)
```text
It begins with the Soviet P-P-Sh-forty-one. China later produced a related model, the Type Fifty. That design reached Vietnam, and in nineteen sixty-two the Z-One workshop enters the story. The records also describe an influence from France's M-A-T-forty-nine. Soviet, Chinese, French and Vietnamese history. Quite a family tree for one object.
```

### `B12` (`4:40–4:59` · `38` đơn vị lời ≈ `15.4s` · `VO avail=19s`)
```text
A postwar American intelligence guide documents the K-fifty-M as well. Its historical connections are clearer than its total production: the available records leave that number uncertain. A small museum object can carry a surprisingly international history.
```

### `B13` (`4:59–5:31` · `67` đơn vị lời ≈ `27.2s` · `VO avail=32s`)
```text
Now the scale changes. American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. Armored carriers became familiar in photographs of American and South Vietnamese forces. There is a detail worth remembering: American developments of the M-one-thirteen drew on South Vietnamese experience. North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also became part of the later war.
```

### `B14` (`5:31–5:58` · `54` đơn vị lời ≈ `21.9s` · `VO avail=26.5s`)
```text
On a museum wall in Hanoi, two names from that history sit next to each other. The B-forty and the B-forty-one are displayed together. Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. Photographs of captured launchers provide another link to the wartime record.
```

### `B15` (`5:58–6:18` · `42` đơn vị lời ≈ `17.0s` · `VO avail=20s`)
```text
American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. The records place this equipment in the history of the Central Highlands in nineteen seventy-two. The armored war, too, involved several different forces and histories.
```

### `B16` (`6:18–6:44` · `54` đơn vị lời ≈ `21.9s` · `VO avail=26s`)
```text
Artillery brings a very different history into view. American forces used howitzers with roots in the Second World War, and a newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. Behind these machines was an enormous amount of transport, manufacturing and human work. One photograph makes that especially clear.
```

### `B17` (`6:44–7:17` · `61` đơn vị lời ≈ `24.7s` · `VO avail=31.5s`)
```text
Bien Hoa, nineteen sixty-nine. Notice how small the men look beside that enormous piece of equipment. It belongs to the history of the M-one-oh-seven self-propelled gun. But the most interesting thing in the picture might be the people. The machine is only part of the story. So is the work needed to keep it in service.
```

### `B18` (`7:17–7:44` · `56` đơn vị lời ≈ `22.7s` · `VO avail=27s`)
```text
Back in Hanoi, another museum exhibit tells a different part of the artillery story: the Soviet-designed M-forty-six. Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. Equipment from several industrial traditions had become part of the same history.
```

### `B19` (`7:44–8:11` · `55` đơn vị lời ≈ `22.3s` · `VO avail=27s`)
```text
The Huey is one of the familiar images of Vietnam. But the helicopter story began earlier. American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. Put those photographs together and even the helicopter story has several distinct chapters.
```

### `B20` (`8:11–8:45` · `68` đơn vị lời ≈ `27.6s` · `VO avail=34s`)
```text
And here is a machine from an entirely different world. The B-fifty-two was originally built for nuclear deterrence. In nineteen sixty-five, its history took a new direction in conventional bombing over Southeast Asia. North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. The wider Cold War had left its mark on Vietnam's military history.
```

### `B21` (`8:45–9:01` · `17` đơn vị lời ≈ `6.9s` · `VO avail=16s`)
```text
By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam.
```

### `B22` (`9:01–9:28` · `51` đơn vị lời ≈ `20.7s` · `VO avail=27s`)
```text
A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. They all belong in the same history. The Vietnam War never had just one generation of military equipment. And once you notice that, those familiar old photographs start to look a little different.
```

B23 (`9:28 – 9:53`): VO=N/A.

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả |
| :--- | :--- |
| Calculated | 1,140 đơn vị lời / 94 câu, khoảng 462.2s @ 148 WPM; 4.8s hold trước lời, 25s cuối phi thoại, 101.0s còn lại cho nhịp hình/nhạc. Tổng cửa sổ ứng viên 9:53 (`593 s`). |
| Proxy voice | Unmeasured — chỉ dùng WPM tham chiếu cũ (`Chuck Miller` `148 WPM`). |
| Configured voice | Pending Owner TTS (`94` tệp `T01..T94`). |
| Listening review | Pending; chạy bàn đọc `1x` có nhạc tạm và nghe mạch nối từng chặng trước khi chốt `QG-5 PASS`. |

**Bàn giao:** Đã đối khớp `long/04 v1.2` (`9:53`) & kiểm chứng cứ với `02_SOURCE_DOSSIER.md` (`46` tệp `MANIFEST.md`). Giữ nguyên quy tắc không `retime` giọng vừa timecode — sau khi Owner chạy bàn đọc `1x` có nhạc tạm & sinh audio take thật, đồng bộ `06_STORYBOARD` và `timeline.json` theo thời lượng đo thực tế rồi mới chốt `🟢 Pass (QG-5)`. Không tự ghi `QG-5 PASS`.
