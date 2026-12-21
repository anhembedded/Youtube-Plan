# 06b — Thiết kế Âm thanh (Audio Design & 4-Layer Mix — Bản dài 16:9)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`, `30 fps`, **`20:46.54` preview đã render** · đồng bộ **`1:1`** với `VP-047_en/timeline.json` & [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md) `v1.9`)
- **Voice khóa:** **`Michael Tran Vietnamese-American Voice` (`EliyIyR0jlrh5WJTn4Vz`, `eleven_v4`)** · dự phòng: `Viet Doan` (`tbLKqwAlNrjiwWmLpxI7`).
- **Thời lượng thực đo (`VP-047_en`):** `2614` từ / **`239` clip `T01..T239`** (`17:20.24` VO thuần @ `150.8 WPM`) + **`91.80 s` khoảng nghỉ đạo diễn `SIL-01..SIL-39`** (`37.60 s` giữa beat + `54.20 s` cuối beat/chuyển chương) + **`95.50 s` nhịp thở tự nhiên giữa các câu** (`0.42 s` câu thường, `0.65 s` câu hỏi / câu `<= 5` từ) + `11.0 s` thẻ nguồn (`S21`) + `8.0 s` đuôi End Screen (`S22`) = **`20:46.54` (`1246.54 s`)**.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20` (cập nhật đồng bộ `VP-047_en` `2026-12-21`)
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Draft **`v1.9`** — Đã khôi phục **`SIL-01..SIL-39` (`91.80 s`)** + nhịp thở câu (`95.50 s`), nâng cấp nhạc nền **`BGM-27`/`BGM-28`**, bổ sung **`SFX-57..63`**, đã render bản preview `20:46.54` (`DL-1/DL-2/DL-3 PASS`, `OVERLAPS: 0`). Chờ Owner duyệt nhịp & âm thanh trước khi xuất `final` `1080p @ 30 fps`.

---

## 1. Kiến trúc Hòa âm 4 Lớp (`4-Layer Mix`)

- **Lớp 1 — Dialogue:** `239` tệp `T01..T239` (HPF `< 80 Hz`, de-ess nhẹ, **`-14.0 LUFS (±1.0)`**, **`True Peak <= -1.0 dBTP`**). **Chỉ `S09` (`B09`, `VF-01`) là ứng viên bật tiếng gốc lịch sử `8–12 s`**; `VF-02..07` `mute` (`VF-04` bắt buộc `mute`).
- **Lớp 2 — Room Tone & Ambience:** `SFX-25` (`-36 dB`) chỉ dùng khi cần nối take, không phủ kín tập; ambience rừng thiết kế ở `B10/S10` ghi rõ là thiết kế.
- **Lớp 3 — BGM:** Hành trình `BGM-23` (mở tò mò) → `BGM-25` (phân tích/công nghiệp) → `BGM-24` (dry wit nhẹ) → `BGM-09` (tối giản/im ở `NO-HUMOR ZONE`) → `BGM-10` (motif `Trường Sơn`) → `BGM-22/11` (reprise ấm & End Screen). Mức `v-m` tham chiếu `12–26 dB`, chỉnh theo tai.
- **Lớp 4 — Editorial SFX:** Chọn theo ý đồ trải nghiệm; **`0`** tick theo chữ, **`0`** shutter mặc định, **`0`** laugh track, **`0`** tiếng chiến trường giả trên footage câm.

---

## 2. Bản đồ Âm thanh & Khoảng không lời (`S01..S22` · `SIL-01..SIL-20`)

### `S01` (`B01` · `T01–T13` · `0:00.00 - 0:59.24`)
- **BGM:** BGM-23 motif A (plucked soft + air) — tiết chế, không trailer hit
- **SFX / Ambience:** SFX-54 (radio trừu tượng rất ngắn, chỉ trên `VA-11`, tắt khi lời vào) + room tone nhẹ
- **Nhịp thở & Tông:** `SIL-01` (1.0s) — Hold 2 vật (radio minh họa + trung tâm máy tính) trước câu hỏi mở đầu

### `S02` (`B02` · `T14–T24` · `0:59.24 - 1:57.16`)
- **BGM:** BGM-23 motif B (discovery) — hạ nhẹ dưới cụm `initial estimate` & Early Soft CTA
- **SFX / Ambience:** `0` SFX sting ở CTA; room tone liền mạch
- **Nhịp thở & Tông:** `SIL-02` (0.8s) — Nhịp thở ngắn sau Early Soft CTA trước khi quay về năm 1966

### `S03` (`B03` · `T25–T36` · `1:57.16 - 2:54.18`)
- **BGM:** BGM-25 neutral low pulse — giảm độ bận khi nhắc chiến tranh
- **SFX / Ambience:** `0` SFX nổ/máy bay; room tone `SFX-25` (-36 dB) chỉ khi nối take
- **Nhịp thở & Tông:** `SIL-03` (1.5s) — Khoảng nhìn ảnh bối cảnh cuối beat — không VO, không SFX

### `S04` (`B04` · `T37–T50` · `2:54.18 - 3:58.78`)
- **BGM:** BGM-25 analytical — chuyển sắc tò mò, không tick theo chữ
- **SFX / Ambience:** `0` tick theo chữ; khoảng thoáng tự nhiên
- **Nhịp thở & Tông:** `SIL-04` (1.0s) — Cho mắt so sánh 2 nhánh (hàng rào giấy vs. mạng thông tin)

### `S05` (`B05` · `T51–T64` · `3:58.78 - 4:56.40`)
- **BGM:** BGM-24 dry wit (nhẹ) — chỉ quanh joke `filing cabinet`, thưa khi phân nhánh
- **SFX / Ambience:** `SFX-28` tiếng giấy rất khẽ (chỉ nếu có chuyển động hồ sơ); `0` laugh track
- **Nhịp thở & Tông:** `SIL-05` (0.9s) — Comedy pause sau joke `filing cabinet` — không laugh track

### `S06` (`B06` · `T65–T84` · `4:56.40 - 5:56.96`)
- **BGM:** Tắt nhạc hoàn toàn ở ví dụ phòng ngủ (`SIL-06`) → trở lại neutral/restrained cuối beat
- **SFX / Ambience:** `TBD-Night-window` (tiếng động gia đình nguyên bản không nhận dạng nguồn) trước `SIL-06`
- **Nhịp thở & Tông:** `SIL-06` (2.0s) — Discovery pause sau tiếng động ngoài phòng ngủ để khán giả tự đoán

### `S07` (`B07` · `T85–T95` · `5:56.96 - 6:51.82`)
- **BGM:** BGM-25 industrial scale (phiên bản khác B03/B04) — không hum đều xuyên chương
- **SFX / Ambience:** `SFX-55` (hum phòng máy minh họa rất nhẹ trên plate `IBM 360/65`, tắt trước punchline)
- **Nhịp thở & Tông:** `SIL-07` (1.5s) — Reveal quy mô phòng máy `IBM 360/65` trước punchline `own office`

### `S08` (`B08` · `T96–T109` · `6:51.82 - 7:44.58`)
- **BGM:** BGM-24 dry wit nhẹ → hạ hoàn toàn trước câu cuối chuyển `B09`
- **SFX / Ambience:** `0` cartoon SFX / boing / shutter / laugh track
- **Nhịp thở & Tông:** `SIL-08` (1.0s) — Deadpan pause sau joke email hủy dự án, hạ sạch tông hài trước `B09`

### `S09` (`B09` · `T110–T122` · `7:44.58 - 8:46.34`)
- **BGM:** NO-HUMOR ZONE: BGM-09 tối giản hoặc im hẳn khi nhắc Khe Sanh, không drone dọa nạt
- **SFX / Ambience:** **Ứng viên `VF-01` archival audio (`8–12 s`, `-6 dB` + limiter, nhãn `Archival Audio · U.S. DoD DIMOC`)**; `0` SFX giả
- **Nhịp thở & Tông:** `SIL-09` (2.0s) — NO-HUMOR ZONE — khoảng lặng sau Khe Sanh trước chuyển chính sách

### `S10` (`B10` · `T123–T134` · `8:46.34 - 9:38.76`)
- **BGM:** BGM-10 motif `Trường Sơn` mở ấm dần — không nhạc khải hoàn
- **SFX / Ambience:** Room tone / ambience rừng thiết kế (`-34..-36 dB`, ghi rõ thiết kế, không radio giả)
- **Nhịp thở & Tông:** `SIL-10` (2.5s) — Ambient/motif mở sang không gian dãy núi `Trường Sơn` không thoại

### `S11` (`B11` · `T135–T141` · `9:38.76 - 10:19.24`)
- **BGM:** NO-HUMOR ZONE: BGM-09 thưa, rút về room tone ở câu thương vong
- **SFX / Ambience:** Room tone `SFX-25` (-36 dB); `0` tiếng nổ giả, `VF-04` **bắt buộc `MUTE`**
- **Nhịp thở & Tông:** `SIL-11` (2.0s) — Emotional pause (NO-HUMOR ZONE) — nhạc rút về room tone

### `S12` (`B12` · `T142–T150` · `10:19.24 - 11:10.32`)
- **BGM:** BGM-23 discovery trở lại rất nhẹ — không trailer hit
- **SFX / Ambience:** `0` SFX; ưu tiên nghe rõ phát âm `Nguyễn Bá Tòng` & `U Bò`
- **Nhịp thở & Tông:** `SIL-12` (1.0s) — Nhịp thở trước khi nhắc tên `Nguyễn Bá Tòng · U Bò 1970`

### `S13` (`B13` · `T151–T164` · `11:10.32 - 12:00.16`)
- **BGM:** BGM-23 thưa, giữ tò mò, dứt gọn cuối câu cắt sang radio
- **SFX / Ambience:** Room tone nhẹ trong `SIL-13`; `0` âm cơ khí giả
- **Nhịp thở & Tông:** `SIL-13` (2.0s) — Discovery pause để khán giả tự nhìn hiện vật trước nhãn `cây nhiệt đới`

### `S14` (`B14` · `T165–T178` · `12:00.16 - 13:07.80`)
- **BGM:** BGM-23 rút nhịp khi chuyển sang hệ quả; không stinger thắng lợi
- **SFX / Ambience:** `SFX-54` reprise rất ngắn trên `VA-11/12` rồi rút ngay; `0` fake broadcast / tiếng bom
- **Nhịp thở & Tông:** `SIL-14` (1.8s) — Giữ hình sau câu kết quả giai thoại, tách rõ trước thành ngữ

### `S15` (`B15` · `T179–T189` · `13:07.80 - 14:01.78`)
- **BGM:** BGM-10 trung tính ấm — không hiệu ứng chiến trường
- **SFX / Ambience:** `0` SFX nổ hoặc máy phát
- **Nhịp thở & Tông:** `SIL-15` (1.5s) — Để ảnh đường & người lao động tự kể, không punchline

### `S16` (`B16` · `T190–T204` · `14:01.78 - 15:05.78`)
- **BGM:** BGM-25 thưa, bỏ tick từng số; lắng xuống sau joke `spreadsheet`
- **SFX / Ambience:** `0` tick từng số; `0` SFX sau câu đùa `spreadsheet`
- **Nhịp thở & Tông:** `SIL-16` (2.0s) — Để khán giả tự đọc chart `6k/10k/20k` trước câu hỏi `spreadsheet`

### `S17` (`B17` · `T205–T215` · `15:05.78 - 15:58.50`)
- **BGM:** BGM-10 motif `Trường Sơn` reprise có chiều sâu (không triumph)
- **SFX / Ambience:** Room tone nhẹ trong `SIL-17`
- **Nhịp thở & Tông:** `SIL-17` (2.0s) — Non-VO tư liệu người và đường Trường Sơn trước khi chuyển `1972`

### `S18` (`B18` · `T216–T222` · `15:58.50 - 16:33.06`)
- **BGM:** BGM-25 lắng dần về texture thưa rồi tan
- **SFX / Ambience:** `0` card-close / shutter
- **Nhịp thở & Tông:** `SIL-18` (2.0s) — Nhạc lắng xuống texture thưa khi công nghệ khép lại

### `S19` (`B19` · `T223–T230` · `16:33.06 - 17:15.54`)
- **BGM:** NO-HUMOR ZONE: BGM-10 ấm trung tính, không epic
- **SFX / Ambience:** `0` hiệu ứng giả ghi âm nhân vật
- **Nhịp thở & Tông:** `SIL-19` (2.0s) — NO-HUMOR ZONE — khoảng lặng nhân văn trên hiện vật/tư liệu

### `S20` (`B20` · `T231–T237` · `17:15.54 - 17:47.34`)
- **BGM:** BGM-22/23 reprise ấm, nhường khoảng thở ở `SIL-20`
- **SFX / Ambience:** Callback tiếng động đời thường cực khẽ từ `B06` (nếu phù hợp sau audition); `0` âm đóng sách
- **Nhịp thở & Tông:** `SIL-20` (3.0s) — Final image hold full-width trước thẻ nguồn & End Screen

### `S21` (Selected Sources · `VO=N/A` · `17:47.34 - 17:58.34`)
- **BGM:** BGM-22/23 reprise rất mỏng, chuẩn bị chuyển vào `S22`
- **SFX / Ambience:** `0` SFX
- **Nhịp thở & Tông:** `11.0 s` tĩnh sạch để khán giả lướt nguồn mà không bị ngắt lời

### `S22` (`B22` · `T238–T239` · `17:58.34 - 18:12.74`)
- **BGM:** BGM-11 hoặc reprise fade tự nhiên dưới End Screen — `0` SFX
- **SFX / Ambience:** `0` SFX
- **Nhịp thở & Tông:** `—` (0.0s) — Không có silence cue ngoài tail End Screen

---

## 3. Bản đồ Đồng bộ Thực thi `VP-047_en` `v1.9` (`20:46.54` · `SIL-01..SIL-39`)

> Mục này là **nguồn sự thật hiện hành** khớp `1:1` với `produce/VP-047_en/timeline.json` và bản preview đã render (`mcnamara-electronic-fence-1966-1973_preview.mkv`, `20:46.54`). Các mục `S01..S22` ở §2 giữ làm dấu vết lập kế hoạch `v1.8`.

### 3.1 Nhạc nền chiến trường (`BGM-27` / `BGM-28` · ElevenLabs `music_v2_5`)
- **`BGM-27_vietnam-battlefield-dark-tension.mp3` (`8.5–9.0 dB` dưới giọng):** dùng cho các beat căng thẳng/chiến trường/công nghệ (`B01, B03, B05, B07, B08, B09, B12, B14, B16`).
- **`BGM-28_truong-son-night-solemn.mp3` (`8.5–10.0 dB` dưới giọng):** dùng cho các beat đêm rừng/con người/`Trường Sơn`/suy ngẫm (`B02, B04, B06, B10, B11, B13, B15, B17, B18, B19, B20`).
- **`BGM-11` (`9.0 dB` dưới giọng):** đóng màn tại `S21/S22` (`B22`).

### 3.2 Lớp SFX khí quyển gắn theo từng clip `VF-*` (`SFX-54..SFX-63`)
- **`SFX-54` (radio dial abstract, `-16 dB`):** `B01` mở đầu & `B14` reprise.
- **`SFX-55` (mainframe room hum, `-25 dB`):** `B07` (Task Force Alpha / IBM 360).
- **`SFX-56` (night window ambience, `-20 dB`):** `B06` (ví dụ phòng ngủ).
- **`SFX-57` (distant Huey rotor, `-19 dB`):** `VF-03`, `VF-04`.
- **`SFX-58` (distant artillery rumble, `-18 dB`):** `VF-12`.
- **`SFX-59` (jungle monsoon rain, `-20 dB`):** `VF-10`, `VF-11`, `VF-13`.
- **`SFX-60` (distant jet flyover, `-19 dB`):** `VF-05`.
- **`SFX-61` (muddy jungle footsteps, `-19 dB`):** `VF-14` (đội hình hành quân trong rừng `Trường Sơn`).
- **`SFX-62` (distant bombing horizon, `-18 dB`):** `VF-01`, `VF-09`.
- **`SFX-63` (military radio relay static, `-20 dB`):** `B05`, `B07`, `B14`.

### 3.3 Toàn bộ `39` Khoảng nghỉ Đạo diễn (`SIL-01..SIL-39` = `91.80 s`) + Nhịp thở câu (`95.50 s`)
- **Nhịp thở tự nhiên giữa các câu (ngoài danh sách `SIL-*`):** `0.42 s` câu thường, `0.65 s` câu hỏi hoặc câu ngắn `<= 5` từ (`95.50 s` tổng, ghép PCM `44.1 kHz mono → MP3 192k`, không cộng đúp vào điểm `SIL-*`).
- **Khoảng nghỉ giữa beat (`37.60 s`):**
  - `SIL-01` **trước `T01`** (`0.6 s`) — Radio dial crackle trước câu mở đầu.
  - `SIL-02` **sau `T05`** (`1.2 s`) — Nhịp đối lập sau *“two very different shopping budgets”*.
  - `SIL-03` **sau `T08`** (`2.2 s`) — Giữ kịch tính sau *“supply traffic carried on”*.
  - `SIL-05` **sau `T19`** (`1.2 s`) — Nghỉ trước câu định vị người kể Việt Nam (`T20`).
  - `SIL-06` **sau `T22`** (`3.0 s`) — **Chapter Card `CH01`** (`PART I · 1966: The Billion-Dollar Bet`) + `SFX-63` (`-20 dB`) sau Early Soft CTA.
  - `SIL-09` **sau `T45`** (`1.4 s`) — Để kết luận JASON *“no measurable effect”* lắng xuống.
  - `SIL-11` **sau `T57`** (`1.2 s`) — Comedy pause sau *“filing cabinet”*.
  - `SIL-13` **sau `T71`** (`4.5 s`) — **Discovery Pause:** cửa sổ phòng ngủ, khán giả tự đoán.
  - `SIL-14` **sau `T74`** (`1.5 s`) — Deadpan sau *“proud owner of a mystery”*.
  - `SIL-16` **sau `T86`** (`1.5 s`) — Reveal quy mô phòng máy sau *“Look at that room”*.
  - `SIL-17` **sau `T90`** (`1.2 s`) — Comedy pause sau *“hoped for a chair”*.
  - `SIL-19` **sau `T106`** (`1.8 s`) — Deadpan sau *“project cancellation email”*.
  - `SIL-21` **sau `T111`** (`1.8 s`) — Nhịp lắng Khe Sanh (`NO-HUMOR ZONE`).
  - `SIL-24` **sau `T137`** (`3.5 s`) — **Emotional Pause** sau câu nhắc thương vong (`NO-HUMOR ZONE`).
  - `SIL-27` **sau `T158`** (`3.0 s`) — **Discovery Pause** trên ảnh thật `ADSID/ACOUSID` (`VA-25`) sau *“What would you call it?”*.
  - `SIL-29` **sau `T169`** (`3.5 s`) — Im lặng sau kết cục giai thoại chiếc radio.
  - `SIL-30` **sau `T175`** (`3.0 s`) — Dư âm thành ngữ *“gậy ông đập lưng ông”*.
  - `SIL-32` **sau `T183`** (`2.0 s`) — Suy ngẫm về công việc bình thường giữa chiến tranh.
  - `SIL-34` **sau `T195`** (`1.5 s`) — Dry-wit sau *“spreadsheet”*.
- **Khoảng nghỉ cuối beat & chuyển chương lớn (`54.20 s`):**
  - `SIL-04` **sau `B01`** (`1.8 s`), `SIL-07` **sau `B02`** (`2.5 s`), `SIL-08` **sau `B03`** (`2.5 s`), **`SIL-10` sau `B04`** (`3.0 s` — **Chapter Card `CH02`** + `SFX-63` `-20 dB`), `SIL-12` **sau `B05`** (`2.2 s`), `SIL-15` **sau `B06`** (`2.2 s`), `SIL-18` **sau `B07`** (`1.8 s`), **`SIL-20` sau `B08`** (`3.5 s` — **Chapter Card `CH03`** `NO-HUMOR ZONE` + `SFX-62` `-18 dB`), **`SIL-22` sau `B09`** (`3.5 s` — **Chapter Card `CH04`** `Trường Sơn` + `SFX-59` `-20 dB`), **`SIL-23` sau `B10`** (`5.0 s` — silent storytelling *“Just look at the land.”*), `SIL-25` **sau `B11`** (`2.2 s`), `SIL-26` **sau `B12`** (`2.0 s`), **`SIL-28` sau `B13`** (`3.0 s` — **Chapter Card `CH05`** + `SFX-54` `-16 dB`), `SIL-31` **sau `B14`** (`2.0 s`), `SIL-33` **sau `B15`** (`2.2 s`), `SIL-35` **sau `B16`** (`2.5 s`), **`SIL-36` sau `B17`** (`3.5 s` — **Chapter Card `CH06`** + `SFX-62` `-18 dB`), `SIL-37` **sau `B18`** (`2.8 s`), **`SIL-38` sau `B19`** (`3.5 s`), **`SIL-39` sau `B20`** (`4.5 s` — lắng trước `Selected Sources`).

---

## Cập nhật Đồng bộ Bản dựng v3 (`2026-12-21`, `DEF-02` — Đổi lịch `BGM` sáng hơn)

Theo phản hồi Owner (*"nhạc tốt, nhưng tối quá, cần đánh giá lại nhạc"*), lịch nhạc trong `produce/VP-047_en/timeline.json` v3 đã chuyển từ `98%` `BGM-27/28` sang dải *Historical Adventure & Discovery*:
- **`B01–B04` (`0:00–4:33`):** `BGM-23` (*Curious Historical Adventure*, 96 BPM, `below_voice_db: 11.0`)
- **`B05–B07` (`4:33–7:59`):** `BGM-24` (*Light Wit & Archival Detective*, 102 BPM, `below_voice_db: 11.5`)
- **`B08` (`7:59–9:03`):** `BGM-25` (*Industrial Weight & Calm Tension*, 72 BPM, `below_voice_db: 11.0`)
- **`B09` (`9:13–10:23`, `[NO-HUMOR ZONE]`):** `BGM-28` (*Trường Sơn Night Solemn*, `below_voice_db: 11.0`)
- **`B10` (`10:23–11:23`):** `BGM-23` (`below_voice_db: 11.0`)
- **`B11` (`11:23–12:09`, `[NO-HUMOR ZONE]`):** `BGM-28` (`below_voice_db: 11.0`)
- **`B12–B13` (`12:09–14:08`):** `BGM-23` (`below_voice_db: 11.0`)
- **`B14–B17` (`14:08–18:43`):** `BGM-24` (`below_voice_db: 11.5`)
- **`B18` (`18:43–19:20`):** `BGM-25` (`below_voice_db: 11.0`)
- **`B19` (`19:20–20:06`, `[NO-HUMOR ZONE]`):** `BGM-28` (`below_voice_db: 11.0`)
- **`B20` (`20:06–20:42`):** `BGM-26` (*Airborne Wonder Horizon*, 84 BPM, `below_voice_db: 10.5`)
- **`S21–S22` (`20:42–21:09`):** `BGM-11` (*Reflective End*, `below_voice_db: 10.5`)
- **Trần loudness:** `lufs: -14.0`, `true_peak_db: -2.5` (đo trên preview v3: **`-14.8 LUFS`**, **`-1.2 dBTP`**, `voice_over_music_db: 8.7–16.0 dB`).
