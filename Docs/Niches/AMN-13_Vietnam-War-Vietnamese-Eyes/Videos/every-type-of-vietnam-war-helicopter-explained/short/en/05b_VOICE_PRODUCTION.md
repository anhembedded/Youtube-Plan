# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** Before the Huey: Vietnam's Flying Banana (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟢 Đã gen đủ `7/7` tệp `.mp3` + `1` mẫu Audition C (`v1.2` · `0` sai lệch `AA-22` & sạch `strip_voice_tags.py`; đo thực tế **`43.92 s` @ `144.8 WPM`**; lưu tại `assets/audio/short/`; chờ Owner nghe `1x` / chọn Audition C)
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.2`, `106` từ, tham chiếu trần `0:56` / `B01..B05`, dựng thật theo Natural Runtime)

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
| **Speed (`WPM`)** | **`0.95 – 1.0`** (giữ nguyên cấu hình Long; ước tính tham chiếu Short `165 WPM`, chưa đo take; không ép tốc độ) | Đọc rõ mã máy bay, địa danh Việt Nam và khoảng nghỉ tự nhiên. |
| **Stability / Similarity / Style** | Stability **`0.55–0.65`** · Similarity **`0.75–0.80`** · Style **`0.10–0.20`** · Speaker Boost **`On`** | Giữ sắc thái hóm nhẹ ở B01, tự nhiên ở B02–B03 và ấm gọn ở B04. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp `03_STYLE_GUIDE.md` §3.2. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Chỉ dẫn diễn xuất, không copy vào TTS):*
> Speak like a curious aviation companion who spotted an unforgettable photograph. Let `"and yes, the nickname makes perfect sense"` carry a natural dry smile without rushing the hook. Keep dates and names effortless, contrast piston heat strain vs. turbine lift cleanly, and end warmly without any sales pitch.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS | Hướng dẫn đọc | Lưu ý |
| :--- | :--- | :--- | :--- |
| `H-21 Shawnee` | `H-twenty-one Shawnee` | `aych TWEN-ty WUN shaw-NEE` | B02, B04; rõ tên máy bay. |
| `Huey` | `Huey` | `HYOO-ee` (`/ˈhjuːi/`) | B03; không đọc thành Hugh. |
| `Saigon` | `Saigon` | `sigh-GON` | B02; nghe kiểm địa danh. |
| `turbine` | `turbine` | `TUR-bine` | B03; không cần nhấn mạnh quá. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- `§3b` giữ `7/7` câu sạch `0` tag (`--allow=""`); `§4` chỉ dùng Audio Tags trong allowlist kế thừa: **`conversational,curious,dryly,engaging,firmly,intrigued,lightly amused,matter-of-fact,measured,observant,quietly,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly`** (`0` `BANNED_TAGS`, `0` `<break>`). Tag `[chuckles]` tách riêng tại **§5b (Audition C)** chờ Owner nghe duyệt.
- `T01` (`Meet the Flying Banana, an early American troop transport in Vietnam... and yes, the nickname makes perfect sense.`) là **một đơn vị TTS duy nhất** (`D-212`), không tách đôi qua dấu `...`.
- Khoảng lặng dựng ngoài file thu (Natural Runtime): `B01` vào VO sớm trên `VA-32`; `B02` cho mắt thấy 2 rotor; `B03` chừa nhịp chuyển `Huey`; `B04–B05` cắt gọn tail `~3–5 s` không lời, không ép đủ `56 s`.

---

## 3b. Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T07`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | `Narrator` | `Meet the Flying Banana, an early American troop transport in Vietnam... and yes, the nickname makes perfect sense.` | `T01_narrator_meet_the_flying_banana.mp3` | `lightly amused` |
| `T02` | `B02` | `Narrator` | `In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies.` | `T02_narrator_december_nineteen_sixtyone_htwentyone.mp3` | `storytelling` |
| `T03` | `B02` | `Narrator` | `Notice that curved body and those two enormous rotors, one at each end.` | `T03_narrator_notice_that_curved_body.mp3` | `observant` |
| `T04` | `B03` | `Narrator` | `But beneath that unusual shape was a heavy piston engine that struggled in Vietnam's tropical heat.` | `T04_narrator_but_beneath_that_unusual.mp3` | `conversational` |
| `T05` | `B03` | `Narrator` | `The Huey's lighter turbine offered more power for its weight, a real advantage in that heat.` | `T05_narrator_the_hueys_lighter_turbine.mp3` | `conversational` |
| `T06` | `B04` | `Narrator` | `By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.` | `T06_narrator_june_nineteen_sixtyfour_the.mp3` | `measured` |
| `T07` | `B04` | `Narrator` | `The Banana's chapter was over, but Vietnam's helicopter story was just getting started.` | `T07_narrator_the_bananas_chapter_was.mp3` | `warmly` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T07` · `AA-22`)

### `B01` (`0:00–0:08` · `18` từ ≈ `6.5 s` · `VO avail=7 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hóm nhẹ ở 'and yes, the nickname makes perfect sense'; giữ nhịp gọn, không kéo hook (Audition C [chuckles] tách riêng ở §5b).
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu BGM-23 ngay dưới T01 trên VA-32.

**`T01`** -> `T01_narrator_meet_the_flying_banana.mp3` *(`lightly amused`)*
```text
[lightly amused] Meet the Flying Banana, an early American troop transport in Vietnam... and yes, the nickname makes perfect sense.
```

### `B02` (`0:08–0:21` · `28` từ ≈ `10.2 s` · `VO avail=11 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T02 storytelling ấm; T03 observant dẫn mắt theo thân cong và hai rotor.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Bản đồ tối Saigon S04 (Dec 11, 1961) -> VA-01 chỉ 2 rotor S05.

**`T02`** -> `T02_narrator_december_nineteen_sixtyone_htwentyone.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies.
```

**`T03`** -> `T03_narrator_notice_that_curved_body.mp3` *(`observant`)*
```text
[observant] Notice that curved body and those two enormous rotors, one at each end.
```

### `B03` (`0:21–0:36` · `32` từ ≈ `11.6 s` · `VO avail=13 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T04–05 conversational đổi kỳ vọng ở 'But beneath', nhấn tương phản piston/turbine, không hàm ý nguyên nhân thân cong.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** VA-01 làm tối ở S06 -> VF-03 Huey fit:contain ở S07.

**`T04`** -> `T04_narrator_but_beneath_that_unusual.mp3` *(`conversational`)*
```text
[conversational] But beneath that unusual shape was a heavy piston engine that struggled in Vietnam's tropical heat.
```

**`T05`** -> `T05_narrator_the_hueys_lighter_turbine.mp3` *(`conversational`)*
```text
[conversational] The Huey's lighter turbine offered more power for its weight, a real advantage in that heat.
```

### `B04` (`0:36–0:51` · `28` từ ≈ `10.2 s` · `VO avail=13 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** T06 measured rõ mốc 6/1964 (0 cười); T07 warmly khép gọn và mở rộng câu chuyện.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** VA-01 callback S08 -> VF-04/VA-12/VA-29 teaser S09, fade sang S10.

**`T06`** -> `T06_narrator_june_nineteen_sixtyfour_the.mp3` *(`measured`)*
```text
[measured] By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.
```

**`T07`** -> `T07_narrator_the_bananas_chapter_was.mp3` *(`warmly`)*
```text
[warmly] The Banana's chapter was over, but Vietnam's helicopter story was just getting started.
```

### `B05` (`0:51–0:56` · `VO=N/A`)
- Không lời. Thẻ Long: *The Helicopters of the Vietnam War Explained*, đủ ghi công `NARA 127-R-4819 (CC BY 3.0)`, thu gọn tự nhiên ở Tầng 8.


---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính (`v1.2`) | `38.5 s` thoại (`106` từ @ `165 WPM`, trong `44 s` cửa sổ VO; khung `56 s` chỉ là trần tham khảo) | Đếm khoảng trắng trên `short/en/05_SCRIPT.md v1.2`. |
| Thời lượng & WPM đo thực tế | **`43.92 s` thoại thực** (`144.8 WPM` across `106` từ: `B01 7.52s`, `B02 12.64s`, `B03 11.36s`, `B04 12.40s`) | Đo `ffprobe` trọn `7` tệp [`assets/audio/short/`](../../assets/audio/short/) (`-24.3 LUFS` thô, Flow `SIpNwUcdqDpaqk2Vc4La`). Vì `B01`/`B02` dài hơn cửa sổ dự kiến (`7s`/`11s`), Tầng 8 nới `start/end` trên `timeline.json` theo **Natural Runtime** (`~49 s`), không retime giọng. |
| Đổi mới so với `v1.1` | `5/7` câu đổi wording (`101` -> `106` từ); giữ nguyên `T02` & `T06` | Đối chiếu trực tiếp `v1.1` vs `v1.2`. |
| Tình trạng tệp `.mp3` | **`7/7` tệp đã tạo & tải về** ([`assets/audio/short/`](../../assets/audio/short/)) + mẫu Audition C `T01` (`7.52 s` vs gốc `7.52 s`) | Dùng `7` tệp riêng (`eleven_v4`, `Chuck Miller` `HIGUfNOdjuWQwwapnTRW`), không tái dùng Long. |
| Nghe kiểm tra `1x` | Pending `1x` Owner ear check (đã kiểm `transcript` Audition C `T01` sạch `[chuckles]`) | Owner nghe chọn `T01` gốc `[lightly amused]` vs Audition C `[chuckles]` trước khi dựng Tầng 8. |

### 5b. Audition C Riêng — Thử nghiệm `[chuckles]` cho `T01` (Không phải bản production `§4`)
*(Chỉ gen riêng để Owner nghe so với bản `[lightly amused]` cùng wording; nếu tiếng cười làm chậm hook thì giữ bản `[lightly amused]` ở `§4`):*

```audition
[lightly amused] Meet the Flying Banana, an early American troop transport in Vietnam... [chuckles] and yes, the nickname makes perfect sense.
```

**Bàn giao:** `05b Short v1.2` khớp `7/7` câu của `short/en/05_SCRIPT.md v1.2` (`AA-22` `0` mismatch, `strip_voice_tags.py` `exit 0`). Sẵn sàng sinh `7` tệp mới + `1` take Audition C khi Owner mở khóa đăng nhập ElevenLabs / duyệt `HG-2`.
