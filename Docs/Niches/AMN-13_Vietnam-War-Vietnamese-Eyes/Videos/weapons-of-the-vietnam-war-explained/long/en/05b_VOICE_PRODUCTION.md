# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟢 Pass (QG-5 · `v1.5` — Đã gen, kiểm lỗi & kiểm nghe mẫu `95/95` tệp MP3 `Eleven v4` `428.56 s`, đồng bộ `VP-039_en` `8:45.96`)
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`v1.5` — đồng bộ `1:1` theo [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md)).
- **Revision:** `v1.5` · 2026-12-14 · Owner chọn *Natural Amused Storyteller (C)* + đã audition `[chuckles]`.

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & ElevenLabs AI Parameters)

### Phương án Giọng đọc (Quyết định chọn nhà cung cấp/thu âm thuộc về Owner):
- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp chuẩn `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** — hoặc giọng người thật do Owner chọn trước Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho ElevenLabs (`Chuck Miller` · *Observation-led Discovery*):
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách (`EP-01` vs tài liệu điều tra) |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` *(tốc độ thực tế ở tập trước của `AMN-13`: `~144–148 WPM`)* | Trầm, điềm tĩnh, thông minh nhưng không khô; hợp persona *Observation-led Discovery & Illustrated Curiosity* của Trụ cột `01`. |
| **Engine / Model** | **`Eleven v4`** *(model đang chọn trên UI — dùng trực tiếp `§4` có Audio Tags hợp lệ; `1 ký tự kể cả tag = 1 credit`, tối đa `10.000` ký tự/lượt theo `D-006`)* — hoặc gen từng câu sạch ở **`§3b` (`D-212` `T01..T95`, `0` tag)** để tiết kiệm credit và chỉnh/tạo lại riêng câu lỗi (`TR-11`). | Tận dụng diễn xuất tự nhiên của **`Eleven v4`** ở `§4` và giữ baseline sạch ở `§3b` (`0` nguy cơ sót/đọc nhầm thẻ cấm). |
| **Speed (`WPM`)** | **`0.95 – 1.0`** (`148 WPM` `basis=effective`, dải chuẩn `130–155 WPM`) | Rõ từng mã vũ khí lịch sử cho khán giả quốc tế (`ESL-friendly`), thoải mái đổi nhịp ở câu ngắn và lắng sâu ở `B09`, `B17`. |
| **Stability** | **`0.55 – 0.65`** *(mở hơn mức `0.65–0.75` của dòng chính trị căng thẳng)* | Cho phép giọng `Chuck Miller` có độ trò chuyện, lên xuống tự nhiên và nét hóm nhẹ ở `B06`/`B11`, không bị đều cứng kiểu đọc báo cáo. |
| **Similarity Boost** | **`0.75 – 0.80`** | Giữ màu giọng thống nhất xuyên suốt `95` file câu rời (`D-212`) khi ghép lên timeline. |
| **Style / Exaggeration & Speaker Boost** | Style **`0.10 – 0.20`** · Speaker Boost **`On`** | Đủ ấm và có điểm nhấn quan sát ở mức thấp, không bao giờ chuyển sang kịch tính movie trailer. |
| **Xử lý âm thanh thô & Mastering** | High-pass filter `< 80 Hz`, De-ess, giữ sạch đầu/đuôi câu không cắt cụt hơi; mix cuối `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Dùng làm tài liệu tham chiếu khi tạo/nghe giọng AI hoặc chỉ đạo thu âm cho toàn tập `EP-01` — không đưa vào đầu vào đọc TTS):*
> **Voice & Sonic Identity (`EP-01 — Illustrated Military Field Guide`):**
> Speak like a knowledgeable historical companion who genuinely enjoys discovering surprising details with the viewer. Let the wording carry a continuous train of thought even when every T-ID is generated separately. Use natural contractions, motivated questions, contrast, callbacks, dry wit and occasional audible amusement where the observation earns it. Do not perform a comedy routine. On human harm, combat consequences and hardship, return to clear, respectful, normally voiced narration; never whisper or use laughter there. Preserve the existing voice settings, historical scope and non-operational treatment.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

*Giữ nguyên tên gốc lịch sử trên phụ đề `.srt` và đồ họa hình; văn bản trong `§3b`/`§4` đã chuyển sang chữ đọc TTS. Bổ sung cột **`/IPA/` + cách đọc tham chiếu** để nghe kiểm ở bàn đọc `1x` và Tầng 8.*

| Tên gốc | Dạng đọc TTS | Gợi ý đọc & `/IPA/` | Lưu ý kiểm nghe |
| :--- | :--- | :--- | :--- |
| M14 / M16 / AR-15 | `M-fourteen` / `M-sixteen` / `A-R-fifteen` | `em FOR-teen` (`/ˌɛm fɔːrˈtiːn/`), `em siks-TEEN` (`/ˌɛm sɪksˈtiːn/`), `ay ar FIF-teen` (`/ˌeɪ ɑːr fɪfˈtiːn/`) | Đọc tự nhiên, không nuốt âm `M` hay lướt nhanh sang `nineteen`. |
| SKS / AK-47 / RPD | `S-K-S` / `A-K-forty-seven` / `R-P-D` | `es kay ES` (`/ˌɛs keɪ ˈɛs/`), `ay kay FOR-ty SEV-en` (`/ˌeɪ keɪ ˌfɔːrti ˈsɛvən/`), `ar pee DEE` (`/ˌɑːr piː ˈdiː/`) | Tách chữ cái rõ ràng từng mã. |
| Kalashnikov | `Kalashnikov` | `kuh-LASH-nih-kof` (`/kəˈlæʃnɪkɒf/`) | Trọng âm âm tiết thứ 2 (`LASH`). |
| M79 / M60 | `M-seventy-nine` / `M-sixty` | `em SEV-en-tee NYN` (`/ˌɛm ˌsɛvənti ˈnaɪn/`), `em SIKS-tee` (`/ˌɛm ˈsɪksti/`) | Nhấn nhẹ khi reveal tên `M-seventy-nine` ở `B06`. |
| PPSh-41 / K-50M / Z1 / MAT-49 | `P-P-Sh-forty-one` / `K-fifty-M` / `Z-One` / `M-A-T-forty-nine` | `pee pee ESH` (`/ˌpiː piː ˈɛʃ/`), `kay FIF-ty EM` (`/ˌkeɪ ˈfɪfti ɛm/`), `zee WUN` (`/ˌziː ˈwʌn/`), `em ay TEE FOR-ty NYN` (`/ˌɛm eɪ ˈtiː ˌfɔːrti ˈnaɪn/`) | Giữ `M-A-T-forty-nine` tách gọn không thành một từ `"mat"`. |
| M48 / M113 / PT-76 / T-54 | `M-forty-eight` / `M-one-thirteen` / `P-T-seventy-six` / `T-fifty-four` | `em FOR-ty AYT` (`/ˌɛm ˌfɔːrti ˈeɪt/`), `em WUN thur-TEEN` (`/ˌɛm wʌn θɜːrˈtiːn/`), `pee tee SEV-en-ty SIKS` (`/ˌpiː tiː ˌsɛvənti ˈsɪks/`), `tee FIF-ty FOR` (`/ˌtiː ˌfɪfti ˈfɔːr/`) | Nhấn rõ từng mã bọc thép/xe tăng trong nhịp liệt kê `B13`. |
| B40 / B41 / M72 | `B-forty` / `B-forty-one` / `M-seventy-two` | `bee FOR-ty` (`/ˌbiː ˈfɔːrti/`), `bee FOR-ty WUN` (`/ˌbiː ˌfɔːrti ˈwʌn/`), `em SEV-en-ty TOO` (`/ˌɛm ˌsɛvənti ˈtuː/`) | Đọc như hai món trưng bày đối chiếu cạnh nhau (`B14`). |
| Quang Tri / Bien Hoa / Hanoi / Saigon | `Quang Tri` / `Bien Hoa` / `Hanoi` / `Saigon` | `kwang TREE` (`/kwɑːŋ triː/`), `byen HWAH` (`/bjɛn hwɑː/`), `hah-NOY` (`/hæˈnɔɪ/`), `sigh-GON` (`/saɪˈɡɒn/`) | Nghe kiểm phát âm tự nhiên không bị gãy; giữ dấu tiếng Việt trên đồ họa (`Quảng Trị`, `Biên Hòa`). *(Đã bỏ `Le Van Ninh` trước TTS do thiếu ảnh `PD/CC`.)* |
| M102 / M107 / M-46 | `M-one-oh-two` / `M-one-oh-seven` / `M-forty-six` | `em WUN oh TOO` (`/ˌɛm wʌn oʊ ˈtuː/`), `em WUN oh SEV-en` (`/ˌɛm wʌn oʊ ˈsɛvən/`), `em FOR-ty SIKS` (`/ˌɛm ˌfɔːrti ˈsɪks/`) | Đọc `oh` tự nhiên, không vấp ở `1966` kế bên. |
| H-21 / Huey / Cobra | `H-twenty-one` / `Huey` / `Cobra` | `aych TWEN-ty WUN` (`/ˌeɪtʃ ˌtwɛnti ˈwʌn/`), `HYOO-ee` (`/ˈhjuːi/`), `KOH-bruh` (`/ˈkoʊbrə/`) | Tách `H-twenty-one` rõ ràng trước cụm `nineteen sixty-one`. |
| B-52 / S-75 / SAM-2 | `B-fifty-two` / `S-seventy-five` / `SAM-two` | `bee FIF-ty TOO` (`/ˌbiː ˌfɪfti ˈtuː/`), `es SEV-en-ty FYV` (`/ˌɛs ˌsɛvənti ˈfaɪv/`), `SAM TOO` (`/sæm tuː/`) | Đọc `SAM` như một từ `/sæm/`, không đánh vần `S-A-M`. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- **Văn bản TTS & Allowlist Tag (`strip_voice_tags.py` · `Eleven v4`):** `§3b` chứa `95` câu sạch đã sửa `D-212` làm baseline (`0` tag cho gen từng câu sạch / đối chiếu `AA-22`); `95` khung câu rời `§4` (`T01..T95` chia theo beat `B01..B23`) gắn Audio Tags trực tiếp cho **`Eleven v4`** chỉ sử dụng whitelist hợp lệ (`chuckles,conversational,curious,dryly,engaging,intrigued,lightly amused,matter-of-fact,measured,observant,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly`), tuyệt đối **không** dùng `BANNED_TAGS` (`inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed`), `<break>` hay timecode. Chạy `strip_voice_tags.py ... --markdown --check --allow="..."` và kiểm parity sau khi bóc tag trước TTS. Không thay đổi D-212. `[chuckles]` đã audition trên `Eleven v4` (`Chuck Miller`, `T51_long_take1.mp3` `3.76 s`, 2026-12-14) và được duyệt đưa vào allowlist cho riêng các khoảnh khắc thích thú phù hợp (cấm trong `B09`, `B17`, `B20–B21`); tuyệt đối không dùng các tag cấm. Nếu câu nào `Eleven v4` đọc chưa đạt, chỉ gen lại đúng câu đó (`TR-11`, `1` ký tự tag = `1` credit theo `D-006`).
- **Các hold dưới đây là baseline cũ, cần căn lại theo take mới; không coi timing cũ là đã nghiệm thu.**
- **Tách khoảng lặng ngoài file thu (`D-212` / `timeline.json`):** Khoảng lặng mở beat nằm ngoài file `.mp3` câu đọc, đặt trực tiếp qua `start` trên track `voice`:

| Beat | Hold trước lời / Thở hình | Cơ hội diễn xuất / Âm thanh nền dự kiến |
| :--- | :---: | :--- |
| `B01` | `0.40 s` pickup + `1.24 s` chuyển tủ | Mở bằng pickup nhạc khám phá `BGM-23` + `SFX-51` (`0` tiếng nổ). VO vào gần như ngay; nhạc nối sang `B02`. |
| `B04` | `0.80 s` nhìn ảnh hầm `VA-04` | Match cut từ tủ kính sang ảnh tư liệu `VA-04`; nhạc giữ sắc trầm vừa, không reset cả bài. |
| `B08` | `0.80 s` + `0.94 s` ngắm `VA-50` | Dừng nhịp lật trang; giữ nhạc thưa `BGM-24` + `SFX-48` (`-30 dB`) trên lô `VA-50`, để ảnh tự đứng. |
| `B10` | `0.80 s` match-silhouette | `VA-08` vs `VA-07` trên bàn hồ sơ giấy `VP-037`; `BGM-24` quay lại sau khoảng lặng từ `B09`. |
| `B14` | `0.30 s` lead + `1.08 s` kết beat | Nhạc hạ nhẹ `BGM-25` trên `VA-32` -> `VA-14`, không dùng hit để nhấn khí tài. |
| `B17` | `1.50 s` tĩnh đầu + `2.92 s` ngắm cuối | Khoảng lặng quan sát bức ảnh Biên Hòa `1969` (`VA-23`); cắt tầng bass sang piano mộc (`BGM-25`) + `SFX-48`. |
| `B21` | `0.30 s` lead + `8.90 s` không lời | Cầu nhạc `BGM-26` + `SFX-52` mở rộng trên `VF-05b` & `VF-13` nối thẳng vào `B22`. |
| `B22` | `0.30 s` lead + `3.72 s` ngắm `VA-50` | Motif mở quay lại trọn vẹn; lặng nhìn lại bức ảnh Coburg ở câu kết rồi chuyển sang nguồn. |
| `B23` | `25.0 s` (`VO=9.68 s` baseline ở `S54`) | `10 s` thẻ `Selected Sources` sạch $\rightarrow$ `15 s` `End Screen` native kèm `T95` outro baseline `8:32–8:41.7` trên nhạc kết `BGM-11`. |

## 3b. Danh mục Một tệp mỗi câu (`D-212` — `T01..T95`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (`Delivery Cue`) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | Narrator | A submachine gun with roots in the Second World War. | `T01_narrator_b01_01.mp3` | Tò mò, mở câu hỏi |
| `T02` | `B01` | Narrator | And a bomber designed for the nuclear age. | `T02_narrator_b01_02.mp3` | Dẫn mắt vào chi tiết |
| `T03` | `B01` | Narrator | Both belong to the Vietnam War. | `T03_narrator_b01_03.mp3` | Thích thú trước phát hiện |
| `T04` | `B01` | Narrator | And there's quite a story between them. | `T04_narrator_b01_04.mp3` | Văn nói, nối ý câu trước |
| `T05` | `B01` | Narrator | Let's begin with a pair of rifles. | `T05_narrator_b01_05.mp3` | Mở nhịp, hướng tới người nghe |
| `T06` | `B02` | Narrator | Two American rifles, one museum case... and what a contrast. | `T06_narrator_b02_01.mp3` | Nét cười ở what a contrast |
| `T07` | `B02` | Narrator | The wooden-stock M-fourteen has that familiar traditional rifle shape. | `T07_narrator_b02_02.mp3` | Dẫn mắt vào chi tiết |
| `T08` | `B02` | Narrator | Beside it, the black rifle looks like it's from another age. | `T08_narrator_b02_03.mp3` | Nhấn beside it; nối tương phản với gỗ ở T07. |
| `T09` | `B02` | Narrator | In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. | `T09_narrator_b02_04.mp3` | Kể tiếp câu trước, không reset |
| `T10` | `B02` | Narrator | So their experience is part of this famous rifle's story, too. | `T10_narrator_b02_05.mp3` | Ấm áp, gần gũi |
| `T11` | `B03` | Narrator | Now, the new rifle certainly looked modern. | `T11_narrator_b03_01.mp3` | Văn nói, nối ý câu trước |
| `T12` | `B03` | Narrator | But its introduction was anything but smooth. | `T12_narrator_b03_02.mp3` | Nghiêm túc, giọng bình thường |
| `T13` | `B03` | Narrator | By nineteen sixty-seven, complaints had reached a congressional inquiry. | `T13_narrator_b03_03.mp3` | Rõ dữ kiện, không đọc dồn |
| `T14` | `B03` | Narrator | Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. | `T14_narrator_b03_04.mp3` | Rõ dữ kiện, không đọc dồn |
| `T15` | `B03` | Narrator | Still, that was just one sample, not the whole army. | `T15_narrator_b03_05.mp3` | Nhẹ nhàng, khách quan, nối mạch bình tĩnh |
| `T16` | `B03` | Narrator | The newer rifle was revised, but the old M-fourteen wasn't finished yet. | `T16_narrator_b03_06.mp3` | Văn nói, nối ý câu trước |
| `T17` | `B03` | Narrator | It stayed in service, including as a sniper rifle. | `T17_narrator_b03_07.mp3` | Dẫn mắt vào chi tiết |
| `T18` | `B04` | Narrator | Meanwhile, look at this wartime photograph from the other side. | `T18_narrator_b04_01.mp3` | Tò mò, mở câu hỏi |
| `T19` | `B04` | Narrator | That's not a Kalashnikov. | `T19_narrator_b04_02.mp3` | Mở nhịp, hướng tới người nghe |
| `T20` | `B04` | Narrator | It's an S-K-S, a Soviet-designed carbine also produced in China. | `T20_narrator_b04_03.mp3` | Văn nói, nối ý câu trước |
| `T21` | `B04` | Narrator | If you know the war mainly through its famous photographs, this one is worth a closer look. | `T21_narrator_b04_04.mp3` | Gieo sự đối chiếu ảnh quen thuộc trước T22, không suy ra tần suất. |
| `T22` | `B05` | Narrator | The A-K-forty-seven and its Chinese relatives became familiar images of the war. | `T22_narrator_b05_01.mp3` | Văn nói, nối ý câu trước |
| `T23` | `B05` | Narrator | Yet the S-K-S appears alongside them in the records. | `T23_narrator_b05_02.mp3` | Dẫn mắt vào chi tiết |
| `T24` | `B05` | Narrator | We know both were present, though not their exact proportions year by year. | `T24_narrator_b05_03.mp3` | Rõ dữ kiện, không đọc dồn |
| `T25` | `B05` | Narrator | So appearances can be a little misleading. | `T25_narrator_b05_04.mp3` | Đặt cầu nối sang hiện vật có hình dáng dễ nhầm ở T26. |
| `T26` | `B06` | Narrator | And this looks rather at home in a hunting display, doesn't it? | `T26_narrator_b06_01.mp3` | Nhẹ nhàng thích thú vì tương phản thị giác; không cười về bạo lực. |
| `T27` | `B06` | Narrator | Except it's a grenade launcher: the American M-seventy-nine. | `T27_narrator_b06_02.mp3` | Tò mò, mở câu hỏi |
| `T28` | `B06` | Narrator | It appeared in the early nineteen sixties and became a familiar sight in Vietnam. | `T28_narrator_b06_03.mp3` | Văn nói, nối ý câu trước |
| `T29` | `B06` | Narrator | The wartime photograph tells us more than the museum display alone. | `T29_narrator_b06_04.mp3` | Dẫn mắt vào chi tiết |
| `T30` | `B07` | Narrator | Another familiar sight in photographs of American soldiers, aircraft and armored vehicles is the M-sixty. | `T30_narrator_b07_01.mp3` | Nối từ ảnh chiến trường ở T29; chuyển chú ý sang hiện vật kế tiếp. |
| `T31` | `B07` | Narrator | On the other side, we find the Soviet-designed R-P-D light machine gun. | `T31_narrator_b07_02.mp3` | Văn nói, nối ý câu trước |
| `T32` | `B07` | Narrator | Two infantry support weapons, from very different industrial worlds. | `T32_narrator_b07_03.mp3` | Suy ngẫm, giữ giọng đầy |
| `T33` | `B08` | Narrator | Now, put those different worlds together in this photograph from nineteen sixty-eight. | `T33_narrator_b08_01.mp3` | Tò mò, mở câu hỏi |
| `T34` | `B08` | Narrator | Captured equipment of different origins and generations lies in one place. | `T34_narrator_b08_02.mp3` | Dẫn mắt vào chi tiết |
| `T35` | `B08` | Narrator | Well... history rarely sorts itself into neat museum categories, does it? | `T35_narrator_b08_03.mp3` | Deadpan về cách phân loại, không đùa về người lính hoặc việc thu giữ. |
| `T36` | `B08` | Narrator | We can't tell who carried each object, but the mix complicates any simple division by nationality. | `T36_narrator_b08_04.mp3` | Giữ giới hạn chứng cứ, tránh lặp neat ở T35. |
| `T37` | `B09` | Narrator | Of course, these objects have a much more sobering side. | `T37_narrator_b09_01.mp3` | Nghiêm túc, giọng bình thường |
| `T38` | `B09` | Narrator | Mines and other explosive hazards also appear in the wartime records. | `T38_narrator_b09_02.mp3` | Nghiêm túc, giọng bình thường |
| `T39` | `B09` | Narrator | Military studies document damage to vehicles and harm to people. | `T39_narrator_b09_03.mp3` | Tôn trọng, không bi kịch hóa |
| `T40` | `B09` | Narrator | They're not simply unusual objects to admire. | `T40_narrator_b09_04.mp3` | Nghiêm túc, giọng bình thường |
| `T41` | `B09` | Narrator | Their consequences are part of the history too. | `T41_narrator_b09_05.mp3` | Hạ nhịp, để ý nghĩa đọng lại |
| `T42` | `B10` | Narrator | Notice the family resemblance between these two objects? | `T42_narrator_b10_01.mp3` | Trở về quan sát sau đoạn nghiêm túc, hỏi tự nhiên. |
| `T43` | `B10` | Narrator | One comes from a Soviet Second World War design. | `T43_narrator_b10_02.mp3` | Dẫn mắt vào chi tiết |
| `T44` | `B10` | Narrator | The other, the K-fifty-M, has a Vietnamese history. | `T44_narrator_b10_03.mp3` | Văn nói, nối ý câu trước |
| `T45` | `B10` | Narrator | So how did those two histories meet? | `T45_narrator_b10_04.mp3` | Thích thú trước phát hiện |
| `T46` | `B11` | Narrator | Our trail starts with the Soviet P-P-Sh-forty-one. | `T46_narrator_b11_01.mp3` | Kể tiếp câu trước, không reset |
| `T47` | `B11` | Narrator | China later produced a related model, the Type Fifty. | `T47_narrator_b11_02.mp3` | Văn nói, nối ý câu trước |
| `T48` | `B11` | Narrator | It reached Vietnam, where the Z-One workshop enters the story in nineteen sixty-two. | `T48_narrator_b11_03.mp3` | Kể tiếp câu trước, không reset |
| `T49` | `B11` | Narrator | The records also point to a French influence, the M-A-T-forty-nine. | `T49_narrator_b11_04.mp3` | Thích thú trước phát hiện |
| `T50` | `B11` | Narrator | Soviet, Chinese, French and Vietnamese history. | `T50_narrator_b11_05.mp3` | Dẫn mắt vào chi tiết |
| `T51` | `B11` | Narrator | Well... that's quite a family tree, isn't it? | `T51_narrator_b11_06.mp3` | Payoff sau T50; nhịp Well... rồi mỉm cười; take C ở §6. |
| `T52` | `B12` | Narrator | There's even a postwar American intelligence guide documenting the K-fifty-M. | `T52_narrator_b12_01.mp3` | Tò mò, mở câu hỏi |
| `T53` | `B12` | Narrator | The connections are clearer than the production figures; the records leave that number uncertain. | `T53_narrator_b12_02.mp3` | Rõ dữ kiện, không đọc dồn |
| `T54` | `B12` | Narrator | That's a long journey for something that fits in a museum case. | `T54_narrator_b12_03.mp3` | Khép xuất xứ và gieo tương phản kích thước cho T55. |
| `T55` | `B13` | Narrator | For the next exhibit... we'll need a bigger case. | `T55_narrator_b13_01.mp3` | Deadpan ở bigger case; nối trực tiếp T54 với xe tăng T56. |
| `T56` | `B13` | Narrator | American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. | `T56_narrator_b13_02.mp3` | Kể tiếp câu trước, không reset |
| `T57` | `B13` | Narrator | Armored carriers appear in photographs of American and South Vietnamese forces, too. | `T57_narrator_b13_03.mp3` | Nối xe tăng sang ảnh xe thiết giáp, giữ phạm vi ảnh. |
| `T58` | `B13` | Narrator | Here's something interesting: American developments of the M-one-thirteen drew on South Vietnamese experience. | `T58_narrator_b13_04.mp3` | Thích thú trước đóng góp lịch sử, không đọc như chú thích. |
| `T59` | `B13` | Narrator | North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also appear in the later war. | `T59_narrator_b13_05.mp3` | Văn nói, nối ý câu trước |
| `T60` | `B14` | Narrator | The armored war brings us to another museum display, this time in Hanoi. | `T60_narrator_b14_01.mp3` | Nối mạch thiết giáp với hiện vật chống tăng ở T61. |
| `T61` | `B14` | Narrator | The B-forty and B-forty-one sit together. | `T61_narrator_b14_02.mp3` | Dẫn mắt vào chi tiết |
| `T62` | `B14` | Narrator | Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. | `T62_narrator_b14_03.mp3` | Rõ dữ kiện, không đọc dồn |
| `T63` | `B14` | Narrator | Photographs of captured launchers connect them to the wartime record. | `T63_narrator_b14_04.mp3` | Suy ngẫm, giữ giọng đầy |
| `T64` | `B15` | Narrator | American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. | `T64_narrator_b15_01.mp3` | Văn nói, nối ý câu trước |
| `T65` | `B15` | Narrator | The records place this equipment in the Central Highlands in nineteen seventy-two. | `T65_narrator_b15_02.mp3` | Rõ dữ kiện, không đọc dồn |
| `T66` | `B15` | Narrator | Once again, equipment from different countries appears in the same war. | `T66_narrator_b15_03.mp3` | Callback chủ đề đa nguồn gốc, mở sang pháo binh. |
| `T67` | `B16` | Narrator | That pattern turns up again in the history of artillery. | `T67_narrator_b16_01.mp3` | Nối directly với pattern đa nguồn gốc T66, không báo chuyển slide. |
| `T68` | `B16` | Narrator | American forces used howitzers with roots in the Second World War, joined in nineteen sixty-six by the newer M-one-oh-two. | `T68_narrator_b16_02.mp3` | Kể tiếp câu trước, không reset |
| `T69` | `B16` | Narrator | And behind all that equipment was an enormous amount of transport, manufacturing and human work. | `T69_narrator_b16_03.mp3` | Chuyển chú ý từ máy móc sang con người. |
| `T70` | `B16` | Narrator | One photograph makes that clear. | `T70_narrator_b16_04.mp3` | Tò mò, mở câu hỏi |
| `T71` | `B17` | Narrator | Bien Hoa, nineteen sixty-nine. | `T71_narrator_b17_01.mp3` | Dẫn mắt vào chi tiết |
| `T72` | `B17` | Narrator | Look how small the men seem beside that enormous machine. | `T72_narrator_b17_02.mp3` | Dẫn mắt vào chi tiết |
| `T73` | `B17` | Narrator | The photograph belongs to the history of the M-one-oh-seven self-propelled gun. | `T73_narrator_b17_03.mp3` | Định danh ngữ cảnh ảnh, không làm gián đoạn nhịp quan sát. |
| `T74` | `B17` | Narrator | But what draws my attention here is the people. | `T74_narrator_b17_04.mp3` | Ấm áp, gần gũi |
| `T75` | `B17` | Narrator | The machine is only part of the story. | `T75_narrator_b17_05.mp3` | Suy ngẫm, giữ giọng đầy |
| `T76` | `B17` | Narrator | So is the work that kept it in service. | `T76_narrator_b17_06.mp3` | Ấm áp, gần gũi |
| `T77` | `B18` | Narrator | Another exhibit, back in Hanoi, brings a Soviet design into the artillery story: the M-forty-six. | `T77_narrator_b18_01.mp3` | Quay lại motif triển lãm, dẫn tên rõ. |
| `T78` | `B18` | Narrator | Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. | `T78_narrator_b18_02.mp3` | Rõ dữ kiện, không đọc dồn |
| `T79` | `B18` | Narrator | Different industrial traditions, all part of the same history. | `T79_narrator_b18_03.mp3` | Hạ nhịp, để ý nghĩa đọng lại |
| `T80` | `B19` | Narrator | Above the ground, that variety is just as striking; think of the Huey. | `T80_narrator_b19_01.mp3` | Nối đa dạng công nghiệp T79 sang hàng không. |
| `T81` | `B19` | Narrator | But the helicopter story began earlier. | `T81_narrator_b19_02.mp3` | Tò mò, mở câu hỏi |
| `T82` | `B19` | Narrator | American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. | `T82_narrator_b19_03.mp3` | Kể tiếp câu trước, không reset |
| `T83` | `B19` | Narrator | Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. | `T83_narrator_b19_04.mp3` | Văn nói, nối ý câu trước |
| `T84` | `B19` | Narrator | Quite a collection of silhouettes, isn't it? | `T84_narrator_b19_05.mp3` | Thích thú trước hình dáng, không pha trò về tác chiến. |
| `T85` | `B20` | Narrator | And remember that bomber from the beginning? | `T85_narrator_b20_01.mp3` | Nhấn remember, hồi đáp T02 |
| `T86` | `B20` | Narrator | The B-fifty-two was originally built for nuclear deterrence. | `T86_narrator_b20_02.mp3` | Rõ dữ kiện, không đọc dồn |
| `T87` | `B20` | Narrator | In nineteen sixty-five, it took on a different role in conventional bombing over Southeast Asia. | `T87_narrator_b20_03.mp3` | Kể tiếp câu trước, không reset |
| `T88` | `B20` | Narrator | North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. | `T88_narrator_b20_04.mp3` | Rõ dữ kiện, không đọc dồn |
| `T89` | `B20` | Narrator | The wider Cold War had become part of Vietnam's military history. | `T89_narrator_b20_05.mp3` | Hạ nhịp, để ý nghĩa đọng lại |
| `T90` | `B21` | Narrator | By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. | `T90_narrator_b21_01.mp3` | Trang trọng, không cường điệu |
| `T91` | `B22` | Narrator | A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. | `T91_narrator_b22_01.mp3` | Hạ nhịp, để ý nghĩa đọng lại |
| `T92` | `B22` | Narrator | They all belong in the same history. | `T92_narrator_b22_02.mp3` | Ấm áp, gần gũi |
| `T93` | `B22` | Narrator | The Vietnam War never had just one generation of military equipment. | `T93_narrator_b22_03.mp3` | Suy ngẫm, giữ giọng đầy |
| `T94` | `B22` | Narrator | And once you notice that, those familiar old photographs start to look a little different. | `T94_narrator_b22_04.mp3` | Ấm áp, gần gũi |
| `T95` | `B23` | Narrator | From the weapons to the campaigns they shaped. Next in the series, we explore the Vietnam War through its major battles, its helicopters, and its armor. | `T95_narrator_b23_01.mp3` | Giữ outro và take gốc nếu phù hợp |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T95` · `AA-22`)

Mỗi khung là một take riêng. Copy nguyên khung; không đọc tên file. Tag trong §4 thuộc allowlist nguồn. §6 chỉ là audition tách riêng, chưa cho vào pipeline.

### `B01` (`0:00–0:19` · `38` đơn vị đọc ước tính · `~15.4s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở bằng tương phản hai thế hệ; T03 là phản ứng bất ngờ, T05 đưa mắt vào tủ kính.
- **Mix tham chiếu baseline (căn lại sau take):** Discovery motif pickup nhẹ + 2 điểm nhấn cắt hình (`0` tiếng nổ). Nhạc nối thẳng sang `B02`.
**`T01`** -> `T01_narrator_b01_01.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] A submachine gun with roots in the Second World War.
```

**`T02`** -> `T02_narrator_b01_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] And a bomber designed for the nuclear age.
```

**`T03`** -> `T03_narrator_b01_03.mp3` *(Thích thú trước phát hiện)*
```text
[intrigued] Both belong to the Vietnam War.
```

**`T04`** -> `T04_narrator_b01_04.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] And there's quite a story between them.
```

**`T05`** -> `T05_narrator_b01_05.mp3` *(Mở nhịp, hướng tới người nghe)*
```text
[engaging] Let's begin with a pair of rifles.
```

### `B02` (`0:19–0:47` · `64` đơn vị đọc ước tính · `~25.9s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T06 cười trong giọng vì tương phản; T08 nhấn beside it; T10 ấm với vai trò người Việt.
- **Mix tham chiếu baseline (căn lại sau take):** Nhịp nhạc sáng vừa của phần mở; hạ nhạc nhẹ khi bước vào hồ sơ thử nghiệm (`0` tiếng kim loại mặc định).
**`T06`** -> `T06_narrator_b02_01.mp3` *(Nét cười ở what a contrast)*
```text
[lightly amused] Two American rifles, one museum case... and what a contrast.
```

**`T07`** -> `T07_narrator_b02_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] The wooden-stock M-fourteen has that familiar traditional rifle shape.
```

**`T08`** -> `T08_narrator_b02_03.mp3` *(Nhấn beside it; nối tương phản với gỗ ở T07.)*
```text
[observant] Beside it, the black rifle looks like it's from another age.
```

**`T09`** -> `T09_narrator_b02_04.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind.
```

**`T10`** -> `T10_narrator_b02_05.mp3` *(Ấm áp, gần gũi)*
```text
[warmly] So their experience is part of this famous rifle's story, too.
```

### `B03` (`0:47–1:17` · `65` đơn vị đọc ước tính · `~26.4s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T11 đặt kỳ vọng; T12 hạ sắc thái ngay, T14–15 rõ phạm vi; không đùa về lỗi có hậu quả.
- **Mix tham chiếu baseline (căn lại sau take):** Rút percussion, chừa khoảng yên trên trang hồ sơ Quốc hội rồi đưa motif quay lại nhẹ nhàng.
**`T11`** -> `T11_narrator_b03_01.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] Now, the new rifle certainly looked modern.
```

**`T12`** -> `T12_narrator_b03_02.mp3` *(Nghiêm túc, giọng bình thường)*
```text
[sober] But its introduction was anything but smooth.
```

**`T13`** -> `T13_narrator_b03_03.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] By nineteen sixty-seven, complaints had reached a congressional inquiry.
```

**`T14`** -> `T14_narrator_b03_04.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings.
```

**`T15`** -> `T15_narrator_b03_05.mp3` *(Nhẹ nhàng, khách quan, không lên gân)*
```text
[conversational] Still, that was just one sample, not the whole army.
```

**`T16`** -> `T16_narrator_b03_06.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] The newer rifle was revised, but the old M-fourteen wasn't finished yet.
```

**`T17`** -> `T17_narrator_b03_07.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] It stayed in service, including as a sniper rifle.
```

### `B04` (`1:17–1:37` · `44` đơn vị đọc ước tính · `~17.8s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Meanwhile nối sang góc nhìn khác; T19 ngắn, T20 giải đáp; T21 khơi tò mò.
- **Mix tham chiếu baseline (căn lại sau take):** Match-cut từ tủ kính sang ảnh tư liệu `VA-04`; nhạc đổi màu nhẹ, không reset cả bài.
**`T18`** -> `T18_narrator_b04_01.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] Meanwhile, look at this wartime photograph from the other side.
```

**`T19`** -> `T19_narrator_b04_02.mp3` *(Mở nhịp, hướng tới người nghe)*
```text
[engaging] That's not a Kalashnikov.
```

**`T20`** -> `T20_narrator_b04_03.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] It's an S-K-S, a Soviet-designed carbine also produced in China.
```

**`T21`** -> `T21_narrator_b04_04.mp3` *(Gieo sự đối chiếu ảnh quen thuộc trước T22, không suy ra tần suất.)*
```text
[thoughtfully] If you know the war mainly through its famous photographs, this one is worth a closer look.
```

### `B05` (`1:37–1:59` · `46` đơn vị đọc ước tính · `~18.6s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T22 thừa nhận hình ảnh quen thuộc, T23–24 bổ sung giới hạn, T25 mở đường sang hiện vật lạ.
- **Mix tham chiếu baseline (căn lại sau take):** Motif khép gọn một câu nhạc khi gallery mở rộng, chuyển thẳng sang `B06`.
**`T22`** -> `T22_narrator_b05_01.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] The A-K-forty-seven and its Chinese relatives became familiar images of the war.
```

**`T23`** -> `T23_narrator_b05_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] Yet the S-K-S appears alongside them in the records.
```

**`T24`** -> `T24_narrator_b05_03.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] We know both were present, though not their exact proportions year by year.
```

**`T25`** -> `T25_narrator_b05_04.mp3` *(Đặt cầu nối sang hiện vật có hình dáng dễ nhầm ở T26.)*
```text
[curious] So appearances can be a little misleading.
```

### `B06` (`1:59–2:20` · `47` đơn vị đọc ước tính · `~19.1s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T26 nụ cười quan sát; T27 đáp lại ngay; không cười trên cảnh chiến đấu.
- **Mix tham chiếu baseline (căn lại sau take):** Điểm nhấn nhạc dí dỏm rất khẽ lúc reveal `M79`; ambience ảnh thật chỉ dùng `designed sound` (`0` băng giả).
**`T26`** -> `T26_narrator_b06_01.mp3` *(Nhẹ nhàng thích thú vì tương phản thị giác; không cười về bạo lực.)*
```text
[lightly amused] And this looks rather at home in a hunting display, doesn't it?
```

**`T27`** -> `T27_narrator_b06_02.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] Except it's a grenade launcher: the American M-seventy-nine.
```

**`T28`** -> `T28_narrator_b06_03.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] It appeared in the early nineteen sixties and became a familiar sight in Vietnam.
```

**`T29`** -> `T29_narrator_b06_04.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] The wartime photograph tells us more than the museum display alone.
```

### `B07` (`2:20–2:40` · `40` đơn vị đọc ước tính · `~16.2s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T30–32 liền ý theo hai thế giới công nghiệp; nhấn sự tương phản, không liệt kê khô.
- **Mix tham chiếu baseline (căn lại sau take):** Nhạc tiến vừa phải theo phrase nhạc, không chèn stinger riêng cho từng tên súng.
**`T30`** -> `T30_narrator_b07_01.mp3` *(Nối từ ảnh chiến trường ở T29; chuyển chú ý sang hiện vật kế tiếp.)*
```text
[conversational] Another familiar sight in photographs of American soldiers, aircraft and armored vehicles is the M-sixty.
```

**`T31`** -> `T31_narrator_b07_02.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] On the other side, we find the Soviet-designed R-P-D light machine gun.
```

**`T32`** -> `T32_narrator_b07_03.mp3` *(Suy ngẫm, giữ giọng đầy)*
```text
[thoughtfully] Two infantry support weapons, from very different industrial worlds.
```

### `B08` (`2:40–3:02` · `51` đơn vị đọc ước tính · `~20.7s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T35 deadpan về cách bảo tàng phân loại, không đùa về việc thu giữ hay người lính.
- **Mix tham chiếu baseline (căn lại sau take):** Ngắt hẳn nhịp lật trang; giữ nhạc thưa + texture phòng triển lãm nhẹ (`-36 dB`), để bức ảnh tự đứng.
**`T33`** -> `T33_narrator_b08_01.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] Now, put those different worlds together in this photograph from nineteen sixty-eight.
```

**`T34`** -> `T34_narrator_b08_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] Captured equipment of different origins and generations lies in one place.
```

**`T35`** -> `T35_narrator_b08_03.mp3` *(Deadpan về cách phân loại, không đùa về người lính hoặc việc thu giữ.)*
```text
[dryly] Well... history rarely sorts itself into neat museum categories, does it?
```

**`T36`** -> `T36_narrator_b08_04.mp3` *(Giữ giới hạn chứng cứ, tránh lặp neat ở T35.)*
```text
[measured] We can't tell who carried each object, but the mix complicates any simple division by nationality.
```

### `B09` (`3:02–3:24` · `46` đơn vị đọc ước tính · `~18.6s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hạ hẳn nét vui; đọc rõ, bình thường, không thì thầm; T41 để dư âm.
- **Mix tham chiếu baseline (căn lại sau take):** Rút hết beat vui; giữ room tone / nhạc thưa tĩnh lặng (`0` tiếng nổ, `0` đùa cợt ở nhịp nối sang `B10`).
**`T37`** -> `T37_narrator_b09_01.mp3` *(Nghiêm túc, giọng bình thường)*
```text
[sober] Of course, these objects have a much more sobering side.
```

**`T38`** -> `T38_narrator_b09_02.mp3` *(Nghiêm túc, giọng bình thường)*
```text
[sober] Mines and other explosive hazards also appear in the wartime records.
```

**`T39`** -> `T39_narrator_b09_03.mp3` *(Tôn trọng, không bi kịch hóa)*
```text
[somber] Military studies document damage to vehicles and harm to people.
```

**`T40`** -> `T40_narrator_b09_04.mp3` *(Nghiêm túc, giọng bình thường)*
```text
[sober] They're not simply unusual objects to admire.
```

**`T41`** -> `T41_narrator_b09_05.mp3` *(Hạ nhịp, để ý nghĩa đọng lại)*
```text
[reflective] Their consequences are part of the history too.
```

### `B10` (`3:24–3:42` · `34` đơn vị đọc ước tính · `~13.8s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Trở lại quan sát; câu hỏi T45 nối thẳng vào hành trình xuất xứ.
- **Mix tham chiếu baseline (căn lại sau take):** Motif mới thưa và thân mật (`0` stinger giật gân) tách biệt hẳn sau đoạn trầm `B09`.
**`T42`** -> `T42_narrator_b10_01.mp3` *(Trở về quan sát sau đoạn nghiêm túc, hỏi tự nhiên.)*
```text
[curious] Notice the family resemblance between these two objects?
```

**`T43`** -> `T43_narrator_b10_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] One comes from a Soviet Second World War design.
```

**`T44`** -> `T44_narrator_b10_03.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] The other, the K-fifty-M, has a Vietnamese history.
```

**`T45`** -> `T45_narrator_b10_04.mp3` *(Thích thú trước phát hiện)*
```text
[intrigued] So how did those two histories meet?
```

### `B11` (`3:42–4:10` · `63` đơn vị đọc ước tính · `~25.5s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T46–49 như lần theo manh mối; T50 là setup, T51 là payoff cười nhẹ; xem audition §6.
- **Mix tham chiếu baseline (căn lại sau take):** Một câu nhạc micro-story dẫn xuyên qua các mốc; `0` âm thanh máy móc hay xưởng gia công.
**`T46`** -> `T46_narrator_b11_01.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] Our trail starts with the Soviet P-P-Sh-forty-one.
```

**`T47`** -> `T47_narrator_b11_02.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] China later produced a related model, the Type Fifty.
```

**`T48`** -> `T48_narrator_b11_03.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] It reached Vietnam, where the Z-One workshop enters the story in nineteen sixty-two.
```

**`T49`** -> `T49_narrator_b11_04.mp3` *(Thích thú trước phát hiện)*
```text
[intrigued] The records also point to a French influence, the M-A-T-forty-nine.
```

**`T50`** -> `T50_narrator_b11_05.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] Soviet, Chinese, French and Vietnamese history.
```

**`T51`** -> `T51_narrator_b11_06.mp3` *(Payoff sau T50; nhịp Well... + `[chuckles]` đã audition đạt tự nhiên ngày 2026-12-14)*
```text
[lightly amused] Well... [chuckles] that's quite a family tree, isn't it?
```

### `B12` (`4:10–4:28` · `38` đơn vị đọc ước tính · `~15.4s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T52 mở tài liệu chứng thực; T53 giữ giới hạn số lượng; T54 chuẩn bị chuyển quy mô.
- **Mix tham chiếu baseline (căn lại sau take):** Khép câu nhạc micro-story bằng khoảng lặng ngắn; bắc `J-cut` âm không gian rộng chuẩn bị sang `B13`.
**`T52`** -> `T52_narrator_b12_01.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] There's even a postwar American intelligence guide documenting the K-fifty-M.
```

**`T53`** -> `T53_narrator_b12_02.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] The connections are clearer than the production figures; the records leave that number uncertain.
```

**`T54`** -> `T54_narrator_b12_03.mp3` *(Khép xuất xứ và gieo tương phản kích thước cho T55.)*
```text
[reflective] That's a long journey for something that fits in a museum case.
```

### `B13` (`4:28–4:58` · `68` đơn vị đọc ước tính · `~27.6s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T55 dry wit về không gian trưng bày nối trực tiếp T54, không phải sức mạnh hủy diệt; T58 có nét bất ngờ.
- **Mix tham chiếu baseline (căn lại sau take):** Mở `low strings` nhẹ với phrase dài hơn để tạo độ lớn không gian (`0` nhạc chiến thắng).
**`T55`** -> `T55_narrator_b13_01.mp3` *(Deadpan ở bigger case; nối trực tiếp T54 với xe tăng T56.)*
```text
[dryly] For the next exhibit... we'll need a bigger case.
```

**`T56`** -> `T56_narrator_b13_02.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five.
```

**`T57`** -> `T57_narrator_b13_03.mp3` *(Nối xe tăng sang ảnh xe thiết giáp, giữ phạm vi ảnh.)*
```text
[conversational] Armored carriers appear in photographs of American and South Vietnamese forces, too.
```

**`T58`** -> `T58_narrator_b13_04.mp3` *(Thích thú trước đóng góp lịch sử, không đọc như chú thích.)*
```text
[curious] Here's something interesting: American developments of the M-one-thirteen drew on South Vietnamese experience.
```

**`T59`** -> `T59_narrator_b13_05.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also appear in the later war.
```

### `B14` (`4:58–5:19` · `48` đơn vị đọc ước tính · `~19.5s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T60–61 đưa mắt về vách bảo tàng, T62–63 nghiêm túc về nguồn.
- **Mix tham chiếu baseline (căn lại sau take):** Hạ nhẹ nhạc trên ảnh tư liệu chiến trường (`0` hit giật nhấn khí tài), chừa nhịp thở ngắn trước `B15`.
**`T60`** -> `T60_narrator_b14_01.mp3` *(Nối mạch thiết giáp với hiện vật chống tăng ở T61.)*
```text
[conversational] The armored war brings us to another museum display, this time in Hanoi.
```

**`T61`** -> `T61_narrator_b14_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] The B-forty and B-forty-one sit together.
```

**`T62`** -> `T62_narrator_b14_03.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two.
```

**`T63`** -> `T63_narrator_b14_04.mp3` *(Suy ngẫm, giữ giọng đầy)*
```text
[thoughtfully] Photographs of captured launchers connect them to the wartime record.
```

### `B15` (`5:19–5:37` · `40` đơn vị đọc ước tính · `~16.2s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T64 nối hai phía; T65 rõ địa danh; T66 khép mạch thiết giáp.
- **Mix tham chiếu baseline (căn lại sau take):** Một bridge nhạc ngắn chuyển không gian (`0` chapter bumper cứng), mở sang pháo binh.
**`T64`** -> `T64_narrator_b15_01.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two.
```

**`T65`** -> `T65_narrator_b15_02.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] The records place this equipment in the Central Highlands in nineteen seventy-two.
```

**`T66`** -> `T66_narrator_b15_03.mp3` *(Callback chủ đề đa nguồn gốc, mở sang pháo binh.)*
```text
[reflective] Once again, equipment from different countries appears in the same war.
```

### `B16` (`5:37–5:59` · `53` đơn vị đọc ước tính · `~21.5s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T67 nối pattern đa nguồn gốc; T69 chuyển chú ý sang lao động, T70 mời nhìn ảnh.
- **Mix tham chiếu baseline (căn lại sau take):** Texture nhạc rộng, bớt nhịp gõ (`0` âm cơ khí mô phỏng pháo); chuyển thẳng sang `VA-23`.
**`T67`** -> `T67_narrator_b16_01.mp3` *(Nối directly với pattern đa nguồn gốc T66, không báo chuyển slide.)*
```text
[engaging] That pattern turns up again in the history of artillery.
```

**`T68`** -> `T68_narrator_b16_02.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] American forces used howitzers with roots in the Second World War, joined in nineteen sixty-six by the newer M-one-oh-two.
```

**`T69`** -> `T69_narrator_b16_03.mp3` *(Chuyển chú ý từ máy móc sang con người.)*
```text
[thoughtfully] And behind all that equipment was an enormous amount of transport, manufacturing and human work.
```

**`T70`** -> `T70_narrator_b16_04.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] One photograph makes that clear.
```

### `B17` (`5:59–6:25` · `56` đơn vị đọc ước tính · `~22.7s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T71–73 quan sát, T74 đổi điểm nhìn sang người, T75–76 ấm, không diễn bi.
- **Mix tham chiếu baseline (căn lại sau take):** Nhạc cực thưa + room tone trung tính (`0` tiếng cầu nâng hay âm hiện trường giả).
**`T71`** -> `T71_narrator_b17_01.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] Bien Hoa, nineteen sixty-nine.
```

**`T72`** -> `T72_narrator_b17_02.mp3` *(Dẫn mắt vào chi tiết)*
```text
[observant] Look how small the men seem beside that enormous machine.
```

**`T73`** -> `T73_narrator_b17_03.mp3` *(Định danh ngữ cảnh ảnh, không làm gián đoạn nhịp quan sát.)*
```text
[matter-of-fact] The photograph belongs to the history of the M-one-oh-seven self-propelled gun.
```

**`T74`** -> `T74_narrator_b17_04.mp3` *(Ấm áp, gần gũi)*
```text
[warmly] But what draws my attention here is the people.
```

**`T75`** -> `T75_narrator_b17_05.mp3` *(Suy ngẫm, giữ giọng đầy)*
```text
[thoughtfully] The machine is only part of the story.
```

**`T76`** -> `T76_narrator_b17_06.mp3` *(Ấm áp, gần gũi)*
```text
[warmly] So is the work that kept it in service.
```

### `B18` (`6:25–6:47` · `50` đơn vị đọc ước tính · `~20.3s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Back in Hanoi nối góc nhìn bảo tàng; T79 tổng hợp nhiều truyền thống.
- **Mix tham chiếu baseline (căn lại sau take):** Motif nâng dần vừa phải (`0` cao trào bạo lực), bắc `L-cut` nhạc lên bầu trời `B19`.
**`T77`** -> `T77_narrator_b18_01.mp3` *(Quay lại motif triển lãm, dẫn tên rõ.)*
```text
[conversational] Another exhibit, back in Hanoi, brings a Soviet design into the artillery story: the M-forty-six.
```

**`T78`** -> `T78_narrator_b18_02.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five.
```

**`T79`** -> `T79_narrator_b18_03.mp3` *(Hạ nhịp, để ý nghĩa đọng lại)*
```text
[reflective] Different industrial traditions, all part of the same history.
```

### `B19` (`6:47–7:12` · `52` đơn vị đọc ước tính · `~21.1s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T80 chuyển từ mặt đất lên trời; T81 gợi khám phá; T84 mỉm nhẹ vì hình dáng.
- **Mix tham chiếu baseline (căn lại sau take):** Mở dải âm thoáng và sáng rộng (`0` tiếng cánh quạt hay mô phỏng bay), nhịp cắt thoáng.
**`T80`** -> `T80_narrator_b19_01.mp3` *(Nối đa dạng công nghiệp T79 sang hàng không.)*
```text
[engaging] Above the ground, that variety is just as striking; think of the Huey.
```

**`T81`** -> `T81_narrator_b19_02.mp3` *(Tò mò, mở câu hỏi)*
```text
[curious] But the helicopter story began earlier.
```

**`T82`** -> `T82_narrator_b19_03.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one.
```

**`T83`** -> `T83_narrator_b19_04.mp3` *(Văn nói, nối ý câu trước)*
```text
[conversational] Then came the familiar Huey and, in nineteen sixty-seven, the Cobra.
```

**`T84`** -> `T84_narrator_b19_05.mp3` *(Thích thú trước hình dáng, không pha trò về tác chiến.)*
```text
[lightly amused] Quite a collection of silhouettes, isn't it?
```

### `B20` (`7:12–7:40` · `64` đơn vị đọc ước tính · `~25.9s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T85 callback opening, không cần câu mở chương chung chung; T86–89 nghiêm túc.
- **Mix tham chiếu baseline (căn lại sau take):** Mở rộng phối khí không gian lớn nhưng vẫn giữ giọng nổi tự nhiên (`0` âm bom/tên lửa, tránh nhạc hùng tráng).
**`T85`** -> `T85_narrator_b20_01.mp3` *(Nhấn remember, hồi đáp T02)*
```text
[intrigued] And remember that bomber from the beginning?
```

**`T86`** -> `T86_narrator_b20_02.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] The B-fifty-two was originally built for nuclear deterrence.
```

**`T87`** -> `T87_narrator_b20_03.mp3` *(Kể tiếp câu trước, không reset)*
```text
[storytelling] In nineteen sixty-five, it took on a different role in conventional bombing over Southeast Asia.
```

**`T88`** -> `T88_narrator_b20_04.mp3` *(Rõ dữ kiện, không đọc dồn)*
```text
[measured] North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two.
```

**`T89`** -> `T89_narrator_b20_05.mp3` *(Hạ nhịp, để ý nghĩa đọng lại)*
```text
[reflective] The wider Cold War had become part of Vietnam's military history.
```

### `B21` (`7:40–7:56` · `17` đơn vị đọc ước tính · `~6.9s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ trọng lực lịch sử; không đẩy giọng bi kịch hoặc chèn tiếng cười.
- **Mix tham chiếu baseline (căn lại sau take):** Cầu nối âm nhạc thuần túy: motif mở rộng rồi dịu về màu nhạc opening (`0` tranh luận số liệu).
**`T90`** -> `T90_narrator_b21_01.mp3` *(Trang trọng, không cường điệu)*
```text
[solemnly] By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam.
```

### `B22` (`7:56–8:21` · `51` đơn vị đọc ước tính · `~20.7s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ callback gốc, nhịp câu kết ấm áp.
- **Mix tham chiếu baseline (căn lại sau take):** Motif opening quay lại với phối khí đầy đặn ấm áp; giữ khoảng nhìn sau câu cuối và chảy tiếp sang `B23` không cắt nhạc.
**`T91`** -> `T91_narrator_b22_01.mp3` *(Hạ nhịp, để ý nghĩa đọng lại)*
```text
[reflective] A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age.
```

**`T92`** -> `T92_narrator_b22_02.mp3` *(Ấm áp, gần gũi)*
```text
[warmly] They all belong in the same history.
```

**`T93`** -> `T93_narrator_b22_03.mp3` *(Suy ngẫm, giữ giọng đầy)*
```text
[thoughtfully] The Vietnam War never had just one generation of military equipment.
```

**`T94`** -> `T94_narrator_b22_04.mp3` *(Ấm áp, gần gũi)*
```text
[warmly] And once you notice that, those familiar old photographs start to look a little different.
```

### `B23` (`8:21 – 8:46` · `26` đơn vị đọc ước tính · `~10.5s @ 148 WPM`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ outro đã sản xuất; mời xem tiếp tự nhiên.
- **Mix tham chiếu baseline (căn lại sau take):** `BGM-11` chạy êm qua `10 s` `Selected Sources`, lùi nhẹ `-15 dB` dưới `T95` rồi nở nhẹ và fade tắt hẳn trong `4.3 s` cuối.
**`T95`** -> `T95_narrator_b23_01.mp3` *(Giữ outro và take gốc nếu phù hợp)*
```text
[warmly] From the weapons to the campaigns they shaped. Next in the series, we explore the Vietnam War through its major battles, its helicopters, and its armor.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả |
| :--- | :--- |
| Calculated | `1101` đơn vị đọc theo đếm regex tách gạch nối, contractions một đơn vị; `~446.4s` ước tính ở 148 WPM (tham chiếu). |
| Configured voice (`Chuck Miller · Eleven v4`) | 🟢 Đã gen & đo đủ **`95/95` tệp MP3 (`428.56 s` VO thô · `8.19 MiB`)** (`77` tệp gen mới theo `v1.5` + `T15` thay bỏ `[firmly]` + `18` tệp giữ nguyên gồm `T41`/`T51` `[chuckles]` `3.76s`/`T75`); `0` lỗi giải mã `ffmpeg -v error`, max file `173,067 B`, `max ZCR = 0.2139` (`0` hiện tượng thì thầm giả). |
| Retimed timeline (`VP-039_en`) | Tổng dựng **`525.96 s` (`8:45.96`)** gồm `428.56 s` VO đo thật + `97.40 s` khoảng nghỉ câu (`min gap = 0.34 s`) & thở hình (`B04, B08, B10, B17, B21 8.9s, B22, B23 25s`), `0` overlap giữa bất kỳ `T-ID` nào. |
| Listening review | 🟢 Đã kiểm nghe trực tiếp mẫu diễn xuất & phát âm (`T06`, `T10`, `T26`, `T35`, `T37`, `T46`, `T48`, `T51` `[chuckles]`, `T55`, `T84`, `T88`) — tiếng cười nhẹ tự nhiên, tách rõ `P-P-Sh-41`/`Z1`/`S-75`/`SAM-2`; đang render `.mkv` `final` qua `VP-039_en` để trình Owner kiểm loa điện thoại ở `HG-3`. |

**Bàn giao:** Đã giữ nguyên `23` beat, `95` T-ID, tên tệp MP3, phương pháp gen từng câu `D-212`, `Chuck Miller` và cấu hình `ElevenLabs v4`. Đã đồng bộ hoàn chỉnh với `05_SCRIPT.md v1.5`, phụ đề `.srt` sạch và `VP-039_en/timeline.json`.

## 6. Audition C — Natural Amused Storyteller (ngoài production §4)

Đã audition thành công `[chuckles]` trên `T51` (`3.76 s`, `T51_narrator_b11_06.mp3`) cùng `Chuck Miller` / `Eleven v4` và kiểm ZCR + nghe trực tiếp trước khi mở khóa riêng `AMN-13` theo `D-218`. Tiếng cười nhỏ, tự nhiên, không đọc tag thành chữ và không xuất hiện trong `B09`, `B17`, `B20–B21` hay cảnh thương vong.

**T51 — đã hợp nhất vào §4 (production):**
```text
[lightly amused] Well... [chuckles] that's quite a family tree, isn't it?
```


## 7. Đối chiếu bàn đọc liên tục (Narrative Flow Review)

Đọc §3b liên tục theo thứ tự T-ID, không đọc Audio Tags hoặc delivery notes. Giữ gen từng câu D-212. Chấm bằng cách nghe đoạn liền mạch, không chấm bằng số từ nối, số tag hoặc số câu đùa. Các mốc cũ là tham chiếu; chưa có audio revision này.

| Beat | Đơn vị đọc (ước tính) | VO tham chiếu |
| :--- | ---: | ---: |
| B01 | 38 | 15.4s |
| B02 | 64 | 25.9s |
| B03 | 65 | 26.4s |
| B04 | 44 | 17.8s |
| B05 | 46 | 18.6s |
| B06 | 47 | 19.1s |
| B07 | 40 | 16.2s |
| B08 | 51 | 20.7s |
| B09 | 46 | 18.6s |
| B10 | 34 | 13.8s |
| B11 | 63 | 25.5s |
| B12 | 38 | 15.4s |
| B13 | 68 | 27.6s |
| B14 | 48 | 19.5s |
| B15 | 40 | 16.2s |
| B16 | 53 | 21.5s |
| B17 | 56 | 22.7s |
| B18 | 50 | 20.3s |
| B19 | 52 | 21.1s |
| B20 | 64 | 25.9s |
| B21 | 17 | 6.9s |
| B22 | 51 | 20.7s |
| B23 | 26 | 10.5s |

**QA cục bộ:** 95/95 T-ID, tên tệp và lời sạch khớp §3b với §4 sau bóc tag; audition C giữ nguyên lời. Chưa chạy validator repo, chưa nghe/gen TTS, chưa sửa upstream hoặc ký gate.
