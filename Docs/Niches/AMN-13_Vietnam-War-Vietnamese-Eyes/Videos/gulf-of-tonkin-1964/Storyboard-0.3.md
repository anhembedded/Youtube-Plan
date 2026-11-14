# AMN-13 Gulf of Tonkin: Storyboard 0.3 (chuyển động, clip và âm thanh)

| | |
|---|---|
| Version | 0.3.1 (2026-11-15): theo [D-100](../../../../Decisions/D-100_amn13-sound-from-youtube-library.md) mở rộng thành 25 tiếng động mới và 4 bản nhạc nền, ưu tiên Thư viện âm thanh YouTube, ElevenLabs cho chỗ thiếu · 0.3: kế hoạch chuyển động từng nhịp, cách xử lý bốn clip phim, nhạc nền và tiếng động · 0.2: bảng gán ảnh ([Storyboard-0.2.jpg](Storyboard-0.2.jpg)) |
| Status | **Bản nháp để owner duyệt**; chưa dựng gì; **chưa có tệp âm thanh nào mới** (owner tìm và tải, mục 5); các giá trị dB và giây là giá trị thử, chỉnh khi nghe |
| Dựa trên | Lời dẫn đã duyệt: [vi/S2_script_vi.md](vi/S2_script_vi.md) 0.11 và [Voice-Text.md](Voice-Text.md) 1.1; ảnh và clip ở `images/`, `clips/` ([Image-Rights-List.md](Image-Rights-List.md)); cách đặt giọng, nhạc, tiếng động: [BGM](../../../../Resources/Audio/BGM/README.md), [SFX](../../../../Resources/Audio/SFX/README.md), [D-039](../../../../Decisions/D-039_sound-effects-synthesised.md), [D-065](../../../../Decisions/D-065_amn8-background-music-trial.md) |
| Next step | Owner tìm và tải nhạc, tiếng động theo mục 5 (Thư viện âm thanh YouTube trước; ElevenLabs cho chỗ không có), trả lời các câu còn mở ở mục 1, thu giọng; rồi dựng bằng vidkit |

## 1. Điều owner đã quyết và điều còn mở
**Đã quyết (owner, 2026-11-15, SRC-399; ghi ở [D-100](../../../../Decisions/D-100_amn13-sound-from-youtube-library.md)):** có nhạc nền; cần **nhiều tiếng động hơn** bộ hiện có; kênh này **chỉ đăng YouTube**, nên dùng được **Thư viện âm thanh YouTube**. Vì vậy mục 5 là danh sách **owner tìm và tải**, ElevenLabs chỉ dùng cho chỗ thư viện không có.

| # | Còn mở | Đề xuất | Vì sao |
|---|---|---|---|
| 1 | Bốn clip phim (VA-40 đến VA-43, 720x480, không tiếng): **vidkit chưa phát được clip phim**, chỉ nhận ảnh. Chọn: (A) lấy 2 đến 3 khung hình mỗi clip làm ảnh và đẩy chậm, không cần mã mới; (B) thêm một hiệu ứng "đoạn phim" vào vidkit (cắt đoạn, khớp khung ngang, hạt phim, tắt tiếng), cần quyết định riêng và test | **(B)**: owner muốn dùng phim thật ("có video thì lấy video luôn"); (A) là dự phòng dùng được ngay | Bảng ở mục 4 viết sẵn cho cả hai cách |
| 2 | Tiếng súng, tiếng nổ: ba nhóm có nguồn (quy tắc S3) | Giữ ba nhóm, **không có tiếng nổ trúng đích**; đêm 4/8 tuyệt đối không có | Đêm 4/8 không có ảnh và có thể không có cuộc tấn công; âm thanh trận đánh sẽ nói thay điều lời dẫn không dám nói |
| 3 | Ba video Shorts của chủ đề: chỉ YouTube Shorts, hay vẫn đăng Facebook Reels như chiến lược kiểm chứng (D-012)? | Chỉ YouTube Shorts, theo lời owner; nếu muốn thêm Reels thì âm thanh Shorts phải đổi | Điều khoản Thư viện không nói gì về nền tảng khác (SRC-400) |
| 4 | Chữ số đọc từng chữ ("ba ba ba") và "Ma-đốc": phụ đề viết "Maddox" và "333"? | Có, như bạn đã chọn khi thu | Phụ đề giúp người nghe tìm lại tên ở cảnh khác |
| 5 | Chọn bản nhạc cụ thể trong Thư viện (mục 5.2) | Owner nghe và chọn 2 bản mỗi cue, tôi so với bảng cảnh | Hợp tai là việc của owner |

## 2. Cách đọc tài liệu này
- **Mốc là cụm lời, không phải giây.** vidkit lấy độ dài cảnh từ giọng của owner, nên mỗi mốc ghi bằng câu đang đọc (`say` trong `scenes.json`). Giây ước tính: theo bản Anh 150 chữ mỗi phút; bản Việt dài hơn khoảng một phần năm.
- **Nhịp:** theo `lint.still_seconds` thử 6,0 của gói ngách, **không khung nào đứng yên quá 6 giây**: mỗi nhịp bên dưới nói rõ cái gì chuyển động (đẩy nhẹ, lia, rọi sáng, chia đôi, bản đồ chạy, đổi ảnh).
- **Mã hiệu ứng** theo [danh mục vidkit](../../../../../tools/vidkit/docs/fx/README.md): FX-01 đẩy nhẹ, FX-02 lia, FX-03 rọi sáng, FX-05 kính lúp, FX-06 chia đôi so sánh, FX-07/09/10 thẻ chữ, FX-08 bản đồ chạy, FX-11 mờ chuyển, FX-12 mở dần, FX-13 quét, FX-15 mốc thời gian, FX-16 lưới chi tiết.
- **Chữ trên hình** theo S-1 mục "Hình và chữ trên hình"; thẻ nguồn bắt buộc trên mọi ảnh tài liệu (D-095, PB-20). Ngày trên thẻ: 2/8/1964, 4/8/1964, 5/8/1964.
- **Phía Việt Nam đi trước** ở SC-1 và SC-2; hai phía chia rõ bằng màu thẻ: Việt (vàng đất), Mỹ (xanh xám), như Storyboard 0.2.

## 3. Quy tắc âm thanh của video này
| # | Quy tắc | Căn cứ |
|---|---|---|
| S1 | Giọng đọc luôn là số một: −14 LUFS ở bản cuối; nhạc nền **−26 đến −30 dB dưới giọng**; không trống dồn, không giai điệu làm lấn câu chữ | `CH-11`, [D-065](../../../../Decisions/D-065_amn8-background-music-trial.md) |
| S2 | Tiếng động cũng nằm dưới giọng theo bảng mục 5 (ví dụ nền sóng −27, tiếng điểm xuyết −20 đến −22); kit đo tệp và tự đặt độ lợi | [D-039](../../../../Decisions/D-039_sound-effects-synthesised.md), `sound_levels` |
| S3 | **Chỉ ba nhóm tiếng súng, nổ**, mỗi nhóm gán nguồn: (a) lời ông Bột về ngày 2/8: vài tiếng pháo lớn xa và ba lần ngư lôi rời ống phóng (chỉ tiếng phóng, không nổ); (b) hồ sơ Hanyok: ba phát cảnh cáo; (c) lời ông Cát về ngày 5/8: một quả rốc-két nổ gần tàu. Mỗi tiếng ngắn, **không có tiếng nổ trúng đích** | D-098 nguyên tắc 8 (không bịa chi tiết cảnh); F-04, F-20, SRC-395 |
| S4 | **Đêm 4/8 không có tiếng súng trúng đích, tiếng nổ hay tiếng thủy thủ hô**: chỉ sóng, gió, giông xa, radar, sonar, im lặng. Cảnh này tả điều người ta tin, không phải điều đã được chứng minh | Facts (không ảnh, không xác tàu), D-091 |
| S5 | **Bốn khoảng lặng có chủ ý** (nhạc tắt, chỉ còn sóng hoặc phòng): sau "chưa từng xảy ra" (cuối SC-1); sau "Hai thủy thủ hy sinh" (SC-2); sau dòng cuối của đoạn thương vong ("nói hai"); trước câu hỏi cuối SC-5 | Nhịp kể, D-098 |
| S6 | Nhạc không mang sắc thái ca ngợi hay bi tráng của một bên: không kèn, không hợp xướng, không giai điệu dân tộc nào | D-091 |
| S7 | Tệp từ Thư viện âm thanh YouTube là âm thanh có sẵn; tệp do ElevenLabs tạo là nội dung tổng hợp, cùng với giọng đọc theo nhãn AI của [D-031](../../../../Decisions/D-031_ai-label-and-reels-pilot.md); bài cần ghi công thì đưa dòng ghi công vào mô tả; **chưa kiểm chính sách hiện hành của YouTube về âm thanh tổng hợp trong phiên này, và chưa mở trang đầy đủ của Thư viện** | [D-100](../../../../Decisions/D-100_amn13-sound-from-youtube-library.md), SRC-400, Hiến pháp mục 5.1 |

## 4. Bốn clip phim: xử lý cho chỉnh chu
Các clip đều là phim đen trắng 720x480 (tỉ lệ khoảng 3:2), 30 khung mỗi giây, **không có tiếng**, dài 35 đến 78 giây; tôi đã xem tờ ghép từng 2 đến 4 giây và chỉ lấy những đoạn có hình hữu ích, bỏ phần người nói đứng yên. Chữ trên bản đồ trong phim không đọc được ở độ phân giải này, nên **không dùng như bằng chứng đọc được**, chỉ như hình minh họa. Nhãn trên mọi đoạn: "Họp báo Lầu Năm Góc, 5/8/1964" (không dùng để minh họa cuộc bàn ngày 4/8).

**Cách xử lý chung:** khung ngang 16:9 bằng cách **cắt bớt phần trên và dưới khoảng 15 phần trăm** (720x405 phóng lên 1920x1080, mềm vì phóng khoảng 2,7 lần), không kéo giãn; thêm hạt phim nhẹ và tối nhẹ bốn góc để hợp với ảnh tư liệu; tắt tiếng gốc (không có); đệm **tiếng phòng họp** (`SFX-18`, −30 dB) và tiếng chân người xa; vào và ra bằng FX-11 mờ 0,5 giây; mỗi đoạn **ngắn 6 đến 10 giây** rồi chuyển sang ảnh hoặc bản đồ, **không để phim chạy quá 12 giây liền**; chạy đúng tốc độ 1,0 (không chậm giả); chữ nguồn ở góc.

| Clip | Đoạn lấy (giờ:phút:giây trong clip) | Có gì | Dùng ở | Bỏ |
|---|---|---|---|---|
| VA-40 (37 giây) | 0:00 đến 0:09 | Toàn phòng họp, rồi cận McNamara ở bục | SC-4: mở cảnh "Washington" (ngoài lời: chỉ khung cảnh) | 0:10 đến 0:37 (ông đứng nói yên, không có tiếng) |
| VA-41 (45 giây) | 0:06 đến 0:20 | Ông quay sang bản đồ, cầm cây chỉ, chỉ vào đường bờ biển | SC-4: câu "McNamara và Đô đốc Sharp đã thảo luận..." (phụ đề nhãn 5/8) | 0:00 đến 0:05 và 0:21 đến 0:45 |
| VA-42 (78 giây) | 0:12 đến 0:20 và 0:44 đến 0:56 | Cận bản đồ, cây chỉ lướt trên bờ biển; ở 0:44 đến 0:56 chỉ qua khu có nhãn tàu phóng lôi | SC-5: câu "Bộ Quốc phòng Mỹ nêu một danh sách mục tiêu ngắn hơn" | 0:07 đến 0:11 (một bóng người che khung hình), phần còn lại lặp lại |
| VA-43 (35 giây) | 0:14 đến 0:28 | Cận bản đồ với cây chỉ, cờ Mỹ bên phải | SC-5 hoặc SC-6 làm dự phòng cho VA-41 | 0:00 đến 0:13 và 0:29 đến 0:35 |

**Nếu chọn cách (A) (không thêm mã vào vidkit):** lấy ba khung hình mỗi đoạn (đầu, giữa, cuối), cắt khung 16:9 như trên, mỗi khung đẩy chậm FX-01 5 đến 6 giây, chuyển bằng FX-11; mất cử động của cây chỉ nhưng giữ được ánh sáng và nhịp. Cách (B) cần một mô-đun mới (có test) và một quyết định, rồi mới dựng.

## 5. Âm thanh cần có: owner tìm và tải (nhiều hơn bản 0.3)
**Cách làm (theo D-100):** (1) Vào YouTube Studio, mục **Audio Library** (nhạc và tiếng động). (2) Tìm theo **từ khóa tiếng Anh** ở cột "Tìm trong Thư viện", nghe thử, chọn bài **không lời**, tiếng sạch, nghe thật (không cường điệu). (3) Tải về, đặt tên đúng mã (ví dụ `SFX-09_night-sea.mp3`), bỏ vào `Docs/Resources/Audio/SFX/` hoặc `.../BGM/`, rồi điền một dòng vào sổ ở mục 5.4. (4) Cái **không tìm thấy** thì dán prompt cột "ElevenLabs (dự phòng)" vào ElevenLabs Sound Effects như D-039. (5) Bài nào Thư viện ghi **cần ghi công** thì chép dòng ghi công vào sổ để đưa vào mô tả khi đăng; nên ưu tiên bài không cần ghi công. Bộ lọc của Thư viện thường gồm thể loại, tâm trạng, nhạc cụ, thời lượng và ghi công: tên bộ lọc **chưa kiểm** vì phải đăng nhập Studio.

**Đã có và dùng lại:** tiếng động `SFX-01` (whoosh mềm), `SFX-03` (sóng ban ngày), `SFX-04` (chạm thẻ gỗ), `SFX-05` (khép thẻ cuối); nhạc `BGM-02` đến `BGM-05` (piano và cello, kiểu phim tài liệu lịch sử, −28 dB). Đã có nhưng **không dùng** ở video này: `SFX-02`, `SFX-06` đến `SFX-08` (chuông, gốm, bát: hợp bảo tàng, không hợp chiến tranh).

### 5.1 Tiêu chí chọn nhạc (mọi cue)
Không lời; không trống dồn, không kèn, không hợp xướng, không giai điệu dân tộc nào; không nghe như hành khúc hay bi tráng ca ngợi (quy tắc S6); dài từ 2 phút hoặc nối vòng được; nghe qua tai nghe và qua loa điện thoại; ưu tiên bài "không cần ghi công".

### 5.2 Nhạc nền: bốn cue cần tìm
| Mã | Cue | Dùng ở | Tìm trong Thư viện (thể loại, tâm trạng) | Ghi chú chọn |
|---|---|---|---|---|
| `BGM-08` | **Mở, trầm, đơn độc** (thay hoặc cùng `BGM-02`) | SC-1, SC-5 đoạn Sông Gianh | `cinematic`, `ambient`; tâm trạng: dark, calm, sad; nhạc cụ: piano hoặc dây, thưa | Chậm, ít nốt, không giai điệu rõ |
| `BGM-09` | **Căng, dâng dần, không trống** | SC-2 (trận ngày 2/8) | `cinematic`; tâm trạng: dark, dramatic, tense; từ khóa: `suspense`, `tension drone`, `slow build` | Dâng chậm, có đỉnh một lần; không tiếng trống, không tiếng kim loại chói |
| `BGM-10` | **Phòng làm việc đêm, nhịp thưa** | SC-4 cuối cảnh (từ "Cuộc tranh cãi ... sẽ còn kéo dài") | `ambient`, `minimal`; từ khóa: `low pulse`, `quiet tension` | Rất nhỏ, gần như nền, không giai điệu |
| `BGM-11` | **Hồi tưởng, kết** (thay hoặc cùng `BGM-03`) | SC-6 | `cinematic`, `classical`; tâm trạng: sad, reflective, calm; piano và cello | Không "giải quyết" hẳn, kết mở |

### 5.3 Tiếng động: 25 tiếng mới
Mã `SFX-09` đến `SFX-19` giữ như bản 0.3 (các hàng trong mục 7 dùng đúng mã này); `SFX-20` đến `SFX-33` là bổ sung. Mức "dB" là mức dưới giọng, giá trị thử.

| Mã | Khóa | Giây | Cảnh | dB | Tìm trong Thư viện (từ khóa) | ElevenLabs (dự phòng, dán nguyên) |
|---|---|---|---|---|---|---|
| `SFX-09` | `night_sea` | 20, vòng | SC-1, SC-2 | −27 | `ocean waves night`, `boat engine sea`, `ship at sea` | `Heavy dark ocean swell at night with small fast boats, low steady engine rumble and wind, water slapping a hull, tense but restrained, loopable, no voices, no music, no explosions` |
| `SFX-10` | `river_harbor` | 20, vòng | SC-1 (Sông Gianh), SC-5 | −28 | `harbor ambience`, `river boats`, `morning birds water` | `Calm tropical river estuary harbor in the morning, soft water against small boats, a few distant birds and faint ropes creaking, loopable, no voices, no music` |
| `SFX-11` | `radar_hum` | 12, vòng | SC-3 | −30 | `radar ping`, `sonar`, `control room hum` | `Quiet naval ship combat information center ambience, low steady electrical hum with a slow soft radar sweep ping about every three seconds, no voices, no alarms, loopable` |
| `SFX-12` | `hit_low` | 2 | SC-2, SC-5, SC-6 | −22 | `low impact`, `sub boom`, `cinematic hit` | `Single deep low sub-bass impact with short natural decay, cinematic documentary punctuation, not an explosion, no debris, no distortion` |
| `SFX-13` | `gun_far` | 1,5 mỗi tiếng | SC-2 | −26 | `distant cannon`, `naval gun far`, `artillery distant` | `A single distant naval deck gun report heard from across open water, dull thud with brief echo, no explosion, no whistling shell, no voices` |
| `SFX-14` | `plane_pass` | 6 | SC-2, SC-5 | −28 | `aircraft flyby`, `propeller plane`, `jet distant` | `Distant propeller and jet aircraft passing high overhead over the sea, gradual approach and fade, no explosions, no voices` |
| `SFX-15` | `night_storm` | 20, vòng | SC-3 | −30 | `thunder distant`, `night wind sea`, `storm ambience` | `Dark open sea at night with a rolling swell, steady wind and distant low thunder rumble far away, no lightning crack, no explosions, no voices, loopable` |
| `SFX-16` | `sonar_ping` | 2 | SC-3 | −30 | `sonar ping`, `submarine ping` | `Single soft underwater sonar ping with gentle decay, distant, naval ship ambience, no voices` |
| `SFX-17` | `radio_static` | 15, vòng | SC-4 | −30 | `radio static`, `shortwave`, `morse code beeps` | `Faint shortwave radio static with occasional soft electronic crackle and very quiet intermittent tone bleeps, no voices, no music, loopable` |
| `SFX-18` | `room_murmur` | 15, vòng | SC-4, SC-5 | −30 | `crowd murmur room`, `press conference room tone`, `office ambience` | `Large press briefing room tone with very soft distant murmur of a crowd, quiet chairs and paper shuffling, no intelligible words, loopable` |
| `SFX-19` | `blast_far` | 3 | SC-5 (một lần) | −24 | `explosion distant`, `rocket explosion` | `A single close but dull rocket detonation heard from a harbor, sharp initial thump then short ringing and muffled decay, no screaming, no voices` |
| `SFX-20` | `bow_spray` | 3 | SC-1 | −24 | `water splash boat`, `wave crash deck` | `Heavy seawater spray slamming over the deck of a small fast boat in rough sea, one wave splash with foam and decay, no voices, no engine` |
| `SFX-21` | `hull_creak` | 4 | SC-1, SC-2 | −30 | `ship creak`, `wooden hull creak`, `rope creak` | `Slow metal and wood hull creaking of a small warship in swell, quiet, no voices, no music` |
| `SFX-22` | `boat_fast_pass` | 5 | SC-1, SC-2 | −26 | `speedboat pass`, `motor boat passing` | `A small fast torpedo boat engine passing at speed on open water, roaring then fading, spray and engine only, no voices, no explosion` |
| `SFX-23` | `torpedo_launch` | 2 mỗi lần | SC-2 (ba lần) | −24 | `air release`, `torpedo launch`, `whoosh splash` | `Compressed air release and a heavy object slipping into water, short sharp launch then splash, no explosion, no voices` |
| `SFX-24` | `wind_deck` | 15, vòng | SC-3, SC-6 | −32 | `wind`, `sea wind`, `coastal wind` | `Steady cold sea wind across an open ship deck at night, low and continuous, no voices, no music, loopable` |
| `SFX-25` | `room_tone_quiet` | 15, vòng | SC-1 đến SC-6 (các chỗ lặng) | −38 | `room tone`, `air tone`, `quiet ambience` | `Very quiet neutral room tone, almost silence with faint air movement, no voices, no hum, loopable` |
| `SFX-26` | `carrier_engines_far` | 8 | SC-4 cuối | −30 | `aircraft engines starting`, `carrier deck distant` | `Distant aircraft engines starting up one after another on an aircraft carrier deck, far away across water, no voices, no explosions` |
| `SFX-27` | `teleprinter` | 4 | SC-3, SC-4 | −26 | `teletype`, `telegraph`, `teleprinter` | `Old teleprinter machine clattering for a few seconds then a quiet carriage return, office room tone, no voices` |
| `SFX-28` | `paper_rustle` | 2 | SC-2, SC-4, SC-5 | −26 | `paper shuffle`, `document rustle`, `page turn` | `Soft rustle of official documents on a desk, a few papers shuffled and set down, quiet office, no voices` |
| `SFX-29` | `pen_scratch` | 3 | SC-5 | −28 | `pen writing`, `signature pen`, `fountain pen scratch` | `A fountain pen signing a document, scratch of pen nib on paper, quiet room, no voices` |
| `SFX-30` | `key_tap` | 0,5 | mọi thẻ chữ | −24 | `typewriter key`, `typewriter single`, `button click` | `Single typewriter key strike, dry and short, quiet room, no echo, no voices` |
| `SFX-31` | `film_projector` | 10, vòng | SC-4, SC-5 (lót dưới clip phim) | −32 | `film projector`, `16mm projector`, `film flutter` | `Quiet old 16mm film projector running with soft mechanical clatter and faint flutter, no voices, no music, loopable` |
| `SFX-32` | `clock_tick_slow` | 12, vòng | SC-3 cuối | −32 | `clock tick slow`, `wall clock` | `Slow steady wall clock ticking in a quiet room, one tick per second, dry, no chime, no voices, loopable` |
| `SFX-33` | `whoosh_dark` | 1,5 | SC-1, SC-2 (quét hai phía) | −20 | `cinematic whoosh`, `dark swoosh`, `transition whoosh low` | `Low dark cinematic air whoosh transition, short and smooth, no metallic hiss, no voices` |

### 5.4 Sổ nguồn âm thanh (owner điền khi tải)
Một hàng cho mỗi tệp đã dùng; chép sang README thư viện khi đã có tệp thật. Ví dụ dòng đầu là mẫu, xóa khi điền.

| Mã | Tệp | Nguồn | Tên bài và tác giả | Mã bài (nếu có) | Ngày tải | Giấy phép ghi trong Thư viện | Cần ghi công? | Dòng ghi công |
|---|---|---|---|---|---|---|---|---|
| mẫu `BGM-09` | `BGM-09_xxx.mp3` | Thư viện YouTube | (điền) | (điền) | (điền) | (điền) | có hoặc không | (điền) |

### 5.5 Thêm vào từng cảnh (ngoài các hàng ở mục 7)
Đặt đúng cụm lời; tick của thẻ chữ ưu tiên `SFX-30` (nghe thử với `SFX-04`); whoosh quét hai phía dùng `SFX-33` thay `SFX-01` nếu nghe hợp hơn.
| Cảnh | Thêm | Ở cụm lời | Ghi chú |
|---|---|---|---|
| SC-1 | `SFX-20` (nước tung trắng boong) | "Thân tàu liên tục bị nhấc bổng" | cùng `SFX-09` |
| SC-1 | `SFX-22` (tàu phóng lôi lướt qua) | "ba con tàu tiếp tục hướng mũi" | một lần, xa |
| SC-1 | `SFX-21` (kẽo kẹt thân tàu) | "Ba cái tên ngắn ngủi" | rất nhỏ |
| SC-2 | `SFX-23` (ngư lôi rời ống phóng) | "Tàu 339 phóng quả ngư lôi đầu tiên", "Ngư lôi rời ống phóng", "quả ngư lôi cuối cùng rời ống phóng" | ba lần, **không nổ** |
| SC-2 | `SFX-22` | "Tàu 333 tăng hết tốc lực" | tiếng máy tăng rồi tắt |
| SC-2 | `SFX-21`, `SFX-25` | "Con tàu mất động lực", và hai giây lặng sau "Hai thủy thủ hy sinh" | gần như im lặng |
| SC-2 | `SFX-28` | lúc VA-20 (sơ đồ hải quân) hiện | một lần |
| SC-3 | `SFX-24`, `SFX-27` | nền suốt cảnh; "gửi điện về cấp trên", "Một bức điện của Hải quân Mỹ" | không nhạc |
| SC-3 | `SFX-32` | từ "Nhưng ở Washington" tới hết cảnh | nhịp thời gian trôi |
| SC-4 | `SFX-27`, `SFX-28` | "Một bản tin bị chặn", lúc VA-05b hiện | |
| SC-4 | `SFX-31` | dưới clip VA-40 và VA-41 | cùng `SFX-18` |
| SC-4 | `SFX-26` | "Những chiếc máy bay đang khởi động" | rất xa |
| SC-5 | `SFX-31` | dưới clip VA-42 | |
| SC-5 | `SFX-29` | lúc VA-24 (Johnson ký) hiện | |
| SC-5 | `SFX-28` | lúc VA-23 (phiếu kiểm số) hiện | |
| SC-6 | `SFX-24`, `SFX-25` | bản đồ trống, câu kết | nhạc tắt dần |

## 6. Bản đồ nhạc nền
Tên cue: **cue mở** là `BGM-02` hoặc `BGM-08` (bản nào hợp hơn khi nghe), **cue căng** là `BGM-09`, **cue Washington** là `BGM-10`, **cue kết** là `BGM-03` hoặc `BGM-11`. Các hàng ở mục 7 gọi cue bằng `BGM-02`, `BGM-09`, `BGM-03`; thay bằng bản đã chọn.

| Cảnh | Nhạc | Nền môi trường | Ghi chú |
|---|---|---|---|
| SC-1 | Vào ở "Tàu 333" bằng `BGM-02`; tắt ở "Hai ngày sau" | `SFX-09` rồi `SFX-10` (Sông Gianh) | Khoảng lặng sau "chưa từng xảy ra" |
| SC-2 | `BGM-09` từ "Maddox tăng tốc", tăng nhẹ tới "Không kịp", rồi tắt; `BGM-02` quay lại ở "Nhưng ở phía bên kia đại dương" | `SFX-09` rồi `SFX-03` (ban ngày) | Lặng sau "Hai thủy thủ hy sinh" |
| SC-3 | **Không nhạc** | `SFX-15`, `SFX-11`, `SFX-16` | Im lặng giữ ý "không chắc chắn" |
| SC-4 | **Không nhạc** ở phần tình báo; `BGM-02` rất nhẹ từ "Cuộc tranh cãi về đêm hôm đó sẽ còn kéo dài" | `SFX-17`, `SFX-18` | Cuối cảnh: `SFX-14` (máy bay khởi động xa) |
| SC-5 | `BGM-02` từ đoạn Sông Gianh; tắt trước câu hỏi cuối | `SFX-14`, `SFX-19`, `SFX-10` | Lặng trước "họ thực sự đã dựa vào những bằng chứng nào?" |
| SC-6 | `BGM-03`, vào ở "Ba thập kỷ sau", dâng nhẹ ở "Máy bay đã cất cánh", tắt dần ở câu cuối | `SFX-03` rất nhẹ | `SFX-05` khép thẻ nguồn cuối |

## 7. Từng cảnh, từng nhịp
Cột **Âm** ghi: nhạc / nền / tiếng điểm xuyết. "Tick" là `SFX-04`, "whoosh" là `SFX-01`.

### SC-1: Mở (khoảng 2:00 ở bản Anh; bản Việt dài hơn khoảng một phần năm)
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Suốt một đêm biển động" đến "Tàu 339" | Mở dần từ đen (FX-12) vào bản đồ VA-04a; ba chấm tàu chạy từ Quảng Ninh tới Hòn Mê (FX-08, 12 giây) | Thẻ "2/8/1964" khi nói "Sáng ngày 2 tháng 8" | nền `SFX-09` vào từ im lặng trong 2 giây; không nhạc |
| "Tàu 333. Tàu 336. Tàu 339. Ba cái tên ngắn ngủi." | Bản đồ phóng vào ba chấm; mỗi tên hiện một thẻ nhỏ (FX-09) đúng lúc đọc | "333", "336", "339" | tick từng tên; `BGM-02` vào ở "Ba cái tên ngắn ngủi" |
| "Mỗi tàu chỉ mang theo hai quả ngư lôi..." | VA-33 (ảnh VOV) đẩy nhẹ FX-01 5 giây; rồi VA-31 (dự phòng nhỏ) hoặc VA-33 chuyển sang bản gốc cận | "Ảnh tư liệu VOV" | nền như trên |
| "Họ được lệnh tìm tới vùng biển Hòn Mê, nơi USS Maddox" đến "Nặng hơn." | Quét FX-13 sang VA-01 (Maddox); lia dọc thân tàu hai lần theo "Dài hơn", "Nặng hơn" (FX-02) | "USS Maddox, 3/1964" | whoosh khi quét; `SFX-12` rất khẽ ở lúc tên Maddox hiện |
| "Và theo cách nói của phía Việt Nam..." đến "Trứng chọi đá." | VA-01 giữ, rồi chia đôi FX-06: VA-33 trái, VA-01 phải (không ghi số đo thật) | Thẻ "Trứng chọi đá" (FX-09) ở câu đó; nguồn "Lời kể phía Việt Nam" | nhạc hạ 2 dB; 0,6 giây lặng trước "Trứng chọi đá" |
| "Trên tàu 333, người chỉ huy là trung úy Nguyễn Xuân Bột." đến "núi rừng sang biển cả." | VA-34 (chân dung, giữ logo báo), mở dần, đẩy nhẹ 8 giây | "Đại tá Nguyễn Xuân Bột, hồi tưởng năm 2024" | `BGM-02` nâng 1 dB; nền sóng hạ |
| "Xa hơn về phía nam, tại cảng Sông Gianh" đến "Đỗ Xuân Cát." | Bản đồ VA-04c lia xuống Sông Gianh, chấm thứ hai sáng lên (FX-08) | "Đỗ Xuân Cát, thuyền viên tàu 326" | nền chuyển `SFX-09` sang `SFX-10`, mờ 1 giây |
| "Nguyễn Xuân Bột. Đỗ Xuân Cát. Một người giữa biển khơi. Một người bên bến cảng." | Chia đôi FX-06 VA-04a (biển) và VA-04c (bến), hai thẻ tên luân phiên | hai tên | tick từng tên |
| "Ở Việt Nam, đó là một chiến thắng. Ở Hoa Kỳ..." | Thẻ hai lớp FX-10 trên nền VA-09: hai dòng song song | "Việt Nam: một chiến thắng. Hoa Kỳ: một phần của lý do để mở rộng chiến tranh" | giữ nhạc |
| "Hai ngày sau. Một đêm của những tín hiệu radar" đến "chưa từng xảy ra." | Cắt vào đen rồi VA-05a (radar), quét chậm; thẻ "4/8/1964" (FX-07) | "4/8/1964" | **nhạc tắt** ở "Hai ngày sau"; `SFX-11` rất nhỏ; sau "chưa từng xảy ra" **lặng 1,5 giây** (S5) |

### SC-2: 2/8, một trận, hai ký ức (khoảng 3:00)
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Chiều ngày 2 tháng 8." đến "cuối cùng khép lại." | VA-04b (Hòn Nẹ, Hòn Mê): hai chấm tiến lại nhau (FX-08, 10 giây) | "Lời kể phía Việt Nam" | nền `SFX-03` sóng ban ngày; không nhạc |
| "Nhìn từ ba con tàu nhỏ, đó là một cú lao thẳng vào lưỡi dao." đến "kể lại trận đánh ấy." | VA-30 (sơ đồ phía Việt, ngắn, không đọc giờ) lia FX-02 theo các đường đỏ | "Đại tá Nguyễn Xuân Bột (Báo Hải quân, theo QĐND)" | `BGM-09` vào rất nhỏ |
| "Maddox tăng tốc." đến "chia hướng áp sát." | VA-32 (ảnh VOV tàu dưới pháo) đẩy FX-01; rọi sáng FX-03 vào đoạn tàu nhỏ ở khung | "theo lời ông" | **nhóm a:** một tiếng `SFX-13` ở "Những khẩu pháo lớn bắt đầu nổ"; nền `SFX-09` nâng nhẹ |
| "Tàu 339 phóng quả ngư lôi đầu tiên. Trượt." đến "Hai thủy thủ hy sinh." | VA-30 phóng vào tuyến tàu 339; hai thẻ nhãn "339", "336" (FX-04); đổi sang VA-33 ở "Con tàu mất động lực" | nhãn hai tàu | tick mỗi nhãn; ngay sau "hy sinh": **nhạc tắt, lặng 2 giây** (S5) |
| "Đến lượt tàu 336 tiếp cận." đến "tiếp tục chỉ huy con tàu." | VA-31 và VA-33 luân phiên, mỗi ảnh 4 giây, FX-01 ngược hướng | — | `BGM-09` quay lại từ giữa câu "Người thuyền phó" |
| "Theo lời ông Bột, trên tàu 333" đến "Một quả ngư lôi cuối cùng." | Bản đồ VA-04b: một chấm (333) vòng vào khu trục hạm (FX-08, 8 giây) | "Tàu 333" | nền tăng 2 dB; **không có tiếng nổ** ở "ném xuống biển" |
| "Tàu 333 tăng hết tốc lực." đến "Không kịp." | VA-30 cận phần cuối đường tàu 333; rọi sáng FX-03 hẹp dần | — | `BGM-09` dâng đều tới "Không kịp." |
| "Tiếng nổ dội lên giữa mặt biển." đến "rời khỏi khu vực." | VA-32 chậm; tối nhẹ | "Theo lời kể của ông" | **nhóm a:** `SFX-12` đúng ở "Tiếng nổ dội lên"; rồi nhạc tắt, chỉ còn sóng 3 giây |
| "Nhưng ở phía bên kia đại dương, trong hồ sơ của Mỹ" | Quét FX-13 sang VA-10 (ảnh chụp từ Maddox); đổi màu thẻ sang xanh xám | "Hồ sơ Mỹ" | whoosh; `BGM-02` vào lại; 1 giây lặng sau whoosh |
| "Hanyok viết rằng Maddox thấy các tàu" đến "không hiệu quả." | VA-20 (sơ đồ hải quân): lia và rọi sáng từng đoạn đường theo từng câu (FX-02, FX-03); VA-01 là ảnh phụ | "Nghiên cứu của NSA (Hanyok)" | **nhóm b:** ba tiếng `SFX-13` cách 1,5 giây ở "bắn ba phát cảnh cáo" |
| "Phía Mỹ ghi rằng Maddox kết thúc ngày hôm ấy chỉ với một lỗ đạn súng máy." | VA-02 (ảnh từ Maddox) đẩy nhẹ; thẻ số liệu FX-07 | "1 lỗ đạn súng máy" | nền sóng nhẹ |
| "Máy bay từ tàu sân bay Ticonderoga" đến "Hạ cánh an toàn ở Đà Nẵng." | VA-14 (F-8E trên tàu sân bay) đẩy 5 giây; VA-10 hoặc VA-11 (tàu phóng lôi) 5 giây, vẫn chuyển động | "Hồ sơ Mỹ", "Theo phi công" | `SFX-14` một lần xa ở "Máy bay từ tàu sân bay" |
| "Một buổi chiều. Hai tường trình." | Chia đôi FX-06: VA-32 (Việt) và VA-10 (Mỹ) | "Lời kể phía Việt Nam" và "Hồ sơ Mỹ" | **0,6 giây lặng** rồi một nốt `BGM-02` |
| "Điều cả hai phía cùng nhận là có một trận đánh." đến "nói hai." | Mốc thời gian FX-15 với ba dòng: Nhân Dân 2004: 4; Hanyok: 4 (riêng tàu 339); cựu chiến binh: 2 | ba dòng | tick từng dòng; **lặng ngắn** ở dòng cuối (S5) |
| "Hai ngày sau, người ta báo về một cuộc tấn công thứ hai" | Mờ FX-11 sang VA-05a radar, nền đen | — | nhạc tắt; `SFX-11` vào |

### SC-3: Đêm 4/8 (khoảng 2:07)
**Quy tắc cảnh:** không có ảnh đêm 4/8; chỉ ảnh tàu, người, sơ đồ có nhãn "minh họa" và radar vẽ bằng vidkit. **Không có tiếng nổ, tiếng người hô** (S4).
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Đêm mùng 4 tháng 8 năm 1964." đến "tin rằng họ đang bước vào một cuộc tấn công mới." | VA-05a (radar) với chấm nhấp nháy; VA-15 (Turner Joy, ảnh nhãn "minh họa") đẩy chậm | "4/8/1964", "Ảnh minh họa" | `SFX-15` và `SFX-11`, không nhạc |
| "Đêm không trăng, có giông." đến "Trên Maddox, không ai nhìn thấy đối phương." | Màn đen, chỉ radar sáng; thẻ chữ nhỏ ở góc | — | `SFX-15` nâng 1 dB; im lặng của câu |
| "Trên radar của Maddox, những chấm sáng" đến "cả hai tàu cùng báo có mục tiêu." | VA-05a: chấm xuất hiện đúng từng câu (xanh nhạt); VA-15 rồi VA-13 (Herrick, Ogier) 5 giây mỗi ảnh | thẻ nhãn "Maddox", "Turner Joy" | `SFX-16` một tiếng ở "sonar của Maddox"; tick khi chấm mới |
| "Một quả ngư lôi. Rồi thêm một quả nữa." đến "chân vịt của chính các tàu Mỹ" | VA-27 (sơ đồ báo cáo sonar) lia FX-02; rọi sáng FX-03 từng dòng tín hiệu | "Báo cáo của Maddox" | `SFX-16` ba tiếng thưa theo ba quả ngư lôi (không nổ) |
| "Suốt hơn hai tiếng, các khẩu pháo bắn từng loạt" đến "hơn ba trăm quả đạn." | VA-15 và VA-28 (sơ đồ 3 đến 5/8, có màu) luân phiên, đẩy nhẹ | "Hai tàu: hơn ba trăm quả đạn" | **không tiếng pháo**; `SFX-15` giữ nguyên (chỉ nói bằng lời) |
| "Trên Turner Joy, một số thủy thủ khẳng định" đến "đánh chìm được tàu đối phương." | VA-15, rồi chữ trên nền đen | "Theo lời khai thủy thủ Turner Joy" | im lặng gần hoàn toàn |
| "Nhưng rồi, sự chắc chắn của đêm ấy bắt đầu tan đi." | Quét sang VA-13 (Herrick), sáng hơn một chút; thẻ "Điện của Herrick" | "Herrick: nhiều nghi ngờ" | tiếng nền hạ dần, `SFX-11` nhỏ hơn |
| "Ba ngày sau" đến "Ngay cả thuyền trưởng con tàu cũng gọi" | VA-15 FX-01; thẻ trích "được cho là đã xảy ra" | "Lời khai Turner Joy" | tick |
| "Một bức điện của Hải quân Mỹ" đến "Và cũng không có bất kỳ bức ảnh nào" | Thẻ FX-07: "Không ảnh. Không tàu bị trúng đạn." (chữ ngắn) | — | lặng ngắn trước "không có bất kỳ bức ảnh" |
| "Không mục tiêu được nhận diện rõ ràng." đến "Và hàng trăm quả đạn pháo đã được bắn vào màn đêm đó." | Bốn dòng chữ hiện lần lượt trên nền đen (FX-09) | bốn dòng như lời | nền cực nhỏ; mỗi dòng tick rất khẽ |
| "Nhưng ở Washington" đến "giáng xuống bờ biển Việt Nam." | Mờ sang VA-16 (Johnson) | "Washington" | `SFX-11` tắt; mở nền yên của SC-4 |

### SC-4: Một quyết định ở Washington (khoảng 2:25)
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Một bản tin bị chặn. Hai bản dịch khác nhau." | VA-05b (hai bản dịch): hai khung "sacrificed" và "comrades" hiện lần lượt (FX-06) | "Bản dịch NSA" và "Một trạm khác" | `SFX-17` rất nhỏ; không nhạc |
| "Chiều tối ngày 4 tháng 8, một trạm nghe tin" đến "một bản tin vô tuyến." | VA-05c (dải liên lạc 2/8 so với 4/8) lia FX-02 | "Hanyok: 4/8 không tìm thấy tín hiệu đáng tin" | `SFX-17` |
| "Cùng một thông điệp. Hai cách đọc, hai kết luận." | Chia đôi hai bản dịch FX-06; chữ lớn "hai cách đọc" | — | tick ở mỗi cách đọc |
| "Ngày 2 tháng 8, liên lạc của phía Việt Nam dày đặc." đến "đêm 4 tháng 8 thì khác." | VA-05c: dải ngày 2/8 đầy, dải 4/8 gần trống (FX-03 rọi) | "2/8" và "4/8" | `SFX-17` dày lên rồi thưa hẳn ở "đêm 4 tháng 8 thì khác" |
| "Theo nghiên cứu sau này của Robert Hanyok" đến "Có thể chẳng hề có cuộc tấn công nào." | **Clip VA-40 (0:00 đến 0:09)**: phòng họp rồi McNamara ở bục, nhãn "Họp báo ngày 5/8" | "Họp báo Lầu Năm Góc, 5/8/1964 (hình minh họa)" | `SFX-18` tiếng phòng; không nhạc |
| "Rồi một bản tin thứ hai xuất hiện" đến "Hay hai con người, như Tổng thống Johnson" | VA-05b trở lại; hai chữ lớn "tàu" và "đồng chí" sáng lần lượt (FX-03) | thẻ "Hanyok: bản tin này nói về trận 2/8" | tick; lặng 0,6 giây ở "Hai chiếc tàu. Hay hai con người." |
| "Trong những giờ đó" đến "Lệnh xuất kích được ban ra." | **Clip VA-41 (0:06 đến 0:20)**: McNamara quay sang bản đồ, chỉ cây | "Họp báo 5/8/1964" | `SFX-18`; `BGM-02` vào cực nhẹ ở "Lệnh xuất kích" |
| "Nhiều năm sau, nhà sử học Robert Hanyok đi đến kết luận" đến "không thể chứng minh." | Thẻ chữ FX-07 trên VA-09: ba ý ngắn (kết luận, niên biểu NSA, không có bản ghi nhớ) | "Nghiên cứu của NSA" | chỉ nhạc rất nhẹ |
| "Một bài của VOV năm 2025" | Chia đôi: thẻ NSA (trái), thẻ "VOV 2025" (phải), màu Việt | "Lời kể phía Việt Nam (VOV, 2025)" | tick |
| "Trong cuộc tranh luận ấy, Louis Giles" đến "đã đến tay Tổng thống Johnson." | VA-25 hoặc thẻ chữ trên VA-09; thẻ "Giles, 2005" rồi hai dòng ngắn | "Louis Giles (NSA), 2005" | im nhạc |
| "Cuộc tranh luận ấy đến nay vẫn chưa có hồi kết rõ ràng." đến "Những chiếc máy bay đang khởi động." | VA-16 (Johnson) FX-01; quét sang VA-14 (F-8E) đẩy chậm | — | `BGM-02` dâng 2 dB; `SFX-14` rất xa ở "đang khởi động" |
| "Và ngoài bờ biển Việt Nam" đến hết cảnh | Mờ FX-11 sang VA-04c (bờ biển, không có ai); giữ 3 giây | — | nhạc hạ; chuyển sang `SFX-10` yên |

### SC-5: 5/8, chiến tranh vào bờ (khoảng 2:04)
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Ngày 5 tháng 8 năm 1964." đến "chiến tranh từ mặt biển tràn vào đất liền." | Thẻ ngày FX-07 trên nền VA-09; bản đồ VA-04a lia vào bờ | "5/8/1964" | `SFX-10` hạ, `SFX-14` rất xa |
| "Theo lời kể của phía Việt Nam, gần giữa trưa" đến "máy bay, bom và rốc-két." | VA-17 (máy bay tấn công tàu, ảnh Mỹ, nhãn) đẩy FX-01; thẻ "Lời kể phía Việt Nam" | thẻ nguồn | `SFX-14` ngang qua khung |
| "Theo phía Việt Nam, các đợt không kích trải dài từ Quảng Ninh đến Quảng Bình." | Bản đồ VA-04a/c: các điểm sáng lần lượt từ Quảng Ninh xuống Quảng Bình (FX-08) | tên địa danh | tick từng điểm |
| "Bộ Quốc phòng Mỹ nêu một danh sách mục tiêu ngắn hơn" | **Clip VA-42 (0:12 đến 0:20, rồi 0:44 đến 0:56)** cận bản đồ có cây chỉ | "Bộ Quốc phòng Mỹ, họp báo 5/8" | `SFX-18` |
| "Đến nay, hai bên vẫn kể câu chuyện ấy bằng những con số khác nhau." | VA-17 và VA-19 (A-1H Skyraider) luân phiên 4 giây, FX-01 ngược hướng | "Hai danh sách khác nhau" | `BGM-02` vào nhẹ |
| "Ở cảng Sông Gianh, thuyền viên Đỗ Xuân Cát đang ở trên tàu 326." đến "chạy." | VA-04c lia tới Sông Gianh; chấm 326 sáng; không có ảnh Cát (chưa có), chỉ thẻ chữ | "Đỗ Xuân Cát, tàu 326 (báo Việt Nam)" | nền `SFX-10` vào; nhạc vào |
| "Khoảng mười chiếc máy bay xuất hiện." đến "kín hơn." | VA-04c giữ, tối nhẹ; các chấm máy bay nhỏ trượt từ biển vào (vẽ bằng vidkit) | "Theo lời ông" | **nhóm c:** `SFX-14` một lần; `SFX-19` **một tiếng** đúng ở "một quả rốc-két phát nổ gần tàu"; rồi nền trở lại sau 2 giây |
| "Đó không phải báo cáo tác chiến" đến "nổ gần mạn." | Thẻ chữ FX-09 từng dòng trên nền đen; sáng dần lên bản đồ ở "Không phải trong phòng họp" | ba dòng như lời | nhạc nâng 2 dB |
| "Lời kể ấy về sau đã đến được với một nhà sử học Mỹ." đến "ông nhận mình đã sai." | Thẻ FX-07 "Edwin Moïse: đính chính" trên nền VA-09; VA-04c giữ phía sau | "Edwin Moïse, đính chính" | tick |
| "Trên bầu trời hôm đó, phía Mỹ cũng chịu tổn thất." đến "bắn hạ." | VA-18 (tàu cháy; **chỉ dùng như ảnh hậu quả không xác định**, nhãn "ảnh không có người") hoặc VA-17; thẻ "Alvarez" | "Bộ Quốc phòng Mỹ: hai máy bay" | nhạc nhẹ |
| "Nhưng nhìn lại từ về sau" đến "Hai ngày sau, Quốc hội Mỹ thông qua" | Thẻ chữ lớn "một ngưỡng cửa" trên nền VA-09; rồi VA-24 (Johnson ký, 10/8) | "10/8/1964: Johnson ký" | tick |
| "Chỉ có hai thượng nghị sĩ bỏ phiếu chống" đến "Một ngày bom đạn dội xuống bờ biển." | VA-23 (phiếu kiểm số) FX-02 lia xuống hai tên; VA-22 (nghị quyết có chữ ký) FX-05 kính lúp vào chữ ký | "Wayne Morse, Ernest Gruening" | tick khi hiện tên; nhạc dịu |
| "Và rồi một nghị quyết được thông qua" đến "Khi các nghị sĩ Mỹ bỏ phiếu thông qua Nghị quyết Vịnh Bắc Bộ, họ thực sự đã dựa vào những bằng chứng nào?" | Thẻ câu hỏi FX-09 trên nền đen, một dòng, giữ 4 giây | câu hỏi | **nhạc tắt, lặng 2 giây** trước câu hỏi (S5) |

### SC-6: Một tuần, hai cách nhớ (khoảng 1:40)
| Mốc lời | Hình và chuyển động | Chữ | Âm |
|---|---|---|---|
| "Ba thập kỷ sau những ngày tháng Tám ấy, ở Hà Nội" đến "ngồi đối diện nhau." | Bản đồ VA-04a toàn cảnh, rồi lia tới Hà Nội (FX-08, một chấm); không có ảnh cuộc gặp | "Hà Nội, 1995" nếu kiểm được nguồn; nếu không, bỏ năm | `BGM-03` vào |
| "Một người là Robert McNamara" đến "Người kia là Đại tướng Võ Nguyên Giáp." | Thẻ tên hai phía luân phiên (FX-09): xanh xám và vàng đất | hai tên | tick |
| "Cuộc chiến đã lùi xa." đến "đáp rằng hôm đó chẳng có gì cả." | Bản đồ trống, bờ biển yên (VA-04a), chậm | — | nhạc nhẹ |
| "McNamara nói rằng có lẽ phía Mỹ đã mắc những sai lầm" | VA-13 (Herrick) rồi VA-15 (Turner Joy) | — | nhạc nhẹ |
| "Nhưng không phải ai cũng thay đổi suy nghĩ." đến "tất cả đều đã là thật." | VA-13 FX-01; ba chữ "Radar. Sonar. Những loạt pháo trong đêm." hiện lần lượt | "Theo Louis Giles, 2005" | tick mỗi chữ |
| "Trong các bài báo chính thức của Việt Nam" đến "đó là một đêm giao tranh." | Chia ba cột FX-16 (ba cách nhìn): Việt, Washington, boong tàu Mỹ | ba tiêu đề | `BGM-03` dâng nhẹ |
| "Cùng một tuần lễ. Cùng một vùng biển." đến "ký ức khác nhau." | Hai ảnh luân phiên VA-33 (Việt) và VA-15 (Mỹ), mỗi cái 4 giây | — | giữ |
| "Và có lẽ đó là điều khiến" đến "hồ sơ giải mật." | Chia đôi FX-06 hai kho bằng chứng: bên trái "hồi ức, bài báo", bên phải "điện văn, báo cáo, hồ sơ giải mật" | hai thẻ | tick |
| "Máy bay đã cất cánh. Bom đã rơi. Người đã chết. Và chiến tranh đã mở rộng." | Bốn nhịp: bốn ảnh nhanh liên tiếp 2 giây mỗi cái (VA-14, VA-17, VA-18, VA-24), cuối cùng đen | — | `BGM-03` dâng nhẹ tới đỉnh ở "đã mở rộng"; `SFX-12` rất khẽ ở "Người đã chết" |
| "Lịch sử đôi khi không được quyết định" đến hết | Bản đồ VA-04a toàn Vịnh, đứng yên 4 giây rồi mờ; **thẻ nguồn cuối** (hồ sơ kênh) | thẻ nguồn | nhạc tắt dần; `SFX-05` khép thẻ; 2 giây yên rồi hết |

## 8. Lỗi hay gặp cần tránh khi dựng
- **Ảnh đứng yên quá 6 giây:** bắt bằng `LINT-STILL`; thêm chuyển động hoặc đổi ảnh.
- **Âm thanh đứng trước giọng:** tiếng động đặt theo cụm lời (`say`), không theo giây cố định.
- **Chữ trên bản đồ vidkit:** không viết tên biển, biên giới hay Hoàng Sa, Trường Sa (D-022, D-084).
- **Ảnh chụp phía Việt có logo báo:** giữ nguyên logo và thẻ nguồn (D-097).
- **Ảnh VA-18 (tàu cháy):** tránh dùng như hình của một ngày cụ thể; chỉ ở đoạn hậu quả 5/8 hoặc bỏ nếu không chắc.
- **Phim họp báo ngày 5/8:** không đặt trên lời nói về đêm 4/8; chỉ đặt trên câu thuộc 5/8 hoặc dùng làm hình "Washington" kèm nhãn ngày.

## 9. Còn mở
| Câu hỏi | Ai trả lời | Ghi chú |
|---|---|---|
| Năm câu ở mục 1 | owner | chặn việc tạo âm thanh và dựng |
| Nguồn của "Hà Nội, 1995" cho cuộc gặp McNamara và Giáp | trợ lý kiểm trước khi thêm vào thẻ (F-15) | nếu chưa kiểm được thì bỏ thẻ năm |
| Nhãn "không ai chụp ảnh đêm 4/8" trên màn đen | owner xem khi dựng thử SC-3 | thẻ ngắn hay không thẻ |
| Mức dB thật của từng tiếng | nghe thử khi dựng cảnh bằng `video-scene` | các số ở mục 5 là giá trị thử |
