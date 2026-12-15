# 05b — Hồ sơ Sản xuất Giọng đọc · English (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15
- **Trạng thái:** 🟢 Pass (QG-5 + Đã gen & đo `12/12` audio TTS thật) — Đồng bộ `1:1` với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.0`, `112` đơn vị đọc / `12` câu `T01..T12`, **`47.28 s`**, `0` lỗi giải mã).
- **Lời dẫn gốc:** [05_SCRIPT.md](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, đồng bộ `1:1` với `§3b`/`§4`).

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

- [x] Giọng đọc AI (cấu hình đề xuất nối tiếp `AMN-13 Track EN`: **ElevenLabs `Chuck Miller · Eleven v4`** nhịp ngắn `9:16`, hoặc giọng người thật do Owner chọn ở Tầng 8 — *quyết định chi tiền/tạo audio trả phí do Owner duyệt*).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `Chuck Miller` (`HIGUfNOdjuWQwwapnTRW`) | Gọn, tinh mắt, tò mò tự nhiên; phù hợp giọng dẫn *Field Guide* trên feed dọc thay vì hét câu view. |
| **Engine / Model & Ngôn ngữ** | **`Eleven v4`** (`English` · dùng `§4` có Audio Tags thuộc allowlist hoặc `§3b` sạch `0` tag theo `D-212`; tuyệt đối không dùng `<break>` SSML) | Giữ nguyên cấu hình giọng đã audition trên kênh (`03_STYLE_GUIDE.md` §4.1). |
| **Tốc độ đọc tham chiếu (Speed / WPM)** | `1.0 – 1.05` (`165 WPM` `basis=effective`, vùng chuẩn `160–180 WPM`) | Giữ nguyên cấu hình, không tăng tốc ép vừa timecode. |
| **Stability / Similarity / Style** | `Stability 0.55–0.65` · `Similarity 0.75–0.80` · `Style 0.10–0.20` · `Speaker Boost On` | Giữ màu giọng đồng nhất giữa `12` tệp rời `D-212`, đủ độ mở cho nét hóm đầu bài và sự điềm tĩnh ở Huế. |
| **Xử lý âm thanh thô** | High-pass `< 80 Hz`, De-ess, master cuối `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBFS` | Khớp [`03_STYLE_GUIDE.md` §3.2](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> **Voice & Sonic Identity (`EP-06 Short — M50 Ontos`):**
> Open with genuine surprise as you watch an odd six-barreled tracked vehicle roll out in archival footage—conversational, lightly amused, never calling it a tiny tank. Shift smoothly into dry irony over the lack of tank targets, then drop all humor cleanly at the Hue transition (`T07`). Read the Hue 1968 section (`T07–T10`) with grounded gravity and respect for Marine crews under fire, closing warmly (`T11–T12`) without returning to jokes. Never add synchronized mechanical or gunfire sound effects onto the silent 1962 clip (`VF-11`).

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`[RULE-05-PRONUNCIATION]`)

| Thuật ngữ / Tên gốc trong tài liệu | Chữ viết chuẩn đọc trong `05` / `05b` | Hướng dẫn đọc / `/IPA/` tham khảo | Mục cần nghe kiểm tại Tầng 8 |
| :--- | :--- | :--- | :--- |
| `M50 Ontos` | `M-fifty Ontos` | `em FIF-ty ON-tohs` (`/ˌɛm ˈfɪfti ˈɒntɒs/`) | Giữ trọng âm `ON-tohs` tự nhiên (`B01`). |
| `Huế` | `Hue` | `HWAY` (`/hweɪ/`) | Tránh đọc thành `hyoo` (`"hue"` màu sắc) ở `B03`. |
| `Stanley Hughes` | `Stanley Hughes` | `STAN-lee HYOOZ` (`/ˈstænli hjuːz/`) | Rõ âm đầu `H` (`B04`). |
| `1967` / `1968` | `nineteen sixty-seven` / `nineteen sixty-eight` | — | Đọc mạch lạc, không nuốt âm cuối (`B02–B03`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Allowlist Tag (`D-212`)

- **Allowlist `strip_voice_tags.py` (`Eleven v4` · `03_STYLE_GUIDE.md` §4.1):**
  `--allow="chuckles,conversational,curious,dryly,engaging,intrigued,lightly amused,measured,observant,reflective,sober,solemnly,somber,storytelling,thoughtfully,warmly"` (`BANNED_TAGS` bị cấm `100%`).
- **`§3b` giữ `100%` chữ sạch (`0` tag)** làm baseline `D-212`; `§4` tách **mỗi câu một khung `` ```text `` riêng (`T01..T12`)**.
- **Khoảng lặng `video-retime` tách ngoài file thu (`start` trên `timeline.json`):**
  - `[Ghi chú dựng — Hold 1]`: `0.5 s` mở mắt vào `VF-11` trước `T01` + `0.5 s` sau `T01` cho nét hình tự rơi (`B01` tổng `non_vo = 1.0 s`).
  - `[Ghi chú dựng — Hold 2]`: `1.0 s` dừng quan sát cận `6` nòng `VA-12` trong `B02`.
  - `[Ghi chú dựng — Neutral Shift]`: **`1.0 s` nhịp chuyển trung tính** đầu `B03` (`Huế`) + `1.0 s` giữ ảnh `VA-11` cuối `B04`.
  - `[Ghi chú dựng — Funnel Hold]`: `2.0 s` cuối `B05` giữ sạch vùng `Related Video`.

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag)

| Mã | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (`Delivery Cue`) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` | `B01` | Narrator | Well... that's one way to stand out. | `T01_narrator_stand_out.mp3` | Ngạc nhiên hóm nhẹ trước hình `VF-11` |
| `T02` | `B01` | Narrator | It's called the M-fifty Ontos. | `T02_narrator_m50_ontos.mp3` | Định danh sớm rõ chữ |
| `T03` | `B02` | Narrator | Marines built anti-tank battalions around this six-gun tracked vehicle. | `T03_narrator_antitank_role.mp3` | Tò mò, giới thiệu chức năng |
| `T04` | `B02` | Narrator | Only problem: American units in Vietnam rarely ran into enemy tanks. | `T04_narrator_rarely_tanks.mp3` | *Dry wit* nhẹ ở *Only problem* |
| `T05` | `B02` | Narrator | By nineteen sixty-seven, those battalions shrank to companies. | `T05_narrator_shrank_companies.mp3` | Văn nói điềm đạm |
| `T06` | `B02` | Narrator | So why keep it? | `T06_narrator_why_keep.mp3` | Hỏi gọn tự nhiên dẫn sang `B03` |
| `T07` | `B03` | Narrator | In February nineteen sixty-eight, the answer came in Hue. | `T07_narrator_answer_hue.mp3` | Hạ tông trung tính hoàn toàn |
| `T08` | `B04` | Narrator | During intense street fighting across the city, Marine infantry needed close support. | `T08_narrator_hue_streets.mp3` | Nghiêm túc, tôn trọng (`[NO-HUMOR ZONE]`) |
| `T09` | `B04` | Narrator | Colonel Stanley Hughes noted the Ontos opened routes through masonry walls. | `T09_narrator_hughes_walls.mp3` | Rõ ràng, quy gán đúng chủ thể |
| `T10` | `B04` | Narrator | It proved vital for infantry, even with heavy crew losses. | `T10_narrator_crew_losses.mp3` | Chậm, trang trọng ở mất mát |
| `T11` | `B05` | Narrator | Designed for tank battles, the Ontos was reshaped by the ground. | `T11_narrator_reshaped_ground.mp3` | Lắng lại, khép gọn ý Short |
| `T12` | `B05` | Narrator | Explore the war's other armored machines in the full episode. | `T12_narrator_funnel_long.mp3` | Ấm áp, mời tự nhiên sang bản dài |

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..T12` · `AA-22`)

### `B01` (`0:00–0:07` · `13` từ · `~4.7 s` @165 WPM · `VO avail=6 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Để hình `VF-11` dẫn nửa giây đầu; nhấn nhẹ bất ngờ ở *Well...* rồi vào tên *M-fifty Ontos* rõ ràng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** `1` motif tò mò thưa; **tuyệt đối `0` tiếng động cơ/xích/súng giả đồng bộ trên `VF-11` câm (`-an`)**.

**`T01`** -> `T01_narrator_stand_out.mp3` *(lightly amused: Nhìn thấy dáng xe lạ đang chạy)*
```text
[lightly amused] Well... that's one way to stand out.
```

**`T02`** -> `T02_narrator_m50_ontos.mp3` *(curious: Giới thiệu sớm tên xe)*
```text
[curious] It's called the M-fifty Ontos.
```

### `B02` (`0:07–0:25` · `35` từ · `~12.7 s` @165 WPM · `VO avail=17 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Nhịp gọn, rõ nghịch lý thiết kế; nhẹ nhàng giữ độ dí dỏm vừa phải ở *Only problem*, không cười giễu.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Giảm density nhạc trước `T04–T06` để câu chữ tự tạo nhịp.

**`T03`** -> `T03_narrator_antitank_role.mp3` *(conversational: Chức năng ban đầu)*
```text
[conversational] Marines built anti-tank battalions around this six-gun tracked vehicle.
```

**`T04`** -> `T04_narrator_rarely_tanks.mp3` *(dryly: Nét trớ trêu của thực địa)*
```text
[dryly] Only problem: American units in Vietnam rarely ran into enemy tanks.
```

**`T05`** -> `T05_narrator_shrank_companies.mp3` *(conversational: Mốc thu gọn cuối 1967)*
```text
[conversational] By nineteen sixty-seven, those battalions shrank to companies.
```

**`T06`** -> `T06_narrator_why_keep.mp3` *(curious: Câu hỏi ngắn dẫn sang Huế)*
```text
[curious] So why keep it?
```

### `B03` (`0:25–0:31` · `10` từ · `~3.6 s` @165 WPM · `VO avail=5 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển hẳn sang giọng trung tính, điềm tĩnh khi bước sang Huế `1968`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Hạ nhạc nền xuống thoáng nhẹ chuẩn bị ảnh thực địa `VA-11`.

**`T07`** -> `T07_narrator_answer_hue.mp3` *(measured: Định vị trung tính Huế 2/1968)*
```text
[measured] In February nineteen sixty-eight, the answer came in Hue.
```

### `B04` (`0:31–0:48` · `33` từ · `~12.0 s` @165 WPM · `VO avail=16 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** `[NO-HUMOR ZONE]` hoàn toàn; tôn trọng tối đa lính TQLC và tổn thất kíp xe.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Không nhạc vui, không SFX nổ; để câu văn tự giữ sức nặng.

**`T08`** -> `T08_narrator_hue_streets.mp3` *(sober: Bối cảnh chiến sự đô thị Huế)*
```text
[sober] During intense street fighting across the city, Marine infantry needed close support.
```

**`T09`** -> `T09_narrator_hughes_walls.mp3` *(measured: Quy gán Đại tá Stanley Hughes)*
```text
[measured] Colonel Stanley Hughes noted the Ontos opened routes through masonry walls.
```

**`T10`** -> `T10_narrator_crew_losses.mp3` *(solemnly: Khép đoạn Huế trang nghiêm)*
```text
[solemnly] It proved vital for infantry, even with heavy crew losses.
```

### `B05` (`0:48–1:00` · `21` từ · `~7.6 s` @165 WPM · `VO avail=10 s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ nhịp ấm, không bật cười trở lại sau Huế; mời xem bản dài nhẹ nhàng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** Khép motif gọn gàng, chừa `2 s` đuôi sạch cho `Related Video`.

**`T11`** -> `T11_narrator_reshaped_ground.mp3` *(reflective: Payoff hoàn chỉnh của Short)*
```text
[reflective] Designed for tank battles, the Ontos was reshaped by the ground.
```

**`T12`** -> `T12_narrator_funnel_long.mp3` *(warmly: CTA phễu D-088 sang EP-06 bản dài)*
```text
[warmly] Explore the war's other armored machines in the full episode.
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | **`~40.7 s` VO tính toán** (`112` từ @ `165 WPM effective`) + `6.0 s non_vo` = **`~46.7 s`** | Trần nháp `short/04 v1.1` là `<= 114` từ (`60 s` trần Short). |
| Giọng đúng cấu hình (`Đã gen & đo`) | **`47.28 s` (`12/12` file · `0.93 MiB`)** | Đã tạo bằng ElevenLabs `Chuck Miller · eleven_v4` (`HIGUfNOdjuWQwwapnTRW`, Flow `yNVzfB1q3w0l8yWck62f`, được Owner duyệt `2026-12-15`) tại `assets/audio/`: `T01=2.88s, T02=2.48s` (`B01=5.36s`), `T03=4.24s, T04=5.44s, T05=4.00s, T06=1.68s` (`B02=15.36s`), `T07=4.24s` (`B03=4.24s`), `T08=5.20s, T09=4.80s, T10=4.32s` (`B04=14.32s`), `T11=4.40s, T12=3.60s` (`B05=8.00s`). |
| Kiểm tra kỹ thuật âm thanh | **PASS (`0` lỗi · `0` outlier ZCR)** | `ffprobe / ffmpeg -v error`: `0` lỗi giải mã (`44100 Hz mono`); `volumedetect`: `mean_volume` `[-27.8, -23.5] dB`, `max_volume` `[-11.6, -4.1] dB`; `0.5s` ZCR toàn tập `82` file `<= 0.4559` (`outliers=[]`). |
| Nghe kiểm tra trên timeline | Khớp chuẩn ở Tầng 6/8 | Căn `timeline.json` (`VP-041_en`) theo giây đo thật (`47.28 s` + khoảng nghỉ `~10.3 s` = `~57.6 s <= 60 s`), `0` *retime* ép giọng; kiểm nghe `1x` trên bản dựng ở Tầng 8. |

**Bàn giao Tầng 6 (`VP-041_en`):** `12/12` tệp `T01..T12` đã có sẵn tại [`../../assets/audio/`](../../assets/audio/) để gắn trực tiếp vào `timeline.json` của `short/06_VISUAL_STORYBOARD.md`.
