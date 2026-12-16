# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Aladdin không có trong bản gốc, và người kể bị lãng quên (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · Giọng trưởng thành, trầm, chậm vừa, như người kể chuyện lịch sử; không giọng thiếu nhi; kể lại có ghi nguồn, nêu rõ chỗ còn tranh luận ([S1](../../S1_aladdin-hanna-diyab.md), [Pilot-Brief](../../Pilot-Brief.md)).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` (chuyển nguyên văn từ [S1_aladdin-hanna-diyab.md](../../S1_aladdin-hanna-diyab.md) `v0.1` và [Voice-Lines.md](../../Voice-Lines.md) sang chuẩn Tầng 5 để owner rà soát theo quy trình 8 tầng) · `UPSTREAM_VERSIONS: chưa có 01..04 chính thức; căn cứ Pilot-Brief v0.1, Aladdin-Source-Rights, D-222..D-226` · `LAST_VALIDATED: 2026-12-16`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi 8 tầng:** Nội dung lời đọc bên dưới được giữ nguyên 1:1 từ 22 câu (`L1..L22` → `T01..T22`) của [S1_aladdin-hanna-diyab.md](../../S1_aladdin-hanna-diyab.md) và [Voice-Lines.md](../../Voice-Lines.md). Tạm thời các tệp Tầng 0 (`rules/`), Tầng 1 (`01_EDITORIAL_DIRECTION.md`), Tầng 2 (`02_SOURCE_DOSSIER.md`), Tầng 3 (`03_DIRECTOR_BLUEPRINT.md` — `HG-1`) và Tầng 4 (`04_STORY_ARCHITECTURE.md` — `QG-4`) của AMN-16 chưa được lập riêng; bảng dữ kiện gốc hiện nằm trong `S1 §1` (`F-1..F-10`, trong đó `F-8` là giả thuyết của Paulo Lemos Horta được gắn thêm nhãn `[H-1]` để khớp quy tắc phân cấp chứng cứ). Mã giả định trong `S1` (`A44, A45, A47, A49`) tương ứng `A45, A46, A48, A50` theo [Niche.md](../../../../Niche.md).

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai mạch phát hiện → chuỗi sự kiện có ngày → chỗ chưa biết → giả thuyết → ý mang theo & câu hỏi cuối từ `S1 §1–§2` (`F-1..F-10`). | 320 tiếng | — | 2026-12-15 | Đã lập ở [S1](../../S1_aladdin-hanna-diyab.md) `v0.1` (`PB-1..PB-10` Met; dựa trên `SRC-562`, `SRC-570`). |
| **Pass B: Narrative Craft & Niche Voice** | Giữ giọng kể người lớn, trầm, không dáng thiếu nhi; nêu rõ hai nguồn khác nhau về vai trò Diyab (`SC-5`) và gọi giả thuyết Horta là giả thuyết (`SC-6`). | 320 tiếng | — | 2026-12-15 | Chốt lời đọc 22 câu (`L1..L22`, 1.493 ký tự) tại [Voice-Lines.md](../../Voice-Lines.md); owner duyệt lời 2026-12-15. |
| **Pass C: Editorial Refinement & Listening Experience** | Chép sang chuẩn `05_SCRIPT.md` để owner rà soát lại từ bước script theo quy trình 8 tầng; đối chiếu số đo WAV thật từ bản dựng `VP-036_vi`. | 320 tiếng | 260,7 tiếng/phút (thoại thô) / 217,9 tiếng/phút (gồm nghỉ `VP-036_vi`) | 2026-12-16 | Chưa chỉnh câu chữ mới trong lượt chuyển đổi này; thời lượng đo thật 22 file WAV `giongHaiNgoai` là `73,65 s` thô (`88,10 s` sau khi ghép khoảng nghỉ trong `VP-036_vi` — ngắn hơn mục tiêu `120–150 s` ở `PB-11`). |

- **Tổng đơn vị lời bản cuối:** `320` tiếng (`22` câu `T01..T22` tương ứng `L1..L22`; `1.493` ký tự theo `Voice-Lines.md`).
- **Thời lượng tính & đo thật:**
  - *Ước tính ban đầu (`S1` ở tốc độ `2,4` tiếng/giây + nghỉ):* `125–145 s`.
  - *Đo thật 22 tệp `.wav` (`giongHaiNgoai`, [D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)):* `73,65 s` thoại thô; tổng cộng khoảng nghỉ trong [`VP-036_vi/timeline.json`](../../produce/VP-036_vi/timeline.json) (`14,45 s`) = **`88,10 s`**.
  - *Lưu ý `PB-11`:* `88,10 s` nằm dưới ngưỡng `120–150 s` của [Pilot-Brief](../../Pilot-Brief.md); nếu giữ giọng nhanh hoặc cần tăng độ sâu/nhịp thở ở lần làm lại từ script, cân nhắc mở rộng thêm chi tiết có nguồn (`F-11`, `F-12` trong `S1` hoặc nguồn sơ cấp mới) hoặc đổi tốc độ đọc.
- **Tốc độ tham chiếu:** Tiếng Việt, `giongHaiNgoai` (nhân bản local trên máy owner), đo thật `260,7` tiếng/phút (chỉ lời nói, `73,65 s`) / `217,9` tiếng/phút (tính cả nghỉ `88,10 s`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):**
  - Đã chạy `check_narration.py --lang vi`: `Sentence lengths: 8 0 20 0 12 0 22 0 26 0 5 0 17 0 18 0 12 0 6 0 6 0 5 0 9 0 12 0 29 0 14 0 20 0 17 0 6 0 19 0 22 15` (`0` ở giữa là phần thẻ `[F-n]` sau dấu chấm).
  - `3` mục `REVIEW` cần xem khi biên tập: `NR-2` (các câu ngắn liên tiếp ở `SC-3/SC-4/SC-5/SC-7`), `NR-3` (`60%` câu ngắn trong bối cảnh đã có thẻ `[F-n]` tách câu), `NR-5` (`2` câu vượt ngưỡng `25` tiếng của Short `9:16`: `26` tiếng ở `L5`/`SC-3` và `29` tiếng ở `L15`/`SC-5`). `NR-1`, `NR-4`, `NR-6`, `NR-8`, `NR-9`, `NR-10`, `NR-11` đều `PASS`.
- **Phương án mở đầu đã chọn:** Vào thẳng phát hiện nghịch lý ở `0–3 s` (`"Aladdin không có trong Nghìn lẻ một đêm"` — `AX-1`, `PB-11`), dùng hình tái hiện bản thảo Ả Rập dưới đèn dầu (`VA-28` / `IL-1`) với thẻ chữ `"ALADDIN KHÔNG CÓ TRONG BẢN GỐC"`. Chưa đối chiếu phương án mở đầu thay thế (một phương án duy nhất trong `S1`).

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Phát hiện nghịch lý & Bối cảnh Galland (`SC-1`–`SC-2`, `0:00–0:20` trong `VP-036_vi`)

#### Beat `B01` / `SC-1` (`S1: 0:00–0:12` · `VP-036_vi: 6,32 s` thoại thô + `0,80 s` nghỉ = `7,12 s`) — Phát hiện: Aladdin không có trong bản thảo gốc
- **Tín hiệu hình ảnh (Visual Cue):** `VA-28` (`IL-1` — bản thảo Ả Rập dưới đèn dầu, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08` trong `VP-036_vi`). Thẻ chữ mở đầu: `"ALADDIN / KHÔNG CÓ / TRONG BẢN GỐC"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc (`D-224`); bắt đầu sau `0,20 s`, nghỉ `0,60 s` giữa `T01` và `T02`.
- **Lời dẫn (Narration):**
  > Aladdin không có trong *Nghìn lẻ một đêm*. `[F-1]`
  > Chưa ai tìm thấy một bản thảo nào của truyện này có trước bản in của người dịch người Pháp. `[F-1]`

#### Beat `B02` / `SC-2` (`S1: 0:12–0:26` · `VP-036_vi: 7,40 s` thoại thô + `1,20 s` nghỉ = `8,60 s`) — Antoine Galland hết truyện để dịch
- **Tín hiệu hình ảnh (Visual Cue):** `VA-29` (`IL-2` — học giả Pháp viết bên ánh nến, Minh họa do AI vẽ, `1.08 → 1.0`). Thẻ chữ: `"ANTOINE GALLAND / HỌC GIẢ PHÁP"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T03`, nghỉ `0,35 s` trước `T04`.
- **Lời dẫn (Narration):**
  > Người đưa nó vào sách là Antoine Galland, học giả người Pháp. `[F-2]`
  > Ông dịch bộ truyện từ một bản thảo Ả Rập còn dở dang, và đến một lúc, ông hết truyện để dịch. `[F-2, F-3]`

---

### Phân đoạn 2: Cuộc gặp ở Paris & Sách in không tên người kể (`SC-3`–`SC-4`, `0:20–0:44` trong `VP-036_vi`)

#### Beat `B03` / `SC-3` (`S1: 0:26–0:46` · `VP-036_vi: 11,22 s` thoại thô + `1,80 s` nghỉ = `13,02 s`) — Galland gặp Hanna Diyab tại Paris (25/3/1709)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-30` (`IL-3` — thanh niên Levant ở cửa nhà phố Paris, Minh họa do AI vẽ, `1.0 → 1.08`). Thẻ chữ: `"PARIS / 25/3/1709"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T05`, `0,60 s` trước `T06`, `0,35 s` trước `T07`.
- **Lời dẫn (Narration):**
  > Ngày hai mươi lăm tháng Ba năm một nghìn bảy trăm lẻ chín, ở Paris, ông gặp một thanh niên khoảng hai mươi tuổi từ Aleppo. `[F-4]`
  > Tên anh là Hanna Diyab. `[F-4]`
  > Anh đi cùng nhà du hành người Pháp Paul Lucas, làm bạn đồng hành và thông dịch. `[F-4]`

#### Beat `B04` / `SC-4` (`S1: 0:46–1:01` · `VP-036_vi: 9,14 s` thoại thô + `1,80 s` nghỉ = `10,94 s`) — Diyab kể truyện, Galland in không ghi tên
- **Tín hiệu hình ảnh (Visual Cue):** `VA-31` (`IL-4` — buổi kể chuyện, người nghe ghi chép, Minh họa do AI vẽ, `1.0 → 1.08`). Thẻ chữ: `"ALADDIN, ALI BABA / KHÔNG GHI TÊN NGƯỜI KỂ"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T08`, `0,60 s` trước `T09`, `0,35 s` trước `T10`.
- **Lời dẫn (Narration):**
  > Qua những buổi gặp riêng, Diyab kể cho Galland nhiều truyện, trong đó có Aladdin và Ali Baba. `[F-5]`
  > Galland in chúng vào đầu những năm một nghìn bảy trăm mười. `[F-6]`
  > Tên Diyab không có trong sách. `[F-6]`

---

### Phân đoạn 3: Khoảng trống nguồn gốc & Giả thuyết về Diyab (`SC-5`–`SC-7`, `0:44–1:18` trong `VP-036_vi`)

#### Beat `B05` / `SC-5` (`S1: 1:01–1:30` · `VP-036_vi: 13,88 s` thoại thô + `2,90 s` nghỉ = `16,78 s`) — Hai cách kể trong nguồn & Câu hỏi Diyab lấy truyện từ đâu
- **Tín hiệu hình ảnh (Visual Cue):** `VA-05` (bản thảo Ả Rập, Damascus 1315, Cleveland Museum 1945.383 · `CC0`, dùng cho `T11..T14`) rồi chuyển `VA-32` (`IL-5` — đoàn lạc đà trên đường ra cảng, Minh họa do AI vẽ, dùng cho `T15`). Thẻ chữ trên `VA-05`: `"BẢN THẢO Ả RẬP, DAMASCUS, 1315 / KHÔNG PHẢI TRUYỆN ALADDIN"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T11`, `1,00 s` sau câu hỏi `T11` trước `T12`, rồi `0,35 s` trước `T13`, `T14`, `T15`.
- **Lời dẫn (Narration):**
  > Diyab lấy câu chuyện từ đâu? `[F-7]`
  > Các học giả chưa biết. `[F-7]`
  > Theo nhật ký của Galland, ông nghe Diyab kể. `[F-5]`
  > Một nguồn khác ghi rằng Diyab đưa cho ông một bản thảo. `[F-5]`
  > Có thể Diyab ghép truyện từ những người kể ở Aleppo và dọc đường đi Paris, và cũng có thể ông tìm được một bản thảo nay đã mất. `[F-7]`

#### Beat `B06` / `SC-6` (`S1: 1:30–1:55` · `VP-036_vi: 12,38 s` thoại thô + `2,45 s` nghỉ = `14,83 s`) — Giả thuyết Paulo Lemos Horta: Aladdin mang trải nghiệm của Diyab
- **Tín hiệu hình ảnh (Visual Cue):** `VA-33` (`IL-6` — cửa hiệu vải ở chợ có mái, Minh họa do AI vẽ) cho `T16`, rồi `VA-34` (`IL-7` — Phòng Gương Versailles, Minh họa do AI vẽ, lưu ý hiện hơi mềm do phóng từ ô `512×384`) cho `T17–T18`. Thẻ chữ trên `T18`: `"GIẢ THUYẾT, CHƯA ĐƯỢC CHỨNG MINH"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T16`, `0,60 s` trước `T17`, `1,00 s` trước `T18`.
- **Lời dẫn (Narration):**
  > Một giả thuyết gần đây cho rằng Aladdin mang trải nghiệm của chính Diyab. `[F-8, H-1]`
  > Một chàng trai nghèo ở Aleppo, bị đuổi khỏi nghề buôn vải, rồi đứng trước sự xa hoa của Versailles. `[F-8, F-9, H-1]`
  > Đó là giả thuyết của học giả Paulo Lemos Horta, chưa phải điều đã được chứng minh. `[F-8, H-1]`

#### Beat `B07` / `SC-7` (`S1: 1:55–2:05` · `VP-036_vi: 5,76 s` thoại thô + `1,20 s` nghỉ = `6,96 s`) — Hậu vận: Diyab trở về Aleppo
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` (`IL-8` — sân nhà lớn ở Aleppo, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08`; lưu ý hiện hơi mềm do phóng từ ô `512×384`).
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T19`, `0,35 s` trước `T20`.
- **Lời dẫn (Narration):**
  > Diyab sau đó trở về Aleppo. `[F-10]`
  > Một cuộc điều tra dân số cho thấy ông có một trong những ngôi nhà lớn của thành phố. `[F-10]`

---

### Phân đoạn 4: Ý mang theo & Câu hỏi mở (`SC-8`–`SC-9`, `1:18–1:28` trong `VP-036_vi`)

#### Beat `B08` / `SC-8` (`S1: 2:05–2:14` · `VP-036_vi: 4,42 s` thoại thô + `0,85 s` nghỉ = `5,27 s`) — Ý mang theo (`AX-6`, `PB-10`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-02` (trang tựa ấn bản Galland của David Coster, La Haye 1714, Public domain).
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T21`.
- **Lời dẫn (Narration):**
  > Lần sau nghe một câu chuyện quen, thử hỏi ai là người kể đầu tiên, và vì sao tên họ không còn.

#### Beat `B09` / `SC-9` (`S1: 2:14–2:20` · `VP-036_vi: 3,14 s` thoại thô + `0,85 s` nghỉ + đuôi = `4,78 s`) — Câu hỏi kết cho người xem (`PB-9`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04` (ảnh chụp Aleppo nhìn từ cổng Antioch năm 1844, Met Open Access `726483`). Thẻ chữ: `"AI KỂ ĐẦU TIÊN?"`. *(Lưu ý: `Production-Standard v1.1 §8` yêu cầu màn cuối ghi công và nguồn cho video mới hoặc khi dựng lại.)*
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc; nghỉ `0,85 s` trước `T22`.
- **Lời dẫn (Narration):**
  > Có câu chuyện nào bạn thuộc nằm lòng, mà không biết ai kể đầu tiên?

---

**Bàn giao phần kết và nguồn:**
- Phần bình luận ghim & mô tả công khai đã lập tại [Publish-Pack.md](../../Publish-Pack.md) (`Sources: Wikipedia "Aladdin" (SRC-562) và Time "Aladdin's True History" (SRC-570)`, cộng danh sách bảo tàng Cleveland `1945.383`, Met `726483`, Coster `1714`).
- Nếu dựng lại sau khi review script, cần bổ sung màn cuối ghi công & nguồn theo [Production-Standard §8](../../../../Workflow/Production-Standard.md#8-ghi-công-và-nguồn-ở-màn-cuối-mọi-video-amn-16).

---

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`)

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu và chỉ rõ Beat/Câu cho mọi giả định hoặc sai lệch thời lượng/chứng cứ phát hiện được. -->

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-03` | `B06 / T17` | Nhắc `"sự xa hoa của Versailles"` mà không giải thích Versailles là cung điện hoàng gia Pháp thời Louis XIV (một số khán giả Việt nghe nhanh có thể không hình dung ngay vì sao chàng trai từ Aleppo lại choáng ngợp ở đó). | `Low` | Đang minh họa bằng ảnh Phòng Gương (`VA-34` / `IL-7`); khi sửa script, có thể thêm 3–4 tiếng định vị (`"cung điện Versailles"`) nếu cần. |
| `AA-01` / `AA-04` | `B03 / T07` | Nhắc `"nhà du hành người Pháp Paul Lucas"` — chỉ giới thiệu vai trò nghề nghiệp ngắn, chưa nói ông là người thu thập cổ vật/bản thảo phương Đông. | `Low` | Đủ hiểu trong mạch truyện ngắn; giữ hoặc chỉnh nhẹ nếu mở rộng thời lượng lên `120–150 s`. |
| `AA-11` | `B05 / T13–T14` | Nêu hai cách kể (`"Theo nhật ký..."` vs `"Một nguồn khác..."`) nhưng chưa đọc nguyên văn nhật ký Galland hay bài học thuật sơ cấp của Marzolph (`S1 §9`: phụ thuộc nguồn thứ cấp `SRC-562`, `SRC-570`). | `Medium` | Ghi nhận giới hạn nguồn ở `S1 §9` và `Publish-Pack`; cần lập `02_SOURCE_DOSSIER.md` chính thức nếu làm lại theo quy trình 8 tầng. |
| `AA-23` | Toàn bài (`B01..B09`) | Thời lượng đo thật `VP-036_vi` là **`88,10 s`**, thấp hơn mục tiêu **`120–150 s`** trong `Pilot-Brief PB-11` do giọng `giongHaiNgoai` đọc nhanh (`~260,7` tiếng/phút thô) so với giả định `144` tiếng/phút (`2,4` tiếng/giây). | `High` | **Cần owner quyết định khi review:** (1) giữ bản ngắn `88,1 s` và ghi nhận ở bước đo, hoặc (2) viết dày thêm (`+120..160` tiếng từ `F-11`, `F-12` trong `S1`) / giảm tốc độ đọc để đạt `120–150 s`. |
| `AA-24` | `B05`, `B08`, `B09` | Màn cuối ghi công và nguồn theo `Production-Standard v1.1 §8` (ban hành 2026-12-16 sau khi dựng `VP-036_vi`) chưa có trong bản dựng hiện tại. | `Medium` | Bổ sung vào Tầng 6/8 nếu dựng lại sau đợt review này. |

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc liên tục `T01..T22`):** Mạch ý đi gọn từ nghịch lý (`T01–T02`) → nguyên nhân Galland tìm truyện mới (`T03–T04`) → nhân vật Diyab (`T05–T10`) → dấu hỏi nguồn gốc (`T11–T15`) → giả thuyết đời tư & hậu vận (`T16–T20`) → đúc kết & câu hỏi mở (`T21–T22`). Câu ngắn–dài đan xen, không vấp chữ viết, nhưng một số chỗ câu còn thiên về tóm tắt dữ kiện (`T07`, `T13–T14`, `T20`) và hơi ngắn so với mục tiêu `120–150 s`.
- **Expressive Read (khả năng diễn xuất của câu chữ trước tag):** `T01`, `T11–T12`, `T18`, `T22` tạo được điểm nhấn tự nhiên. Các câu `T13–T14` (`"Theo nhật ký..."`, `"Một nguồn khác..."`) hơi đều về nhịp; `T16–T17` có cơ hội đối chiếu hình ảnh rõ hơn nếu diễn tả thêm sự tương phản giữa cửa hiệu vải Aleppo và cung điện Pháp (vẫn giữ trong phạm vi `F-8`, `F-9`).

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể | Trạng thái |
| :--- | :--- | :--- | :---: |
| 1. Narrative Connectivity | Chuỗi nối rõ từ `T01` đến `T22`; `T11` mở câu hỏi trực tiếp chuyển sang phần tranh luận. | Chuyển `T04 → T05` (`hết truyện` → `gặp thanh niên`) có thể thêm 1 vế nối nhân-quả nếu muốn mượt hơn. | [ ] |
| 2. Natural Spoken Language | Văn nói rõ ràng, ít từ Hán-Việt nặng (`T01`, `T06`, `T11–T12`, `T22`). | `"bạn đồng hành và thông dịch"` (`T07`), `"một cuộc điều tra dân số"` (`T20`) hơi mang văn báo chí — có thể mềm hóa khi sửa Pass C. | [ ] |
| 3. Narrator Personality | Giữ đúng giọng người lớn điềm tĩnh, trung thực với bằng chứng (`T18`). | Thiếu chút sắc thái *duyên / tò mò* như chuẩn `Production-Standard §2` mới đề ra sau Ali Baba. | [ ] |
| 4. Emotional Range | Có chuyển từ ngạc nhiên (`T01`) → tò mò (`T11`) → đồng cảm/suy ngẫm (`T17`, `T21–T22`). | Còn phẳng nhẹ ở `B04` (`T08–T10`). | [ ] |
| 5. Entertainment Value | Câu mở `T01` bắt thẳng điểm lạ; giả thuyết `T16–T17` tạo hình dung tốt. | Nếu kéo dài lên `120–150 s`, có thể đưa `F-11` (hồi ký Vatican 1993) hoặc `F-12` (bối cảnh Trung Quốc nhưng xã hội Hồi giáo) vào để tăng độ bất ngờ. | [ ] |
| 6. Humor & Wit Opportunities | Ngách lịch sử văn học, không cần pha trò lố; có thể giữ nét châm biếm nhẹ có nguồn (`T10`: tên Diyab biến mất khỏi sách). | Đang trung tính — tùy owner giữ nghiêm túc hoàn toàn hay thêm 1 nhịp dí dỏm nhẹ kiểu `Production-Standard §2`. | [ ] |
| 7. Setup, Payoff & Callback | `T01` mở `"Aladdin không có trong Nghìn lẻ một đêm"` → `T10` tên Diyab không có trong sách → `T21–T22` hỏi lại `"ai là người kể đầu tiên"`. | Mạch gieo–trả khớp nhau; có thể nhắc lại hình ảnh trang sách in không tên ở `T21`. | [ ] |
| 8. Performability | Đọc to trơn tru, `0` từ lắt léo tiếng Việt; chỉ cần lưu ý tên ngoại ngữ Pháp/Ả Rập. | Kiểm lại phát âm `Antoine Galland`, `Hanna Diyab`, `Paul Lucas`, `Versailles`, `Paulo Lemos Horta` trên take thật (`05b §2`). | [ ] |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái hiện tại: `🟡 Draft` — mới chuyển nội dung `S1` sang định dạng Tầng 5 để owner review; chưa có Tầng 0–4 chính thức và chưa qua rà soát `QG-5` lại.*

- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đã ghi lịch sử 3 lượt viết từ `S1` (`2026-12-15`) và bản chuyển Tầng 5 (`2026-12-16`); cần cập nhật lại sau khi owner review xong bản này.
- [ ] `[QG5-CRIT-2]` Thời lượng đo thật `22` tệp `.wav` là `73,65 s` (`88,10 s` trong `VP-036_vi`), chưa đạt ngưỡng `120–150 s` của `Pilot-Brief PB-11`; chưa có Beat Sheet Tầng 4 chính thức để đối chiếu `AA-23`.
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): Toàn bộ câu khẳng định trong `§2` đã gắn thẻ `[F-1..F-10]` và `[H-1]`, nhưng hiện đang tham chiếu `S1 §1` (chưa lập `02_SOURCE_DOSSIER.md` Tầng 2 độc lập và chưa đọc nguồn sơ cấp của Marzolph / hồi ký Diyab).
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Không bịa tâm lý, không bịa thoại, không khẳng định Aladdin "là" Diyab (`PB-4`, `EI-4` trong `S1`).
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập bảng thuật ngữ/tên riêng ở `05b §2`; chưa ghi kết quả nghe kiểm từng tên riêng trên tệp `giongHaiNgoai`.
- [ ] `[QG5-CRIT-6]` Câu mở `T01` đi thẳng vào phát hiện chính (`AX-1`); chưa lập phương án mở đầu đối chiếu khác ở `03_DIRECTOR_BLUEPRINT.md` (do chưa có Tầng 3).
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): `22` câu `T01..T22` trong `05` khớp 1:1 với `05b §3b` và `§4` (`AA-22`), `0` thẻ nội bộ lọt vào lời TTS, khoảng nghỉ tách riêng ra `timeline.json`.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Bàn giao nguồn & câu hỏi cuối không ép "like/subscribe" đã lập ở [Publish-Pack.md](../../Publish-Pack.md); còn bổ sung màn cuối `Production-Standard §8` nếu dựng lại.
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`, Pass C): Đã chuyển nguyên văn để giữ mốc baseline `S1`; chờ owner review và chạy lại Pass C nếu quyết định chỉnh lời/kéo dài thời lượng.
- [ ] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Đã lập bảng `AA-01..AA-24` ở `§2b`; điểm `AA-23` (`88,1 s` vs `120–150 s`) và `AA-24` (màn cuối `§8`) đang mở chờ owner quyết.
- [ ] `[QG5-CRIT-11]` (`Cold/Expressive Read` & `8` Chiều Nghệ thuật · `D-218`): Đã chạy đọc kiểm & ghi 8 chiều ở `§2c` với trạng thái mở `[ ]` để owner quyết các điểm tinh chỉnh.
