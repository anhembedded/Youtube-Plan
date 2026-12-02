# Spike S-1 — Kiểm định giọng AI tiếng Anh & quy trình Linguistic / Experience QA (`AMN-15`)

**Trạng thái:** Đã test & chốt `2` giọng hội thoại EN (`Jessica - Playful, Bright, Warm` và `Mark - Natural Conversations`) + quy chuẩn format ElevenLabs Text-to-Dialogue (2026-12-02). Theo định hướng **`No Vietnamese Narration`** (`SL-04 v0.3`), bỏ yêu cầu giọng dẫn giải thích tiếng Việt trong bài học chính; sẵn sàng bổ sung kiểm chứng cảnh *Show, Don't Explain* khi owner mở thử nghiệm.
**Phục vụ:** [EPIC-037A](../../../../Tasks/epics/EPIC-037_derisk-english-learning-system/incomplete/EPIC-037A_voice-and-qa-spike.md) · `A41` · `A38` · `R-44` · `CR-37` · `CR-41` · `CH-4` · `AX-3` · `AX-5`
**Nhánh làm việc:** `wip/amn15` ([D-173](../../../Decisions/D-173_per-niche-git-worktree-production.md))

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Kiểm chứng `A41`: cặp giọng AI tiếng Anh (`ElevenLabs`) có truyền tải trọn sắc thái (*chân thành, mỉa mai, thân mật, trêu đùa*), nối âm tự nhiên và khoảng chờ *Meaningful Recall* để người học `A2→B1` **hiểu trực tiếp không cần lời dẫn tiếng Việt (`No Vietnamese Narration`)**. |
| Kết quả đã kiểm | Owner đã nghe thử `Jessica - Playful, Bright, Warm` & `Mark - Natural Conversations` ngày `2026-12-02`: **rất đạt** cho hội thoại, sắc thái và độ tự nhiên (`T1–T3`). |
| Quy trình QA | Bộ kiểm `5` bước bắt buộc (`CR-41`, `AX-2`, `AX-3`, `AX-5`), kiểm cả độ chuẩn ngôn ngữ lẫn tiêu chí *Show, Don't Explain* (hiểu không cần bản dịch). |
| Bước tiếp | Khóa quy chuẩn copy ElevenLabs Text-to-Dialogue; bổ sung mẫu thử sắc thái điện ảnh (*"That's great!"* chân thành vs mỉa mai) và chuỗi đa ngữ cảnh (`I didn't mean to`) khi owner cho phép chạy thử nghiệm `A38`. |

---

## 1. Các bài test giọng đọc & truyền tải không cần dịch (`4` biến số cần nghe bằng tai)

| Bài test | Mục đích kiểm chứng | Tiêu chí đạt |
| :--- | :--- | :--- |
| **T1 — Sắc thái & điện ảnh** | Phân biệt `I'm very tired` vs `exhausted` vs `worn out` vs `running on fumes`, và **cùng câu `"That's great!"` ở 2 sắc thái: chân thành vs mỉa mai** | Người nghe cảm nhận ngay thái độ thật qua ngữ điệu mà không cần ai giải thích *"câu này là mỉa mai"* |
| **T2 — Hội thoại đời thực & nối âm** | Đoạn đối đáp 2 vai (`Jessica` + `Mark`) dùng `ended up`, `something came up`, `take a rain check`, `pretty chill` | Có nhịp nhấn, nối âm tự nhiên (`end-up`, `came-up`), không gãy nhịp giữa câu |
| **T3 — Trêu đùa & cảm xúc** | Câu nói đùa nhẹ (`You're kidding me!`, `I'm just messing with you.`) vs cảm xúc xin lỗi chân thành (`I didn't mean to!`) | Nghe ra giọng đùa thân thiện thay vì tức giận hoặc vô cảm |
| **T4 — Nhịp *Comprehensible Input* & khoảng chờ *Participate*** | Câu nói tự nhiên ở tốc độ dễ nghe cho `A2→B1` + khoảng im lặng hoàn thành câu (*"Oh, sorry! ..."*) | Không méo tiếng khi đọc chậm vừa phải; nhịp chờ khớp ngữ cảnh để người xem tự nói tiếp |

---

## 2. Văn bản copy-paste chuẩn **ElevenLabs Text-to-Dialogue** (`D-006`)
*(Quy chuẩn bắt buộc cho mọi script `AMN-15` theo xác nhận của owner `2026-12-02`: tên giọng/nhân vật để **ngoài** khung; trong mỗi khung copy chỉ chứa `[tag cảm xúc]` và lời thoại, **không** đặt `Speaker A/B` trong ngoặc vuông `[...]`.)*

### Khối A — *(Đã bỏ theo nguyên tắc `No Vietnamese Narration`)*
- Theo định hướng `SL-04 v0.3` (`2026-12-02`), bài học chính **không sử dụng lời dẫn giải thích tiếng Việt**. Phần kiểm giọng song ngữ Việt–Anh trong bản thảo cũ không còn dùng trong video học chính.

### Khối B — Hội thoại tiếng Anh tự nhiên 2 nhân vật (`T2` + `T3` — Đã test đạt)

**Lượt 1 — `Jessica - Playful, Bright, Warm`:**
```text
[casual, upbeat]
Hey, are you still up for coffee tonight?
```

**Lượt 2 — `Mark - Natural Conversations`:**
```text
[apologetic, warm]
Ah, something came up at work. Can we take a rain check?
```

**Lượt 3 — `Jessica - Playful, Bright, Warm`:**
```text
[playful teasing]
Seriously? You're kidding me! ... Nah, I'm just messing with you. Happens to the best of us.
```

**Lượt 4 — `Mark - Natural Conversations`:**
```text
[relieved, conversational]
Thanks! I ended up staying late to fix a bug, and honestly I'm worn out. Let's play it by ear this weekend.
```

### Khối C — Bài test *Meaning Through Experience* (`Contextual Variation` + sắc thái chân thành vs mỉa mai, sẵn sàng kiểm `A38`)

**Cảnh C1 (*"That's great!"* — chân thành, `Jessica - Playful, Bright, Warm`):**
```text
[genuinely excited, warm]
Wait, you got the job?! Oh, that's great! I'm so happy for you!
```

**Cảnh C2 (*"That's great..."* — mỉa mai trước deadline, `Mark - Natural Conversations`):**
```text
[exhausted, dry sarcastic sigh]
My laptop just crashed right before the deadline. ... Great. That's great.
```

**Cảnh C3 (*Contextual Variation* cho `I didn't mean to` — lượt đáp `Participate`, `Jessica - Playful, Bright, Warm`):**
```text
[flustered, apologetic]
Oh, I'm sorry! I didn't mean to! Are you okay?
```

---

## 3. Quy trình *Linguistic & Experience QA* nội bộ (`CR-41`, `R-44`, `AX-2`, `AX-3`, `AX-5`)
Mọi kịch bản `AMN-15` trước khi tạo audio rà theo checklist nội bộ sau (giữ gọn thành checklist thiết kế, không tạo cổng kiểm mới; `A38` vẫn giữ **Chưa kiểm chứng** cho tới khi test người học thật):

| Bước | Kiểm tra gì | Cách kiểm chứng | Tiêu chí chặn |
| :---: | :--- | :--- | :--- |
| **QA-1** | Collocation & nghĩa cốt lõi | Tra từ điển Anh–Anh (*Oxford / Cambridge / Longman*) cho từng cụm; không khóa nghĩa theo 1 ngữ cảnh hẹp và không gán nhãn tần suất nếu chưa tra nguồn | Loại bỏ câu ghép tự suy luận; giữ định nghĩa cốt lõi chính xác |
| **QA-2** | Sắc thái & mức trang trọng | Ghi rõ `[tag cảm xúc]` và ngữ cảnh quan hệ giữa 2 nhân vật (`AX-3`); tách phần tag diễn xuất khỏi từ vựng dạy người học | Không dạy câu đúng ngữ pháp là "sai" (cấm *"Đừng nói X"*) |
| **QA-3** | **Show, Don't Explain** (không cần dịch) | Che hoàn toàn phụ đề Việt để kiểm xem cảnh có tự truyền đạt nghĩa mà không cần lời dẫn tiếng Việt | Loại bỏ mọi lời giảng tiếng Việt; sửa cảnh nếu ngữ cảnh chưa đủ |
| **QA-4** | Nhịp nhấn & tốc độ `A2→B1` | Đánh dấu từ mang nghĩa chính, chỗ nối âm và khoảng ngừng chờ tự bật câu (*Participate*) | Không đọc quá nhanh nuốt chữ hoặc đọc rời rạc thiếu cảm xúc |
| **QA-5** | Nghe kiểm âm thanh | Nghe lại 100% audio sau khi xuất, đặc biệt độ khớp giữa `[tag cảm xúc]` và ngữ cảnh cảnh quay | Bắt buộc tạo lại lượt thoại nếu ngữ điệu lệch sắc thái |
| **QA-6** | **Visual Semantics** | Kiểm bảng đạo diễn có đủ `Intention → Consequence → Reaction` để tránh nhầm nghĩa (vd `"I didn't mean to"` ≠ `"I'm sorry"`) | Bổ sung khung hình thể hiện ý định ban đầu nếu dễ hiểu nhầm |
| **QA-7** | **Comprehensible Input** xung quanh | Rà từ vựng phụ quanh cụm chính theo trình độ `A2→B1` | Giản lược các câu phụ quá khó hoặc mơ hồ không cần thiết |
| **QA-8** | **Entertainment** & mạch truyện | Đọc kịch bản khi bỏ nhãn "dạy học": tình huống có diễn biến, bất ngờ hoặc *running gag* đáng xem không? | Tránh chuỗi ví dụ rời rạc lặp cấu trúc |
| **QA-9** | Phân biệt `4` kiểu kiểm tra | Xác định rõ lượt chờ kiểm *Comprehension / Targeted Recall / Free Response / Transfer*; có câu mẫu tham khảo sau khi chờ mở | Không chấm sai một câu tự nhiên khác ở bài *Free Response* |
| **QA-10** | Xác nhận thực địa (`A38`) | Đo trực tiếp xem người học `A2→B1` thật có hiểu không cần dịch và còn nhớ sau `1` ngày / `7` ngày không | Không kết luận `A38` đạt chỉ từ cảm nhận nội bộ |

---

## 4. Phiếu chấm nghe của Owner (`A41`)
*(Owner đã nghe thử trên ElevenLabs `D-006` ngày `2026-12-02` và gửi ảnh cấu hình đối thoại `Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations`.)*

| Tiêu chí nghe | Phương án đã test (`Jessica` + `Mark`) | Ghi chú của owner |
| :--- | :---: | :--- |
| T1–T3: Sắc thái, nối âm tự nhiên, giọng đùa nhẹ & hội thoại 2 vai | **`Đạt`** | *"2 giọng tui dùng, rất đạt... tôi đã nghe, và mọi thứ rất tuyệt vời"* (`2026-12-02`) |
| Quy chuẩn xuất script cho ElevenLabs | **`Đã chốt`** | Tên giọng để **ngoài** khung; trong khung chỉ ghi `[tag cảm xúc]` + lời thoại, bỏ `[Speaker A/B]` |
| T4 & Khối C (`Show, Don't Explain` không lời dẫn Việt) | `Sẵn sàng kiểm bổ sung` | Khi owner mở bước thử nghiệm cảnh không lời dẫn Việt (`A38`), chạy thử Khối C để kiểm độ rõ không cần `CC` |
