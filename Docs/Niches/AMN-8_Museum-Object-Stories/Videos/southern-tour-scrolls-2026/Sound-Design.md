# Thiết kế âm thanh — cuộn tranh Nam tuần (`southern-tour-scrolls-2026`)

| Field | Value |
| :--- | :--- |
| Version | 0.2 (2026-11-15): viết lại cho bản lời đọc 0.3 (38 cảnh, trục ba câu hỏi), thêm `SFX-47`, thêm cấu trúc nhạc · 0.1 (2026-11-15) |
| Status | Draft — owner đọc và tạo các tiếng động mới (*"tui không ngại gen nhiều sound… mục tiêu như là 1 bộ phim chứ không phải 1 clip truyền thông tin"*, chat, 2026-11-15); nhạc nền chưa quyết (Q-029) |
| Lời đọc | [vi/S2_script_vi.md](vi/S2_script_vi.md) (bản 0.3): `SND-nn` ở cột hình trỏ vào bảng §4 |
| Quyết định liên quan | D-039 (tiếng động tạo bằng ElevenLabs), D-100 (âm thanh do owner tự tạo), D-103 (nhạc nền của bộ công cụ), D-104 (chưa quyết nhạc nền), D-107; thư viện [`Docs/Resources/Audio/SFX/README.md`](../../../../Resources/Audio/SFX/README.md) (`CH-11`) |

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Người xem thấy mình ở bên trong khoảnh khắc: nghe gió trên tường thành, vó ngựa qua cầu đá, lụa mở ra, mực mài, cửa kho khép lại; một bộ phim ngắn, không phải một đoạn đọc thông tin |
| Ý tưởng xuyên suốt | **Ba câu hỏi, một âm.** Lời đọc đổi câu hỏi ba lần ("Ai đang đứng dưới chiếc lọng vàng?", "Ai đã tạo nên tất cả những hình ảnh này?", "Điều gì đã được đưa vào cuộn tranh?"). Mỗi lần, âm thanh làm cùng một việc: nền trầm `SFX-45` dâng lên, một tiếng `SFX-02`, rồi im lặng hai đến ba giây. Người nghe nhận ra mẫu ấy trước khi nhận ra mình đã nhận ra |
| Cách làm | Ba lớp: **nền** (không khí liên tục, nghe thấy khi tắt), **chi tiết** (tiếng gắn với cái đang nhìn thấy, mỗi chi tiết một lần), **điểm nhấn** (hiếm, đặt ở bản lề). Im lặng là một phần thiết kế: tắt hết ở các chỗ nguồn im, ở câu hỏi, và ở chữ "im lặng" |
| Giữ | Giọng đọc luôn đi đầu (`CH-11`: tiếng động −15 đến −32 dB dưới giọng, chuẩn hóa theo giọng); tiếng đến trước hình 0,5 đến 1 giây (âm dẫn hình) ở các chuyển cảnh lớn |
| Không làm | Không âm thanh nào ngụ ý điều nguồn không nói (§3); không lời nói, không hát, không đám đông reo |
| Chờ | Owner tạo 14 tiếng động mới (§2); chọn nhạc nền (Q-029, §5); nghe thử từng cảnh |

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
Owner tạo bằng ElevenLabs → Sound Effects (D-039, D-100): copy nguyên prompt, đặt thời lượng, tạo 2 hoặc 3 bản, chọn bằng tai, tên file đúng cột. Đã đăng ký trong [thư viện dùng chung](../../../../Resources/Audio/SFX/README.md) (trạng thái "chưa tạo").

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
| Cồng chiêng, trống, tụng kinh hay nhạc nghi lễ ở núi Thái (SC-21 đến 24) | Nguồn nói Khang Hy không thực sự làm lễ tế (F-17): âm thanh nghi lễ sẽ nói điều ngược lại |
| Nhạc cung đình Trung Hoa giả, đàn nhị, sáo giả | Rập khuôn; nhạc nền chưa quyết (Q-029) |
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
| SND-22 | 21 | `SFX-42` giữ; không thêm tiếng nào | "Đó là núi Thái" | −30 | Rộng và tĩnh |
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

## 5. Nhạc nền (chờ owner, Q-029)
Với một bộ phim suy tư, nhạc nền giúp nhiều hơn tiếng động: nó là chỗ cảm xúc dâng lên. Khuyến nghị: **M1**, và dùng nhạc như một nhân vật có lúc vào, lúc nín.

| Lựa chọn | Mô tả | Khuyến nghị |
| :--- | :--- | :--- |
| M0 | Không nhạc: chỉ tiếng động như trên | Giữ làm mặc định nếu owner chưa quyết |
| M1 | Piano và cello kiểu phim tài liệu (`BGM-02` đến `BGM-05`, −28 đến −30 dB), một chủ đề chậm, vào và ra như bảng dưới | **Đề nghị**: trung tính, không rập khuôn phương Đông |
| M2 | Thêm `BGM-06` hoặc `BGM-07` (tứ tấu dây và sáo gỗ, "ancient temple sunset") ở đoạn đi dọc cuộn | Nghe thử trước; dễ nghe thành nhạc phương Đông giả |
| M3 | Owner tạo nhạc mới cho video này (D-100) | Làm sau, nếu M1 chưa đủ |

**Cấu trúc nhạc theo cảnh (nếu chọn M1):**
| Đoạn (SC) | Nhạc | Lý do |
| :--- | :--- | :--- |
| 1 đến 16 | Không nhạc | Bí ẩn, quy mô và chuyến đi 1689 đứng bằng tiếng động; nhạc vào sớm làm cạn dữ liệu cảm xúc |
| 17 đến 22 | Vào ở "mở cuộn tranh": một nốt piano dài, rồi cello; dâng chậm theo cuộc đi dọc cuộn, đỉnh ở "núi Thái" | Cảm giác được dẫn đi |
| 23 đến 26 | Dừng hẳn | Nguồn nói không tế; câu hỏi thứ hai đứng trong im lặng |
| 27 đến 29 | Một nốt piano lẻ, thưa, chỉ dưới lụa và mực; dừng ở SC-29 | Thủ công, riêng tư |
| 30 | Không nhạc; tắt hết ở "trong im lặng" | Chữ "im lặng" phải im thật |
| 31 đến 33 | Piano trở lại rất nhẹ ở "Hơn nửa thế kỷ sau", dừng ở "Ngày nay" khi tiếng phòng trở về | Thời gian lặp, rồi hiện tại |
| 34 đến 36 | Dâng từ "Nhìn bề ngoài", đỉnh ở "những câu chuyện đã được lựa chọn", rồi **hạ xuống** còn một nốt dưới "Có lẽ vì thế" | Cảm xúc dâng rồi lắng để nghe câu hỏi |
| 37, 38 | Không nhạc tới sau "mép lụa" ba giây lặng; thẻ kết `SFX-05`, `SFX-07` | Câu hỏi mở; không kết luận bằng âm nhạc |

Nhạc theo cảnh khai trong `scenes.json` (`music: {id, below_db, fade}`), tự hạ dưới giọng (VK-64, D-103).

## 6. Kiểm
- Mỗi tiếng ở §4 ứng với một thứ đang thấy trên hình hoặc một chỗ lặng có chủ đích; không tiếng nào đứng độc lập.
- Nghe thử từng cảnh với giọng: không tiếng nào che giọng; bản nghe cuối do owner (tôi không nghe được).
- Chỉ đăng ký tiếng động mới sau khi file có thật; mọi file sinh từ ElevenLabs khi ghép bằng kit không giữ C2PA (`CH-9`).
