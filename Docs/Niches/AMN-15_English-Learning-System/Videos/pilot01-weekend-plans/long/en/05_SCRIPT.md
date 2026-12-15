# 05 — Kịch bản Hoàn chỉnh (Full Script — Long 16:9)

> [Quy tắc biên tập AMN-15](../../../../rules/01_EDITORIAL_RULES.md) · Ở lượt rà QG-5 tiếp theo, đọc trơn và đọc diễn các cue chính. Kiểm giọng riêng, chất tự nhiên của biến chuyển cảm xúc và dấu hiệu suy nghĩa trong cảnh.

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 (`~220s = 3m40s`, `185s` truyện + `35s` *Transfer*)
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9`
- **Ngôn ngữ:** Tiếng Anh (English)
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language — **No Vietnamese Narration** `CH-2`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-05 (cập nhật `2026-12-10`)
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.3` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, 03 v1.0 + Addendum, 04 v1.4` · `LAST_VALIDATED: 2026-12-10`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 `SYNCED v2.3` *(đồng bộ `v2.21 Narrative Clarity & Guided Learning Pass`: dựng lại `B03/S04` `6` beat + hồi tiếp `B04/S05` + `6` lời dẫn chuyển chương `ORI-01..06` bằng giọng `Jessica` hiện hành; giữ nguyên `100%` `5` mục học `episode-learning.json` (`Main Video`, `Booklet BK-01..06`, `PL-01`))*

---

## 0. Chỉ mục lời thoại của bản v2.37

Dùng [bản đồ bảy chương](../04_STORY_ARCHITECTURE.md) để tra mốc. Các bảng 4 Phase phía dưới giữ nguyên lịch sử bản viết. Đối chiếu lời thoại bản đang review theo các nguồn sản xuất dưới đây. Các nguồn là cue văn bản và take dựng, chưa chứng nhận transcript khớp từng chữ trên MP4.

| Phần | Nguồn lời và cue của bản đang review |
| :--- | :--- |
| Comic Experience | [Hook v2.20](../../owner-review/dynamic-motion-comic/preparation/timeline.hook-v220.json), [Opening v2.35](../../owner-review/dynamic-motion-comic/preparation/timeline.opening-v235.json) và [Director's Cut FP01–FP60, Leo, ORI](timeline.candidate-v224.json). Hai lời ở quán thay bằng take Mark v2.37 bên dưới. |
| The Corner Notebook | [20 pickup Jessica và Mark](../../owner-review/notebook-v232/ELEVENLABS.md) và [cue trích dẫn, ví dụ, chốt cách dùng](../../owner-review/notebook-v232/notebook-cues.json). |
| Comic Recall / Your Turn | [Cue hỏi, giữ nhịp và đáp mẫu](timeline.candidate-v224.json). Mốc chương thực tế theo `04` §0. |
| Story Replay | [Nguồn REPLAY-01 Jessica](05b_VOICE_PRODUCTION.md#8-pickup-v225--lời-dẫn-story-replay) mở lượt nghe lại. Cùng lời thoại trong truyện, kể cả hai pickup Mark v2.37. |
| Your Takeaways | [Cue Summary / chốt](timeline.candidate-v224.json) và [khung thực tế](../../owner-review/qg7-v237/frames/S27_725_takeaways.jpg). Sự hiện diện và mốc phát của ORI-06 cần đối chiếu trực tiếp trên MP4. |
| Gemma’s Signature Outro | [Toàn bộ cue OUT-01..05 và lời](timeline.outro-v235.json), [SRT dùng khi dựng outro](../../owner-review/signature-outro/outro-dialogue-voice.srt). “See you.” dùng file B ở v2.37. |

| Take Cap | Lời trong v2.37 | Mốc đầu take |
| :--- | :--- | :--- |
| FP03 thay bằng B | Your usual. | 01:26,39 / 09:41,02 |
| FP08 thay bằng B | Sorry again about last night. So, what did you end up doing? | 01:27,85 / 09:42,48 |
| OUT-05-C thay bằng B | See you. | 12:46,51 |

[Mốc đo và liên kết đến ba MP3](../../owner-review/cap-voice-v237/README.md).

**Mốc v2.41.** ORI-06 Jessica phát ở 12:01,400–12:08,760. Take Cap OUT-05-C ở khoảng 12:54,51 sau khi kéo dài Summary 8 s. Mốc 12:46,51 ở bảng bên trên là lịch sử v2.37. [Đối chiếu cue](../../owner-review/qg7-audio-revision/v241-audio-and-craft-audit.md).

**Trích thoại Notebook v2.40.** Note 01 in đúng “Something came up at work.” và Note 02 in đúng “Can we take a rain check on tonight?” theo take R01/R02. Tựa từng Note giữ cụm mục tiêu. [Cue nguồn và khung đã kiểm](../../owner-review/qg7-audio-revision/README.md#bản-duyệt-v240--2026-12-14).

[Đối chiếu cue thoại với audio v2.37](../../owner-review/qg7-v237/voice-cue-audit.md) ghi mốc waveform của 70 tệp đã khớp, gồm đối chiếu cửa sổ hẹp ở cả năm vị trí take B. Dùng danh sách chưa khớp để kiểm nghe; độ tương quan không thay xác nhận từng chữ.

## 1. Nhật ký Ba Lượt Viết & Kiểm soát `D-160` (`AA-22`, `AA-23`)
- **Pass A (Draft):** Dựng trọn `8` beats `B01..B08` theo `04 v1.1` (*Method B*: kỳ vọng → vỡ kèo → đêm thư giãn → café → triển lãm đóng cửa → chợ nghệ thuật → callback `CK-05` → `7.0s` POV Transfer).
- **Pass B (Linguistic & Visual Semantics):** Neo rõ `CK-01..CK-05` qua hành động & hệ quả (`F-01..F-05`, `I-01`, `SF-01`, `SF-02`). Không có mưa ở `B02`, không nhồi cả 5 cụm vào `B06`, câu đáp mẫu `B08` do **Cap (`Mark`)** đọc để phân biệt với lời mời của **Gemma (`Jessica`)**.
- **Pass C (Ear-Readiness & Ngân sách từ):** Tổng thoại `205` từ nói (nằm gọn trong trần `293` từ và gần sát dự toán `203` từ của `04 v1.1`), chia đều cho `8` beats (`120–125 WPM`), giữ `0` lời dẫn tiếng Việt.

---

## 2. Kịch bản Chi tiết theo Beat (`B01..B08`)

### `SEQ-01` — The Perfect Friday (`0:00 - 0:35`)

#### Beat `B01` (`0:00 - 0:12`, `12s` | `VO: ~6s`, `9w`)
- **Visual:** `Gemma` diện đồ Y2K rực rỡ, kiểm tra đồng hồ `17:55` → *PING!* → cắt đối lập sang `Cap` bên laptop báo lỗi đỏ.
- **Audio:** Tiếng khóa cửa/bước chân + *BUZZ / PING!* tin nhắn.
- **Hội thoại:**
  Gemma (`Jessica`): `[upbeat, excited]` Five fifty-five! Ready to go— `[curious]` Huh? A text?

#### Beat `B02` (`0:12 - 0:35`, `23s` | `VO: ~16s`, `32w`)
- **Visual:** `0.6s` ngắt nhạc lúc tin dời lịch hiện lên; cận phản ứng `Gemma` hụt hẫng rồi gật đầu cảm thông; lịch nhảy `Fri 6:00 PM → Sat 10:00 AM`. (Không có mưa ở beat này.)
- **Audio:** `0.6s` ngắt `BGM-01` + tiếng gõ phím gấp + tiếng *ting* lịch hẹn mới.
- **Hội thoại:**
  Cap (`Mark`): `[stressed, apologetic]` Hey Gemma, I'm so sorry—something came up at work. `[F-03]` `[hopeful, warm]` Can we take a rain check on tonight? `[F-01, I-01]` Tomorrow at ten?
  Gemma (`Jessica`): `[disappointed sigh, then warm]` Oh... okay. Tomorrow at ten works.

---

### `SEQ-02` — An Unexpectedly Good Night (`0:35 - 1:20`)

#### Beat `B03` (`S04` — *A Different Kind of Friday Night*, thử `15–22s` chưa tính chuyển đêm sang sáng)
- **Visual (`6` beat):**
  1. *Disappointment (`2–3s`):* `Gemma` hạ điện thoại, nhìn bộ đồ vừa mất công chuẩn bị, thở dài.
  2. *A new idea (`2–3s`):* Nhìn sofa rồi liếc về phía bếp, ánh mắt sáng lên một chút.
  3. *Operation: Save Friday (`3–5s`, không thoại):* Montage mở gói mì, rót nước nóng, thay đồ ngủ, cầm remote theo nhịp cozy jazz và Foley.
  4. *The visual joke (`2–3s`, không thoại):* *Reveal* `Gemma` mặc đồ ngủ tím họa tiết sao nhưng vẫn giữ nguyên búi tóc cầu kỳ và ngôi sao trên má (*match cut* búi tóc đặt ở cuối montage để tạo payoff thực sự).
  5. *Enjoyment (`3–4s`):* Cận tô mì bốc hơi; `Gemma` ăn một miếng, dựa lưng sofa và bật cười vì bộ phim dưới ánh TV.
  6. *Unexpected happiness (`3–4s`):* `Gemma` nhận ra mình đang thực sự tận hưởng buổi tối; nhạc ấm, camera dần hướng về cửa kính mưa trước khi chuyển đêm sang sáng.
- **Audio:** Room tone + tiếng thở dài → nốt nhạc tinh nghịch → cozy jazz hòa cùng Foley bao mì, nước nóng, vải, remote, tiếng mì, mưa và tiếng TV mỏng.
- **Hội thoại:**
  Gemma (`Jessica` — pickup `FP-S04-01`, Beat 01): `[quiet sigh, deflated]` Well... there goes my Friday night.
  Gemma (`Jessica` — pickup `FP-S04-02`, Beat 02): `[small spark, playful shift]` Actually...
  Gemma (`Jessica` — Beat 05–06, giữ câu kết hiện có `FP01`): `[warm, genuinely enjoying]` You know what? This isn't so bad.

#### Beat `B04` (`S05`, sáng thứ Bảy `10:00 AM` tại *The Corner Café* — hồi tiếp tự nhiên từ `S04`)
- **Visual:** Sáng thứ Bảy tại *The Corner Café*; cuộc trò chuyện phản chiếu tự nhiên trải nghiệm tối thứ Sáu mà khán giả vừa chứng kiến cùng `Gemma`. Khi `Gemma` kể lại, giữ sắc thái cảm xúc phân biệt rõ (vui/nhẹ nhõm khác với sự hụt hẫng lúc đầu); có thể chèn `1` hồi ảnh ngắn có chủ đích nếu tăng độ rõ mà không lặp lại toàn bộ montage `S04`.
- **Audio:** Không khí quán café êm, tiếng tách sứ chạm nhẹ.
- **Hội thoại *(giữ `CK-01`, `CK-02`)*:**
  Cap (`Mark`): `[warm, apologetic]` Morning! Sorry again about last night. What did you end up doing? `[F-04]`
  Gemma (`Jessica`): `[bright, amused]` With that rain, I ended up watching a whole show in my pajamas. `[F-04]` It was pretty chill. `[F-05]`

---

### `SEQ-03` — Another Perfect Plan? (`1:20 - 2:45`)

#### Beat `B05` (`1:20 - 1:55`, `35s` | `VO: ~24s`, `45w`)
- **Visual:** `Gemma` giơ danh sách lịch trình dài dằng dặc sáng-trưa-chiều; `Cap` nhìn chằm chằm **`1.0s` deadpan**, rồi nhẹ nhàng gạt bớt; `Gemma` vẫn giữ mục triển lãm nghệ thuật.
- **Audio:** `1.0s` ngắt `BGM-01` cho *deadpan pause*.
- **Hội thoại:**
  Gemma (`Jessica`): `[excited, fast]` Okay! First the art exhibit, then lunch, then the bookshop—
  Cap (`Mark`): `[dry deadpan, calm]` Gemma... maybe let's not lock every minute. `[relaxed]` Let's just play it by ear. `[F-02]`
  Gemma (`Jessica`): `[laughing, conceding]` Okay, fair. But the art exhibit first!

#### Beat `B06` (`1:55 - 2:45`, `50s` | `VO: ~22s`, `35w`)
- **Visual:** Hai người tới trước mặt tiền triển lãm → biển **`CLOSED FOR MAINTENANCE`**! `Gemma` khựng lại nhìn điện thoại; ngay bên kia phố rực sắc màu một **chợ nghệ thuật ngoài trời**; hai người ghé vào, `Gemma` thích thú xem poster, `Cap` thử một món thủ công.
- **Audio:** Tiếng bước chân dừng lại + không khí phố sáng & chợ nghệ thuật rộn ràng nhẹ.
- **Hội thoại:**
  Gemma (`Jessica`): `[deflated]` Wait... it's closed? `[sigh]` My whole list...
  Cap (`Mark`): `[observant, upbeat]` Hey, look across the street. Street art market. Want to check it out?
  Gemma (`Jessica`): `[brightening]` Yes! Look at those posters—I ended up finding something even better! `[F-04]`

---

### `SEQ-04` — The Callback (`2:45 - 3:05`)

#### Beat `B07` (`2:45 - 3:05`, `20s` | `VO: ~10s`, `15w`)
- **Visual:** Rời chợ nghệ thuật, `Gemma` cầm cuộn poster; `Cap` hỏi tiếp theo đi đâu; `Gemma` liếc lịch trình trên điện thoại rồi cất thẳng vào túi, mỉm cười; `Cap` cười đáp lại đầy tinh ý.
- **Audio:** Tiếng phố nhẹ ấm áp, không lời giảng kết bài.
- **Hội thoại:**
  Cap (`Mark`): `[playful, curious]` So... what's next on your schedule?
  Gemma (`Jessica`): `[smiling, relaxed]` No schedule. Let's play it by ear. `[F-02]`
  Cap (`Mark`): `[warm chuckle]` Now we're talking.

---

### `PHASE 02` — Remember the Moments: Comic Recall (`1:15 - 1:57`)

#### Beat `B07b` (`1:15 - 1:57`, `42s` | `5` khoảnh khắc — câu gợi ngắn của `Gemma` + `3.5s` chờ + phát lại audio gốc từ `VO-L01/02`)
*(Quy tắc `CH-4` & `CH-7`: Không dùng giọng thứ 3; câu hỏi đầy đủ hiện sạch trên comic card, `Gemma` dẫn nhịp ngắn như đang lật lại ảnh cuối tuần, đáp án dùng chính câu thu gốc để khóa trí nhớ âm thanh.)*

1. **Moment 1 (`CK-03` · `MF-02`):**
   - **Gemma (`Jessica`):** `[playful, quizzical]` Quick rewind—remember Friday night? Why did Cap miss it?
   - **Thẻ câu hỏi (Visual text):** *"What did Cap say when he couldn't make it?"* → **`3.5s`** chờ.
   - **Đáp án (trích audio gốc `T02` + bubble):** **`"Something came up."`** (`[F-03]`)
2. **Moment 2 (`CK-04` · `MF-03B`):**
   - **Gemma (`Jessica`):** `[curious, bright]` And how did he ask to meet another day?
   - **Thẻ câu hỏi (Visual text):** *"How did Cap suggest meeting another time?"* → **`3.5s`** chờ.
   - **Đáp án (trích audio gốc `T02` + bubble):** **`"Can we take a rain check?"`** (`[F-01, I-01]`)
3. **Moment 3 (`CK-01` · `MF-04B`):**
   - **Gemma (`Jessica`):** `[warm chuckle]` So, what happened to my cozy night?
   - **Thẻ câu hỏi (Visual text):** *"What did Gemma end up doing?"* → **`3.5s`** chờ.
   - **Đáp án (trích audio gốc `T06` + bubble):** **`"I ended up watching a whole show in my pajamas."`** (`[F-04]`)
4. **Moment 4 (`CK-02` · `MF-05`):**
   - **Gemma (`Jessica`):** `[upbeat, teasing]` Saturday morning at the café—how was it?
   - **Thẻ câu hỏi (Visual text):** *"How did Gemma describe her evening?"* → **`3.5s`** chờ.
   - **Đáp án (trích audio gốc `T06` + bubble):** **`"It was pretty chill."`** (`[F-05]`)
5. **Moment 5 (`CK-05` · `MF-09`):**
   - **Gemma (`Jessica`):** `[relaxed smile]` No checklist! What do you say when plans stay flexible?
   - **Thẻ câu hỏi (Visual text):** *"What can you say to keep your plans flexible?"* → **`3.5s`** chờ.
   - **Đáp án (trích audio gốc `T14` + bubble):** **`"Let's play it by ear."`** (`[F-02]`)

---

### `PHASE 03` — Your Turn: Participate & Transfer (`1:57 - 2:16`)

#### Beat `B08` (`1:57 - 2:16`, `19s` | `VO: 7.00s` + `7.0s` chờ)
- **Visual:** Chuyển cảnh sang không gian văn phòng góc nhìn `POV` (`MF-10`): bàn làm việc bận rộn với thông báo việc khẩn; `Gemma` đứng ở cửa rủ đi ăn trưa; hiện **`"What would you say?"`** trong **`7.0s`** im lặng, sau đó hiện nhãn **`"One natural reply:"`** cùng câu đáp mẫu giọng `Cap (Mark)`.
- **Audio:** Tiếng gõ cửa gỗ 2 nhịp (`SFX-07`) + `7.0s` nền văn phòng (`SFX-25`) + tiếng *ting* dịu khi hiện câu gợi ý.
- **Hội thoại (giữ nguyên 100% file `VO-L03` đã thu):**
  Gemma (`Jessica`): `[cheerful, inviting]` Hey! A bunch of us are grabbing lunch—want to come?
  *(Chừa **`7.0s`** im lặng cho **Free Response / Transfer**)*
  Cap (`Mark` — giọng đáp mẫu tham khảo): `[polite, genuinely apologetic]` I'd love to, but something came up—can I take a rain check? `[F-01, F-03, U-01]`

---

### `PHASE 04` — See You Next Time: Episode Closure (`2:16 - 2:30`)

#### Beat `B09` (`2:16 - 2:30`, `14s` | `VO: ~5s`)
- **Visual:** Cắt về *The Corner Café* (`MF-11`): `Gemma` & `Cap` nhìn thẳng về phía người xem ấm áp, thoải mái như hai người bạn. Sau câu chốt, `AUD-END` nhạc kết vang lên và trượt vào khung `END-01` (nút Subscribe / Next Episode).
- **Audio:** Café ambience nhẹ → `AUD-END` nhạc hiệu kết tập tươi vui (`~12–15s`).
- **Hội thoại:**
  Gemma (`Jessica`): `[warm, playful]` So... same time next weekend?
  Cap (`Mark`): `[relaxed, amused]` Let's play it by ear. `[F-02]`
  *(Gemma bật cười nhẹ `[light laugh]`, nhạc `AUD-END` nổi lên + End Screen `END-01`)*

---

## 3. Kiểm tra Phù hợp `04 v1.2` & Bàn giao Layer 6 (`QG-5`)
| Tiêu chí | Kết quả | Bằng chứng |
| :--- | :---: | :--- |
| Khớp `4` Phases `04 v1.2` (`~150s` thực tế) | ✅ | Giữ `100%` `B01–B08` (`205` từ `VO-L01..L03` đã thu) + bổ sung `B07b` (`34w`) & `B09` (`11w`) = **`250w`** |
| Giữ `5/5` cụm `CK-01..CK-05` đúng nghĩa `SRC-556` & câu thu thật | ✅ | `CK-01` dùng đúng *"I ended up watching a whole show in my pajamas."* (`T06`) |
| `0` lời dẫn Việt, `0` giọng thứ 3 | ✅ | Chỉ `Gemma (Jessica)` & `Cap (Mark)` xuyên suốt `4` Phase |

## Chỉ đạo nhịp cho bản ráp thử Pilot 01

Take hiện hành giữ nguyên câu chữ và giọng. Bàn đọc revision S04–S09 theo cue trong [storyboard §5.2](../06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09). Chừa khoảng đáp sau khi Cap đẩy tách, khi anh ngước mắt khỏi checklist, khi mở chợ và sau câu đùa ở cuối. Ngắt giữa ý trong câu theo giọng nhân vật. Lúc dựng, nghe đuôi take trước khi thêm khoảng giữ. Phiên bản thoại mở rộng cần bàn đọc bằng giọng và take tương ứng trước khi đo thời lượng.

Voice Notebook phát cụm từ, rồi chừa thời gian nhìn nghĩa và ví dụ. Listen Again để khoảng xử lý sau mỗi câu và giữa hai lượt. Recall có thời gian đối chiếu khi đáp án đã hiện. Your Turn giữ khoảng tự nói và một nhịp sau đáp mẫu. [Pacing và cue chuyển phần](../06_VISUAL_STORYBOARD.md#56-nhịp-và-khoảng-thở-toàn-tập)

### Final Pacing rehearsal & `v2.21` Spoken Chapter Orientations

Bản dựng thử theo thoại từng cut của [storyboard §5.2](../06_VISUAL_STORYBOARD.md#52-storyboard-đạo-diễn--phần-truyện-s04s09), quy trình chuyển chương `8` bước của [storyboard §5.4](../06_VISUAL_STORYBOARD.md#54-cue-chuyển-phần-toàn-tập--chapter-choreography) và cue `FP01…FP60` của [timeline Final Pacing](timeline.final-pacing.json). Các mã thoại trong bảng kịch bản phía trên là baseline để so revision; `v2.21` bổ sung `2` pickup thoại `S04` (`FP-S04-01`, `FP-S04-02`) và `6` lời dẫn định hướng người học (`ORI-01..06`) dùng **chính giọng dẫn học `Jessica - Playful, Bright, Warm` hiện hành** (không đổi cấu hình ElevenLabs, chi tiết take trong [05b_VOICE_PRODUCTION.md §5](05b_VOICE_PRODUCTION.md#5-pickup-bổ-sung-cho-v221)).

| Mã | Ranh giới chương | Lời dẫn Spoken Orientation (`Jessica` — A2–B1, giữ nguyên mọi cửa sổ đọc/nhớ/nói) |
|----|-------------------|-------------------------------------------------------------------------------------|
| `ORI-01` | `Story → The Corner Notebook` (theo take thật) | *“Plans changed, but they still had a good time! Let's open our notebook and look at five useful phrases from the story.”* |
| `ORI-02` | `The Corner Notebook → Listen Again` (Lượt 1 sạch, không BGM) | *“Let's listen again. First, just listen. Then we'll listen with the words on screen.”* |
| `ORI-03` | `Listen Again` Lượt 1 → Lượt 2 (có transcript) | *“This time, follow the words as you listen.”* |
| `ORI-04` | `Listen Again → Comic Recall` *(không đếm ngược trước khi câu hỏi xong)* | *“Ready for a little challenge? Look at each scene and try to remember the phrase. You'll have a few seconds before the answer appears.”* |
| `ORI-05` | `Comic Recall → Your Turn` *(kết thúc trước khi Gemma hỏi `CK-n`)* | *“Now it's your turn! Imagine you're sitting across from Gemma. Listen to her question, then answer out loud. It's okay to make mistakes.”* |
| `ORI-06` | `Your Turn → Summary` *(chừa đủ `22s` đọc lại sau khi dứt lời dẫn)* | *“Nice work! Here are today's five phrases. Take a moment to read them again. Which one will you use this week?”* |

> **Ràng buộc nhịp (`v2.21`):** Không trừ thời lượng `ORI-01..06` vào cửa sổ `7.0s` tự nói (`Your Turn`), cửa sổ tự nhớ (`Comic Recall`) hay `22s` đọc `Summary`. Phần học giữ đủ `5` mục `CK-01..CK-05` của `episode-learning.json` (`0` mục học mới).


**Transcript dựng v2.22.** VP-030 dùng LA1/LA2 cho cùng năm file. CK-01 dùng FP09 “I ended up eating noodles and watching movies in my pajamas.” Câu “watching a whole show” trong script gốc thuộc take T06 của baseline. Giữ nhãn ngữ pháp và câu ví dụ ngoài dòng transcript.


### v2.24 · Spoken changes for the Director’s Cut

Giữ các take cũ ở câu thoại và đáp án đã khớp. Hook H01/H02 là candidate riêng. S05 ưu tiên hành động đón tách thay cho lời mới; phương án S06 B rút hai lượt “Gemma.” / “What?” bằng take hiện tại. S08 có thể rút câu lặp ý khi bàn đọc. Trong Notebook, thử “You can say this when you want to meet another time.” cho rain check và “Use this when you want to decide as you go.” cho play it by ear nếu chưa có take guide phù hợp. T18-v223 đã có “Why did Cap cancel his plans?”; giữ audio đáp án R01. [Đối chiếu trực tiếp storyboard](../06_VISUAL_STORYBOARD.md#v224--directors-cut-toàn-tập)

#### B09 · Gemma’s Goodbye (candidate, 12–16 s trước End Screen)

| Cue | Người nói | Lời |
|---|---|---|
| OUT-01 | Gemma (Jessica) | Oh! Before you go! |
| OUT-02 | Gemma (Jessica) | Don’t forget your free Corner Notebook! The link’s in the pinned comment! |
| OUT-03 | Cap (Mark) | She made it herself. |
| OUT-04 | Gemma (Jessica) | And it’s really cute. Just saying! |
| OUT-05-G | Gemma (Jessica) | See you in the next story! |
| OUT-05-C | Cap (Mark) | See you. |

Thử bản trên thay đoạn thoại CTA/chào trong B09 candidate. Dùng đúng đích pinned comment khi phát hành, giữ end screen native sau lời chào. [Prompt take riêng](05b_VOICE_PRODUCTION.md#7-pickup-v224--gemmas-goodbye)

## v2.32 · Notebook mở rộng

Mỗi Note dùng câu truyện, hai ngữ cảnh mới và một câu chốt. [Lời chính xác và diễn xuất theo vai](../../owner-review/notebook-v232/ELEVENLABS.md). Scope là Notebook, giữ câu thoại truyện và nội dung của Recall, Your Turn, Replay, Takeaways.
