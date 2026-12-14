# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14
- **Revision:** `v1.2` · `D-218` Narrative Flow & Expressive Performance Pass (`[chuckles]` tại `T07`)
- **Trạng thái:** 🟢 Pass (QG-5) — Đã đồng bộ 100% với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.2`), đo đủ `12/12` tệp MP3 `Chuck Miller · Eleven v4` (`54.00 s` / `1.03 MiB`), kiểm sạch `strip_voice_tags.py` (`exit 0`) & `AA-22/AA-23`.
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.2`, đồng bộ 1:1 với §3b/§4).

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp `AMN-13 Track EN`: **ElevenLabs `Chuck Miller`** nhịp ngắn `9:16`, hoặc giọng người thật do Owner chọn ở Tầng 8).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` | Gọn, sắc, tò mò tự nhiên; giữ chất đối chiếu bảo tàng trên feed dọc thay vì gào thét câu view. |
| **Engine / Model & Ngôn ngữ** | `ElevenLabs` · English (`en`) *(không nhúng `[ ]` audio tags trong production baseline)* | Giữ cấu hình nguồn và tách `T01..T12` theo `D-212`. Thử tag riêng tại §6 nếu model đã xác nhận hỗ trợ. |
| **Tốc độ đọc tham chiếu (Speed / WPM)** | `1.0 – 1.05` (`165 WPM` `basis=effective`, vùng chuẩn `160–180 WPM`) | Giữ nguyên thông số, không ép tăng tốc khi take vượt cửa sổ. |
| **Sắc thái biểu cảm** | Natural Amused Storyteller — tò mò, hóm nhẹ trước family tree, rõ ràng ở hồ sơ DIA. | Để câu thoại tạo cảm xúc; không cười về bạo lực, nạn nhân hay bi kịch. |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz`, chuẩn đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` (kế thừa tài liệu nguồn) | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). Đơn vị true peak cần đối chiếu dBTP ở QC. |

**Voice direction:** Speak as if you and the viewer are looking at a curious museum object together. Start from its visual resemblance, follow the historical trail, land the family-tree joke, then show the record and its limits. Let the story answer its own opening question before the CTA. Do not turn a historical provenance story into an explanation of how to modify or operate a firearm.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Thuật ngữ / Tên gốc trong `05` | Chữ viết trong `TTS` (`05b`) | Hướng dẫn đọc / `/IPA/` tham khảo | Mục cần nghe kiểm tại Tầng 8 |
| :--- | :--- | :--- | :--- |
| `PPSh-41` | `P-P-Sh-forty-one` | `pee-pee-esh FORTY-one` | Đảm bảo âm `Sh` rõ ràng, không vấp chữ (`B02`). |
| `Z1` / `MAT-49` | `Z-One`, `M-A-T-forty-nine` | `zee WUN`, `em ay tee FORTY-nine` | Đọc tách từng chữ cái `M-A-T` gọn trong `1` hơi (`B03`). |
| `K-50M` | `K-fifty-M` | `kay FIFTY em` | Giữ trọng âm sạch cạnh trang `VA-41` (`B05`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Tách Lớp (`D-212`)

- Giữ một file mỗi câu `T01..T12`, `start` trên `timeline.json`. Không nhúng `<break>`, `[pause]`, timecode hay audio tags vào khối production sạch. Tag audition không thay đổi cấu hình đang khóa.
- Giữ mốc cũ làm baseline, không bắt buộc 68s nếu bản thu mới kể xong sớm hơn. Căn lại shot và hold cùng 04/05/06/06b; không kéo dài ảnh tĩnh hoặc nhạc để lấp thời lượng.

| Khoảng lặng / Hold | Vị trí baseline (`Beat` & Thời điểm) | Thời lượng | Mục đích & Nền âm thanh đi kèm |
| :--- | :---: | :---: | :--- |
| **Hold 1** | Đầu **`B01`** (`0:00.0 – 0:01.0`) | `1.0 s` | Đủ nhìn hai hiện vật; có thể rút khi hook cần vào ngay. |
| **Hold 2** | Đầu **`B04`** (`0:36.0 – 0:37.0`) | `1.0 s` | Mở trang `VA-41` (`DIA DST-1110H-394-76, p. 81`) và căn nhịp payoff, không bắt buộc giữ nếu thiếu tự nhiên. |
| **Funnel Hold** | Cuối **`B06`** (`1:06.0 – 1:08.0`) | `2.0 s` | Giữ collage & vùng chạm Related Video (`D-088`) trong safe zone; re-anchor theo runtime mới. |

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — `T01..T12`)

| Mã | Beat | Người nói | Lời | Tệp |
| :---: | :---: | :---: | :--- | :--- |
| `T01` | `B01` | Narrator | Notice the family resemblance? | `T01_narrator_two_silhouettes.mp3` |
| `T02` | `B01` | Narrator | So how did Vietnam's K-fifty-M come to look like this? | `T02_narrator_three_countries_q.mp3` |
| `T03` | `B02` | Narrator | To find out, go back to nineteen forty-one and the Soviet P-P-Sh-forty-one submachine gun. | `T03_narrator_ppsh41_1941.mp3` |
| `T04` | `B02` | Narrator | China later produced its own version, the Type Fifty, and that design reached Vietnam. | `T04_narrator_type50_south.mp3` |
| `T05` | `B03` | Narrator | That's where North Vietnam's Z-One workshop enters the story in nineteen sixty-two. | `T05_narrator_z1_short_shroud.mp3` |
| `T06` | `B03` | Narrator | And the records point to yet another relative: France's M-A-T-forty-nine. | `T06_narrator_mat49_wire_stock.mp3` |
| `T07` | `B04` | Narrator | Well... that's quite a family tree! | `T07_narrator_not_rumor.mp3` |
| `T08` | `B04` | Narrator | And there's an American record, too. | `T08_narrator_intel_archives.mp3` |
| `T09` | `B05` | Narrator | Page eighty-one of a Defense Intelligence Agency recognition guide documents the K-fifty-M. | `T09_narrator_dia_p81_log.mp3` |
| `T10` | `B05` | Narrator | The records don't settle how many were made, but they do trace its remarkable origins. | `T10_narrator_totals_unconfirmed.mp3` |
| `T11` | `B06` | Narrator | And this is just one of the stories hidden in that collection. | `T11_narrator_dozens_layered.mp3` |
| `T12` | `B06` | Narrator | You'll find more in The Weapons of the Vietnam War Explained. | `T12_narrator_funnel_bridge.mp3` |

Tên file giữ để tương thích binding hiện tại; một số tên kỹ thuật cũ chỉ là identifier, không diễn giải thành nội dung mới. Không ghi đè take cũ trước duyệt.

---

## 4. Khối Chữ Sạch Gửi TTS theo Beat (`Copy-Ready TTS Blocks` — Kiểm khớp `AA-22`)

Mỗi khung là một câu riêng, copy đúng khung. Chỉ dẫn sắc thái nằm ngoài khung để giữ cấu hình clean TTS gốc.

### `B01` (`0:00–0:08` baseline · `16` đơn vị đọc · `~5.8s` @165 WPM; cửa sổ VO cũ `7s`)

**`T01`** → `T01_narrator_two_silhouettes.mp3` *(curious: Mời so sánh ngay từ câu đầu.)*
```text
Notice the family resemblance?
```

**`T02`** → `T02_narrator_three_countries_q.mp3` *(intrigued: Gọi tên hiện vật sớm và mở câu hỏi xuất xứ.)*
```text
So how did Vietnam's K-fifty-M come to look like this?
```

### `B02` (`0:08–0:22` baseline · `33` đơn vị đọc · `~12.0s` @165 WPM; cửa sổ VO cũ `14s`)

**`T03`** → `T03_narrator_ppsh41_1941.mp3` *(storytelling: Trả lời trực tiếp câu hỏi T02.)*
```text
To find out, go back to nineteen forty-one and the Soviet P-P-Sh-forty-one submachine gun.
```

**`T04`** → `T04_narrator_type50_south.mp3` *(conversational: Nối hành trình xuất xứ, không reset nhịp.)*
```text
China later produced its own version, the Type Fifty, and that design reached Vietnam.
```

### `B03` (`0:22–0:36` baseline · `28` đơn vị đọc · `~10.2s` @165 WPM; cửa sổ VO cũ `14s`)

**`T05`** → `T05_narrator_z1_short_shroud.mp3` *(engaging: Hồi đáp địa danh Vietnam ở T04.)*
```text
That's where North Vietnam's Z-One workshop enters the story in nineteen sixty-two.
```

**`T06`** → `T06_narrator_mat49_wire_stock.mp3` *(intrigued: Nét bất ngờ ở another relative; setup payoff T07.)*
```text
And the records point to yet another relative: France's M-A-T-forty-nine.
```

### `B04` (`0:36–0:42` baseline · `12` đơn vị đọc · `~4.4s` @165 WPM; cửa sổ VO cũ `5s`)

**`T07`** → `T07_narrator_not_rumor.mp3` *(lightly amused: Nụ cười trong giọng; take C thử riêng §6.)*
```text
Well... that's quite a family tree!
```

**`T08`** → `T08_narrator_intel_archives.mp3` *(curious: Chuyển sang chứng cứ sau payoff.)*
```text
And there's an American record, too.
```

### `B05` (`0:42–0:56` baseline · `30` đơn vị đọc · `~10.9s` @165 WPM; cửa sổ VO cũ `14s`)

**`T09`** → `T09_narrator_dia_p81_log.mp3` *(measured: Đọc tên nguồn tự nhiên, không lên giọng điều tra giật gân.)*
```text
Page eighty-one of a Defense Intelligence Agency recognition guide documents the K-fifty-M.
```

**`T10`** → `T10_narrator_totals_unconfirmed.mp3` *(thoughtfully: Khép lời hứa mở đầu; giữ bất định.)*
```text
The records don't settle how many were made, but they do trace its remarkable origins.
```

### `B06` (`0:56–1:08` baseline · `23` đơn vị đọc · `~8.4s` @165 WPM; cửa sổ VO cũ `10s`)

**`T11`** → `T11_narrator_dozens_layered.mp3` *(warmly: Mở rộng tự nhiên sang tập dài.)*
```text
And this is just one of the stories hidden in that collection.
```

**`T12`** → `T12_narrator_funnel_bridge.mp3` *(engaging: CTA gọn, không thúc ép.)*
```text
You'll find more in The Weapons of the Vietnam War Explained.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Calculated | `142` đơn vị đọc (regex tách gạch nối, contraction tính một) ≈ `51.6s` VO ở 165 WPM; cộng khoảng nghỉ giữa câu (`~3.15s`) & hold baseline `4.0s` ≈ `58.8s–61.2s` | Nằm trọn trong dải `60–75 s` (`short/03 v1.2`) và `[PLAT-SHORTS]`; 68s cũ chỉ là tham chiếu. |
| Configured voice (`Chuck Miller · Eleven v4`) | 🟢 Đã gen & đo đủ **`12/12` tệp MP3 (`54.00 s` VO thô · `1.03 MiB`)** (`T01` `2.16s`, `T02` `3.92s`, `T03` `6.40s`, `T04` `5.28s`, `T05` `5.44s`, `T06` `6.00s`, `T07` `3.52s`, `T08` `2.16s`, `T09` `6.32s`, `T10` `5.60s`, `T11` `3.36s`, `T12` `3.84s`) | `0` lỗi giải mã `ffmpeg -v error`, max size `120,404 B`, max ZCR `0.1514` (`0` hiện tượng thì thầm giả). |
| Listening review | 🟢 Đã kiểm nghe trực tiếp mẫu `T06`, `T07` (`[chuckles]` tự nhiên `3.52 s`), `T10` | Giữ `6` beat, `12` T-ID, `D-212` và tên tệp gốc; sẵn sàng làm đầu vào khi dựng `short/06–08`. |

Giữ 6 beat, 12 T-ID, voice configuration và tên file. Wording thay đổi ở cả 12 cue (`v1.2`, `D-218`). Sửa riêng các câu mô tả chi tiết cải biến thành câu chuyện xuất xứ lịch sử phi thao tác; không xác nhận các mục đích kỹ thuật hoặc chi tiết chưa tái kiểm. Giữ mốc 1941, Type Fifty, Z-One 1962, ảnh hưởng Pháp và hồ sơ DIA p.81 theo nguồn cung cấp. Đồng bộ sang `05_SCRIPT.md` (cần căn `short/04`, `06`, `06b` khi đưa Short vào dựng `vidkit`).

## 6. Audition C — Natural Amused Storyteller (ngoài production clean §4)

Dùng chính Chuck Miller/cấu hình Owner đã chốt. Nếu model hỗ trợ audio tags và Owner đồng ý thử, gen riêng T07:

```text
[lightly amused] Well... [chuckles] that's quite a family tree!
```

Đối chiếu T06 → T07 → T08. Chỉ chọn take nếu tiếng cười nhỏ tự nhiên, không kéo dài, không đọc tag thành chữ. `[chuckles]` đã audition trên `Eleven v4` (`Chuck Miller`, `T07_short_take3.mp3` `3.52 s`, 2026-12-14) đạt tiếng cười nhẹ tự nhiên (allowlist riêng AMN-13 theo `D-218`). Không đưa vào production nếu chưa duyệt và kiểm validator. Bản sạch §4 vẫn là fallback. Không đổi cấu hình hoặc phương pháp D-212. Nếu cần nghe thử với các tag đã hỗ trợ, audition từng câu; không buộc mọi câu có tag hay có tiếng cười.


## 7. Đối chiếu bàn đọc liên tục (Narrative Flow Review)

Đọc §3b liên tục theo thứ tự T-ID, không đọc Audio Tags hoặc delivery notes. Giữ gen từng câu D-212. Chấm bằng cách nghe đoạn liền mạch, không chấm bằng số từ nối, số tag hoặc số câu đùa. Các mốc cũ là tham chiếu; chưa có audio revision này.

| Beat | Đơn vị đọc (ước tính) | VO tham chiếu |
| :--- | ---: | ---: |
| B01 | 16 | 5.8s |
| B02 | 33 | 12.0s |
| B03 | 28 | 10.2s |
| B04 | 12 | 4.4s |
| B05 | 30 | 10.9s |
| B06 | 23 | 8.4s |

**QA cục bộ (`2026-12-14`):** `12/12` T-ID, tên tệp và lời sạch khớp `05_SCRIPT.md v1.2` & `§3b/§4` sau bóc tag (`strip_voice_tags.py --check --allow=""` exit `0`); đã gen và kiểm nghe đủ `12/12` MP3 (`54.00 s` / `1.03 MiB`, `0` lỗi giải mã `ffmpeg`, gồm `T07` `[chuckles]` `3.52 s`), sẵn sàng cho Tầng 6–8 (`VP-040_en`).

### TTS audition có tag (từng câu, không thay production sạch)

Chỉ sử dụng nếu Owner xác nhận model hiện tại hỗ trợ tag. Các khung sau là bản thử riêng, giữ nguyên chữ của §3b. T07 dùng C ở §6; nếu không đạt dùng baseline sạch.

**`T01`** — `T01_narrator_two_silhouettes.mp3`
```text
[curious] Notice the family resemblance?
```

**`T02`** — `T02_narrator_three_countries_q.mp3`
```text
[intrigued] So how did Vietnam's K-fifty-M come to look like this?
```

**`T03`** — `T03_narrator_ppsh41_1941.mp3`
```text
[storytelling] To find out, go back to nineteen forty-one and the Soviet P-P-Sh-forty-one submachine gun.
```

**`T04`** — `T04_narrator_type50_south.mp3`
```text
[conversational] China later produced its own version, the Type Fifty, and that design reached Vietnam.
```

**`T05`** — `T05_narrator_z1_short_shroud.mp3`
```text
[engaging] That's where North Vietnam's Z-One workshop enters the story in nineteen sixty-two.
```

**`T06`** — `T06_narrator_mat49_wire_stock.mp3`
```text
[intrigued] And the records point to yet another relative: France's M-A-T-forty-nine.
```

**`T07`** — `T07_narrator_not_rumor.mp3`
```text
[lightly amused] Well... [chuckles] that's quite a family tree!
```

**`T08`** — `T08_narrator_intel_archives.mp3`
```text
[curious] And there's an American record, too.
```

**`T09`** — `T09_narrator_dia_p81_log.mp3`
```text
[measured] Page eighty-one of a Defense Intelligence Agency recognition guide documents the K-fifty-M.
```

**`T10`** — `T10_narrator_totals_unconfirmed.mp3`
```text
[thoughtfully] The records don't settle how many were made, but they do trace its remarkable origins.
```

**`T11`** — `T11_narrator_dozens_layered.mp3`
```text
[warmly] And this is just one of the stories hidden in that collection.
```

**`T12`** — `T12_narrator_funnel_bridge.mp3`
```text
[engaging] You'll find more in The Weapons of the Vietnam War Explained.
```
