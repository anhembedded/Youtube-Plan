# Thiết kế âm thanh — cuộn tranh Nam tuần (`southern-tour-scrolls-2026`)

| Field | Value |
| :--- | :--- |
| Version | 0.5 (2026-11-17): chưa có tín hiệu `SND-nn` cho SC-39 đến SC-48 (cuộn bốn và sáu): TODO → thêm sau khi owner gạch kịch bản, rồi tạo `SFX` mới nếu cần · 0.4 (2026-11-15): `SFX-34` đến `SFX-46` đã có file · 0.3 (2026-11-15): nhạc nền và nhạc kết thúc bắt buộc (D-117), bảng nhạc theo cảnh · 0.2 (2026-11-15): viết lại cho bản lời đọc 0.3 (38 cảnh, trục ba câu hỏi), thêm `SFX-47`, thêm cấu trúc nhạc · 0.1 (2026-11-15) |
| Status | **LỖI THỜI từ 2026-11-17: viết cho kịch bản cũ (0.5); làm lại theo kịch bản 1.0.** Cũ: Draft — owner đọc và tạo các tiếng động mới (*"tui không ngại gen nhiều sound… mục tiêu như là 1 bộ phim chứ không phải 1 clip truyền thông tin"*, chat, 2026-11-15); nhạc nền bắt buộc, trợ lý đã chọn bài (D-117), owner nghe thử |
| Lời đọc | [vi/S2_script_vi.md](vi/S2_script_vi.md) (bản 0.3): `SND-nn` ở cột hình trỏ vào bảng §4 |
| Quyết định liên quan | D-117 (nhạc nền bắt buộc), D-039 (tiếng động tạo bằng ElevenLabs), D-100 (âm thanh do owner tự tạo), D-103 (nhạc nền của bộ công cụ), D-104 (chưa quyết nhạc nền), D-107; thư viện [`Docs/Resources/Audio/SFX/README.md`](../../../../Resources/Audio/SFX/README.md) (`CH-11`) |

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Người xem thấy mình ở bên trong khoảnh khắc: nghe gió trên tường thành, vó ngựa qua cầu đá, lụa mở ra, mực mài, cửa kho khép lại; một bộ phim ngắn, không phải một đoạn đọc thông tin |
| Ý tưởng xuyên suốt | **Ba câu hỏi, một âm.** Lời đọc đổi câu hỏi ba lần ("Ai đang đứng dưới chiếc lọng vàng?", "Ai đã tạo nên tất cả những hình ảnh này?", "Điều gì đã được đưa vào cuộn tranh?"). Mỗi lần, âm thanh làm cùng một việc: nền trầm `SFX-45` dâng lên, một tiếng `SFX-02`, rồi im lặng hai đến ba giây. Người nghe nhận ra mẫu ấy trước khi nhận ra mình đã nhận ra |
| Cách làm | Ba lớp: **nền** (không khí liên tục, nghe thấy khi tắt), **chi tiết** (tiếng gắn với cái đang nhìn thấy, mỗi chi tiết một lần), **điểm nhấn** (hiếm, đặt ở bản lề). Im lặng là một phần thiết kế: tắt hết ở các chỗ nguồn im, ở câu hỏi, và ở chữ "im lặng" |
| Giữ | Giọng đọc luôn đi đầu (`CH-11`: tiếng động −15 đến −32 dB dưới giọng, chuẩn hóa theo giọng); tiếng đến trước hình 0,5 đến 1 giây (âm dẫn hình) ở các chuyển cảnh lớn |
| Không làm | Không âm thanh nào ngụ ý điều nguồn không nói (§3); không lời nói, không hát, không đám đông reo |
| Chờ | `SFX-34` đến `SFX-47` đã có file (owner thêm 2026-11-15, nhiều take, chưa nghe chọn); nghe thử nhạc nền đã chọn (§5, D-117) và từng cảnh |

## 1. Đường cong cảm xúc
| Chặng (SC) | Cảm giác muốn tạo | Âm thanh chủ đạo |
| :--- | :--- | :--- |
| Bí ẩn (1 đến 5) | Tò mò, hơi nín thở | Gió thấp trên tường thành, vó ngựa chậm, người xa; ở "Mà là chiếc lọng vàng" mọi tiếng hạ xuống, chỉ còn tiếng vải lọng: âm thanh cũng bị kéo về một điểm |
| Quy mô (6 đến 8) | Choáng nhẹ trước kích thước | Nền trầm dâng ở "không chỉ nói về một chuyến đi"; lụa mở dài khi kéo lùi; ba tiếng đơn "lụa — mực — quyền lực" |
| Hiện tại và khoảng trống (9 đến 11) | Xa cách, rồi một câu không có lời đáp | Tiếng phòng bảo tàng yên tĩnh; nền trầm dâng và **cắt hẳn** ở "không để lại dấu vết nào"; "Chúng ta biết nó ở đâu hôm nay" nói trong tiếng phòng trơn |
| Chuyến đi 1689 (12 đến 16) | Hành trình, thời gian trôi | Nét bút vẽ đường trên bản đồ, tiếng gõ nhẹ ở từng thành phố, nước kênh xa; vó ngựa và nước dâng ở "một thế giới"; tới "thông điệp đó" thì lặng |
| Đi dọc cuộn (17 đến 22) | Được dẫn đi, không gian mở dần | Lụa mở; nhạc vào; tường thành; bước chân trên đường đất ở "đi dọc theo một con đường"; suối và làng; gió núi và thông dâng; một tiếng chuông xa duy nhất |
| Sự thật lặng (23 đến 24) | Khựng lại | Tắt hết, chỉ còn tiếng phòng; câu hỏi thứ hai đứng trong yên lặng |
| Cách làm (27 đến 29) | Gần gũi, thủ công | Mài mực, bút trên lụa, giấy |
| Bị cất đi (30) | Lạnh, rồi trống | Cửa kho gỗ nặng khép, vang dài; ở chữ "im lặng" mọi thứ tắt ba giây |
| Người cháu (31 đến 33) | Thời gian lặp lại, rồi quay về hiện tại | Vó ngựa vang xa như hồi ức; tiếng phòng bảo tàng trở lại |
| Suy tư và câu hỏi (34 đến 38) | Lắng, dâng, rồi mở | Nền trầm (hoặc nhạc nếu duyệt) dâng ở "câu chuyện đã được lựa chọn"; hạ xuống dưới câu hỏi; im lặng ba giây sau "mép lụa"; thẻ kết `SFX-05` và `SFX-07` (bắt buộc, `CH-11`) |

## 2. Tiếng động mới cần tạo (`SFX-34` đến `SFX-47`)
Owner tạo bằng ElevenLabs → Sound Effects (D-039, D-100): copy nguyên prompt, đặt thời lượng, tạo 2 hoặc 3 bản, chọn bằng tai, tên file đúng cột. Đã đăng ký trong [thư viện dùng chung](../../../../Resources/Audio/SFX/README.md): `SFX-34` đến `SFX-47` đã có file (bản chính là take thấp nhất, các take khác giữ để owner chọn bằng tai).

| ID | Khóa | Thời lượng | Prompt tiếng Anh (copy nguyên) | Mức |
| :--- | :--- | :--- | :--- | :--- |
| `SFX-34` | `wall_wind` | 20 s, loop | `Gentle steady wind passing over an old stone city wall at early morning, soft low whistle between crenellations, calm and wide, no birds, no voices, seamless loop` | −30 dB |
| `SFX-35` | `hooves_bridge` | 8 s | `A small group of horses walking slowly on packed earth and then crossing an arched stone bridge, hollow soft hoof clops, leather saddle and bridle creaks, quiet outdoor space, no voices, no music` | −26 dB |
| `SFX-36` | `crowd_far` | 15 s, loop | `Distant crowd of villagers waiting quietly outdoors, soft low murmur and shuffling feet, no intelligible words, no cheering, no music, calm and respectful, seamless loop` | −32 dB |
| `SFX-37` | `silk_flutter` | 4 s | `Large silk canopy fabric flapping gently in a light breeze, close microphone, soft rustle, no wind roar, no voices` | −28 dB |
| `SFX-38` | `scroll_unroll` | 8 s | `A very long silk handscroll being slowly unrolled across a wooden table, smooth soft fabric glide with faint wooden roller ticks, very quiet room, close and warm, no voices, no music` | −22 dB |
| `SFX-39` | `ink_grind` | 6 s | `An ink stick slowly ground on a stone inkstone with a little water, soft rhythmic scraping, quiet studio, close microphone, calm, no voices` | −28 dB |
| `SFX-40` | `brush_silk` | 6 s | `A soft brush gliding on silk with ink, slow deliberate strokes, close microphone, very quiet room, delicate and warm, no voices, no music` | −28 dB |
| `SFX-41` | `storeroom_door` | 6 s | `A heavy wooden storeroom door closing slowly in a large empty stone hall, long wood creak, latch click, then a long dry echo fading into silence, no voices, no music` | −24 dB |
| `SFX-42` | `mountain_wind` | 20 s, loop | `Steady wind over high rocky mountain slopes and pine trees, wide and calm, soft distant rushing, no birds, no voices, no music, seamless loop` | −30 dB |
| `SFX-43` | `bell_far` | 6 s | `A single distant bronze temple bell struck once in cold mountain air, long soft natural decay, no chanting, no gong ensemble, no music` | −26 dB |
| `SFX-44` | `stream_village` | 15 s, loop | `Gentle shallow stream flowing under a stone bridge with faint distant village ambience, calm, no voices, no music, seamless loop` | −30 dB |
| `SFX-45` | `drone_low` | 8 s | `Very low soft atmospheric drone with a slow swell and release, hollow and quiet, tense but gentle, no melody, no percussion, no voices` | −26 dB |
| `SFX-46` | `route_draw` | 4 s | `A fine pen slowly drawing a line across paper, delicate dry friction, close microphone, very quiet room, no voices, no music` | −28 dB |
| `SFX-47` | `footsteps_path` | 12 s, loop | `Slow steady footsteps of one person walking on a packed dirt path at dawn, soft and unhurried, quiet open air, faint distant wind, no voices, no music, seamless loop` | −30 dB |

Dùng lại sẵn có: `SFX-01` (kéo lùi), `SFX-02` (điểm nhấn câu hỏi), `SFX-04` (đánh dấu), `SFX-05` và `SFX-07` (thẻ kết, bắt buộc), `SFX-25` (tiếng phòng yên tĩnh, hiện tại), `SFX-28` (giấy sột soạt).

## 3. Âm thanh không được dùng (vì ngụ ý điều nguồn không nói)
| Không dùng | Vì sao |
| :--- | :--- |
| Cồng chiêng, trống, tụng kinh hay nhạc nghi lễ ở Thái Sơn (SC-21 đến 24) | Nguồn nói Khang Hy không thực sự làm lễ tế (F-17): âm thanh nghi lễ sẽ nói điều ngược lại |
| Nhạc cung đình Trung Hoa giả, đàn nhị, sáo giả | Rập khuôn; nhạc nền bắt buộc, trợ lý đã chọn bài (D-117), owner nghe thử |
| Đám đông reo hò, tiếng người nói, lời hô | Không có trong nguồn; cảnh dân chúng chỉ "đứng đợi" (F-42) |
| Tiếng ngựa phi nước đại, tiếng binh khí | Nguồn và ảnh chỉ cho thấy đoàn đi, không có đánh nhau |
| Chuông xoay Tây Tạng (`SFX-08`) | Không thuộc bối cảnh |

## 4. Bảng tín hiệu (`SND-nn`)
Trigger là cụm lời đọc (`at: {"say": …}` trong `scenes.json`, `docs/USAGE.md` mục `sfx` và `music`, VK-64). Mức là dB so với giọng.

| SND | SC | Tiếng | Trigger | Mức, thời lượng | Vai trò |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SND-01 | 1 | `SFX-34` nền gió tường thành, vào trước hình 1 s | đầu video | −30, loop, mờ vào 1,5 s | Đặt người xem vào không gian trước khi nói |
| SND-02 | 1 | `SFX-45` nền trầm rất nhẹ | "chiếc lọng vàng này" | −30, dâng dưới câu hỏi, rồi `SFX-02` một tiếng sau câu và im 2 s | Câu hỏi thứ nhất (mẫu "ba câu hỏi, một âm") |
| SND-03 | 2 | `SFX-35` vó ngựa qua cầu đá | "Không phải cổng thành" | −26, một lần | Chi tiết gắn hình |
| SND-04 | 2 | `SFX-36` đám đông xa | "đoàn tùy tùng" | −32, loop, tới SC-3 | Chiều sâu của cảnh |
| SND-05 | 3 | `SFX-37` vải lọng lay; mọi tiếng khác hạ thêm 8 dB | "chiếc lọng vàng" | −28, một lần | Âm thanh cũng bị kéo về một điểm |
| SND-06 | 4 | `SFX-04` tiếng thẻ nguồn | khi hiện thẻ nguồn | −22 | Chuyển |
| SND-07 | 6 | `SFX-45` dâng chậm | "không chỉ nói về một chuyến đi" | từ −38 lên −28 trong 5 s | Điều gì đó lớn hơn đang tới |
| SND-08 | 7 | `SFX-01` kéo lùi, rồi `SFX-38` lụa mở | "không phải là một bức tranh", rồi "cuộn lụa dài" | −19; −22, 8 s | Cảm giác quy mô và độ dài |
| SND-09 | 8 | Ba tiếng đơn: `SFX-37` (lụa), `SFX-39` (mực), `SFX-45` (quyền lực) | "bằng lụa", "bằng mực", "bằng quyền lực" | −28 mỗi tiếng, ngắn, mỗi tiếng một nhịp | Ba chữ, ba chất liệu; "quyền lực" là tiếng trầm, không có hình vật |
| SND-10 | 9 | `SFX-46` nét vẽ đường cong, rồi `SFX-25` tiếng phòng | "hơn mười nghìn cây số", rồi "Ngày nay" thứ hai ("Từ năm…") | −28; −38, loop từ đây tới SC-11 | Chuyển từ quá khứ sang hiện tại |
| SND-11 | 11 | `SFX-45` dâng rồi **cắt hẳn** | "không để lại dấu vết nào" | −26, dâng 3 s rồi tắt đột ngột; hai câu sau chỉ có tiếng phòng | Khoảng trống của nguồn |
| SND-12 | 12 | `SFX-46` nét vẽ; `SFX-04` ở mốc | "năm một nghìn sáu trăm tám mươi chín" | −28; −22 | Thời gian trôi |
| SND-13 | 13 | `SFX-46` vẽ tuyến đường | "rời Bắc Kinh" | −28, theo nhịp vẽ | Hành trình |
| SND-14 | 13 | `SFX-04` ở mỗi thành phố; `SFX-44` nước xa làm nền | tên từng thành phố và sông | −22; −32 | Nhịp bước qua các nơi |
| SND-15 | 14 | `SFX-35` vó ngựa và `SFX-44` nước dâng rồi tắt | "dưới vó ngựa, cánh buồm" | từ −36 lên −28 trong 3 s, tắt khi hết câu | Hình dung "cả một thế giới" bằng âm |
| SND-16 | 16 | `SFX-45` ngắn rồi **lặng** | "một thông điệp", rồi "thông điệp đó" | −28; tắt hẳn 1 s sau câu | Nhấn câu then chốt |
| SND-17 | 17 | `SFX-38` lụa mở, gỗ lăn nhẹ; **nhạc vào** nếu duyệt (§5) | "mở cuộn tranh" | −22, 8 s | Mở đầu cuộc đi |
| SND-18 | 18 | `SFX-34` gió, `SFX-35` vó ngựa, `SFX-36` người xa | "tường thành Tế Nam" | −30; −26; −32 | Quay lại không gian tường thành |
| SND-19 | 19 | `SFX-47` bước chân trên đường đất | "đi dọc theo một con đường" | −30, loop tới SC-20 | Hình ảnh thành tiếng: người xem tự bước đi |
| SND-20 | 20 | `SFX-44` suối-làng làm nền, thay `SFX-47` dần | "Làng mạc hiện ra" | −30, loop | Làng, cầu |
| SND-21 | 20 | `SFX-42` gió núi dâng dần, thay nền trước | "xuất hiện một ngọn núi" | từ −38 lên −30 trong 6 s | Không gian mở ra |
| SND-22 | 21 | `SFX-42` giữ; không thêm tiếng nào | "Đó là Thái Sơn" | −30 | Rộng và tĩnh |
| SND-23 | 22 | `SFX-43` một tiếng chuông xa | "Những ngôi chùa" | −26, một lần duy nhất | Chi tiết gắn hình chùa |
| SND-24 | 22 | `SFX-36` đám đông xa rất khẽ | "một nhóm người" | −36 | Nhóm người ở chân núi |
| SND-25 | 23 | Tắt hết nền, nhạc dừng; chỉ `SFX-25` | "không thực sự tiến hành" | mờ ra 1 s; giữ im 2 s | Nguồn nói không tế: không có âm thanh nghi lễ |
| SND-26 | 24 | `SFX-45` dâng dưới câu hỏi, rồi `SFX-02` rất khẽ, rồi lặng | "Ai đã tạo nên tất cả những hình ảnh này?" | −26; im 2 s trước và 2 s sau | Câu hỏi thứ hai (cùng mẫu với SND-02, SND-34) |
| SND-27 | 27 | `SFX-39` mài mực; `SFX-28` giấy ở "bản nháp" | "Công việc ấy"; "bản nháp" | −28, 6 s; −26 | Sự thủ công, bản nháp trình vua |
| SND-28 | 28 | `SFX-40` bút trên lụa | "lụa" | −28, 6 s, kéo sang SC-29 | Bản chính |
| SND-29 | 30 | `SFX-41` cửa kho đóng, vang dài; rồi **tắt mọi thứ** | "kho dành riêng cho bản đồ"; tắt ở "trong im lặng" | −24; im 3 s sau câu | Bộ tranh bị cất đi; chữ "im lặng" được đọc trong im lặng thật |
| SND-30 | 31 | `SFX-35` vó ngựa, nhỏ như vọng lại | "Hơn nửa thế kỷ sau" | −32, qua bộ lọc xa (mờ, thêm vang) | Thời gian lặp |
| SND-31 | 33 | `SFX-25` tiếng phòng trở lại | "Ngày nay" | −38 | Về hiện tại |
| SND-32 | 34 | Nền trầm (hoặc nhạc nếu duyệt) dâng rất nhẹ | "Nhìn bề ngoài" | từ −38 lên −30, dâng tới hết SC-35 | Cảm xúc dâng |
| SND-33 | 36 | Nền hạ còn −38; `SFX-45` dưới các dòng | "Có lẽ vì thế" | −30 | Chờ câu hỏi |
| SND-34 | 37 | Lặng ba giây sau câu hỏi; rồi `SFX-02` một tiếng | "bên ngoài mép lụa" | −24 | Câu hỏi thứ ba, mở (`CH-12`); cùng mẫu với SND-02 và SND-26 |
| SND-35 | 38 | `SFX-05` thẻ hiện vật | khi thẻ hiện | −16 | Kết (`CH-9`) |
| SND-36 | 38 | `SFX-07` kết hồi tưởng | bốn giây cuối | −16, 4 s | Bắt buộc cuối mọi video AMN-8 |

## 5. Nhạc nền và nhạc kết thúc (bắt buộc, [D-117](../../../../Decisions/D-117_amn8-southern-tour-background-music-required.md))
Owner (chat, 2026-11-15): *"phần nhạc nền là phải có nhé"*, và có nhạc kết thúc. Nhạc là chỗ cảm xúc dâng lên; dùng như một nhân vật có lúc vào, lúc nín. Nhạc chạy suốt phim, ngoại trừ các chỗ tắt có chủ ý ở bảng dưới (nguồn im, câu hỏi, chữ "im lặng"). Bài lấy từ [thư viện nhạc nền](../../../../Resources/Audio/BGM/README.md) (đã có file, trạng thái "Sẵn sàng"): `BGM-01` nền trầm không giai điệu; `BGM-02` đến `BGM-05` piano và cello, bốn lần thu khác nhau, mỗi bài 26 giây gốc và bản nối vòng 75 giây; không dùng `BGM-06`/`BGM-07` (sáo gỗ, dễ nghe như nhạc phương Đông giả). Trợ lý chọn bài theo mô tả, chưa nghe được: owner nghe thử rồi đổi.

**Quy tắc mix (BGM README mục 2):** −26 đến −32 dB dưới giọng, không trống, không tiết tấu mạnh, cắt dưới 50 Hz; nhạc hạ thêm 6 dB khi có tiếng động chi tiết đứng riêng (ví dụ cửa kho); giọng đọc đi đầu.

| Đoạn (SC) | Bài và mức | Vào, ra | Lý do |
| :--- | :--- | :--- | :--- |
| 1 đến 3 | `BGM-01`, −32 dB | vào cùng gió tường thành, mờ vào 2 s | Bí ẩn: một nền ấm không giai điệu, chưa có nhạc để "nhớ" |
| 4 đến 8 | `BGM-02`, −30 rồi −27 dB | giao nhau 3 s với `BGM-01` ở "hoàng đế Khang Hy"; đỉnh ở "bằng quyền lực" | Câu trả lời đầu tiên mở ra giai điệu; quy mô dâng |
| 9 đến 11 | `BGM-01`, −38 dB dưới tiếng phòng | mờ ra ở "Ngày nay"; **cắt hẳn** ở "không để lại dấu vết nào", im 3 s, rồi trở lại −40 dB ở "Chúng ta biết nó ở đâu hôm nay" | Hiện tại, rồi khoảng trống của nguồn |
| 12 đến 16 | `BGM-03`, −30 dB | vào ở "năm một nghìn sáu trăm tám mươi chín"; hạ còn −38 dB ở "Một học giả từng mô tả", tắt 1 s sau "thông điệp đó" | Hành trình; nhạc bước đều với nét bút trên bản đồ |
| 17 đến 22 | `BGM-04`, −30 dB, dâng tới −27 dB | vào ở "mở cuộn tranh", đỉnh ở "Đó là Thái Sơn", hạ ở "Những ngôi chùa" | Được dẫn đi dọc cuộn; không gian mở dần |
| 23 đến 24 | Không nhạc | tắt ở "không thực sự tiến hành" (SND-25) | Nguồn nói không tế: không âm thanh nghi lễ; câu hỏi thứ hai đứng trong im lặng |
| 25 đến 26 | `BGM-01`, −36 dB | vào ở "Theo bài viết trên Humanities" | Giọng điều tra: tò mò, không buồn |
| 27 đến 29 | `BGM-05`, −32 dB, thưa | vào ở "Công việc ấy", dừng ở cuối SC-29 | Thủ công, riêng tư (mài mực, bút trên lụa) |
| 30 | Không nhạc | tắt ở "trong im lặng", im 3 s | Chữ "im lặng" phải im thật (SND-29) |
| 31 đến 33 | `BGM-02`, −34 dB | vào rất nhẹ ở "Hơn nửa thế kỷ sau", hạ còn −40 dB ở "Ngày nay" (tiếng phòng trở lại) | Thời gian lặp, rồi hiện tại |
| 34 đến 36 | `BGM-03`, từ −34 lên −27 dB | vào ở "Nhìn bề ngoài"; **đỉnh ở "những câu chuyện đã được lựa chọn"**; hạ còn −38 dB dưới "Có lẽ vì thế" | Cảm xúc dâng rồi lắng để nghe câu hỏi |
| 37 | `BGM-03`, −38 dB, hạ dần | mờ ra hết trong câu hỏi cuối; im 3 s sau "mép lụa" | Câu hỏi mở: không kết luận bằng cao trào |

**Nhạc kết thúc theo ý owner (chat, 2026-11-16): vấn vương, lịch sử, kết không trọn (hợp âm treo, không giải quyết).** `SFX-05` và `SFX-07` bị owner chê nghe dở; thay bằng `BGM-12` (bản chính) hoặc `BGM-13` (bản thay), 30 giây do owner tạo, chạy qua cảnh cuối và thẻ kết, nhạc nền tắt dần cuối; owner nghe chọn bản. **Prompt đã dùng (Music):** *"Documentary end-title cue, slow and haunting: solo cello and sparse solo piano, a gentle rising two-note phrase that stops before it resolves, ends on an open suspended chord left hanging, faint plucked-string overtones, intimate stone-hall reverb, slow decay into silence. Historical, nostalgic, restrained; no percussion, no string ensemble, no synthesizer, no voices, no final resolving chord."* Ngoại lệ `CH-11` (hai tiếng kết bắt buộc) cho video này theo lời owner; ghi vào kênh nếu owner muốn áp cho mọi video.

**Nhạc kết thúc (tiêu chí có sẵn: BGM README mục 2.4, Outro README mục 2.2, `CH-9`, `CH-11`):**
1. Nhạc nền hạ dần để nhường trọn câu mời follow ("Follow để cùng khám phá hiện vật tiếp theo.") và thẻ bảo tàng hai lớp; không giữ nhạc đầy tới khi thẻ hiện.
2. Thẻ hiện vật hai lớp giữ 3 đến 4 giây (`CH-9`), cùng `SFX-05` rồi `SFX-07` (một nốt piano mềm và một hài âm cello xa, vang cho tới im; bắt buộc ở cuối mọi video AMN-8, `CH-11`). `SFX-07` chính là âm kết thúc của phim.
3. Không thêm bài nhạc thứ hai lên thẻ cuối; sau nốt cuối để tắt tự nhiên khoảng 1 giây rồi cắt.
4. Nhạc kết thúc dài hơn (một đoạn piano và cello giải quyết chậm, 20 đến 30 giây, nốt cuối tắt tự nhiên) chỉ làm nếu owner nghe `SFX-07` thấy chưa đủ cho phim dài: khi đó owner tạo một bài kết (D-100) hoặc nghe thử `BGM-11` (kết mở, đang chờ owner nghe chọn ở AMN-13).

**Dựng:** nhạc theo cảnh trong `scenes.json` (`music: {id, below_db, fade, from, until}`, VK-64, D-103, [USAGE](../../../../../tools/vidkit/docs/USAGE.md)); mỗi cảnh một bài, giao nhau bằng `fade`; tắt giữa cảnh bằng `until` neo vào cụm lời (`{"say": …}`). Bản nối vòng 75 giây dùng cho các đoạn dài hơn 26 giây.

**Phép đo:** video này có nhạc nền (D-117); ghi "có nhạc nền" vào `Results.md` khi so với các video không nhạc.

## 6. Kiểm
- Mỗi tiếng ở §4 ứng với một thứ đang thấy trên hình hoặc một chỗ lặng có chủ đích; không tiếng nào đứng độc lập.
- Nghe thử từng cảnh với giọng: không tiếng nào che giọng; bản nghe cuối do owner (tôi không nghe được).
- Chỉ đăng ký tiếng động mới sau khi file có thật; mọi file sinh từ ElevenLabs khi ghép bằng kit không giữ C2PA (`CH-9`).
