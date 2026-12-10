# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`~220s = 3m40s`)
- **Ngôn ngữ:** Tiếng Anh (English)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 (`v2.3` cập nhật `2026-12-10` theo `v2.21 Narrative Clarity & Guided Learning Pass`)
- **Trạng thái:** 🟡 `SYNCED v2.3` *(giữ `100%` cấu hình ElevenLabs `Jessica` & `Mark`; bổ sung danh mục `8` pickup mới `FP-S04-01..02` & `ORI-01..06` chờ thu)*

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

- **`FP-LEO01` · Chờ thu.** Dùng voice Leo, chất giọng trẻ, ấm và tự tin. Anh vừa xoay biển OPEN vừa thấy Gemma, chào như khách quen. Một hơi nói, nhấn nhẹ tên Gemma, cuối câu tự nhiên như chỉ đường. Giữ nét vui ở đầu câu và tránh gọi lớn. Export riêng take khô, không nhạc hoặc ambience vào file `FP-LEO01.mp3`. Dựng thử chừa 0,70–2,65 s tính từ đầu mặt tiền, căn lại theo take thật.

```text
Morning, Gemma! Cap’s already inside.
```

---

## 5. Pickup Bổ sung cho v2.21

*Phạm vi:* **Narrative Clarity & Guided Learning Pass (`v2.21`)** — `8` file thoại bổ sung *(Chờ Owner thu)*.

> **Giữ nguyên cấu hình ElevenLabs đã duyệt (`CH-4`):** Giọng **`Jessica - Playful, Bright, Warm`** (`Eleven v4`, `stability: 27`, `similarity: 75`, export `MP3 mono 44.1 kHz`, chuyển sang `48 kHz mono` trong timeline; **không** đổi preset hay thêm giọng thứ ba). Xuất thành `8` clip tách rời dưới `assets/audio/lines/v221/`.

| Mã Pickup | Tệp đích (`assets/audio/lines/v221/`) | Vị trí & Mốc timing trên Timeline | Ghi chú diễn xuất |
| :--- | :--- | :--- | :--- |
| `FP-S04-01` | `FP-S04-01_gemma_disappointment.mp3` | `S04 Beat 01` (`2–3s` Disappointment, sau dư âm cuộc gọi) | Hạ điện thoại, thở dài nhẹ đầu câu, hơi hụt hẫng nhưng tự nhiên |
| `FP-S04-02` | `FP-S04-02_gemma_actually.mp3` | `S04 Beat 02` (`2–3s` A new idea, mắt nhìn sofa/bếp) | Ngừng ngắn rồi ánh mắt sáng lên; mở ý tưởng tinh nghịch |
| `ORI-01` | `ORI-01_story_to_notebook.mp3` | `CHAPTER 01 → 02` (`TR-27`, sau khi trang Notebook ổn định) | Ấm, tò mò, thân thiện (~`9–12s` tổng block chuyển + dẫn) |
| `ORI-02` | `ORI-02_notebook_to_listen.mp3` | `CHAPTER 03` (`TR-29`, trước câu nghe sạch đầu tiên) | Rõ ràng, nhẹ nhàng, không vội; chừa settling trước câu mẫu |
| `ORI-03` | `ORI-03_listen_pass1_to_pass2.mp3` | `LISTEN AGAIN` (`TR-30`, giữa Pass 1 và Pass 2 transcript) | Tươi tắn khích lệ; kết hoàn toàn trước khi hiện/phát Pass 2 |
| `ORI-04` | `ORI-04_listen_to_recall.mp3` | `CHAPTER 04` (`TR-31`, sau khi frame Recall đầu ổn định) | Vui vẻ, thân mật, không áp lực thi cử; trước câu hỏi `T18` |
| `ORI-05` | `ORI-05_recall_to_your_turn.mp3` | `CHAPTER 05` (`TR-33`, trước khi Gemma bước vào mời trong POV) | Ấm áp, khích lệ tự tin; kết thúc trước `T16` (`MF-10`) |
| `ORI-06` | `ORI-06_your_turn_to_summary.mp3` | `CHAPTER 06` (`TR-34`, ngay khi Summary 5 cụm đã ổn định) | Khen nhẹ & gợi mở; giữ nguyên `22s` Summary sau khi lời dẫn hết |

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
[warm, curious, friendly companion] That was quite a weekend! Did you notice the expressions Gemma and Cap used? Let's take a closer look at five useful phrases from their story.
```

**`ORI-02` (`Notebook → Listen Again`):**
```text
[clear, calm, encouraging] Now, let's hear those phrases again. First, just listen. Then we'll listen one more time with the words on screen.
```

**`ORI-03` (`Listen Again Clean → Transcript`):**
```text
[bright, reassuring] Great! This time, follow the words as you listen.
```

**`ORI-04` (`Listen Again → Comic Recall`):**
```text
[playful, light warmth] Ready for a little challenge? Look at each scene and try to remember the missing phrase. Take your time. The answer will appear in a few seconds.
```

**`ORI-05` (`Comic Recall → Your Turn`):**
```text
[warm, inviting, gentle confidence] Now it's your turn! Imagine you're sitting across from Gemma. Listen to her question, then answer out loud. Don't worry about being perfect.
```

**`ORI-06` (`Your Turn → Summary`):**
```text
[proud, friendly closing] Nice work! Here are the five expressions from today's story. Which one do you think you'll use this week?
```
