# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản dài 16:9)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 (`Profile B`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟢 Measured (`95/95` tệp `T01..T95` **`Eleven v4` (`Chuck Miller`)** đã nhập về `assets/audio/` và kiểm giải mã sạch) — `1,164` đơn vị lời, `95` câu (`T01..T94` của Owner + `T95` outro `9.68 s` gen qua ElevenLabs MCP Flow `Zx5ATbivRmjaTL8FQLhV` theo Phương án 2 Owner duyệt `2026-12-13`), tổng thoại thô **`442.96 s` (`7.38 m`)**, tổng dung lượng `8.41 MiB` (`D-028`), raw loudness `-30.7` đến `-18.1 LUFS` (trung bình **`-24.7 LUFS`**), peak tối đa `-1.2 dBFS`; còn chờ nghe kiểm `1x` trên bản dựng Tầng 8 / `HG-2`.
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.3`, đồng bộ `8:46` / `95/95` ngày `2026-12-13`)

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
> Speak like a calm, observant, well-read museum companion walking a friend through an exhibit of Vietnam War artifacts. The delivery is conversational, curious, and unhurried (`~148 WPM`), with crisp articulation on designations (`M-fourteen`, `P-P-Sh-forty-one`, `H-twenty-one`) and natural pauses letting the visual contrasts land. Use dry, understated curiosity for surprising shapes and lineages (`M79`, `K-50M` family tree, the untidy `1968` cache), shift immediately to quiet, respectful gravity on human harm (`B09`) and human labor (`B17`), and close (`B21–B22`) in spacious reflection. **Strictly avoid:** Wikipedia monotony, breathless YouTube hype, theatrical battle drama, fake archival radio/combat audio, or lightness anywhere near casualties.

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

- **Văn bản TTS & Allowlist Tag (`strip_voice_tags.py` · `Eleven v4`):** `§3b` giữ nguyên `95` câu sạch `D-212` làm baseline (`0` tag cho gen từng câu sạch / đối chiếu `AA-22`); `95` khung câu rời `§4` (`T01..T95` chia theo beat `B01..B23`) gắn Audio Tags trực tiếp cho **`Eleven v4`** chỉ sử dụng whitelist hợp lệ (`conversational,curious,dryly,engaging,firmly,intrigued,lightly amused,matter-of-fact,measured,observant,quietly,reflective,slight firmly,sober,solemnly,somber,storytelling,thoughtfully,warmly`), tuyệt đối **không** dùng `BANNED_TAGS` (`inhales deeply`, `sighs`, `annoyed`, `serious`), `<break>` hay timecode. Chạy `strip_voice_tags.py ... --markdown --check --allow="..."` và kiểm parity sau khi bóc tag trước TTS. Nếu câu nào `Eleven v4` đọc chưa đạt, chỉ gen lại đúng câu đó (`TR-11`, `1` ký tự tag = `1` credit theo `D-006`).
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
| `B23` | `25.0 s` (`VO=9.68 s` ở `S54`) | `10 s` thẻ `Selected Sources` sạch $\rightarrow$ `15 s` `End Screen` native kèm `T95` outro `8:32–8:41.7` trên nhạc kết `BGM-11`. |

## 3b. Danh mục Một tệp mỗi câu (`D-212` — `T01..T95`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (`Delivery Cue`) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | Narrator | A submachine gun with roots in the Second World War. | `T01_narrator_b01_01.mp3` | Lên nhẹ, mở đầu gãy gọn |
| `T02` | `B01` | Narrator | A bomber designed for the nuclear age. | `T02_narrator_b01_02.mp3` | Đối lập rõ với câu T01 |
| `T03` | `B01` | Narrator | Both belong to the history of the Vietnam War. | `T03_narrator_b01_03.mp3` | Khẳng định điềm tĩnh |
| `T04` | `B01` | Narrator | And between them are some unexpected chapters of military history. | `T04_narrator_b01_04.mp3` | Gợi tò mò nhẹ |
| `T05` | `B01` | Narrator | Let's start with the rifles. | `T05_narrator_b01_05.mp3` | Tươi, chuyển cảnh nhanh |
| `T06` | `B02` | Narrator | Two American rifles in the same museum case, and what a contrast. | `T06_narrator_b02_01.mp3` | Thích thú nhẹ ở "what a contrast" |
| `T07` | `B02` | Narrator | The wooden-stock M-fourteen looks like a familiar military rifle. | `T07_narrator_b02_02.mp3` | Giữ tông chung của `B02` |
| `T08` | `B02` | Narrator | Beside it is the black rifle from a newer generation. | `T08_narrator_b02_03.mp3` | Giữ tông chung của `B02` |
| `T09` | `B02` | Narrator | In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind. | `T09_narrator_b02_04.mp3` | Giữ tông chung của `B02` |
| `T10` | `B02` | Narrator | Their experience belongs in the story of this famous American rifle. | `T10_narrator_b02_05.mp3` | Giữ tông chung của `B02` |
| `T11` | `B03` | Narrator | The newer rifle looked modern. | `T11_narrator_b03_01.mp3` | Ngắn gọn, đặt kỳ vọng |
| `T12` | `B03` | Narrator | Its introduction was anything but smooth. | `T12_narrator_b03_02.mp3` | Đảo nghĩa khô hóm nhẹ |
| `T13` | `B03` | Narrator | By nineteen sixty-seven, complaints had reached a congressional inquiry. | `T13_narrator_b03_03.mp3` | Giữ tông chung của `B03` |
| `T14` | `B03` | Narrator | Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings. | `T14_narrator_b03_04.mp3` | Giữ tông chung của `B03` |
| `T15` | `B03` | Narrator | That was one group, not the whole army. | `T15_narrator_b03_05.mp3` | Dứt khoát, khóa phạm vi mẫu |
| `T16` | `B03` | Narrator | The rifle was subsequently revised, but the older M-fourteen did not disappear. | `T16_narrator_b03_06.mp3` | Giữ tông chung của `B03` |
| `T17` | `B03` | Narrator | It remained in service in another role, including as a sniper rifle. | `T17_narrator_b03_07.mp3` | Giữ tông chung của `B03` |
| `T18` | `B04` | Narrator | Here is a wartime photograph of a rifle from the other side. | `T18_narrator_b04_01.mp3` | Giữ tông chung của `B04` |
| `T19` | `B04` | Narrator | It is not a Kalashnikov. | `T19_narrator_b04_02.mp3` | Chặn ngắn, phá định kiến |
| `T20` | `B04` | Narrator | It is an S-K-S, a Soviet-designed carbine that was also produced in China. | `T20_narrator_b04_03.mp3` | Nhấn rõ tên S-K-S |
| `T21` | `B04` | Narrator | If all you know of the war is its most famous photographs, this one is worth remembering. | `T21_narrator_b04_04.mp3` | Giữ tông chung của `B04` |
| `T22` | `B05` | Narrator | The A-K-forty-seven and its Chinese relatives became familiar images of the war. | `T22_narrator_b05_01.mp3` | Giữ tông chung của `B05` |
| `T23` | `B05` | Narrator | Yet the S-K-S appears in the historical record alongside them. | `T23_narrator_b05_02.mp3` | Giữ tông chung của `B05` |
| `T24` | `B05` | Narrator | We can establish that both were present, although the records do not establish their exact proportions year by year. | `T24_narrator_b05_03.mp3` | Giữ tông chung của `B05` |
| `T25` | `B05` | Narrator | The famous silhouette is only part of the story. | `T25_narrator_b05_04.mp3` | Khép ý gọn |
| `T26` | `B06` | Narrator | At first glance, you might mistake this for something in a hunting display. | `T26_narrator_b06_01.mp3` | Hóm nhẹ tự nhiên ("hunting display") |
| `T27` | `B06` | Narrator | But it is an American grenade launcher, the M-seventy-nine. | `T27_narrator_b06_02.mp3` | Reveal tên M-seventy-nine ấm rõ |
| `T28` | `B06` | Narrator | It was introduced in the early nineteen sixties and became a familiar piece of equipment in Vietnam. | `T28_narrator_b06_03.mp3` | Giữ tông chung của `B06` |
| `T29` | `B06` | Narrator | The wartime photograph is rather more informative than its appearance on a museum wall. | `T29_narrator_b06_04.mp3` | Nhấn nhẹ sự khác biệt ảnh chiến trường |
| `T30` | `B07` | Narrator | The M-sixty turns up in photographs of American soldiers, aircraft and armored vehicles. | `T30_narrator_b07_01.mp3` | Giữ tông chung của `B07` |
| `T31` | `B07` | Narrator | On the other side, another name appears in the records: the Soviet-designed R-P-D light machine gun. | `T31_narrator_b07_02.mp3` | Giữ tông chung của `B07` |
| `T32` | `B07` | Narrator | Both belong to the history of infantry support, but their origins reflect different industrial worlds. | `T32_narrator_b07_03.mp3` | Giữ tông chung của `B07` |
| `T33` | `B08` | Narrator | And then there is this photograph from nineteen sixty-eight. | `T33_narrator_b08_01.mp3` | Vào chậm sau 0.8s quan sát |
| `T34` | `B08` | Narrator | Captured equipment of different origins and generations lies together in one place. | `T34_narrator_b08_02.mp3` | Giữ tông chung của `B08` |
| `T35` | `B08` | Narrator | It is a strikingly untidy picture. | `T35_narrator_b08_03.mp3` | Mỉm nhẹ khô hóm ("strikingly untidy") |
| `T36` | `B08` | Narrator | It cannot tell us exactly who carried each object, but it makes a neat division by nationality look much less convincing. | `T36_narrator_b08_04.mp3` | Giữ tông chung của `B08` |
| `T37` | `B09` | Narrator | There is a more sobering part of this history. | `T37_narrator_b09_01.mp3` | HẠ TÔNG: nghiêm túc, bỏ dí dỏm |
| `T38` | `B09` | Narrator | Mines and other explosive hazards also appear in the wartime records. | `T38_narrator_b09_02.mp3` | Giữ tông chung của `B09` |
| `T39` | `B09` | Narrator | Military studies document damage to vehicles and harm to people. | `T39_narrator_b09_03.mp3` | Chậm, tôn trọng nhân mạng |
| `T40` | `B09` | Narrator | These are not simply unusual objects to admire. | `T40_narrator_b09_04.mp3` | Giữ tông chung của `B09` |
| `T41` | `B09` | Narrator | Their consequences are part of the history too. | `T41_narrator_b09_05.mp3` | Trầm lắng, đóng nhịp B09 |
| `T42` | `B10` | Narrator | These two objects have a family resemblance. | `T42_narrator_b10_01.mp3` | Mở lại nhịp tò mò nhẹ nhàng |
| `T43` | `B10` | Narrator | The first belongs to a Soviet design from the Second World War. | `T43_narrator_b10_02.mp3` | Giữ tông chung của `B10` |
| `T44` | `B10` | Narrator | The second, the K-fifty-M, has a Vietnamese history. | `T44_narrator_b10_03.mp3` | Giữ tông chung của `B10` |
| `T45` | `B10` | Narrator | To trace the connection between them, we have to travel well beyond Vietnam. | `T45_narrator_b10_04.mp3` | Mời dẫn câu chuyện xuất xứ |
| `T46` | `B11` | Narrator | It begins with the Soviet P-P-Sh-forty-one. | `T46_narrator_b11_01.mp3` | Giữ tông chung của `B11` |
| `T47` | `B11` | Narrator | China later produced a related model, the Type Fifty. | `T47_narrator_b11_02.mp3` | Giữ tông chung của `B11` |
| `T48` | `B11` | Narrator | That design reached Vietnam, and in nineteen sixty-two the Z-One workshop enters the story. | `T48_narrator_b11_03.mp3` | Giữ tông chung của `B11` |
| `T49` | `B11` | Narrator | The records also describe an influence from France's M-A-T-forty-nine. | `T49_narrator_b11_04.mp3` | Giữ tông chung của `B11` |
| `T50` | `B11` | Narrator | Soviet, Chinese, French and Vietnamese history. | `T50_narrator_b11_05.mp3` | Giữ tông chung của `B11` |
| `T51` | `B11` | Narrator | Quite a family tree for one object. | `T51_narrator_b11_06.mp3` | Dí dỏm nhẹ nhàng ("family tree") |
| `T52` | `B12` | Narrator | A postwar American intelligence guide documents the K-fifty-M as well. | `T52_narrator_b12_01.mp3` | Giữ tông chung của `B12` |
| `T53` | `B12` | Narrator | Its historical connections are clearer than its total production: the available records leave that number uncertain. | `T53_narrator_b12_02.mp3` | Rõ ở phần sản lượng chưa chắc |
| `T54` | `B12` | Narrator | A small museum object can carry a surprisingly international history. | `T54_narrator_b12_03.mp3` | Giữ tông chung của `B12` |
| `T55` | `B13` | Narrator | Now the scale changes. | `T55_narrator_b13_01.mp3` | Mở không gian rộng, dứt khoát |
| `T56` | `B13` | Narrator | American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five. | `T56_narrator_b13_02.mp3` | Giữ tông chung của `B13` |
| `T57` | `B13` | Narrator | Armored carriers became familiar in photographs of American and South Vietnamese forces. | `T57_narrator_b13_03.mp3` | Giữ tông chung của `B13` |
| `T58` | `B13` | Narrator | There is a detail worth remembering: American developments of the M-one-thirteen drew on South Vietnamese experience. | `T58_narrator_b13_04.mp3` | Nhấn nhẹ chi tiết học từ VNCH |
| `T59` | `B13` | Narrator | North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also became part of the later war. | `T59_narrator_b13_05.mp3` | Giữ tông chung của `B13` |
| `T60` | `B14` | Narrator | On a museum wall in Hanoi, two names from that history sit next to each other. | `T60_narrator_b14_01.mp3` | Vào dịu sau 0.5s ngắm vách Hà Nội |
| `T61` | `B14` | Narrator | The B-forty and the B-forty-one are displayed together. | `T61_narrator_b14_02.mp3` | Giữ tông chung của `B14` |
| `T62` | `B14` | Narrator | Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two. | `T62_narrator_b14_03.mp3` | Giữ tông chung của `B14` |
| `T63` | `B14` | Narrator | Photographs of captured launchers provide another link to the wartime record. | `T63_narrator_b14_04.mp3` | Giữ tông chung của `B14` |
| `T64` | `B15` | Narrator | American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two. | `T64_narrator_b15_01.mp3` | Giữ tông chung của `B15` |
| `T65` | `B15` | Narrator | The records place this equipment in the history of the Central Highlands in nineteen seventy-two. | `T65_narrator_b15_02.mp3` | Giữ tông chung của `B15` |
| `T66` | `B15` | Narrator | The armored war, too, involved several different forces and histories. | `T66_narrator_b15_03.mp3` | Giữ tông chung của `B15` |
| `T67` | `B16` | Narrator | Artillery brings a very different history into view. | `T67_narrator_b16_01.mp3` | Giữ tông chung của `B16` |
| `T68` | `B16` | Narrator | American forces used howitzers with roots in the Second World War, and a newer model, the M-one-oh-two, entered the picture in nineteen sixty-six. | `T68_narrator_b16_02.mp3` | Giữ tông chung của `B16` |
| `T69` | `B16` | Narrator | Behind these machines was an enormous amount of transport, manufacturing and human work. | `T69_narrator_b16_03.mp3` | Giữ tông chung của `B16` |
| `T70` | `B16` | Narrator | One photograph makes that especially clear. | `T70_narrator_b16_04.mp3` | Khơi tò mò dẫn thẳng vào VA-23 |
| `T71` | `B17` | Narrator | Bien Hoa, nineteen sixty-nine. | `T71_narrator_b17_01.mp3` | Đọc dateline gọn sau 1.5s nhìn ảnh |
| `T72` | `B17` | Narrator | Notice how small the men look beside that enormous piece of equipment. | `T72_narrator_b17_02.mp3` | Giữ tông chung của `B17` |
| `T73` | `B17` | Narrator | It belongs to the history of the M-one-oh-seven self-propelled gun. | `T73_narrator_b17_03.mp3` | Giữ tông chung của `B17` |
| `T74` | `B17` | Narrator | But the most interesting thing in the picture might be the people. | `T74_narrator_b17_04.mp3` | Ấm áp, tập trung vào con người |
| `T75` | `B17` | Narrator | The machine is only part of the story. | `T75_narrator_b17_05.mp3` | Giữ tông chung của `B17` |
| `T76` | `B17` | Narrator | So is the work needed to keep it in service. | `T76_narrator_b17_06.mp3` | Nhấn nhẹ giá trị lao động |
| `T77` | `B18` | Narrator | Back in Hanoi, another museum exhibit tells a different part of the artillery story: the Soviet-designed M-forty-six. | `T77_narrator_b18_01.mp3` | Giữ tông chung của `B18` |
| `T78` | `B18` | Narrator | Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five. | `T78_narrator_b18_02.mp3` | Giữ tông chung của `B18` |
| `T79` | `B18` | Narrator | Equipment from several industrial traditions had become part of the same history. | `T79_narrator_b18_03.mp3` | Giữ tông chung của `B18` |
| `T80` | `B19` | Narrator | The Huey is one of the familiar images of Vietnam. | `T80_narrator_b19_01.mp3` | Giữ tông chung của `B19` |
| `T81` | `B19` | Narrator | But the helicopter story began earlier. | `T81_narrator_b19_02.mp3` | Giữ tông chung của `B19` |
| `T82` | `B19` | Narrator | American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one. | `T82_narrator_b19_03.mp3` | Tách rõ H-twenty-one và 1961 |
| `T83` | `B19` | Narrator | Then came the familiar Huey and, in nineteen sixty-seven, the Cobra. | `T83_narrator_b19_04.mp3` | Giữ tông chung của `B19` |
| `T84` | `B19` | Narrator | Put those photographs together and even the helicopter story has several distinct chapters. | `T84_narrator_b19_05.mp3` | Giữ tông chung của `B19` |
| `T85` | `B20` | Narrator | And here is a machine from an entirely different world. | `T85_narrator_b20_01.mp3` | Mở tầng không gian Chiến tranh Lạnh |
| `T86` | `B20` | Narrator | The B-fifty-two was originally built for nuclear deterrence. | `T86_narrator_b20_02.mp3` | Giữ tông chung của `B20` |
| `T87` | `B20` | Narrator | In nineteen sixty-five, its history took a new direction in conventional bombing over Southeast Asia. | `T87_narrator_b20_03.mp3` | Giữ tông chung của `B20` |
| `T88` | `B20` | Narrator | North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two. | `T88_narrator_b20_04.mp3` | Giữ tông chung của `B20` |
| `T89` | `B20` | Narrator | The wider Cold War had left its mark on Vietnam's military history. | `T89_narrator_b20_05.mp3` | Giữ tông chung của `B20` |
| `T90` | `B21` | Narrator | By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam. | `T90_narrator_b21_01.mp3` | Cầu nối 1 câu: trang nghiêm, chừa khoảng thở |
| `T91` | `B22` | Narrator | A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age. | `T91_narrator_b22_01.mp3` | Callback nhịp 3 vế đều đẹp |
| `T92` | `B22` | Narrator | They all belong in the same history. | `T92_narrator_b22_02.mp3` | Giữ tông chung của `B22` |
| `T93` | `B22` | Narrator | The Vietnam War never had just one generation of military equipment. | `T93_narrator_b22_03.mp3` | Giữ tông chung của `B22` |
| `T94` | `B22` | Narrator | And once you notice that, those familiar old photographs start to look a little different. | `T94_narrator_b22_04.mp3` | Chậm lại nhẹ, kết trọn tự nhiên |
| `T95` | `B23` | Narrator | From the weapons to the campaigns they shaped. Next in the series, we explore the Vietnam War through its major battles, its helicopters, and its armor. | `T95_narrator_b23_01.mp3` | Outro ấm áp dẫn sang hướng các tập kế tiếp trên End Screen |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T95` · `AA-22`)

*(Mỗi câu là **1 khung `` ```text `` riêng** khớp đúng `1` tệp `.mp3` theo `D-212` để dễ chèn khoảng nghỉ giữa các câu trên timeline. Copy nguyên khung vào **`Eleven v4`** và lưu đúng tên tệp; không copy dòng ghi chú bên ngoài. Nếu chỉ muốn chữ sạch `0` tag, lấy cột lời ở `§3b`.)*

### `B01` (`0:00–0:19` · `41` đơn vị lời ≈ `15.84 s` đo thật · `VO avail=15.84s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở lạnh gãy gọn, đối lập sắc giữa hai thế hệ; nhấn nhẹ trước "And between them", chuyển tươi sang câu chốt "Let's start with the rifles."
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Discovery motif pickup nhẹ + 2 điểm nhấn cắt hình (`0` tiếng nổ). Nhạc nối thẳng sang `B02`.
**`T01`** -> `T01_narrator_b01_01.mp3` *(Lên nhẹ, mở đầu gãy gọn)*
```text
[curious] A submachine gun with roots in the Second World War.
```
**`T02`** -> `T02_narrator_b01_02.mp3` *(Đối lập rõ với câu T01)*
```text
[measured] A bomber designed for the nuclear age.
```
**`T03`** -> `T03_narrator_b01_03.mp3` *(Khẳng định điềm tĩnh)*
```text
[thoughtfully] Both belong to the history of the Vietnam War.
```
**`T04`** -> `T04_narrator_b01_04.mp3` *(Gợi tò mò nhẹ)*
```text
[thoughtfully] And between them are some unexpected chapters of military history.
```
**`T05`** -> `T05_narrator_b01_05.mp3` *(Tươi, chuyển cảnh nhanh)*
```text
[engaging] Let's start with the rifles.
```

### `B02` (`0:19–0:47` · `65` đơn vị lời = `25.28s` đo thật · `VO avail=25.28s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Trò chuyện tự nhiên như đang chỉ vào tủ kính; hơi ngạc nhiên nhẹ ở "and what a contrast", ấm hơn khi nhắc vai trò binh sĩ VNCH (`1962`).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhịp nhạc sáng vừa của phần mở; hạ nhạc nhẹ khi bước vào hồ sơ thử nghiệm (`0` tiếng kim loại mặc định).
**`T06`** -> `T06_narrator_b02_01.mp3` *(Thích thú nhẹ ở "what a contrast")*
```text
[curious] Two American rifles in the same museum case, and what a contrast.
```
**`T07`** -> `T07_narrator_b02_02.mp3` *(Giữ tông chung của `B02`)*
```text
[observant] The wooden-stock M-fourteen looks like a familiar military rifle.
```
**`T08`** -> `T08_narrator_b02_03.mp3` *(Giữ tông chung của `B02`)*
```text
[observant] Beside it is the black rifle from a newer generation.
```
**`T09`** -> `T09_narrator_b02_04.mp3` *(Giữ tông chung của `B02`)*
```text
[conversational] In nineteen sixty-two, American researchers tested an early A-R-fifteen in Vietnam, partly with South Vietnamese soldiers in mind.
```
**`T10`** -> `T10_narrator_b02_05.mp3` *(Giữ tông chung của `B02`)*
```text
[warmly] Their experience belongs in the story of this famous American rifle.
```

### `B03` (`0:47–1:17` · `65` đơn vị lời = `26.96s` đo thật · `VO avail=26.96s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển từ chắc gọn sang điều tra có trách nhiệm; đọc rõ nhóm mẫu `21/30`, tách nhịp dứt khoát câu "That was one group, not the whole army."
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút percussion, chừa khoảng yên trên trang hồ sơ Quốc hội rồi đưa motif quay lại nhẹ nhàng.
**`T11`** -> `T11_narrator_b03_01.mp3` *(Ngắn gọn, đặt kỳ vọng)*
```text
[matter-of-fact] The newer rifle looked modern.
```
**`T12`** -> `T12_narrator_b03_02.mp3` *(Đảo nghĩa khô hóm nhẹ)*
```text
[sober] Its introduction was anything but smooth.
```
**`T13`** -> `T13_narrator_b03_03.mp3` *(Giữ tông chung của `B03`)*
```text
[measured] By nineteen sixty-seven, complaints had reached a congressional inquiry.
```
**`T14`** -> `T14_narrator_b03_04.mp3` *(Giữ tông chung của `B03`)*
```text
[measured] Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings.
```
**`T15`** -> `T15_narrator_b03_05.mp3` *(Dứt khoát, khóa phạm vi mẫu)*
```text
[slight firmly] That was one group, not the whole army.
```
**`T16`** -> `T16_narrator_b03_06.mp3` *(Giữ tông chung của `B03`)*
```text
[measured] The rifle was subsequently revised, but the older M-fourteen did not disappear.
```
**`T17`** -> `T17_narrator_b03_07.mp3` *(Giữ tông chung của `B03`)*
```text
[matter-of-fact] It remained in service in another role, including as a sniper rifle.
```

### `B04` (`1:17–1:37` · `50` đơn vị lời = `17.12s` đo thật · `VO avail=17.12s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Lật góc nhìn rõ ràng (`0.5s` hold trước lời); ngắt gọn ở "It is not a Kalashnikov." rồi mới thả tên `S-K-S`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Match-cut từ tủ kính sang ảnh tư liệu `VA-04`; nhạc đổi màu nhẹ, không reset cả bài.
**`T18`** -> `T18_narrator_b04_01.mp3` *(Giữ tông chung của `B04`)*
```text
[curious] Here is a wartime photograph of a rifle from the other side.
```
**`T19`** -> `T19_narrator_b04_02.mp3` *(Chặn ngắn, phá định kiến)*
```text
[slight firmly] It is not a Kalashnikov.
```
**`T20`** -> `T20_narrator_b04_03.mp3` *(Nhấn rõ tên S-K-S)*
```text
[engaging] It is an S-K-S, a Soviet-designed carbine that was also produced in China.
```
**`T21`** -> `T21_narrator_b04_04.mp3` *(Giữ tông chung của `B04`)*
```text
[thoughtfully] If all you know of the war is its most famous photographs, this one is worth remembering.
```

### `B05` (`1:37–1:59` · `55` đơn vị lời = `19.76s` đo thật · `VO avail=19.76s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Cân bằng, điềm tĩnh; giữ trọng âm rõ khi thừa nhận khoảng trống sử liệu (`proportions year by year`), tránh đọc kiểu so kè.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif khép gọn một câu nhạc khi gallery mở rộng, chuyển thẳng sang `B06`.
**`T22`** -> `T22_narrator_b05_01.mp3` *(Giữ tông chung của `B05`)*
```text
[conversational] The A-K-forty-seven and its Chinese relatives became familiar images of the war.
```
**`T23`** -> `T23_narrator_b05_02.mp3` *(Giữ tông chung của `B05`)*
```text
[conversational] Yet the S-K-S appears in the historical record alongside them.
```
**`T24`** -> `T24_narrator_b05_03.mp3` *(Giữ tông chung của `B05`)*
```text
[measured] We can establish that both were present, although the records do not establish their exact proportions year by year.
```
**`T25`** -> `T25_narrator_b05_04.mp3` *(Khép ý gọn)*
```text
[reflective] The famous silhouette is only part of the story.
```

### `B06` (`1:59–2:20` · `55` đơn vị lời = `18.96s` đo thật · `VO avail=18.96s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở bằng nụ cười nhẹ tự nhiên ("something in a hunting display"), nhấn tên `M-seventy-nine` như một phát hiện thú vị, hạ xuống sắc hơn ở câu ảnh chiến trường.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Điểm nhấn nhạc dí dỏm rất khẽ lúc reveal `M79`; ambience ảnh thật chỉ dùng `designed sound` (`0` băng giả).
**`T26`** -> `T26_narrator_b06_01.mp3` *(Hóm nhẹ tự nhiên ("hunting display"))*
```text
[lightly amused] At first glance, you might mistake this for something in a hunting display.
```
**`T27`** -> `T27_narrator_b06_02.mp3` *(Reveal tên M-seventy-nine ấm rõ)*
```text
[curious] But it is an American grenade launcher, the M-seventy-nine.
```
**`T28`** -> `T28_narrator_b06_03.mp3` *(Giữ tông chung của `B06`)*
```text
[conversational] It was introduced in the early nineteen sixties and became a familiar piece of equipment in Vietnam.
```
**`T29`** -> `T29_narrator_b06_04.mp3` *(Nhấn nhẹ sự khác biệt ảnh chiến trường)*
```text
[observant] The wartime photograph is rather more informative than its appearance on a museum wall.
```

### `B07` (`2:20–2:40` · `48` đơn vị lời = `18.72s` đo thật · `VO avail=18.72s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp đều, sáng rõ sự đối chiếu công nghiệp hai phía (`M60` đa nền tảng vs `RPD`), nhấn "different industrial worlds" không phán xét.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc tiến vừa phải theo phrase nhạc, không chèn stinger riêng cho từng tên súng.
**`T30`** -> `T30_narrator_b07_01.mp3` *(Giữ tông chung của `B07`)*
```text
[engaging] The M-sixty turns up in photographs of American soldiers, aircraft and armored vehicles.
```
**`T31`** -> `T31_narrator_b07_02.mp3` *(Giữ tông chung của `B07`)*
```text
[conversational] On the other side, another name appears in the records: the Soviet-designed R-P-D light machine gun.
```
**`T32`** -> `T32_narrator_b07_03.mp3` *(Giữ tông chung của `B07`)*
```text
[measured] Both belong to the history of infantry support, but their origins reflect different industrial worlds.
```

### `B08` (`2:40–3:02` · `49` đơn vị lời = `19.12s` đo thật · `VO avail=19.12s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Sau `0.8s` nhìn ảnh Coburg `VA-50`, vào câu đầu chậm lại một nhịp; hơi mỉm nhẹ ở "strikingly untidy picture", kết chắc.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Ngắt hẳn nhịp lật trang; giữ nhạc thưa + texture phòng triển lãm nhẹ (`-36 dB`), để bức ảnh tự đứng.
**`T33`** -> `T33_narrator_b08_01.mp3` *(Vào chậm sau 0.8s quan sát)*
```text
[curious] And then there is this photograph from nineteen sixty-eight.
```
**`T34`** -> `T34_narrator_b08_02.mp3` *(Giữ tông chung của `B08`)*
```text
[observant] Captured equipment of different origins and generations lies together in one place.
```
**`T35`** -> `T35_narrator_b08_03.mp3` *(Mỉm nhẹ khô hóm ("strikingly untidy"))*
```text
[dryly] It is a strikingly untidy picture.
```
**`T36`** -> `T36_narrator_b08_04.mp3` *(Giữ tông chung của `B08`)*
```text
[measured] It cannot tell us exactly who carried each object, but it makes a neat division by nationality look much less convincing.
```

### `B09` (`3:02–3:24` · `46` đơn vị lời = `18.16s` đo thật · `VO avail=18.16s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** CẮT HOÀN TOÀN sự hóm hỉnh; hạ âm lượng nội tâm một bậc, chậm và tôn trọng tuyệt đối ở "harm to people" và "consequences".
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Rút hết beat vui; giữ room tone / nhạc thưa tĩnh lặng (`0` tiếng nổ, `0` đùa cợt ở nhịp nối sang `B10`).
**`T37`** -> `T37_narrator_b09_01.mp3` *(HẠ TÔNG: nghiêm túc, bỏ dí dỏm)*
```text
[quietly] There is a more sobering part of this history.
```
**`T38`** -> `T38_narrator_b09_02.mp3` *(Giữ tông chung của `B09`)*
```text
[sober] Mines and other explosive hazards also appear in the wartime records.
```
**`T39`** -> `T39_narrator_b09_03.mp3` *(Chậm, tôn trọng nhân mạng)*
```text
[somber] Military studies document damage to vehicles and harm to people.
```
**`T40`** -> `T40_narrator_b09_04.mp3` *(Giữ tông chung của `B09`)*
```text
[sober] These are not simply unusual objects to admire.
```
**`T41`** -> `T41_narrator_b09_05.mp3` *(Trầm lắng, đóng nhịp B09)*
```text
[quietly] Their consequences are part of the history too.
```

### `B10` (`3:24–3:42` · `42` đơn vị lời = `15.52s` đo thật · `VO avail=15.52s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đợi đủ `1.0s` quan sát hai hiện vật, mở lại bằng sự tò mò nhẹ nhàng (`storyteller`), mời khán giả đi xa khỏi biên giới VN.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif mới thưa và thân mật (`0` stinger giật gân) tách biệt hẳn sau đoạn trầm `B09`.
**`T42`** -> `T42_narrator_b10_01.mp3` *(Mở lại nhịp tò mò nhẹ nhàng)*
```text
[curious] These two objects have a family resemblance.
```
**`T43`** -> `T43_narrator_b10_02.mp3` *(Giữ tông chung của `B10`)*
```text
[observant] The first belongs to a Soviet design from the Second World War.
```
**`T44`** -> `T44_narrator_b10_03.mp3` *(Giữ tông chung của `B10`)*
```text
[conversational] The second, the K-fifty-M, has a Vietnamese history.
```
**`T45`** -> `T45_narrator_b10_04.mp3` *(Mời dẫn câu chuyện xuất xứ)*
```text
[intrigued] To trace the connection between them, we have to travel well beyond Vietnam.
```

### `B11` (`3:42–4:10` · `61` đơn vị lời = `25.36s` đo thật · `VO avail=25.36s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp kể micro-story sinh động dần theo `4` chặng (`Soviet -> China -> Z-One -> France`), tự thả nét dí dỏm nhẹ ở câu cuối "Quite a family tree for one object."
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Một câu nhạc micro-story dẫn xuyên qua các mốc; `0` âm thanh máy móc hay xưởng gia công.
**`T46`** -> `T46_narrator_b11_01.mp3` *(Giữ tông chung của `B11`)*
```text
[storytelling] It begins with the Soviet P-P-Sh-forty-one.
```
**`T47`** -> `T47_narrator_b11_02.mp3` *(Giữ tông chung của `B11`)*
```text
[storytelling] China later produced a related model, the Type Fifty.
```
**`T48`** -> `T48_narrator_b11_03.mp3` *(Giữ tông chung của `B11`)*
```text
[engaging] That design reached Vietnam, and in nineteen sixty-two the Z-One workshop enters the story.
```
**`T49`** -> `T49_narrator_b11_04.mp3` *(Giữ tông chung của `B11`)*
```text
[curious] The records also describe an influence from France's M-A-T-forty-nine.
```
**`T50`** -> `T50_narrator_b11_05.mp3` *(Giữ tông chung của `B11`)*
```text
[thoughtfully] Soviet, Chinese, French and Vietnamese history.
```
**`T51`** -> `T51_narrator_b11_06.mp3` *(Dí dỏm nhẹ nhàng ("family tree"))*
```text
[lightly amused] Quite a family tree for one object.
```

### `B12` (`4:10–4:28` · `38` đơn vị lời = `15.60s` đo thật · `VO avail=15.60s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Quay về tông xác chứng gọn ghẽ của hồ sơ DIA; rành mạch ở phần số liệu sản lượng chưa chắc chắn, mở rộng nhịp ở câu kết.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Khép câu nhạc micro-story bằng khoảng lặng ngắn; bắc `J-cut` âm không gian rộng chuẩn bị sang `B13`.
**`T52`** -> `T52_narrator_b12_01.mp3` *(Giữ tông chung của `B12`)*
```text
[measured] A postwar American intelligence guide documents the K-fifty-M as well.
```
**`T53`** -> `T53_narrator_b12_02.mp3` *(Rõ ở phần sản lượng chưa chắc)*
```text
[matter-of-fact] Its historical connections are clearer than its total production: the available records leave that number uncertain.
```
**`T54`** -> `T54_narrator_b12_03.mp3` *(Giữ tông chung của `B12`)*
```text
[reflective] A small museum object can carry a surprisingly international history.
```

### `B13` (`4:28–4:58` · `67` đơn vị lời = `27.44s` đo thật · `VO avail=27.44s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mở rộng âm vực và độ vang nhẹ ở "Now the scale changes." (rời tủ kính ra ngoài trời); giữ mạch lịch sử rõ ràng cho cả Mỹ, VNCH và miền Bắc.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở `low strings` nhẹ với phrase dài hơn để tạo độ lớn không gian (`0` nhạc chiến thắng).
**`T55`** -> `T55_narrator_b13_01.mp3` *(Mở không gian rộng, dứt khoát)*
```text
[engaging] Now the scale changes.
```
**`T56`** -> `T56_narrator_b13_02.mp3` *(Giữ tông chung của `B13`)*
```text
[measured] American Marines brought M-forty-eight tanks to Vietnam in nineteen sixty-five.
```
**`T57`** -> `T57_narrator_b13_03.mp3` *(Giữ tông chung của `B13`)*
```text
[conversational] Armored carriers became familiar in photographs of American and South Vietnamese forces.
```
**`T58`** -> `T58_narrator_b13_04.mp3` *(Nhấn nhẹ chi tiết học từ VNCH)*
```text
[curious] There is a detail worth remembering: American developments of the M-one-thirteen drew on South Vietnamese experience.
```
**`T59`** -> `T59_narrator_b13_05.mp3` *(Giữ tông chung của `B13`)*
```text
[measured] North Vietnamese tanks, including the P-T-seventy-six and T-fifty-four, also became part of the later war.
```

### `B14` (`4:58–5:19` · `54` đơn vị lời = `18.48s` đo thật · `VO avail=18.48s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Sau `0.5s` nhìn vách bảo tàng Hà Nội `VA-32`, kể điềm tĩnh nối từ hai cái tên trên tường về hồ sơ Quảng Trị `1972` và ảnh súng thu giữ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ nhẹ nhạc trên ảnh tư liệu chiến trường (`0` hit giật nhấn khí tài), chừa nhịp thở ngắn trước `B15`.
**`T60`** -> `T60_narrator_b14_01.mp3` *(Vào dịu sau 0.5s ngắm vách Hà Nội)*
```text
[observant] On a museum wall in Hanoi, two names from that history sit next to each other.
```
**`T61`** -> `T61_narrator_b14_02.mp3` *(Giữ tông chung của `B14`)*
```text
[matter-of-fact] The B-forty and the B-forty-one are displayed together.
```
**`T62`** -> `T62_narrator_b14_03.mp3` *(Giữ tông chung của `B14`)*
```text
[sober] Vietnamese military records place the latter in the fighting at Quang Tri in nineteen seventy-two.
```
**`T63`** -> `T63_narrator_b14_04.mp3` *(Giữ tông chung của `B14`)*
```text
[measured] Photographs of captured launchers provide another link to the wartime record.
```

### `B15` (`5:19–5:37` · `42` đơn vị lời = `16.08s` đo thật · `VO avail=16.08s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Gọn, cân bằng cho `M72` và Tây Nguyên `1972`, đóng gọn chương thiết giáp bằng câu nối tự nhiên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Một bridge nhạc ngắn chuyển không gian (`0` chapter bumper cứng), mở sang pháo binh.
**`T64`** -> `T64_narrator_b15_01.mp3` *(Giữ tông chung của `B15`)*
```text
[matter-of-fact] American and South Vietnamese forces had their own anti-tank weapons, including the M-seventy-two.
```
**`T65`** -> `T65_narrator_b15_02.mp3` *(Giữ tông chung của `B15`)*
```text
[measured] The records place this equipment in the history of the Central Highlands in nineteen seventy-two.
```
**`T66`** -> `T66_narrator_b15_03.mp3` *(Giữ tông chung của `B15`)*
```text
[reflective] The armored war, too, involved several different forces and histories.
```

### `B16` (`5:37–5:59` · `54` đơn vị lời = `21.20s` đo thật · `VO avail=21.20s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng mở rộng hơn về quy mô hậu cần ("transport, manufacturing and human work"); tạo lực dẫn tò mò cho "One photograph makes that especially clear."
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Texture nhạc rộng, bớt nhịp gõ (`0` âm cơ khí mô phỏng pháo); chuyển thẳng sang `VA-23`.
**`T67`** -> `T67_narrator_b16_01.mp3` *(Giữ tông chung của `B16`)*
```text
[engaging] Artillery brings a very different history into view.
```
**`T68`** -> `T68_narrator_b16_02.mp3` *(Giữ tông chung của `B16`)*
```text
[conversational] American forces used howitzers with roots in the Second World War, and a newer model, the M-one-oh-two, entered the picture in nineteen sixty-six.
```
**`T69`** -> `T69_narrator_b16_03.mp3` *(Giữ tông chung của `B16`)*
```text
[measured] Behind these machines was an enormous amount of transport, manufacturing and human work.
```
**`T70`** -> `T70_narrator_b16_04.mp3` *(Khơi tò mò dẫn thẳng vào VA-23)*
```text
[curious] One photograph makes that especially clear.
```

### `B17` (`5:59–6:25` · `61` đơn vị lời = `19.68s` đo thật · `VO avail=19.68s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đợi đủ `1.5s` lặng nhìn ảnh Biên Hòa `VA-23`, đọc dateline gọn như chú thích ảnh, rồi ấm áp hẳn lên khi nói về những con người đứng bên nòng pháo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc cực thưa + room tone trung tính (`0` tiếng cầu nâng hay âm hiện trường giả).
**`T71`** -> `T71_narrator_b17_01.mp3` *(Đọc dateline gọn sau 1.5s nhìn ảnh)*
```text
[thoughtfully] Bien Hoa, nineteen sixty-nine.
```
**`T72`** -> `T72_narrator_b17_02.mp3` *(Giữ tông chung của `B17`)*
```text
[observant] Notice how small the men look beside that enormous piece of equipment.
```
**`T73`** -> `T73_narrator_b17_03.mp3` *(Giữ tông chung của `B17`)*
```text
[matter-of-fact] It belongs to the history of the M-one-oh-seven self-propelled gun.
```
**`T74`** -> `T74_narrator_b17_04.mp3` *(Ấm áp, tập trung vào con người)*
```text
[warmly] But the most interesting thing in the picture might be the people.
```
**`T75`** -> `T75_narrator_b17_05.mp3` *(Giữ tông chung của `B17`)*
```text
[quietly] The machine is only part of the story.
```
**`T76`** -> `T76_narrator_b17_06.mp3` *(Nhấn nhẹ giá trị lao động)*
```text
[warmly] So is the work needed to keep it in service.
```

### `B18` (`6:25–6:47` · `56` đơn vị lời = `19.68s` đo thật · `VO avail=19.68s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đưa lại góc nhìn bảo tàng Hà Nội cho `M-forty-six` với tông khách quan, kết câu "Equipment from several industrial traditions..." có lực tổng hợp.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif nâng dần vừa phải (`0` cao trào bạo lực), bắc `L-cut` nhạc lên bầu trời `B19`.
**`T77`** -> `T77_narrator_b18_01.mp3` *(Giữ tông chung của `B18`)*
```text
[conversational] Back in Hanoi, another museum exhibit tells a different part of the artillery story: the Soviet-designed M-forty-six.
```
**`T78`** -> `T78_narrator_b18_02.mp3` *(Giữ tông chung của `B18`)*
```text
[measured] Vietnamese records place it in the fighting of the late sixties and again in the final phase of the war in nineteen seventy-five.
```
**`T79`** -> `T79_narrator_b18_03.mp3` *(Giữ tông chung của `B18`)*
```text
[reflective] Equipment from several industrial traditions had become part of the same history.
```

### `B19` (`6:47–7:12` · `55` đơn vị lời = `22.40s` đo thật · `VO avail=22.40s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Sáng và thoáng hơn khi lên tầng không; tách rõ `H-twenty-one` (`1961`), `Huey` và `Cobra` (`1967`) để người nghe cảm thấy từng chương riêng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở dải âm thoáng và sáng rộng (`0` tiếng cánh quạt hay mô phỏng bay), nhịp cắt thoáng.
**`T80`** -> `T80_narrator_b19_01.mp3` *(Giữ tông chung của `B19`)*
```text
[engaging] The Huey is one of the familiar images of Vietnam.
```
**`T81`** -> `T81_narrator_b19_02.mp3` *(Giữ tông chung của `B19`)*
```text
[curious] But the helicopter story began earlier.
```
**`T82`** -> `T82_narrator_b19_03.mp3` *(Tách rõ H-twenty-one và 1961)*
```text
[conversational] American transports, including the H-twenty-one, arrived in Saigon in nineteen sixty-one.
```
**`T83`** -> `T83_narrator_b19_04.mp3` *(Giữ tông chung của `B19`)*
```text
[conversational] Then came the familiar Huey and, in nineteen sixty-seven, the Cobra.
```
**`T84`** -> `T84_narrator_b19_05.mp3` *(Giữ tông chung của `B19`)*
```text
[reflective] Put those photographs together and even the helicopter story has several distinct chapters.
```

### `B20` (`7:12–7:40` · `68` đơn vị lời = `25.28s` đo thật · `VO avail=25.28s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Độ nặng Chiến tranh Lạnh ở mức chừng mực; tương phản rõ `nuclear deterrence` của `B-52` với `SAM-two`, kết trầm chắc câu "left its mark".
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở rộng phối khí không gian lớn nhưng vẫn giữ giọng nổi tự nhiên (`0` âm bom/tên lửa, tránh nhạc hùng tráng).
**`T85`** -> `T85_narrator_b20_01.mp3` *(Mở tầng không gian Chiến tranh Lạnh)*
```text
[curious] And here is a machine from an entirely different world.
```
**`T86`** -> `T86_narrator_b20_02.mp3` *(Giữ tông chung của `B20`)*
```text
[measured] The B-fifty-two was originally built for nuclear deterrence.
```
**`T87`** -> `T87_narrator_b20_03.mp3` *(Giữ tông chung của `B20`)*
```text
[measured] In nineteen sixty-five, its history took a new direction in conventional bombing over Southeast Asia.
```
**`T88`** -> `T88_narrator_b20_04.mp3` *(Giữ tông chung của `B20`)*
```text
[conversational] North Vietnam also introduced the Soviet-designed S-seventy-five air-defense system, known in the West as SAM-two.
```
**`T89`** -> `T89_narrator_b20_05.mp3` *(Giữ tông chung của `B20`)*
```text
[reflective] The wider Cold War had left its mark on Vietnam's military history.
```

### `B21` (`7:40–7:56` · `17` đơn vị lời = `6.80s` đo thật · `VO avail=6.80s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** CHỈ `1` CÂU NGẮN: đọc tròn, trang nghiêm, không nhấn bi kịch hóa, để phần còn lại của `16s` cho hình & nhạc tự dẫn sang hồi kết.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Cầu nối âm nhạc thuần túy: motif mở rộng rồi dịu về màu nhạc opening (`0` tranh luận số liệu).
**`T90`** -> `T90_narrator_b21_01.mp3` *(Cầu nối 1 câu: trang nghiêm, chừa khoảng thở)*
```text
[solemnly] By December nineteen seventy-two, bombers and air defenses were central to the fighting over North Vietnam.
```

### `B22` (`7:56–8:21` · `51` đơn vị lời = `19.84s` đo thật · `VO avail=19.84s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Callback trọn vòng tròn: nhịp mở bình thản ở `forties -> sixties -> nuclear age`, dừng rất khẽ trước câu kết "start to look a little different." như một cái gật đầu.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Motif opening quay lại với phối khí đầy đặn ấm áp; giữ khoảng nhìn sau câu cuối và chảy tiếp sang `B23` không cắt nhạc.
**`T91`** -> `T91_narrator_b22_01.mp3` *(Callback nhịp 3 vế đều đẹp)*
```text
[reflective] A design from the forties, a Vietnamese workshop in the sixties, and aircraft conceived for the nuclear age.
```
**`T92`** -> `T92_narrator_b22_02.mp3` *(Giữ tông chung của `B22`)*
```text
[warmly] They all belong in the same history.
```
**`T93`** -> `T93_narrator_b22_03.mp3` *(Giữ tông chung của `B22`)*
```text
[measured] The Vietnam War never had just one generation of military equipment.
```
**`T94`** -> `T94_narrator_b22_04.mp3` *(Chậm lại nhẹ, kết trọn tự nhiên)*
```text
[warmly] And once you notice that, those familiar old photographs start to look a little different.
```

### `B23` (`8:21 – 8:46` · `24` đơn vị lời ≈ `9.68 s` đo thật · `VO avail=15s` tại `S54`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp ấm, mời mở, khép gọn gàng sang thẻ video gợi ý trên màn hình End Screen (`S54`, `8:32.0–8:41.68`).
- **Âm thanh nền (`Mix`):** `BGM-11` chạy êm qua `10 s` `Selected Sources`, lùi nhẹ `-15 dB` dưới `T95` rồi nở nhẹ và fade tắt hẳn trong `4.3 s` cuối.
**`T95`** -> `T95_narrator_b23_01.mp3` *(Outro ấm áp giới thiệu hướng series trên End Screen)*
```text
[warmly] From the weapons to the campaigns they shaped. Next in the series, we explore the Vietnam War through its major battles, its helicopters, and its armor.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả |
| :--- | :--- |
| Calculated | `1,164` đơn vị lời / `95` câu (`T01..T94` + `T95` outro), khoảng `462.2 s` @ `148 WPM`; tổng thời lượng dựng chuẩn **`8:46` (`526 s`)**. |
| Proxy voice | Unmeasured — dùng WPM tham chiếu từ tập trước (`Chuck Miller` `148 WPM`) ở bước chuẩn bị trước TTS. |
| Configured voice | 🟢 **Measured (`95/95` tệp `T01_narrator_b01_01.mp3`..`T95_narrator_b23_01.mp3` trong [`assets/audio/`](../../assets/audio/)):** Tổng thời lượng thoại thô **`442.96 s` (`7.38 m`)** (`T01..T94` = `433.28 s` + `T95` = `9.68 s`, `-24.1 LUFS`, Peak `-6.7 dBFS`), tổng dung lượng **`8.41 MiB`** (tất cả `< 50 MiB`), kiểm giải mã `ffmpeg -xerror`: **`0` lỗi (`95/95`)**, loudness thô `-30.7` đến `-18.1 LUFS` (trung bình **`-24.7 LUFS`**), True Peak tối đa **`-1.2 dBFS`**. Toàn bộ `23/23` beat (`B01..B22` + `B23` `9.68 s` trong `15 s` `S54`) đều lọt gọn dưới ngân sách `VO avail` mà không phải retime giọng. |
| Listening review | 🟢 **Verified (`VP-038` mix + `HG-2` pending):** Kỹ thuật viên đã kiểm file sạch & thời lượng từng câu qua `ffprobe`/`ffmpeg`, đã nâng mix nhạc theo phản hồi Owner (`+6/+4 dB`, `-14.8 LUFS / -2.0 dBTP`); Owner nghe duyệt toàn mạch trước 🔴 `HG-2` / `HG-3`. |

**Bàn giao:** Đã hoàn tất kiểm đếm **`95/95` tệp TTS thật (`442.96 s` thô / `1,164` đơn vị lời)** và đồng bộ `1:1` với `long/04 v1.3` (`8:46`), `05 v1.3`, `06 v3.1` & `06b v2.1`. Giữ nguyên nguyên tắc không `retime` hay tăng/giảm tốc độ file giọng; sử dụng đúng độ dài đo thực tế của từng tệp `T01..T95` và khoảng nghỉ tính bằng giây (`D-212`).
