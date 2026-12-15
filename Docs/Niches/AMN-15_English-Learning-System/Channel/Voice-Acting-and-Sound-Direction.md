# Quy chuẩn Diễn xuất Giọng nói & Đạo diễn Âm thanh (`CH-6`, `AMN-15`)

> [Quy tắc biên tập AMN-15](../rules/01_EDITORIAL_RULES.md) · Đọc thử lời thoại để tìm mục đích, subtext, nhịp giao lượt và cách từng nhân vật phản ứng. Nghe cue có sarcasm, deadpan hoặc chốt câu ở tốc độ thường và ghi cue cần giảm cường độ, khoảng dừng hoặc độ lên giọng.

> **Trạng thái:** Quy chuẩn chính thức (`Channel/`, kế thừa và nâng cấp từ `CH-4` theo chỉ đạo của Owner ngày `2026-12-03`). Áp dụng cho mọi kịch bản thoại, chỉ đạo ElevenLabs Text-to-Dialogue và bảng âm thanh của `AMN-15`.

---

## 1. Nguyên tắc Cốt lõi (*Sitcom Performance, Not Educational Narration*)

> **Hãy đạo diễn giọng nói như đang làm phim hoạt hình sitcom, không phải đọc narration cho video giáo dục.**  
> Sáu nhân vật (`BP-01..BP-06`) phải có **cách diễn riêng**, chứ không chỉ sáu giọng đọc khác nhau.

Mô tả kiểu gắn nhãn cảm xúc chung chung (ví dụ chỉ ghi `[panicked]` hay `[deadpan]`) chỉ cho AI biết trạng thái tĩnh, chưa thể hiện được **diễn biến tâm lý**, **nhịp thoại** và **chất hài** của nhân vật. Đặc biệt, hài kịch kiểu *deadpan* (như `Cap`) không đến từ việc cố tỏ ra hài hước, mà từ việc nói một câu vô lý với **sự nghiêm túc và bình thản tuyệt đối**.

---

## 2. `9` Nguyên tắc Viết Chỉ đạo Giọng nói cho AI (`Voice Acting Rules`)

Mọi AI viết kịch bản hoặc xuất khối thoại cho `AMN-15` phải tuân thủ `9` quy tắc sau:

1. **Direct the voice performance, not merely the emotion.**
2. **Treat every dialogue line as a character performance in an animated sitcom, not educational narration.**
3. **Specify emotional progression, vocal energy, pacing, hesitation, emphasis, breath, subtext and comedic timing where appropriate.**
4. **Place audio descriptors immediately before the words they affect.**
5. **Preserve each character's established personality and speaking style.**
6. **Avoid excessive audio tags, conflicting emotional instructions, exaggerated artificial delivery and generic narrator voices.**
7. **Comedy may come from contrast, understatement, silence, unexpected sincerity or deadpan delivery rather than deliberately funny intonation.**
8. **Coordinate voice acting with facial expressions, character poses, comic effects, camera direction, sound effects and music.**
9. **Keep the spoken dialogue unchanged unless explicitly authorized to revise it.**

### Ví dụ Chuẩn (*Shock → Panic → Remorse* vs *Deadpan*, Spike `S-2`)

- **Gemma (`Jessica - Playful, Bright, Warm`):**
  ```text
  [sharp gasp] [startled] Oh no! [frantically, voice rising] I'm so sorry—[voice softens, genuinely remorseful] I didn't mean to!
  ```
  *(Chuyển biến `3` chặng rõ rệt: phản ứng bản năng → nói nhanh hơi cuống → giọng mềm xuống chân thành.)*

- **Cap (`Mark - Natural Conversations`):**
  ```text
  [matter-of-fact, effortlessly calm] Good thing I brought a spare laptop.
  ```
  *(Nói như chuyện hiển nhiên; không cười, không cố nhấn giọng gây hài, không mỉa mai.)*

---

## 3. Nguyên tắc Đạo diễn Âm thanh & Điều khiển Nhịp Im lặng (*Sound Direction*)

1. **Điều khiển khoảng lặng bằng timeline dựng video:** Không phụ thuộc hoàn toàn vào audio tag của TTS để tạo khoảng lặng dài. Hãy tách riêng từng lượt thoại (`vo_<nhân_vật>.mp3`) và đặt khoảng lặng chính xác trên timeline của `vidkit` / `CVLS`.
2. **Đo thời lượng thực tế sau khi tạo voice:** Thời lượng beat trong kịch bản ban đầu chỉ là ước lượng; ngay khi có file voice thật, phải đo `duration` thực tế (`ffprobe`) và cập nhật lại bảng nhịp trước khi dựng cảnh.
3. **Phối hợp đa lớp âm thanh:** Mỗi cảnh phải lập bảng `Sound Direction` rõ `3` cột (*Thời điểm · Âm thanh · Ý đồ*), khớp chặt với biểu cảm, `SFX`, ngắt `BGM` và khoảng giữ hình cho khán giả bật cười.

## Cue theo nhịp truyện và nhịp học

- Tách cue thoại, cười, Foley, ambience và nhạc trên timeline. Khi cắt sang không gian mới, chọn một dấu hiệu nghe được có nguồn, như bước chân, tiếng cửa hoặc ambience bắt đầu trước hình. Cảnh phản ứng có thể dùng một tiếng cười thật, lấy hơi hoặc lời tự nói ngắn theo đúng pose và giọng nhân vật. Để cue làm rõ biến chuyển rồi nhường chỗ cho khoảng thở. [Mốc cười của Gemma ở S04](../Videos/pilot01-weekend-plans/owner-review/s04-v228/README.md)
- Với Notebook, dùng một cue giấy nhẹ, nhất quán tại ranh giới giữa hai cụm. Đặt sau nội dung cũ và trước từ đầu của Note mới. Nghe lại để chắc người xem nhận ra sự thay đổi và nghe trọn âm đầu. Trong outro, để nhạc nhường lời ở mảng deadpan rồi trở lại ở câu chào. [Bốn cue giấy và mức đo của Pilot](../Videos/pilot01-weekend-plans/owner-review/notebook-v233/note-cue-measurements.json)

## Khoảng nghỉ khi chỉ đạo và ráp thoại

Giữ giọng đã duyệt của từng nhân vật. Gemma có thể nói nhanh ở đỉnh hào hứng rồi nhẹ lại khi lắng nghe. Cap giữ nhịp gọn, bình tĩnh và để deadpan có phản ứng kế tiếp. Lời dẫn học tập ngắt giữa các đơn vị kiến thức. Trong một take, ngắt ý theo cú pháp và diễn xuất. Giữa hai take, để nhân vật nghe, tiếp nhận và đáp, rồi trừ khoảng im có sẵn ở hai đầu khỏi mốc khoảng nghỉ cần dựng. Giữ ambience hoặc để im theo chủ ý từng beat. [Quy tắc nhịp AMN-15](README.md#nhịp-và-khoảng-thở-trong-toàn-tập)
