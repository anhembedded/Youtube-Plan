# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** Before the Huey: Vietnam's Flying Banana (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Trạng thái:** 🟢 Sẵn sàng thu âm (`v1.1` · `7/7` câu `0` sai lệch `AA-22`, sạch `strip_voice_tags.py`, `QG-5 PASS`; chờ gen TTS & nghe kiểm `1x`)
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.1`, `101` từ, khung `0:56` / `B01..B05`)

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
| **Speed (`WPM`)** | **`0.95 – 1.0`** (giữ cấu hình Long cung cấp; mục tiêu Short `165 WPM` effective, chưa đo take; không tự đổi speed) | Đọc rõ mã máy bay, địa danh Việt Nam và khoảng nghỉ tự nhiên. |
| **Stability / Similarity / Style** | Stability **`0.55–0.65`** · Similarity **`0.75–0.80`** · Style **`0.10–0.20`** · Speaker Boost **`On`** | Giữ sắc thái tò mò, nhẹ nhàng ở B01–B03, tự nhiên khi kết B04. |
| **Xử lý âm thanh thô & Mastering** | High-pass `< 80 Hz`, De-ess, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp `03_STYLE_GUIDE.md` §3.2. |

> **Lưu ý cấu hình:** Giữ nguyên toàn bộ giá trị kỹ thuật từ 05b Long được gửi kèm, vì chưa có 05b Short riêng. Không xác nhận tính tương thích của model/tham số trên dịch vụ hiện tại; Owner kiểm tra trước gen. Không ép tốc độ để đạt 165 WPM. Dossier mới không dùng bất kỳ câu Long nào.

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Chỉ dẫn diễn xuất, không copy vào TTS):*
> Speak like a curious aviation historian who has found an unusual photograph. Land “Flying Banana” early with a small smile, then tell the story as a single discovery. Keep the dates and names effortless. Let the change from piston to turbine feel like a natural revelation, not a lecture. Close warmly, without a sales pitch. Avoid exaggerated excitement, fake historical audio, and rushing the final line.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Tên gốc | Dạng đọc TTS | Hướng dẫn đọc | Lưu ý |
| :--- | :--- | :--- | :--- |
| H-21 Shawnee | H-twenty-one Shawnee | aych TWEN-ty WUN shaw-NEE | B02, B04; rõ tên máy bay. |
| Huey | Huey | HYOO-ee (/ˈhjuːi/) | B03; không đọc thành Hugh. |
| Saigon | Saigon | sigh-GON | B02; nghe kiểm địa danh. |
| turbine | turbine | TUR-bine | B03; không cần nhấn mạnh quá. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- §3b là chữ sạch, §4 dùng Audio Tags trong allowlist kế thừa: `conversational,curious,dryly,engaging,firmly,intrigued,lightly amused,matter-of-fact,measured,observant,quietly,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly`. Chưa chạy validator repo hoặc TTS kiểm tag.
- Khoảng lặng dựng ngoài file thu: B01 vào VO ngay trên ảnh; B02 để mắt thấy hai rotor; B03 chừa nhịp chuyển Huey; B04 kết trước tail. B05 5 s không thoại; không fake âm lịch sử. Không bắt buộc lấp hết khung timecode nếu take ngắn.
- Không SSML, không evidence tags trong câu đọc, không đưa chỉ dẫn tiếng Việt vào TTS.

---

## 3b. Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T07`)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | `Narrator` | `Meet the Flying Banana, an early American troop transport in the Vietnam War.` | `T01_narrator_meet_the_flying_banana_an.mp3` | `lightly amused` |
| `T02` | `B02` | `Narrator` | `In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies.` | `T02_narrator_in_december_nineteen_sixty_one.mp3` | `storytelling` |
| `T03` | `B02` | `Narrator` | `Look at that curved body, with one huge rotor at each end.` | `T03_narrator_look_at_that_curved_body.mp3` | `observant` |
| `T04` | `B03` | `Narrator` | `Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat.` | `T04_narrator_under_that_unusual_shape_sat.mp3` | `conversational` |
| `T05` | `B03` | `Narrator` | `The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions.` | `T05_narrator_the_huey_s_lighter_turbine.mp3` | `engaging` |
| `T06` | `B04` | `Narrator` | `By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.` | `T06_narrator_by_june_nineteen_sixty_four.mp3` | `matter-of-fact` |
| `T07` | `B04` | `Narrator` | `The Flying Banana was only the beginning of a very unusual collection of helicopters.` | `T07_narrator_the_flying_banana_was_only.mp3` | `warmly` |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T07` · `AA-22`)

### `B01` (`0:00–0:08` · `13` từ ≈ `4.7 s` · `VO avail=7 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Hóm nhẹ, gọi Flying Banana ngay; không cười thành tiếng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Pickup nhạc phiêu lưu bên dưới VO; VA-01.

**`T01`** -> `T01_narrator_meet_the_flying_banana_an.mp3` *(`lightly amused`)*
```text
[lightly amused] Meet the Flying Banana, an early American troop transport in the Vietnam War.
```

### `B02` (`0:08–0:21` · `27` từ ≈ `9.8 s` · `VO avail=11 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giọng kể lịch sử ấm, câu sau như đang chỉ cho người xem thấy hai rotor.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** VA-01 nhãn 1963 riêng với mốc 1961; rà AO-01.

**`T02`** -> `T02_narrator_in_december_nineteen_sixty_one.mp3` *(`storytelling`)*
```text
[storytelling] In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies.
```

**`T03`** -> `T03_narrator_look_at_that_curved_body.mp3` *(`observant`)*
```text
[observant] Look at that curved body, with one huge rotor at each end.
```

### `B03` (`0:21–0:36` · `32` từ ≈ `11.6 s` · `VO avail=13 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tự nhiên, sáng lên khi gọi turbine; không đọc như giáo trình.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Chuyển từ H-21 sang VF-03 Huey, nhạc mở nhẹ.

**`T04`** -> `T04_narrator_under_that_unusual_shape_sat.mp3` *(`conversational`)*
```text
[conversational] Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat.
```

**`T05`** -> `T05_narrator_the_huey_s_lighter_turbine.mp3` *(`engaging`)*
```text
[engaging] The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions.
```

### `B04` (`0:36–0:51` · `29` từ ≈ `10.5 s` · `VO avail=13 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Mốc lịch sử rõ ràng rồi kết ấm, không lên giọng quảng cáo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Callback VA-01, teaser đúng mẫu sau payoff, nhạc hạ vào tail.

**`T06`** -> `T06_narrator_by_june_nineteen_sixty_four.mp3` *(`matter-of-fact`)*
```text
[matter-of-fact] By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam.
```

**`T07`** -> `T07_narrator_the_flying_banana_was_only.mp3` *(`warmly`)*
```text
[warmly] The Flying Banana was only the beginning of a very unusual collection of helicopters.
```

### `B05` (`0:51–0:56` · `VO=N/A`)
- Không lời. Thẻ Long: *The Helicopters of the Vietnam War Explained*, nguồn theo manifest và Related Video khi khả dụng.

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | `101` từ ≈ `36.7 s` tại 165 WPM, `44 s` VO khả dụng, `12 s` hold/tail | Kiểm đếm khoảng trắng và trần từng beat; thực tế tùy take. |
| Parity | `7/7` đơn vị, chữ sạch và TTS có tag khớp script (`0` sai lệch) | Đã kiểm chứng `verify_aa22.py` (`7/7`), `strip_voice_tags.py` (`exit 0`) & `check_narration.py` (`11/11 PASS`). |
| Giọng thử / giọng thật | Chưa gen, chưa đo | Chuck Miller, cấu hình kế thừa từ Long. |
| Nghe kiểm tra | Pending 1x | Đọc đúng tên, ngữ điệu tự nhiên, không ép tốc độ. |

**Bàn giao:** Dùng `7` tệp mới; không tái sử dụng `71` tệp của Long. Toàn bộ validator (`verify_aa22.py`, `strip_voice_tags.py`, `check_narration.py`) và tựa Short **`Before the Huey: Vietnam's Flying Banana`** đã được Owner duyệt (`SRC-609` → **`🟢 Pass (QG-5)`**). Chuyển Tầng 6 (`write-storyboard`) dựng storyboard & cân lại timeline theo take thật ở Tầng 8.
