# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16 · v2.1)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Ai đã đưa Aladdin vào Nghìn lẻ một đêm? (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · Giọng trưởng thành, tỉnh bơ (*deadpan*), tò mò và có chính kiến — như người bạn mê lịch sử văn học kể chuyện phát hiện nguồn gốc cho người lớn nghe; tách bạch dữ kiện `[F-n]` khỏi giả thuyết `[H-1]` (`D-222`, `D-237`).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.1 (Rev 2.1 — Discovery, Meme & Attribution Pass · D-237 Single-Stream)` (nâng cấp từ `v2.0` (nền `v1.0` / `S1 v0.1`) để xử lý `PB-11` `120–150 s`, `NR-5` và chuẩn diễn xuất `D-237`; giữ nguyên `S1` làm mốc lịch sử cho bản dựng cũ `VP-036_vi`) · `UPSTREAM_VERSIONS: Pilot-Brief v0.1, S1 v0.1, Aladdin-Source-Rights, SRC-562, SRC-570` · `LAST_VALIDATED: 2026-12-16 (đã chạy `check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py`, `check_docs.py` trên v2.1; chưa đo VO v2.1)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi & Bảo toàn bản dựng v1.0:**
> 1. Bản v1.0 (320 tiếng, 22 ID) đã dựng thành VP-036_vi (88,10 s, giọng local giongHaiNgoai).
> 2. Bản v2.0 mở rộng F-11/F-12 và chuẩn Single-Stream. Bản v2.1 giữ 9 beat, 28 ID; sửa phạm vi hook, mạch hài và đối chiếu chứng cứ, nâng voice cues. **Không ghi đè VP-036_vi và không tự chọn engine**; cần Owner duyệt dựng v2.1 và đo lại thời lượng. Title mới là đề xuất biên tập; giữ video slug và cập nhật Publish-Pack/visual caption khi Owner duyệt.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Hook có phạm vi bản thảo → sự cố xuất bản → Diyab không được ghi công → nguồn gốc chưa rõ → đối chiếu chi tiết đời người kể → kết có callback. | 432 tiếng | — | 2026-12-16 | Giữ 9 beat / 28 ID, đối chiếu bổ sung nguồn Horta, TIME, AramcoWorld; không khẳng định ngày gặp lần đầu, động cơ hay tác giả gốc duy nhất. |
| **Pass B: Narrative Craft & Narrator POV** | T05–06 khê/đi deadline; T12 content/credit; T16 địa chỉ pha trộn; T23 kèo xin việc; T24/T26–27 thần đèn và ánh sáng; CTA hỏi về ghi công. | 432 tiếng | — | 2026-12-16 | Lời bình nguyên bản; chọn đúng tình huống, tránh bê các meme Ali Baba, không biến giả thuyết thành dữ kiện. |
| **Pass C: Editorial Refinement & Listening Experience** | Đồng bộ 28 ID, source clean ↔ single tagged stream; tách cue âm thanh ngoài payload, sửa timecode theo budget. | 432 tiếng | Chưa đo; tham chiếu 194 tiếng/phút từ scratch khác | 2026-12-16 | Đã chạy `check_narration.py --lang vi` (`66` câu, dài nhất `19` tiếng, `NR-5 PASS`, `3` mục `REVIEW`), `check_voice_sync.py` (`0` lỗi), `strip_voice_tags.py`; chưa thu audio v2.1. |

- **Tổng lời đọc v2.1:** 432 tiếng (28 ID; đếm đơn vị chữ/số tách bằng khoảng trắng, bỏ evidence và tag).
- **Thời lượng tính & ngoại suy (AA-23 / PB-11):** v1.0 lịch sử 320 tiếng, 73,65 s raw + 14,45 s nghỉ = 88,10 s. v2.0 có 428 tiếng, chưa thu. v2.1 ở 194 tiếng/phút ≈ 133.6 s raw + ~13 s nghỉ/màn nguồn = **~146.6 s (2:27)**; ở 220–240 tiếng/phút ≈ 121–131 s. Giọng local tốc độ v1.0 260,7 tiếng/phút sẽ chỉ ≈ 112 s, có thể dưới 120 s. Giữ cấu hình đã duyệt, Owner chọn engine và nghe scratch; không giả định nhịp cũ phù hợp.
- **Vector độ dài câu (`check_narration.py --lang vi`, `66` câu tính cả thẻ):** dài nhất `19` tiếng (`<= 25`, `NR-5 PASS`); `NR-1, NR-4, NR-6, NR-8..NR-11` `PASS`; `3` mục `REVIEW` advisory (`NR-2`, `NR-3`, `NR-7`). Không kế thừa kết quả nghe từ v1.0.
- **Mở đầu:** T01 nghịch lý ngắn trong ~3 s, T02 chỉ rõ bộ truyện và bản thảo được nói tới; không dùng claim “Aladdin không có trong Nghìn lẻ một đêm” theo nghĩa mọi ấn bản. T28 trả lời đúng chủ đề ghi công, không hỏi chung chung.

### 1b. Giọng kể & Kiểm tra Văn hóa (MF-nn · D-237)

- **Mục tiêu:** người bạn mê giải mã hồ sơ văn học, biết phát hiện nghịch lý và bình luận bằng liên tưởng hiện đại, không cười cợt nhân vật lịch sử. Không bê nguyên “bá khí”, “cổ điển, tôn trọng”, “server gốc” từ Ali Baba. 
- **MF-01 (T05): “Khê rồi”** — được Tuổi Trẻ 14/12/2026 ghi nhận cho tình huống trục trặc khó xử; chọn đúng lúc Galland hết truyện mà độc giả vẫn chờ. Nguồn: https://tuoitre.vn/nam-2026-co-gi-hot-diem-danh-nhung-cau-noi-trend-trieu-view-phu-song-mang-xa-hoi-100261213201422655.htm
- **MF-02 (T06, T12, T23):** deadline, content/credit, kèo xin việc là liên tưởng văn hóa công việc/mạng xã hội quen dùng do biên tập viết riêng, không tuyên bố là trend mới. Câu T16 dùng hài tỉnh bơ và T24/T26 dùng callback thần đèn/ánh sáng. Không dùng meme audio có bản quyền; không cài slang ở phần chứng cứ.
- **Phạm vi nghiên cứu:** tìm bài nhóm Facebook qua web search ngày 16/12/2026 bị robots.txt chặn; dùng báo chí công khai, không giả nhận đọc bài hoặc đo độ phổ biến trong group. 
- **I-01..I-08 là mã lời bình/diễn giải biên tập tạm cho v2.1 (không phải mã nguồn mới):** I-01 “lật tìm mỏi tay” là cách nói; I-02 ví von deadline; I-03 so sánh content/credit; I-04 địa chỉ truyện pha trộn là quan sát văn học, không giễu tôn giáo; I-05 liên tưởng Versailles, chưa chứng minh; I-06 “kèo” diễn đạt lời hứa không thành; I-07 callback thần đèn/ánh sáng & ghi nhận Diyab; I-08 câu hỏi ghi công. Đối chiếu mã với Source Dossier trước QG-5.

**Đối chiếu chứng cứ bổ sung (không thay S1/SRC-562/SRC-570; chưa lập 02_SOURCE_DOSSIER):**
- TIME, 23/05/2019, phỏng vấn Paulo Lemos Horta: https://time.com/5592303/aladdin-true-history/ — bản in 1712; nhà xuất bản thêm truyện Thổ Nhĩ Kỳ; nguồn gốc chưa rõ; việc học việc buôn vải, chuyến Versailles, lời hứa Lucas không thực hiện, nhà ở Aleppo. Nguồn thuật lại nhiều dữ kiện, chưa thay việc tra văn bản gốc.
- Horta, “How did Hanna Diyab meet Antoine Galland?” https://www.paulolemoshorta.com/questions/diyab-meets-galland — ghi cuộc tiếp xúc 17/3/1709; TIME tường thuật lần gặp 25/3. Chỉ dùng tháng 3/1709 ở narration và visual caption, không khóa ngày gặp lần đầu. 
- Bản dẫn liệu nhật ký Galland (John Payne): https://bobson.ludost.net/1001/www.wollamshram.ca/1001/Payne/aladdin/p13_intro.htm — nhật ký nhắc nghe chuyện và bản viết tiếng Ả Rập; T15 không dựng thành hai nguồn mâu thuẫn. 
- AramcoWorld, 2021: https://www.aramcoworld.com/en/articles/2021/the-1001-tales-of-hanna-diyab — tên Diyab có trong nhật ký nhưng không được Galland ghi công trong bản in; không suy diễn tác giả cố ý xóa tên.
- Horta, “What is Hanna Diyab’s memoir?” https://www.paulolemoshorta.com/questions/diyab-memoir — bản thảo Vatican được nhận diện bởi Lentin năm 1993; “Was Aladdin based on a real person?” https://www.paulolemoshorta.com/questions/was-aladdin-based-on-a-real-person — đây là giả thuyết học thuật, không chứng minh nhân vật có thật.
- Guardian, 02/11/2018: https://www.theguardian.com/books/2018/nov/02/aladdin-story-forged-in-aleppo-and-versailles — bối cảnh “Trung Quốc” mang tính văn chương và đời sống Ả Rập, không đủ suy ra tác giả hay hành trình có thật.


---

## 2. Kịch bản Chi tiết từng Beat (`B01`–`B09` · `v2.1`)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Phát hiện nghịch lý & Bối cảnh Galland (`B01`–`B02`)

#### Beat `B01` (`T01–T03` · `40` tiếng) — Phát hiện: Aladdin không có trong bản thảo gốc
- **Tín hiệu hình ảnh (Visual Cue):** `VA-28` (`IL-1` — bản thảo Ả Rập dưới đèn dầu, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08`). Thẻ chữ mở đầu: `"ALADDIN / KHÔNG CÓ TRONG / BẢN THẢO CỔ"`.
- **Tín hiệu âm thanh (Audio Cue):** Vào lời ở 0,15 s; T01 đọc rõ và nhanh vừa, chừa 0,25 s; T02 deadpan, không SFX meme; nếu có chuyển trang, chỉ tiếng giấy rất nhẹ sau lời. T03 giữ giọng rõ phạm vi chứng cứ.
- **Lời dẫn (Narration):**
  > Aladdin không có trong bản thảo cổ. `[F-1]`
  > Trong bản thảo Nghìn lẻ một đêm mà Galland dùng, lật tìm Aladdin mỏi tay cũng không thấy. `[F-1, I-01]`
  > Đến nay, chưa tìm được bản chép tay Aladdin nào trước bản in tiếng Pháp. `[F-1]`

#### Beat `B02` (`T04–T06` · `49` tiếng) — Antoine Galland hết truyện để dịch
- **Tín hiệu hình ảnh (Visual Cue):** `VA-29` (`IL-2` — học giả Pháp viết bên ánh nến, Minh họa do AI vẽ, `1.08 → 1.0`). Thẻ chữ: `"ANTOINE GALLAND / HỌC GIẢ PHÁP"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc nền theo D-224; T05 ngắt 0,20 s trước Khê rồi; T06 nói như tổng kết deadline, nhấn vế không qua tay người dịch. Một tiếng lật trang thật khẽ lúc đổi hình, không tiếng thông báo điện thoại.
- **Lời dẫn (Narration):**
  > Người đưa Aladdin vào bộ truyện là học giả Pháp Antoine Galland. `[F-2]`
  > Ông dịch hết truyện trong bản thảo, độc giả vẫn muốn đọc tiếp. Khê rồi. `[F-2, F-3, I-02]`
  > Nhà xuất bản tự chèn truyện Thổ Nhĩ Kỳ vào tập tám. Một pha xử lý deadline không qua tay người dịch. `[F-3, I-02]`

---

### Phân đoạn 2: Cuộc gặp ở Paris & Sách in không tên người kể (`B03`–`B04`)

#### Beat `B03` (`T07–T09` · `42` tiếng) — Galland gặp Hanna Diyab tại Paris (tháng 3/1709)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-30` (`IL-3` — thanh niên Levant ở cửa nhà phố Paris, Minh họa do AI vẽ). Thẻ chữ: `"PARIS / THÁNG 3, 1709"`.
- **Tín hiệu âm thanh (Audio Cue):** T07–09 không đệm hài; chừa 0,30 s trước tên Hanna Diyab. Nếu có cut đường phố, nền không gian thưa, tránh tiếng đám đông che tên.
- **Lời dẫn (Narration):**
  > Tháng Ba năm một nghìn bảy trăm lẻ chín, ông gặp một chàng trai từ Aleppo tại Paris. `[F-3, F-4]`
  > Tên anh là Hanna Diyab. Mới khoảng hai mươi tuổi. `[F-4]`
  > Anh theo nhà du hành Paul Lucas, vừa đồng hành vừa làm thông dịch. `[F-4]`

#### Beat `B04` (`T10–T12` · `43` tiếng) — Diyab kể truyện, sách in không ghi công
- **Tín hiệu hình ảnh (Visual Cue):** `VA-31` (`IL-4` — buổi kể chuyện, người nghe ghi chép, Minh họa do AI vẽ). Thẻ chữ: `"ALADDIN, ALI BABA / KHÔNG GHI CÔNG NGƯỜI KỂ"`.
- **Tín hiệu âm thanh (Audio Cue):** T10–11 rõ thông tin; T12 chừa 0,25 s trước câu Content có, credit thì không, đọc [dryly] bằng voice trần. Không tiếng lỗi, chuông hay laughter; giữ nhịp sang câu hỏi T13.
- **Lời dẫn (Narration):**
  > Diyab kể cho Galland nhiều truyện, trong đó có cả Aladdin và Ali Baba. `[F-5]`
  > Từ năm một nghìn bảy trăm mười hai, những truyện ấy lần lượt được in. `[F-6]`
  > Người kể lại không được ghi công trong sách. Content có, credit thì không. `[F-6, I-03]`

---

### Phân đoạn 3: Khoảng trống nguồn gốc & Bối cảnh pha trộn (`B05`)

#### Beat `B05` (`T13–T17` · `76` tiếng) — Dấu vết kể miệng và chữ viết & chi tiết Trung Quốc (`F-12`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-05` (bản thảo Ả Rập, Damascus 1315, Cleveland Museum 1945.383 · `CC0`, dùng cho `T13–T15`), T16 chèn đối chiếu chữ TRUNG QUỐC / SULTAN / PHONG TỤC HỒI GIÁO trên khung tư liệu minh họa (không xây thành bản đồ lịch sử); T17 chuyển `VA-32` (`IL-5` — đoàn lạc đà trên đường ra cảng, minh họa giả định hành trình, không khẳng định nguồn truyện). Thẻ chữ trên `VA-05`: `"BẢN THẢO Ả RẬP, DAMASCUS, 1315 / KHÔNG PHẢI TRUYỆN ALADDIN"`.
- **Tín hiệu âm thanh (Audio Cue):** T13 chừa 0,55–0,65 s lấy câu hỏi; T14–15 rành mạch, T16 [dryly] ở địa chỉ và Sultan như nhận xét văn học, không giễu văn hóa. T17 hạ tông ở có thể. Không nhạc kịch tính.
- **Lời dẫn (Narration):**
  > Nhưng Diyab lấy Aladdin từ đâu? `[F-7]`
  > Đây mới là phần khó: chính giới nghiên cứu cũng chưa biết. `[F-7]`
  > Nhật ký Galland nhắc cả lời kể miệng lẫn bản viết tay. Bản ấy chưa được tìm thấy. `[F-5, F-7]`
  > Truyện ghi địa chỉ Trung Quốc. Mở trang ra lại gặp Sultan và cả một xã hội theo phong tục Hồi giáo. `[F-12, I-04]`
  > Diyab có thể gom truyện trên đường sang Paris, hoặc truyền lại một bản thảo nay đã mất. `[F-7]`

---

### Phân đoạn 4: Du ký Vatican, Giả thuyết Horta & Hậu vận (`B06`–`B07`)

#### Beat `B06` (`T18–T22` · `90` tiếng) — Du ký Vatican 1993 (`F-11`) & Giả thuyết Paulo Lemos Horta (`H-1`)
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh/khung tư liệu mới cho `T18` (thư viện Vatican / trang chữ tái hiện `1993` có chú thích nếu AI vẽ), `VA-33` (`IL-6` — cửa hiệu vải ở chợ có mái) cho `T20`; chia hai nhãn ALADDIN — TRONG TRUYỆN / DIYAB — NGOÀI ĐỜI trên cùng hình minh họa, không dùng làm chân dung thật, rồi `VA-34` (`IL-7` — Phòng Gương Versailles khổ dọc `9:16` sắc nét khi dựng `v2.1`) cho `T21–T22`. Thẻ chữ trên `T22`: `"GIẢ THUYẾT, CHƯA ĐƯỢC CHỨNG MINH"`.
- **Tín hiệu âm thanh (Audio Cue):** T18 sáng giọng, tránh effect bùng nổ; T19–21 tăng tò mò nhẹ ở phép đối chiếu tiệm vải và Versailles, chỉ Foley giấy nếu khung có tư liệu. Trước T22 chừa 0,35 s, [sober] nói rõ giới hạn giả thuyết.
- **Lời dẫn (Narration):**
  > Năm một nghìn chín trăm chín mươi ba, Jérôme Lentin nhận diện du ký Diyab tại thư viện Vatican. `[F-11]`
  > Học giả Paulo Lemos Horta đặt giả thuyết: Aladdin có mượn một phần đời người kể? `[F-8, H-1]`
  > Trong truyện, Aladdin được hứa cho một tiệm vải. Ngoài đời, Diyab từng mất chỗ học việc ở một nhà buôn vải. `[F-8, F-9, H-1]`
  > Rồi anh cùng Lucas vào cung điện Versailles, khiến ta liên tưởng tới cung điện trong truyện. `[F-8, H-1, I-05]`
  > Nhưng giống nhau chưa có nghĩa là cùng một người. Đó vẫn chỉ là giả thuyết. `[F-8, H-1]`

#### Beat `B07` (`T23–T25` · `51` tiếng) — Lời hứa của Lucas không thành & Diyab về Aleppo
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` (`IL-8` — sân nhà lớn ở Aleppo khổ dọc `9:16` khi dựng `v2.1`, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08`).
- **Tín hiệu âm thanh (Audio Cue):** T23 chốt kèo không thành, T24 ấm và chậm vừa ở câu Không có thần đèn nào xuất hiện; T25 chân thành. Không dùng fail SFX, nhạc chiến thắng hay tiếng cười.
- **Lời dẫn (Narration):**
  > Lucas hứa xin cho anh một chân ở thư viện hoàng gia. Kèo ấy không thành. `[F-10, I-06]`
  > Không có thần đèn nào xuất hiện. Diyab trở về Aleppo và làm lại từ đầu. `[F-10, I-07]`
  > Điều tra dân số sau này ghi nhận ông có một trong những ngôi nhà khá lớn ở Aleppo. `[F-10]`

---

### Phân đoạn 5: Ý mang theo & Câu hỏi mở (`B08`–`B09`)

#### Beat `B08` (`T26–T27` · `27` tiếng) — Ý mang theo (`AX-6`, `PB-10`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-02` (trang tựa ấn bản Galland của David Coster, La Haye 1714, Public domain).
- **Tín hiệu âm thanh (Audio Cue):** T26 lắng, đọc như suy nghĩ vừa chợt thấy; T27 để tên Hanna Diyab rơi rõ, không kéo bi lụy. Khoảng lặng 0,35–0,45 s sang câu hỏi.
- **Lời dẫn (Narration):**
  > Ta nhớ mãi người cầm đèn, nhưng ít khi nhớ người đưa câu chuyện ra ánh sáng. `[I-07]`
  > Với Aladdin, người ấy có một cái tên: Hanna Diyab. `[F-5, F-6, I-07]`

#### Beat `B09` (`T28` · `14` tiếng) — Câu hỏi kết cho người xem (`PB-9`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04` (ảnh chụp Aleppo năm 1844, Met Open Access `726483`) cho câu hỏi `T28`, sau đó chuyển màn cuối ghi công & nguồn theo `Production-Standard §8` (`~2,5–3 s`).
- **Tín hiệu âm thanh (Audio Cue):** T28 gợi mở tự nhiên; sau lời giữ 2,5 s màn nguồn/ghi công không có nhạc. Tổng khoảng đệm là budget ~13 s, khóa lại theo audio.
- **Lời dẫn (Narration):**
  > Nếu đề tên trên bìa Aladdin, bạn sẽ ghi Galland, Diyab, hay cả hai? `[I-08]`

---

**Bàn giao phần kết và nguồn (`Production-Standard §8`):**
- Phần bình luận ghim & mô tả công khai gốc đang nằm tại [Publish-Pack.md](../../Publish-Pack.md) (`SRC-562`, `SRC-570`, bảo tàng Cleveland `1945.383`, Met `726483`, Coster `1714`).
- Khi dựng bản `v2.1`, bắt buộc thêm màn cuối ghi công & nguồn theo [`Production-Standard §8`](../../../../Workflow/Production-Standard.md#8-ghi-công-và-nguồn-ở-màn-cuối-mọi-video-amn-16) và nâng cấp 2 khung `IL-7`, `IL-8` (cùng 1 khung mới cho `F-11` du ký Vatican) theo tờ ghép/khổ dọc chuẩn.

---

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (AA-01..AA-24)

| Mã | Vị trí | Phát hiện & trạng thái v2.1 | Mức | Điều kiện đóng |
| :--- | :--- | :--- | :---: | :--- |
| AA-01 / AA-03 | B01/B05/B06 | Giới hạn “không có trong bản thảo cổ” (T01–03), không khẳng định cả bộ; T16 pha trộn văn hóa không phải bằng chứng về tác giả; T19–22 tách giả thuyết khỏi dữ kiện. | Medium | Đồng bộ title/thumbnail/caption, Source Dossier. |
| AA-11 | B03/B04/B05/B07 | Bỏ ngày gặp lần đầu chưa thống nhất (17/3 và 25/3); không nói Diyab bị cố ý xóa tên, không nói Lucas quên; nhật ký có cả nghe và bản viết. | Medium | Lưu nguồn bổ sung §1b, rà S1/SRC-562/SRC-570 và văn bản gốc. |
| AA-23 / PB-11 | Toàn bài | 432 tiếng, ngoại suy 146.6s ở 194 tiếng/phút gồm ~13s nghỉ/credit; không phải đo thật. Local tốc độ cũ có thể hụt 120s. | High | Owner chốt VP-036_vi hay v2.1, giọng & nghe scratch/retime; giữ giới hạn 120–150s. |
| AA-24 | B09 | Màn cuối ghi công + nguồn 2,5 s; nếu khó đọc, rà ngay ở mockup điện thoại, không cố nhồi chữ. | Medium | Kiểm khung và nguồn trước publish. |

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật (Cold Read, Expressive Read & 8 Chiều · D-218)

- **Cold Read:** nghịch lý → áp lực xuất bản → tên người kể → câu đố xuất xứ → manh mối tiệm vải/Versailles → hậu vận tự lập → ẩn dụ ánh sáng và câu hỏi ghi công. T19–22 phải liền ý; T24 là callback tạo đồng cảm, không phải giai thoại.
- **Expressive Read:** T05–06, T12, T16, T23 là các điểm hóm hỉnh, T24/T26–27 ấm chân thành. Không gắn giọng như meme quảng cáo; nghe cả cụm, tránh TTS nhấn tiếng Anh quá lố.

| Chiều | Ghi nhận v2.1 | Trạng thái |
| :--- | :--- | :---: |
| Narrative Connectivity | Câu hỏi nối quyết định xuất bản, xuất xứ và người kể, ending trả đúng hook. | Text reviewed |
| Natural Spoken Language | Câu ngắn/đọc dễ; tiếng lóng ít và có nghĩa trong ngữ cảnh. Max 22 tiếng/ID (local). | Text reviewed |
| Narrator Personality | Bình luận quan sát rõ ở T05–06, T12, T16, T23; góc nhìn riêng T26. | Text reviewed |
| Emotional Range | Tò mò → khô hài → bất ngờ → nghiêm → ấm. | Text reviewed |
| Entertainment Value | Câu đố “ai kể”, trớ trêu xuất bản và đời thật đối chiếu truyện. | Text reviewed |
| Humor & Wit | Humor công việc, ghi công và liên tưởng địa lý; không giễu chứng cứ hay nỗi khó khăn. | Text reviewed |
| Setup, Payoff & Callback | T01–02 Aladdin; T12 thiếu credit; T18 tìm du ký; T24/T26–27 thần đèn và ánh sáng; T28 ghi công. | Text reviewed |
| Performability | Nghe tên Pháp/Ả Rập, deadline/content/credit/Sultan; local không tag. | Chưa có take v2.1 |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái 🟡 Draft v2.1: đã chạy `check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py` trên repo; chưa có audio v2.1 và chưa lập `02_SOURCE_DOSSIER.md` chính thức.*

- [x] `[QG5-CRIT-1]` Pass Log 3 lượt, giữ lịch sử VP-036_vi.
- [ ] `[QG5-CRIT-2]` Thời lượng chỉ ngoại suy 146.6s ở 194 tiếng/phút; Owner chốt giọng và đo lại.
- [ ] `[QG5-CRIT-3]` F/H và I tạm trong §2; lưu nguồn và đối chiếu Source Dossier.
- [x] `[QG5-CRIT-4]` Không bịa thoại/nội tâm, gọi H-1 là giả thuyết.
- [ ] `[QG5-CRIT-5]` Nghe glossary và từ mượn trên take thật.
- [x] `[QG5-CRIT-6]` T01–03 mở nghịch lý có giới hạn chứng cứ.
- [x] `[QG5-CRIT-7]` Đã chạy `check_voice_sync.py` (`28/28` ID khớp `§4` Single-Stream, `0` lỗi) và `strip_voice_tags.py --markdown --check` (`0` tag cấm).
- [x] `[QG5-CRIT-8]` Câu hỏi cuối về ghi công, không like/subscribe; bàn giao màn nguồn.
- [ ] `[QG5-CRIT-9]` Đã chạy `check_narration.py --lang vi` trên `v2.1` (`NR-5 PASS`, max `19` tiếng, `3` `REVIEW`); còn chờ nghe audio v2.1.
- [ ] `[QG5-CRIT-10]` AA-11/23/24 còn mở; kiểm caption lịch sử.
- [ ] `[QG5-CRIT-11]` Đã review 8 chiều trên text, cần nghe thực tế.
