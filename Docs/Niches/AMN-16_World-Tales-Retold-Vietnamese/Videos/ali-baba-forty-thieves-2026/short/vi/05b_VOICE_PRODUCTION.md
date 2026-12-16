# 05b — Hồ sơ Sản xuất Giọng đọc (Short Narrative Trailer 9:16 · v3.0 Single-Stream)

- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026-trailer-cassim`)
- **Định dạng:** Bản ngắn 9:16 (Profile A: Short 9:16 — Narrative Trailer)
- **Parent Long:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`, 05/05b Rev 2.6, Cảnh 4–5; cầu sang Cảnh 1/7)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟢 `READY FOR QG-7` — Story Trailer `v3.1`, đã có `22` WAV (`73,76 s` thoại, timeline `80,70 s`), chờ Owner nghe `1×` (`Voice Quality Gate`)
- **Phiên bản kịch bản đối chiếu:** `05_SCRIPT.md v3.1`; `T01..T22`, `1:1` sau strip.

**Lịch sử & quyết định Owner 16/12/2026:** Owner chọn chuyển hướng Short chủ lực của `AMN-16` từ dạng kiến thức (`Aladdin – Hanna Diyab`) sang **Story Narrative Trailer** cho *Ali Baba* (`ali-baba-forty-thieves-2026/short/vi/`). Toàn bộ thư mục `aladdin-hanna-diyab-2026` (`v1.0`/`v2.1`) được giữ nguyên làm lịch sử, không bị ghi đè. ID `T01..T22` của bản này thuộc trailer mới, không tái sử dụng tự động WAV/asset cũ.

---

## 1. Phương án & Cấu hình Giọng đọc

> Đã khóa theo Owner duyệt (2026-12-16): **`Trọng Nhân - Warm & Deep Storyteller`** (`suTVCcP9E3x5q1uX2iMu`, `K1` một người kể, biến tấu nhẹ Cassim). Không tự đổi sang Voice ID khác.
| Thông số | Giá trị | Giới hạn |
| :--- | :--- | :--- |
| Voice / K1 | **Đã khóa (Owner 2026-12-16):** `Trọng Nhân - Warm & Deep Storyteller` (`suTVCcP9E3x5q1uX2iMu`) · `K1` một người kể, biến tấu nhẹ Cassim (`T08`, `T12`). | Không tự đổi sang giọng khác (`Tung Anh` giữ làm ghi nhận tham chiếu cũ). |
| Model | eleven_v4, language_code=vi, Request Stitching trong beat; stability=0.42, similarity_boost=0.78, theo Long nếu được duyệt. | Không ép speed; nếu dùng local/fallback không tương thích tag, strip §4 tự động. Không phát sinh stream thứ hai. |
| Tốc độ | Tổng `22` WAV đo thực `73,76 s` lời đọc + `6,94 s` khoảng nghỉ & End Card = **`80,70 s`** (khớp khung `CH-1` `60–90 s`). | Đã đo trên `22` WAV ở §5a và `VP-046_vi/timeline.json` (`80,70 s`). |
| Audio Tags | 14/22 ID; chỉ dùng whitelist 15 tag đã được Long kiểm thử; 0 tag ngoài allowlist trong payload. | Không gắn tag vào mọi câu; không coi lịch sử STT là PASS bản mới. |
| Phụ đề / nhạc | Voice rõ; phụ đề trơn trong safe zone 9:16. Foley thưa và nhạc nền nếu có được duyệt theo Long, giảm nền ở câu đùa/đỉnh suspense. | Không sử dụng clip/audio meme, laugh track, nhạc nền phủ lời. |

### 1b. Voice direction
> Đây là trailer kể chuyện, không phải bản đọc dữ kiện. Người kể như bạn vừa kể cảnh hài vừa tự nhận ra hậu quả. Hóm hỉnh ở đoàn la và quên mật khẩu, hạ xuống ở T17; Cassim biến tấu tự tin ở lời thoại T08/T12, không cartoon overacting. Dừng ở nguy hiểm, không bật mí kết cục, không kể lịch sử văn bản.

## 2. Pronunciation / glossary
| Từ | Mốc | Lưu ý |
| :--- | :--- | :--- |
| Cassim | T04/T07/T14/T21 | Theo Long: ca-xim, đọc nhất quán. |
| Ali Baba | T04/T22 | a-li ba-ba. |
| server | T15 | Đọc tự nhiên như giao tiếp Việt; nếu TTS khó nghe, sửa cả 05 và 05b sau Owner duyệt. |
| bá khí | T06 | Hơi nhấn, không hô khẩu hiệu. |
| Vừng / lúa mạch / lúa mì | T08/T12/T14 | Rõ từng đáp án, đúng mạch hài. |

## 3. Single-Stream & Sound Descriptors (D-212/D-237)

- §4 là nguồn payload duy nhất, không mã evidence, SSML/pause tag, cue âm thanh hay ID trong code block. Với engine không hỗ trợ tag, rút CLEAN bằng strip_voice_tags.py --markdown.
- Nhịp kể theo beat, không tách quá nhiều khoảng nghỉ giữa ID. Tổng khoảng đệm dự kiến 8s bao gồm màn cuối; các marker trong sound cue là gợi ý, không cộng lặp.
- Mức căng: T01–03 tò mò, T04–11 châm nhẹ/ kỳ ảo, T12–16 hài tỉnh bơ, T17–21 nghiêm, T22 gợi mở. Không SFX ghê rợn hay hài sau T17. 
- Foley khớp hình/giọng; vị trí vó ngựa và cửa đá dùng cùng màu âm với Long. 
- Không fake tag: chỉ allowlist 15 thẻ đã duyệt trong Long. Không tự thêm whisper/laugh/pause.
- Các ID tương ứng Long trong bảng mapping chỉ phục vụ đối chiếu, không phải yêu cầu reuse WAV. Dùng lại take Long chỉ khi **lời + tag + voice + context thực sự cho chất lượng ngang**, không ghi đè tên ở Long.

---

## 4. Kịch bản Giọng đọc theo Beat (Single Source + Audio Tags)

### `B01` (`0:00–0:09.54` · `32` tiếng · đo WAV `9,12 s` + `0,42 s` nghỉ) — Một kho vàng, một cái tên · `T01–T03`
- **5 chiều diễn xuất (`Voice-Acting §1`):** *Tông & mục tiêu:* tò mò khơi nghịch lý kẹt hang · *Nhịp & ngắt:* vào nhanh `0,08 s`, dừng `0,09 s` trước `T03` · *Điểm nhấn:* `"một loại hạt"`, `"đúng cái tên đó"` · *Khoảng lặng:* `0,25 s` sau `T03` · *Tránh:* gào kịch tính hoặc cười mỉa sớm.
- **Âm thanh / nhịp beat:** Room tone `SFX-25`, nhạc `BGM-01` vào `0,25 s`; gió `SFX-42` J-cut ở `09,36 s`.

**`T01`** (`Narrator`) -> `voice/T01_narrator_b01.wav` *(`Hook tức thì. Tập trung vào Cassim, cửa đá đóng; không gào.`)*
```text
[surprised] Cả kho vàng ngay trước mắt, nhưng ông anh này lại không thể ra ngoài.
```

**`T02`** (`Narrator`) -> `voice/T02_narrator_b01.wav` *(`Gọn, để đối lập vàng và một từ; không hiện đáp án.`)*
```text
Để thoát, ông chỉ cần nhớ tên một loại hạt.
```

**`T03`** (`Narrator`) -> `voice/T03_narrator_b01.wav` *(`Hạ cuối như một sự trớ trêu quá hiển nhiên; không cười giả.`)*
```text
[dryly] Và ông quên đúng cái tên đó.
```


### `B02` (`0:09.54–0:21.84` · `38` tiếng · đo WAV `11,84 s` + `0,46 s` nghỉ) — Ông anh chuẩn bị chuyến lớn · `T04–T06`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* giới thiệu anh trai tự đắc đối lập sự cố nhỏ · *Nhịp & ngắt:* đều nhịp kể `T04–T05`, chững `0,09 s` trước `T06` · *Điểm nhấn:* `"mười con la"`, `"bá khí"` (nói nghiêm tỉnh như thật) · *Khoảng lặng:* `0,25 s` sau `T06` · *Tránh:* cười thành tiếng hay nhấn như TVC.
- **Âm thanh / nhịp beat:** Gió `SFX-42`; nhường khoảng chữ sạch cho `T06` `"bá khí"`, không fanfare.

**`T04`** (`Narrator`) -> `voice/T04_narrator_b02.wav` *(`Thông tin tối thiểu, đưa thẳng về hành động.`)*
```text
Ông là Cassim, anh trai của Ali Baba.
```

**`T05`** (`Narrator`) -> `voice/T05_narrator_b02.wav` *(`Tự tin, rõ đoàn la; không giải thích toàn bộ nguồn kho vàng.`)*
```text
Vừa biết em mình có kho báu, ông chuẩn bị hẳn mười con la kéo rương, rồi đi tìm cái hang.
```

**`T06`** (`Narrator`) -> `voice/T06_narrator_b02.wav` *(`Khen mỉa nhẹ, visual gánh rương; không nhạc meme.`)*
```text
[mischievously] Nhìn đội hình vận chuyển, đúng là bá khí.
```


### `B03` (`0:21.84–0:32.23` · `29` tiếng · đo WAV `9,68 s` + `0,71 s` nghỉ) — Cánh cửa mở rồi đóng · `T07–T09`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* chắc chắn, kỳ ảo mà thực · *Nhịp & ngắt:* dứt câu lệnh `T08`, chừa `0,34 s` cho cửa mở trước `T09` · *Điểm nhấn:* `"Vừng ơi, mở ra!"` · *Khoảng lặng:* `0,28 s` sau `T09` · *Tránh:* làm méo giọng nhân vật quá lố.
- **Âm thanh / nhịp beat:** `SFX-47` bước chân `22,11 s`; cửa đá `SFX-41` mở `27,33 s` và khép `31,64 s` dập gió `SFX-42`.

**`T07`** (`Narrator`) -> `voice/T07_narrator_b03.wav` *(`Tạo setup, chuyển kỳ ảo.`)*
```text
Trước vách đá, Cassim đọc đúng câu thần chú em trai đã nói.
```

**`T08`** (`Narrator / Cassim`) -> `voice/T08_thoai_b03.wav` *(`Giọng Cassim chắc; sau thoại chừa một nhịp cho cửa.`)*
```text
[confident] Vừng ơi, mở ra!
```

**`T09`** (`Narrator`) -> `voice/T09_narrator_b03.wav` *(`Âm cửa khép cho cảm giác đã vào sâu; không báo trước kết cục.`)*
```text
Cửa mở. Ông bước vào, cánh cửa đá khép lại sau lưng.
```


### `B04` (`0:32.23–0:43.66` · `35` tiếng · đo WAV `11,12 s` + `0,31 s` nghỉ) — Đến lúc ra về · `T10–T12`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* nặng vật chất rồi tự mãn bình thản · *Nhịp & ngắt:* kéo dài nhịp ở `T10`, khô gọn ở `T11`, hô dứt khoát `T12` · *Điểm nhấn:* `"đăng xuất"`, `"Lúa mạch ơi, mở ra!"` · *Khoảng lặng:* **`0,82 s` im tuyệt đối sau `T12`** · *Tránh:* cười cợt trước khi hụt.
- **Âm thanh / nhịp beat:** `SFX-25` hang; ngắt sạch toàn bộ nhạc/nền tại `43,66 s` (`SIL-01`).

**`T10`** (`Narrator`) -> `voice/T10_narrator_b04.wav` *(`Cho kho báu hiện ra; nhìn hành động tham lấy thêm, không phán xét dài.`)*
```text
Vàng bạc chất đầy trước mắt. Ông kéo các bao vàng đến cửa, tính xem còn nhét thêm được bao nhiêu.
```

**`T11`** (`Narrator`) -> `voice/T11_narrator_b04.wav` *(`Chốt như việc thường ngày, liên hệ password.`)*
```text
[dryly] Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
```

**`T12`** (`Narrator / Cassim`) -> `voice/T12_thoai_b04.wav` *(`Cassim tự tin; tạo contrast với im lặng.`)*
```text
[confident] Lúa mạch ơi, mở ra!
```


### `B05` (`0:43.66–0:57.92` · `41` tiếng · đo WAV `12,64 s` + `1,62 s` nghỉ) — Mật khẩu sai · `T13–T16`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* trơ hụt → thử dồn → khô bất lực · *Nhịp & ngắt:* `T13` ngắn trần; `T14` nhanh dần qua tên hạt; `T15–16` *deadpan* đều · *Điểm nhấn:* `"Không có gì xảy ra."`, `"server gốc"`, `"quên mật khẩu"` · *Khoảng lặng:* `0,82 s` trước `T13` & `0,38 s` sau `T16` · *Tránh:* tiếng máy giả/robot hay cười phá.
- **Âm thanh / nhịp beat:** `T13` giọng trần; `SFX-25` cực thấp từ `T14`; không beep/stinger.

**`T13`** (`Narrator`) -> `voice/T13_narrator_b05.wav` *(`Hụt thật, không nhấn quá lố.`)*
```text
[surprised] Không có gì xảy ra.
```

**`T14`** (`Narrator`) -> `voice/T14_narrator_b05.wav` *(`Tăng nhẹ nhịp, ngắt giữa ví dụ; không biến thành montage quá dài.`)*
```text
[confused] Cassim thử lại. Lúa mì. Rồi cả một danh sách ngũ cốc.
```

**`T15`** (`Narrator`) -> `voice/T15_narrator_b05.wav` *(`Giọng thông báo lỗi tỉnh bơ, không giả tiếng máy.`)*
```text
[dryly] Dữ liệu không khớp với server gốc. Truy cập bị từ chối.
```

**`T16`** (`Narrator`) -> `voice/T16_narrator_b05.wav` *(`Callback, giọng khô; dừng hài sau câu.`)*
```text
[dryly] Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
```


### `B06` (`0:57.92–1:10.30` · `36` tiếng · đo WAV `11,20 s` + `1,18 s` nghỉ) — Âm thanh phía bên kia · `T17–T20`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* `[NO-HUMOR ZONE]` nghiêm lại, tỉnh táo nhận nguy cơ · *Nhịp & ngắt:* hạ cao độ, dứt ngắn ở `T20` · *Điểm nhấn:* `"một từ"`, `"vó ngựa"`, `"đã trở về"` · *Khoảng lặng:* `0,49 s` giữa `T19` và `T20` để nghe vó trước hình · *Tránh:* hài tiếp hoặc gào bi lụy.
- **Âm thanh / nhịp beat:** `BGM-02` (`bgm-nohumor-58-80.mp3`) vào `58,26 s`; vó `SFX-35` vào `67,78 s` trước `VA-11` (`68,16 s`).

**`T17`** (`Narrator`) -> `voice/T17_narrator_b06.wav` *(`Hạ nhịp từ tò mò sang bế tắc.`)*
```text
Mới phút trước ông còn lo không đủ rương.
```

**`T18`** (`Narrator`) -> `voice/T18_narrator_b06.wav` *(`Nén giọng, để khán giả nhận ra hậu quả.`)*
```text
[thoughtful] Giờ cả kho vàng cũng chẳng giúp ông nhớ nổi một từ.
```

**`T19`** (`Narrator`) -> `voice/T19_narrator_b06.wav` *(`Giọng thấp, mở SFX thực sau lời; không hài tiếp.`)*
```text
[sober] Rồi bên kia vách đá vọng lại tiếng vó ngựa.
```

**`T20`** (`Narrator`) -> `voice/T20_narrator_b06.wav` *(`Nói ngắn và chắc, hình ngoài cửa không tiết lộ kết cục.`)*
```text
[sober] Băng cướp đã trở về.
```


### `B07` (`1:10.30–1:20.70` · `26` tiếng · đo WAV `8,16 s` + `2,24 s` nghỉ/CTA) — Cliffhanger và cầu sang Long · `T21–T22`
- **5 chiều diễn xuất:** *Tông & mục tiêu:* treo câu chuyện sang tập dài, ấm mà bất an · *Nhịp & ngắt:* giữ chậm `T21`, gợi mở `T22` · *Điểm nhấn:* `"sau cánh cửa ấy"`, `"về tận cửa nhà"` · *Khoảng lặng:* `2,00 s` cuối cho End Card chữ · *Tránh:* giọng rao bán hàng/like-sub.
- **Âm thanh / nhịp beat:** `SFX-25` chuyển sang `AMB-HOUSE` (`amb-house-night.mp3`) quanh `S16B` (`77,34 s`); `BGM-02` fade hết `80,70 s`.

**`T21`** (`Narrator`) -> `voice/T21_narrator_b07.wav` *(`Chốt nguy hiểm, chừa im ngắn.`)*
```text
Còn Cassim vẫn đang đứng sau cánh cửa ấy.
```

**`T22`** (`Narrator`) -> `voice/T22_narrator_b07.wav` *(`Gợi chuyện lớn hơn; cut đen hoặc frame hold dẫn video dài.`)*
```text
[curious] Và từ đây, vận may của Ali Baba bắt đầu kéo rắc rối về tận cửa nhà.
```

---

## 4a. Mapping sang Long (ngoài payload, không reuse tự động)

| Short ID | Long Rev 2.6 / ý nguồn |
| :--- | :--- |
| T01 | SC-05 T066–077 |
| T02 | SC-05 T064/T077 |
| T03 | SC-05 T069–077 |
| T04 | SC-02 T013 |
| T05 | SC-04 T060–062 |
| T06 | SC-04 T063 |
| T07 | SC-05 T065 |
| T08 | SC-03 T029 / SC-05 T065 |
| T09 | SC-05 T066 |
| T10 | SC-05 T067 |
| T11 | SC-05 T068 |
| T12 | SC-05 T069 |
| T13 | SC-05 T070 |
| T14 | SC-05 T071–073 |
| T15 | SC-05 T074 |
| T16 | SC-05 T075 |
| T17 | SC-05 T076 |
| T18 | SC-05 T077 |
| T19 | SC-05 T078 |
| T20 | SC-05 T079 |
| T21 | SC-05 T079 |
| T22 | SC-05→SC-07, lời bình mới |

## 5. Voice Quality Gate & Handoff

| Hạng mục | Kết quả |
| :--- | :--- |
| Đồng bộ | Đã chạy `check_voice_sync.py` (`OK · [SINGLE_STREAM] §3b=0, §4=22, §4b=0, tagged=14 (63.6%), script_diff_count=0`) và `strip_voice_tags.py --markdown --check` (`0` tag cấm/ngoài allowlist); `7` beat, `2` thoại. |
| Thời lượng | 73,76 s lời đọc. Bản ghép kiểm giọng 79,46 s. Xem §5a. |
| Take | Đủ 22 WAV cho trailer. Mỗi tệp ứng với một ID ở §4. |
| Nghe QC | Hook 0–3s; nghe nụ cười trong giọng T06/T11; punchline T12–16; T17 hạ tông; silent gap T20/21; không đọc tag thành chữ. |
| Quyết định | Chờ Owner nghe take đã tạo. Đo 60–90 s trên bản dựng, mix, kiểm điện thoại và bổ sung video liên quan khi xuất bản. |

### 5a. Đo WAV và đối chiếu Scribe

- **Fact · Đo trên các WAV bên dưới (2026-12-16).** Eleven v4, K1, tiếng Việt, stability 0,42 và similarity_boost 0,78. Request Stitching dùng câu liền kề trong cùng beat. Nguồn MP3 44,1 kHz/192 kbps chuyển thành WAV PCM 16-bit, mono, 44,1 kHz. Tổng 22 tệp là **73,76 s**. Đỉnh mẫu của bản nghe thử là **−2,2 dBFS**. T01 vượt −42 dBFS ở **0,088 s** trong tệp WAV.
- **Fact · Scribe v2 (2026-12-16).** Bản nghe kiểm **79,46 s** ghép 22 WAV, nghỉ 0,20 s giữa các câu trong beat và 0,45 s giữa các beat. Sau khi bỏ dấu câu, phân biệt hoa thường và tag ở văn bản nguồn, 20/22 câu trùng nguyên lời. T04/T22 trùng khi chuẩn hóa cách viết Alibaba thành Ali Baba. Scribe ghi nhận 0 tag bị đọc thành chữ.
- **Fact · Thời lượng timeline `VP-046_vi` (`2026-12-17`).** Tổng `73,76 s` WAV (`T01..T22`) + `6,94 s` khoảng nghỉ, `SIL-01` (`0,82 s`), khoảng im cuối & End Card `2,00 s` = **`80,70 s`** (đồng bộ `05_SCRIPT`, `06`, `06b` và `timeline.json`).
- **Open question · Owner nghe ở 1×.** Xác nhận phát âm Cassim, Ali Baba và server, nhịp gây cười T12–T16, điểm hạ giọng sau T16 và khoảng nghỉ T20–T21.

| Câu | Tệp WAV | Giây | Đối chiếu Scribe |
| :--- | :--- | ---: | :--- |
| T01 | [T01_narrator_b01.wav](voice/T01_narrator_b01.wav) | 3,68 | Khớp |
| T02 | [T02_narrator_b01.wav](voice/T02_narrator_b01.wav) | 2,80 | Khớp |
| T03 | [T03_narrator_b01.wav](voice/T03_narrator_b01.wav) | 2,64 | Khớp |
| T04 | [T04_narrator_b02.wav](voice/T04_narrator_b02.wav) | 2,88 | Scribe ghi liền Alibaba |
| T05 | [T05_narrator_b02.wav](voice/T05_narrator_b02.wav) | 5,76 | Khớp |
| T06 | [T06_narrator_b02.wav](voice/T06_narrator_b02.wav) | 3,20 | Khớp |
| T07 | [T07_narrator_b03.wav](voice/T07_narrator_b03.wav) | 3,84 | Khớp |
| T08 | [T08_thoai_b03.wav](voice/T08_thoai_b03.wav) | 1,52 | Khớp |
| T09 | [T09_narrator_b03.wav](voice/T09_narrator_b03.wav) | 4,32 | Khớp |
| T10 | [T10_narrator_b04.wav](voice/T10_narrator_b04.wav) | 6,16 | Khớp |
| T11 | [T11_narrator_b04.wav](voice/T11_narrator_b04.wav) | 3,04 | Khớp |
| T12 | [T12_thoai_b04.wav](voice/T12_thoai_b04.wav) | 1,92 | Khớp |
| T13 | [T13_narrator_b05.wav](voice/T13_narrator_b05.wav) | 1,12 | Khớp |
| T14 | [T14_narrator_b05.wav](voice/T14_narrator_b05.wav) | 4,32 | Khớp |
| T15 | [T15_narrator_b05.wav](voice/T15_narrator_b05.wav) | 3,68 | Khớp |
| T16 | [T16_narrator_b05.wav](voice/T16_narrator_b05.wav) | 3,52 | Khớp |
| T17 | [T17_narrator_b06.wav](voice/T17_narrator_b06.wav) | 2,64 | Khớp |
| T18 | [T18_narrator_b06.wav](voice/T18_narrator_b06.wav) | 3,52 | Khớp |
| T19 | [T19_narrator_b06.wav](voice/T19_narrator_b06.wav) | 3,20 | Khớp |
| T20 | [T20_narrator_b06.wav](voice/T20_narrator_b06.wav) | 1,84 | Khớp |
| T21 | [T21_narrator_b07.wav](voice/T21_narrator_b07.wav) | 2,80 | Khớp |
| T22 | [T22_narrator_b07.wav](voice/T22_narrator_b07.wav) | 5,36 | Scribe ghi liền Alibaba |
