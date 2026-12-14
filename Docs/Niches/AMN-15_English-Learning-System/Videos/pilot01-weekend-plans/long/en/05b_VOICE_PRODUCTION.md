# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`~220s = 3m40s`)
- **Ngôn ngữ:** Tiếng Anh (English)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 (`v2.3` cập nhật `2026-12-10` theo `v2.21 Narrative Clarity & Guided Learning Pass`)
- **Trạng thái:** 🟡 v2.23 · Đã nhận 9 take pickup. Archel là giọng Leo. Đã nhận thêm ORI-06 by Archel để nghe thử; hai take hook thử còn thiếu. Xem §6.

---

## 1. Cấu hình Giọng đọc (ElevenLabs Text-to-Dialogue)
- **Gemma:** `Jessica - Playful, Bright, Warm`
- **Cap (và giọng đáp mẫu tham khảo ở `B08`):** `Mark - Natural Conversations`
- **Công khai AI (`C5 d`):** `"Narration: AI voice"` trong mô tả video.

## 2. Bản Text Copy-Paste Chuẩn ElevenLabs (`CH-4`, `CH-6`)
*(Tên giọng đặt **NGOÀI** khung; trong khung chỉ chứa `[tag cảm xúc]` và lời thoại tiếng Anh.)*

### Block 1 — `SEQ-01` & `SEQ-02` (`B01–B04`: Tối thứ Sáu → Sáng thứ Bảy)

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[upbeat, excited] Five fifty-five! Ready to go— [curious] Huh? A text?
```

**Cap (`Mark - Natural Conversations`):**
```text
[stressed, apologetic] Hey Gemma, I'm so sorry—something came up at work. [hopeful, warm] Can we take a rain check on tonight? Tomorrow at ten?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[disappointed sigh, then warm] Oh... okay. Tomorrow at ten works.
```

*(Chèn `SFX-04` mưa rơi + match cut đồ ngủ ở `B03`)*

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[surprised chuckle, relaxed] Honestly? Not bad at all.
```

**Cap (`Mark - Natural Conversations`):**
```text
[warm, apologetic] Morning! Sorry again about last night. What did you end up doing?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[bright, amused] With that rain, I ended up watching a whole show in my pajamas. It was pretty chill.
```

---

### Block 2 — `SEQ-03` & `SEQ-04` (`B05–B07`: Triển lãm đóng cửa → Chợ nghệ thuật → Callback)

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[excited, fast] Okay! First the art exhibit, then lunch, then the bookshop—
```

*(Giữ `1.0s` deadpan silence trước lượt Cap)*

**Cap (`Mark - Natural Conversations`):**
```text
[dry deadpan, calm] Gemma... maybe let's not lock every minute. [relaxed] Let's just play it by ear.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[laughing, conceding] Okay, fair. But the art exhibit first!
```

*(Chèn bước chân dừng trước biển `CLOSED` ở `B06`)*

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[deflated] Wait... it's closed? [sigh] My whole list...
```

**Cap (`Mark - Natural Conversations`):**
```text
[observant, upbeat] Hey, look across the street. Street art market. Want to check it out?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[brightening] Yes! Look at those posters—I ended up finding something even better!
```

**Cap (`Mark - Natural Conversations`):**
```text
[playful, curious] So... what's next on your schedule?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[smiling, relaxed] No schedule. Let's play it by ear.
```

**Cap (`Mark - Natural Conversations`):**
```text
[warm chuckle] Now we're talking.
```

---

### Block 3 — `PHASE-05` (`B08`: `POV Transfer` + Đáp mẫu)

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[cheerful, inviting] Hey! A bunch of us are grabbing lunch—want to come?
```

*(Trên timeline giữ **`7.0s` im lặng** cho Free Response trước khi phát câu đáp mẫu)*

**Cap (`Mark - Natural Conversations` — giọng đáp mẫu tham khảo):**
```text
[polite, genuinely apologetic] I'd love to, but something came up—can I take a rain check?
```

---

## 3. Đo lường Thực tế File Giọng ElevenLabs Đã Thu (`assets/audio/` — `2026-12-03`)

| Tệp gốc ElevenLabs (`44.1 kHz mono`) | Phạm vi (`05 v2.0`) | Thời lượng đo (`ffprobe`) | Độ lớn (`ebur128`) | Clip tách lượt (`assets/audio/lines/`, `48 kHz mono`) |
| :--- | :---: | :---: | :---: | :--- |
| `VO-L01_block1_b01-b04.mp3` (`439,911 B`) | `B01–B04` (`7` lượt tách) | `26.44s` | `-22.9 LUFS` | `T01a` (`2.55s`), `T01b` (`1.64s`), `T02` (`6.78s`), `T03` (`3.60s`), `T04` (`2.60s`), `T05` (`4.24s`), `T06` (`5.03s`) |
| `VO-L02_block2_b05-b07.mp3` (`529,354 B`) | `B05–B07` (`9` lượt tách) | `32.03s` | `-24.0 LUFS` | `T07` (`3.78s`), `T08` (`4.64s`), `T09` (`3.81s`), `T10` (`4.21s`), `T11` (`3.76s`), `T12` (`4.96s`), `T13` (`2.40s`), `T14` (`2.40s`), `T15` (`2.06s`) |
| `VO-L03_block3_b08-transfer.mp3` (`128,950 B`) | `B08` (`2` lượt tách) | `7.00s` | `-24.0 LUFS` | `T16` (`3.07s`), `T17` (`3.93s`) |
| `VO-L04_block4_recall-ending.mp3` (`313,270 B`) | `B07b` + `B09` (`MF-11`) | `18.52s` | `-23.2 LUFS` | `T18` (`4.23s`), `T19` (`2.51s`), `T21` (`2.81s`), `T22` (`3.98s`), `T23` (`2.46s`), `T24` (`1.53s`), `T25` (`1.01s`) · *(ElevenLabs bỏ sót 1 câu Recall 3 `"So, what happened to my cozy night?"`, xử lý sạch bằng câu gốc `T20` của Cap `"What did you end up doing?"` `1.26s` + `R01..R05` đáp án trích thẳng từ `VO-L01/02`)* |
| **Tổng lời thoại bản Long `4-Phase` đã đo** | **`31` clip (`T01a..T25`, `R01..R05`)** | **`83.98s`** *(gồm `65.46s` `VO-L01..03` + `18.52s` `VO-L04`)* | *(Chuẩn hóa `-14 LUFS` khi mix)* | Khớp `05_SCRIPT.md v2.1`, đáp án Recall dùng chính file thoại gốc |

---

## 4. Block 4 Bổ sung Cần Gen cho `Phase 02 (Comic Recall)` & `Phase 04 (MF-11 Ending)` (`v2.1`)

*(Chỉ cần gen thêm đúng `1` block ngắn này trên ElevenLabs `Jessica` + `Mark` — `5` câu đáp án ở `Comic Recall` sẽ cắt trực tiếp từ `T02`, `T06`, `T14` của `VO-L01/02` để giữ 100% ngữ điệu thật trong truyện!)*

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[playful, quizzical] Quick rewind—remember Friday night? Why did Cap miss it?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[curious, bright] And how did he ask to meet another day?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[warm chuckle] So, what happened to my cozy night?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[upbeat, teasing] Saturday morning at the café—how was it?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[relaxed smile] No checklist! What do you say when plans stay flexible?
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[warm, playful] So... same time next weekend?
```

**Cap (`Mark - Natural Conversations`):**
```text
[relaxed, amused] Let's play it by ear.
```

**Gemma (`Jessica - Playful, Bright, Warm`):**
```text
[light laugh, warm]
```

## 4. Final Pacing · take mới S04–S09 và phần học

- **Preset ElevenLabs.** Gemma dùng Jessica – Playful, Bright, Warm. Cap dùng Mark – Natural Conversations. Cả hai dùng Eleven v4, stability 27 và similarity 75 theo preset trên phiên sản xuất. File export MP3 mono 44,1 kHz. Bản cắt timeline là MP3 mono 48 kHz ở tốc độ nguồn.
- **S04–S09.** `FP01…FP60` theo thứ tự thoại trong storyboard §5.2. Batch Gemma S04, Gemma S05–S09 và Mark S05–S09. `FP31` và `FP55` lấy từ batch thu lại để có trọn câu chuyển hướng và callback. Tách khoảng nghỉ giữa lượt trên timeline. Giữ dấu ngắt trong take, chẳng hạn giữa hai câu của Cap ở S06c.
- **Lời dẫn học.** `T16–T22` dùng các take mới tương ứng. Recall 4 hỏi về tối thứ Sáu. Listen Again và Recall dùng `FP09` cho *ended up*, câu trích từ `FP12` cho *pretty chill*, và câu trích từ `FP55` cho *play it by ear*. Hai câu dời hẹn lấy từ opening baseline. Lời chào và tiếng cười cuối giữ từ take hiện có.
- **Nguồn.** [Export gốc từ ElevenLabs](../../assets/audio/final-pacing-source/) · [Take đã tách](../../assets/audio/lines/final-pacing/) · [Timeline ráp thử](timeline.final-pacing.json) · [Chỉ đạo và kiểm pacing](../06_VISUAL_STORYBOARD.md#8-bản-dựng-final-pacing-và-qc)

### S05a · Pickup Leo ở cửa quán

- **`FP-LEO01` · Đã nhận.** Owner chốt **Archel – Calm, Clear Narrator** là voice của Leo. Lời chào ấm, tự tin, như nói với khách quen. Anh vừa xoay biển OPEN vừa thấy Gemma, chào như khách quen. Một hơi nói, nhấn nhẹ tên Gemma, cuối câu tự nhiên như chỉ đường. Giữ nét vui ở đầu câu và tránh gọi lớn. Export riêng take khô, không nhạc hoặc ambience vào file `FP-LEO01.mp3`. Take xuất dài 3,004 s. Căn điểm ra vào theo âm đầu/cuối; ưu tiên giữ mặt tiền và ngưỡng cửa đủ đọc lời chào trước khi room tone café lên.

```text
Morning, Gemma! Cap’s already inside.
```

---

## 5. Pickup Bổ sung cho v2.21

*Phạm vi:* **Narrative Clarity & Guided Learning Pass (`v2.21`)** — `8` file thoại bổ sung *(Đã nhận 7 take Jessica và 1 take ORI-06 bằng Archel để nghe thử)*.

> **Giữ nguyên cấu hình ElevenLabs đã duyệt (`CH-4`):** Giọng **`Jessica - Playful, Bright, Warm`** (`Eleven v4`, `stability: 27`, `similarity: 75`, export `MP3 mono 44.1 kHz`, chuyển sang `48 kHz mono` trong timeline; **không** đổi preset hay thêm giọng thứ ba). Xuất thành `8` clip tách rời dưới `assets/audio/lines/v221/`.

| Mã Pickup | Tệp đích (`assets/audio/lines/v221/`) | Vị trí & Mốc timing trên Timeline | Ghi chú diễn xuất |
| :--- | :--- | :--- | :--- |
| `FP-S04-01` | `FP-S04-01_gemma_disappointment.mp3` | `S04 Beat 01` (`2–3s` Disappointment, sau dư âm cuộc gọi) | Hạ điện thoại, thở dài nhẹ đầu câu, hơi hụt hẫng nhưng tự nhiên |
| `FP-S04-02` | `FP-S04-02_gemma_actually.mp3` | `S04 Beat 02` (`2–3s` A new idea, mắt nhìn sofa/bếp) | Ngừng ngắn rồi ánh mắt sáng lên; mở ý tưởng tinh nghịch |
| `ORI-01` | `ORI-01_story_to_notebook.mp3` | `CHAPTER 01 → 02` (`TR-27`, trên trang mở Notebook, trước CK đầu) | Ấm, tò mò, thân thiện theo take thật |
| `ORI-02` | `ORI-02_notebook_to_listen.mp3` | `CHAPTER 03` (`TR-29`, trước câu nghe sạch đầu tiên) | Rõ ràng, nhẹ nhàng, không vội; chừa settling trước câu mẫu |
| `ORI-03` | `ORI-03_listen_pass1_to_pass2.mp3` | `LISTEN AGAIN` (`TR-30`, giữa Pass 1 và Pass 2 transcript) | Tươi tắn khích lệ; kết hoàn toàn trước khi hiện/phát Pass 2 |
| `ORI-04` | `ORI-04_listen_to_recall.mp3` | `CHAPTER 04` (`TR-31`, trên trang mở Recall, trước câu hỏi đầu) | Vui vẻ, thân mật, không áp lực thi cử; trước câu hỏi `T18` |
| `ORI-05` | `ORI-05_recall_to_your_turn.mp3` | `CHAPTER 05` (`TR-33`, trước khi Gemma bước vào mời trong POV) | Ấm áp, khích lệ tự tin; kết thúc trước `T16` (`MF-10`) |
| `ORI-06` | `ORI-06_your_turn_to_summary.mp3` | `CHAPTER 06` (`TR-34`, ngay khi Summary 5 cụm đã ổn định) | Khen nhẹ & gợi mở; giữ nguyên `22s` Summary sau khi lời dẫn hết |

**Wording thu v2.22.** Gemma tự nói, nhịp đổi theo cảm xúc, tự trêu nhẹ ở FP-S04-01. Learning Guide dùng cùng Jessica, ấm, đều và ngắt theo cụm ý. Cả hai giữ nguyên cấu hình và tên file bên trên.

### Khối Text Copy-Paste ElevenLabs (`Jessica - Playful, Bright, Warm`)

**`FP-S04-01` (`S04 Beat 01`):**
```text
[quiet sigh, slightly deflated] Well... there goes my Friday night.
```

**`FP-S04-02` (`S04 Beat 02`):**
```text
[pauses softly, eyes brightening with a small idea] Actually...
```

**`ORI-01` (`Story → The Corner Notebook`):**
```text
[warm, curious, friendly companion] Plans changed, but they still had a good time! Let's open our notebook and look at five useful phrases from the story.
```

**`ORI-02` (`Notebook → Listen Again`):**
```text
[clear, calm, encouraging] Let's listen again. First, just listen. Then we'll listen with the words on screen.
```

**`ORI-03` (`Listen Again Clean → Transcript`):**
```text
[bright, reassuring] This time, follow the words as you listen.
```

**`ORI-04` (`Listen Again → Comic Recall`):**
```text
[playful, light warmth] Ready for a little challenge? Look at each scene and try to remember the phrase. You'll have a few seconds before the answer appears.
```

**`ORI-05` (`Comic Recall → Your Turn`):**
```text
[warm, inviting, gentle confidence] Now it's your turn! Imagine you're sitting across from Gemma. Listen to her question, then answer out loud. It's okay to make mistakes.
```

**`ORI-06` (`Your Turn → Summary`):**
```text
[proud, friendly closing] Nice work! Here are today's five phrases. Take a moment to read them again. Which one will you use this week?
```


## 6. Kiểm kho thoại v2.23

Đợt nhận 2026-12-10, Owner xác nhận Leo = **Archel – Calm, Clear Narrator**. Chín export đính kèm dùng metadata tên file `v4 / stability 38 / similarity 75`. Các take Jessica/Mark cũ vẫn giữ cấu hình theo hồ sơ nguồn. Giữ nguyên byte của chín MP3 mới và nhận diện lời tại máy cục bộ. Thời lượng dưới đây lấy từ ffprobe của file xuất, gồm khoảng đầu/cuối, chưa dùng làm mốc cắt.

| Cue | Voice | File đã lưu | Giây | Ghi chú |
|---|---|---|---:|---|
| FP-S04-01 | Jessica | [FP-S04-01_gemma_disappointment.mp3](../../assets/audio/lines/v221/FP-S04-01_gemma_disappointment.mp3) | 4.441 | Kiểm thêm đầu câu; ASR nhận hai lần “well”. |
| FP-S04-02 | Jessica | [FP-S04-02_gemma_actually.mp3](../../assets/audio/lines/v221/FP-S04-02_gemma_actually.mp3) | 1.567 | Nội dung đối chiếu khớp cue. |
| ORI-01 | Jessica | [ORI-01_story_to_notebook.mp3](../../assets/audio/lines/v221/ORI-01_story_to_notebook.mp3) | 7.079 | Nội dung đối chiếu khớp cue. |
| ORI-02 | Jessica | [ORI-02_notebook_to_listen.mp3](../../assets/audio/lines/v221/ORI-02_notebook_to_listen.mp3) | 5.799 | Nội dung đối chiếu khớp cue. |
| ORI-03 | Jessica | [ORI-03_listen_pass1_to_pass2.mp3](../../assets/audio/lines/v221/ORI-03_listen_pass1_to_pass2.mp3) | 2.926 | Nội dung đối chiếu khớp cue. |
| ORI-04 | Jessica | [ORI-04_listen_to_recall.mp3](../../assets/audio/lines/v221/ORI-04_listen_to_recall.mp3) | 7.628 | Nội dung đối chiếu khớp cue. |
| ORI-05 | Jessica | [ORI-05_recall_to_your_turn.mp3](../../assets/audio/lines/v221/ORI-05_recall_to_your_turn.mp3) | 8.673 | Nội dung đối chiếu khớp cue. |
| T18-v223 | Jessica | [T18-v223.mp3](../../assets/audio/lines/v221/T18-v223.mp3) | 2.429 | Đọc đúng câu hỏi v2.23. |
| FP-LEO01 | Archel | [FP-LEO01.mp3](../../assets/audio/lines/v221/FP-LEO01.mp3) | 3.004 | Câu chào cửa quán. |


**ORI-06.** Đã có [take Archel](../../assets/audio/lines/v221/ORI-06_your_turn_to_summary_Archel-candidate.mp3), 7,628 s, đúng lời Summary. Đây là take ứng viên; ORI-01–05 đang dùng Jessica. Nếu tiếp tục dùng cùng giọng dẫn xuyên suốt, ORI-06 cần take Jessica. **Opening D** dùng voice hiện có; nếu triển khai hook mới, tạo hai take Jessica riêng:

- `OPEN_GEMMA_H01_meeting-cap.mp3` — `[excited, lightly teasing herself] I’m meeting Cap tonight. For once, I’m going to be early.`
- `OPEN_GEMMA_H02_too-much.mp3` — `[quiet, playful, thinking aloud] Too much?`

Khi ghép, giữ đủ 7 giây tự đáp sau T16 và 22 giây đọc sau ORI-06. Mười take mới đã nhập kho, các binding timeline chưa thay. [Foley và score còn mở](../06b_AUDIO_DESIGN.md#v223--kho-audio-thực-tế-và-pickup-còn-thiếu)


## 7. Pickup v2.24 · Gemma’s Goodbye

Đã nhận và ráp sáu take Owner cung cấp ngày 2026-12-12, gồm bốn take Jessica cho Gemma và hai take Mark cho Cap. Mỗi cue giữ một MP3 gốc trong [kho OUT](../../assets/audio/lines/v224-outro), với nguồn VA-823–828. [Timeline có giọng](timeline.outro-lineup-voice-v224.json) canh pose và phụ đề theo take. Giữ pickup `T18-v223` và Archel/Leo đã nhận. Với OUT-02, xác nhận đích pinned comment khi lên gói publish.

| File đích | Voice | Copy-paste |
|---|---|---|
| `OUT-01_gemma_before-you-go.mp3` | Jessica | [sudden bright realization, playful] Oh! Before you go! |
| `OUT-02_gemma_notebook.mp3` | Jessica | [excited but clear, warm invitation] Don’t forget your free Corner Notebook! The link’s in the pinned comment! |
| `OUT-03_cap_she-made-it.mp3` | Mark | [dry, affectionate, understated] She made it herself. |
| `OUT-04_gemma_cute.mp3` | Jessica | [proud, mischievous smile] And it’s really cute. Just saying! |
| `OUT-05-G_gemma_next-story.mp3` | Jessica | [bright, warm farewell] See you in the next story! |
| `OUT-05-C_cap_see-you.mp3` | Mark | [warm, quiet, faintly amused] See you. |

[Thứ tự và nhịp cut](../06_VISUAL_STORYBOARD.md#gemmas-goodbye--s10--tpl-07--tpl-08)


## 8. Pickup v2.25 · Lời dẫn Story Replay

Đã nhận và ráp [take Jessica VA-839](../../assets/audio/lines/v225/REPLAY-01_jessica_ready-to-watch-again.mp3), dài 8,20 s. Thẻ mở Story Replay dài 9,50 s. Take vào sau 0,24 s và nhạc mở dẫn sang lượt xem thứ hai. [Bản duyệt v2.25](../../owner-review/comic-story-replay/pilot01-v225-two-viewings.mp4).


## 9. Pickup v2.32 · The Corner Notebook

[20 file và prompt copy-paste](../../owner-review/notebook-v232/ELEVENLABS.md). 15 lượt nói trong ví dụ và năm câu dẫn chốt của Jessica. Dùng cấu hình Jessica và Mark đã có. ORI-01 và năm cue Notebook cũ giữ như nguồn truyện. Owner đã giao việc gen qua ElevenLabs MCP. Đã nhận 20/20 take Jessica và Mark professional trên `eleven_v4`, lưu theo tên đã chốt và canh lời vào [bản thử có giọng](../../owner-review/notebook-v232/notebook-v232-voiced.mp4). [Kiểm lời đọc](../../owner-review/notebook-v232/elevenlabs-audio-check.json).

## 10. Giọng dùng trong bản v2.37 · 2026-12-14

Giữ Jessica/Gemma, Mark/Cap và Archel/Leo của bản v2.36 ngoài các cửa sổ dưới đây. [Hồ sơ tạo qua MCP, file gốc, mốc lắp và số đo](../../owner-review/cap-voice-v237/README.md) là nguồn cho ba take B. Cấu hình stability/similarity của các batch trước nằm ở §4.1 và không được suy sang lời gọi MCP.

| Take dùng | Prompt đã gửi qua MCP (Mark, Eleven v4) | Phạm vi |
| :--- | :--- | :--- |
| `your-usual-B.mp3` | [matter-of-fact] Your usual. | FP03 ở Comic và Replay |
| `end-up-B.mp3` | Sorry again about last night. [conversational] So, what did you end up doing? | Thay toàn FP08 ở Comic và Replay |
| `see-you-B.mp3` | [casually] See you. | OUT-05-C ở Signature Outro |

Các chương, thoại và mốc của bản review tra ở [04](../04_STORY_ARCHITECTURE.md) và [05 §0](05_SCRIPT.md). Mục §7 phía trên giữ prompt cũ để truy nguồn của OUT-05-C v2.35.

## ORI-06 trong bản duyệt v2.39

Dùng [take Jessica](../../owner-review/qg7-audio-revision/ORI-06_jessica_candidate.mp3) ở 12:01,400–12:08,760. Sau khi file thoại hết, Summary còn nguyên tới ít nhất 12:31,400 (22,64 s). [Số đo thời gian](../../owner-review/qg7-audio-revision/v239-review-evidence.json).

## Trích thoại Notebook trong v2.40

Giữ hai take nguồn R01/R02. Ô trích đọc đúng “Something came up at work.” và “Can we take a rain check on tonight?”. Kiểm waveform độc lập tại 03:55,2145 (r = 0,99723) và 04:24,6145 (r = 0,99619). [Mốc ô trích và bảng rà lời phát](../../owner-review/qg7-audio-revision/v240-review-evidence.json).
