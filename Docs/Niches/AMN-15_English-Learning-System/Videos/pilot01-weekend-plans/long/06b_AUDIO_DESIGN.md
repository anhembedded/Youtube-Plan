# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`05 v2.3` & `06 v2.21`, `-14.3 LUFS`, `-1.3 dBTP`, `48 kHz AAC-LC`; baseline `timeline.json` v2: `218.80 s` video / `218.92 s` audio)
- **Ngày lập:** 2026-12-03 (`v2.3` Sound Design Pass; `v2.4` đồng bộ `2026-12-10` theo `v2.21 Narrative Clarity & Guided Learning Pass`)
- **Mục tiêu:** Đảm bảo Foley SFX đa lớp sạch bản quyền `100%` (`D-039`, `D-100`), khóa audio `S04` micro-story & `ORI-01..06` bằng giọng `Jessica` hiện hành, và đóng điều kiện `VA-04` trước `HG-2`.

---

## 1. Bảng Danh mục Foley SFX & BGM Đã Lưu (`assets/audio/sfx/` — `VA-04`)

| ID Âm thanh | Beat sử dụng | Mô tả âm thanh | Nguồn & Tệp thực tế (Đo `ffprobe` / `ebur128`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| `SFX-01` | `B01`, `B06` | Tiếng bước chân nhẹ trong phòng / ngoài phố | Owner gen ElevenLabs: `SFX-01_footsteps-bedroom_take1.mp3` (`3.08s`, `-39.8 LUFS`; `take2`: `-46.3 LUFS`) | `🟢 CLEARED` |
| `SFX-02` | `B01–B02` | Tiếng *BUZZ + PING* tin nhắn điện thoại sắc nét | Owner gen ElevenLabs: `SFX-02_phone-ping.mp3` (`1.76s`, `-26.2 LUFS`) | `🟢 CLEARED` |
| `SFX-03` | `B01–B02` | Tiếng gõ phím laptop nhanh | Owner gen ElevenLabs: `SFX-03_keyboard-typing_take2.mp3` (`3.20s`, `-33.4 LUFS`; `take1/take3` giữ dự phòng) | `🟢 CLEARED` |
| `SFX-04` | `B03` | Tiếng mưa rơi ngoài cửa sổ (chỉ dùng ở `B03`, **0%** ở `B02`) | Owner gen ElevenLabs: `SFX-04_rain-window_take2.mp3` (`10.88s`, `-47.2 LUFS`; `take1`: `-47.5 LUFS`) | `🟢 CLEARED` |
| `SFX-05` | `B04–B05` | Không khí quán café êm (ly tách sứ chạm nhẹ) | Owner gen ElevenLabs: `SFX-05_cafe-ambience_take2.mp3` (`10.88s`, `-36.8 LUFS`; `take1`: `-44.9 LUFS`) | `🟢 CLEARED` |
| `SFX-06` | `B06–B07` | Không khí phố sáng + chợ nghệ thuật ngoài trời rộn ràng nhẹ | Owner gen ElevenLabs: `SFX-06_street-market_take2.mp3` (`10.88s`, `-38.2 LUFS`; `take1`: `-39.3 LUFS`) | `🟢 CLEARED` |
| `SFX-07` | `B08` | Tiếng gõ cửa gỗ 2 nhịp (`0..1.35s`) + *ting* dịu (`1.45..2.85s`) sau `7.0s` | Owner gen ElevenLabs: `SFX-07_door-knock-chime_take2.mp3` (`2.88s`, `-29.2 LUFS`; `take1`: `-35.2 LUFS`) | `🟢 CLEARED` |
| `SFX-25` | `B08` | Nền phòng văn phòng yên tĩnh dưới `7.0s` Free Response | Kho dùng chung dự án: `Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3` (`-38 dB`, ElevenLabs dự án) | `🟢 CLEARED` |
| `BGM-01` | `B01–B08` | Nhạc nền acoustic ấm nhẹ (`44.1 kHz stereo`, ducking dưới thoại `-24 dB`, ngắt theo Silence Map) | Owner gen ElevenLabs (`2026-12-04`): `assets/audio/music/BGM-01_urban-acoustic-warm_30s.mp3` (`30.04s`, `-15.1 LUFS`, `Peak -1.2 dBFS`) | `🟢 CLEARED` |
| `AUD-END` | `B09` (`MF-11` & `END-01`) | Nhạc hiệu kết tập **AMN-15 (`30.04s`)** — acoustic guitar tươi vui kết mở, dùng lại giữa các tập dài | Owner gen ElevenLabs (`2026-12-04`): `assets/audio/music/AUD-END_amn15-outro-jingle_30s.mp3` (`30.04s`, `-14.5 LUFS`, `Peak -1.1 dBFS`) | `🟢 CLEARED` |

### Prompt tạo `AUD-END` (ElevenLabs — chọn duration `15.0 s`)
```text
Warm cheerful indie acoustic guitar and gentle marimba outro jingle for a friendly cozy urban comedy series, bright uplifting chord progression with soft vinyl warmth and playful relaxed vibe, clean loop-friendly finish, zero vocals, zero heavy drums
```


### 1.1 Đối chiếu âm thanh v2.37

Dùng [bản đồ bảy chương](04_STORY_ARCHITECTURE.md) làm mốc thay cho bản 4 Phase khi review v2.37. [Sổ asset](../asset-register-long-en.md) có định danh từng tệp; [recipe bản nền](../owner-review/native-v234/render_native.py) lấy luồng AAC từ v2.33, và [recipe v2.37](../owner-review/cap-voice-v237/rebuild_voice.py) thay ba take Cap ở năm vị trí sau khi ghép v2.35.

| Nguồn | Bằng chứng triển khai | Trạng thái hồ sơ |
| :--- | :--- | :--- |
| `local:SFX-01..07`, BGM-01, AUD-END | Bảng §1 ghi nguồn Owner tạo bằng ElevenLabs. `local:SFX-02` là ping điện thoại. | Có nguồn dự án. |
| `shared:SFX-02/25/28/47` | [Kho dự án](../../../../../Resources/Audio/SFX/README.md), định danh theo tên tệp. `shared:SFX-02` là chime; `shared:SFX-28` vào Notebook theo recipe. | Có nguồn kho dự án. |
| VA-119..128 | Tệp opening và tên export gốc đối chiếu [sổ VP-026](en/produce/VP-026_opening-directors-cut/asset-register.md). Hai take xịt cuối là VA-127/128. `opening-perfume-spritz.mp3` có trong manifest mở đầu cũ; không dùng sự có mặt trong manifest cũ làm bằng chứng cho bản hiện tại. | Có nguồn cho VA-119..128. |
| VA-317..321 | So cửa sổ 0,8 s đã lọc trên các loop với nhóm nguồn Pilot và kho SFX, lấy đỉnh tương quan chuẩn hóa theo độ trễ. Các khớp: VA-317 → local:SFX-04 take2 (0,99967), VA-318 → local:SFX-05 take2 (0,99990), VA-319 → local:SFX-06 take2 (0,99950), VA-320 → local:SFX-06 take1 (0,99899), VA-321 → VA-119 (0,99890). | Đã truy ngược nguồn các đoạn kiểm và cập nhật sổ. |
| VA-760–762 / VA-766 | Foley S04, export ElevenLabs. VA-766 là transient cắt từ VA-762. [Timeline S04](en/timeline.candidate-v224.json). | Có nguồn dự án. |
| VA-763 (MUS-03 Kitchen To Sofa) | `timeline.candidate-v224.json` có cue nhạc. Hai cửa sổ 1 s ở giây 4 và 10 của tệp nguồn khớp với v2.37 tại 60,8687 và 66,8688 s (0,77535 và 0,62307), cùng độ trễ. Tệp MP3 chỉ ghi encoder Lavf. | **Mở.** Cần xác nhận dịch vụ tạo, export gốc hoặc quyền dùng. |
| ENV06-B (phố → gallery) | [Clip nguồn](../owner-review/pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4) có phố/nhạc ghép sẵn theo ENV-TR-06. Cửa sổ 1 s từ 2,4 và 3,2 s của clip khớp tại 134,5995 và 135,3995 s trong v2.37 (0,99440 và 0,99385). | **Mở một phần.** BGM-01 khớp ở 2,4 / 3,2 / 3,7 / 4,2 s của clip (0,9747 / 0,9629 / 0,9603 / 0,8748), cùng độ trễ 1,984 s; VA-321 khớp ở đầu arrival 4,984 / 5,4 s (0,9991 / 0,9800), cùng độ trễ 4,484 s. Đã xác nhận hai stem này. Còn chờ manifest hoặc đối chiếu phần mix còn lại. |
| VA-879..881 | [Ba take Cap B](../owner-review/cap-voice-v237/README.md), Mark Eleven v4. | Có nguồn dự án. |

Phép khớp là bằng chứng dùng lại tín hiệu ở cửa sổ đã kiểm, không tự cấp quyền cho tệp. Điều kiện VA-04 cho v2.37 còn mở ở VA-763 và stem ENV06-B. Không trộn hai định danh `local:SFX-02` và `shared:SFX-02` khi báo lỗi.

## 2. Bản đồ Khoảng lặng & Nhạc nền Thực tế (*Silence & Bed Map* — `timeline.json` v2 `218.80 s`)
1. **`0.0 - 3.6 s` (`V00`, Opening):** Chỉ dùng `OPEN_JINGLE` (`AUD-END`, `fade_out 0.8s`), không chèn tiếng bước chân `SFX-01`.
2. **`3.6 - 9.1 s` (`V01–V02`, `B01`):** `M1` (`BGM-01`, `fade_in 0.4s`) đi cùng `FX1` (`SFX-01` tại `3.6s`), ngắt `M1` tại `6.348s`. Clip ping `FX2` bắt đầu `6.448s`; `M2` và `T01b` cùng bắt đầu `6.948s`.
3. **`38.0 - 53.5 s` (`V09`, `B05`):** Giữ nhịp ngắt câu *deadpan* trước lời đề nghị `"Let's just play it by ear."` của Cap trên nền `AMB2` trong khe giữa `M2` (hết `42.614s`) và `M3` (vào `43.614s`).
4. **`135.3 - 177.4 s` (`V_RC1_H..V_RC5_H`, Part 5):** `5` khoảng im lặng gợi nhớ (`3.5 s` mỗi cụm, tổng `5` lượt) giữa câu hỏi `T18..T22` và đáp án `R01..R05` trên nền `M3` cực nhỏ (`-58 dB`).
5. **`183.8 - 190.6 s` (`V19_H`, Part 6 `POV`):** hold plate 6.8 s, khoảng *Free Response* 7.0 s tính từ hết voice câu hỏi trên nền văn phòng yên tĩnh `SFX-25` (`AMB4`) trước đáp án mẫu của Cap (`T17`, `190.6–195.9s`).
6. **`195.9 - 218.8 s` (`V_SUM..V21_END`, Part 7–8):** `M3` nối liền qua `TPL-06`, chuyển mượt sang `END` (`AUD-END`, `fade_in 0.5s`, `fade_out 2.0s`) từ `V20` (`201.9s`) tới hết `V21_END`.

> `vidkit video-sound` xác nhận **`50/50` cảnh (`SC-V00..SC-V21_END`) có `0` khoảng lặng ngoài ý muốn (`silence: none`)**.

## 3. Sound Design Pass — Director’s Cut và phần truyện

Điểm cắt lấy từ [Director’s Beat Sheet](06_VISUAL_STORYBOARD.md) §5. Bảng dưới là cue đề xuất. Các khoảng v2 trong §2 chỉ để đối chiếu. Dùng file ở §1 và giữ nguyên take/giọng của Cap và Gemma. Vùng phát âm CK-01..05 phải đo trên voice trước khi đặt FX hoặc khóa cue mix.

| Cảnh | Không gian & vật thể | Nhạc / im lặng | Điểm đặt âm và cách kiểm |
|---|---|---|---|
| S01a | `SFX-01` bước chân đầu cảnh, lấy phần gọn của take. Có thể dùng nền phòng từ `SFX-25` nếu nghe hợp nội thất. | `BGM-01` vào nhẹ, rồi kết nhạc trên đà “Ready to go—”. | Tránh tiếng chân trùng âm đầu câu; chừa chỗ cho ping. |
| S01b | `SFX-02` ping điện thoại. Đặt transient chính vào frame bắt đầu reveal, hạ đuôi vừa đủ. | Nhạc ra trước transient. Thử một nhịp chỉ nghe nền phòng. | Nghe riêng `SFX-02` để chọn xung chính. Nghe chung với `T01b` để chữ “Huh?” vẫn rõ. |
| S02 | `SFX-03` gõ phím dẫn sang bàn Cap, nhịp cuối đặt trước lúc nhận ra lỗi. Không cần lấy tiếng ping điện thoại làm tiếng máy tính. | Không đưa BGM trở lại. Cho nhịp gõ dừng tạo khoảng trống. | Khóa điểm cắt theo xung gõ cuối, nghe rõ toàn bộ “something came up at work”. |
| S03 | Nền phòng rất mỏng hoặc để trống; trọng tâm là cách Cap đổi giọng và Gemma trả lời. | Không nhạc từ lời xin lỗi đến sau “works”. | Giữ khoảng lặng sau câu hỏi Cap và giữ nhịp tự nhiên sau “Oh” trong `T03`. Dò điểm cắt theo waveform, xác nhận bằng tai. |

Cue sau opening đã cập nhật ở §3.2.

**Tiêu chí nghe bản thử:** tiếng bước chân, ping và ngừng gõ có quan hệ rõ với hình. Nghe được cả lời xin lỗi, đề nghị dời hẹn và câu trả lời trên loa điện thoại. Khoảng nghỉ giữa hai người có cảm giác họ đang nghe nhau. Cue không đạt thử lại bằng trim, fade, sắp lại điểm cắt hoặc bỏ cue. Kho âm hiện tại đủ để thử phương án, chưa có cue mới cần tạo.

**Cue v2 đã xác minh từ timeline:** `FX1` 3.600–6.680 s, `FX2` 6.448–8.208 s, `FX3` 9.086–12.286 s, `M1` 3.600–6.348 s, `M2` 6.948–42.614 s. Đây là cửa sổ clip, chưa đo vị trí âm nghe được trong take. Kết quả `video-sound` v2 là kiểm kỹ thuật; nhịp và cân bằng nghe cần xác nhận trên video mới.


### 3.1. Mốc tham chiếu trên file thoại opening

Đo bằng `ffmpeg silencedetect` ở ngưỡng −38 dB, tối thiểu 0.15 s. Các mốc tính từ đầu mỗi file MP3 gốc. Chúng xác định vùng âm nhỏ để thử đặt cut, chưa đánh dấu chính xác từ nào đang được nói.

| Take | Vùng âm dưới ngưỡng | Dùng khi ráp |
|---|---|---|
| `T01b` (1.638 s) | 0.000–0.205 s đầu file | Tính phần đệm có sẵn khi canh đuôi ping trước “Huh?”. |
| `T02` (6.776 s) | 3.720–4.119 s và 5.416–5.831 s | Nghe để xác nhận khoảng sau “at work” trước khi cắt từ laptop sang Cap với điện thoại. |
| `T03` (3.603 s) | 0.000–0.230 s đầu file; 0.927–1.235 s và 1.860–2.239 s trong take | Giữ khoảng ngập ngừng trong take khi thử hold trên mặt Gemma. Canh khoảng trước “Oh” từ lúc tiếng Cap dứt tới âm thoại thật của Gemma. |


### 3.2. Cue theo cut — S04–S09

Các cue ở mục này mô tả timeline đã dùng take cũ. Định hướng dựng hiện hành nằm trong [storyboard §5.5](06_VISUAL_STORYBOARD.md#55-musical-score--sound-design--the-corner-stories). Đối chiếu [storyboard §5.2](06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09). Mốc dưới đây bám lời và hành động, chốt transient và trim trên animatic. Độ dài nguồn `T04–T15` đã đo bằng ffprobe, gồm cả khoảng đầu và đuôi file (khoảng 2,06–5,03 s/take). Khoảng giữ hình tính theo âm nghe được nên cần trừ khoảng nghỉ đã có trong take.

- **S04 Beats 01–06 · Từ hụt hẫng đến mãn nguyện.** Sau đuôi “works”, đưa mưa `SFX-04` vào và nối qua match cut khi thấy bộ đồ ngủ. Giữ mưa rất nhẹ dưới `T04` (2,603 s). Dùng tiếng cười trong take nếu có; tránh BGM báo trước nét cười. Để mưa lắng khi sang sáng.
- **S05a–d · Hai người gặp lại.** `SFX-05` dẫn từ mặt tiền vào bàn. Tiếng tách nhẹ ở khoảng trống trước lời xin lỗi nếu take nền phù hợp. `T05` (4,238 s) rồi `T06` (5,030 s); giữ nền ổn định qua cả hai. Khoảng im sau “pretty chill” dành cho Cap nhẹ nhõm. Tiếng giấy dẫn sang `S06a`.
- **S06a–d · Lịch trình và deadpan.** Thử một tiếng giấy chạm bàn lúc mở lịch. `T07` (3,778 s) dứt “bookshop—”, để khoảng 1,0 s trước âm đầu của `T08` (4,644 s) với room tone quán. Chốt theo mắt Cap ngước lên, giữ thoại nổi ở cụm mục tiêu. `T09` (3,810 s) kết cảnh trên “first”; thử để bước chân phố nối sang gallery sau câu.
- **S07a–c · Đến, dừng, nhận ra.** Tiếng bước ngoài phố dừng khi Gemma thấy biển. Cho đọc biển trước `T10` (4,210 s). Giữ khoảng im ở “My whole list…” và sau câu; nền chợ lọt vào khi mắt Cap chuyển hướng trước hoặc ngay đầu `T11`.
- **S08a–c · Reveal chợ và poster.** Mở chi tiết `SFX-06` trên reverse qua đường ở `T11` (3,756 s). Foley chạm đồ thủ công theo tay Cap; đặt trong khoảng trống trước `T12` (4,958 s). Hạ nền ở “ended up”. Dùng đuôi ambience chuyển ra phố.
- **S09a–d · Tự cất lịch và đi tiếp.** `T13` (2,404 s) dẫn vào insert. Foley vải/túi khớp điện thoại qua miệng túi, để xong động tác rồi đến `T14` (2,404 s) và `T15` (2,062 s). Giữ đuôi câu và tiếng cười nếu có, rồi giảm nền khi sang Notebook.
- **Foley cần hoàn thiện.** Xác nhận tiếng giấy, bước ngoài phố, chạm đồ thủ công và túi theo các pose thực tế. Thử tiếng dây túi trong opening cho `S09b` nếu nghe giống chất liệu. Khi stock không khớp, lập cue riêng cho Owner tạo hoặc thu Foley; chưa coi tên cue là file đã có.

### 3.3. Cầu âm giữa các phần của animatic v2.7

Các mốc trong [timeline animatic](en/timeline.animatic.json) tính từ đầu S04, cộng 45,50 s để đối chiếu MP4 ghép. [Cue hình tương ứng](06_VISUAL_STORYBOARD.md#54-cue-chuyển-phần-toàn-tập--chapter-choreography)

- **Story → Notebook.** Room tone phố lùi sau wide kết; Foley vải dùng tạm cho nhịp mở sổ. Motif acoustic vào sau Foley và trước câu đầu dưới trang giấy.
- **Notebook → Listen Again.** Tắt motif sau thẻ năm. Chime ngắn từ take riêng, đuôi chime dứt trước cụm đầu. Cả lượt sạch đi hết trước lượt có transcript. Voice giữ nguyên bản gốc và không tô thêm bằng thoại dẫn.
- **Listen Again → Comic Recall → Your Turn.** Click ngắn sau lượt transcript cuối. Giữ khoảng tự nhớ khác nhau trước từng đáp án, dùng im lặng để ra nhịp. Sau đáp án cuối sang POV và room tone. Câu đáp mẫu bắt đầu sau câu hỏi 7 s theo timeline.
- **Your Turn → Summary → Closure → End Screen.** Motif ấm dẫn vào trang tổng kết và fade trước lời chào. Jingle trở lại ở Closure rồi giữ đuôi cho end screen. Các mức và việc đọc trên loa điện thoại cần kiểm ở Human Gate.

## Opening · Audio triển khai cho bản Cinematic Motion Comic

Giữ ba take Gemma đầu và bốn take thoại qua điện thoại từ bản đã duyệt. Các mốc lấy theo timeline opening.

| Beat | Cue và thời điểm |
| --- | --- |
| Phố và cửa phòng tắm | Ambience và BGM từ 0.00 s. Cửa cùng bước chân vào 3.00 s. |
| Thử đồ | Móc áo 4.52 s, tiếng vải 6.19 s, SWISH vào theo tay quăng. Câu Gemma tìm được đồ vào 7.99 s. |
| Phụ kiện | Kính 10.61 s, chạm sao 11.79 s, son 13.30 s, kéo dây 14.49 s. |
| Nước hoa | Hai tiếng xịt có điểm lên tiếng khoảng 16.34 và 17.17 s. Ngắt BGM 17.97–19.27 s. Take cười Jessica bắt đầu 19.39 s. |
| Hero, đồng hồ, ping | Accent 23.09 s, bước chân 26.47 s và ping 29.318 s. Nhạc rút ở ping. Khoảng trước “Huh?” là 0.50 s. |
| Cap và split | Bàn phím vào 31.756 s trước cut. Room tone bắt đầu 31.956 s và rút trước split. Nhấn laptop dứt trước thoại Cap ở 32.806 s. |
| Gemma đáp | Giữ khoảng nghỉ điện thoại và phần đuôi câu. File thoại của hai nhân vật dùng nguyên take đã giao. |

[Chỉ đạo và lớp hình theo shot](../owner-review/opening-directors-cut/motion-direction.md)

## Pacing pass trên bản ráp Pilot 01

Các khoảng nền, thoại và Foley ở bản ráp mới lấy từ [timeline pacing](en/timeline.pacing.json). Kiểm khoảng im đầu và cuối take trước khi đặt mốc nghe. Dàn khoảng nghỉ theo ba vị trí cần bảo vệ: room tone và phản ứng trong truyện, nhịp nghe không có thông tin mới trong chương học, và lúc ổn định sau chuyển chương. Notebook chỉ đọc cụm trên take sẵn, nghĩa và ví dụ có khoảng tĩnh để đọc. Summary giữ nhạc nhẹ, CTA chờ tới End Screen. [Mốc thử theo chương](06_VISUAL_STORYBOARD.md#56-nhịp-và-khoảng-thở-toàn-tập)

## Final Pacing · micro pacing và chuyển chương

- **Thoại thật quyết định điểm cắt.** Mỗi lượt S04–S09 có một cue `FP`. Dùng khoảng nghỉ trước câu deadpan, nhịp bắt ý giữa hai câu Cap, phản ứng đọc biển và nhịp chờ trước câu hỏi về kem. Giữ tiếng môi trường thấp dưới lời. Dữ liệu nghe–nhìn sẽ quyết định chỉnh tiếp.
- **Chuyển Story → Notebook.** Giữ wide sau câu cuối của Cap. Tiếng trang báo đổi hoạt động. Trang đầu có khoảng nhận diện riêng trước khi cụm đầu xuất hiện với voice.
- **Lời học.** Câu Recall mới có ngắt nhóm ý và gắn đúng bối cảnh. Kiểm từ âm cuối câu hỏi tới reveal. Với POV, tách cửa sổ tự nói khỏi lúc nhân vật hỏi và lúc lời mẫu vào. Giữ đoạn đọc lại sau câu mẫu.
- **Bằng chứng.** [Timeline Final Pacing](en/timeline.final-pacing.json) · [Take và nguồn](en/05b_VOICE_PRODUCTION.md#4-final-pacing--take-mới-s04s09-và-phần-học) · [QC theo timecode trong storyboard](06_VISUAL_STORYBOARD.md#83-bản-ráp-và-bằng-chứng).
- **S04 → S05 · Đêm sang sáng.** Giữ hình sofa sau FP01, mưa rút và chừa khoảng lặng. Cắt sang mặt tiền với phố buổi sáng, chừa lời chào `FP-LEO01`, rồi dùng chuông cửa để đổi sang room tone quán. Thoại cà phê FP02–03 bắt đầu trong quán. Từ đó nối thẳng FP08, FP09, FP12 rồi FP14 để sang đoạn checklist. Lời Leo chờ take riêng.

## v2.14 · Audio candidate

- **Score thử.** `BGM-01_urban-acoustic-warm_30s.mp3` dùng temp phrase ở sofa, sáng thứ Bảy, checklist, mở chợ, poster và wide kết. Tắt score trước câu deadpan và trong các lượt Listen Again. `AUD-END_amn15-outro-jingle_30s.mp3` vào khi end layout ổn định. Chưa đánh dấu tempo/key hoặc phrase/bar là đã audition; chưa có biến thể riêng của Gemma, Cap và Notebook.
- **Tiếng môi trường và điểm chạm.** Giữ mưa ở sofa, đổi sang phố và chuông, rồi mới đổi sang nền quán. Dùng lớp chợ xa để dẫn góc nhìn Cap, rộng hơn khi sang chợ. Giữ quiet tại động tác cất máy khi chờ Foley vải đúng contact. [Cue manifest và timecode](../owner-review/pacing-pass/dynamic-editing-v2.14/cue-manifest.json).
- **File nghe riêng từ S04.** [Dialogue](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-dialogue.m4a) · [Score](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-score.m4a) · [Ambience và effects](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-ambience-effects.m4a) · [Full mix S04 đến End Screen](../owner-review/pacing-pass/dynamic-editing-v2.14/pilot01-v214-story-and-learning-mix.m4a). Các stem dùng cue và gain từ bản ráp trước khi chuẩn hóa mức nghe của MP4 ghép Opening D.

## v2.15 · Clip thử chuyển đêm sang sáng

- **ENV-TR-04 · Âm thực tế trong clip B.** Giữ lời Gemma và phần hội thoại bên trong quán từ bản A. Trong cầu 4,00 s, mưa fade từ 1,41–1,73 s và âm phố sáng bắt đầu lên ở 1,80 s cùng cut hình. Bản thử dùng `SFX-04_rain-window_take2.mp3` và `VA-321_s05-street-bed-bed.mp3`. Phần mặt tiền tiếp tục dùng mix từ bản mốc. [Clip B](../owner-review/pacing-pass/environment-v2.15/ENV04-B-v215-timing-review.mp4)
- **ENV-TR-04 · Clip C.** Cầu 4,10 s. Mưa đi xuống từ 1,49–1,93 s khi trụ kính quét qua, rồi phố sáng vào từ 2,00 s. Dùng room/ambience làm tín hiệu đổi không gian. [Clip C](../owner-review/pacing-pass/environment-v2.15/ENV04-C-v215-window-occlusion.mp4)
- **ENV-TR-04 · Clip D.** Rời âm mưa ở khung kính đêm, hạ nền ở điểm sang mặt trời, đưa `opening-city-atmosphere.mp3` vào nhẹ rồi mở nền phố ở toàn khu phố bằng `VA-321_s05-street-bed-bed.mp3`. Giữ âm và thoại từ mốc khi đến mặt tiền và vào quán. [Clip D](../owner-review/pacing-pass/environment-v2.15/ENV04-D-v215-sunrise-neighborhood-cafe.mp4)
- **ENV-TR-05 · Clip B.** Trong cầu 2,90 s, nền phố rút trong giây đầu, chuông cửa bắt đầu ở 0,80 s và lớp room tone café bắt đầu lên từ 0,68 s. Âm ưu tiên ngưỡng cửa và không gian quán. Thoại trong quán lấy từ bản mốc. Slot lời chào Leo còn chờ take thật. [Clip B](../owner-review/pacing-pass/environment-v2.15/ENV05-B-v215-threshold-to-cap.mp4)
- **ENV-TR-05 · Clip C sau góp ý nhịp.** Chuông vào ở khoảng 3,60 s, lúc grid đã đứng yên. Room tone bắt đầu khi mở góc quán ở 4,70 s. Giữ khoảng 2,60 s để định vị không gian rồi mới đến two-shot và câu “Morning!” ở khoảng 7,45 s. [Clip C](../owner-review/pacing-pass/environment-v2.15/ENV05-C-v215-grid-morning-hold.mp4)
- **TR-10 S05b · Clip E.** Giữ nhịp C cho phần cửa. Đoạn ở bàn dùng take `FP02`, `FP03` và nền `amb2-bed` hạ mức. Cắt hình trong khoảng ngắt trước “Wait”. “Your usual” là giọng Cap ngoài khung, vẫn nghe gần vì anh ngồi đối diện. Giữ một nhịp trên mặt Gemma sau câu. Không đồng bộ thêm âm với tách đã đứng yên. [Clip E](../owner-review/pacing-pass/environment-v2.15/ENV05-E-v215-coffee-eyeline-and-reaction.mp4)
- **ENV-TR-06 · Clip B.** Sau “Deal.”, một lớp phố cùng nhạc acoustic thưa đi qua grid. Nền phố tiếp tục nhẹ ở đầu arrival, thoại “Here we are!” vào ở khoảng 6,90 s. Cú nhận ra gallery đóng giữ nhịp và voice của mốc. Chưa gắn Foley giày, chờ nguồn bước đúng mặt vỉa hè. [Clip B](../owner-review/pacing-pass/environment-v2.15/ENV06-B-v215-travel-grid-gallery.mp4)
- **ENV-TR-07/08 · Chợ.** B giữ thoại phía gallery và phối cảnh chợ xa từ mốc. Sau khi đồng ý, dùng `VA-320_market-reveal-bed.mp3` lùi khi `VA-319_amb3-bed.mp3` mở dần theo bước vào chợ. Khi ra phố, nền chợ hạ qua cột và lớp `VA-321_s05-street-bed-bed.mp3` tiếp quản. Thoại lịch và callback giữ take. [Đi vào chợ](../owner-review/pacing-pass/environment-v2.15/ENV07-B-v215-crossing-and-entry.mp4) · [Ra vỉa hè](../owner-review/pacing-pass/environment-v2.15/ENV08-C-v215-market-exit-sidewalk.mp4)
- **ENV-TR-09/10 · Giấy và bìa.** Dùng âm giấy tạm đã có của Pilot, lọc ngắn cho điểm chạm tape và bìa, nối nền nhạc thưa khi vào Notebook và room tone khi trở lại café. Giữ nguyên đoạn âm nền/thoại sau điểm ổn định của mốc. Chưa có take Foley giấy đúng chất liệu hoặc biến thể motif mới. [Vào Notebook](../owner-review/pacing-pass/environment-v2.15/ENV09-B-v215-story-polaroid-notebook.mp4) · [Về café](../owner-review/pacing-pass/environment-v2.15/ENV10-B-v215-close-book-return-cafe.mp4)
- **Cue tiếp theo.** S05 còn `FP-LEO01`. Khi có take, đặt chuông tại điểm qua ngưỡng trong ENV-TR-05 và mở room tone theo lúc vào quán. Giữ chợ nghe xa trong lời mời, chỉ mở lớp gần ở approach của ENV-TR-07B sau khi Gemma đồng ý, rồi chuyển dần về tiếng phố ở ENV-TR-08. [Chỉ đạo acoustic và score v2.15](06_VISUAL_STORYBOARD.md)

## v2.21 · S04 Micro-story & Guided Chapter Orientation (`ORI-01..06`)

### 1. Bảng SFX, BGM & Lighting cho `S04` (*A Different Kind of Friday Night*, `15–22s` thử)

| Beat `S04` | SFX & Ambience (`AMB` / `FOL` / `COM`) | BGM (`MUS-02/03`) | Phối hợp Lighting |
|---|---|---|---|
| **01 · Thất vọng** (`2–3s`) | Điện thoại hạ xuống bàn/tay, tiếng thở dài tự nhiên + `room tone` (`FP-S04-01`: *"Well... there goes my Friday night."*) | **Nhạc rút (`OFF`)** — không nhạc bi lụy | Ánh chiều dịu |
| **02 · Nảy ý tưởng** (`2–3s`) | Tiếng vải áo/chuyển bước (`FP-S04-02`: *"Actually..."*) | **Playful pluck** mở ý tưởng mới | Điểm sáng trên mặt |
| **03 · Làm mì / chuẩn bị** (`3–5s`) | Foley xé bao mì, rót nước nóng, chạm bát sứ, vải đồ ngủ, bấm remote *(không thoại)* | **Cozy jazz vào nhịp** — nhạc trở thành phần chủ đạo dẫn montage | Đèn bếp ấm |
| **04 · Reveal đồ ngủ** (`2–3s`) | Tiếng ngồi sofa, vải sột soạt *(giữ hình bắt miếng hài búi tóc)* | Musical accent nhỏ | *Practical lamp* |
| **05 · Ăn mì, xem phim** (`3–4s`) | Tiếng mì/đũa nhẹ, mưa ngoài cửa sổ (`SFX-04`), tiếng TV mỏng | **Lo-fi jazz thư giãn** *(có không gian nổi rõ trước thoại)* | *TV bounce*, hơi mì |
| **06 · Tận hưởng** (`3–4s`) | Mưa (`SFX-04`), `room tone` (`FP01`: *"You know what? This isn't so bad."*) | Kết phrase ấm trước khi camera trôi về kính mưa | Warm/cool contrast |
| **→ Sang sáng (`ENV-TR-04`)** | Mưa lùi (`SFX-04` fade), tiếng phố sáng (`VA-321`) | *Morning motif* (`MUS-04`) | *Night-to-dawn* |

### 2. Spoken Chapter Orientations (`ORI-01..06`) & Quy tắc bảo vệ khoảng học

- **Giọng & nguồn:** Dùng **chính giọng dẫn học `Jessica - Playful, Bright, Warm` hiện hành** (`Eleven v4`, không đổi cấu hình ElevenLabs); file pickup đặt tại `assets/audio/lines/v221/ORI-01..06` theo [05b §5](en/05b_VOICE_PRODUCTION.md#5-pickup-bổ-sung-cho-v221).
- **Vị trí ORI.** Giọng Learning Guide vào trên trang mở riêng, kết trước bài đầu. ORI-03 dùng cùng bố cục Listen Again rồi chuyển tab. Giữ đủ toàn bộ khoảng học.
- **Tách nền nhạc & khoảng im bảo hộ:**
  - `ORI-01` (`Story → Notebook`): Nền *NB sparse* lót nhẹ `-18 dB` dưới giọng hoặc rút êm trước khi vào `CK-01`.
  - `ORI-02` & `ORI-03` (`Listen Again` lượt 1 & 2): Sau *headphone tag*, **BGM = OFF `100%`** suốt cả `ORI-02`, audio lượt sạch, `ORI-03` và audio lượt transcript.
  - `ORI-04` (`Comic Recall`): Challenge tag kết trước `ORI-04`; **BGM = OFF** suốt lúc đặt câu hỏi và cửa sổ tự nhớ `4.6–6.0s` (không countdown tick).
  - `ORI-05` (`Your Turn`): Giữ *café room tone* siêu mỏng dưới `ORI-05`; kết thúc hẳn `ORI-05` **trước** câu hỏi `CK-n` của Gemma; **im lặng sạch + room tone tự nhiên cho trọn `7.0s`** tự đáp.
  - `ORI-06` (`Summary`): Kết thúc `ORI-06` trước khi tính **đủ `22s`** đọc lại trang *Your Takeaways*; chỉ giữ *NB warm resolution* siêu mỏng.


**Sync v2.22.** Beat 02 cho ánh mắt đi bếp rồi TV/sofa; “Actually…” rơi khi nối được hai ý. Beat 03 Foley xé gói → rót nước vào tô sứ → bấm remote, giữ cận tóc ngay trước reveal đồ ngủ. Giữ jazz và nguồn đèn/TV khi Gemma bật cười, thả vai, rồi dùng FP01 ở pose mãn nguyện. Chuỗi đêm–sáng dùng VP-030, tổng 4,25 s. Đo mix lại khi có take thật, cozy jazz và Foley, giữ Jessica hiện hành cho cả hai vai.


## v2.23 · Kho audio thực tế và pickup còn thiếu

Đối chiếu [Opening D project](en/produce/VP-026_opening-directors-cut/timeline.json), [VP-030](en/timeline.dawn-cut.json), thư mục audio của Pilot và kho SFX chung. VP-030 có 83 lượt thoại từ 67 file có sẵn. Phần nhạc có tám cue lấy cùng `BGM-01_urban-acoustic-warm_30s.mp3` và cue End lấy jingle riêng. Tám cue có source phát được; các bản nhạc đúng tính cách, nhịp và chức năng trong storyboard vẫn chờ audition. Các cue OFF và các khoảng tự đáp giữ nguyên chủ đích im. [Thiết kế MUS-01–16](06_VISUAL_STORYBOARD.md#55-musical-score--sound-design--the-corner-stories)

### Foley cần nguồn hoặc cần nghe thử

| Ưu tiên | Cue | Hiện trạng và việc cần làm |
|---|---|---|
| P1 | S04 xé gói mì → rót nước → bấm remote | Đủ ba nguồn Foley riêng (VA-760–762) và draft nhạc MUS-03 VA-763 để dựng thử. Chạm bát hoặc tiếng vải/sofa chỉ thêm khi bản dựng có điểm chạm rõ. |
| P1 | TPL-02 mở sổ; TPL-03 mở lượt nghe; TPL-04 mở Recall | `NOTE-PAGE` gắn tiếng áo, `LISTEN-CUE` gắn chuông cửa, `RECALL-CUE` gắn click kính. Audition giấy `SFX-28` có sẵn rồi quyết định cần Foley bìa/Polaroid riêng. Nghe thử tag nhận diện chương từ stem Notebook, tránh dùng lại những cue sai vật thể. |
| P2 | S05–S09 | VP-030 có nền phố, quán và chợ nhưng chưa có cue đồng bộ riêng cho tách đặt xuống, ngón tay cuộn checklist, bước dừng trước gallery, cốc gốm đặt lên gỗ và điện thoại trượt vào túi. Dùng [prompt Foley theo hành động](06_VISUAL_STORYBOARD.md#s05a--tách-trượt-tới-gemma). Audition trước `SFX-47` cho bước, `VA-126` cho vải và `SFX-28` cho giấy. |
| Có nguồn | Ambience và opening | Mưa kính, room tone, phố sáng, café, chợ và cửa quán có file; Opening D có ping, keyboard, hai lần xịt và Foley phụ kiện. Bảo vệ cao độ, nhịp, âm lượng và vị trí đã duyệt khi ráp. TV murmur chỉ thêm nếu có chỗ thở sau Foley và dưới tiếng mưa. |

**Ba prompt S04 để tạo trước.** Xuất từng file riêng, dry, mono nếu có tùy chọn. Cắt vào theo contact trong VA-758.

| File | Prompt ElevenLabs Sound Effects |
|---|---|
| `foley-s04-ramen-packet-tear.mp3` | Close dry Foley, two hands pull open the top seam of a thin instant ramen packet. Brief crinkly tension, one clean tear, a small plastic settle. No voices, music, or room bed. About 1.2 seconds. |
| `foley-s04-kettle-pour.mp3` | A small kettle pours one steady thin stream of hot water into an unglazed ceramic bowl with dry instant noodles, close microphone. Natural start, two seconds of water and a gentle taper. No kettle whistle, boiling soundtrack, voice, or music. |
| `foley-s04-remote-click.mp3` | A single soft dry thumb click on a rubber TV remote button, close mic. Tiny mechanical movement, short tail. No electronic beep, music, television programme, or room sound. |

### BGM cần audition

| Ưu tiên | Nguồn đề xuất | Prompt tạo bản nghe thử |
|---|---|---|
| Đã có draft | `VA-763_Kitchen_To_Sofa.mp3` · MUS-03 | Original instrumental, 78 BPM, warm felt keys, upright bass and brushed kit. A small clear pickup for cooking, soft accent for the sofa reveal, then spacious sparse bars and a resolved ending before dawn. Thin enough for dialogue; no vocals, recognizable melody, or recording of rain. |
| P1 | `bgm-main-saturday.mp3` · MUS-04/07/08/10 | Original tactile urban slice-of-life theme, around 100 BPM, muted acoustic guitar, warm piano and soft brushed percussion. One memorable four-note motif. Supply a sparse café entry, a wider craft-market arrival and a quiet warm reprise, ideally as stems or separate cues. No vocals or dominant solo. |
| P1 | `bgm-gemma-planning.mp3` · MUS-05/09 | Original light indie-jazz plucks, 110 BPM, nimble syncopation, modular percussion. Build in short phrases for the growing checklist, with a clean stop before Cap’s deadpan. Include a thin version for dialogue and ceramic Foley. No cartoon stingers or vocals. |
| P2 | `bgm-notebook-motif.mp3` · MUS-11/13/15 | Original spare acoustic motif, 72 BPM, soft felt piano and a muted pluck. Provide a short opening tag and a warm simple ending; leave wide gaps so learners can read. No vocals, drum loop, countdown ticking, or busy melody. |

Giữ jingle End đã có. Chỉ đặt nhạc sau khi nghe được phiên bản full và bản dưới thoại; lưu source và quyền sử dụng trước khi chuyển trạng thái cue sang đạt. [Danh mục thoại thực tế](en/05b_VOICE_PRODUCTION.md#6-kiểm-kho-thoại-v223)


### Nguồn montage S04 đã nhận

| Cue | File | Độ dài file | Ghi chú ghép thử |
|---|---|---:|---|
| Xé gói mì | [VA-760](../assets/audio/sfx/v223/VA-760_foley-s04-ramen-packet-tear.mp3) | 1,200 s | Phần hoạt động kết thúc gần 0,96 s ở ngưỡng đo −45 dB. Đặt ngay khi mép gói tách. |
| Rót nước | [VA-761](../assets/audio/sfx/v223/VA-761_foley-s04-kettle-pour.mp3) | 5,280 s | Cắt phần cần thiết theo khung nước, giữ attack và fade ngắn ở đuôi. |
| Remote | [VA-762](../assets/audio/sfx/v223/VA-762_foley-s04-remote-click.mp3) | 2,000 s | Vùng có tiếng khoảng 1,18–1,45 s; trim đầu trước khi đồng bộ ngón tay và TV. |
| MUS-03 · Kitchen To Sofa | [VA-763](../assets/audio/music/VA-763_Kitchen_To_Sofa.mp3) | 30,041 s | Stereo 44,1 kHz; peak file đo −0,9 dBFS. Chọn điểm vào/ra theo phrase và chừa headroom cho Foley/voice. |

Đã qua kiểm tra giải mã và xác minh bản sao khớp file Owner gửi. Đủ đầu vào cho bản dựng thử montage S04. Chưa bind vào VP-030, chưa kiểm đồng bộ ở tốc độ phát thật.


## v2.24 · Gemma’s Goodbye và điểm rơi âm thanh

Khi Summary đã đọc đủ 22 s, tiếp đuôi giấy sang room tone café. Giữ không gian âm quanh hai người trước khi vào cú bật của Gemma; dùng một pickup ấm với các cue OUT-01–05, rồi để motif đi xuyên sang End. [Storyboard outro](06_VISUAL_STORYBOARD.md#gemmas-goodbye--s10--tpl-07--tpl-08)

| Cue | Âm và ràng buộc |
|---|---|
| OUT-01 | Sprite đứng lấy đà và bật. Dùng VA-122 tiếng vải khi bật, VA-126 nhỏ khi tiếp đất. Không Foley ghế vì nhân vật đang đứng. Pitch nhạc tinh nghịch ngay lúc Gemma nhớ ra. |
| OUT-02 | Bìa bật nhẹ, có thể audition `SFX-28` giấy; tránh doorknock/glasses click cho tờ giấy. Một accent sáng trong cùng motif nếu hợp nhịp. |
| OUT-03 | Giữ room tone và một khoảng rất ngắn trước câu Cap; nhạc lùi đủ đọc “She made it herself.”. |
| OUT-04–05 | Chừa đuôi cho câu tự hào, main theme reprise khi vẫy tay, dùng đà phrase qua TPL-08 và kết tự nhiên. |
| Source cần thử | VP-033 dùng room tone café VA-318, vải VA-122/126, giấy SFX-28 và một chime rất nhẹ tại bìa. Giữ tiếng cười Jessica T25 cũ ở phần chào; sáu câu thoại OUT hiện ở dạng caption dựa trên kịch bản, chờ Voice Production. |

Ở S00, S04 và S08 để nhạc có câu hoàn chỉnh trên các đoạn không lời. S07 nghe bước dừng rồi nghe chợ từ xa. Ở S09, thử âm denim đúng lúc máy đi qua miệng túi, giữ tổng beat 3 s. Trước render full, kiểm cả bản mix 1× và stem nhạc/SFX, cùng cửa sổ học từ âm cuối lời thoại.

## v2.29 · Phản ứng Gemma cười vì TV

Dùng một tiếng cười không lời từ take Jessica T25 để khán giả nhận ra Gemma đang hưởng ứng TV. Cue chạy lúc miệng cô mở cười (01:04,43 ở lượt Comic, 08:07,53 ở Replay). Giữ nền cảnh qua nhịp vai thả lỏng rồi cho câu tự nhủ FP01 đã thu. [Bản trước/sau và phối tiếng](../owner-review/s04-v228/README.md#v229--tiếng-cười-của-gemma).

## v2.31 · Nhịp gương và dây túi

Tiếng chạm sao vào 00:27,2 cùng dấu mực. Tiếng dây túi vào 00:29,03, dẫn tới cổ tay và take “Five fifty-five! Ready to go—”. Các cue lặp cùng offset ở Replay. [Bản trước/sau](../owner-review/mirror-v231/README.md).

## v2.32 · Giọng và nhịp cho Notebook

Giữ ORI-01 và năm trích đoạn. Ví dụ mới dùng Jessica hoặc Mark theo vai, có khoảng nhìn tình huống trước khi câu đầu vào. Jessica chốt trong một nhịp riêng. [Cue, file và mốc tạm](../owner-review/notebook-v232/README.md). Chờ take thật để khóa BGM và mức duck, giữ đủ nhịp đọc.

**Cue chuyển Note.** Dùng một đoạn tiếng giấy SFX-28 khoảng 0,45 s để báo sang cụm mới ở Note 02–05. Canh từ mốc mở Note lấy theo timeline có thoại, để đuôi giấy dứt trước câu trích. Giữ hai ví dụ cùng Note liền mạch. [Bản nghe và số đo](../owner-review/notebook-v232/README.md#cue-báo-sang-cụm-mới).

## Mix thử v2.39

Hai lượt S04 dùng mix tái xuất VP-032 với BGM-01 tại MUS03, khôi phục tiếng cười Jessica tại 01:04,430 và 09:19,030. Hai lượt ENV06-B dùng BGM-01 và VA-321 thay âm thanh nhúng trong vùng đã khớp 2,7 s. ORI-06 Jessica vào Takeaways. [Nguồn, các cửa sổ thay và giới hạn kiểm](../owner-review/qg7-audio-revision/README.md#bản-duyệt-v239--2026-12-14).

## Nguồn bản v2.41

[Đối chiếu cue và nguồn mix theo SHA](../owner-review/qg7-audio-revision/v241-audio-and-craft-audit.md) ghi take, lớp nền, cửa sổ và những chỗ cần nghe. Công cụ xác nhận nhận diện waveform và thứ tự thay lớp. Kết quả không thay nghiệm thu âm thanh trên thiết bị.
