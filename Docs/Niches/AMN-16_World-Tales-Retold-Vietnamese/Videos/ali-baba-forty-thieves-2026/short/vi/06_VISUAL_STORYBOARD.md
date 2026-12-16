# 06 — Ali Baba Short · đủ 22 câu · Rev 3 — Sequential Comic Direction

- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026-trailer-cassim`).
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese · Profile A: Short 9:16 — Narrative Trailer.
- **Ngày sửa:** 2026-12-17.
- **Rev 3 để duyệt bố cục.** [Animatic 9:16 tắt tiếng](preview/rev3/Rev3-geometry-80s.mp4) · [32 trạng thái](preview/rev3/Rev3-states.jpg) · [Cue hình](preview/rev3/Rev3-layout-cues.json) · [Bộ prompt cho tranh còn thiếu](Image-Prompts-Rev3-Sequential.md).
- **Bản dựng gốc để đối chiếu:** [MP4 80,70 s](preview/ali-baba-full-22-lines.mp4) · [16 khung tổng quan](preview/comic-page-states-full.jpg) · [Đạo diễn âm thanh](06b_AUDIO_DESIGN.md).
- **Phạm vi khóa:** T01–T22 theo [05_SCRIPT](05_SCRIPT.md) v3.0; giữ nguyên 22 WAV, 73,76 s tổng WAV, 6,94 s khoảng trống timeline/đuôi giữ, tổng 80,70 s. Không tăng tốc giọng, không cắt câu, không thêm lời bình mới. Owner đã chọn trailer 60–90 s dẫn về Long Ali Baba; 80,70 s là ngoại lệ cụ thể so với mốc 30–45 s ở [bảng rule](../../../../Workflow/Bang-Rule-AMN16-van-tat.md), không tự đổi rule chung.
- **Trục đạo diễn:** [CH-8 §2a](../../../../Channel/Visual-Storytelling-Direction.md#2a-ngôn-ngữ-trang-truyện-và-thứ-tự-điểm-nhìn) và [The Ping · Pilot 01](../../../../../AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/dynamic-motion-comic/README.md) là tham chiếu ngôn ngữ panel, không kế thừa phong cách dạy học. Lời gốc [05_SCRIPT](05_SCRIPT.md), đo WAV [05b §5a](05b_VOICE_PRODUCTION.md#5a-đo-wav-và-đối-chiếu-scribe), chứng cứ truyện [SRC-638 và SRC-639](../../02_SOURCE_DOSSIER.md).
- **Trạng thái:** 🟡 **REWORK · đã dựng animatic kiểm bố cục.** Dùng nhận xét trên 16 khung làm đầu vào. Animatic dọc dùng tranh cũ nơi khớp động tác và có ô “chờ tranh” ở các vị trí thiếu. Đọc bố cục ở 540 × 960, 30 fps. Bản xuất mục tiêu 1080 × 1920, 30 fps còn mở. Nhận xét vòng trước và kết quả QG-7/HG-2 chỉ áp dụng phiên bản trước Rev 3. Audio, 22 WAV và mốc SFX hiện hành nằm ở [06b Rev 2](06b_AUDIO_DESIGN.md) để áp dụng khi dựng với tranh đã duyệt.

## 1. Review trực tiếp 16 khung Owner gửi — REWORK VISUAL GRAMMAR

Bản tổng quan hiện tại chưa đạt ngôn ngữ truyện tranh chuyển động. Tạo hình tranh dầu có chất riêng nhưng cách biên tập gần như một chuỗi ảnh nền 9:16 có khung vàng picture-in-picture, không phải các panel nối nhau kể chuyện.

| Bằng chứng trên 16 khung | Lỗi đạo diễn | Sửa trong Rev 3 |
| :--- | :--- | :--- |
| S01–S02: hình toàn thân đứng trước cửa, ô ngón tay và mặt đặt chồng lên nền không đổi | Hình phụ giống kính lúp; chưa có hành động rồi phản ứng, mặt/cửa/vàng không chia vai kể | Bố cục trang chia khu vực thật; mỗi ô là tranh diễn xuất độc lập, xuất theo thứ tự đọc. |
| S03–S04: Cassim đi bộ và đoàn la ở sau; ô đoàn la lại đè lên đoàn la | Lặp thông tin, chưa dùng quy mô để tạo trò đùa, không thấy tương phản hai anh em | Hard cut hồi tưởng hai anh em; reveal đoàn la bằng panel ngang toàn chiều rộng độc lập, cho scale đối lập. |
| S05–S06: Cassim nói, khe đá, nhưng chuyển động cửa chưa đọc rõ trong tổng quan | Thiếu grammar nguyên nhân → kết quả và đối chiếu lần gọi đúng/sai | Khóa cùng camera/pose trong cặp command + door-response; trạng thái kín → hé → mở rõ. |
| S07–S08: tay/bao vàng và mặt gọi cửa đặt nổi, khung vàng quanh nhân vật | Trang tranh không biến đổi theo câu chuyện, thành bức nền và ảnh thumbnail | Chia toàn trang: thao tác → chi tiết vật nặng → thành quả → lời gọi. Mỗi frame mới có cử chỉ mới. |
| S09–S11: gần như cùng góc mặt, cùng bàn tay ngửa, một dải đá chồng lên mặt | Không nhìn thấy chuyển biến tự tin → bối rối → bất lực. Nhịp hài do VO gánh toàn bộ | S09 đóng băng đúng frame trước; S10 ba pose thử sai khác biệt; S11 dành phần lớn trang cho đá trống. |
| S12–S15: cùng mặt/tay sát đá, ngựa rất nhỏ ở ô đè bên cạnh | Hồi hộp không được dẫn theo điểm nhìn; người xem khó thấy đối tượng đe dọa | Trang dọc chuyển từ Cassim sụp vai → tai lắng nghe → đoàn ngựa chiếm khung → trở về Cassim. |
| S16: hình Cassim thu nhỏ cạnh cửa nhà, nhiều chữ cuối | Cầu truyện chưa có hình ảnh riêng đủ mạnh; CTA cạnh tranh cảnh kết | Hard match cut hai ngưỡng cửa, hình sân nhà độc lập, CTA ngắn xuất hiện sau lời cuối. |

**Kết luận:** không sửa bằng cách làm viền dày hơn, tăng zoom hay thêm inset. Phải thiết kế từng trạng thái trang như một trang truyện có ngữ pháp thị giác, rồi render lại từ các panel độc lập. QG-7 hình hiện tại chưa đủ điều kiện duyệt. Chỉ nhận xét tổng quan tĩnh, chưa xem chuyển động/âm thanh của MP4.

## 2. Ngữ pháp truyện tranh chuyển động — bắt buộc cho lần dựng lại

**Triết lý:** Tranh diễn nghiêm túc, người kể bình luận hóm hỉnh. Ngôn ngữ hình ảnh tự kể được hành động, quan hệ và diễn biến; VO đem giọng kể, không phải giải thích từng tấm tranh. Bố cục thay đổi theo cảm xúc: kho báu hấp dẫn → kế hoạch quá đà → tự tin → sai mật khẩu → thất bại → nguy hiểm → cầu Long.

### 2a. Panel là đơn vị kể, không phải ô trang trí

- Một panel = một hành động/điểm nhìn/thông tin khác biệt, có tranh riêng. Không dùng crop nhỏ của ảnh đang hiện để lặp lại đúng người/vật trừ khi đó là chi tiết cần đọc mà bản chính chưa cho thấy; ưu tiên panel độc lập. Không lấy một pose mặt Cassim làm vật liệu cho mọi cảm xúc.
- **CẤM mặc định full-screen background + các hình chữ nhật nổi viền vàng.** Dùng panel liền kề, gutter tối rất mảnh, mép trang rõ; không viền kim loại trang trí, không khung UI. Một panel lồng chỉ dùng ngoại lệ nếu có dụng ý điểm nhìn đặc biệt và không đè mặt/tay.
- Panel kế tiếp có thể xuất hiện ở một vùng tối chừa sẵn; panel cũ thu **reflow bằng layout**, không kéo méo ảnh. Không ép tất cả shot dùng chung template. Full bleed là một nhịp có dụng ý (hook, freeze, reveal, cliffhanger), không phải nền để đặt inset.
- Thứ tự đọc tự nhiên từ trên xuống, trái sang phải trong cùng hàng. Panel mới chiếm tiêu điểm bằng vị trí, scale, ánh sáng/gesture; panel đã đọc tối nhẹ 10–15% nếu cần. Không reveal hình của hành động sau trước khi người xem đọc hành động trước.
- Mỗi trang bắt đầu một tiêu điểm chính; chỉ thêm panel khi có thông tin mới. 2 panel thường đủ, tối đa 3 panel trong nhịp montage khi đều đọc được; không đặt mất góc nhìn vì text.
- Giữ ít nhất một beat tĩnh sau reveal. Layout chuyển dứt trong 6–9 frame (~0,20–0,30 s ở 30 fps), không dùng zoom liên tục; freeze giữ nguyên hình từ câu gọi sai trong S08 qua S09. Không skeletal animation; sử dụng static drawing states, panel reveal, camera move có chủ ý, parallax hạn chế, object layers độc lập.

### 2b. Layout kit — tọa độ chuẩn hóa cho dựng

[Mẫu bố cục Owner gửi](preview/rev3/owner-layout-reference.png) minh họa ba dạng chính: toàn khung, panel tuần tự và montage.

Kích thước xuất 1080×1920; x/y dưới đây là phần trăm canvas, gốc trái trên. Các tọa độ là **mẫu chỉ đạo** để làm animatic, không phải vùng an toàn UI chính thức. Matte nền gần đen (#171612, tùy color grade), gutter tối 1–2% chiều ngang. Vùng hành động quan trọng ưu tiên x=8–80%, y=15–65%; subtitle độc lập ở khoảng y=66–74% (test điện thoại), không đè mắt/tay hoặc nội dung panel; CTA không xung đột với UI. Áp dụng quy tắc mới nhất trên main: bỏ nhãn AI thường trực, ghi AI ở mô tả và credits cuối theo [quy chuẩn sản xuất](../../../../Workflow/Production-Standard.md). Ảnh full bleed có thể trải toàn canvas nhưng chủ thể phải an toàn. Mọi panel artwork phải được thiết kế đúng hình dạng, không kéo giãn.

| Kiểu | Bố cục/đích (x,y,w,h %) | Dùng để kể |
| :--- | :--- | :--- |
| F · Full bleed | 0,0,100,100; giữ chủ thể trong vùng an toàn | Một hình đủ mạnh: mắc kẹt, cửa không đáp, reveal, ngưỡng cửa nhà. |
| V · Hai tầng | A trên 5,12,90,29; B dưới 5,42,90,22 | Hai hành động liên tiếp; B xuất sau A, thay vì ảnh B đè lên A. Có thể đảo độ cao theo tiêu điểm. |
| H · Hero + strip | A trên 5,12,90,37; B dưới 5,50,90,14 | Toàn cảnh lớn + insert độc lập (tay, bao, đồ vật); strip thấp vẫn đủ đọc trên mobile. |
| M · Montage | A trên 5,12,90,20; B dưới trái 5,33,44,31; C dưới phải 51,33,44,31 | Ba pose khác nhau theo nhịp thử sai; reveal A → B → C. Ưu tiên cỡ khung rõ hơn 3 hình bé, bỏ C nếu gây chật. |
| D · Hai không gian | A trên 5,12,90,23; B dưới 5,36,90,28 | Tương phản bên ngoài/bên trong; cho đoàn ngựa đủ lớn, Cassim tách biệt. Không picture-in-picture lên mặt. |

**Transition:** F → V/H là reframe hoặc thay panel có bản tranh phù hợp, không zoom ngược tự động. V/H/M/D → F khi có reveal hoặc thay điểm nhìn quan trọng. Panel mới có thể xuất hiện bằng clipping từ mép gutter hoặc hard cut; không dùng animation cho mọi từ.

### 2c. Cấu trúc 7 trang và cảm xúc

| Trang | Timecode | Logic hình ảnh | Layout chính |
| :--- | :--- | :--- | :--- |
| Trang 1 Mắc kẹt | 00:00–09,54 | Thấy cửa ngăn Cassim, vàng phía trong → tay thử khe → nét mặt quên. | F → V, hai tranh khác nhau; hook không title card. |
| Trang 2 Ông anh bá khí | 09,54–21,84 | Hai anh em tương phản → đoàn la/rương dài → Cassim hãnh diện. | F hai anh em → H/V → F toàn đoàn la cho punchline. |
| Trang 3 Cửa đáp | 21,84–32,23 | Cassim ra lệnh → vách hé đúng lúc → bước vào → cửa khóa. | V (command/response) → F inside, các state matched. |
| Trang 4 Tưởng đã giàu | 32,23–43,66 | Kéo bao thật nặng → bao chất đầy → gọi sai bằng pose tương ứng Trang 3. | H → V → F, trở về cặp command + cửa. |
| Trang 5 Cửa không đáp | 43,66–57,92 | Đứng hình → thử sai nhiều lần → cửa trơ ra → bàn tay bất lực. | F freeze → M montage → F bề mặt đá. |
| Trang 6 Vàng vô dụng | 57,92–70,30 | Cassim sụp vai → thấy vàng không còn quan trọng → lắng nghe → nguy hiểm ngoài vách. | F → V → F reaction → D/hard reveal đoàn ngựa. |
| Trang 7 Chưa thoát | 70,30–80,70 | Cassim trước cửa trong hang → match cut ngưỡng nhà Ali Baba → câu chuyện còn dang dở. | F → F; không giữ khung nhỏ Cassim trên cảnh nhà. |

## 3. Shot-by-shot — storyboard production Rev 3

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->

Giữ nguyên 16 shot / 22 WAV / 80,70 s. Dựng visual state bên trong shot, không cần mỗi state là một shot ID mới. Cue theo từ cần spot WAV, không tạo timecode giả. AX dưới đây là **panel asset request**, không phải asset đã tồn tại. Nếu VA cũ có đúng pose, camera, ratio thì có thể dùng; không cho asset sẵn có quyết định ngữ pháp. Các AX có thể gộp sheet để gen nếu bố cục/tỷ lệ đúng; không hy sinh độ đọc Full HD.

| Shot # | Beat và lời neo | Cửa sổ | Bố cục và diễn xuất | Tranh | Visual Purpose | Trang và chuyển động | Tư liệu | Ánh sáng và âm | Điểm cắt |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S01** | B01 · T01 · Cả kho vàng | 00:00.00 - 00:03.76 | Low-wide Cassim nhỏ giữa tường đá đồ sộ; cạnh đối diện có đống vàng đủ rõ, tay hướng khe, tư thế mắc kẹt | AX01 (VA-01 nếu đạt) | Nghịch lý từ hình đầu, không cần đọc chữ hook để hiểu | Trang 1 F; không đặt ô nổi. | Minh họa AI | Vàng ấm vs đá lạnh, room tone thấp; VO 0,08 | 00:03.76 |
| **S02** | B01 · T02–T03 | 00:03.76 - 00:09.54 | A extreme close bàn tay dò một đường khe; B 3/4 mặt chợt nhận ra quên, hạ mày, môi khép; không lặp toàn thân S01 | AX02A, AX02B | Hành động → phản ứng; một vấn đề nhỏ trước chướng ngại lớn | Trang 1 V; A ở trên theo T02, B ở dưới xuất tại T03 06,65. Giữ cả hai, không nền full-screen S01. | Minh họa AI | Gió J-cut 09,36; không lộ hạt vừng trước T08 | 00:09.54 |
| **S03** | B02 · T04 · Anh trai Ali Baba | 00:09.54 - 00:12.54 | Hai anh em chung khung; Ali Baba nâu thô, khiêm nhường, Cassim indigo giàu sang tự tin; silhouette/3/4 | AX03 (brothers frame mới nếu thiếu) | Quan hệ nhân vật và tương phản, không chỉ là thêm lời giới thiệu | Trang 2 F hard cut sáng hơn; đọc ngay trong 3s | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Bình minh, wind ngoài | 00:12.54 |
| **S04** | B02 · T05–T06 · Đoàn la / bá khí | 00:12.54 - 00:21.84 | A cận chồng rương/đai trên la; B toàn đoàn kéo dài qua đường núi, Cassim đi đầu; cuối T05 thấy quy mô thật; T06 giữ Cassim hãnh diện trong bức toàn | AX04A rương; AX04B caravan; AX04C tùy chọn pose tự hào | Reveal scale tạo hài, không đặt ảnh đoàn la lên chính đoàn la | Trang 2 H: A chiếm chính khi nói chuẩn bị; B reveal và mở thành F panorama được sáng tác dọc (đoàn theo đường chéo chiều sâu), xong trước T06 18,39. Giữ đến 21,84. | Minh họa AI | Móng/đai kết trước T06, không stinger | 00:21.84 |
| **S05** | B03 · T07–T08 · Vừng ơi mở ra | 00:21.84 - 00:27.63 | A Cassim dưới vách, tay ra lệnh, B khe đá kín từ góc detail matched; khe hé sáng thực sau khi hết lời | AX05A command; AX05B closed; AX05C opening matched | Cause → effect; cho người xem nhớ công thức thị giác để chờ lần sai | Trang 3 V, A xuất trước và B kín chỉ khi chuyển điểm nhìn; ở 27,33 B hé; tiếp tục mở đầu S06. Không chèn khe nhỏ vào mặt. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Cửa đúng 27,33 sau T08 hết 27,29 | 00:27.63 |
| **S06** | B03 · T09 · Vào hang, cửa đóng | 00:27.63 - 00:32.23 | Từ trong nhìn Cassim qua ngưỡng sáng rộng → chân/chân váy đã vào → đá khép với tư thế bước sâu hướng vàng | AX06A open threshold; AX06B walking inside; AX06C closed matched | Cho thấy ông tự bước vào và lối đi mất | Trang 3 F hoặc hai state nối nhau; dùng lớp đá độc lập hoặc static matched cut, không morph nhân vật. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Daylight tắt; đá chốt 31,64–32,45 | 00:32.23 |
| **S07** | B04 · T10 · Kéo vàng | 00:32.23 - 00:38.61 | A Cassim cúi cả thân kéo bao nặng, tay thật sự nắm vải; B cận vải căng/xu; C thành quả bao chất cạnh cửa, Cassim đứng thẳng phủi tay | AX07A pull; AX07B material; AX07C pile | Progress hành động, không chỉ ảnh ông đứng cạnh bao | Trang 4 H: A→B trong câu T10 rồi reset C gần cuối câu. Chỉ Foley khớp hành động. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Vàng ấm, bao nặng, không jackpot | 00:38.61 |
| **S08** | B04 · T11–T12 · Đăng xuất / Lúa mạch | 00:38.61 - 00:43.66 | C thành quả: ông phủi tay rồi quay cửa; thay sang cùng camera/pose ra lệnh với S05 (điều chỉnh phía trong và continuity) | AX07C, AX08 command wrong matched | Callback câu gọi đúng; kỳ vọng cửa sẽ đáp | Trang 4 V lúc T11 nếu cần; F command ở 41,74, đủ thấy Cassim và cửa kín. Lock frame qua S09. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Giọng tự tin, rút nhạc, im đúng hết T12 | 00:43.66 |
| **S09** | B05 · T13 · Không có gì xảy ra | 00:43.66 - 00:45.78 | Exact frame S08; đá vẫn kín, tư thế ra lệnh vẫn như đang chờ; không đổi sang góc mặt gần | AX08 reuse đúng chủ ý | Để người xem chờ và tự bật cười | Trang 5 F hold 43,66–44,48 im tuyệt đối, tiếp tục khung đến hết T13. Không thêm bất cứ panel/camera move. | Minh họa AI | Silence 0,82; T13 giọng trần | 00:45.78 |
| **S10** | B05 · T14–T15 · Thử các hạt / server từ chối | 00:45.78 - 00:54.02 | A ông cau mày thử lại, tay vẫn giơ nhưng thấp hơn; B đếm ngón tay/môi mấp máy; C cả hai bàn tay tì đá, vai gồng, bụng sát vách. Ba pose tách biệt, không dùng AX08 crop lặp. | AX10A/B/C | Thất bại tăng dần; đọc nỗ lực bằng hình, không cần UI meme | Trang 5 M: reveal A rồi B rồi C theo T14; nếu 3 panel chật, dùng V hai pose rồi F C. Đến T15 50,19 chuyển sang F đá chiếm ưu thế hoặc C với tối đa 1 ô đá; hold qua “từ chối”. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Room tone thấp, lời deadpan, không beep | 00:54.02 |
| **S11** | B05 · T16 · Quên mật khẩu | 00:54.02 - 00:57.92 | Cánh đá tuyệt đối trống, chiếm 80–90% hình; một bàn tay đã buông xuống ở mép dưới hoặc silhouette nhỏ ngước nhìn. Không dùng lại ảnh mặt S09 | AX11 blank slab + tiny hand | Hài bằng tỷ lệ: người vô dụng trước cánh cửa không có khóa | Trang 5 F, tĩnh thật trên punchline và 0,38s đuôi. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | VO trần; không stinger | 00:57.92 |
| **S12** | B06 · T17–T18 · Vàng vô dụng | 00:57.92 - 01:04.47 | A Cassim ngồi sụp vai ở chân đá, đầu cúi; B bao vàng lớn bỏ không trên sàn, ánh sáng tàn. Không dùng lại bàn tay nhặt vàng S07. | AX12A collapse; AX12B abandoned gold | Cùng đồ vật đổi ý nghĩa; mất tự tin → sợ | Trang 6 V: A trước, B sau 60,65; để B chiếm điểm nhìn hoặc F A cuối. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Tông lạnh hơn; nhạc trầm 58,26 | 01:04.47 |
| **S13** | B06 · T19 · Tiếng vó | 01:04.47 - 01:08.16 | Cận riêng tai/mắt Cassim nghiêng về khe, đầu quay, ngón tay đặt ngang đá, căng thẳng thật, khác các pose thử mật khẩu | AX13 listen | Nghe nguồn chưa thấy; suspense chủ quan | Trang 6 F, tĩnh, không chèn hình ngựa trước cue. | Minh họa AI | Vó lọc trầm 67,78 sau câu 0,11s | 01:08.16 |
| **S14** | B06 · T20 · Băng cướp trở về | 01:08.16 - 01:10.30 | Đoàn ngựa chiều sâu đường núi, bụi, silhouette rõ; người nghe trong hang nhỏ vừa đủ đọc hoặc bỏ khi không đủ chỗ | AX14 horses wide; AX13 hoặc AX14B inward silhouette | Reveal nguồn đe dọa có độ lớn, không một hình thumbnail | Trang 6 D: panel ngựa trên đủ rộng ngay 68,16, Cassim dưới. Dùng hard cut F ngựa nếu split làm mất quy mô. | Minh họa AI | Vó mở phổ, gió ngoài | 01:10.30 |
| **S15** | B07 · T21 · Vẫn sau cửa | 01:10.30 - 01:13.34 | Góc rộng thấp từ trong hang, Cassim đứng nhỏ, tay áp đá, toàn đá đen đè xuống. Khác góc cận tai S13, khác pose tự tin S08. | AX15 trapped wide | Vòng về hook nhưng tâm thế đã khác; không lộ kết cục | Trang 7 F hard cut, không giữ panel ngựa. Đuôi 0,24s. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Vó muffled fade 70,78, hang | 01:13.34 |
| **S16** | B07 · T22 · Rắc rối về tận cửa nhà | 01:13.34 - 01:20.70 | Đầu T22 tiếp AX15; match cut từ khe đá dọc sang đường khe cửa gỗ ở sân nhà đêm, có vài chum tối hoặc bóng người kín đáo, không lộ Morgiana/kết cục | AX15, AX16 courtyard | Từ cánh cửa này sang cánh cửa khác, câu hỏi tiếp nối Long | Trang 7 F → F ở 77,34 s, đầu cụm “về tận cửa nhà” (Scribe trên T22: “về” xấp xỉ 77,30 s, giữ cue HOUSE hiện hành); không panel Cassim nổi. 78,70–80,70 CTA ngắn “Nghe trọn truyện Ali Baba”, giữ cảnh nhà. | Minh họa AI · [Preview: Placeholder] trong một hoặc nhiều trạng thái | Ambience sân đêm ở match cut; nhạc fade | 01:20.70 |

**CR-04 · JUSTIFIED.** S06 đổi ba trạng thái qua ngưỡng tại 27,63 / 29,16 / 31,64. S07 chuyển từ kéo bao sang cận vật liệu tại 34,51 và bao đã chất tại 37,99. Không có lần giữ một hình hơn 4 s trong hai cửa sổ.

**CR-16 · JUSTIFIED.** Giữ 80,70 s và các cửa sổ shot dài; S04, S10, S12, S16 có state mới mang thông tin, không được tính PIP trang trí là thay bố cục. Freeze có chủ ý S09 không vi phạm nhịp vì là payoff. Kiểm 80,70 s có âm sau khi thay các ô chờ tranh.

## 4. Production plan — bổ sung artwork đúng mục đích, không thỏa hiệp chất lượng

- Mỗi AX là yêu cầu mới/đối chiếu với VA hiện có, không phải lệnh generate lại bừa toàn bộ. Ưu tiên khóa Cassim/Ali Baba, phục trang, trục vách đá, vị trí đống vàng, mảng sáng. Thủ lĩnh nếu hiện phải khác Cassim, không cùng turban/viền vàng.
- **Acting sheet Cassim bắt buộc**: confident command (AX05/08 matched); puzzled retry (AX10A); count fingers (AX10B); strain both palms (AX10C); defeated seated (AX12A); hears sound (AX13); trapped standing wide (AX15). Mỗi pose phải có silhouette/thân người/tay khác biệt, không chỉ đổi miệng hoặc crop.
- **Door continuity sheet bắt buộc**: closed → first slit → open → closing → closed; state đúng trục và tách vật thể nếu dựng. Cửa không sáng phép thuật. S08–09 reuse chính xác frame AX08 để tạo gag (ngoại lệ reuse có chủ ý).
- **Artwork theo panel:** F = gen 9:16 hoặc đủ overscan để recompose; H/V/D strip = artwork landscape rộng theo kích thước vùng cụ thể; M nhỏ = tạo crop riêng không cắt diễn xuất. Contact sheet trước đây có tile ngang, không được ép dọc. Panel phải đủ độ phân giải thực ở kích thước xuất. Không chỉ tái crop một bộ full-frame vertical 16 ảnh.
- Animatic 7 trang đã có. Duyệt thứ tự đọc khi tắt tiếng ở Trang 2 reveal đoàn la, Trang 3 cửa đáp, Trang 5 thử sai, Trang 6 lộ ngựa và Trang 7 nối hai ngưỡng. Bổ sung tranh còn thiếu sau khi duyệt geometry rồi dựng 1080×1920. Giữ timeline sản xuất Rev 2 làm mốc đối chiếu.
- Giữ 06b Rev 2 và nguyên 22 WAV, không thay timing. Kiểm cửa đáp 27,33, silence 43,66–44,48, vó 67,78 → reveal 68,16 theo cue. File audio không yêu cầu sửa ở pass ngôn ngữ hình ảnh này.

## 5. Quality Gate — đánh giá lại từ hình, không từ checklist kỹ thuật

| Gate | Điều kiện PASS (chưa kiểm render) |
| :--- | :--- |
| G-VIS-01 · Silent read | Không nghe tiếng vẫn thấy vàng/cửa; hai anh em khác nhau; đoàn la quy mô lớn; command/response; cửa không mở lần sai; thái độ chuyển tự tin → bất lực; ngựa là đe dọa; nhà là câu chuyện tiếp. |
| G-VIS-02 · Page grammar | Panel không còn PIP viền vàng trên ảnh nền; có F, V/H, M hoặc D theo ý đồ; mỗi trang có thứ tự đọc; cắt có lý do; không ô trang trí/lặp ảnh. |
| G-VIS-03 · Acting | AX05/08 là callback có chủ ý; AX10A/B/C, AX12, AX13, AX15 khác pose; không dùng một mặt Cassim xuyên S09–15. |
| G-VIS-04 · Mobile | Từng panel đọc ở 540×960 rồi 1080×1920; không đè mắt/tay/khe đá; subtitle 2 dòng, UI safe test; không chữ AI trong artwork. |
| G-VIS-05 · Audio sync | Giữ 22/22 WAV, các cue 06b Rev 2, nghe trên loa điện thoại. CTA 2s sau T22, không fake link. |
| G-VIS-06 · Technical | 80,70s, 2421 frame ở 30fps; kiểm continuity, no skeletal animation, không biến dạng/flash; Vidkit lint, independent reviewer, QG-7 và Owner duyệt sau render. |

**Changelog Rev 3:** thay chỉ đạo insert trên nền bằng sequential panels thực; thiết kế 7 trang, 5 layout có tọa độ; diễn xuất/door state riêng; yêu cầu AX theo shot; chỉ đạo montage/reveal/match cut và dry-run không tiếng. Giữ lời, WAV, thời lượng và 06b Rev 2. Đã xuất animatic geometry tắt tiếng. Các AX còn thiếu và dựng bản Full HD có âm tiếp tục ở vòng sau.
