# 05 — Kịch bản Hoàn chỉnh (Full Script)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Định dạng:** Bản ngắn 9:16
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** **`Profile A: Short 9:16`** *(Trần câu `<= 25` âm tiết / `15–18` từ · cấm thông tin hành chính ở `0–15 s` / `~45` từ đầu · tương phản độ dài câu `S/M/L` · `1` Mid-Shift Re-hook · tối đa `1` khoảng lặng `0.8–1.5 s` ở twist cuối)*
- **Ngôn ngữ:** Tiếng Việt
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language — nhánh TikTok ưu tiên theo [D-048](../../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md), ngoại lệ giọng kể [`VD-03`](../../DECISIONS.md), chốt mở đầu `1B` + giọng AI [`VD-04`](../../DECISIONS.md))
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số âm tiết / từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp `9/9` Beat của `04_STORY_ARCHITECTURE.md`, găm đủ `[OPEN-Q1]` / `[RE-HOOK]` / `[PAYOFF-Q1]` và gắn `[F/I/H/U]` | ~356 âm tiết | — | 2026-11-25 | Đủ 2 mở đầu `B01`, giữ `B05` ở `43–56%` và `B08` ở `~80–89%` |
| **Pass B: Conversational Tension & `VD-03`** | Cài giọng sắc lạnh – châm biếm – khiêu khích từ đối lập chứng cứ (`VD-03`), gán *Spoken Alias* `<= 5` từ cho `I-01`, `I-02`, bỏ câu triết lý rỗng | ~328 âm tiết | — | 2026-11-25 | Xóa các câu giải thích mềm, đặt thẳng Luật `1916` cạnh cửa hàng Đông Dương |
| **Pass C: Compression & `S/M/L` Rhythm** | Đồng bộ bản sửa thoại trực tiếp của Owner tại `05b` (đổi *"nhà nước"* → *"chính quyền thực dân"* ở `B08`, tổng `324` token từ / `~327` âm tiết đọc ở `~170` âm tiết/phút = `~120 s`), kiểm tự động qua `check_narration.py` | 324 token (`~327` âm tiết đọc) | ~170 | 2026-11-25 | Cập nhật thoại `B02`–`B08` theo chỉnh sửa của Owner và thay *"nhà nước"* → *"chính quyền thực dân"*; `11/11` `PASS` (`0` REVIEW) |

- **Tổng số âm tiết bản hoàn thiện:** `324` token từ theo `check_narration.py` (`28` câu; `~327` âm tiết đọc thực tế khi phát âm `Paris` -> `Pa-ri` và `Philippe Le Failler` -> `Phi-líp Lơ Phai-dơ`; viết chữ đầy đủ mọi con số để TTS đọc chuẩn theo `PM-17`)
- **Thời lượng đọc dự kiến (`âm tiết ÷ WPM + khoảng lặng + thẻ kết im lặng`):** `~120 giây` (`2:00`, tại `~170` âm tiết/phút = `~115.4 s` nói + `1.0 s` lặng + `3.5 s` thẻ `FX-21` = `~119.9 s`, khớp `120 s` của `04_STORY_ARCHITECTURE.md`; `PHASE-4` sau Epiphany = `~11 s <= 14 s`)
- **Tốc độ đọc tham chiếu (WPM):** `~170` âm tiết/phút (nằm trong trần nhịp nhanh `Short 9:16`)
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `11 16 14 7 17 7 10 21 4 18 11 15 7 13 9 7 9 8 2 22 7 22 11 7 19 8 9 13` *(8 `S`, 17 `M`, 3 `L`; `0` REVIEW)*

---

## 2. Hai Phương án Mở đầu cho Beat `B01` (`RULE-05-ALTERNATIVES`)

| Phương án | Điểm vào `0–3 s` | Đánh đổi giữ chân (Retention Trade-off) | Quyết định |
| :--- | :--- | :--- | :---: |
| **Mở đầu 1A** *(Dự phòng — Bẫy thị giác "bộ đồ trà")* | *"Chén sứ trắng, khay bạc chạm hoa. Trông rất giống bộ đồ trà nhà giàu, đúng không? Tiếc là không phải."* | Đánh thẳng vào cái nhìn đầu tiên trên khung hình `VA-01`, tạo cú hẫng nhẹ và khiêu khích tò mò ngay giây thứ 3 mà không đọc chữ hành chính. | ⚪ Dự phòng |
| **Mở đầu 1B** *(Đã chọn bởi Owner `VD-04` — Chọc thẳng tâm lý né tránh)* | *"Người ta hay né món này khi nhắc về lịch sử. Chỉ vì trên khay là chén sứ trắng, còn vắt ngang lại là ống thuốc phiện. Nhưng cứ né đi, bạn sẽ bỏ lỡ một vụ làm ăn hợp pháp."* | Sắc và khiêu khích ngay giây đầu; đánh đổi là cụm *"ống thuốc phiện"* xuất hiện sớm tại `4–6 s`, nên phải giữ `100%` khung hình sạch (`0` ảnh người hút) và theo dõi kỹ bộ lọc tự động khi đăng TikTok. | 🟢 **Đã chọn (Owner)** |

---

## 3. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script — `B01`..`B09`)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. Trong lời đọc viết chữ toàn bộ cho số/năm theo PM-17. -->

### `PHASE-1`: Visual & Paradox Interrupt (`0:00 – 0:15`)

#### Beat `B01` (0:00 - 0:15) — Chọc thẳng tâm lý né tránh (`15 s`, `Mở đầu 1B`)
- **Tín hiệu hình ảnh (Visual Cue):** Macro đôi chén sứ trắng và khay kim loại chạm hoa trên `VA-01`, rồi lùi khung lộ rõ ống trúc bịt ngà vắt ngang phía trên (`0` chữ hành chính, `0` mã số).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng chạm khẽ của sứ/kim loại ở `0–2 s` (*Sonic Hook*), nền nhạc mộc trầm lạnh vào khẽ.
- **Lời dẫn (Narration):**
  > Người ta hay né món này khi nhắc về lịch sử. Chỉ vì trên khay là chén sứ trắng, còn vắt ngang lại là ống thuốc phiện. [F-01][F-02] Nhưng cứ né đi, bạn sẽ bỏ lỡ một vụ làm ăn hợp pháp. [F-05]
  *(Ghi chú biên tập câu 1 `B01`: câu dẫn quan điểm người kể theo `VD-03`/`VD-04` và `CH-17`, không chứa dữ kiện lịch sử mới nên không gắn mã `[H-01]`.)*

---

### `PHASE-2`: ID & Lock-In Context (`0:15 – 0:39`)

#### Beat `B02` (0:15 - 0:24) — Giải phẫu đủ bộ & Khóa bán công khai (`9 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Mở sang toàn cảnh bộ hiện vật trong tủ kính trên `VA-02`, lướt từ đầu ngà ống tẩu sang chụp đèn thủy tinh cao cổ, hộp tròn và tiêm nạo kim loại.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp nhạc đều, gọn; không để khoảng trống.
- **Lời dẫn (Narration):**
  > Kèm đèn thủy tinh và tiêm nạo. [F-01][F-02] Cả bộ này từng là một phần của hệ thống kinh doanh có phép thời Pháp thuộc. [F-01][F-05]

#### Beat `B03` (0:24 - 0:39) — Bằng chứng cạnh ấm trà `1914–1917` (`15 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Cắt từ `VA-02` sang ảnh màu Hà Nội `1914–1917` (`VA-03`, gắn nhãn nhỏ *"Hà Nội, 1914–1917"*), đẩy cận vào ngọn đèn thủy tinh đang cháy cạnh ấm trà sứ hoa lam trên sập gỗ (tuyệt đối không chiếu người cầm tẩu).
- **Tín hiệu âm thanh (Audio Cue):** `SFX-01` chuyển cảnh nhẹ; giọng đọc sắc, giữ nhịp dứt khoát ở câu chốt cuối beat.
- **Lời dẫn (Narration):**
  > Đừng tưởng các cụ xưa lén lút. [F-03] Trước thời Pháp, vua Minh Mạng cấm gắt món này. [F-04] Vậy mà trong bức ảnh màu chụp ở Hà Nội hơn trăm năm trước, ngọn đèn ấy vẫn cháy nghênh ngang. [F-03] Ngay cạnh ấm trà. [F-03]

---

### `PHASE-3`: Evidence Turns & Late Reversal (`0:39 – 1:49`)

#### Beat `B04` (0:39 - 0:54) — Chuỗi nhập khẩu & Chế biến Sài Gòn `1898` (`15 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Chuyển sang đồ họa chuỗi cung ứng `VA-06` (`Ấn Độ / Vân Nam → Sài Gòn → Tiệm có giấy phép`) rồi cắt sang ảnh màu bộ khay bạc nhà giàu `VA-05` (*"Hà Nội, 1914–1917"*).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng điểm dữ kiện nhẹ `SFX-02` khi hiện điểm Sài Gòn.
- **Lời dẫn (Narration):**
  > Từ năm một nghìn tám trăm chín mươi tám, chính quyền lập chế độ công quản độc quyền. [F-05] Nguyên liệu được thu mua từ Ấn Độ và Vân Nam. [F-05] Đưa về Sài Gòn chế biến, rồi phân phối qua các tiệm có giấy phép. [F-05]

#### Beat `B05` (0:54 - 1:09) — Mid-Shift Re-hook: Luật `1916` ở Paris vs. Đông Dương (`15 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sang bản đồ đối chiếu Pháp chính quốc và Đông Dương trên `VA-06` (mốc `12/07/1916`, tự hiểu khi tắt tiếng), đối lập hai trạng thái *"Cấm ở chính quốc"* ↔ *"Mở tại thuộc địa"*.
- **Tín hiệu âm thanh (Audio Cue):** BGM hạ nhẹ dải cao, chuyển sang lớp cello/trầm lạnh hơn ở điểm bẻ góc.
- **Lời dẫn (Narration):**
  > Nhìn sang nước Pháp cùng lúc ấy. [F-07] Giữa năm một nghìn chín trăm mười sáu, chính quốc cấm thẳng tay. [F-07] Tàng trữ bị phạt, tụ tập hút bị bắt. [F-07] Đạo đức ở Paris là một chuyện. [F-07][I-01] Quầy bán ở Đông Dương lại là chuyện khác. [F-07][I-01]

#### Beat `B06` (1:09 - 1:24) — Con số Ngân sách Chung Đông Dương (`15 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ số liệu ngân sách `VA-06` nhảy rõ `20%–25%` (mốc đỉnh `>30%`), xen cắt nhanh cận cảnh bộ tiêm nạo kim loại và hộp tròn trên `VA-01`.
- **Tín hiệu âm thanh (Audio Cue):** Nhấn nhẹ nhịp ở con số tỷ trọng ngân sách.
- **Lời dẫn (Narration):**
  > Câu trả lời thường chẳng phức tạp lắm. [I-01] Là tiền. [I-01] Theo sử gia Chantal Descours-Gatin, thuốc phiện từng gánh khoảng một phần tư ngân sách chung Đông Dương. [F-06] Đầu thế kỷ hai mươi, có lúc vượt ba mươi phần trăm. [F-06]

#### Beat `B07` (1:24 - 1:36) — Đối chứng `1945` & Khoảng trống bảo tàng (`12 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Cận cảnh bộ đồ bạc trên `VA-05` rồi trở về `VA-02` lộ mã kiểm kê `LSb.38536` sơn trắng trên thân ống tẩu, kèm thẻ nhãn trích mốc `02/09/1945`.
- **Tín hiệu âm thanh (Audio Cue):** BGM lặng dần về lớp tối giản chuẩn bị vào cú chốt cuối.
- **Lời dẫn (Narration):**
  > Tuyên ngôn Độc lập năm một nghìn chín trăm bốn mươi lăm gọi thẳng đây là thứ làm suy nhược nòi giống. [I-02] Nhưng bộ bàn đèn này không kể nhiều về người hút. [U-01]

#### Beat `B08` (1:36 - 1:49) — Đỉnh giải mã (`[PAYOFF-Q1]`) + Khoảng lặng `1.0 s` (`13 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Toàn cảnh rõ nét bộ bàn đèn `VA-01` trên nền tối bảo tàng `#111215`, giữ khung tĩnh có chuyển động đẩy chậm vào trung tâm khay trong khoảng lặng `1.0 s`.
- **Tín hiệu âm thanh (Audio Cue):** Chốt câu cuối dứt khoát, rồi thả **Khoảng lặng `1.0 s`** (`-36 dB` room tone, *duy nhất trong video*).
- **Lời dẫn (Narration):**
  > Mà cũng chẳng cần biết tên họ. [U-01] Khi chính quyền thực dân thu thuế từ cơn nghiện, vẻ thanh nhã trên khay chỉ là vỏ bọc. [I-01] Bên dưới là một cỗ máy thu ngân. [F-06][F-07]

---

### `PHASE-4`: Punch Exit & Profile Card (`1:49 – 2:00`)

#### Beat `B09` (1:49 - 2:00) — Câu hỏi xem lại chi tiết & Thẻ hồ sơ im lặng `FX-21` (`11 s`)
- **Tín hiệu hình ảnh (Visual Cue):** `7.5 s` đầu lướt nhanh qua các món trên `VA-01`, rồi chuyển sang `3.5 s` **Thẻ hồ sơ bảo tàng hai lớp `FX-21`** (Lớp trên: *Bộ Bàn đèn Thuốc phiện · Gỗ, kim loại, sứ, thủy tinh · Thế kỷ 20 · Bảo tàng Lịch sử Quốc gia · `LSb.38536`*; Lớp dưới: *Nghiên cứu & biên tập: Objects of Asia · Giọng đọc: AI · Theo dõi để đọc tiếp những cổ vật thật trong bảo tàng*).
- **Tín hiệu âm thanh (Audio Cue):** Đọc gọn câu hỏi trong `7.5 s` đầu; **`3.5 s` cuối thẻ `FX-21` giữ im lặng không lời đọc, không SFX** (`D-156`), chỉ hạ êm BGM + room tone.
- **Lời dẫn (Narration):**
  > Nhìn lại cả khay đồ một lần nữa đi. [F-02] Món nào trên đó dễ lừa mắt bạn thành bộ ấm trà nhất? [F-02]

---

**Bàn giao phần kết và nguồn (`QG5-CRIT-8`):**
- **Nhãn nguồn hiển thị trên hình (`T1`/`T2`):** `0–3 s` dòng chữ nhỏ *"Ảnh hiện vật bảo tàng · CC0"*; ở `VA-03`/`VA-05` gắn nhãn *"Hà Nội, 1914–1917 · Tư liệu lưu trữ"*; thẻ cuối `FX-21` hiển thị hồ sơ `LSb.38536` và miễn trừ AI im lặng (`D-156`).
- **Định hướng mô tả & bình luận ghim cho Tầng 8 (`Publish-Pack.md`, không để mã nội bộ):** Khối minh bạch nguồn sạch trích Bảo tàng Lịch sử Quốc gia (Hà Nội), Musée Albert-Kahn (`1914–1917`), Chantal Descours-Gatin (`1992`), Philippe Le Failler (`2001`), Luật Pháp ngày `12/07/1916` và *Tuyên ngôn Độc lập* `02/09/1945`; bình luận ghim hỏi theo đúng kiểu *Rewatch Detail Pointer* như câu kết + ghi chú rõ hồ sơ hiện vật chưa công bố kích thước từng món.

---

## 4. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Bảng §1 ghi nhận đủ `Pass A → Pass B → Pass C` với ngày, số âm tiết thực tế và thay đổi cụ thể.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): `324` token từ (`~327` âm tiết đọc) tại `~170` âm tiết/phút (`~115.4 s` thoại) + `1.0 s` khoảng lặng + `3.5 s` thẻ `FX-21` = `~120 s` (`2:00`, khớp `04_STORY_ARCHITECTURE.md`; `PHASE-4` dài `11 s <= 14 s`).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định gắn mã `[F-01]`..`[F-07]`, `[I-01]`..`[I-02]`, `[H-01]`, `[U-01]`; `[I-01]`, `[I-02]` dùng *Spoken Alias* `<= 5` từ (*"sử gia Philippe Le Failler"*, *"Tuyên ngôn Độc lập"*); không nâng cấp `H-01`/`U-01`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` chi tiết bịa đặt tâm lý (`[RED-03]`); giữ trung thực khoảng trống tên chủ nhân (`U-01`) và kích thước không công bố.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập đầy đủ từ điển phát âm tại [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) §2 cho tên riêng tiếng Pháp, địa danh và số liệu.
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Có `2` mở đầu khác biệt thực sự (`1A` vs `1B`) trong §2; Owner đã chọn **`1B`** (`VD-04`), không vi phạm `[RED-*]`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Cả `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` sạch thẻ SSML/cấm, tách riêng ghi chú khoảng lặng `1.0 s` cho `vidkit video-retime`, gỡ sạch mã `[F/I/H/U]` trong bản chép TTS của `05b`.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Đã ánh xạ nhãn nguồn công khai, thẻ `FX-21` và định hướng `Publish-Pack` sạch mã nội bộ.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đã sàng lọc qua `check_narration.py` (`11/11` `PASS`, `0` REVIEW, `0` chuỗi `> 3` câu `M`/`L`); Owner đã chốt `1B` + giọng AI (`VD-04`).
