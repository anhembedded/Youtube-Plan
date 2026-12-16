# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16 · v2.0)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Aladdin không có trong bản gốc, và người kể bị lãng quên (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · Giọng trưởng thành, tỉnh bơ (*deadpan*), tò mò và có chính kiến — như người bạn mê lịch sử văn học kể chuyện phát hiện nguồn gốc cho người lớn nghe; tách bạch dữ kiện `[F-n]` khỏi giả thuyết `[H-1]` (`D-222`, `D-237`).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.0 (Rev 2.0 — Narrator Craft, F-11/F-12 & D-237 Single-Stream)` (nâng cấp từ `v1.0` / `S1 v0.1` để giải quyết `PB-11` `120–150 s`, `NR-5` và chuẩn diễn xuất `D-237`; giữ nguyên `S1` làm mốc lịch sử cho bản dựng cũ `VP-036_vi`) · `UPSTREAM_VERSIONS: Pilot-Brief v0.1, S1 v0.1, Aladdin-Source-Rights, SRC-562, SRC-570` · `LAST_VALIDATED: 2026-12-16`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi & Bảo toàn bản dựng `v1.0`:**
> 1. Bản `v1.0` (`320` tiếng, `22` câu `T01..T22`) đã được dựng thành `VP-036_vi` (`88,10 s` bằng giọng local `giongHaiNgoai`, ngắn hơn ngưỡng `120–150 s` của `PB-11`).
> 2. Bản **`v2.0`** dưới đây mở rộng bằng đúng dữ kiện đã kiểm chứng trong `S1` (`F-11` du ký Vatican 1993, `F-12` bối cảnh Trung Quốc nhưng xã hội Hồi giáo) và `SRC-570` (chuyện Lucas hứa xin việc thư viện hoàng gia), kết hợp góc nhìn người kể (`rules/01`) và chuẩn 1 luồng `05b` (`D-237`). **Không thay thế tệp âm thanh `VP-036_vi` cho tới khi Owner chọn giữa giữ `VP-036_vi` (`88 s`) hoặc chốt thu lại `v2.0` (`~135–145 s`).**

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ mạch phát hiện → Galland hết truyện → Diyab ở Paris → hai nguồn & bối cảnh Trung Quốc (`F-12`) → du ký Vatican (`F-11`) & giả thuyết Horta (`H-1`) → hậu vận Aleppo → câu hỏi mở. | 428 tiếng | — | 2026-12-16 | Bổ sung `F-11`, `F-12` từ `S1`; mọi mốc ngày/sự kiện giữ nguyên `SRC-562`, `SRC-570`. |
| **Pass B: Narrative Craft & Narrator POV** | Thêm giọng người bạn tinh ý: Galland bị nhà xuất bản "nhét bài" phải đi săn truyện mới, Diyab bị xóa tên khỏi bìa, chi tiết Trung Quốc nhưng Sultan, cú quay về Aleppo tự lập. | 428 tiếng | — | 2026-12-16 | Không nhồi slang vô cớ; giữ ranh giới nghiêm túc ở `[H-1]` và nguồn gốc. |
| **Pass C: Editorial Refinement & Listening Experience** | Tách câu ngắn gọn `<= 25` tiếng cho Short `9:16` (sửa 2 câu dài `26`/`29` tiếng ở `v1.0`), đồng bộ `1:1` với `05b` Single-Stream (`28` ID `T01..T28`). | 428 tiếng | Chưa đo (`v2.0`); tham chiếu `194` tiếng/phút (`Trọng Nhân`) | 2026-12-16 | Đã chạy `check_narration.py --lang vi` (`NR-5 PASS`, `2` `REVIEW`) & `check_voice_sync.py` (`0` lỗi); chưa thu audio `v2.0`. |

- **Tổng đơn vị lời bản `v2.0`:** `428` tiếng (`28` câu `T01..T28`).
- **Thời lượng tính & ngoại suy (`AA-23` / `PB-11`):**
  - *Bản cũ `v1.0` (`VP-036_vi`):* `320` tiếng đo thật `73,65 s` raw + `14,45 s` nghỉ = `88,10 s` (dưới ngưỡng `120–150 s`).
  - *Ngoại suy `v2.0` (`428` tiếng):* nếu đọc ở nhịp `~194` tiếng/phút (`Trọng Nhân` trong `AMN-16`) ≈ `132,4 s` thoại thô + `~13 s` khoảng nghỉ = **`~145 s`** (lọt chuẩn `120–150 s` của `PB-11`); nếu giữ giọng đọc nhanh `~220–240` tiếng/phút + nghỉ ≈ `120–130 s`. Phải đo lại bằng file audio thật sau khi Owner chốt giọng.
- **Vector độ dài câu (`check_narration.py --lang vi`, `53` câu tính cả thẻ `[F-n]`):** **`NR-5` (`> 25` tiếng cho Short `9:16`) đạt `PASS`** (câu dài nhất `25` tiếng), `NR-1`, `NR-4`, `NR-6..NR-11` đều `PASS`; chỉ `2` mục `REVIEW` advisory (`NR-2`, `NR-3`).
- **Phương án mở đầu:** Vào thẳng nghịch lý ở `0–3 s` (`"Aladdin không có trong Nghìn lẻ một đêm"` — `AX-1`), nối câu *deadpan* `T02` tạo tò mò trước khi vào chuyện Galland.

### 1b. Giọng kể & Kiểm tra Văn hóa (`MF-nn` · `D-237`)
- **Vai người kể:** Người bạn mê giải mã hồ sơ văn học cổ, tỉnh táo, hài nhẹ từ chính tình huống (*nhà xuất bản tự nhét truyện Thổ Nhĩ Kỳ*, *công kể truyện nhưng tên biến mất khỏi sách*, *truyện Trung Quốc nhưng vua gọi Sultan*).
- **Văn hóa / Ngôn ngữ mạng (`MF-nn`):** Bản Short lịch sử văn học ưu tiên **hài tình huống *deadpan*** và khẩu ngữ tự nhiên thay vì nhồi tiếng lóng; sử dụng lối đối chiếu công việc quen thuộc (`bị cắt tên khỏi trang bìa` — đồng bộ góc nhìn nghiên cứu từ `Tuổi Trẻ 14/12/2026`, `Thời báo VHNT 16/12/2026` trong `ali-baba/05_SCRIPT.md §1b`; ghi nhận giới hạn không truy cập trực tiếp nhóm Facebook/TikTok).

---

## 2. Kịch bản Chi tiết từng Beat (`B01`–`B09` · `v2.0`)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Phát hiện nghịch lý & Bối cảnh Galland (`B01`–`B02`)

#### Beat `B01` (`T01–T03` · `43` tiếng) — Phát hiện: Aladdin không có trong bản thảo gốc
- **Tín hiệu hình ảnh (Visual Cue):** `VA-28` (`IL-1` — bản thảo Ả Rập dưới đèn dầu, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08`). Thẻ chữ mở đầu: `"ALADDIN / KHÔNG CÓ / TRONG BẢN GỐC"`.
- **Tín hiệu âm thanh (Audio Cue):** Không nhạc gắt hoặc âm nền cực nhẹ (`D-224`); vào lời ngay giây `0,1–0,2 s`; nghỉ `0,45 s` sau `T01`, `0,40 s` sau `T02`; không dùng *laugh track* hay SFX giật gân.
- **Lời dẫn (Narration):**
  > Aladdin không có trong *Nghìn lẻ một đêm*. `[F-1]`
  > Mở bản thảo Ả Rập gốc ra tìm từ đầu tới cuối, cũng không thấy tên anh đâu. `[F-1]`
  > Chưa ai tìm được bản chép tay nào của truyện này có trước bản in tiếng Pháp. `[F-1]`

#### Beat `B02` (`T04–T06` · `50` tiếng) — Antoine Galland hết truyện để dịch
- **Tín hiệu hình ảnh (Visual Cue):** `VA-29` (`IL-2` — học giả Pháp viết bên ánh nến, Minh họa do AI vẽ, `1.08 → 1.0`). Thẻ chữ: `"ANTOINE GALLAND / HỌC GIẢ PHÁP"`.
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` chuyển beat trước `T04`; `T05` bật chất *deadpan* nhẹ; tiếng lật giấy thật khẽ khi chuyển khung.
- **Lời dẫn (Narration):**
  > Người đưa Aladdin vào sách là học giả Pháp Antoine Galland. `[F-2]`
  > Ông dịch từ một bản thảo Ả Rập còn dở dang, rồi tới lúc hết sạch truyện. `[F-2, F-3]`
  > Nhà xuất bản liền tự nhét truyện Thổ Nhĩ Kỳ vào tập tám, khiến ông tức tốc đi săn thêm chuyện mới. `[F-3]`

---

### Phân đoạn 2: Cuộc gặp ở Paris & Sách in không tên người kể (`B03`–`B04`)

#### Beat `B03` (`T07–T09` · `44` tiếng) — Galland gặp Hanna Diyab tại Paris (25/3/1709)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-30` (`IL-3` — thanh niên Levant ở cửa nhà phố Paris, Minh họa do AI vẽ). Thẻ chữ: `"PARIS / 25/3/1709"`.
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T07`; tách nhẹ `0,45 s` trước `T08` để tên `Hanna Diyab` rõ ràng.
- **Lời dẫn (Narration):**
  > Tháng Ba năm một nghìn bảy trăm lẻ chín, ở Paris, ông gặp một chàng trai khoảng hai mươi tuổi từ Aleppo. `[F-4]`
  > Tên anh là Hanna Diyab. `[F-4]`
  > Anh đi cùng nhà du hành Paul Lucas, vừa làm bạn đồng hành vừa làm thông dịch. `[F-4]`

#### Beat `B04` (`T10–T12` · `42` tiếng) — Diyab kể truyện, Galland in không ghi tên
- **Tín hiệu hình ảnh (Visual Cue):** `VA-31` (`IL-4` — buổi kể chuyện, người nghe ghi chép, Minh họa do AI vẽ). Thẻ chữ: `"ALADDIN, ALI BABA / KHÔNG GHI TÊN NGƯỜI KỂ"`.
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T10`; dừng `0,45 s` trước `T12` để câu biến mất khỏi trang sách rơi xuống gọn.
- **Lời dẫn (Narration):**
  > Qua những buổi gặp riêng, Diyab kể cho Galland nhiều truyện, gồm cả Aladdin lẫn Ali Baba. `[F-5]`
  > Đầu những năm một nghìn bảy trăm mười, Galland in chúng thành sách. `[F-6]`
  > Nhưng tên người kể thì biến mất hoàn toàn khỏi trang bìa. `[F-6]`

---

### Phân đoạn 3: Khoảng trống nguồn gốc & Bối cảnh Trung Quốc "lệch pha" (`B05`)

#### Beat `B05` (`T13–T17` · `78` tiếng) — Hai cách kể trong nguồn & chi tiết Trung Quốc (`F-12`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-05` (bản thảo Ả Rập, Damascus 1315, Cleveland Museum 1945.383 · `CC0`, dùng cho `T13–T15`), rồi chuyển `VA-32` (`IL-5` — đoàn lạc đà trên đường ra cảng, Minh họa do AI vẽ, dùng cho `T16–T17`). Thẻ chữ trên `VA-05`: `"BẢN THẢO Ả RẬP, DAMASCUS, 1315 / KHÔNG PHẢI TRUYỆN ALADDIN"`.
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T13`; chừa `0,85 s` sau câu hỏi `T13`; giữ nhịp giọng tự nhiên ở `T16` (`[mischievously]`), không nhấn kiểu quảng cáo.
- **Lời dẫn (Narration):**
  > Vậy Diyab lấy câu chuyện này từ đâu? `[F-7]`
  > Các học giả vẫn chưa biết. `[F-7]`
  > Nhật ký của Galland ghi ông nghe kể miệng, nhưng nguồn khác lại bảo Diyab đưa cho ông một bản thảo. `[F-5]`
  > Thú vị hơn, truyện mở đầu ở Trung Quốc, nhưng vua lại gọi là Sultan và sinh hoạt theo phong tục Hồi giáo. `[F-12]`
  > Có thể Diyab ghép truyện dọc đường tới Paris, hoặc từng tìm thấy một bản thảo cổ nay đã mất. `[F-7]`

---

### Phân đoạn 4: Du ký Vatican, Giả thuyết Horta & Hậu vận (`B06`–`B07`)

#### Beat `B06` (`T18–T22` · `84` tiếng) — Du ký Vatican 1993 (`F-11`) & Giả thuyết Paulo Lemos Horta (`H-1`)
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh/khung tư liệu mới cho `T18` (thư viện Vatican / trang chữ tái hiện `1993` có chú thích nếu AI vẽ), `VA-33` (`IL-6` — cửa hiệu vải ở chợ có mái) cho `T20`, rồi `VA-34` (`IL-7` — Phòng Gương Versailles khổ dọc `9:16` sắc nét khi dựng `v2.0`) cho `T21–T22`. Thẻ chữ trên `T22`: `"GIẢ THUYẾT, CHƯA ĐƯỢC CHỨNG MINH"`.
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T18`; hạ tông nghiêm chỉnh và rành mạch ở `T22` (`[sober]`) khi xác nhận ranh giới giả thuyết.
- **Lời dẫn (Narration):**
  > Năm một nghìn chín trăm chín mươi ba, nhà sử học Jérôme Lentin tìm thấy cuốn du ký của chính Diyab tại thư viện Vatican. `[F-11]`
  > Từ đó, học giả Paulo Lemos Horta đặt giả thuyết rằng Aladdin mang trải nghiệm của chính người kể. `[F-8, H-1]`
  > Thời trẻ, Diyab từng bị đuổi khỏi nghề buôn vải ở Aleppo. `[F-9]`
  > Rồi ông theo Lucas bước vào cung điện Versailles lộng lẫy của vua Pháp. `[F-8, H-1]`
  > Tuy nhiên, đây mới là giả thuyết, chưa phải điều đã được chứng minh. `[F-8, H-1]`

#### Beat `B07` (`T23–T25` · `45` tiếng) — Lucas quên lời hứa & Diyab về Aleppo
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` (`IL-8` — sân nhà lớn ở Aleppo khổ dọc `9:16` khi dựng `v2.0`, Minh họa do AI vẽ, phóng chậm `1.0 → 1.08`).
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T23`; giọng ấm lại ở `T24–T25` (`[warmly]`).
- **Lời dẫn (Narration):**
  > Lucas từng hứa xin cho ông một vị trí ở thư viện hoàng gia, rồi lại quên mất. `[F-10]`
  > Diyab quay về Aleppo, làm lại từ đầu. `[F-10]`
  > Điều tra dân số sau này cho thấy ông có một trong những ngôi nhà lớn nhất thành phố. `[F-10]`

---

### Phân đoạn 5: Ý mang theo & Câu hỏi mở (`B08`–`B09`)

#### Beat `B08` (`T26–T27` · `26` tiếng) — Ý mang theo (`AX-6`, `PB-10`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-02` (trang tựa ấn bản Galland của David Coster, La Haye 1714, Public domain).
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T26`; đọc chậm, rõ, lắng.
- **Lời dẫn (Narration):**
  > Lần sau nghe một câu chuyện quen, thử hỏi ai là người kể đầu tiên.
  > Và vì sao tên họ lại không nằm trên bìa sách.

#### Beat `B09` (`T28` · `16` tiếng) — Câu hỏi kết cho người xem (`PB-9`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04` (ảnh chụp Aleppo năm 1844, Met Open Access `726483`) cho câu hỏi `T28`, sau đó chuyển màn cuối ghi công & nguồn theo `Production-Standard §8` (`~2,5–3 s`).
- **Tín hiệu âm thanh (Audio Cue):** Nghỉ `0,75 s` trước `T28`; giữ `~2,5–3 s` đuôi im tĩnh cho màn cuối ghi công.
- **Lời dẫn (Narration):**
  > Có câu chuyện nào bạn thuộc nằm lòng, mà chưa biết ai kể đầu tiên không?

---

**Bàn giao phần kết và nguồn (`Production-Standard §8`):**
- Phần bình luận ghim & mô tả công khai gốc đang nằm tại [Publish-Pack.md](../../Publish-Pack.md) (`SRC-562`, `SRC-570`, bảo tàng Cleveland `1945.383`, Met `726483`, Coster `1714`).
- Khi dựng bản `v2.0`, bắt buộc thêm màn cuối ghi công & nguồn theo [`Production-Standard §8`](../../../../Workflow/Production-Standard.md#8-ghi-công-và-nguồn-ở-màn-cuối-mọi-video-amn-16) và nâng cấp 2 khung `IL-7`, `IL-8` (cùng 1 khung mới cho `F-11` du ký Vatican) theo tờ ghép/khổ dọc chuẩn.

---

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`)

| Mã `AA-nn` | Vị trí | Phát hiện & Trạng thái ở `v2.0` | Mức độ | Điều kiện đóng |
| :--- | :--- | :--- | :---: | :--- |
| `AA-01 / AA-03` | `B01, B05, B06` | Giải thích rõ bối cảnh "Trung Quốc nhưng Sultan" (`F-12`) và tách rạch ròi giả thuyết Horta (`T22`, `[H-1]`) khỏi dữ kiện `F-11` (du ký Vatican 1993). | `Medium` | Giữ chặt lời kiểm chứng từ `SRC-562`, `SRC-570`. |
| `AA-11` | `B05` | Vẫn phụ thuộc hai nguồn thứ cấp `SRC-562`, `SRC-570` (chưa đọc nguyên văn nhật ký Galland hay du ký Diyab bản in). | `Medium` | Lập `02_SOURCE_DOSSIER.md` chính thức trước khi chốt `QG-5 PASS`. |
| `AA-23 / PB-11` | Toàn bài | Mở rộng từ `320` lên **`428` tiếng** để đưa thời lượng dự kiến về **`~132–145 s`** (đạt `120–150 s` ở nhịp tự nhiên `~194–215` tiếng/phút). | `High` | Đo thật sau khi Owner chốt giữ `VP-036_vi` (`88 s`) hay thu/dựng `v2.0`. |
| `AA-24` | `B09` | Bổ sung màn cuối ghi công & nguồn theo `Production-Standard v1.2 §8` khi dựng `v2.0`. | `Medium` | Kiểm khung trên bản dựng `v2.0`. |

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (`T01..T28`):** Mạch đi tự nhiên từ nghịch lý (`T01–03`) → lý do Galland đi tìm truyện (`T04–06`) → gặp Diyab ở Paris (`T07–09`) → sách in mất tên (`T10–12`) → hai nguồn & chi tiết Trung Quốc "lệch pha" (`T13–17`) → du ký Vatican + giả thuyết Versailles (`T18–22`) → Lucas quên hứa & Diyab về Aleppo (`T23–25`) → đúc kết & câu hỏi mở (`T26–28`).
- **Expressive Read:** Giữ tông bạn kể chuyện lịch sử thông minh, tỉnh táo; dùng chất *deadpan* nhẹ ở `T02`, `T06`, `T12`, `T16`, `T25` và hạ giọng chắc ở `T22` (`[H-1]`). Không phá giới hạn chứng cứ, không thêm tiếng cười giả.

| Chiều đánh giá | Ghi nhận trên `v2.0` | Trạng thái |
| :--- | :--- | :---: |
| 1. Narrative Connectivity | Có nguyên–nhân rõ: nhà xuất bản chèn truyện Thổ Nhĩ Kỳ → Galland đi tìm Diyab; phát hiện du ký 1993 → giả thuyết Versailles. | Text reviewed |
| 2. Natural Spoken Language | Câu văn nói gọn, tránh văn phong báo chí; mọi câu `<= 25` tiếng cho Short `9:16`. | Text reviewed |
| 3. Narrator Personality | Rõ cá tính người kể có quan điểm ở `T02, T06, T12, T16, T25`. | Text reviewed |
| 4. Emotional Range | Tò mò → châm nhẹ → thắc mắc → bất ngờ (du ký 1993) → rành mạch (`H-1`) → ấm áp kết. | Text reviewed |
| 5. Entertainment Value | Tăng 2 chi tiết đắt có nguồn (`F-11` Vatican 1993, `F-12` Trung Quốc nhưng Sultan) và chi tiết Lucas quên lời hứa. | Text reviewed |
| 6. Humor & Wit | Hài tình huống tự nhiên, không lạm dụng slang lệch tông lịch sử văn học. | Text reviewed |
| 7. Setup, Payoff & Callback | Mở `"không thấy tên"` (`T01–02`) → `"biến mất khỏi trang bìa"` (`T12`) → `"du ký của chính Diyab"` (`T18`) → `"vì sao tên không nằm trên bìa"` (`T27–28`). | Text reviewed |
| 8. Performability | Đọc trơn; kiểm tra tên Pháp/Ả Rập (`Galland`, `Diyab`, `Versailles`, `Jérôme Lentin`, `Paulo Lemos Horta`) trên take thật. | Chưa đo audio `v2.0` |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái: `🟡 Draft` (`v2.0`) — cần Owner quyết định giữa giữ bản dựng `VP-036_vi` (`v1.0`, `88,1 s`) hay chuyển sang thu/dựng `v2.0` (`~135–145 s`); chưa có `02_SOURCE_DOSSIER.md` độc lập và chưa thu audio `v2.0`.*

- [x] `[QG5-CRIT-1]` Pass Log: đã ghi đủ 3 lượt viết `v2.0` và đối chiếu lịch sử `v1.0` (`VP-036_vi`).
- [ ] `[QG5-CRIT-2]` Thời lượng `v2.0` (`428` tiếng) mới là ngoại suy `~132–145 s` (chưa thu audio thật); cần chốt giọng & đo lại.
- [ ] `[QG5-CRIT-3]` Đã gắn `[F-1..F-12]` & `[H-1]`, nhưng còn tham chiếu `S1`/`SRC-562`/`SRC-570`; chưa lập `02_SOURCE_DOSSIER.md` chính thức.
- [x] `[QG5-CRIT-4]` Không bịa tâm lý, không bịa thoại; giả thuyết Horta gọi rõ là giả thuyết (`T22`).
- [ ] `[QG5-CRIT-5]` Đã cập nhật từ điển phát âm (`Jérôme Lentin`, `Vatican`, `Sultan`, `Louis Mười Bốn`); chưa nghe kiểm trên take `v2.0`.
- [x] `[QG5-CRIT-6]` Cold open `T01–T02` đi thẳng vào nghịch lý cốt lõi (`0–3 s`).
- [x] `[QG5-CRIT-7]` `28` câu `T01..T28` đồng bộ `1:1` sau strip tag với `05b §4` Single-Stream (`check_voice_sync.py`).
- [x] `[QG5-CRIT-8]` Câu hỏi mở cuối bài không kêu gọi like/subscribe; bàn giao `Production-Standard §8` cho Tầng 6–8.
- [ ] `[QG5-CRIT-9]` Đã chạy `check_narration.py --lang vi` trên `v2.0`; chờ nghe audio thật.
- [ ] `[QG5-CRIT-10]` Audit `§2b` đang mở mục `AA-11`, `AA-23` (chờ quyết định Owner) & `AA-24`.
- [ ] `[QG5-CRIT-11]` Đã đánh giá 8 chiều trên văn bản `v2.0`; chờ audio thật để chốt nghe kiểm.
