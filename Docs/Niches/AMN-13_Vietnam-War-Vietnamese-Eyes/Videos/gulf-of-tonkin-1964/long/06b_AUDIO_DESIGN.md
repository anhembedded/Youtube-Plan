# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

- **Video:** Sự kiện Vịnh Bắc Bộ 1964 — Hai ngày, một đêm, hai cách nhớ (`gulf-of-tonkin-1964`)
- **Định dạng:** long (Bản dài 16:9, thời lượng 12–14 phút)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Trục nội dung ([D-142](../../../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):** **Trục 1 — Military History & Operations**
- **Ngày lập:** 2026-11-19
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 PASS (QG-6)

---

## 1. Định hướng Không gian Âm thanh (Soundscape Philosophy)

- **Bản sắc âm thanh (Sonic Identity — [`03_STYLE_GUIDE.md` §3](../../../rules/03_STYLE_GUIDE.md)):**
  - Không gian âm thanh điện ảnh tài liệu 4 lớp hoàn chỉnh: sâu lắng, chân thực, giữ trọn tính khách quan và nhịp thở tự nhiên.
  - Tuyệt đối không dùng kèn đồng, trống trận dồn dập hay giai điệu bi tráng ca ngợi một phía. Nhạc nền chủ yếu là dàn dây trầm (low cello drone), piano tối giản và tiếng máy móc cơ khí thời chiến.
- **Kỷ luật trung thực của âm thanh thiết kế ([`02_EVIDENCE_RULES.md` §4.1](../../../rules/02_EVIDENCE_RULES.md)):**
  - *Chiều 2/8 và trưa 5/8:* Chỉ sử dụng đúng 3 nhóm âm thanh hỏa lực có ghi chép trong hồ sơ (ba phát cảnh cáo của Maddox, tiếng xả khí nén phóng lôi của tàu 333, một tiếng rốc-két phát nổ gần mạn tàu ở Sông Gianh). **Tuyệt đối không có tiếng nổ trúng đích giả tạo**.
  - *Đêm 4/8:* **Tuyệt đối không chèn tiếng súng nổ trúng đích hay tiếng thủy thủ hô xung phong**. Chỉ có tiếng sóng biển đêm, gió rít boong tàu, sấm giông xa, tiếng quét radar, tiếng dội sonar và khoảng lặng. Âm thanh phản ánh đúng bản chất lịch sử: một đêm bắn vào bóng tối.
- **Quy chuẩn Khoảng lặng (Strategic Silence vs Dead Air):**
  - Tránh triệt để hiện tượng "Dead Air" (mất âm thanh hoàn toàn 0 dBFS) khiến người xem tưởng lỗi đường truyền.
  - Tại 4 điểm Khoảng lặng chủ đích (`Negative Space 1`..`4`): **Tắt hoàn toàn giọng đọc (VO) và nhạc nền (BGM), nhưng vẫn duy trì lớp Âm thanh Môi trường (Ambience / Room Tone `SFX-25`)** ở mức khẽ (`−36 dB` đến `−38 dB`) trong 1.0 đến 1.5 giây.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover - VO)
- **Mức âm lượng:** Cố định ở `−14 LUFS` (True Peak $\le$ `−1.0 dBFS`).
- **Sidechain Ducking:** Tự động hạ âm lượng BGM xuống thêm `−4 dB` đến `−6 dB` khi có giọng đọc để đảm bảo 100% rõ lời.

### Lớp 2: Nhạc nền (BGM Track Plan) — 4 Cue Nhạc Tự Tạo ([D-100](../../../../../Decisions/D-100_amn13-sound-self-made.md))
| Mã Cue | Tên bản nhạc & Tính chất | Dùng ở phân đoạn (Sequence) | Mức dB không VO | Mức dB khi có VO | Prompt công cụ tạo nhạc | Chuyển bài (Transition) |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| **`BGM-08`** | **Mở đầu, Trầm, Đơn độc**<br>Sparse soft piano, low warm string pad, chậm, u buồn nhưng không sướt mướt | Seq 1 (SC-1) & Seq 5 đoạn Sông Gianh | `−20 dB` | `−26 dB` | `A quiet, lonely and restrained cinematic documentary score. Very sparse soft piano notes over a low warm string pad, slow tempo, lots of space between notes, melancholic but not sentimental, no drums, no brass, no choir, no vocals, loopable` | Crossfade 2.0s sang `BGM-09` |
| **`BGM-09`** | **Căng thẳng Dâng dần**<br>Low sustained strings, deep drone dâng chậm lên một đỉnh duy nhất rồi hạ | Seq 2 (SC-2: Giao tranh 2/8) | `−18 dB` | `−24 dB` | `A dark, tense minimalist cinematic score. Low sustained strings and a deep drone that slowly builds over a minute to one restrained peak, then falls away, occasional single low piano note, no drums, no heroic feeling, loopable` | Ngắt đột ngột (Cut to silence) ở Khoảng lặng 2 & 3 |
| **`BGM-10`** | **Phòng làm việc Đêm, Nhịp thưa**<br>Barely audible low pulse, soft pad, nhịp thưa, trung lập | Seq 3 (SC-3) & Seq 4 (SC-4) | `−22 dB` | `−28 dB` | `A very quiet ambient underscore for a government office at night. Barely audible low pulse and soft sustained pad, no melody, no drums, no vocals, slow and neutral, loopable` | Hòa lẫn vào tiếng máy điện báo teletype |
| **`BGM-11`** | **Hồi tưởng, Kết mở**<br>Soft solo piano và cello ấm, chậm rãi, kết mở, không kèn trống | Seq 6 (SC-6: Chiêm nghiệm) | `−20 dB` | `−26 dB` | `A reflective, unresolved documentary ending score. Soft solo piano and warm cello, slow, gentle, open-ended, no final resolution, no drums, no brass, no vocals, subtle and neutral, not patriotic` | Fade out chậm 4.0s về 0 dBFS |

---

### Lớp 3: Âm thanh Môi trường & Không gian (Ambience / Room Tone)
| Mã SFX | Loại không gian âm thanh | Tệp nguồn & Cảnh áp dụng | Mức âm lượng | Ghi chú & Tác dụng tâm lý |
| :---: | :--- | :--- | :---: | :--- |
| **`SFX-09`** | Sóng biển đêm gầm gù (`night_sea`) | `SFX-09_night-sea.mp3` (Seq 1, Seq 2, Seq 6) | `−27 dB` | Giữ không gian đại dương cô đơn, lạnh lẽo bao quanh thân tàu |
| **`SFX-10`** | Cửa sông nhiệt đới êm đềm (`river_harbor`) | `SFX-10_river-harbor.mp3` (Seq 1 & 5 Sông Gianh) | `−28 dB` | Tiếng nước vỗ bờ sông thanh bình đối lập với bão lửa |
| **`SFX-11`** | Vo ve điện tử trung tâm CIC (`radar_hum`) | `SFX-11_radar-hum.mp3` (Seq 3 đêm 4/8) | `−30 dB` | Không khí ngột ngạt, bí bách trong phòng điều khiển radar |
| **`SFX-15`** | Giông bão biển đêm (`night_storm`) | `SFX-15_night-storm.mp3` (Seq 3 ngoài khơi xa) | `−30 dB` | Tiếng sấm rền xa xa và gió lốc mù mịt |
| **`SFX-18`** | Tiếng phòng họp Lầu Năm Góc (`room_murmur`) | `SFX-18_room-murmur.mp3` (Seq 4 & 5 họp báo) | `−30 dB` | Tiếng xì xào của đám đông phóng viên và ghế gỗ sột soạt |
| **`SFX-24`** | Gió rít boong tàu đêm (`wind_deck`) | `SFX-24_wind-deck.mp3` (Seq 3 & 6) | `−32 dB` | Tiếng gió lạnh lướt qua thành thép tàu khu trục |
| **`SFX-25`** | Room Tone tĩnh lặng (`room_tone_quiet`) | `SFX-25_room-tone-quiet.mp3` (Tại 4 khoảng lặng) | `−38 dB` | Giữ không gian sống động khẽ, chống tuyệt đối Dead Air |

---

### Lớp 4: Danh mục 25 Hiệu ứng Âm thanh Tự tạo (SFX Cues — [D-100](../../../../../Decisions/D-100_amn13-sound-self-made.md))

| Mã SFX | Khóa định danh | Giây | Cảnh khớp | Mức dB | Prompt ElevenLabs Sound Effects | Shot khớp trong Storyboard |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| **`SFX-09`** | `night_sea` | 20s vòng | SC-1, SC-2, SC-6 | `−27 dB` | `Heavy dark ocean swell at night with small fast boats, low steady engine rumble and wind, water slapping a hull, tense but restrained, loopable, no voices, no music, no explosions` | S01, S02, S42 |
| **`SFX-10`** | `river_harbor` | 20s vòng | SC-1, SC-5 | `−28 dB` | `Calm tropical river estuary harbor in the morning, soft water against small boats, a few distant birds and faint ropes creaking, loopable, no voices, no music` | S06, S36 |
| **`SFX-11`** | `radar_hum` | 12s vòng | SC-3 | `−30 dB` | `Quiet naval ship combat information center ambience, low steady electrical hum with a slow soft radar sweep ping about every three seconds, no voices, no alarms, loopable` | S07, S22, S23 |
| **`SFX-12`** | `hit_low` | 2s | SC-2, SC-5 | `−22 dB` | `Single deep low sub-bass impact with short natural decay, cinematic documentary punctuation, not an explosion, no debris, no distortion` | S12, S13, S31 |
| **`SFX-13`** | `gun_far` | 1.5s | SC-2 (3 phát) | `−26 dB` | `A single distant naval deck gun report heard from across open water, dull thud with brief echo, no explosion, no whistling shell, no voices` | S10 (3 phát cảnh cáo) |
| **`SFX-14`** | `plane_pass` | 6s | SC-2, SC-5 | `−28 dB` | `Distant propeller and jet aircraft passing high overhead over the sea, gradual approach and fade, no explosions, no voices` | S12, S34 |
| **`SFX-15`** | `night_storm` | 20s vòng | SC-3 | `−30 dB` | `Dark open sea at night with a rolling swell, steady wind and distant low thunder rumble far away, no lightning crack, no explosions, no voices, loopable` | S20, S21 |
| **`SFX-16`** | `sonar_ping` | 2s | SC-3 | `−30 dB` | `Single soft underwater sonar ping with gentle decay, distant, naval ship ambience, no voices` | S22, S23 |
| **`SFX-17`** | `radio_static` | 15s vòng | SC-4 | `−30 dB` | `Faint shortwave radio static with occasional soft electronic crackle and very quiet intermittent tone bleeps, no voices, no music, loopable` | S29, S30 |
| **`SFX-18`** | `room_murmur` | 15s vòng | SC-4, SC-5 | `−30 dB` | `Large press briefing room tone with very soft distant murmur of a crowd, quiet chairs and paper shuffling, no intelligible words, loopable` | S28, S33 |
| **`SFX-19`** | `blast_far` | 3s | SC-5 (1 lần) | `−24 dB` | `A single close but dull rocket detonation heard from a harbor, sharp initial thump then short ringing and muffled decay, no screaming, no voices` | S36 (rốc-két gần mạn) |
| **`SFX-20`** | `bow_spray` | 3s | SC-1 | `−24 dB` | `Heavy seawater spray slamming over the deck of a small fast boat in rough sea, one wave splash with foam and decay, no voices, no engine` | S01, S02 |
| **`SFX-21`** | `hull_creak` | 4s | SC-1, SC-2 | `−30 dB` | `Slow metal and wood hull creaking of a small warship in swell, quiet, no voices, no music` | S02, S15 |
| **`SFX-22`** | `boat_fast_pass` | 5s | SC-1, SC-2 | `−26 dB` | `A small fast torpedo boat engine passing at speed on open water, roaring then fading, spray and engine only, no voices, no explosion` | S09, S11, S16 |
| **`SFX-23`** | `torpedo_launch` | 2s | SC-2 (3 lần) | `−24 dB` | `Compressed air release and a heavy object slipping into water, short sharp launch then splash, no explosion, no voices` | S11, S13, S16 |
| **`SFX-24`** | `wind_deck` | 15s vòng | SC-3, SC-6 | `−32 dB` | `Steady cold sea wind across an open ship deck at night, low and continuous, no voices, no music, loopable` | S20, S24, S40 |
| **`SFX-25`** | `room_tone_quiet` | 15s vòng | Khoảng lặng 1..4 | `−38 dB` | `Very quiet neutral room tone, almost silence with faint air movement, no voices, no hum, loopable` | S08, S12, S18, S39 |
| **`SFX-26`** | `carrier_engines` | 8s | SC-4 cuối | `−30 dB` | `Distant aircraft engines starting up one after another on an aircraft carrier deck, far away across water, no voices, no explosions` | S33, S34 |
| **`SFX-27`** | `teleprinter` | 4s | SC-3, SC-4 | `−26 dB` | `Old teleprinter machine clattering for a few seconds then a quiet carriage return, office room tone, no voices` | S27, S30 |
| **`SFX-28`** | `paper_rustle` | 2s | SC-2, SC-4 | `−26 dB` | `Soft rustle of official documents on a desk, a few papers shuffled and set down, quiet office, no voices` | S27, S29, S38 |
| **`SFX-29`** | `pen_scratch` | 3s | SC-5 (ký luật) | `−28 dB` | `A fountain pen signing a document, scratch of pen nib on paper, quiet room, no voices` | S38 |
| **`SFX-30`** | `key_tap` | 0.5s | Mọi thẻ chữ | `−24 dB` | `Single typewriter key strike, dry and short, quiet room, no echo, no voices` | Mọi thẻ nhãn đồ họa |
| **`SFX-31`** | `film_projector` | 10s vòng | SC-4, SC-5 clip | `−32 dB` | `Quiet old 16mm film projector running with soft mechanical clatter and faint flutter, no voices, no music, loopable` | S33, S34 |
| **`SFX-32`** | `clock_tick_slow`| 12s vòng | SC-3 cuối | `−32 dB` | `Slow steady wall clock ticking in a quiet room, one tick per second, dry, no chime, no voices, loopable` | S28 |
| **`SFX-33`** | `whoosh_dark` | 1.5s | Chuyển cảnh lớn | `−20 dB` | `Low dark cinematic air whoosh transition, short and smooth, no metallic hiss, no voices` | Chuyển Sequence |

---

## 3. Bản đồ Định thời Khoảng lặng (Silence Mapping: 4 Điểm)

| Điểm lặng | Khớp Shot | Mốc thời gian | Lời dẫn trước khoảng lặng | Trạng thái BGM / VO | Âm thanh duy trì (Tránh Dead Air) | Thời lượng tĩnh lặng |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **Silence 1** | **S08** | 1:40 - 1:45 | *"...kết luận rằng cuộc tấn công đêm hôm đó chưa từng xảy ra."* | **TẮT HOÀN TOÀN** | `SFX-09` (sóng biển đêm −32 dB) + `SFX-25` (−38 dB) | 1.2s |
| **Silence 2** | **S12** | 2:40 - 2:45 | *"Hai thủy thủ hy sinh."* | **TẮT HOÀN TOÀN** | `SFX-25` (room tone tĩnh lặng −38 dB) | 1.0s |
| **Silence 3** | **S18** | 4:05 - 4:10 | *"Báo Nhân Dân ghi bốn, cựu chiến binh nói hai."* | **TẮT HOÀN TOÀN** | `SFX-25` (−38 dB) | 1.0s |
| **Silence 4** | **S39** | 10:55 - 11:00 | *"...Quốc hội đang ký một tấm séc trắng cho chiến tranh."* | **TẮT HOÀN TOÀN** | `SFX-24` (gió đêm khẽ −34 dB) + `SFX-25` (−38 dB) | 1.5s |

---

## 4. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications)

| Kênh âm thanh | Mức âm lượng chuẩn (Target RMS / Peak) | Thiết lập xử lý âm thanh kỹ thuật |
| :--- | :--- | :--- |
| **Giọng đọc (Voiceover)** | `−14 dB` đến `−12 dB` True Peak | EQ cắt trầm `<80Hz`, Compressor tỉ lệ 2.5:1, De-esser tại dải 5.5kHz |
| **Nhạc nền (BGM)** | `−24 dB` đến `−18 dB` khi có lời đọc | Sidechain Ducking tự động hạ `−4 dB` đến `−6 dB` khi có VO |
| **Môi trường (Ambience)** | `−36 dB` đến `−28 dB` liên tục | Giữ nền tĩnh, tạo chiều sâu trường âm (Stereo Widener nhẹ) |
| **Hiệu ứng (SFX)** | `−26 dB` đến `−16 dB` tùy xung lực | Cắt dải tần 1kHz–3kHz để không đè vào giọng đọc |
| **Tổng thể xuất bản (Master)** | **`−14 LUFS (±1.0 LUFS)`** | **True Peak $\le$ `−1.0 dBFS`** (chuẩn YouTube và điện thoại di động) |

---

## 5. Rà soát Tiêu chuẩn Cổng QG-6 (Pre-Gate Checklist)

- [x] Có đầy đủ 4 lớp âm thanh độc lập: VO, BGM (4 cues), Ambience (7 nguồn), SFX (25 cues).
- [x] Tuân thủ 100% nguyên tắc trung thực: Đêm 4/8 tuyệt đối không có tiếng súng nổ trúng đích hay tiếng hô hoán giả mạo.
- [x] 4 điểm khoảng lặng chủ đích đều được lót lớp Room Tone `SFX-25` (`−38 dB`), loại trừ hoàn toàn nguy cơ Dead Air.
- [x] Toàn bộ 25 mã hiệu ứng âm thanh tự chế tác đều có prompt ElevenLabs chi tiết và khớp từng shot của Storyboard.
- [x] Đạt chuẩn `QG-6`, sẵn sàng chuyển giao sang Tầng 7 để Hội đồng 5 vai thẩm tra phản biện.
