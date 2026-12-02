# Mẫu kịch bản *Show, Don't Explain* (`M-01 v0.2`): *Jessica's Unlucky Day* — `"I didn't mean to"`

**Phiên bản:** 0.2 (2026-12-02: sửa theo review — biến thành 1 câu chuyện liên hoàn *running gag*, thêm chỉ dẫn `Intention → Unintended consequence → Reaction`, tách `Watch & Discover` khỏi `Listen & Answer`, sửa *Linguistic QA*, thêm cảnh `Transfer` độc lập có câu mẫu mở) · 0.1 (2026-12-02)
**Trạng thái:** Prototype khám phá phương pháp (`pre-production`, **chưa mở sản xuất**, chưa phải chuẩn chính thức của series); tiêu chí `A38` giữ **Chưa kiểm chứng** cho tới khi thử trên người học thật.
**Quy chuẩn áp dụng:** [SL-04 v0.4](Series-28-Day-Evaluation.md) (`Meaning Through Experience`, `No Vietnamese Narration`, không skeletal animation) · [CH-4 / CH-5](../Channel/README.md) (`Jessica` + `Mark`, `0%` nhân vật trẻ em theo `R-47`).

## At a glance
| | |
| :--- | :--- |
| Format giả định | **Format 01 — *Watch & Discover*** (`~75–90s` prototype, **không ép** kiêm nhiệm *Listen & Answer* kiểu A.J. Hoge). |
| Cụm mục tiêu & nghĩa cốt lõi | `I didn't mean to` — diễn đạt việc **không có ý định thực hiện hành động hoặc gây ra kết quả đang được đề cập** (dùng được cho hành động, lời nói, sự cố — tránh hiểu nhầm chỉ là *"I'm sorry"*). |
| Ngôn ngữ & âm thanh | `0` lời dẫn tiếng Việt (`No Vietnamese Narration`); `CC` Việt là tùy chọn. Cặp giọng `Jessica - Playful, Bright, Warm` & `Mark - Natural Conversations` theo format ElevenLabs Dialogue (tên giọng ngoài khung, chỉ `[tag cảm xúc]` trong khung). |
| Sản xuất bằng `vidkit` | Dựng cảnh tĩnh/chuyển lớp/khung minh họa & SFX (**không dùng skeletal animation**); bắt buộc thể hiện rõ `Intention → Consequence → Reaction` ở mọi cảnh. |

---

## 1. Bảng đạo diễn cảnh quay (*Visual Semantics*: `Intention → Consequence → Reaction`)

| Cảnh | Ý định ban đầu (`Intention`) | Sự cố ngoài ý muốn (`Consequence`) | Phản ứng & Vai trò (`Reaction`) |
| :--- | :--- | :--- | :--- |
| **ACT 1 — Morning** (Quán cà phê) | `Jessica` mỉm cười với tay sang lấy hộp khăn giấy bên phải (mắt nhìn hộp giấy, **không** hướng về ly cà phê). | Khuỷu tay cô gạt trúng ly cà phê đá của `Mark` đổ sát cạnh laptop đang mở (`SPLASH!`). | `Mark` giật mình nhấc máy kiểm tra rồi thở phào; `Jessica` hoảng hốt xin lỗi. **Thiết lập tình huống.** |
| **ACT 2 — Afternoon** (Bàn làm việc — Nỗ lực chuộc lỗi) | `Jessica` mang một hộp quà thắt nơ đựng **chiếc cốc mới** kèm giấy note *"For this morning!"* để đền cho `Mark`. | Khi đặt hộp xuống bàn, tay vướng mép bàn/dây sạc khiến hộp trượt rơi và cốc mới **vỡ tan** (`CRASH!`). | `Jessica` đứng hình; `Mark` nhìn mảnh vỡ rồi nhìn `Jessica` thở dài bất lực. **Bắt đầu *running gag*.** |
| **ACT 3 — Evening** (Tàu điện đông — Đảo ngược) | Tàu rung lắc, `Mark` bám tay vịn xoay người nhường lối cho hành khách đi qua. | Gót giày `Mark` dẫm thẳng lên mũi giày trắng của `Jessica`. | `Jessica` kêu khẽ *"Ow!"*; `Mark` vội xin lỗi đúng câu sáng nay → `Jessica` bật cười nhẹ nhõm. **Đảo vai + hòa giải.** |
| **ACT 4 — Night** (Phòng khách — Cú kết) | `Mark` chăm chú xem tập cuối phim yêu thích (`"SEASON FINALE"` trên màn hình); `Jessica` đi ngang chỉ định hỏi thăm. | `Jessica` buột miệng tiết lộ chi tiết trùm cuối của phim (`spoiler!`). | `Mark` tắt nụ cười, quay sang nhìn im lặng `1.5s`; `Jessica` ngập ngừng `"I didn't..."`, `Mark` đáp tỉnh bơ `"I know. You didn't mean to."` → cả hai bật cười. **Payoff hài hước.** |
| **OUTRO — Transfer** (Ngoài cặp Jessica/Mark) | Góc nhìn `POV`: bạn kéo cửa phòng họp mở ra để bước vào chào đồng nghiệp lạ đang ôm chồng tài liệu. | Cánh cửa đẩy trúng làm tập giấy trên tay đồng nghiệp rơi tung tóe xuống sàn. | Đồng nghiệp khựng lại (`"Whoa—my papers!"`). Chừa **`4.0s`** để người học tự phản hồi (**Free Response / Transfer**), rồi phát **1 gợi ý mẫu** (`"One natural reply:"`). |

---

## 2. Script xuất thẳng cho **ElevenLabs Text-to-Dialogue**
*(Tên giọng/nhân vật để **ngoài** khung; trong mỗi khung copy chỉ chứa `[tag cảm xúc]` + lời thoại tiếng Anh. Lưu ý: các từ trong `[...]` là chỉ dẫn diễn xuất cho AI, không phải từ vựng dạy người học.)*

### ACT 1 — Morning (Quán cà phê)

**Lượt 1 — `Mark - Natural Conversations`:**
```text
[startled, quick inhale]
Whoa—careful! My laptop!
```

**Lượt 2 — `Jessica - Playful, Bright, Warm`:**
```text
[panicked, genuinely apologetic]
Oh no! I'm so sorry! I didn't mean to!
```

**Lượt 3 — `Mark - Natural Conversations`:**
```text
[checking quickly, relieved, warm]
Okay... nothing got on the keyboard. You're good.
```

---

### ACT 2 — Afternoon (Nỗ lực chuộc lỗi)

*(Cảnh visual: `Jessica` đặt hộp cốc mới kèm note `"For this morning!"` → trượt tay rơi `CRASH!` 1.0s trước Lượt 4.)*

**Lượt 4 — `Jessica - Playful, Bright, Warm`:**
```text
[frozen, guilty, soft gasp]
Oh, no... I didn't mean to!
```

**Lượt 5 — `Mark - Natural Conversations`:**
```text
[looking down then at Jessica, long slow sigh, dry humor]
Jessica...
```

---

### ACT 3 — Evening (Tàu điện — Đảo ngược)

*(Chèn SFX tiếng tàu phanh nhẹ + tiếng giẫm chân trước Lượt 6.)*

**Lượt 6 — `Jessica - Playful, Bright, Warm`:**
```text
[surprised wince]
Ow!
```

**Lượt 7 — `Mark - Natural Conversations`:**
```text
[flustered, apologetic]
Oh, sorry! I didn't mean to!
```

**Lượt 8 — `Jessica - Playful, Bright, Warm`:**
```text
[pausing a beat, amused chuckle]
It's fine. Now we're even.
```

---

### ACT 4 — Night (Cú kết hài hước)

*(Cảnh visual: màn hình TV hiện `"SEASON FINALE"`; `Jessica` vừa liếc màn hình vừa buột miệng.)*

**Lượt 9 — `Jessica - Playful, Bright, Warm`:**
```text
[casual, excited, oblivious]
Oh, you're watching the finale! Wait—did the doctor turn out to be the villain yet?
```

*(Giữ **`1.5s`** im lặng — mặt `Mark` quay chậm sang nhìn `Jessica`.)*

**Lượt 10 — `Jessica - Playful, Bright, Warm`:**
```text
[realizing, shrinking slightly, hesitant]
I didn't...
```

**Lượt 11 — `Mark - Natural Conversations`:**
```text
[deadpan, then breaking into a laugh]
I know. You didn't mean to.
```

---

### OUTRO — Tình huống mới (`Transfer / Free Response`, ngoài câu chuyện Jessica & Mark)

*(Chuyển khung cảnh mới: POV người xem đẩy cửa làm rơi xấp giấy của một đồng nghiệp lạ.)*

**Lượt 12 — `Mark - Natural Conversations`:** *(đóng vai đồng nghiệp lạ ở cảnh ngoài)*
```text
[surprised, grabbing at falling papers]
Whoa—my papers!
```

*(Hiện câu hỏi tiếng Anh đơn giản trên màn hình: **`"What would you say?"`** và chừa **`4.0s`** im lặng cho **Free Response**. Chấp nhận nhiều câu trả lời tự nhiên phù hợp ngữ cảnh như `"I'm sorry, it was an accident!"`, `"Are you okay?"`, `"I didn't mean to!"`. Sau `4.0s`, hiện nhãn nhỏ **`"One natural reply:"`** và phát Lượt 13 làm mẫu tham khảo, không tuyên bố đáp án duy nhất.)*

**Lượt 13 — `Jessica - Playful, Bright, Warm`:** *(1 câu đáp mẫu tự nhiên)*
```text
[polite, genuinely apologetic]
Oh no! I'm so sorry—I didn't mean to! Let me help you.
```

---

## 3. Tự kiểm *Linguistic & Experience QA* (`QA-1..QA-10`)
- **QA-1 (`Collocation`):** `I didn't mean to`, `nothing got on the keyboard`, `Now we're even`, `turn out to be` là các cụm giao tiếp tự nhiên (tránh tự gán nhãn *"tần suất cao"* khi chưa đối chiếu từ điển/corpus cho từng câu phụ; ghi chú `nothing got on` và `turn out to be` là câu hỗ trợ ngữ cảnh).
- **QA-2 (`Sắc thái & nghĩa cốt lõi`):** Không thu hẹp nghĩa thành *"tôi lỡ tay"*; qua `4` Act (lỡ đổ, lỡ làm rơi, lỡ giẫm chân, lỡ spoil phim), người xem tự rút ra nghĩa cốt lõi là **không có ý định thực hiện hành động/kết quả vừa xảy ra**. Đã bỏ `"Watch the door next time"` và `"Are we good?"`.
- **QA-3 (`Show, Don't Explain`):** `0` lời dẫn tiếng Việt.
- **QA-4 & QA-5 (`Comprehensible Input` & `Audio`):** Từ vựng ngắn gọn, dùng `Nothing got on the keyboard` thay câu mơ hồ; phần kiểm âm thanh thật cho bản `v0.2` chờ ghép thử trên ElevenLabs.
- **QA-6 (`Visual Semantics`):** Mọi Act thể hiện tường minh chuỗi `Intention → Consequence → Reaction` để phân biệt `"I didn't mean to"` với `"I'm sorry"`.
- **QA-7 (`Comprehensible Input` xung quanh):** Nếu thử nghiệm thực tế cho thấy người học `A2` khựng ở `"Now we're even"` hoặc `"turn out to be"`, có thể giản lược thành `"It's okay—really!"` / `"Wait—is the doctor the villain?"`.
- **QA-8 (`Entertainment`):** Đã chuyển thành mini-story `Jessica's Unlucky Day` với cấu trúc `running gag` xuyên suốt 4 Act.
- **QA-9 (`Recall & Transfer`):** Tách rõ cảnh **OUTRO** khỏi `Jessica` & `Mark` để kiểm **Free Response / Transfer**, có câu đáp mẫu tham khảo sau `4.0s` chờ.
- **QA-10 & `A38`:** **Chưa kiểm chứng** — chỉ được xác nhận sau khi cho người học `A2→B1` thật xem bản không phụ đề và kiểm tra nhớ lại sau `1` ngày / `7` ngày.
