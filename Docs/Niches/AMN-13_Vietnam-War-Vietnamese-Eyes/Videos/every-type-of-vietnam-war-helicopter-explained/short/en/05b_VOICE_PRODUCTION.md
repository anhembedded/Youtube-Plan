# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** Why Early Vietnam Helicopters Bent Like Bananas (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟡 Draft *(Văn bản khóa `7/7` câu `T01..T07`, chờ gen TTS & nghe kiểm `1x`)*
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, `100` đơn vị lời, đồng bộ `0:56` / `B01..B05`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & ElevenLabs AI Parameters)

### Phương án Giọng đọc (Quyết định chọn nhà cung cấp/thu âm thuộc về Owner):
- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp chuẩn `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** — hoặc giọng người thật do Owner chọn trước Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho ElevenLabs (`Chuck Miller` · *Historical Aviation Adventure Short*):
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` *(giữ nhất quán cùng bản dài `EP-03` & `EP-01`)* | Ấm, rõ từng từ, có độ tò mò nhẹ nhàng chứ không gào thét kiểu Shorts câu view. |
| **Engine / Model** | **`Eleven v4`** (`§4` dùng Audio Tags allowlist hoặc gen câu sạch từ `§3b`; không dùng `<break>` SSML) | Giữ `0` tag lạ trong file sạch `§3b` (`D-212`). |
| **Speed (`WPM`)** | **`1.02 – 1.05`** (`~165 WPM` `basis=effective`, đúng dải `160–180 WPM` tại `03_STYLE_GUIDE.md` §4.2) | Nhịp thoáng nhưng sáng rõ trên loa điện thoại, không nén tốc độ nhân tạo. |
| **Stability / Similarity / Style** | Stability **`0.55–0.65`** · Similarity **`0.75–0.80`** · Style **`0.15–0.22`** · Speaker Boost **`On`** | Đủ điểm nhấn nhẹ ở `"Flying Banana"` (`T01`), giữ màu giọng ổn định qua `7` tệp câu rời. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp `03_STYLE_GUIDE.md` §3.2. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Dùng làm tài liệu tham chiếu đạo diễn khi gen/thu âm cho bản ngắn `EP-03` — không đưa vào đầu vào TTS):*
> **Voice & Sonic Identity (`EP-03 Short 3B — H-21 Flying Banana`):**
> Sound like a sharp, observant aviation storyteller pointing at a surprising archive photograph. Open briskly with light amusement on `"the Flying Banana"` (`T01`), ground the December `1961` arrival clearly (`T02–T03`), pivot cleanly on `"tropical heat and humidity"` into turbine progress (`T04–T05`), and deliver the `June 1964` exit as a clean factual turn before inviting curious viewers to the full episode (`T06–T07`). **Strictly avoid:** breathless hype, exaggerated shock, mock radio effects, or rushed slurring of `"H-twenty-one Shawnee"`.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Lưu ý kiểm nghe (`§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| `H-21 Shawnee` | `H-twenty-one Shawnee` | `aych TWEN-ty WUN shaw-NEE` (`/ˌeɪtʃ ˌtwɛnti ˈwʌn ʃɔːˈniː/`) | Tách rõ `H` trước `twenty-one`; nhấn âm `NEE` ở `Shawnee` (`B02`). |
| `Huey` | `Huey` | `HYOO-ee` (`/ˈhjuːi/`) | Tự nhiên, rõ nguyên âm đầu (`B01, B03`). |
| `Saigon` | `Saigon` | `sigh-GON` (`/saɪˈɡɒn/`) | Nghe kiểm phát âm tự nhiên (`B02`). |
| `December 1961` / `June 1964` | `December nineteen sixty-one` / `June nineteen sixty-four` | `nihn-TEEN SIKS-tee WUN` / `FOR` | Đọc trọn năm bốn âm, không nuốt đuôi (`B02, B04`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- **Chuẩn tag `Eleven v4` (`strip_voice_tags.py`):** `§3b` giữ `7/7` câu sạch `0` tag (`--allow=""`); `§4` chỉ dùng whitelist hẹp: **`conversational,curious,lightly amused,matter-of-fact,observant`** (`0` `BANNED_TAGS`, `0` `<break>`).
- **Khoảng lặng tách ngoài file thu (`D-212` `timeline.json` `start`):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chừa 0.6 s mở ảnh VA-01 đầu B01 trước khi T01 vào.`
  - `[Ghi chú dựng — Khoảng lặng 2]: Chừa 1.0 s quan sát đồ họa hai cụm cánh quạt giữa B02–B03 và 0.8 s khi chuyển VF-03.`
  - `[Ghi chú dựng — Khoảng lặng 3]: Chừa 1.0 s nghỉ chuyển sang teaser B04 và giữ trọn 5.0 s B05 không lời.`

---

## 3b. Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T07`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | `Narrator` | `Before the Huey filled Vietnam's skies, troops flew in something nicknamed the Flying Banana.` | `T01_narrator_flying_banana_hook.mp3` | Tò mò sáng, nhấn nhẹ vui ở *Flying Banana* |
| `T02` | `B02` | `Narrator` | `In December nineteen sixty-one, the H-twenty-one Shawnee reached Saigon as one of the war's first transports.` | `T02_narrator_h21_1961_saigon.mp3` | Kể chuyện gọn chắc, rõ tên máy & năm |
| `T03` | `B02` | `Narrator` | `Two main rotors at both ends replaced the tail rotor.` | `T03_narrator_twin_rotors.mp3` | Quan sát trực tiếp, chỉ điểm hình trên ảnh |
| `T04` | `B03` | `Narrator` | `Inside sat a heavy piston engine—an older design that lost power in tropical heat and humidity.` | `T04_narrator_piston_heat_limit.mp3` | Thực tế rành mạch, nhấn rõ nút thắt khí hậu |
| `T05` | `B03` | `Narrator` | `Soon, lighter turbine helicopters like the Huey changed what crews could lift.` | `T05_narrator_turbine_shift.mp3` | Nhịp sáng lên nhẹ khi lật sang tua-bin |
| `T06` | `B04` | `Narrator` | `By June nineteen sixty-four, the Army had pulled the H-twenty-one from combat in Vietnam.` | `T06_narrator_june_1964_exit.mp3` | Chốt dứt khoát mốc lịch sử rời sân khấu |
| `T07` | `B04` | `Narrator` | `Yet odd shapes kept arriving—see the full story in The Helicopters of the Vietnam War Explained.` | `T07_narrator_long_bridge.mp3` | Gợi mở tự nhiên, đọc rõ tựa bản dài không gượng |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T07` · `AA-22`)

### `B01` (`0:00–0:08` · `14` từ ≈ `5.1 s` · `VO avail=7.0 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Vào tự nhiên, nhanh vừa phải, thoáng nét hóm nhẹ khi gọi tên *"Flying Banana"*.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Nhạc nhịp khám phá hàng không nhẹ mở sau `0.6 s`; `0` tiếng động cơ giả lập.

**`T01`** -> `T01_narrator_flying_banana_hook.mp3` *(`lightly amused`)*
```text
[lightly amused] Before the Huey filled Vietnam's skies, troops flew in something nicknamed the Flying Banana.
```

### `B02` (`0:08–0:21` · `26` từ ≈ `9.5 s` · `VO avail=11.0 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tách mạch lạc `"nineteen sixty-one"`, `"H-twenty-one Shawnee"`, giữ nhịp quan sát ở câu hai.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Giữ nền nhạc nhẹ; tiếng lật nét đồ họa tinh tế khi khoanh hai cụm cánh quạt.

**`T02`** -> `T02_narrator_h21_1961_saigon.mp3` *(`conversational`)*
```text
[conversational] In December nineteen sixty-one, the H-twenty-one Shawnee reached Saigon as one of the war's first transports.
```

**`T03`** -> `T03_narrator_twin_rotors.mp3` *(`observant`)*
```text
[observant] Two main rotors at both ends replaced the tail rotor.
```

### `B03` (`0:21–0:36` · `29` từ ≈ `10.5 s` · `VO avail=13.0 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hạ nhịp chắc ở câu piston gặp nhiệt ẩm; sáng gọn khi chuyển sang `Huey` tua-bin.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chuyển nhẹ sang tầng nhạc sáng hơn đúng lúc `VF-03` vào khung (tắt âm gốc clip).

**`T04`** -> `T04_narrator_piston_heat_limit.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] Inside sat a heavy piston engine—an older design that lost power in tropical heat and humidity.
```

**`T05`** -> `T05_narrator_turbine_shift.mp3` *(`observant`)*
```text
[observant] Soon, lighter turbine helicopters like the Huey changed what crews could lift.
```

### `B04` (`0:36–0:51` · `31` từ ≈ `11.3 s` · `VO avail=13.0 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chốt mốc `June nineteen sixty-four` gọn rồi chuyển nhẹ sang lời mời tập dài ở giọng tò mò tự nhiên.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Mở nhịp nhẹ nhàng qua `3` hình teaser rồi dọn sạch cho `B05`.

**`T06`** -> `T06_narrator_june_1964_exit.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] By June nineteen sixty-four, the Army had pulled the H-twenty-one from combat in Vietnam.
```

**`T07`** -> `T07_narrator_long_bridge.mp3` *(`curious`)*
```text
[curious] Yet odd shapes kept arriving—see the full story in The Helicopters of the Vietnam War Explained.
```

### `B05` (`0:51–0:56` · `VO=N/A`)
- Không có lời dẫn; giữ `5.0 s` thẻ tựa bản dài + nhãn nguồn sạch trên nhạc kết êm.

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | `36.4 s` thoại + `12.0 s` khoảng lặng/tail = `48.4 s` (gọn trong khung `56.0 s`) | `100` từ @ `165 words/min (effective)` trên `short/en/05_SCRIPT.md` `v1.0` & `short/04 v1.1`. |
| Giọng thử | Chưa đo | Chưa gen audio thử (`pending ElevenLabs / Owner take`). |
| Giọng đúng cấu hình | Chưa đo | Chờ tạo `7` tệp `T01..T07` ở Tầng 6/8. |
| Nghe kiểm tra | Chưa nghe (`pending 1x listening check`) | Chuyển kiểm tra thực tế ở bàn đọc `1x` / Tầng 8 trước `HG-3`. |

**Bàn giao phụ thuộc được phép:** Dẫn sang Tầng 6 (`write-storyboard`) dựng vùng an toàn `9:16`, gắn nhãn ảnh `Feb 1963` tách mốc `Dec 1961`, kiểm lại `AO-01` trước khi chốt cảnh, và giao Tầng 8 đo/nghe `1x` bộ `7` tệp `T01..T07`.
