# Spike S-1 — Kiểm định giọng AI song ngữ & quy trình Linguistic QA (`AMN-15`)

**Trạng thái:** Đã test & chốt `2` giọng hội thoại EN (`Jessica - Playful, Bright, Warm` và `Mark - Natural Conversations`) + quy chuẩn format ElevenLabs Text-to-Dialogue (2026-12-02); chờ chốt giọng dẫn tiếng Việt và đề tài Pilot 01 (`L1`).
**Phục vụ:** [EPIC-037A](../../../../Tasks/epics/EPIC-037_derisk-english-learning-system/incomplete/EPIC-037A_voice-and-qa-spike.md) · `A41` · `R-44` · `CR-37` · `CR-41` · `CH-4` · `AX-3` · `AX-5`
**Nhánh làm việc:** `wip/amn15` ([D-173](../../../Decisions/D-173_per-niche-git-worktree-production.md))

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Kiểm chứng giả định `A41` trước khi dựng Pilot 01: giọng AI song ngữ (`ElevenLabs`) có truyền tải được `3` sắc thái (*trung tính, thân mật, cảm xúc/đùa*), nối âm tự nhiên và khoảng chờ *Active Recall* mà không nghe máy móc hay lệch nghĩa (`R-44`). |
| Đầu vào cần thử | `4` đoạn ngắn (`~90` giây tổng cộng, tiêu tốn khoảng `~1.400` credits ElevenLabs) để copy-paste tạo âm thanh mẫu. |
| Quy trình QA ngôn ngữ | Bộ kiểm `5` bước *linguistic QA* bắt buộc (`CR-41`, `AX-3`, `AX-5`) trước khi bất kỳ kịch bản nào được xuất bản. |
| Bước tiếp | Owner tạo `2–3` take mẫu (1 giọng EN + 1 giọng VI, hoặc 1 giọng song ngữ `Multilingual v2` / `v4`), nghe trên tai nghe/điện thoại và điền §4. |

---

## 1. Các bài test giọng đọc (`4` biến số cần nghe bằng tai)

| Bài test | Mục đích kiểm chứng | Tiêu chí đạt |
| :--- | :--- | :--- |
| **T1 — Sắc thái & mức trang trọng** | Phân biệt `I'm very tired` (trung tính) vs `I'm exhausted` (nhấn mạnh) vs `I'm worn out` (thân mật) vs `I'm running on fumes` (hình ảnh) | Người nghe phân biệt được độ nặng và cảm xúc qua ngữ điệu, không đọc đều như liệt kê từ điển |
| **T2 — Hội thoại đời thực & nối âm** | Đoạn đối đáp 2 vai dùng `ended up`, `something came up`, `take a rain check`, `pretty chill` | Có nhịp nhấn, nối âm tự nhiên (`end-up`, `came-up`), không gãy nhịp giữa câu |
| **T3 — Trêu đùa & cảm xúc** | Câu nói đùa nhẹ (`You're kidding me!`, `I'm just messing with you.`) vs cảm xúc thật (`We got our wires crossed.`, `It left me feeling...`) | Nghe ra giọng đùa thân thiện thay vì tức giận hoặc vô cảm |
| **T4 — Chuyển ngữ Việt–Anh & tốc độ chậm** | Giọng dẫn tiếng Việt chèn cụm tiếng Anh + so sánh đọc chậm tự nhiên với làm chậm `85%` | Không méo thanh điệu tiếng Việt, không hụt hơi/rè tiếng khi đọc chậm |

---

## 2. Văn bản copy-paste tạo audio mẫu trên ElevenLabs (`D-006`)
*(Ghi chú kỹ thuật: trong môi trường hiện tại chưa cấu hình API key ElevenLabs, owner dùng trực tiếp gói đã có để thử `2` phương án: **PA-1** 1 giọng `Multilingual v2/v4` đọc cả Việt–Anh; **PA-2** tách 1 giọng Việt dẫn + 1–2 giọng EN bản xứ cho hội thoại.)*

### Khối A — Giọng dẫn tiếng Việt chèn cụm tiếng Anh (`T1` + `T4`)
```text
Nhiều bạn hay dùng "I'm very tired" cho mọi tình huống. Câu này hoàn toàn đúng, nhưng nghe khá trung tính. Nếu bạn vừa chạy xong một ngày kiệt sức, người bản xứ thường nói "I'm exhausted". Còn thân mật hơn với bạn bè, họ hay nói "I'm worn out", hoặc "I'm running on fumes" khi gần như cạn sạch năng lượng.

Hãy thử nghe lại hai câu sau và tự chọn sắc thái hợp với bạn:
"I'm worn out." ... ... "I'm running on fumes."
```

### Khối B — Hội thoại tiếng Anh tự nhiên 2 nhân vật (`T2` + `T3`)
*(Quy chuẩn copy-paste cho **ElevenLabs Text-to-Dialogue** theo xác nhận của owner 2026-12-02: tên giọng/nhân vật để **ngoài** khung; trong mỗi khung copy chỉ chứa `[tag cảm xúc]` và lời thoại, **không** đặt `Speaker A/B` trong ngoặc vuông `[...]`.)*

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

### Khối C — Bài test đọc chậm tự nhiên vs tốc độ `85%` (`T4`)
*(Tạo 1 bản đọc ở tốc độ mặc định `1.0x` với dấu ngắt rõ, sau đó kiểm tra bản `0.85x` xem có bị méo tiếng không.)*
```text
We were only going to grab a coffee, ... but we ended up talking for three hours.
```

---

## 3. Quy trình *Linguistic QA* bắt buộc (`CR-41`, `R-44`, `AX-3`, `AX-5`)
Mọi kịch bản `AMN-15` trước khi tạo audio phải qua đủ `5` bước kiểm tra sau (do owner không phải người bản ngữ):

| Bước | Kiểm tra gì | Cách kiểm chứng | Tiêu chí chặn |
| :---: | :--- | :--- | :--- |
| **QA-1** | Collocation & ngữ cảnh | Tra đối chiếu từ điển Anh–Anh (*Oxford / Cambridge / Longman*) hoặc corpus thực tế cho từng cụm | Loại bỏ mọi câu ghép tự suy luận không có trong dùng thật |
| **QA-2** | Sắc thái & mức trang trọng | Ghi rõ nhãn mỗi câu: *Neutral / Casual / Formal / Playful* (`AX-3`) | Không dạy câu đúng ngữ pháp là "sai" (cấm *"Đừng nói X"*) |
| **QA-3** | Tương thích chuyển ngữ | Đọc to câu tiếng Việt giải thích: tự nhiên, không dịch thô từ tiếng Anh | Sửa mọi câu tiếng Việt nghe sượng kiểu dịch máy |
| **QA-4** | Nhịp nhấn & phát âm | Đánh dấu từ mang nghĩa chính, chỗ nối âm và phiên âm cụm khó | Không ép đọc từng từ rời rạc ngang bằng |
| **QA-5** | Nghe kiểm âm thanh | Nghe lại 100% audio sau khi xuất (tập trung `T1–T4` và thanh điệu tiếng Việt) | Bắt buộc tạo lại câu hoặc đổi giọng nếu nghe máy móc/sai dấu |

---

## 4. Phiếu chấm nghe của Owner (`A41`)
*(Owner đã nghe thử trên ElevenLabs `D-006` ngày 2026-12-02 và gửi ảnh cấu hình đối thoại `Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations`.)*

| Tiêu chí nghe | Phương án PA-1 (1 giọng song ngữ) | Phương án PA-2 (tách giọng VI + EN) | Ghi chú của owner |
| :--- | :---: | :---: | :--- |
| T1: Phân biệt rõ sắc thái mệt (*tired / worn out / fumes*) | — | `Đạt` | *"Tôi đã nghe, và mọi thứ rất tuyệt vời"* (2026-12-02) |
| T2: Nhịp nối âm & đối đáp hội thoại tự nhiên | — | `Đạt` (`Jessica` + `Mark`) | `Jessica - Playful, Bright, Warm` & `Mark - Natural Conversations` rất đạt |
| T3: Giọng đùa nhẹ (*just messing with you*) nghe thật | — | `Đạt` (`Jessica` + `Mark`) | Giữ nguyên format Dialogue: chỉ để `[tag cảm xúc]` trong khung copy, tên giọng để ngoài |
| T4: Tiếng Việt chuẩn dấu & bản đọc chậm không méo tiếng | `Chờ xác nhận giọng VI` | `Đạt phần nghe` / `Chờ chốt tên giọng VI` | Chờ owner xác nhận dùng `Jessica/Mark` đọc VI hay 1 giọng Việt riêng |
| **Kết luận chọn phương án giọng cho Pilot 01** | — | **Đạt (EN: `Jessica` + `Mark`)** | Chốt `Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations` cho hội thoại EN; còn xác nhận tên giọng dẫn VI |
