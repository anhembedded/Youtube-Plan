# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Ali Baba và bốn mươi tên cướp: truyện không có bản gốc (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · Kiểu kể **K2** (*Lời dẫn + thoại nhân vật hư cấu*, bỏ thoại bịa của người thật Galland & Diyab theo duyệt owner 2026-12-16 tại [Pilot-Brief §1c](../../Pilot-Brief.md#1c-lựa-chọn-kiểu-video) và [Style-Menu](../../../../Workflow/Style-Menu.md)); giọng kể duyên dáng, hài vừa phải, văn kể điện ảnh theo [Production-Standard v1.1](../../../../Workflow/Production-Standard.md).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` (chuyển nguyên văn toàn bộ `80` cảnh / `108` dòng thoại từ [Script-80-canh-doi-thoai.md](../../Script-80-canh-doi-thoai.md) `v9.1` sang chuẩn Tầng 5 để owner review theo quy trình 8 tầng) · `UPSTREAM_VERSIONS: chưa có 01..04 chính thức; căn cứ Pilot-Brief v0.3, Production-Standard v1.1 (D-228), Style-Menu v0.1` · `LAST_VALIDATED: 2026-12-16`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi 8 tầng & Cảnh báo nguồn:**
> 1. Toàn bộ lời dẫn và lời thoại bên dưới được chép nguyên văn từ [Script-80-canh-doi-thoai.md](../../Script-80-canh-doi-thoai.md) (`v9.1`, đã chuyển 5 dòng thoại của Galland & Diyab ở cảnh 3, 7, 8 thành lời người dẫn theo lựa chọn `K2`).
> 2. Video này hiện **chưa có** Tầng 0 (`rules/`), Tầng 1 (`01_EDITORIAL_DIRECTION.md`), **Tầng 2 (`02_SOURCE_DOSSIER.md` — `PB-L3` / `H-4`)**, Tầng 3 (`03_DIRECTOR_BLUEPRINT.md` — `HG-1`) và Tầng 4 (`04_STORY_ARCHITECTURE.md` — `QG-4`). Do đó mọi khẳng định lịch sử ở `Cảnh 1–5, 8, 78–79` được gắn nhãn thành thực `[CẦN NGUỒN / PB-L3]` — **không bịa mã `F-n`** khi chưa có sổ nguồn đối chiếu.
> 3. Video này nằm **ngoài cụm Shorts De-risk của `EPIC-049`** (`Pilot-Brief`: đo riêng, không trộn KPI).

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Xây khung nguồn gốc ở đầu/cuối + kể trọn truyện Ali Baba (`Script-15min.md` → `Script-72-canh.md` v5 → `Script-80-canh-doi-thoai.md` v9). | — | — | 2026-12-16 | Sửa các lỗi khớp hình-thoại, mật khẩu đóng cửa, 2 trinh sát/37 chum, đèn cạn dầu, minh oan bằng dao tại v5 (`Production-Notes.md`); **chưa lập bảng nguồn `PB-L3`**. |
| **Pass B: Narrative Craft & Niche Voice** | Thêm đối thoại 7 nhân vật (`Narrator`, `Chief`, `Ali`, `Wife`, `Cassim`, `Morgiana`, `Son`) và bỏ thoại bịa của người thật (`Galland`, `Diyab` ở cảnh 3, 7, 8 → `v9.1`, kiểu `K2`). | 2.319 tiếng | — | 2026-12-16 | Owner duyệt `K2` trong `Pilot-Brief §1c`; cập nhật `Script-80-canh-doi-thoai.md` v9.1; bản `v15` Muse AI đang giữ chưa phản ánh bản sửa v9.1 này. |
| **Pass C: Editorial Refinement & Listening Experience** | Chép nguyên văn bản `v9.1` (`80` cảnh, `108` dòng) sang chuẩn Tầng 5 `05_SCRIPT.md` để owner review lại từ bước script theo quy trình 8 tầng. | 2.319 tiếng | Chưa đo bản `v9.1`/`v16` (bản cũ `v15` dài `739 s` = `12:19`) | 2026-12-16 | Chưa chạy lại biên tập câu chữ mới; cần xử lý `PB-L3` (ngày `27/5/1709`, bản 1717, Macdonald 1910, Varsy/Mahdi) và `PB-L4` (`cân` vs `đồ đong`) khi review. |

- **Tổng đơn vị lời bản cuối:** **`2.319` tiếng** (`108` dòng thoại `T001..T108` trên `80` cảnh: `Narrator` 82 dòng, `Chief` 7, `Ali` 7, `Morgiana` 5, `Cassim` 4, `Wife` 2, `Son` 1).
- **Thời lượng tính & đo thật:**
  - *Tính nhẩm theo tốc độ tham khảo `140–150` tiếng/phút (`Script-15min.md`):* `~928–994 s` (`~15,5–16,5` phút) chưa trừ đặc điểm thoại ngắn; nếu tính theo tốc độ `1,5×` thực nghiệm trong `Production-Notes.md` (`~188–200` tiếng/phút): `~696–740 s` (`~11,6–12,3` phút).
  - *Bản cũ `Ali-Baba-v15-nhac-ro.mp4` (`Ho-so-ban-quyen.md`):* `739 s` (`12:19`) — nhưng dùng kịch bản **trước `v9.1`** (còn giọng Galland/Diyab ở cảnh 3, 7, 8) và **chưa có màn cuối `§8`**.
  - *Bản `v9.1` / `v16` (`K2`):* **Chưa đo** (chờ `H-1` tạo lại giọng các dòng đổi ở cảnh 3, 7, 8 hoặc owner review lại từ bước script).
- **Tốc độ tham chiếu:** Tiếng Việt, chưa đo trên bản `v9.1`; bản `v15` dùng giọng tổng hợp thư viện Muse (9 vai) ở tốc độ `1,5×` so với bản chậm đầu (`Production-Standard §5.1`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):**
  - Đã chạy `check_narration.py --lang vi`: câu dài nhất `27` tiếng (`< 35` tiếng, `NR-5 PASS`), `NR-1`, `NR-3`, `NR-4`, `NR-6`, `NR-9`, `NR-10` đều `PASS` (`Sentence lengths: 7 13 18 0 18 15 ... 0 13 18`; các số `0` là thẻ `[CẦN NGUỒN / PB-L3]` sau dấu chấm).
  - `4` mục `REVIEW` gợi ý để owner xem khi review: `NR-2` (chuỗi câu ngắn liên tiếp ở đoạn đối thoại nhanh), `NR-7` (`12` câu hỏi toàn bài), `NR-8` (mở đầu 2 từ lặp `≥ 3` lần: `"ali baba" x7`, `"bốn mươi" x3`, `"vừng ơi" x3`, `"bọn cướp" x4`), `NR-11` (chuỗi câu bucket `M` liên tiếp ở hồi giữa truyện).
- **Phương án mở đầu đã chọn:** Hook nói ngay giây đầu (`Production-Standard §4.1`): `"Paris, đêm 27 tháng 5 năm 1709..."` (ở `Script-80-canh-doi-thoai.md` v9.1) — *lưu ý khi review:* bản `Script-72-canh.md` mở bằng `"Vừng ơi, mở ra. Nhưng câu chuyện này, không có bản gốc."` (`AX-1` trong `Pilot-Brief`), còn bản `Script-80-canh-doi-thoai.md` lại mở bằng `"Paris, đêm 27 tháng 5 năm 1709."` (ngày này hiện **chưa có nguồn** trong repo, xem `PB-L3`). Cần owner chốt câu mở ở bước review script này.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi khẳng định lịch sử cần gắn mã bằng chứng [F-n]/[I-n]/[H-n]/[U-n] khớp 02_SOURCE_DOSSIER.md; hiện đánh dấu [CẦN NGUỒN / PB-L3] cho tới khi lập sổ nguồn. -->
<!-- RULE: CẤM BỊA THOẠI NGƯỜI THẬT [RED-03] (v9.1 đã bỏ thoại Galland & Diyab theo K2). -->

### Phân đoạn `SEQ-00`: Khung nguồn gốc Paris 1709 & Truyện mồ côi (`Cảnh 1–9`)

#### Cảnh `01` (`T001` · `38` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — ngày 27/5/1709 chưa có nguồn đã đọc trong repo]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Vào lời ngay giây đầu (Production-Standard §4.1: không để 2–3 s đầu im lặng) trên nền nhạc tự chế (`Ali-Baba-nhac-nen-goc.mp3`, ~10–15% cảm nhận thực tế).
- **Lời dẫn (Narration):**
  > [Narrator · `T001`] Paris, đêm 27 tháng 5 năm 1709. Một học giả ngoài sáu mươi đang ghi nhật ký bên ánh nến. Ông chưa biết trang giấy này sắp gắn với một trong những truyện nổi tiếng nhất thế giới. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `02` (`T002` · `33` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — chi tiết Hanna Diyab theo chân Paul Lucas từ Aleppo]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T002`] Người kể hôm ấy là Hanna Diyab, thanh niên Maronite từ Aleppo theo chân Paul Lucas sang Pháp. Khi ấy anh chưa có tên tuổi, chỉ có tài kể chuyện rất có duyên. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `03` (`T003–T005` · `52` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — tập 11 năm 1717, Galland mất hai năm trước]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).
- **Lời dẫn (Narration):**
  > [Narrator · `T003`] Tám năm sau, câu chuyện được in trong tập mười một bộ Nghìn lẻ một đêm bản tiếng Pháp. `[CẦN NGUỒN / PB-L3]`
  > [Narrator · `T004`] Câu chuyện đi vào sách, còn người kể chỉ còn được nhắc trong nhật ký của Galland. `[CẦN NGUỒN / PB-L3]`
  > [Narrator · `T005`] Galland đã mất hai năm trước khi sách in. Khâu quảng bá, đành nhờ hậu thế. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `04` (`T006` · `37` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — không bản thảo Ả Rập nào trước thế kỷ 18]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T006`] Nhưng có một chi tiết rất lạ: không bản thảo Ả Rập nào của Nghìn lẻ một đêm có trước thế kỷ mười tám chứa Ali Baba. Bản in cổ nhất của nó lại bằng tiếng Pháp. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `05` (`T007` · `33` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — khái niệm truyện mồ côi]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T007`] Những truyện như Aladdin và Ali Baba được gọi là truyện mồ côi: nổi tiếng khắp thế giới, mà không rõ cha mẹ là ai. Nghe hơi buồn, nhưng drama thì đầy đủ. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `06` (`T008` · `31` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T008`] Hai cuốn sách cũ nằm cạnh nhau trong im lặng, không cuốn nào chịu nhận mình là bản gốc. Ai là tác giả, lát nữa ta quay lại xử vụ này.

#### Cảnh `07` (`T009–T011` · `44` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).
- **Lời dẫn (Narration):**
  > [Narrator · `T009`] Trước hết cứ nghe truyện đã. Diyab kể, Galland ghi.
  > [Narrator · `T010`] Và truyện bắt đầu thế này: có một người đốn củi nghèo tên là Ali Baba.
  > [Narrator · `T011`] Một người tung hứng, một người bắt bóng, khán giả ba trăm năm sau vẫn đang ngồi xem.

#### Cảnh `08` (`T012–T013` · `35` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — Galland ghi tên người kể vào nhật ký]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).
- **Lời dẫn (Narration):**
  > [Narrator · `T012`] Chuyện này mang từ Aleppo sang, hay do chính Diyab dựng nên? Không ai còn hỏi được anh nữa. `[CẦN NGUỒN / PB-L3]`
  > [Narrator · `T013`] Điều chắc chắn chỉ là: Galland đã ghi tên người kể vào nhật ký của mình. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `09` (`T014` · `22` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc (Tờ 1: tranh sơn dầu tài liệu, màu trầm, không lộ mặt người thật; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T014`] Chiếc bút lông nằm trên trang giấy trắng. Câu hỏi để cuối video: rốt cuộc ai mới là người kể đầu tiên?

---

### Phân đoạn `SEQ-01`: Hai anh em & Hang kho báu (`Cảnh 10–25`)

#### Cảnh `10` (`T015` · `32` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T015`] Ở Ba Tư xưa, hai anh em hai số phận. Cassim nhà giàu cửa rộng, Ali Baba nhà nhỏ xíu. Cùng một gia đình, hai cuộc đời chẳng giống nhau chút nào.

#### Cảnh `11` (`T016` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T016`] Cassim cưới vợ giàu, giữ cửa hiệu, đếm tiền mỗi ngày. Cuộc sống của anh ta nhìn chung là ổn, chỉ có tính tham là chưa bao giờ được chữa.

#### Cảnh `12` (`T017` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T017`] Ali Baba thì nghèo, tài sản gồm ba con lừa và một tinh thần lao động rất bền. Mỗi sáng anh dắt lừa vào rừng đốn củi.

#### Cảnh `13` (`T018` · `22` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T018`] Trong rừng sâu, anh đốn củi như mọi ngày. Một ngày bình thường, cho đến khi nó không còn bình thường nữa.

#### Cảnh `14` (`T019` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T019`] Con đường rừng dẫn tới vách đá xa xa. Không khí bắt đầu có gì đó khác thường, như thể sắp có chuyện lớn xảy ra.

#### Cảnh `15` (`T020` · `22` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T020`] Nghe tiếng vó ngựa, Ali Baba leo tót lên cây nấp. Từ trên cao, anh sắp thấy điều không ai nên thấy.

#### Cảnh `16` (`T021` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T021`] Bốn mươi kỵ sĩ tràn vào khoảng trống. Bốn mươi người, không phải bốn, không phải mười bốn. Đếm kỹ nhé, lát nữa còn điểm danh.

#### Cảnh `17` (`T022–T024` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Narrator · `T022`] Tên cầm đầu đứng trước vách đá, hô một câu:
  > [Chief · `T023`] Vừng ơi, mở ra!
  > [Narrator · `T024`] Đá tách ra như một cánh cửa. Mật khẩu thời xưa đơn giản mà hiệu quả.

#### Cảnh `18` (`T025` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T025`] Cánh cửa đá mở, ánh vàng hắt ra từ trong hang. Đây không phải hang động bình thường, đây là két sắt của bốn mươi tên cướp.

#### Cảnh `19` (`T026` · `24` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T026`] Bên trong là vàng, bạc, lụa là chất cao như núi. Nhìn thôi đã thấy mùi tiền, và cả mùi nguy hiểm đi kèm.

#### Cảnh `20` (`T027` · `21` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T027`] Bọn cướp khuân bao tải vào hang, từng bao một. Làm ăn phi pháp nhưng quy trình thì rất bài bản.

#### Cảnh `21` (`T028–T030` · `29` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Narrator · `T028`] Bọn cướp ra khỏi hang, thủ lĩnh đếm đủ bốn mươi người, hô:
  > [Chief · `T029`] Vừng ơi, đóng lại!
  > [Narrator · `T030`] Cửa đá khép lại, rừng yên như chưa có gì xảy ra.

#### Cảnh `22` (`T031` · `22` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T031`] Ali Baba leo xuống, tiến lại gần vách đá. Tim đập thình thịch, nhưng cơ hội kiểu này không đến hai lần.

#### Cảnh `23` (`T032–T034` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Narrator · `T032`] Anh nhắc lại mật khẩu, giọng run run:
  > [Ali · `T033`] Vừng ơi, mở ra.
  > [Narrator · `T034`] Cửa mở. Khoảnh khắc này mà có nhạc nền thì chắc chắn là nhạc căng thẳng.

#### Cảnh `24` (`T035` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T035`] Trong hang, Ali Baba chỉ lấy vài bao tiền vàng, vừa đủ cho ba con lừa. Biết đủ là một kỹ năng sinh tồn rất quan trọng.

#### Cảnh `25` (`T036` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T036`] Chiều xuống, ba con lừa chở vàng về nhà. Ali Baba đi bên cạnh, cố tỏ ra bình thường như người vừa trúng số độc đắc.

---

### Phân đoạn `SEQ-02`: Đồng tiền vàng, Cassim & Cuộc trả thù đầu tiên (`Cảnh 26–44`)

#### Cảnh `26` (`T037–T039` · `46` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali, Wife) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Wife · `T037`] Vàng này ở đâu ra vậy? Anh vừa làm chuyện gì nguy hiểm phải không?
  > [Ali · `T038`] Anh chỉ lấy vài bao thôi. Hang của bốn mươi tên cướp, nhưng anh không tham.
  > [Wife · `T039`] Không tham là tốt. Nhưng bí mật này, hai ta phải giữ cho thật kín.

#### Cảnh `27` (`T040` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T040`] Đêm đó, vợ chồng Ali Baba đổ vàng ra sàn đếm dưới đèn dầu. Nhà nghèo bỗng có một buổi tối rất khác mọi buổi tối.

#### Cảnh `28` (`T041` · `26` tiếng · thời lượng chờ đo giọng `v9.1`) · `[TRUYỆN / PB-L4: bản kể phổ biến dùng 'cân', bản Galland dùng 'đồ đong']`
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T041`] Vợ Ali Baba sang nhà Cassim mượn cân. Vợ Cassim tò mò đến mức tự mình mở cuộc điều tra: nàng bôi mỡ dưới đĩa cân. `[CẦN QUYẾT / PB-L4]`

#### Cảnh `29` (`T042` · `29` tiếng · thời lượng chờ đo giọng `v9.1`) · `[TRUYỆN / PB-L4: bản kể phổ biến dùng 'cân', bản Galland dùng 'đồ đong']`
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T042`] Chiếc cân trả về, một đồng tiền vàng dính lại dưới đĩa. Một đồng thôi, nhưng đủ làm lộ cả kho báu. Đúng là họa từ chi tiết nhỏ. `[CẦN QUYẾT / PB-L4]`

#### Cảnh `30` (`T043` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T043`] Vợ Cassim nhìn đồng tiền, sững sờ. Nhà nghèo kia cân cái gì mà ra vàng? Câu hỏi này sắp gây ra rất nhiều chuyện.

#### Cảnh `31` (`T044–T045` · `34` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Cassim) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Cassim · `T044`] Nói thật đi. Số vàng ấy ở đâu ra? Không nói, ta báo quan.
  > [Narrator · `T045`] Cassim đến nhà em trai, mặt lạnh như đá. Anh em ruột, mà mở miệng ra là mùi tống tiền.

#### Cảnh `32` (`T046` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T046`] Ali Baba kể hết và đề nghị chia nửa kho báu. Anh hào phóng thật, hoặc chỉ muốn chuyện này kết thúc trong yên ổn.

#### Cảnh `33` (`T047` · `23` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T047`] Cassim lắc đầu, chỉ tay về phía rừng. Một nửa không đủ. Tham thì thâm, câu này ông bà nói cấm có sai.

#### Cảnh `34` (`T048–T050` · `42` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali, Cassim) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Cassim · `T048`] Chia nửa? Em đùa à? Kho báu ấy phải là của anh.
  > [Ali · `T049`] Anh trai, vàng nhiều đến đâu cũng không bằng mạng sống. Nghe em, lấy một nửa thôi.
  > [Cassim · `T050`] Không. Sáng mai anh tự đi. Mật khẩu là gì, nói lại xem.

#### Cảnh `35` (`T051` · `24` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T051`] Hôm sau Cassim dắt mười con la vào rừng. Mười con la, một tham vọng rất lớn, và một trí nhớ sắp phản chủ.

#### Cảnh `36` (`T052` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T052`] Cassim đứng trước vách đá, hô mật khẩu, cửa mở. Mọi thứ suôn sẻ đến mức anh ta quên mất mình đang bước vào hang của bốn mươi tên cướp.

#### Cảnh `37` (`T053` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T053`] Trong hang, anh ta chất vàng đầy bao, bao này nối bao khác. Nhìn vàng nhiều quá, não bắt đầu quên những thứ quan trọng.

#### Cảnh `38` (`T054–T055` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Cassim) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Cassim · `T054`] Lúa mì ơi, mở ra! Lúa mạch ơi, mở ra!
  > [Narrator · `T055`] Gọi đủ thứ ngũ cốc, trừ đúng câu Vừng ơi. Quên mật khẩu ngay trong két sắt.

#### Cảnh `39` (`T056` · `29` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.
- **Lời dẫn (Narration):**
  > [Narrator · `T056`] Anh ta hét vào vách đá đóng kín. Ngoài kia tiếng vó ngựa đến gần. Khán giả biết điều Cassim chưa biết: thời gian của anh ta đã hết.

#### Cảnh `40` (`T057` · `24` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.
- **Lời dẫn (Narration):**
  > [Narrator · `T057`] Bốn mươi tên cướp trở về hang, thủ lĩnh đứng trước cửa đá. Đêm nay, trong hang có một vị khách không được mời.

#### Cảnh `41` (`T058` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T058`] Hôm sau Ali Baba đến hang và thấy điều mình sợ nhất. Anh mang anh trai về nhà trong im lặng, phủ củi che kín trên lưng lừa.

#### Cảnh `42` (`T059` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T059`] Morgiana, người hầu gái nhà Cassim, phao tin chủ nhà ốm nặng rồi qua đời. Nàng xử lý khủng hoảng nhanh hơn cả người trong nhà.

#### Cảnh `43` (`T060` · `31` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T060`] Ali Baba bịt mắt ông thợ giày già Mustapha, dẫn đi trong đêm để khâu lại thi thể Cassim cho nguyên vẹn. Bí mật được giữ, không ai trong phố biết.

#### Cảnh `44` (`T061–T062` · `33` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali, Morgiana) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Morgiana · `T061`] Ông thợ giày, ông chỉ cần khâu lại cho nguyên vẹn. Việc còn lại, đừng hỏi.
  > [Ali · `T062`] Morgiana nói đúng. Xong việc, tôi đưa ông về tận nhà, mắt vẫn bịt như lúc đến.

---

### Phân đoạn `SEQ-03`: Dấu phấn trên cửa & Trí thông minh của Morgiana (`Cảnh 45–53`)

#### Cảnh `45` (`T063` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T063`] Bọn cướp vào hang và sững lại: thi thể Cassim đã biến mất. Có kẻ thứ hai biết mật khẩu, và kẻ đó rất cẩn thận.

#### Cảnh `46` (`T064` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T064`] Một tên cướp xuống phố hỏi thăm ông thợ giày. Hắn điều tra khá bài bản. Chỉ tiếc đối thủ phía bên kia là Morgiana.

#### Cảnh `47` (`T065` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T065`] Mustapha bị bịt mắt, lần lại con đường trong đêm ấy và dừng đúng trước một cánh cửa. Tên cướp nấp trong bóng tối, ghi nhớ ngôi nhà.

#### Cảnh `48` (`T066–T067` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Chief · `T066`] Đánh dấu cửa nhà nó. Đêm mai, cả bọn sẽ đến.
  > [Narrator · `T067`] Một dấu phấn nhỏ lên cánh cửa, một kế hoạch lớn. Tên cướp quay về báo tin.

#### Cảnh `49` (`T068` · `22` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T068`] Đêm đó Morgiana cúi xuống nhìn dấu phấn trên cửa, rồi ngẩng lên. Nàng hiểu ngay. Người tính không bằng Morgiana tính.

#### Cảnh `50` (`T069` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T069`] Nàng không xóa dấu. Nàng đánh dấu giống hệt lên mọi cánh cửa trong phố. Chơi vậy ai chơi lại, cả phố bỗng thành một bài toán đố.

#### Cảnh `51` (`T070` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T070`] Bọn cướp trở lại, đứng giữa phố đầy cửa giống nhau, ngơ ngác. Lần thứ hai chúng đánh dấu kín hơn, Morgiana vẫn nhân bản khắp phố.

#### Cảnh `52` (`T071` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T071`] Hai tên trinh sát lần lượt mất mạng vì thất bại. Cuối cùng tên cầm đầu tự đến, đứng trong bóng tối ghi nhớ từng chi tiết của ngôi nhà.

#### Cảnh `53` (`T072–T073` · `34` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Chief · `T072`] Hai lần đánh dấu, hai lần thất bại. Trong nhà đó có một cái đầu rất thông minh.
  > [Chief · `T073`] Lần này ta tự đi. Không dấu phấn nữa, ta ghi nhớ bằng chính mắt mình.

---

### Phân đoạn `SEQ-04`: Ba mươi tám chiếc chum dầu (`Cảnh 54–63`)

#### Cảnh `54` (`T074` · `33` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T074`] Vài ngày sau, một thương nhân dầu gõ cửa xin ngủ nhờ, theo sau là đoàn lừa chở ba mươi tám chum dầu. Khách này nhìn đâu cũng thấy dấu hiệu đáng ngờ.

#### Cảnh `55` (`T075` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T075`] Ali Baba hiếu khách, mở cổng đón vào, xếp chum dầu ngay ngắn trong sân. Anh không biết mình vừa mời cả một đội quân vào nhà.

#### Cảnh `56` (`T076` · `29` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T076`] Đêm xuống, ba mươi tám chum dầu xếp hàng trong sân dưới trăng. Nhìn thì yên bình, nhưng bên trong ba mươi bảy chum có người đang nín thở.

#### Cảnh `57` (`T077–T078` · `24` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Narrator · `T077`] Đêm khuya, đèn của Morgiana cạn dầu. Nàng ra sân lấy dầu, và nghe tiếng thì thầm từ một chum:
  > [Chief · `T078`] Đã đến lúc chưa?

#### Cảnh `58` (`T079–T080` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Morgiana) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Morgiana · `T079`] Chưa. Chờ thêm chút nữa.
  > [Narrator · `T080`] Nàng giả giọng tên cầm đầu, trả lời từng chum một. Ba mươi bảy chum, ba mươi bảy tiếng đáp.

#### Cảnh `59` (`T081` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T081`] Nàng vào bếp, đun sôi dầu lấy từ chum dầu thật duy nhất. Không hoảng, không gọi ai. Morgiana xử lý việc nhà theo cách rất riêng.

#### Cảnh `60` (`T082` · `28` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.
- **Lời dẫn (Narration):**
  > [Narrator · `T082`] Trong bóng tối, nàng rót dầu sôi vào từng chum một. Sân nhà yên tĩnh trở lại, như chưa từng có đội quân nào ẩn nấp ở đây.

#### Cảnh `61` (`T083` · `23` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T083`] Nửa đêm, tên cầm đầu ra sân làm hiệu, không một tiếng đáp. Hắn hiểu ra, và trèo tường trốn mất trong đêm.

#### Cảnh `62` (`T084` · `29` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T084`] Sáng hôm sau, Ali Baba ra sân, Morgiana kể lại mọi chuyện. Ba mươi bảy tên cướp đã chết ngay trong những chiếc chum chúng dùng để ẩn nấp.

#### Cảnh `63` (`T085–T086` · `31` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali, Morgiana) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Ali · `T085`] Morgiana, nàng cứu cả nhà này. Từ hôm nay nàng là người tự do.
  > [Morgiana · `T086`] Chủ nhà đừng cảm ơn tôi. Chỉ cần nhớ: tên cầm đầu vẫn còn sống ngoài kia.

---

### Phân đoạn `SEQ-05`: Thương nhân vải, Bữa tối & Điệu múa dao găm (`Cảnh 64–76`)

#### Cảnh `64` (`T087` · `29` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T087`] Ali Baba trả tự do cho Morgiana ngay hôm ấy. Nhưng tên cầm đầu còn sống, và hắn cải trang thành thương nhân vải, mở cửa hiệu trong chợ.

#### Cảnh `65` (`T088` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T088`] Hắn kết bạn với con trai Ali Baba, tặng quà, mời ăn. Từ kẻ thù thành bạn thân, hắn diễn còn thật hơn cả người thật.

#### Cảnh `66` (`T089` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T089`] Cuối cùng hắn được mời về nhà Ali Baba ăn tối. Hắn bước qua cổng, mỉm cười. Hắn đã chờ ngày này rất lâu rồi.

#### Cảnh `67` (`T090–T091` · `32` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Chief, Son) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Son · `T090`] Thương nhân, vải của ông đẹp thật. Cha tôi mà thấy chắc sẽ thích.
  > [Chief · `T091`] Vậy mời ta về nhà cậu ăn tối đi. Ta cũng muốn gặp người cha hào phóng ấy.

#### Cảnh `68` (`T092` · `24` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T092`] Bữa tối diễn ra dưới ánh nến, khách quý ngồi giữa nhà. Không khí ấm cúng, trừ một người đang tính chuyện trả thù.

#### Cảnh `69` (`T093–T095` · `41` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Morgiana) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Narrator · `T093`] Morgiana nhìn vị khách từ cửa, nhận ra ngay, và thấy con dao găm giấu trong áo hắn.
  > [Morgiana · `T094`] Thưa chủ nhà, cho tôi múa một điệu mua vui cho khách.
  > [Narrator · `T095`] Im lặng của Morgiana thường báo hiệu sắp có biến lớn.

#### Cảnh `70` (`T096` · `25` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.
- **Lời dẫn (Narration):**
  > [Narrator · `T096`] Nàng xin múa một điệu múa dao găm mua vui cho khách. Điệu múa đẹp, dao sáng loáng, và càng lúc càng gần vị khách.

#### Cảnh `71` (`T097` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.
- **Lời dẫn (Narration):**
  > [Narrator · `T097`] Điệu múa lên đến cao trào, vị khách giật mình lùi lại. Tiếng vỗ tay chưa dứt thì câu chuyện bốn mươi tên cướp đã kết thúc tại bàn ăn.

#### Cảnh `72` (`T098` · `30` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T098`] Cả nhà sững sờ, Ali Baba giận dữ vì tưởng nàng giết khách vô tội. Morgiana mở áo kẻ chết, chỉ con dao giấu trong đó. Mọi chuyện sáng tỏ.

#### Cảnh `73` (`T099` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T099`] Từ đó gia đình sống yên ổn. Người cứu cả nhà hết lần này đến lần khác cuối cùng cũng được sống cuộc đời của chính mình.

#### Cảnh `74` (`T100–T102` · `32` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ"). Cảnh đối thoại (Ali, Morgiana) — cần ô hình riêng theo Production-Standard §7.1 (lưu ý bộ prompt cũ có 72 ô, cần rà ghép 80 cảnh ở Tầng 6).
- **Tín hiệu âm thanh (Audio Cue):** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.
- **Lời dẫn (Narration):**
  > [Ali · `T100`] Morgiana, sao nàng ra tay với khách của ta?
  > [Morgiana · `T101`] Nhìn con dao giấu trong áo hắn đi, rồi hãy trách tôi.
  > [Ali · `T102`] Trời ơi. Nàng lại cứu cả nhà này một lần nữa.

#### Cảnh `75` (`T103` · `26` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T103`] Morgiana được gả cho con trai Ali Baba, tiệc cưới ấm cúng trong sân nhà. Từ người hầu thành người nhà, cái kết rất có hậu.

#### Cảnh `76` (`T104` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Tranh sơn dầu tài liệu (tờ ghép 8 cảnh, màu trầm, không dấu hiệu thiếu nhi, bạo lực chỉ kể không tả đồ họa; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T104`] Bí mật hang đá được giữ kín trong gia đình. Cánh cửa đá vẫn nằm im trong rừng, chờ một mật khẩu không ai còn dùng nữa.

---

### Phân đoạn `SEQ-06`: Quay lại Paris, Bản Bodleian 1910 & Câu hỏi tác giả (`Cảnh 77–80`)

#### Cảnh `77` (`T105` · `27` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc kết (Tờ 9 ô 5–8: thư viện cổ, bản thảo Pháp–Ả Rập, ghế người kể trống; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T105`] Quay lại Paris và câu hỏi tác giả. Trong thư viện cổ, bản thảo Pháp và Ả Rập nằm cạnh nhau, vẫn chưa ai chịu nhường ai.

#### Cảnh `78` (`T106` · `29` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — Duncan Macdonald công bố bản thảo 1910 ở Oxford]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc kết (Tờ 9 ô 5–8: thư viện cổ, bản thảo Pháp–Ả Rập, ghế người kể trống; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T106`] Năm 1910, Duncan Macdonald công bố một bản thảo tiếng Ả Rập ở Oxford. Tưởng như bản gốc cuối cùng đã xuất hiện sau hai trăm năm chờ đợi. `[CẦN NGUỒN / PB-L3]`

#### Cảnh `79` (`T107` · `37` tiếng · thời lượng chờ đo giọng `v9.1`) · [CẦN NGUỒN / PB-L3 — Muhsin Mahdi & bản dịch ngược Jean Varsy thế kỷ 19]
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc kết (Tờ 9 ô 5–8: thư viện cổ, bản thảo Pháp–Ả Rập, ghế người kể trống; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.
- **Lời dẫn (Narration):**
  > [Narrator · `T107`] Nhưng Muhsin Mahdi chứng minh đó là bản Jean Varsy dịch ngược từ tiếng Pháp của Galland ở thế kỷ mười chín. Vậy ai là tác giả: Galland, Diyab, hay những người kể vô danh trước đó? `[CẦN NGUỒN / PB-L3]`

#### Cảnh `80` (`T108` · `31` tiếng · thời lượng chờ đo giọng `v9.1`)
- **Tín hiệu hình ảnh (Visual Cue):** Khung nguồn gốc kết (Tờ 9 ô 5–8: thư viện cổ, bản thảo Pháp–Ả Rập, ghế người kể trống; gắn chú thích "Minh họa do AI vẽ").
- **Tín hiệu âm thanh (Audio Cue):** Hạ nhạc kết và chuyển sang màn cuối ghi công & nguồn theo `Production-Standard §8` (bản `v15` chưa có màn cuối này).
- **Lời dẫn (Narration):**
  > [Narrator · `T108`] Chiếc ghế người kể chuyện trống không bên ngọn đèn, trời vừa sáng. Có bao nhiêu truyện nổi tiếng đang mang tên người ghi chép, thay vì người kể đầu tiên?

---

**Bàn giao phần kết và nguồn (`Production-Standard §8`):**
- Màn cuối phải ghi công đúng người/AI và liệt kê danh sách nguồn đã đọc thật (không ghi phần AI làm là của owner; nếu dùng giọng thư viện Muse ghi đúng `"giọng tổng hợp (thư viện Muse)"`).
- Hiện **chưa có bảng nguồn riêng cho Ali Baba (`PB-L3` / `H-4`)**, nên phần nguồn trên màn cuối và mô tả video tạm để trống chờ rà nguồn trước khi dựng `v16`.

---

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`)

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu và chỉ rõ Beat/Câu cho mọi giả định hoặc sai lệch thời lượng/chứng cứ phát hiện được. -->

| Mã `AA-nn` | Vị trí (`Cảnh / Câu`) | Phát hiện giả định / Lỗ hổng chứng cứ | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-11` / `PB-L3` | `Cảnh 1` (`T001`) | Khẳng định ngày `"27 tháng 5 năm 1709"` cho Ali Baba, nhưng nguồn đã đọc trong repo (`SRC-562`) chỉ ghi gặp Diyab `25/3/1709` và nghe Aladdin `8/5/1709`, chưa đọc nguồn xác nhận ngày `27/5/1709` của Ali Baba. | `High` | **Bắt buộc xác minh (`H-4` / Tầng 2)** trước khi khóa kịch bản; sửa ngày hoặc gắn nguồn sơ cấp/thứ cấp đã đọc. |
| `AA-11` / `PB-L3` | `Cảnh 2–5, 8, 78–79` | Chưa lập `02_SOURCE_DOSSIER.md` với mã `F-n / I-n / H-n / SRC-n` cho các dữ kiện: bản in 1717 tập 11, Galland mất trước 2 năm, Macdonald 1910 Bodleian/Oxford, Muhsin Mahdi & Jean Varsy. | `High` | Lập sổ nguồn `PB-L3` (`H-4`) và gắn mã `[F-n]` / `[I-n]` / `[H-n]` vào từng câu tương ứng ở lượt sửa script tiếp theo. |
| `AA-01` | `Cảnh 2` (`T002`) | Nhắc `"Maronite"` và `"Paul Lucas"` mà không định vị ngắn (khán giả Việt phổ thông có thể không biết Maronite là cộng đồng Kitô giáo ở Levant hay Paul Lucas là nhà du hành Pháp). | `Medium` | Cân nhắc thêm 3–5 tiếng định vị ngắn (`"người Kitô giáo ở Syria"`, `"nhà du hành Pháp Paul Lucas"`) nếu không làm nặng nhịp mở. |
| `AA-09` / `PB-L1` | `Cảnh 1` (`T001`) vs `Pilot-Brief` | `Pilot-Brief AX-1` ghi hook là `"Vừng ơi, mở ra. Nhưng câu chuyện này, không có bản gốc."`, còn bản `Script-80-canh-doi-thoai.md` `v9.1` lại mở bằng `"Paris, đêm 27 tháng 5 năm 1709..."`. | `Medium` | Chốt lại câu hook mở đầu chuẩn khi owner review script; đảm bảo khớp cả `AX-1` lẫn `Production-Standard §4.1`. |
| `AA-12` / `PB-L4` | `Cảnh 28–29` (`T037–T038`) | Bản phổ biến dùng `"cân"` (bản Galland gốc là `"đồ đong"` — `Production-Notes.md`); hiện thoại theo `"cân"` cho khớp tranh nhưng chưa có chú thích ngắn cho người xem kỹ tính. | `Low` | Giữ `"cân"` theo hình vẽ hoặc thêm 1 ghi chú gọn ở màn nguồn / mô tả video. |
| `AA-09` / `AA-21` | `Cảnh 58 vs 64`, `62 vs 69–70`, `65 vs 72`, `66 vs 73` | Do ghép thêm các cảnh đối thoại (`v9`) vào giữa khung `72` cảnh cũ, có hiện tượng **lặp thông tin giữa cảnh thoại và cảnh kể ngay trước/sau**: ví dụ `Cảnh 63` Ali Baba vừa tuyên bố trả tự do cho Morgiana, ngay `Cảnh 64` Narrator lại kể `"Ali Baba trả tự do cho Morgiana ngay hôm ấy"`; `Cảnh 69` Morgiana vừa nói `"cho tôi múa một điệu mua vui"`, `Cảnh 70` lại kể `"Nàng xin múa một điệu múa dao găm"`; `Cảnh 72` Narrator đã kể `"Morgiana mở áo kẻ chết, chỉ con dao"`, `Cảnh 74` thoại lại lặp lại `"Nhìn con dao giấu trong áo hắn đi"`. | `High` | **Phát hiện quan trọng khi review từ script:** cần rà gọt các cặp trùng lặp giữa cảnh thoại mới (`63, 69, 74`) và cảnh kể cũ (`64, 70, 72, 73`) trong lượt Pass C mới. |
| `AA-23` | Toàn bài (`Cảnh 1–80`) | `80` cảnh trong kịch bản vs `72` ô tranh trong `Image-Prompts-9-to-ghep.md` (9 tờ × 8 ô); chưa có thời lượng đo thật sau sửa `v9.1`. | `High` | Khớp lại danh sách cảnh/ô hình (`80` cảnh = `10` tờ theo `Production-Standard §1.2`) hoặc ghép cặp cảnh thoại vào khung phù hợp, rồi đo thời lượng thật khi dựng `v16`. |

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc liên tục `T001..T108`):** Mạch truyện hấp dẫn, có chất kể chuyện duyên dáng, gần gũi người nghe Việt (`Cảnh 15, 23, 38, 46, 58`), giọng đối thoại nhân vật tự nhiên. Tuy nhiên khi đọc liền từ `Cảnh 58` đến `Cảnh 75`, lộ rõ **4 điểm trùng nhịp kể–thoại** do chèn cảnh đối thoại vào giữa kịch bản kể sẵn (`63→64`, `69→70`, `72→74`, `73→75`). Ngoài ra, `Cảnh 3` có `3` câu Narrator liên tiếp thay cho thoại cũ (`T003–T005`) đọc hơi rời nhịp nhẹ so với `Cảnh 1–2`.
- **Expressive Read (khả năng diễn xuất của câu chữ trước tag):** Phần lớn lời kể và thoại ngắn (`Chief`, `Cassim`, `Morgiana`, `Ali`) tạo được cao độ, nhịp nhấn rõ ràng mà không cần lạm dụng từ cảm thán. Điểm cần trau chuốt khi review là các cụm lặp motif `"câu đùa chốt cuối cảnh"` và vài chỗ trùng ý ở hồi cuối.

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể | Trạng thái |
| :--- | :--- | :--- | :---: |
| 1. Narrative Connectivity | Khung đầu (`1–9`) và kết (`77–80`) bọc được mạch truyện chính (`10–76`). | Sửa 4 cặp trùng thoại–kể (`63/64`, `69/70`, `72/74`, `73/75`) và nối mượt `Cảnh 3` (`T003–T005`), `Cảnh 8` (`T011–T012`) sau khi bỏ thoại Galland/Diyab. | [ ] |
| 2. Natural Spoken Language | Văn nói tiếng Việt tự nhiên, nhịp ngắn dễ nghe (`Cảnh 12, 23, 35`). | Một số cụm chuyển ở cảnh mở (`"đang ghi nhật ký bên ánh nến"`, `"Khâu quảng bá, đành nhờ hậu thế"`) có thể cân nhắc độ nghiêm túc/hài theo gu của owner. | [ ] |
| 3. Narrator Personality | Rõ chất người kể chuyện có duyên, hơi dí dỏm kiểu kể chuyện đêm khuya người lớn. | Giữ tiết chế để không trượt sang hài lố ở phần nguồn gốc (`Cảnh 3`: `"Khâu quảng bá, đành nhờ hậu thế"` hơi đùa trên việc Galland qua đời — nên xem lại). | [ ] |
| 4. Emotional Range | Chuyển tông tốt từ tò mò (`1–9`) → phiêu lưu (`15–24`) → tham lam (`31–40`) → mưu trí (`45–63`) → kịch tính (`68–74`) → lắng lại (`77–80`). | Dọn trùng ở `63–75` sẽ giúp cao trào điệu múa dao găm đi thẳng vào đoạn kết không bị khựng. | [ ] |
| 5. Entertainment Value | Câu chuyện giữ nhịp tốt suốt ~12 phút, thoại nhân vật làm sống hẳn cảnh hang đá, chia vàng, chum dầu. | Rà lại mở đầu `Cảnh 1` (`"Paris, đêm 27/5/1709"` vs `"Vừng ơi, mở ra. Nhưng câu chuyện này, không có bản gốc."`) để chốt hook mạnh nhất ngay giây đầu. | [ ] |
| 6. Humor & Wit Opportunities | Có duyên ở `Cảnh 16, 19, 38, 50`; không có nội dung phản cảm. | Giữ tỷ lệ câu đùa vừa phải theo `Production-Standard §2.5` (~50% cảnh kết gợi hình/gợi ý); tránh đùa vào cảnh tang ma/chết chóc (`Cảnh 3` hoặc `Cảnh 40–41`). | [ ] |
| 7. Setup, Payoff & Callback | Mở đầu hỏi ai kể đầu tiên (`Cảnh 6, 9`) → quay lại ở `Cảnh 77–80` (`Macdonald 1910`, `Varsy`, ghế trống). | Nếu giữ hook `"Vừng ơi, mở ra..."` ở cảnh 1 sẽ callback cực khít với `Cảnh 76` (`"chờ một mật khẩu không ai còn dùng nữa"`) và `Cảnh 80`. | [ ] |
| 8. Performability | `108` dòng ngắn gọn, phân vai rõ ràng (`7` vai). | Kiểm phát âm `Antoine Galland`, `Hanna Diyab`, `Paul Lucas`, `Maronite`, `Aleppo`, `Ali Baba`, `Cassim`, `Morgiana`, `Mustapha`, `Duncan Macdonald`, `Bodleian/Oxford`, `Muhsin Mahdi`, `Jean Varsy`. | [ ] |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái hiện tại: `🟡 Draft` — mới chuyển nguyên văn `Script-80-canh-doi-thoai.md` `v9.1` sang định dạng Tầng 5 để owner review và xử lý lỗ hổng nguồn/trùng cảnh.*

- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đã ghi lịch sử từ `Script-15min` đến `v9.1`; cần ghi lượt Pass C mới sau khi owner review xong bản này.
- [ ] `[QG5-CRIT-2]` Chưa đo thời lượng giọng thật trên bản `v9.1` (bản cũ `v15` là `739 s` không áp dụng cho cảnh `3, 7, 8` đã sửa); chưa có Tầng 4 `04_STORY_ARCHITECTURE.md`.
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): **Chưa đạt** — toàn bộ dữ kiện lịch sử (`Cảnh 1–5, 8, 78–79`) đang gắn `[CẦN NGUỒN / PB-L3]`, cần lập bảng nguồn riêng (`H-4`) và kiểm lại ngày `27/5/1709`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Đã loại bỏ thoại bịa của người thật (`Galland`, `Diyab`) ở bản `v9.1` (`K2`, `PB-L11`); phần thoại nhân vật hư cấu trong truyện truyền miệng giữ đúng khung truyện cổ.
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập từ điển phát âm trong `05b §2`; chưa kiểm nghe từng tên riêng trên bộ giọng cuối.
- [ ] `[QG5-CRIT-6]` Mở bài đang có độ vênh giữa `Pilot-Brief AX-1` (`"Vừng ơi, mở ra..."`) và `v9.1` (`"Paris, đêm 27/5/1709..."`); chờ owner chốt khi review script.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): `108` dòng thoại `T001..T108` trong `05` khớp 1:1 với `05b §3b` và `§4` (`AA-22`), `0` thẻ nội bộ lọt vào văn bản TTS.
- [ ] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Màn cuối `Production-Standard §8` và bảng nguồn mô tả video chưa lập vì còn thiếu bảng nguồn `PB-L3` (`H-4`).
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`, Pass C): Cần xử lý 4 cặp cảnh lặp thoại–kể (`63/64`, `69/70`, `72/74`, `73/75`) và kiểm nhịp câu đùa ở cảnh 3.
- [ ] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Đã ghi nhận đủ phát hiện ở `§2b`, gồm 4 mục `High` (`PB-L3` ngày `27/5/1709`, thiếu `02_SOURCE_DOSSIER.md`, lặp `63–75`, lệch `80` cảnh vs `72` ô hình).
- [ ] `[QG5-CRIT-11]` (`Cold/Expressive Read` & `8` Chiều Nghệ thuật · `D-218`): Đã chạy đọc kiểm & lập bảng 8 chiều ở `§2c`; chờ owner duyệt sửa.
