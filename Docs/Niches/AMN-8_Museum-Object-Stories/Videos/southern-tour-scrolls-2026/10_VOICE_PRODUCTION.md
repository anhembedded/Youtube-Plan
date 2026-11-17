# 10 — Voice Production — Cuộn tranh Nam tuần, video dài 16:9 (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.3 (2026-11-17): rút gọn theo owner; giọng = giọng cũ của Short ([D-137](../../../../Decisions/D-137_amn8-long-video-voice-same-as-short.md)); sửa theo review độc lập (cơ chế khoảng lặng, bảng, số liệu) · 0.2 · 0.1 |
| Status | **Nháp để owner duyệt.** Cách đọc và cách tạo, kiểm, bàn giao giọng tiếng Việt của video dài. Chưa tạo giọng nào; tạo giọng và chi tiền là việc của owner. Căn cứ: kịch bản khóa [vi/S2_script_vi.md](vi/S2_script_vi.md) 1.4, [08](08_STORYBOARD.md), [09](09_AUDIO_DESIGN.md), [D-102](../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), [pack.json](../../pack.json) |

## At a glance
| | |
| :--- | :--- |
| Giọng | Giọng tổng hợp cũ của bản Short tiếng Việt (D-137). **"Giọng cũ" chưa được định nghĩa trong repo** (mục 1): owner ghi tên giọng, model, thông số một lần |
| Khối lượng | 32 đoạn, một đoạn mỗi cảnh; 1041 chữ, khoảng 4.700 ký tự |
| Ranh giới | Tài liệu này: **nói như thế nào**. Kịch bản: nói gì. 09: giọng với nhạc, SFX và các khoảng im lặng của hình. 08: giọng lúc nào, cùng hình nào. Mức nhạc và ducking không ở đây |
| Chờ | Owner ghi mục 1; owner đọc to bản khóa (D-055, chưa làm); mẫu thử ba cảnh |
| Tiếp theo | Mẫu thử → tạo 32 đoạn theo chương → kiểm → ghép và bàn giao → dựng nháp |

## 1. Giọng và hướng kể
- **Giọng:** giọng cũ của Short tiếng Việt (D-137). Repo chỉ ghi giọng là tổng hợp (owner xác nhận 2026-11-16; thẻ cuối `Giọng đọc: AI`); tên giọng, model, thông số của clip tiếng Việt **không ghi ở đâu** (chỉ bản tiếng Anh có: Nichalia Schwartz, Eleven v4, D-025; tên tệp `pvc_s50_sim75_v4`). **Owner điền một lần:** giọng ______; model ______; độ ổn định, độ giống, phong cách, tốc độ ______. Giữ cố định cả 32 đoạn. Bản tạo đầu tiên phải **nghe so với các clip Short** đã có (`vi/clips/short/scenes/`): đó là bằng chứng duy nhất của giọng.
- **Người kể (D-102):** người dẫn đường điềm tĩnh, tò mò, kiềm chế; không phải giáo sư hay người đọc tin; không lên giọng ở câu khẳng định. Chỗ nguồn im (`Các nguồn không nêu tên ông`) là sự dừng lại trung thực, không phải bí ẩn. Không kịch tính, không giọng ru: đó là ý của người soạn, owner gạch được (Assumption).
- **Tốc độ (Assumption):** mục tiêu khoảng 3,3 đến 3,4 chữ mỗi giây trong một đoạn. Cơ sở: 12 clip của Short cộng 163 giây cho 550 chữ, tức 3,37 (đã gồm các khoảng ngắt bên trong clip, trên một văn bản khác). 1.041 chữ ở tốc độ đó khoảng 5 phút; phần còn lại của 8:48 (ước tính, chưa đo) là khoảng nghỉ giữa cảnh và các đoạn hình ít lời hoặc im lặng.

| Chương (cảnh) | Giọng | Tốc độ và âm vực |
| :--- | :--- | :--- |
| 1 Kinh ngạc (`SC-1` đến `SC-5`) | Tò mò nhẹ, gần thì thầm ở câu hỏi đầu | Chậm; mở ra ở `mười bốn mét` |
| 2 Khám phá (`SC-6` đến `SC-14`) | Tự tin dẫn đường, đều như đi | Đều; chậm hẳn ở `SC-8`; thưa ở `SC-10` |
| 3 Nghi ngờ (`SC-15` đến `SC-23`) | Hạ xuống, kiềm chế, không cáo buộc | Chậm hơn, âm vực thấp |
| 4 Tái diễn giải (`SC-24` đến `SC-27`) | Nhận ra, sáng lên nhẹ rồi chắc | Nhịp ngắn khớp nhát cắt; chậm nhất của chương ở `SC-27` |
| 5 Vỡ ra (`SC-28` đến `SC-32`) | Suy ngẫm, ấm, mềm | Chậm dần tới `SC-32` |

## 2. Chú thích diễn xuất từng cảnh
Chỉ dẫn diễn xuất, không phải lời đọc. Mặc định **không dùng thẻ diễn xuất** của công cụ: ngắt bằng dấu câu và dòng trống; nếu bản tạo giọng cần thẻ, chỉ thêm ở bản tạo giọng và chạy `strip_voice_tags.py ... --check`. "Nghỉ" là chỗ ngắt **trong** đoạn; khoảng im lặng sau đoạn ở mục 4.

| Cảnh | Ý đồ và nhịp | Nhấn | Nghỉ |
| :--- | :--- | :--- | :--- |
| `SC-1` (8 chữ) | Mở bằng câu hỏi, gần như tự hỏi; tò mò nhẹ, chậm | `ai`, `lọng vàng` | 2 s sau câu |
| `SC-2` (21 chữ) | Dẫn mắt người xem qua từng vật; ấm, chậm, từng cụm | `lọng` | ngắt sau `cổng thành,` |
| `SC-3` (29 chữ) | Nêu nguồn của danh tính; điềm tĩnh, rõ chữ | `Khang Hy`; năm đọc chậm | nghỉ ngắn trước `dưới chiếc lọng ấy` |
| `SC-4` (17 chữ) | Chuyển quy mô: nhỏ rồi lớn; hạ ở `chi tiết nhỏ`, mở ra ở `mười bốn mét` | `mười bốn mét` | nghỉ dài sau câu hai (hình thước) |
| `SC-5` (19 chữ) | Lời hứa khám phá, chưa lộ luận điểm; nhẹ, tò mò, một hơi | `rất khác` | nghỉ ngắn cuối cảnh |
| `SC-6` (52 chữ) | Kể hành trình, nhịp đều như đi; đều, rõ | `bảy mươi hai ngày`, `hơn hai nghìn dặm` | ngắt mỗi dòng |
| `SC-7` (44 chữ) | Bối cảnh gọn, không giảng; trung tính, rõ nguồn | `người Mãn`, `truyền thống` | nghỉ ngắn giữa hai câu |
| `SC-8` (35 chữ) | Khoảnh khắc nghịch lý quy mô; chậm, hạ giọng, kiềm chế | `hai nghìn dặm`, `ba mươi dặm` | nghỉ trước `Từ Tế Nam tới Thái Sơn` |
| `SC-9` (38 chữ) | Mở cuộn, bắt đầu đi; nhẹ nhàng, không vội | `từ bên phải` | ngắt giữa ba câu |
| `SC-10` (39 chữ) | Trải nghiệm mở cuộn, để hình dẫn; thưa, gần như thì thầm | `đoạn lụa kế tiếp` | dòng thưa, nghỉ dài giữa dòng (cảnh ít lời; 09 giữ phần im lặng) |
| `SC-11` (7 chữ) | Một câu: ngọn núi hiện; ngạc nhiên rất nhẹ | `ngọn núi` | nghỉ sau |
| `SC-12` (51 chữ) | Giải nghĩa ngắn rồi nêu nguồn; điềm tĩnh | `phong thiện` rõ chữ | ngắt trước câu nêu nguồn |
| `SC-13` (23 chữ) | Liệt kê theo hình; nhịp khớp hình, từng cụm | `cổng nhiều lớp`, `chiếc bàn` | ngắt mỗi dòng |
| `SC-14` (30 chữ) | Bước ngoặt đầu tiên; hạ ở `một điều lạ`, câu hỏi lên nhẹ | `không thực hiện nghi lễ tế` | hơi chậm ở `không` (nhạc hạ là việc của 09) |
| `SC-15` (15 chữ) | Chuyển sang câu hỏi sâu hơn; chậm, rõ | `Ai đã vẽ` | nghỉ trước câu hỏi |
| `SC-16` (35 chữ) | Nêu người vẽ rồi cú vắng mặt; trung tính rồi hơi nặng | `không đi cùng đoàn xa giá` | nghỉ trước `Nhưng` |
| `SC-17` (42 chữ) | Hệ quả: cảnh là dựng lại; chậm, kiềm chế | `không phải`, `dựng lại` | ngắt giữa hai câu |
| `SC-18` (42 chữ) | Quy trình, từng bước; rõ, đều | `trình lên hoàng đế`, `chỉ khi nhà vua duyệt` | ngắt mỗi bước |
| `SC-19` (9 chữ) | Một câu độc lập, nói như một mình; thấp | `sau sự đồng ý` | nghỉ sau câu |
| `SC-20` (33 chữ) | Mở rộng: không phải một người; rõ nguồn, rồi hạ giọng | `một đội họa sư`; `các nguồn không nêu` | nghỉ trước `Tên của họ` |
| `SC-21` (20 chữ) | Suy ngẫm sau chuỗi bằng chứng; thấp, chậm | `dựng lại có kiểm soát` | nghỉ sau |
| `SC-22` (48 chữ) | Hỏi rồi nêu cách cất giữ; lên nhẹ ở câu hỏi, rồi thận trọng ở `Rất có thể` | `không được trưng bày`, `ít người` | ngắt mỗi câu |
| `SC-23` (18 chữ) | Nghịch lý: làm công phu mà không ai thấy; chậm, tiếc nhẹ, không bi lụy | `tám năm`, `ngoài tầm mắt` | nghỉ ngắn trước `lại` |
| `SC-24` (38 chữ) | Đổi chương: sang ba cuộn; sáng lên nhẹ ở `không nằm một mình` | `Metropolitan`, `Càn Long` | nghỉ ngắn sau câu một |
| `SC-25` (51 chữ) | Quan sát lọng cuộn thứ nhất; kể chậm từng chi tiết | `lại thấy một chiếc lọng vàng`; `Các nguồn không nêu tên ông` kiềm chế, không đoán | ngắt mỗi dòng |
| `SC-26` (47 chữ) | Khoảnh khắc nhận diện; nhịp ngắn khớp nhát cắt, rồi chắc | `Ta đã thấy cả ba ở Tế Nam` | nghỉ trước câu cuối |
| `SC-27` (43 chữ) | Motif thành luận điểm; từng dòng một hơi, chậm | `vẫn ở đó`; ba chỗ lọng | nghỉ giữa ba dòng lọng; chậm nhất của chương ở câu cuối |
| `SC-28` (51 chữ) | Nêu nguồn: Hearn; điềm tĩnh, rõ nguồn | `Maxwell Hearn`, `vua Trung Hoa lý tưởng` | ngắt giữa hai câu |
| `SC-29` (61 chữ) | Gom bằng chứng; chậm, ba nhịp | `hai nghìn dặm`, `ba mươi dặm`, `chiếc lọng`, `ngọn núi` | nghỉ giữa ba câu |
| `SC-30` (36 chữ) | Suy ngẫm, kết luận mềm; thấp, ấm | `muốn hậu thế nhớ` | nghỉ ngắn sau |
| `SC-31` (28 chữ) | Câu hỏi mở cho người xem; chậm, lên nhẹ cuối câu | `lịch sử đã diễn ra`, `được lựa chọn` | nghỉ 3 s sau |
| `SC-32` (11 chữ) | Câu cuối của cả phim; chậm nhất của phim, hạ xuống, không lên giọng hỏi | `bị bỏ lại`, `mép lụa` | để im sau câu (thẻ cuối hiện) |

## 3. Phát âm
Cách đọc là **đề xuất, phải nghe thử**; chốt một kiểu cho mỗi từ rồi dùng cho cả phim.

| Từ | Rủi ro | Cách xử lý |
| :--- | :--- | :--- |
| Khang Hy, Càn Long, Vương Huy, Từ Dương, Tế Nam, Thái Sơn, Đại Vận Hà, Hoàng Hà, Trường Giang | Sai thanh; `Tế` lẫn với `tế` (tế núi) | Thử riêng; thử cặp `Tế Nam` và `tế núi`; nếu sai, viết lại bằng chữ gần âm **chỉ trong bản tạo giọng** |
| phong thiện, người Mãn | Đọc lạ; mất dấu ngã ở `Mãn` | Thử; nếu sai, tách chữ |
| Metropolitan (`Mê-trô-pô-li-tần`, theo bảng tên của kịch bản), Humanities, Columbia, New York, Maxwell Hearn | Đọc kiểu Anh nặng hoặc Việt hóa gượng | Thử; chọn bản tự nhiên nhất; hỏi owner nếu không chắc |

## 4. Tạo giọng
- **Văn bản đưa vào công cụ:** đúng một đoạn của khối lời đọc cho mỗi cảnh, lấy từ [vi/S2_voice-text_vi.md](vi/S2_voice-text_vi.md) (chú thích ẩn `SC-n` đứng trước mỗi đoạn); giữ dấu ngắt dòng và dấu câu: chúng tạo các khoảng ngắt **bên trong** đoạn.
- **Một đoạn mỗi cảnh** (`SC-1` đến `SC-32`); không ghép hai cảnh vào một lần tạo. Tách một cảnh thành hai lần tạo chỉ khi giọng trôi (ghi lại).
- **Mẫu thử trước** ba cảnh khác nhau (`SC-1` câu hỏi, `SC-3` nguồn, `SC-14` bước ngoặt): owner chốt cách đọc tên và thông số, rồi mới tạo 29 đoạn còn lại, theo chương trong một phiên để giọng không trôi.
- **Hai đến ba bản mỗi đoạn**, chọn một: khoảng 9.400 đến 14.100 ký tự; số ký tự mỗi gói owner biết, chưa tra ở đây. **Không tạo trước khi owner duyệt chi tiền.**
- **Tệp:** bản thô giữ nguyên tên công cụ xuất ở `vi/clips/long/takes/`; bản chọn đổi đúng `SC-n.mp3` ở `vi/clips/long/scenes/`. Lời đổi thì mở khóa kịch bản (owner), rồi chỉ tạo lại đoạn có lời đổi.

### 4.1. Khoảng lặng: cách tạo ra (quan trọng)
`video-join-voice` **không thêm khoảng nghỉ trong đoạn**: nó chỉ chèn giữa các cảnh `scene_gap` 0,85 s, `before_last` 1,1 s (trước đoạn cuối), `lead` 0,15 s ở đầu và `end` 0,4 s ở cuối; clip không bị cắt hay sửa. `sentence_gap` (0,45 s) chỉ dùng ở `video-retime`. Vì vậy:
- **Khoảng ngắt giữa câu trong một cảnh** đến từ chính clip (dấu ngắt dòng và dấu câu trong văn bản đưa vào công cụ).
- **Khoảng im lặng dài sau một cảnh** là **tổng** thời gian không có giọng sau chữ cuối của cảnh đó, gồm cả `scene_gap` của gói. Muốn tổng T giây, cuối clip thêm im lặng (T − 0,85) giây bằng ffmpeg (ví dụ `-af apad=pad_dur=N`) và ghi lại; riêng trước đoạn cuối dùng `--before-last` (xem dưới).
- Mọi con số dưới đây là **giả thuyết cần thử trên bản dựng nháp** (09 mục D); các khoảng im lặng của **hình** (bóng tối ở `SC-22` và `SC-23`, cú lia `SC-10`) do 09 và 08 giữ, giọng không phải thêm im lặng.

| Chỗ | Tổng im lặng sau chữ cuối | Cách tạo |
| :--- | :--- | :--- |
| Sau `SC-1` | khoảng 2 s | thêm khoảng 1,15 s cuối clip `SC-1` |
| Sau `SC-4` | khoảng 6 s (hình thước) | thêm khoảng 5,15 s cuối clip `SC-4` |
| Sau `SC-30` | khoảng 1,5 s | thêm khoảng 0,65 s cuối clip `SC-30` |
| Giữa `SC-31` và `SC-32` | 3 s | `--before-last 3.0` cho `video-join-voice` **và cùng cờ** (`--scene-gap`, `--before-last`, `--lead`, `--end`) cho `video-subtitles --clips`, nếu không công cụ dừng |

## 5. Kiểm chất lượng
| Tầng | Ai | Kiểm gì và bằng gì |
| :--- | :--- | :--- |
| Máy | Trợ lý | **Độ dài từng clip** so với số chữ chia 3,37 (lệch quá khoảng 25% thì xem lại; chỉ clip, không tính khoảng nghỉ của phép ghép): `ffprobe -show_entries format=duration`. **Khoảng lặng:** `ffmpeg -i clip -af silencedetect=n=-35dB:d=0.3 -f null -` (ngưỡng −35 dB của gói). **Mức trung bình:** `ffmpeg -i clip -af volumedetect -f null -`; các clip cùng khoảng, không nhảy vọt. **Nhịp và hơi thở:** `video-pacing`. **Mép phụ đề:** `video-subtitles --clips` không còn ghi chú lệch. Trợ lý **không nghe giọng**, nên không đánh giá cảm xúc hay độ tự nhiên |
| Tai | Owner | Phát âm đúng và nhất quán, ngữ điệu và nhấn, cảm xúc theo chương, độ tự nhiên, nghe trên **loa điện thoại** |

Một clip không qua kiểm máy hoặc kiểm tai thì **tạo lại**, không sửa tay; ghi lý do. Cổng: (1) mẫu thử đạt; (2) từng chương: máy kiểm, owner nghe; (3) cả phim: ghép, nghe trọn một lượt, đo mức, owner duyệt; chỉ sau đó dựng nháp.

## 6. Bàn giao cho người dựng
| Hạng mục | Quy định |
| :--- | :--- |
| Đoạn | `SC-1.mp3` đến `SC-32.mp3` ở `vi/clips/long/scenes/`; MP3 44,1 kHz, một kênh, 128 kb/s (đo bằng ffprobe trên các clip Short tiếng Việt và tiếng Anh) |
| Dự án | Chưa có dự án dựng cho video dài (`produce/` chỉ có `VP-006_vi` và `VP-008_en`, cả hai là Short): tạo bằng `video-new` và đặt `inputs.voice`, `inputs.subtitles` trước khi ghép |
| Tệp ghép | `video-join-voice <dự án> --clips vi/clips/long/scenes`: WAV 44,1 kHz, 16 bit, một kênh, đặt cạnh tệp `inputs.voice` của dự án |
| Hậu kỳ | Giao **chưa xử lý** (không nén, cân bằng, khử ồn, đổi tốc độ hay cao độ); loudness −14 LUFS, đỉnh −2,0 dBTP xử lý ở bước dựng (gói AMN-8) |
| Kèm theo | SRT (`video-subtitles --clips`, cùng cờ khoảng nghỉ với phép ghép); bảng độ dài thật từng đoạn để đổi mốc ở 08 và 09 |
| Người dựng không | Đổi tốc độ, cao độ, cắt trong một đoạn hay thay đoạn mà không ghi lại |
| Khai báo | Thẻ cuối `Giọng đọc: AI` / `Narration: AI voice` vì giọng tổng hợp (D-018, D-048) |

## 7. Chưa chắc
- Tên giọng, model, thông số của clip tiếng Việt chưa ghi ở đâu: owner điền mục 1.
- Cách đọc ở mục 3 là đề xuất, chưa nghe thử; 3,37 chữ mỗi giây đo từ Short, không phải từ video này.
- Các khoảng im lặng ở 4.1 là giả thuyết; ba chỗ im lặng của hình do 09 giữ.
- Owner chưa đọc to bản khóa (D-055): câu nghe cứng có thể phải mở khóa kịch bản trước khi tạo giọng.
