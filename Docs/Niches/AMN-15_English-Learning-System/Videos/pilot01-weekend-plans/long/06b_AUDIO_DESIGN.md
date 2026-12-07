# 06b — Thiết kế Âm thanh & Kho Foley SFX (`CC0`) — Long 16:9

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (khớp `05 v2.2` & `timeline.json` v2: `218.80 s` video / `218.92 s` audio, `-14.3 LUFS`, `-1.3 dBTP`, `48 kHz AAC-LC`)
- **Ngày lập:** 2026-12-03 (`v2.3` bổ sung Sound Design Pass; v2 đồng bộ `2026-12-06` theo bản dựng v2 `fca566125e24`)
- **Mục tiêu:** Đảm bảo Foley SFX đa lớp sạch bản quyền `100%` (`D-039`, `D-100`) và đóng điều kiện `VA-04` trước `HG-2`.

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

Đối chiếu [storyboard §5.2](06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09). Mốc dưới đây bám lời và hành động, chốt transient và trim trên animatic. Độ dài nguồn `T04–T15` đã đo bằng ffprobe, gồm cả khoảng đầu và đuôi file (khoảng 2,06–5,03 s/take). Khoảng giữ hình tính theo âm nghe được nên cần trừ khoảng nghỉ đã có trong take.

- **S04a–b · Mưa sang tối ở nhà.** Dẫn `SFX-04` từ sau “works” rồi cho thấy cửa sổ. Giữ nền mưa liên tục qua reveal sofa và hạ dưới `T04` (2,603 s). Dùng nét cười sẵn trong take nếu nghe rõ. Fade mưa khi chuyển sang sáng.
- **S05a–c · Mặt tiền và bàn café.** `SFX-05` nối từ establishing sang bàn. Nếu take ambience có tiếng tách gọn, đặt trước “Morning!” hoặc ở khoảng trống sau câu hỏi. `T05` (4,238 s) rồi `T06` (5,030 s), giữ nền ổn định qua cả hai. Không thêm âm chuyển cảnh cho inset hồi tưởng khi làm mờ thoại.
- **S06a–c · Lịch trình và deadpan.** Room tone `SFX-05` chạy xuyên cảnh. `T07` (3,778 s) dứt “bookshop—” thì rút nhạc nếu có, thử khoảng deadpan 1,0 s tính tới âm đầu của `T08` (4,644 s). Giữ Cap rõ qua cụm mục tiêu, nối `T09` (3,810 s) và để câu “art exhibit first!” kết cảnh.
- **S07a–b · Biển đóng cửa.** Thử đuôi `SFX-01` trên khung cửa nếu take hợp ngoài phố, dừng đúng lúc lộ biển. Fallback dùng nền từ phần ít đông của `SFX-06`. `T10` (4,210 s) vào sau nhịp đọc, giữ khoảng hụt hẫng trước khi `T11` bắt đầu trên hình gallery.
- **S08a–b · Reveal chợ và poster.** Mở chi tiết `SFX-06` theo câu hướng mắt trong `T11` (3,756 s). Hạ nền lúc Cap hỏi và khi `T12` (4,958 s) kể về poster. Cho nền lên nhẹ sau câu cuối để chuyển ra phố.
- **S09a–b · Callback.** Dùng đuôi nền phố từ `SFX-06` ở mức thấp qua `T13` (2,404 s), `T14` (2,404 s) và `T15` (2,062 s). Giữ đuôi câu và tiếng cười nếu take có rồi mới đổi nền khi sang Notebook.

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
