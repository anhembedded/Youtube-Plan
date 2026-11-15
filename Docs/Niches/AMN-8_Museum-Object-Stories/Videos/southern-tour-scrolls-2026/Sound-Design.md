# Thiết kế âm thanh — cuộn tranh Nam tuần (`southern-tour-scrolls-2026`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-15) |
| Status | Draft — owner đọc và tạo các tiếng động mới (*"tui không ngại gen nhiều sound… mục tiêu như là 1 bộ phim chứ không phải 1 clip truyền thông tin"*, chat, 2026-11-15); nhạc nền chưa quyết (Q-029) |
| Lời đọc | [vi/S2_script_vi.md](vi/S2_script_vi.md) (bản 0.2): `SND-nn` ở cột hình trỏ vào bảng §4 |
| Quyết định liên quan | D-039 (tiếng động tạo bằng ElevenLabs), D-100 (âm thanh do owner tự tạo), D-104 (chưa quyết nhạc nền), D-107; thư viện [`Docs/Resources/Audio/SFX/README.md`](../../../../Resources/Audio/SFX/README.md) (`CH-11`) |

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Người xem thấy mình ở bên trong khoảnh khắc: nghe gió trên tường thành, vó ngựa qua cầu đá, lụa mở ra, mực mài, cửa kho khép lại; một bộ phim ngắn, không phải một đoạn đọc thông tin |
| Cách làm | Ba lớp: **nền** (không khí liên tục, nghe thấy khi tắt), **chi tiết** (tiếng gắn với cái đang nhìn thấy, mỗi chi tiết một lần), **điểm nhấn** (hiếm, đặt ở bản lề). Im lặng là một phần thiết kế: tắt hết ở các chỗ nguồn im và ở câu hỏi |
| Giữ | Giọng đọc luôn đi đầu (`CH-11`: tiếng động −15 đến −32 dB dưới giọng, chuẩn hóa theo giọng); tiếng đến trước hình 0,5 đến 1 giây (âm dẫn hình) ở các chuyển cảnh lớn |
| Không làm | Không âm thanh nào ngụ ý điều nguồn không nói (xem §3); không lời nói, không hát, không đám đông reo |
| Chờ | Owner tạo 13 tiếng động mới (§2); chọn nhạc nền (Q-029); nghe thử từng cảnh |

## 1. Đường cong cảm xúc
| Chặng (SC) | Cảm giác muốn tạo | Âm thanh chủ đạo |
| :--- | :--- | :--- |
| Bí ẩn (1 đến 5) | Tò mò, hơi nín thở | Gió thấp trên tường thành, tiếng vải lọng khẽ, vó ngựa chậm, tiếng người xa; một nền trầm rất nhẹ dưới câu hỏi |
| Quy mô (6 đến 8) | Choáng nhẹ trước kích thước, rồi xa cách | Lụa mở dài, nhịp tăng khi kéo lùi; rồi đổi sang tiếng phòng bảo tàng yên tĩnh (hiện tại) |
| Khoảng trống (9, 10) | Một câu hỏi không có lời đáp | Tiếng phòng, rồi một nền trầm dâng lên và cắt hẳn vào im lặng ở "gần như biến mất" |
| Chuyến đi 1689 (11 đến 16) | Hành trình, thời gian trôi | Nét bút vẽ đường trên bản đồ, tiếng gõ nhẹ ở từng thành phố, nước kênh xa; đến "Đây là một thông điệp" thì lặng |
| Đi dọc cuộn (17 đến 21) | Được dẫn đi, không gian mở dần | Lụa mở, rồi gió-vó ngựa-người xa ở tường thành, suối-làng ở giữa, gió núi và thông ở cuối; một tiếng chuông xa duy nhất |
| Sự thật lặng (22, 23) | Khựng lại | Tắt hết, chỉ còn tiếng phòng; câu hỏi "Ai đã tạo ra…" đứng trong yên lặng |
| Cách làm (26 đến 29) | Gần gũi, thủ công, rồi lạnh lẽo | Mài mực, bút trên lụa, giấy; rồi cửa kho gỗ nặng khép lại và tiếng vang dài |
| Người cháu (30 đến 32) | Thời gian lặp lại, rồi quay về hiện tại | Vó ngựa vang xa như hồi ức; tiếng phòng bảo tàng trở lại |
| Câu hỏi (33 đến 37) | Lắng, mở | Nền trầm (hoặc nhạc nếu duyệt) dâng nhẹ; im lặng ba giây sau câu hỏi; thẻ kết `SFX-05` và `SFX-07` (bắt buộc, `CH-11`) |

## 2. Tiếng động mới cần tạo (`SFX-34` đến `SFX-46`)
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

Dùng lại sẵn có: `SFX-01` (kéo lùi), `SFX-02` (điểm nhấn câu hỏi), `SFX-04` (đánh dấu), `SFX-05` và `SFX-07` (thẻ kết, bắt buộc), `SFX-25` (tiếng phòng yên tĩnh, hiện tại), `SFX-28` (giấy sột soạt).

## 3. Âm thanh không được dùng (vì ngụ ý điều nguồn không nói)
| Không dùng | Vì sao |
| :--- | :--- |
| Cồng chiêng, trống, tụng kinh hay nhạc nghi lễ ở núi Thái (SC-20 đến 23) | Nguồn nói Khang Hy không thực sự làm lễ tế (F-17): âm thanh nghi lễ sẽ nói điều ngược lại |
| Nhạc cung đình Trung Hoa giả, đàn nhị, sáo giả | Rập khuôn; nhạc nền chưa quyết (Q-029) |
| Đám đông reo hò, tiếng người nói, lời hô | Không có trong nguồn; cảnh dân chúng chỉ "đứng đợi" (F-42) |
| Tiếng ngựa phi nước đại, tiếng binh khí | Nguồn và ảnh chỉ cho thấy đoàn đi, không có đánh nhau |
| Chuông xoay Tây Tạng (`SFX-08`) | Không thuộc bối cảnh |

## 4. Bảng tín hiệu (`SND-nn`)
Trigger là cụm lời đọc (`at: {"say": …}` trong `scenes.json`, `docs/USAGE.md` mục `sfx` và `music`, VK-64). Mức là dB so với giọng.

| SND | SC | Tiếng | Trigger | Mức, thời lượng | Vai trò |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SND-01 | 1 | `SFX-34` nền gió tường thành, vào trước hình 1 s | đầu video | −30, loop, mờ vào 1,5 s | Đặt người xem vào không gian trước khi nói |
| SND-02 | 1 | `SFX-45` nền trầm rất nhẹ | "chiếc lọng vàng này" | −30, mờ vào dưới câu hỏi | Bí ẩn |
| SND-03 | 2 | `SFX-35` vó ngựa qua cầu đá | "cưỡi ngựa" | −26, một lần | Chi tiết gắn hình |
| SND-04 | 2 | `SFX-36` đám đông xa | "Dân chúng" | −32, loop, tới SC-5 | Chiều sâu của cảnh |
| SND-05 | 3 | `SFX-37` vải lọng lay | "chiếc lọng vàng" | −28, một lần | Nhấn đúng chi tiết |
| SND-06 | 4 | `SFX-04` tiếng thẻ nguồn | khi hiện thẻ nguồn | −22 | Chuyển |
| SND-07 | 6 | `SFX-01` kéo lùi, cùng nền trầm dâng | "không phải một bức tranh" | −19 | Cảm giác quy mô |
| SND-08 | 7 | `SFX-38` lụa mở | "cuộn lụa dài" | −22, 8 s | Cho thấy độ dài |
| SND-09 | 8 | `SFX-46` nét vẽ đường cong, rồi `SFX-25` tiếng phòng | "hơn mười nghìn cây số", rồi "Bảo tàng Metropolitan" | −28; −38 | Chuyển từ quá khứ sang hiện tại |
| SND-10 | 10 | `SFX-25` tiếng phòng, liên tục | đầu SC-10 | −38, loop | Phòng bảo tàng, hiện tại |
| SND-11 | 10 | `SFX-45` dâng rồi **cắt hẳn** | "gần như biến mất" | −26, dâng 3 s rồi tắt đột ngột; im 1 s | Khoảng trống của nguồn |
| SND-12 | 11 | `SFX-46` nét vẽ; `SFX-04` ở hai mốc | "năm một nghìn sáu trăm tám mươi chín"; mỗi mốc năm | −28; −22 | Thời gian trôi |
| SND-13 | 13 | `SFX-46` vẽ tuyến đường | "rời Bắc Kinh" | −28, theo nhịp vẽ | Hành trình |
| SND-14 | 13 | `SFX-04` ở mỗi thành phố; `SFX-44` nước xa làm nền | tên từng thành phố | −22; −32 | Nhịp bước qua các nơi |
| SND-15 | 16 | `SFX-45` ngắn rồi **lặng** | "Đây là một thông điệp" | −28; tắt hẳn 1 s sau câu | Nhấn câu then chốt |
| SND-16 | 17 | `SFX-38` lụa mở, gỗ lăn nhẹ | "mở cuộn tranh" | −22, 8 s | Mở đầu cuộc đi |
| SND-17 | 18 | `SFX-34` gió, `SFX-35` vó ngựa, `SFX-36` người xa | "tường thành Tế Nam hiện ra" | −30; −26; −32 | Quay lại không gian tường thành |
| SND-18 | 19 | `SFX-44` suối-làng làm nền, vó ngựa nhẹ lặp | "Làng mạc xuất hiện" | −30, loop | Làng, cầu |
| SND-19 | 19 | `SFX-42` gió núi dâng dần, thay nền trước | "núi bắt đầu hiện ra" | từ −38 lên −30 trong 6 s | Không gian mở ra |
| SND-20 | 20 | `SFX-42` giữ; không thêm tiếng nào | "Đó là núi Thái" | −30 | Rộng và tĩnh |
| SND-21 | 21 | `SFX-43` một tiếng chuông xa | "Những ngôi chùa" | −26, một lần duy nhất | Chi tiết gắn hình chùa |
| SND-22 | 21 | `SFX-36` đám đông xa rất khẽ | "một nhóm người" | −36 | Nhóm người ở chân núi |
| SND-23 | 22 | Tắt hết nền; chỉ `SFX-25` | "không thực sự thực hiện" | mờ ra 1 s; giữ im 2 s | Nguồn nói không tế: không có âm thanh nghi lễ |
| SND-24 | 23 | `SFX-02` rất khẽ sau câu hỏi, rồi lặng | "Ai đã tạo ra tất cả những hình ảnh này?" | −26; im 2 s trước và sau | Câu hỏi bản lề |
| SND-25 | 26 | `SFX-39` mài mực | "Công việc ấy" | −28, 6 s | Sự thủ công |
| SND-26 | 26 | `SFX-28` giấy | "bản nháp" | −26 | Bản nháp trình vua |
| SND-27 | 27, 28 | `SFX-40` bút trên lụa | "lụa" | −28, 6 s, kéo sang SC-28 | Bản chính |
| SND-28 | 29 | `SFX-41` cửa kho đóng, vang dài; rồi lặng | "Nó được cất trong một kho" | −24; im 3 s sau | Bộ tranh bị cất đi |
| SND-29 | 30 | `SFX-35` vó ngựa, nhỏ như vọng lại | "Hơn nửa thế kỷ sau" | −32, qua bộ lọc xa (mờ, thêm vang) | Thời gian lặp |
| SND-30 | 32 | `SFX-25` tiếng phòng trở lại | "Ngày nay" | −38 | Về hiện tại |
| SND-31 | 33 | Nền trầm (hoặc nhạc nếu duyệt) dâng rất nhẹ | "không chỉ ghi lại một chuyến đi" | từ −38 lên −30 | Cảm xúc dâng |
| SND-32 | 35 | `SFX-45` dưới các dòng cuối | "Mà khi ta hỏi" | −30 | Chờ câu hỏi |
| SND-33 | 36 | Lặng ba giây sau câu hỏi; rồi `SFX-02` một tiếng | hết câu hỏi | −24 | Câu hỏi mở (`CH-12`) |
| SND-34 | 37 | `SFX-05` thẻ hiện vật | khi thẻ hiện | −16 | Kết (`CH-9`) |
| SND-35 | 37 | `SFX-07` kết hồi tưởng | bốn giây cuối | −16, 4 s | Bắt buộc cuối mọi video AMN-8 |

## 5. Nhạc nền (chờ owner, Q-029)
| Lựa chọn | Mô tả | Khuyến nghị |
| :--- | :--- | :--- |
| M0 | Không nhạc: chỉ tiếng động như trên | Giữ làm mặc định nếu owner chưa quyết |
| M1 | Nhạc piano và cello kiểu phim tài liệu (`BGM-02` đến `BGM-05`, `-28 dB`) ở SC-17 đến 21 và SC-30 đến 36; tắt ở SC-1 đến 10 và SC-22, 23 | **Đề nghị**: trung tính, không rập khuôn phương Đông |
| M2 | Thêm `BGM-06` hoặc `BGM-07` (tứ tấu dây và sáo gỗ, "ancient temple sunset") ở đoạn đi dọc cuộn | Nghe thử trước; dễ nghe thành nhạc phương Đông giả |
| M3 | Owner tạo nhạc mới cho video này (D-100) | Làm sau, nếu M1 chưa đủ |

Nhạc theo cảnh khai trong `scenes.json` (`music: {id, below_db, fade}`), tự hạ dưới giọng (VK-64, D-103).

## 6. Kiểm
- Mỗi tiếng ở §4 ứng với một thứ đang thấy trên hình hoặc một chỗ lặng có chủ đích; không tiếng nào đứng độc lập.
- Nghe thử từng cảnh với giọng: không tiếng nào che giọng; bản nghe cuối do owner (tôi không nghe được).
- Chỉ đăng ký tiếng động mới sau khi file có thật; mọi file sinh từ ElevenLabs khi ghép bằng kit không giữ C2PA (`CH-9`).
