# 06b — Đạo diễn âm thanh Ali Baba Short · đủ 22 câu · Rev 2

- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026-trailer-cassim`) · AMN-16 · Narrative Trailer 9:16.
- **Ngày sửa:** 2026-12-17.
- **Đối chiếu bản gốc được mô tả:** [MP4 80,70 s](preview/ali-baba-full-22-lines.mp4) · [stem nhạc gốc](sounds/bgm-nhac-goc.mp3) · [stem SFX và âm không gian](sounds/sfx-va-khong-gian.mp3) · [cue và số đo](preview/ali-baba-full-audio-evidence.json).
- **Số liệu bàn giao bản gốc (chưa tái đo):** 22 WAV Trọng Nhân nguyên câu T01–T22, tổng 73,76 s theo bảng cue (đã cộng lại khớp); T06 “Nhìn đội hình vận chuyển, đúng là bá khí” được báo có trong mix. AAC −15,09 LUFS tích hợp, −1,27 dBTP, tỷ lệ RMS nhạc/lời trong cửa sổ cùng hoạt động ~12,2%, báo cáo tương quan WAV thấp nhất 0,837, đủ 22/22. Báo cáo hai stem im 43,80–44,35; khoảng dựng chủ ý 43,66–44,48 là **0,82 s**, nên chưa coi đây là bằng chứng im toàn khoảng. Không có MP4/WAV/stem/evidence JSON trong lượt review để tự xác minh các số đo, nhận xét nghe hoặc claim PASS.
- **Trạng thái:** 🟡 REWORK REQUIRED — mục tiêu Rev 2 dưới đây chưa được render/đo. Không ghi đè số liệu gốc bằng số mục tiêu. QG-7/Owner chưa duyệt.
- **Phạm vi:** giữ toàn bộ 22 WAV, đúng lời và timeline 80,70 s. Không thêm voice tag vào WAV đã thu; chỉ dẫn diễn xuất ở đây để dựng, nghe QA, không phải payload ElevenLabs. Không resynthesize nếu không có Owner phê duyệt.

## 1. Đạo diễn âm thanh: tiếng kể chuyện, không phải nhạc minh họa liên tục

Trọng Nhân là người kể có duyên, đứng cùng khán giả nhìn Cassim tự tin quá mức. T06 (“bá khí”), T11 (“đăng xuất”), T15 (“server”), T16 (“quên mật khẩu”) là lời bình của narrator, không phải lời nhân vật; âm thanh **nhường chỗ cho câu chốt**, không cố làm nó buồn cười bằng tiếng meme. T08/T12 là hai lần Cassim gọi cửa, cùng chất ra lệnh để đối chiếu thành công/thất bại. T17–T22 đổi chất nghiêm, trước T20 chỉ nghe nguồn âm qua đá, sau đó mới thấy ngựa. Không dùng laugh track, beep lỗi, record scratch, tiếng hiện đại, âm báo tử hoặc nhạc mang tính giáo huấn.

| Lớp | Chỉ đạo dàn dựng | Dấu mốc nghe thử |
| :--- | :--- | :--- |
| Giọng | Trọng Nhân K1 giữ nguyên 22 WAV; narrator gần, ấm, rõ chữ; hai thoại Cassim T08/T12 khác thái độ nhưng cùng voice gốc. Không áp preset character pitch nếu file đã có biểu cảm. | T06 bắt đầu 18,39; T08 25,77–27,29; T11 38,61; T12 41,74–43,66; T22 73,34–78,70. |
| Nhạc gốc | Mô-típ dây gảy, âm hơi nhẹ và âm trầm theo báo cáo bản gốc; không mặc định phủ nhạc toàn video. Hồi tưởng có chuyển sắc nhưng không fanfare; từ T11 rút xuống gần giọng trần, sau T12 tắt tuyệt đối; T17 trở lại trầm, sparse. | Vào 0,25; T06 giảm từ trước câu (18,39), không nhấn note vào “bá khí”; rút 38,61–43,66 hoặc sớm hơn; trở lại 58,26; fade cuối. |
| Không gian | SFX-25 hang, SFX-42 gió vách; giữ khác biệt hướng nghe, mức và phổ. T13 để giọng trần, room tone chỉ trở lại từ T14 rất thấp. Ngưỡng nhà có ambience sân đêm riêng, không kéo room tone hang xuyên match cut. | 09,36 gió J-cut; cửa T09 dập gió; im 43,66–44,48; T19 nghe qua đá; T22 house match cut theo từ neo. |
| Foley và SFX | Đai/rương/móng la riêng với kỵ mã; đá có trọng lượng, bao/xu gắn hình. Không âm phép lấp lánh. Vó là cue kể chuyện quan trọng nhất ở cao trào. Chỉ Foley vào hành động nhìn thấy hoặc nguồn có chủ ý ngoài khung. | 12,82–17,44 đoàn la; cửa đúng từ 27,33; bao/xu T10; vó 67,78 trước ô ngựa 68,16. |

**Nguồn âm:** stock theo [kho SFX dự án](../../../../../../Resources/Audio/SFX/README.md). Tên/mã stock dưới đây kế thừa báo cáo gốc, cần đối chiếu quyền dùng và file thật. Nhạc/vật liệu tổng hợp được báo tạo riêng cho bản thử; không gán công sáng tác/thu âm cho Owner. Ambience sân đêm là cue mới cần tổng hợp/ghi âm hoặc tìm stock hợp lệ và khai báo nguồn; không bịa mã kho. Stem xuất riêng để test VO/music/SFX và mute kiểm khoảng im.

### 1a. Acting & sound descriptors theo điểm rơi (không đưa vào payload VO)

| Câu | Chỉ đạo biểu cảm/điểm nghe | Âm thanh và hình phối hợp |
| :--- | :--- | :--- |
| T01–T03 | [intrigued] → [dryly], thông tin đầu rõ, “quên đúng” gọn, không rao giảng. | Nhạc thưa, giảm nền trước T03, đuôi 0,25 s; không hé tiếng ngựa. |
| T04–T06 | [conversational] → [amused, understated]; “bá khí” nghiêm giả, không cười gượng. | Móng la, đai rương tắt từ trước T06; giữ hình đội hình để người nghe tự bật cười. |
| T07–T09 | Narrator bình thường; T08 [confident, clear command]; T09 trở về kể tự nhiên. | [heavy stone sliding, low rumble] chỉ sau T08 dứt; dập gió khi đá khép. |
| T10–T12 | T10 ham hố qua hành động; T11 [deadpan]; T12 [confident, decisive] không hoảng. | [heavy cloth sack thud], [muted coins clink]; rút nhạc T11–12, không tiếng cửa đáp T12. |
| T13 | [flat, matter-of-fact]. Đợi khán giả thấy cửa không mở, không thốt câu quá sớm. | [complete silence] 0,82 s trước T13; khung bất động. |
| T14–T16 | [increasingly puzzled] → [dry, deadpan]; T15 giả thông báo lỗi bằng chính giọng narrator; T16 nhẹ bất lực. | Không robot, beep, ding, stinger. Giữ khoảng nghỉ 0,38 s sau T16. |
| T17–T18 | [thoughtful, subdued], hạ nụ cười, không đột ngột bi lụy. | Nhạc trầm sparse, giữ tiếng rõ; gold insert không cần xu vui. |
| T19–T20 | [hushed, alert] → [grave, restrained] nếu take gốc phù hợp. | [distant muffled hoofbeats through thick stone] sau T19; [hoofbeats outside, wind] khi thấy ngựa. |
| T21–T22 | [tense, restrained] → [inviting, unresolved], kể câu còn dang dở, không giọng bán hàng. | Vó xa dần, chuyển không gian nhà khi hình đổi, nhạc không kết kiểu chiến thắng, đuôi 2 s CTA. |

Các tag trên là mô tả kỳ vọng khi nghe/biên tập, không tuyên bố take hiện tại có tag đó. Không chèn chữ tag đọc thành tiếng, không chỉnh pitch/speed nhằm ép diễn xuất. Nếu nghe thật không ra chất hài/đổi mood, đánh dấu cần Owner nghe trước quyết định retake và cập nhật 05b, không tự sửa WAV.

## 2. Cue Foley và môi trường (Rev 2 target)

Mốc cue theo timeline hiện có. Cửa sổ là vùng đặt hiệu ứng, mức/fade cần tinh chỉnh ở mix; Foley trong T10 phải snap theo thao tác thật. Toàn bộ stem ngoài VO phải được mute trong cửa sổ im; tránh tail reverb/limiter làm rò tiếng. Không hard gate VO làm mất phụ âm cuối. Căn video theo frame gần nhất, audio giữ sample-accurate.

| Cửa sổ | Mã | Nguồn | Ý đồ |
| :--- | :--- | :--- | :--- |
| 00:00.00–00:09.61 | SFX-25 | SFX-25_room-tone-quiet.mp3 | Nền hang hook đủ nhỏ, fade dưới gió. |
| 00:09.36–00:27.90 | SFX-42 | SFX-42_mountain-wind.mp3 | J-cut hồi tưởng; wind ngoài giảm khi camera vào hang, không cắt thô. |
| 00:12.82–00:17.44 | FOLEY-DOAN-LA | Tổng hợp tại chỗ theo báo cáo | Móng và đai rương, không fanfare; fade kết thúc trước 18,39 T06. |
| 00:22.11–00:23.26 | SFX-47 | SFX-47_footsteps-path.mp3 | Bước đá vụn khi đến vách, cần thấy/hiểu Cassim đang tiến. |
| **00:27.33–00:27.87** | SFX-41 + FOLEY-DA | SFX-41_storeroom-door.mp3 + ma sát tổng hợp | Cửa đáp đúng sau T08 hết 27,29; mốc cũ 27,25 đến sớm 0,04 s, sửa thành 27,33; đồng bộ khe bắt đầu mở. Nếu mức đá lấn T09, giảm nhanh. |
| 00:27.71–00:31.64 | SFX-25 / SFX-42 crossfade | Stock theo báo cáo | Ambience chuyển phía trong; khi khe còn mở có thể nghe gió lọt nhẹ, dập hẳn lúc đóng T09. |
| 00:31.64–00:32.45 | SFX-41 + FOLEY-DA | Stock + ma sát tổng hợp | Khối đá khép nặng, dập gió. Không lấn chữ T09. |
| 00:32.45–00:43.66 | SFX-25 | SFX-25_room-tone-quiet.mp3 | Nền hang fade về zero trước punchline. |
| 00:32.78–00:33.15 | FOLEY-BAO | Tổng hợp tại chỗ | Nhịp bao vải, chỉ dùng nếu hình/cử chỉ tương ứng. |
| 00:33.00–00:33.21 | FOLEY-XU | Tổng hợp tại chỗ | Xu va nhau nhỏ. |
| 00:34.51–00:34.88 | FOLEY-BAO | Tổng hợp tại chỗ | Nhịp kéo/đặt thứ hai nếu có insert phù hợp. |
| 00:34.73–00:34.94 | FOLEY-XU | Tổng hợp tại chỗ | Quy mô vàng, không jackpot. |
| 00:35.76–00:36.13 | FOLEY-BAO | Tổng hợp tại chỗ | Nhịp thứ ba tùy hình; bỏ nếu chỉ lặp static không có hành động mới. |
| 00:35.98–00:36.19 | FOLEY-XU | Tổng hợp tại chỗ | Theo nhịp bao, giữ thấp dưới VO. |
| **00:43.66–00:44.48** | SIL-01 | Automation toàn bus ngoài VO; VO gap tự nhiên | Im chủ ý 0,82 s sau T12 trước T13. Không crossfade/room tone/nhạc/reverb tail, không cue báo sai. |
| 00:44.48–00:45.78 | VO-ONLY | T13 + khoảng nghỉ | T13 giọng trần; giữ khung đứng yên trước khi narrator lên tiếng. |
| 00:45.78–01:08.16 | SFX-25 | SFX-25_room-tone-quiet.mp3 | Nền cực thấp từ T14, T15–16 không sound gag; giữ ambience hang đến ô ngựa. |
| **01:07.78–01:08.16** | SFX-35-IN | SFX-35_hooves-bridge.mp3 đã lọc | 0,11 s sau T19 kết 67,67, nghe vó qua đá trước nhìn nguồn 0,38 s. Lọc trầm/muffled, không phô stereo; tránh âm thanh giống cầu gỗ nếu địa hình đất đá. |
| 01:08.16–01:10.30 | SFX-35-OUT + SFX-42 | Vó stock và gió | Mở phổ vó khi thấy ngựa ngoài vách; cho khán giả nhận nguồn, không lấn T20. |
| 01:10.30–01:10.78 | SFX-35-IN | Cùng source, lọc qua đá | Quay lại trong hang; vó nghẹt lại rồi tắt, tránh continuity đứt đột ngột. |
| 01:10.30–cue HOUSE | SFX-25 | SFX-25_room-tone-quiet.mp3 | Nền hang đến lúc đổi hình sang nhà. |
| cue HOUSE–01:20.70 | AMB-HOUSE (mới) | Ambience sân đêm nguồn hợp lệ, cần xác nhận | Bắt đầu đúng match cut ở cụm “về tận cửa nhà” trong T22 (spot WAV thật); crossfade ngắn 0,15–0,25 s quanh điểm cắt; gió đêm/không gian sân thật nhẹ, không thêm tiếng chỉ dấu bí mật trong chum. Fade cuối. |

**Nhạc/ducking:** giữ mốc vào 0,25; duck trước T06 để lời mỉa nổi tự nhiên. T11–12 giữ nhạc cực thấp rồi hoàn toàn im từ 43,66; không bật trở lại trong T13–16. Sau T17 bắt đầu 0,34 s, tức 58,26, mới cho âm trầm vào nhẹ; giữ căng vừa đủ qua T19–21. Fade êm đến 80,70, không dùng nhạc báo tử, không thêm âm sting tại CTA. Fade và gain là cue mục tiêu, cần cập nhật evidence từ mix render.

## 3. Toàn bộ cue lời (LOCKED — giữ nguyên bản bàn giao)

| Câu | Shot | Cửa sổ WAV | Giây |
| :--- | :--- | :--- | ---: |
| T01 | S01 | 00:00.08–00:03.76 | 3,68 |
| T02 | S02 | 00:03.76–00:06.56 | 2,80 |
| T03 | S02 | 00:06.65–00:09.29 | 2,64 |
| T04 | S03 | 00:09.54–00:12.42 | 2,88 |
| T05 | S04 | 00:12.54–00:18.30 | 5,76 |
| T06 | S04 | 00:18.39–00:21.59 | 3,20 |
| T07 | S05 | 00:21.84–00:25.68 | 3,84 |
| T08 | S05 | 00:25.77–00:27.29 | 1,52 |
| T09 | S06 | 00:27.63–00:31.95 | 4,32 |
| T10 | S07 | 00:32.23–00:38.39 | 6,16 |
| T11 | S08 | 00:38.61–00:41.65 | 3,04 |
| T12 | S08 | 00:41.74–00:43.66 | 1,92 |
| T13 | S09 | 00:44.48–00:45.60 | 1,12 |
| T14 | S10 | 00:45.78–00:50.10 | 4,32 |
| T15 | S10 | 00:50.19–00:53.87 | 3,68 |
| T16 | S11 | 00:54.02–00:57.54 | 3,52 |
| T17 | S12 | 00:57.92–01:00.56 | 2,64 |
| T18 | S12 | 01:00.65–01:04.17 | 3,52 |
| T19 | S13 | 01:04.47–01:07.67 | 3,20 |
| T20 | S14 | 01:08.16–01:10.00 | 1,84 |
| T21 | S15 | 01:10.30–01:13.10 | 2,80 |
| T22 | S16 | 01:13.34–01:18.70 | 5,36 |

**Timing check từ bảng:** 22/22 ID liên tục; 73,76 s WAV, không overlap; 0,08 s mở + các gap giữa câu + 2,00 s đuôi = 6,94 s; 80,70 s tổng. T13 gap 0,82 s, T16 đuôi 0,38 s, T19 kết 67,67 → vó 67,78 → hình ngoài 68,16. T22 kết 78,70 → CTA 2,00 s. Đây là kiểm số học tài liệu, không thay phép đo file WAV thực.

## 4. Target mix và QA ở bản duyệt

Các ngưỡng dưới đây là **proposed production targets** chọn từ mục đích nghe Shorts trên điện thoại và mức báo cáo gốc, không phải số liệu đã đạt hay quy định bắt buộc của nền tảng.

| Kiểm tra | Mục tiêu / cách kiểm | Tình trạng |
| :--- | :--- | :--- |
| VO integrity | WAV nguồn giữ đủ 22; đối chiếu nội dung + alignment từng T-ID, tail/head âm tiết đủ. Không dùng hệ số tương quan 0,837 duy nhất làm bằng chứng rõ lời. | Chờ render/đo lại |
| Master loudness | Tham chiếu mức gốc −15,09 LUFS-I, target gần −15 ±1 LUFS-I, ceiling ≤ −1 dBTP trên file encode cuối; test thật, ưu tiên rõ chữ hơn ép loudness. | Chờ đo AAC/Full HD |
| Music bed | Dùng tỷ lệ RMS gốc 12,2% như baseline, không ép cố định xuyên phim; đo cùng cửa sổ active VO, ghi rõ cách tính nếu báo tỷ lệ. Nhạc không che từ chốt, VO không bị pump. | Chờ A/B nghe |
| Silence SIL-01 | Kiểm bus nhạc + SFX/ambience mute toàn 43,66–44,48 trước encode; kiểm waveform master sau encode (codec có thể sinh smear ở biên, nghe xác nhận không rò tail). Không claim “im đủ” khi evidence chỉ 43,80–44,35. | REWORK, chờ chứng cứ |
| Cửa đúng/cửa sai | Nghe ở T08: phụ âm cuối trước tiếng đá, waveform cue 27,33. T12: không hiệu ứng cửa/robot; người xem nghe chính khoảng không đáp. | REWORK |
| Chuyển mood | T06 mỉa nhẹ, T11–16 deadpan, T17 âm trầm từ 58,26 không cướp câu; không laugh track/stinger. | Chờ Owner nghe |
| Điểm nhìn âm | T19 không bị vó chen; nghe nguồn muffled 67,78 trước thấy ngựa 68,16; quay lại hang ở 70,30; ambience nhà theo match cut T22, không tiết lộ bí mật chum. | REWORK |
| Mobile translation | Nghe loa điện thoại mức vừa và thấp, mono và tai nghe: T06/T15/T16 vẫn rõ, low rumble còn cảm giác mà không ù, T19 nhận ra vó ngay cả loa nhỏ. Không ép bass-only filter. | Chờ nghe thiết bị |
| Kỹ thuật/CTA | Full HD 1080×1920, 30 fps; dài 80,70 s (= 2421 frame); CTA 78,70–80,70, không có VO mới. Export stem riêng VO/music/SFX nếu pipeline hỗ trợ; cập nhật waveform/evidence, lint và independent reviewer. | QG-7 mở |

**Handoff thực thi:** chỉnh cue theo 06 Rev 2 và source WAV thật; xuất preview mới, giữ bản gốc/evidence cũ làm đối chiếu (không ghi đè mất dấu), cập nhật evidence JSON với số đo sau cùng và soát 22/22 trên MP4 cuối. Nếu nghe thấy câu gốc thiếu diễn xuất hoặc cần take khác, báo Owner, không tự sửa 05b/voice. Chỉ đánh dấu QG-7/HG PASS sau visual QA, mobile listening và nghiệm thu thực tế.

**Changelog Rev 2:** tách reported facts và target; đóng cue cửa đúng sau T08; thiết kế SIL-01 đúng 0,82 s; khóa vó sau T19 và trước hình; thêm ambience ngưỡng nhà; acting descriptors ngoài payload; thêm tiêu chí mix/mobile/đo lại.
