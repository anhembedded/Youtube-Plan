# S-2 — Kịch bản tiếng Anh 3 hồi và thử nghiệm giọng đọc cho video pilot (vụ Bạch Ngân 2021)

> **Phiên bản 2 (2026-11-02).** Bản 1 viết cho vụ Ngao Thái đã bỏ ([D-004](../../../../Decisions/D-004_choose-new-pilot-case.md)). Bản này viết lại từ đầu cho vụ được duyệt ở [D-005](../../../../Decisions/D-005_approve-baiyin-race-as-pilot.md), chỉ dùng các dòng dữ kiện F-15 đến F-51 của [S-1 v3](S1_baiyin-fact-freeze.md). Mọi mốc giờ, con số và chi tiết trong kịch bản truy được về một dòng F-nn ở §3.

- **Linked risk:** R-1 (nội dung tái sử dụng), R-6 (nhãn nội dung AI), TR-09 (giọng đọc đơn điệu), A1 (giá trị chuyển hóa)
- **Question:** Kịch bản viết mới theo góc "chuỗi cảnh báo bị bỏ qua" có đủ dài, đủ nguồn và an toàn về từ ngữ để làm video pilot không, và giọng AI có đọc nổi nó không?
- **Success rule:** kịch bản 3 hồi, mỗi dữ kiện có F-nn; 30 giây đầu không có từ cấm của LEX-1..5; không tên người; không nhắc "mưa đá" hay "thời tiết cực đoan" như sự thật. Phần giọng đọc: **owner** tạo file audio thật, đo LUFS và nghe thử (làm ở EPIC-001C4).
- **Failure rule:** nếu owner nghe thấy giọng đọc đơn điệu hoặc phải sửa quá nửa số câu → viết lại câu ngắn hơn và thêm điểm ngắt, rồi thu lại.
- **Timebox:** phần viết kịch bản trong buổi 2026-11-02; phần giọng đọc chưa tính giờ, vì cần owner.
- **Thuộc Task:** [EPIC-001C2](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C2_pilot-script-voice.md) | **Gate:** De-risk (Gate 3)

---

## 1. Cấu trúc

- **Góc nhìn riêng (đề xuất ở S-1 v3 §4, chưa được owner duyệt):** không kể lại thuần diễn biến như các video đã có, mà kể theo **chuỗi cảnh báo và quyết định bị bỏ qua**, rồi để người xem tự rút ra câu hỏi cho chính mình.
- **Tiêu đề dự kiến:** *Three Warnings, One Checkpoint: The Gansu Mountain Race of 2021*
- **Độ dài:** số từ đếm trên văn bản ở §4. Thời lượng phát thanh chỉ là ước tính (tốc độ đọc giả định 145 từ/phút), không phải số đo.
- **Cấu trúc thực tế và nhãn "3 hồi" (rà soát 2026-11-03):** kịch bản gồm cold open, Act 1 đến Act 4, một đoạn Interlude và phần kết, tức không phải ba hồi. Có thể gom về ba chức năng: *thiết lập* (cold open, Act 1), *leo thang* (Act 2, Interlude, Act 3) và *giải quyết* (Act 4, kết); cách gọi "3 hồi" ở các tài liệu khác chỉ là quy ước biên kịch, **không phải yêu cầu của YouTube và chưa có bằng chứng** là nó giữ chân tốt hơn các cách khác. Cấu trúc theo dòng thời gian rồi phân tích nguyên nhân là cách hợp với phim tài liệu về thảm họa. Cách đúng duy nhất để biết là xem biểu đồ giữ chân (Audience retention) của video thật và sửa từng thứ một.
- **Hook và mức đặt cược:** câu nêu hậu quả ("twenty-one of those runners would not come home") rơi ở khoảng **giây 41** (100 từ ở tốc độ giả định 145 từ/phút), sau mốc 30 giây. Lý do: ta tránh từ khóa nhạy cảm trong 30 giây đầu. Đây là một **đánh đổi chưa được quyết** giữa giữ chân và phòng ngừa quảng cáo (Q-014); cơ sở của quy tắc 30 giây cũng chưa có nguồn (xem [Chính sách YouTube §6.1](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)).
- **Các kỹ thuật khác (đề xuất của trợ lý, chưa kiểm chứng, đều cần thử một thứ một lần):** vòng mở (hứa trả lời sau, kịch bản đã dùng ở "We will come back to it"); chương và mốc thời gian trong mô tả; hook lại ở những chỗ đồ thị giữ chân tụt; đổi hình ảnh đều đặn; và quan trọng hơn hook là **tiêu đề và hình thu nhỏ**, vì chỉ số Intro của YouTube phản ánh việc nội dung có khớp kỳ vọng từ chúng không (SRC-56). Cả hai chưa được thiết kế.
- **Quy tắc từ ngữ:** theo bảng LEX-1..5 ([Chính sách YouTube §6](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)). Không tên người. Không lời nói hay suy nghĩ của người đã mất (S-1 v3 §3).

---

## 2. Toàn văn kịch bản

### ACT 0 — Cold open

*(Hình: bản đồ 3D bay từ trên cao xuống khu thắng cảnh. Âm thanh: gió nhẹ, nhịp đều.)*

On the morning of May twenty-second, twenty twenty-one, one hundred and seventy-two runners crossed a start line in the mountains of Gansu, in northwest China.

The race was one hundred kilometres long. It began at nine in the morning.

But the story of this race does not begin at nine.

It begins the evening before, at sixteen forty-nine, when a local weather station sent a special bulletin to the organisers. Five hours later, a city weather station issued a wind warning. Twenty-six minutes after that, the county issued another.

Three alerts. All of them reached the people running this race.

And yet, by noon the next day, twenty-one of those runners would not come home.

This is the story of those warnings... and of one checkpoint, high on the route, that had no supply point and almost no one to help.

Stay with it to the end. Because the question at the heart of this story is not "what happened". It is "who could have stopped it, and when".

### ACT 1 — The race, and the people behind it

*(Hình: preset CAM-1 rồi CAM-2 theo hồ sơ S-3. Đồ họa mặt cắt độ cao.)*

The race was held in the Yellow River Stone Forest scenic area, in Jingtai County, in the city of Baiyin.

It is worth understanding who stood behind it, because that is where the story ends up.

On paper, the race had several layers. The city's party committee and government were the host. The city sports bureau and the county government took charge of it. The scenic area's management office carried it out on the ground. And the day-to-day operator was a private sports and culture company.

Hold on to that list. When the investigators later asked who was responsible, it would be a long answer.

Across three events, nearly two thousand people took part. In the one-hundred-kilometre race, one hundred and eighty-seven people signed up, and one hundred and seventy-two started.

The official course measured just over ninety-six kilometres. It began at fifteen hundred and ninety-five metres above sea level, passed through nine checkpoints, and finished in a square at thirteen hundred and fifty-eight metres.

Most of the route was not remarkable. But one stretch was.

Between the second and the fourth checkpoint, the course ran fourteen kilometres, and its highest point reached twenty-two hundred and thirty metres. The second checkpoint sat at about thirteen hundred metres. The third, in the middle of that stretch, stood at twenty-two hundred.

So the runners had to climb nearly a kilometre in altitude between two checkpoints. And checkpoint three, at the top, was the only one on the whole route with no supply point.

Remember that number: fourteen kilometres. We will come back to it.

### ACT 2 — The warnings, and the afternoon

*(Hình: dòng thời gian trên màn hình, từng mốc hiện lên theo lời kể. Preset CAM-3 ở đoạn CP2 đến CP4.)*

Let us return to the warnings.

The first was a special bulletin from a county weather station. The second and third were wind warnings, and both were the lowest level in the system, a blue alert. That matters. Nobody was told that a disaster was coming.

But an official investigation, published afterwards, found a clear problem. The organisers had received the weather warnings and had no effective response.

And the rules of the race made it worse. Windproof and warm clothing were not on the mandatory gear list, even though this was a high-altitude race. Most runners wore short sleeves and shorts. Most carried nothing to keep warm.

Think about what that means. The people who knew the forecast were not on the mountain. The people on the mountain had been given no reason to carry anything for it.

At nine, the race began. At about ten-thirty, it began to rain.

The temperature fell by four to eight degrees. The strongest rain came between eleven and twelve. On the higher stretch, the wind averaged force six to seven, with gusts of force eight to nine. And the report notes that the felt temperature, with wind and rain on wet skin, dropped to between minus five and minus three degrees Celsius around noon.

Here, the report is careful. It does not call this extreme weather. It says the weather did not meet the standard for an extreme weather event... but that it had a major impact on a race like this one.

That is the point of this story. Not a rare storm, but ordinary mountain weather meeting a race that was not ready for it.

Between ten and just after eleven, all one hundred and seventy-two runners passed the first checkpoint. Then, between ten forty-two and eleven forty-six, one hundred and thirty-one of them passed the second, and turned onto that fourteen-kilometre stretch.

One hundred and thirty-one people. Fourteen kilometres. Rain, wind, and thin clothing. And no supply point at the top.

At eleven fifty, a runner's GPS sent a call for help. Nobody answered.

At twelve seventeen, the organisers began to receive calls for help. At twelve thirty, a photograph appeared of ten people huddled together to keep warm. At twelve fifty-six, the county emergency line received a call from a runner.

So by one in the afternoon, the organisers knew. The police knew. A photograph of runners huddling together for warmth was already out.

Around ten past one, a volunteer rescuer lost body heat on the mountain, and was himself rescued by someone else. Think about that for a moment. Even the people sent to help were now in danger.

At about two o'clock, many runners began to quit. The race was disrupted. But no announcement was ever made to stop it.

From two twenty-seven until sixteen eighteen, only four runners passed checkpoint three.

Four runners, in nearly two hours, where earlier the stream of runners had been continuous.

*(Âm thanh: ngắt một nhịp, im lặng khoảng hai giây.)*

### INTERLUDE — Stop the clock at one o'clock

*(Hình: đồng hồ dừng ở 13:00, danh sách chữ trắng hiện từng dòng trên nền bản đồ.)*

Let us stop the clock at one in the afternoon, and list what was known.

A runner's GPS had sent a call for help more than an hour earlier. The organisers had been receiving calls for forty minutes. The county emergency line had taken a call. A photograph of ten people huddled together was online. Rain had been falling for two and a half hours.

Near the third checkpoint, the air temperature was about four degrees Celsius. And remember, the report separates two numbers: the air temperature, and the felt temperature, which takes wind and rain on wet skin into account. Around noon, between the second and third checkpoints, that felt temperature had fallen to between minus five and minus three.

On the lower part of the course, the wind averaged force four to six, gusting to seven or eight. Higher up, it was stronger, as we heard. The strongest rain fell between eleven and noon, and one station recorded seven point two millimetres. Along the high stretch, between three and five millimetres had fallen in total.

None of those numbers sounds like a disaster. A cold, wet, windy day.

And that is exactly what makes this story hard to forget. Every single piece of information on that list was already available at one o'clock. The race was not stopped at one o'clock. It was not stopped at two. The report says: not in time.

What would you have needed to see, to stop it?


### ACT 3 — The search

*(Hình: bản đồ, các mũi tên cứu hộ. Không ảnh người thật.)*

At about three-ten in the afternoon, a local resident reported that two runners had collapsed. At fifteen thirty-four, firefighters set out.

Around the same time, the people in charge were looking for something that could fly.

At sixteen twenty-three, the county party secretary asked for a helicopter. But the helicopter that would normally be available had been sent to an earthquake zone in a neighbouring province. At sixteen fifty, the province arranged a military helicopter... but the weather did not allow it to fly.

So the first help came on foot.

Around five o'clock, the county party secretary himself led nine villagers up toward the third checkpoint, carrying warm clothing. With firefighters, they found three runners about a kilometre from the checkpoint.

By seven in the evening, one hundred and thirty-nine people were safe, and thirty-three were out of contact. At nine twenty-six, firefighters rescued four people near the third checkpoint: three had not survived, and one was injured. At ten twenty, the provincial leaders arrived and set up a command post on site.

The search lasted through the night. At one-thirty in the morning, four more runners were found between the second and third checkpoints. They had not survived. Around two-thirty, an injured runner was found, leaving one person still missing.

Army helicopters began to fly at about six, and flew twelve sorties. At nine ten, the last missing runner was found. At noon, the rescue was declared over.

More than sixteen hundred people had taken part, with more than two hundred vehicles and nine thousand pieces of equipment.

In the end, of the one hundred and seventy-two who started, one hundred and fifty-one were safe or brought back. Twenty-one did not survive, and eight were injured. The report says several of them succumbed to hypothermia, in thin clothes, against wind and rain.

### ACT 4 — What the report found

*(Hình: bản đồ và danh sách chữ trắng trên nền tối. Không ảnh người thật.)*

Then came the question of why.

The investigation named direct failures. Warm gear was not required. Checkpoint three had only two staff, no medical personnel, no rescue equipment, no supply point. Communication was poor. Emergency planning was thin. Warnings were received, and not acted on. Calls for help, and mass withdrawals, did not lead to a decision to stop the race in time.

It named deeper causes too. A plan that was rushed and copied from elsewhere. Weak supervision after an earlier approval step had been dropped. Volunteer rescue groups called up by verbal agreement. And stretches of the route with weak or no phone signal, and no radio relay.

Read those two lists again, and notice something. None of them is about the weather.

The weather decided the day. But the failures were decided long before: in the rules, in the plan, in the staffing, and in the moments when a message arrived and nobody stopped the race.

The company that ran the race was held directly responsible. Five of its staff were arrested, and twenty-seven public officials were disciplined.

Now go back to the list we heard at the start: the city, the county, the sports bureau, the scenic area, the operating company. Five names on one organisation chart.

That is the quiet lesson of the report. When many parties share a race, it is easy for each to assume that someone else is watching the sky, someone else is counting the runners at the top, someone else has the authority to say stop. On the afternoon of the twenty-second of May, the investigators found, nobody did it in time.

The report's findings point at the plan, not at the mountain.

### Closing

So, three warnings. One checkpoint. And a race that did not stop.

If you remember only numbers, remember these. Fourteen kilometres without a supply point. One hundred and thirty-one runners on that stretch. And nearly four hours between the first call for help, at eleven fifty, and the moment firefighters set out, at three thirty-four.

That gap is the story.

If you ever run, climb, or hike somewhere high, ask four questions before the start. Is warm and waterproof gear required, or only suggested? What is the highest point on the course, and what is there? Who is at that point, and how do they call for help? And who has the power to stop the event... and what makes them do it?

None of these questions are about being brave. They are about being ready.

---

## 3. Bảng đối chiếu kịch bản với dữ kiện

| Đoạn kịch bản | Dòng S-1 v3 | Ghi chú |
| :--- | :--- | :--- |
| 172 người xuất phát, 9:00, 22/5/2021, 100 km | F-15, F-17, F-25 | |
| Ba cảnh báo: 16:49, 21:50, 22:16 | F-21 | "26 phút sau" tính từ 21:50 đến 22:16 |
| Các đơn vị chủ trì, đảm nhận, thực hiện, điều hành | F-16 | Chỉ nêu vai trò, không tên |
| 10:00 đến 11:03 qua CP1; 10:42 đến 11:46 qua CP2 | F-31, F-32 | |
| CP2 cao 1.347 m ("khoảng 1.300"), CP3 2.230 m ("2.200") | F-19 | Làm tròn trong lời kể |
| Nhiệt độ giảm 4 đến 8°C; mưa mạnh nhất 11:00 đến 12:00; trạm đo 7,2 mm; 3 đến 5 mm đoạn cao; gió đoạn thấp cấp 4 đến 6 | F-26, F-27, F-28 | Trạm Thạch Môn; kịch bản chỉ nói "một trạm" |
| 13:00 gần CP3 khoảng 4°C | F-26 | |
| 12:30 ảnh mười người ôm nhau | F-34 | |
| 13:10 một đội viên cứu hộ tình nguyện bị mất nhiệt và được cứu | F-36 | |
| 21:26 cứu hỏa cứu 4 người; 22:20 lãnh đạo tỉnh lập sở chỉ huy; 1:30 4 người; 2:30 một người bị thương | F-42, F-43 | |
| "Gần bốn giờ" từ 11:50 đến 15:34 | F-33, F-39 | Tính: 3 giờ 44 phút; dùng giờ của báo cáo |
| Chuỗi đơn vị cùng chịu trách nhiệm "không ai kịp dừng" | F-16, F-48 | Phần diễn giải của biên kịch, không phải dữ kiện |
| Cấp cảnh báo thấp nhất (xanh lam) | F-21 | Nguồn SRC-44 cho "thấp nhất" |
| 187 đăng ký; tuyến 96,07 km; 1.595 m → 1.358 m; 9 điểm kiểm soát | F-17, F-18 | |
| Đoạn CP2 đến CP4 dài 14 km, cao nhất 2.230 m; CP3 không có điểm tiếp tế | F-20 | |
| Ban tổ chức nhận cảnh báo, không ứng phó hiệu quả | F-22 | |
| Đồ giữ ấm không bắt buộc; phần lớn mặc đồ mỏng | F-23 | |
| Mưa lúc 10:30; gió cấp 6 đến 7, giật cấp 8 đến 9; nhiệt độ cảm nhận −5 đến −3°C | F-25, F-26, F-27 | Không nói "mưa đá" (F-29) |
| Không phải thời tiết cực đoan, nhưng tác động lớn | F-30 | |
| 131 người qua CP2 | F-32 | |
| 11:50 GPS; 12:17 ban tổ chức nhận tin; 12:56 gọi 110 | F-33, F-34, F-35 | |
| 14:10 bỏ cuộc hàng loạt, không thông báo dừng | F-37 | |
| 4 người qua CP3 từ 14:27 đến 16:18 | F-38 | |
| 15:10 người dân báo; 15:34 cứu hỏa xuất phát | F-39 | Dùng giờ của báo cáo; Wikipedia ghi 16:21 |
| Trực thăng: bị điều tới Thanh Hải; trực thăng quân sự không bay được | F-40 | |
| 17:00 bí thư huyện ủy cùng 9 dân làng; 3 người cách CP3 1 km | F-41 | Chỉ dùng chức danh, không tên |
| 19:00: 139 an toàn, 33 mất liên lạc | F-42 | |
| 6:00 trực thăng lục quân, 12 chuyến; 9:10 người cuối; 12:00 kết thúc; hơn 1.680 lượt người | F-43, F-47 | Kịch bản nói "hơn 1.600" (làm tròn xuống) |
| 151 an toàn, 21 tử vong, 8 bị thương; hạ thân nhiệt | F-44, F-45 | "succumbed to" theo LEX-1 |
| Lỗi trực tiếp và gián tiếp | F-48, F-49 | |
| Công ty chịu trách nhiệm; 5 người bị bắt (逮捕); 27 công chức bị xử lý | F-50 | Không nêu án tù (F-51 là Assumption). "27" chỉ có ở SRC-43, không có trong toàn văn báo cáo; xem F-50 |

Câu hỏi bốn ý ở phần kết là lời khuyên do biên kịch viết dựa trên F-20, F-23, F-48 và F-37; không phải dữ kiện và không phải lời khuyên y tế.

**Mâu thuẫn đã xử lý:** F-29 (không nói mưa đá), F-39 (dùng giờ của báo cáo). **Không dùng:** tên người, F-46 và F-51 (Assumption), mọi chi tiết về cán bộ qua đời.

---

## 4. Thông số giọng đọc (đề xuất, chưa thử)

Chưa có file audio nào. Mọi giá trị dưới đây là **giá trị thiết kế**, không phải số đo.

- **Công cụ:** ElevenLabs là ứng viên từ Discover (EPIC-001B3); chọn và mua là quyết định của owner, chưa duyệt.
- **Giọng đã chọn (owner, 2026-11-02, D-006):** Adam. Mỗi lần tạo tối đa 10.000 ký tự (ảnh chụp màn hình của owner), nên cả bài 11.045 ký tự phải tạo ít nhất hai lần; các đoạn ở §6 đã nhỏ hơn mức đó.
- **Tham số khởi điểm:** Stability 0,45; Clarity 0,75; Style 0,10; giọng trầm, kể chuyện. Chỉnh theo tai nghe của owner.
- **Mastering:** mục tiêu −14 LUFS và true peak −1 dBFS; nhạc nền hạ −18 dB khi có giọng đọc. Đây là mục tiêu, cần đo trên file thật.
- **Nhãn AI:** giọng tổng hợp và cảnh dựng bằng AI phải được khai báo khi tải lên (R-6); quy tắc ở Discover.

---

## 5. Kết quả và đánh giá

- **Đã làm (bản giấy):** kịch bản 3 hồi và phần kết, dựa hoàn toàn vào S-1 v3, có bảng đối chiếu ở §3.
- **Số đo thật:** số từ của kịch bản (đếm bằng `wc -w` trên văn bản §2): **1890 từ**. Thời lượng ước tính ở 145 từ/phút: **13.0 phút** (ước tính, chưa đo).
- **Chưa có vật chứng:** chưa có file audio, chưa có LUFS, chưa có thời gian làm thật, chưa ai khác ngoài trợ lý rà soát từ vựng. Kịch bản thừa hưởng độ tin cậy của S-1 v3, là Sourced Draft và owner đã miễn việc đối chiếu bản gốc (SRC-45).
- **Rủi ro biết trước:** nhiều đoạn dựa vào bản đọc qua công cụ tóm tắt; F-39 và F-29 có nguồn mâu thuẫn; phần mở rộng (Act 1 về các đơn vị chủ trì, Interlude lúc 13:00, đoạn cuối Act 4) dùng thêm dòng F có sẵn và diễn giải của biên kịch, không thêm dữ kiện mới; nếu thấy lặp ý, owner cắt bớt thay vì thêm chi tiết chưa có nguồn.
- **Verdict:** **BLUEPRINT READY.** Chỉ chuyển sang Confirmed khi owner tạo file audio thật, đo LUFS, nghe thử và ghi thời gian làm thật (EPIC-001C4).

---

## 6. Đoạn để tạo giọng đọc
Văn bản §2 đã cắt thành đoạn để dán vào công cụ giọng đọc từng phần, mỗi đoạn kèm số ký tự (đếm cả khoảng trắng, đo bằng chương trình trên văn bản). Bỏ các chỉ dẫn hình và âm thanh trong ngoặc. Dấu `...` giữ nguyên làm điểm ngắt. Nếu một câu đọc sai, chỉ tạo lại đoạn chứa câu đó.
**Thử trước:** Đoạn 01 (ngắn nhất ở Act 0) để xem công cụ trừ bao nhiêu credit cho số ký tự đã biết; từ đó suy ra một credit bằng bao nhiêu ký tự (chưa kiểm tra, SRC-27) và biết 30.000 credit đủ cho mấy lần tạo.

### ACT 0 — Cold open
**Đoạn 01** — 535 ký tự

```text
On the morning of May twenty-second, twenty twenty-one, one hundred and seventy-two runners crossed a start line in the mountains of Gansu, in northwest China.

The race was one hundred kilometres long. It began at nine in the morning.

But the story of this race does not begin at nine.

It begins the evening before, at sixteen forty-nine, when a local weather station sent a special bulletin to the organisers. Five hours later, a city weather station issued a wind warning. Twenty-six minutes after that, the county issued another.
```
**Đoạn 02** — 421 ký tự

```text
Three alerts. All of them reached the people running this race.

And yet, by noon the next day, twenty-one of those runners would not come home.

This is the story of those warnings... and of one checkpoint, high on the route, that had no supply point and almost no one to help.

Stay with it to the end. Because the question at the heart of this story is not "what happened". It is "who could have stopped it, and when".
```

### ACT 1 — The race, and the people behind it
**Đoạn 03** — 495 ký tự

```text
The race was held in the Yellow River Stone Forest scenic area, in Jingtai County, in the city of Baiyin.

It is worth understanding who stood behind it, because that is where the story ends up.

On paper, the race had several layers. The city's party committee and government were the host. The city sports bureau and the county government took charge of it. The scenic area's management office carried it out on the ground. And the day-to-day operator was a private sports and culture company.
```
**Đoạn 04** — 520 ký tự

```text
Hold on to that list. When the investigators later asked who was responsible, it would be a long answer.

Across three events, nearly two thousand people took part. In the one-hundred-kilometre race, one hundred and eighty-seven people signed up, and one hundred and seventy-two started.

The official course measured just over ninety-six kilometres. It began at fifteen hundred and ninety-five metres above sea level, passed through nine checkpoints, and finished in a square at thirteen hundred and fifty-eight metres.
```
**Đoạn 05** — 586 ký tự

```text
Most of the route was not remarkable. But one stretch was.

Between the second and the fourth checkpoint, the course ran fourteen kilometres, and its highest point reached twenty-two hundred and thirty metres. The second checkpoint sat at about thirteen hundred metres. The third, in the middle of that stretch, stood at twenty-two hundred.

So the runners had to climb nearly a kilometre in altitude between two checkpoints. And checkpoint three, at the top, was the only one on the whole route with no supply point.

Remember that number: fourteen kilometres. We will come back to it.
```

### ACT 2 — The warnings, and the afternoon
**Đoạn 06** — 640 ký tự

```text
Let us return to the warnings.

The first was a special bulletin from a county weather station. The second and third were wind warnings, and both were the lowest level in the system, a blue alert. That matters. Nobody was told that a disaster was coming.

But an official investigation, published afterwards, found a clear problem. The organisers had received the weather warnings and had no effective response.

And the rules of the race made it worse. Windproof and warm clothing were not on the mandatory gear list, even though this was a high-altitude race. Most runners wore short sleeves and shorts. Most carried nothing to keep warm.
```
**Đoạn 07** — 580 ký tự

```text
Think about what that means. The people who knew the forecast were not on the mountain. The people on the mountain had been given no reason to carry anything for it.

At nine, the race began. At about ten-thirty, it began to rain.

The temperature fell by four to eight degrees. The strongest rain came between eleven and twelve. On the higher stretch, the wind averaged force six to seven, with gusts of force eight to nine. And the report notes that the felt temperature, with wind and rain on wet skin, dropped to between minus five and minus three degrees Celsius around noon.
```
**Đoạn 08** — 583 ký tự

```text
Here, the report is careful. It does not call this extreme weather. It says the weather did not meet the standard for an extreme weather event... but that it had a major impact on a race like this one.

That is the point of this story. Not a rare storm, but ordinary mountain weather meeting a race that was not ready for it.

Between ten and just after eleven, all one hundred and seventy-two runners passed the first checkpoint. Then, between ten forty-two and eleven forty-six, one hundred and thirty-one of them passed the second, and turned onto that fourteen-kilometre stretch.
```
**Đoạn 09** — 560 ký tự

```text
One hundred and thirty-one people. Fourteen kilometres. Rain, wind, and thin clothing. And no supply point at the top.

At eleven fifty, a runner's GPS sent a call for help. Nobody answered.

At twelve seventeen, the organisers began to receive calls for help. At twelve thirty, a photograph appeared of ten people huddled together to keep warm. At twelve fifty-six, the county emergency line received a call from a runner.

So by one in the afternoon, the organisers knew. The police knew. A photograph of runners huddling together for warmth was already out.
```
**Đoạn 10** — 497 ký tự

```text
Around ten past one, a volunteer rescuer lost body heat on the mountain, and was himself rescued by someone else. Think about that for a moment. Even the people sent to help were now in danger.

At about two o'clock, many runners began to quit. The race was disrupted. But no announcement was ever made to stop it.

From two twenty-seven until sixteen eighteen, only four runners passed checkpoint three.

Four runners, in nearly two hours, where earlier the stream of runners had been continuous.
```

### INTERLUDE — Stop the clock at one o'clock
**Đoạn 11** — 700 ký tự

```text
Let us stop the clock at one in the afternoon, and list what was known.

A runner's GPS had sent a call for help more than an hour earlier. The organisers had been receiving calls for forty minutes. The county emergency line had taken a call. A photograph of ten people huddled together was online. Rain had been falling for two and a half hours.

Near the third checkpoint, the air temperature was about four degrees Celsius. And remember, the report separates two numbers: the air temperature, and the felt temperature, which takes wind and rain on wet skin into account. Around noon, between the second and third checkpoints, that felt temperature had fallen to between minus five and minus three.
```
**Đoạn 12** — 681 ký tự

```text
On the lower part of the course, the wind averaged force four to six, gusting to seven or eight. Higher up, it was stronger, as we heard. The strongest rain fell between eleven and noon, and one station recorded seven point two millimetres. Along the high stretch, between three and five millimetres had fallen in total.

None of those numbers sounds like a disaster. A cold, wet, windy day.

And that is exactly what makes this story hard to forget. Every single piece of information on that list was already available at one o'clock. The race was not stopped at one o'clock. It was not stopped at two. The report says: not in time.

What would you have needed to see, to stop it?
```

### ACT 3 — The search
**Đoạn 13** — 526 ký tự

```text
At about three-ten in the afternoon, a local resident reported that two runners had collapsed. At fifteen thirty-four, firefighters set out.

Around the same time, the people in charge were looking for something that could fly.

At sixteen twenty-three, the county party secretary asked for a helicopter. But the helicopter that would normally be available had been sent to an earthquake zone in a neighbouring province. At sixteen fifty, the province arranged a military helicopter... but the weather did not allow it to fly.
```
**Đoạn 14** — 562 ký tự

```text
So the first help came on foot.

Around five o'clock, the county party secretary himself led nine villagers up toward the third checkpoint, carrying warm clothing. With firefighters, they found three runners about a kilometre from the checkpoint.

By seven in the evening, one hundred and thirty-nine people were safe, and thirty-three were out of contact. At nine twenty-six, firefighters rescued four people near the third checkpoint: three had not survived, and one was injured. At ten twenty, the provincial leaders arrived and set up a command post on site.
```
**Đoạn 15** — 524 ký tự

```text
The search lasted through the night. At one-thirty in the morning, four more runners were found between the second and third checkpoints. They had not survived. Around two-thirty, an injured runner was found, leaving one person still missing.

Army helicopters began to fly at about six, and flew twelve sorties. At nine ten, the last missing runner was found. At noon, the rescue was declared over.

More than sixteen hundred people had taken part, with more than two hundred vehicles and nine thousand pieces of equipment.
```
**Đoạn 16** — 262 ký tự

```text
In the end, of the one hundred and seventy-two who started, one hundred and fifty-one were safe or brought back. Twenty-one did not survive, and eight were injured. The report says several of them succumbed to hypothermia, in thin clothes, against wind and rain.
```

### ACT 4 — What the report found
**Đoạn 17** — 660 ký tự

```text
Then came the question of why.

The investigation named direct failures. Warm gear was not required. Checkpoint three had only two staff, no medical personnel, no rescue equipment, no supply point. Communication was poor. Emergency planning was thin. Warnings were received, and not acted on. Calls for help, and mass withdrawals, did not lead to a decision to stop the race in time.

It named deeper causes too. A plan that was rushed and copied from elsewhere. Weak supervision after an earlier approval step had been dropped. Volunteer rescue groups called up by verbal agreement. And stretches of the route with weak or no phone signal, and no radio relay.
```
**Đoạn 18** — 586 ký tự

```text
Read those two lists again, and notice something. None of them is about the weather.

The weather decided the day. But the failures were decided long before: in the rules, in the plan, in the staffing, and in the moments when a message arrived and nobody stopped the race.

The company that ran the race was held directly responsible. Five of its staff were arrested, and twenty-seven public officials were disciplined.

Now go back to the list we heard at the start: the city, the county, the sports bureau, the scenic area, the operating company. Five names on one organisation chart.
```
**Đoạn 19** — 390 ký tự

```text
That is the quiet lesson of the report. When many parties share a race, it is easy for each to assume that someone else is watching the sky, someone else is counting the runners at the top, someone else has the authority to say stop. On the afternoon of the twenty-second of May, the investigators found, nobody did it in time.

The report's findings point at the plan, not at the mountain.
```

### Closing
**Đoạn 20** — 765 ký tự

```text
So, three warnings. One checkpoint. And a race that did not stop.

If you remember only numbers, remember these. Fourteen kilometres without a supply point. One hundred and thirty-one runners on that stretch. And nearly four hours between the first call for help, at eleven fifty, and the moment firefighters set out, at three thirty-four.

That gap is the story.

If you ever run, climb, or hike somewhere high, ask four questions before the start. Is warm and waterproof gear required, or only suggested? What is the highest point on the course, and what is there? Who is at that point, and how do they call for help? And who has the power to stop the event... and what makes them do it?

None of these questions are about being brave. They are about being ready.
```

### Tổng hợp

| Đoạn | Phần | Số ký tự |
| :--- | :--- | ---: |
| 01 | ACT 0 | 535 |
| 02 | ACT 0 | 421 |
| 03 | ACT 1 | 495 |
| 04 | ACT 1 | 520 |
| 05 | ACT 1 | 586 |
| 06 | ACT 2 | 640 |
| 07 | ACT 2 | 580 |
| 08 | ACT 2 | 583 |
| 09 | ACT 2 | 560 |
| 10 | ACT 2 | 497 |
| 11 | INTERLUDE | 700 |
| 12 | INTERLUDE | 681 |
| 13 | ACT 3 | 526 |
| 14 | ACT 3 | 562 |
| 15 | ACT 3 | 524 |
| 16 | ACT 3 | 262 |
| 17 | ACT 4 | 660 |
| 18 | ACT 4 | 586 |
| 19 | ACT 4 | 390 |
| 20 | Closing | 765 |
| **Tổng** | | **11073** |

Tổng 11.073 tính mỗi chỗ xuống đoạn trong một đoạn là 2 ký tự. Nếu coi mỗi chỗ xuống đoạn là 1 khoảng trắng thì đúng 11.045, khớp số ở [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md) (đã kiểm tra bằng chương trình).

---

## 7. Bản có tag giọng đọc (do công cụ tự gắn, owner duyệt)

Owner dùng chức năng Auto-tag của công cụ giọng đọc, nghe thử và nhận xét: *"Giọng đọc ổn, tag có tác dụng… tag auto hết, thấy ổn và hợp lý"* (chat 2026-11-02). Văn bản dưới đây là Act 1 đúng như đã tạo; bỏ các tag trong ngoặc vuông thì trùng từng chữ với §2 (đã kiểm tra bằng chương trình). Phần tag thêm **80 ký tự** (1.685 so với 1.605), và tag bị tính credit như ký tự (D-006).

- **Act 0:** tạo không có tag (958 ký tự), giọng ổn.
- **Act 1:** có tag, ở khối đầu tiên dưới đây.
- **Act 2:** có tag, ở khối thứ hai. Ban đầu có 17 tag (3.052 ký tự); owner không chấp nhận `[inhales deeply]`, `[sighs]` và `[annoyed]`, nên đã chạy công cụ bên dưới để gỡ 5 tag đó (còn 12 tag, 3.001 ký tự). Văn bản dán từ chat không giữ chỗ xuống đoạn; các chữ vẫn trùng §2 (kiểm tra bằng chương trình). Các tag cảm xúc khác như `[sad]` và `[tense]` owner chấp nhận.
- **Các phần còn lại (Interlude, Act 3, Act 4, kết):** owner tạo xong thì dán bản có tag vào đây, theo đúng văn bản đã dùng. Bản §2 giữ nguyên không tag; nếu sửa chữ trong §2 phải sửa cả bản có tag.
- **Công cụ gỡ tag:** `python3 .github/scripts/strip_voice_tags.py FILE --markdown --in-place` gỡ mọi tag trong danh sách `BANNED_TAGS` (đầu tệp `.github/scripts/strip_voice_tags.py`; hiện có `inhales deeply`, `sighs`, `annoyed`, `serious`). Muốn cấm thêm tag, thêm tên vào danh sách đó; `--check` trả mã lỗi 1 nếu còn tag cấm. Bản có tag mới dán vào đây thì chạy lại lệnh này.
- **Giới hạn:** nhận xét "tag có tác dụng" là cảm nhận của owner, chưa so sánh hai bản cùng đoạn; chưa phải số đo.

```text
[somber] The race was held in the Yellow River Stone Forest scenic area, in Jingtai County, in the city of Baiyin.

It is worth understanding who stood behind it, [slowly] because that is where the story ends up.

On paper, the race had several layers. The city's party committee and government were the host. The city sports bureau and the county government took charge of it. The scenic area's management office carried it out on the ground. And the day-to-day operator was a private sports and culture company.

[thoughtfully] Hold on to that list. When the investigators later asked who was responsible, [short pause] it would be a long answer.

Across three events, nearly two thousand people took part. In the one-hundred-kilometre race, one hundred and eighty-seven people signed up, and one hundred and seventy-two started.

The official course measured just over ninety-six kilometres. It began at fifteen hundred and ninety-five metres above sea level, passed through nine checkpoints, and finished in a square at thirteen hundred and fifty-eight metres.

Most of the route was not remarkable. [quietly] But one stretch was.

Between the second and the fourth checkpoint, the course ran fourteen kilometres, and its highest point reached twenty-two hundred and thirty metres. The second checkpoint sat at about thirteen hundred metres. The third, in the middle of that stretch, stood at twenty-two hundred.

So the runners had to climb nearly a kilometre in altitude between two checkpoints. And checkpoint three, at the top, was the only one on the whole route with no supply point.

[firmly] Remember that number: fourteen kilometres. [short pause] We will come back to it.
```

```text
[thoughtful] Let us return to the warnings. [short pause] The first was a special bulletin from a county weather station. The second and third were wind warnings, and both were the lowest level in the system, a blue alert. That matters. Nobody was told that a disaster was coming. But an official investigation, published afterwards, found a clear problem. The organisers had received the weather warnings and had no effective response. And the rules of the race made it worse. Windproof and warm clothing were not on the mandatory gear list, even though this was a high-altitude race. Most runners wore short sleeves and shorts. Most carried nothing to keep warm. [thoughtful] Think about what that means. The people who knew the forecast were not on the mountain. The people on the mountain had been given no reason to carry anything for it. [short pause] At nine, the race began. At about ten-thirty, it began to rain. The temperature fell by four to eight degrees. The strongest rain came between eleven and twelve. On the higher stretch, the wind averaged force six to seven, with gusts of force eight to nine. And the report notes that the felt temperature, with wind and rain on wet skin, dropped to between minus five and minus three degrees Celsius around noon. [thoughtful] Here, the report is careful. It does not call this extreme weather. It says the weather did not meet the standard for an extreme weather event... but that it had a major impact on a race like this one. That is the point of this story. Not a rare storm, but ordinary mountain weather meeting a race that was not ready for it. [short pause] Between ten and just after eleven, all one hundred and seventy-two runners passed the first checkpoint. Then, between ten forty-two and eleven forty-six, one hundred and thirty-one of them passed the second, and turned onto that fourteen-kilometre stretch. [sad] One hundred and thirty-one people. Fourteen kilometres. Rain, wind, and thin clothing. And no supply point at the top. [short pause] At eleven fifty, a runner's GPS sent a call for help. Nobody answered. [tense] At twelve seventeen, the organisers began to receive calls for help. At twelve thirty, a photograph appeared of ten people huddled together to keep warm. At twelve fifty-six, the county emergency line received a call from a runner. [short pause] So by one in the afternoon, the organisers knew. The police knew. A photograph of runners huddling together for warmth was already out. [thoughtful] Around ten past one, a volunteer rescuer lost body heat on the mountain, and was himself rescued by someone else. Think about that for a moment. Even the people sent to help were now in danger. [short pause] At about two o'clock, many runners began to quit. The race was disrupted. But no announcement was ever made to stop it. From two twenty-seven until sixteen eighteen, only four runners passed checkpoint three. Four runners, in nearly two hours, where earlier the stream of runners had been continuous.
```
