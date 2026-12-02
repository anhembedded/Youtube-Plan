# Mẫu kịch bản *Show, Don't Explain* (`M-01`): `"I didn't mean to"` (`AMN-15`)

**Trạng thái:** Bản mẫu thiết kế tiền kỳ (*pre-production prototype*, chưa mở sản xuất `EPIC-037B`) để owner kiểm chứng tiêu chí **`A38`** (*người học `A2→B1` hiểu nghĩa và tự nói được mà không cần bản dịch/lời dẫn tiếng Việt*).
**Quy chuẩn áp dụng:** [SL-04 v0.3](Series-28-Day-Evaluation.md) (`Meaning Through Experience`, `No Vietnamese Narration`, `5` chức năng giáo dục) · [CH-4 / CH-5](../Channel/README.md) (`Jessica` + `Mark`, `0%` nhân vật trẻ em theo `R-47`).

## At a glance
| | |
| :--- | :--- |
| Cụm mục tiêu | `I didn't mean to` (đứng độc lập khi lỡ tay + mở rộng tự nhiên sang `I didn't mean to + [verb]`) |
| Thời lượng ước tính | `~75–85` giây (`0` lời dẫn tiếng Việt; phụ đề `CC` tiếng Việt chỉ là tùy chọn) |
| Giọng đọc | `Jessica - Playful, Bright, Warm` & `Mark - Natural Conversations` |
| Tiêu chí tự kiểm (`A38`) | Tắt hoàn toàn phụ đề tiếng Việt khi xem: người học `A2→B1` vẫn hiểu *"I didn't mean to = tôi lỡ tay / không cố ý"* và tự bật ra được câu xin lỗi ở Nhịp 4–5. |

---

## 1. Bảng đạo diễn cảnh quay (*Visual & Pedagogical Flow*)

| Nhịp & Chức năng | Thời lượng | Hình ảnh & hành động (`Show, Don't Explain`) | Mục tiêu nhận thức |
| :--- | :---: | :--- | :--- |
| **1. Experience** (Quán cà phê) | `0:00–0:15` | `Jessica` xoay người cầm túi xách, khuỷu tay va trúng ly cà phê đá của `Mark`. Cà phê văng sát bàn phím laptop (`WHOOSH / SPLASH`). `Mark` giật mình nhấc máy lên; `Jessica` mặt hoảng hốt, hai tay giơ lên xin lỗi. | Người xem thấy ngay **hành động vô ý → hậu quả → phản ứng hoảng hốt**; hiểu ngay ngữ cảnh xin lỗi khi lỡ tay. |
| **2. Discover** (*Contextual Variation* — Phòng trọ) | `0:15–0:30` | `Mark` đẩy cửa phòng quá mạnh làm chậu cây/cốc sứ trên kệ rơi vỡ (`CRASH!`). `Jessica` đứng sững nhìn chiếc cốc vỡ. `Mark` ôm đầu áy náy. | Lặp lại cùng cụm ở một tình huống **cố ý làm việc khác nhưng vô tình gây hỏng đồ** → tự rút ra nghĩa cốt lõi: *"không cố ý"*. |
| **3. Reinforce** (Văn phòng — Mở rộng nhẹ) | `0:30–0:48` | `Jessica` vừa đùa hơi quá trớn về kiểu tóc mới của `Mark` trước mặt đồng nghiệp. Mọi người im bặt, `Mark` cụp mắt buồn rõ. `Jessica` tắt nụ cười, bước lại gần nói nhỏ chân thành. | Mở rộng tự nhiên từ lỡ tay vật lý sang **lỡ lời làm tổn thương cảm xúc** (`I didn't mean to hurt your feelings`) mà không giảng ngữ pháp. |
| **4. Participate** (*Meaningful Recall* — POV tàu điện) | `0:48–1:06` | Góc nhìn thứ nhất (`POV`): bạn đứng trên chuyến tàu đông, tàu phanh gấp khiến bạn giẫm mạnh lên đôi giày trắng của `Mark`. `Mark` nhăn mặt kêu khẽ. Bong bóng thoại hiện dòng mờ `"Oh, sorry! ______"` + khoảng chờ **`4` giây im lặng** để người xem tự nói, rồi mới phát đáp án âm thanh + hình `Mark` gật đầu cho qua. | Kiểm chứng người xem tự bật ra câu xin lỗi trong tình huống đời thật **không qua gợi ý dịch Việt–Anh**. |
| **5. Transfer** (Tình huống mới — Kết mở) | `1:06–1:20` | Góc nhìn `POV`: Bạn lỡ tay bấm nhầm hay buột miệng làm lộ kết phim mà `Jessica` đang háo hức xem (*spoiler alert!*). `Jessica` há hốc miệng trố mắt. Hiện câu hỏi nhẹ bằng tiếng Anh đơn giản: `"Your turn — what would you say?"` + `5` giây chờ trước khi hết cảnh. | Người học tự vận dụng cụm câu sang một tình huống mới hoàn toàn chưa từng xuất hiện trong video. |

---

## 2. Script xuất thẳng cho **ElevenLabs Text-to-Dialogue**
*(Đúng quy chuẩn của owner: tên giọng/nhân vật nằm **ngoài** khung; trong mỗi khung copy chỉ có `[tag cảm xúc]` + lời thoại tiếng Anh, **không** đặt `Speaker A/B` trong ngoặc vuông `[...]`.)*

### Nhịp 1 — Quán cà phê (`Experience`)

**Lượt 1 — `Mark - Natural Conversations`:**
```text
[startled, sharp breath]
Whoa—hey, careful! My laptop!
```

**Lượt 2 — `Jessica - Playful, Bright, Warm`:**
```text
[panicked, genuinely apologetic]
Oh no! I'm so sorry! I didn't mean to!
```

**Lượt 3 — `Mark - Natural Conversations`:**
```text
[exhaling, relieved, warm]
Okay, okay, it's fine—it missed the keyboard. You're good.
```

---

### Nhịp 2 — Cửa phòng trọ (`Discover — Contextual Variation`)

*(Chèn SFX tiếng mở cửa mạnh + tiếng cốc sứ vỡ `1.0s` trước lượt thoại này trong lúc dựng `vidkit`.)*

**Lượt 4 — `Mark - Natural Conversations`:**
```text
[flustered, guilty, wincing]
Oh, shoot! I didn't mean to!
```

**Lượt 5 — `Jessica - Playful, Bright, Warm`:**
```text
[stunned, mildly annoyed but holding back]
My favorite mug... Okay, seriously, watch the door next time.
```

---

### Nhịp 3 — Văn phòng (`Reinforce — Lỡ lời`)

**Lượt 6 — `Jessica - Playful, Bright, Warm`:**
```text
[soft, sincere, gentle apology]
Hey... I didn't mean to hurt your feelings earlier. Are we good?
```

**Lượt 7 — `Mark - Natural Conversations`:**
```text
[quiet, softening, appreciative]
Yeah... yeah, it's okay. Thanks for saying that.
```

---

### Nhịp 4 — Chuyến tàu đông (`Participate — Meaningful Recall`)

*(Chèn SFX tiếng tàu phanh nhẹ + tiếng giẫm chân; sau Lượt 8 để **4 giây im lặng** trên màn hình trước khi phát Lượt 9.)*

**Lượt 8 — `Mark - Natural Conversations`:**
```text
[surprised, slight wince]
Ow—hey!
```

*(Khoảng chờ `4.0s` cho người xem tự hoàn thành câu `"Oh, sorry! ______"`.)*

**Lượt 9 — `Jessica - Playful, Bright, Warm`:** *(Đáp án xác nhận sau khoảng chờ)*
```text
[breathless, apologetic, polite]
Oh, sorry! I didn't mean to step on your foot!
```

**Lượt 10 — `Mark - Natural Conversations`:**
```text
[friendly, relaxed, brushing it off]
No worries, it's packed in here.
```

---

### Nhịp 5 — Lỡ lộ kết phim (`Transfer — Kết mở`)

**Lượt 11 — `Jessica - Playful, Bright, Warm`:**
```text
[shocked, betrayed gasp, playful disbelief]
Wait—did you just tell me the ending?! I haven't watched it yet!
```

*(Chừa `5.0s` cho người xem tự nói câu đáp hoàn chỉnh trước khi kết thúc clip; trên màn hình chỉ hiện câu ngắn tiếng Anh: `"Your turn — what would you say?"`.)*

---

## 3. Tự kiểm *Linguistic & Experience QA* (`QA-1..QA-5`)
- **QA-1 (`Collocation`):** `I didn't mean to`, `hurt your feelings`, `step on your foot`, `No worries`, `it's packed in here`, `watch the door` đều là cụm tự nhiên tần suất cao.
- **QA-2 (`Sắc thái`):** Tách rõ `3` tầng cảm xúc (hoảng hốt vội vàng → áy náy thật lòng → nhẹ nhàng xoa dịu); không có câu bắt lỗi kiểu *"Đừng nói X"*.
- **QA-3 (`Show, Don't Explain`):** `0` câu tiếng Việt, `0` định nghĩa từ điển. Ba ngữ cảnh (ly cà phê, cái cốc, lời nói đùa) cùng trỏ vào một hành vi vô ý có hậu quả; Nhịp 4 buộc người học tự gọi câu trước khi nghe đáp án.
- **QA-4 (`Nhịp A2→B1`):** Câu ngắn `5–11` từ, có khoảng thở tự nhiên (`...`, `—`) và không chồng chéo từ hiếm.
- **QA-5 (`Audio & An toàn R-47`):** Toàn bộ nhân vật là người trưởng thành/đồng nghiệp (`laptop`, `văn phòng`, `tàu điện`), không có nhân vật trẻ em.
