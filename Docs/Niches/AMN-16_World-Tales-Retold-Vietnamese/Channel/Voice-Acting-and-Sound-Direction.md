# Quy chuẩn Diễn xuất Giọng đọc, Audio Tags & Cổng Giọng đọc (`CH-6`, `CH-7`, `AMN-16`)

- **Hồ sơ cha:** [`Channel/README.md`](README.md) · **Luật gốc:** [`../rules/03_STYLE_GUIDE.md`](../rules/03_STYLE_GUIDE.md)

---

## 1. Giọng đọc là Diễn xuất (5 Yếu tố cho Từng Cụm Beat)

Mọi cụm beat trong `05b_VOICE_PRODUCTION.md` **bắt buộc** khai báo đủ 5 chiều chỉ đạo diễn xuất (không viết chung chung kiểu *"đọc vui vẻ"*) và chuyển trực tiếp thành đầu vào cho TTS (`Audio Tags` hoặc dấu câu + cấu hình giọng + khoảng lặng):

1. **Ý đồ diễn xuất:** Đoạn này dùng để gài bẫy tò mò, tung cú *punchline* công sở, tạo cao trào hay hạ tông lắng?
2. **Trạng thái cảm xúc:** Tò mò, hóm hỉnh, mỉa mai nhẹ, hồi hộp, hay trầm tĩnh?
3. **Thái độ người kể:** Nháy mắt cùng người xem, *deadpan* tỉnh bơ, đồng cảm với nhân vật, hay nghiêm túc?
4. **Ngữ điệu, nhịp & ngắt nghỉ:** Câu dẫn nhịp nhanh gọn như trò chuyện; trước punchline ngắt một nhịp nhỏ; tên riêng phát âm chậm rõ; khoảng lặng `>= 0,5 s` đưa ra ngoài vào `timeline.json` (`video-retime`).
5. **Điểm chuyển cảm xúc:** Chỉ rõ `T-ID` kết thúc đoạn hài và `T-ID` bắt đầu vùng nghiêm (`[NO-HUMOR ZONE]`) để giữ chuyển tông mượt, tự nhiên.

---

## 2. Cấu trúc Một Luồng Section/Subsection (`Single Source` + Audio Tags · `D-212`)

Trong mọi hồ sơ `05b_VOICE_PRODUCTION.md` mới của `AMN-16` (mẫu [`05b_VOICE_PRODUCTION.amn16.template.md`](../Workflow/templates/05b_VOICE_PRODUCTION.amn16.template.md)):
- **Duy trì đúng 1 luồng văn bản tại `§4`** (chia theo `### SC-nn` và các khối ```` ```text ```` cho từng `T001..Tnn`) để Owner đọc và duyệt trực tiếp toàn bộ lời đọc lẫn `[tag]` diễn xuất, **không lặp bảng `§3b` hay `TSV` `§4b`**.
- **Bản `CLEAN` rút tự động:** Khi tạo phụ đề `.srt` hoặc chạy giọng local (`G1`) không hỗ trợ Audio Tags, bóc `[...]` tự động bằng `strip_voice_tags.py <05b> --markdown`.
- **Quy tắc đồng bộ tuyệt đối:**
  - `§4` phải giữ `T001..Tnn` duy nhất theo thứ tự, tên file audio duy nhất (`voice/...`), `0` `<break>` SSML, `0` `[pause]`/`[nghỉ]`, `0` tag SFX, không gắn tag tràn lan (`--max-tag-ratio 0.85`), và khớp `100%` lời với `05_SCRIPT.md` sau khi bóc `[tag]` *(danh sách `BANNED_TAGS` documentary cũ đã được **gỡ bỏ `2026-12-29`**, `strip_voice_tags.py: BANNED_TAGS = []`)*.
  - Xác minh kỹ thuật bằng:
    ```powershell
    python .github/scripts/check_voice_acting.py <path/to/05b_VOICE_PRODUCTION.md> --script <path/to/05_SCRIPT.md> --profile amn16
    python .github/scripts/check_voice_sync.py <path/to/05b_VOICE_PRODUCTION.md> --script <path/to/05_SCRIPT.md> --max-tag-ratio 0.85
    ```

---

## 3. Chiến lược Audio Tags theo Model & Khóa Giọng của Owner

1. **Đối chiếu khả năng model (không dùng danh sách đóng khung):**
   - Trước khi đưa một tag mới vào sản xuất, kiểm tra xem `model_id` hiện hành có hiểu tag đó là *delivery inflection* hay đọc thành tiếng Anh.
   - Trên **`eleven_v4` (`language_code="vi"`)** với `Trọng Nhân` (`suTVCcP9E3x5q1uX2iMu`) và `Tung Anh` (`cKxI7IOUsPeiDfNgV1cE`), tập 15 thẻ gốc từng qua kiểm Scribe STT (`scribe_v2`, `0` lỗi đọc thành chữ): `[chuckles]`, `[confident]`, `[confused]`, `[conversational]`, `[curious]`, `[dryly]`, `[excited]`, `[measured]`, `[mischievously]`, `[sad]`, `[sarcastic]`, `[sober]`, `[surprised]`, `[thoughtful]`, `[warmly]`. *(Lưu ý diễn xuất `AMN-16` `2026-12-29`: hạn chế `[sad]` bề mặt — ưu tiên đọc phẳng/kiềm chế `[flatly]`, `[hollow]`, `[quietly]` để câu đau tự cắt.)*
2. **Gỡ bỏ `BANNED_TAGS` documentary cũ (`2026-12-29`) & Hàng rào cứng hiện hành:**
   - Theo quyết định cập nhật `2026-12-29` (đồng bộ [rules/voice-director.md](../rules/voice-director.md) và `strip_voice_tags.py: BANNED_TAGS = []`), lệnh cấm cũ đối với các thẻ cận mic (`softly`, `quietly`, `hushed`, `whisper`, `sighs`, v.v.) **đã được gỡ bỏ**. Các thẻ cận mic và tag ghép mô tả (compound tags) **được phép dùng khi đúng ngữ cảnh cảnh quay**, miễn là khai đủ trong header `05b` và vượt qua `Scratch A/B` + STT + tai Owner trước khi gen hàng loạt.
   - **Vẫn cấm cứng (luật engine/sản xuất):** SSML `<break>`, tag `[pause]`/`[nghỉ]` nướng trong WAV (`D-212`), tag `SFX`/âm nền (`[rain]`, `[door slams]`), nhãn biên tập copy từ `05_SCRIPT.md`, và mọi tag hài/cười/mỉa trong `[NO-HUMOR ZONE]`. Tránh rập khuôn 2–3 tag cho cả phim; tránh đổi tag gắt trong câu `< 12` từ; lạm dụng `[sighs]` trên lời dẫn tả lại chữ *"thở dài"* cũng không khuyến khích.
3. **Chống gắn tag máy móc & Tách bạch Sound Mix:** Chỉ đặt tag ở câu có bước ngoặt sắc thái hoặc lời bình cần độ nhấn; **tuyệt đối không gắn tag cho mọi câu**. Sử dụng `previous_text`/`next_text` (Request Stitching) trong cùng cảnh để mạch đọc trơn tru. Các mô tả âm môi trường, EQ nhẹ, nhạc nền và khoảng lặng đặt theo `T-ID` ở mục `Âm thanh / nhịp cảnh` (không đưa vào ```` ```text ```` TTS); cấm *laugh track*, tiếng cười giả, *reaction SFX* có bản quyền và cấm áp quota SFX. Áp dụng nguyên tắc **`Sonic World-Building`** tại [`rules/03_STYLE_GUIDE.md §2`](../rules/03_STYLE_GUIDE.md): **`BGM` và `Ambience` phải đúng thời kỳ, địa lý và văn hóa tác phẩm**, cấm mượn nhạc lệch bối cảnh chỉ vì có sẵn trong kho.
4. **Khóa cấu hình & Vô hiệu hóa take cũ (`§5a`):** Không tự ý đổi `Voice ID`, `model`, `stability`, `similarity_boost` hay chuyển đổi giữa `K1` và `K2` khi Owner chưa yêu cầu hoặc chưa xác nhận lại. Nếu kịch bản/tag thay đổi sau khi đã có scratch audio, **không kế thừa `PASS` từ bản cũ** — phải liệt kê đủ ID sửa lời/payload và hàng xóm Stitching cần re-render tại `05b §5a`.

---

## 4. Cổng Chất lượng Giọng đọc (`Voice Quality Gate` — Nghe kiểm thực tế)

Chạy kiểm thử **Scratch A/B** trên các cảnh đại diện trước khi xin phép gen hàng loạt toàn bộ tập:

| # | Tiêu chí kiểm tra | Cách kiểm |
| :---: | :--- | :--- |
| 1 | Người kể có cá tính, quan điểm và sự hóm hỉnh tự nhiên không? | Nghe ghép cụm cảnh `1×` (Owner) |
| 2 | Tiếng cười có đến từ tình huống truyện chứ không phải nhồi slang? | Đối chiếu ngữ cảnh `05_SCRIPT.md` + nghe `1×` |
| 3 | Các meme dùng có phù hợp văn hóa & thời điểm sản xuất không? | So với bảng `MF-nn` (`Meme-Cultural-Research-Log`) |
| 4 | Giọng đọc thật có truyền tải đúng ý đồ diễn xuất từng beat? | Nghe đối chiếu `5` yếu tố diễn xuất ở `05b` |
| 5 | Nhịp *punchline*, khoảng nghỉ, nối câu có tự nhiên không? | Nghe file MP3 nối cụm cảnh (`0,35 s` đệm) |
| 6 | TTS có đọc nhầm Audio Tag thành lời thoại hoặc phát âm sai tên riêng không? | Scribe STT (`scribe_v2`) + nghe kiểm từ điển phát âm |
| 7 | Chuyển đổi giữa hài hước, hồi hộp và `[NO-HUMOR ZONE]` có mượt không? | Nghe cụm chuyển cảnh (ví dụ `T075 -> T078`) |
| 8 | Script `05` và `05b §4` (khi bóc tag) có đồng bộ `100%`? | `check_voice_sync.py` + `strip_voice_tags.py` exit `0` |

> **Phân công rõ:** Máy chỉ xác nhận được tiêu chí `(6)` (sàng STT) và `(8)`; tiêu chí `(1)–(5)` và `(7)` **bắt buộc do Owner nghe audio thật để nghiệm thu**.
