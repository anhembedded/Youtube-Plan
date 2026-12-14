# 04 — Cấu trúc Chuyện kể (Story Architecture — Bản ngắn 9:16)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained — Funnel Short (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia` · [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md))
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.2 (Option 3B: H-21, HG-1 LOCKED)` · `LAST_VALIDATED: 2026-12-14` (`Revalidated v1.1`) · `REVALIDATION_REQUIRED: No`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->
- **Revision v1.1 — Standalone Discovery Short (`🟢 PASS — Revalidated 2026-12-14`):** Tích hợp bản chỉnh sửa của Owner (`v1.1` tối ưu hook/payoff, giảm số liệu, tách rạch ròi lý do rời sân khấu khỏi dáng cong thân máy) và tái đối chiếu toàn bộ với [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) (`v1.2`, Option `3B: H-21`), [`../long/04_STORY_ARCHITECTURE.md`](../long/04_STORY_ARCHITECTURE.md) (`v1.1`), [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`F-01..03`, `I-01`) và [`assets/MANIFEST.md`](../assets/MANIFEST.md).

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất (`4` Pha Tuyến tính Sắc bén — Phương án `3B: H-21 Shawnee`):**
  1. `PHASE-01` (**Shape Hook**, `0:00–0:08`): Cho thấy `Flying Banana` ngay `0–3 s`. Tò mò về chiếc trực thăng lạ từng đến Việt Nam trước hình ảnh Huey quen thuộc, và vì sao nó rời sân khấu sớm. Không đặt câu hỏi về nguyên nhân thân cong nếu nguồn không trả lời.
  2. `PHASE-02` (**The 1961 Arrival**, `0:08–0:21`): Gọi tên `H-21` và mốc Sài Gòn tháng `12/1961`; một chi tiết hai cánh quạt để nhận diện. Không đọc tên đại đội, tốc độ, tải trọng.
  3. `PHASE-03` (**The Heat & Piston Wall**, `0:21–0:36`): Một phát hiện lịch sử dễ hiểu: giới hạn của thế hệ piston trong môi trường nhiệt đới, đối chiếu sự chuyển sang tua-bin; không coi đây là nguyên nhân thân cong hoặc nguyên nhân duy nhất rút máy bay.
  4. `PHASE-04` (**Retirement & Long-Form Bridge**, `0:36–0:56`): Khép câu chuyện `H-21` bằng mốc tháng `6/1964` theo `F-01`. Sau payoff mới gợi hành trình rộng hơn trong tập dài; `5 s` tail sạch.
  - *So sánh phương án bị loại:* Hướng `UH-1D 184 lb` cũ nặng con số so sánh cho người xem lướt `9:16`; hướng `CH-54` đã được Owner đặt lại so sánh với `H-21` và chính thức chọn **`3B: H-21 Shawnee`** ([`SRC-607`](../../../Sources.md)) để vừa có hình dáng *"chuối bay"* bắt mắt ngay trên feed, vừa là cửa mở tự nhiên dẫn sang toàn bộ thế hệ máy bay trong tập dài.
- **Dấu ấn cấu trúc:** Một vật thể lạ mắt $\rightarrow$ một câu chuyện lịch sử có mở/kết $\rightarrow$ một phát hiện dễ nhớ $\rightarrow$ lời mời xem tiếp tùy chọn. Hook hứa câu chuyện `H-21` đến và rời sân khấu; không hứa giải thích hình dạng thân cong rồi trả lời bằng khí hậu. Short phải đáng xem độc lập, ngay cả khi người xem không click Long.
- **Thời lượng (`D-088` & `03_STYLE_GUIDE.md`):** Giữ mốc tham chiếu **`0:56`** (`51 s` nội dung + `5 s` tail) trong dải `50–60 s` đã duyệt. Không kéo dài lời dẫn cho đủ thời lượng; kiểm khả năng đọc và nhịp feed ở bản dựng.
- **Phạm vi được phép (`HG-1 LOCKED` — `short/03 v1.2` & `D-217`):** `VA-01`, `VF-01`, `VF-03`, `VF-04`, `VA-12`, `VA-17` với ghi công và ngữ cảnh đúng manifest; `0 T7`, `0 T8`, đồ họa trang trí UI ([`D-217`](../../../../../Decisions/D-217_all-projects-ai-generated-ui-and-decorative-graphics.md)). Chủ động rà `AO-01 LC-47746a` và lựa chọn phim `H-21` đúng mẫu/đã kiểm quyền trước khi khóa storyboard. Không chờ vô thời hạn, không gán footage Huey cho `H-21`. Giữ `[BAN-06]` và không skeletal animation.

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :---: | :--- | :--- |
| **`PHASE-01`** *(Visual Oddity Hook)* | `0:00 – 0:08` (`8 s`) | Nhìn thấy `H-21` và muốn biết câu chuyện của chiếc `Flying Banana`. | `VA-01` lớn, đúng tỷ lệ/safe zone; `VF-01` đối chiếu Huey có nhãn khi cần. Hook không đợi đủ `8 s`. |
| **`PHASE-02`** *(The 1961 Arrival)* | `0:08 – 0:21` (`13 s`) | Biết tên `H-21` và mốc đến Sài Gòn tháng `12/1961` (`F-01`). | `VA-01` năm `1963` có nhãn rõ, không gán là cảnh cập cảng; kiểm `AO-01`. |
| **`PHASE-03`** *(Heat & Piston Wall)* | `0:21 – 0:36` (`15 s`) | Hiểu giới hạn thế hệ piston và chuyển sang tua-bin ở cấp lịch sử (`F-01..03`). | Giữ nhận diện `H-21` trước khi chuyển `VF-03` Huey; đồ họa ngắn, không bảng thông số. |
| **`PHASE-04`** *(Exit & Long-Form Bridge)* | `0:36 – 0:56` (`20 s`, gồm `5 s` tail) | Câu chuyện `H-21` đã hoàn tất ở tháng `6/1964`; mở tò mò về thế giới trực thăng khác. | `VF-04`, `VA-12`, `VA-17` chỉ làm teaser sau payoff, không làm ảnh `H-21`. Tail `5 s`, title Long và nguồn sạch. |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp (`Loop State`) | Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) | Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6/T8`) |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **`B01`** | `PHASE-01` | `0:00 - 0:08 (8s)` `VO[en; non_vo=1s; available=7s; rate=165 words/min; basis=effective; capacity=19 words; draft=16 words]` | `Flying Banana` là chủ thể ngay lập tức. Gọi tên `H-21` hoặc biệt danh sớm; mở câu chuyện chiếc trực thăng lạ từng xuất hiện ở Việt Nam và vì sao nó không ở lại lâu. Không lặp hai câu hỏi. | Stop-scroll — nhận diện và tò mò tự nhiên | `N/A` | `F-01`, `I-01` | `VA-01` (`T1`, `1963`, giữ tỷ lệ và safe zone); `VF-01` chỉ là tương phản Huey, nhãn rõ (ghi công NARA `127-R-4819`). |
| **`B02`** | `PHASE-02` | `0:08 - 0:21 (13s)` `VO[en; non_vo=2s; available=11s; rate=165 words/min; basis=effective; capacity=30 words; draft=27 words]` | Mốc tháng `12/1961` tại Sài Gòn theo `F-01`; một chi tiết hai cánh quạt giúp nhận diện. Bỏ tốc độ, số lính và tên đơn vị khỏi lời bắt buộc. | Context — câu chuyện thật thay vì trivia rời | `N/A` | `F-01` (`SRC-563` tr. `13–14, 270`) | `VA-01` ghi rõ `1963`, nhãn mốc `1961` tách riêng; kiểm `AO-01 LC-47746a`, không giả ảnh cập cảng. |
| **`B03`** | `PHASE-03` | `0:21 - 0:36 (15s)` `VO[en; non_vo=2s; available=13s; rate=165 words/min; basis=effective; capacity=36 words; draft=32 words]` | Nêu giới hạn lịch sử của thế hệ piston trong môi trường nhiệt đới rồi đối chiếu chuyển sang động cơ tua-bin. Không đọc tỷ lệ công suất, không ngụ ý khí hậu tạo ra thân cong hoặc giải thích duy nhất việc `H-21` rút khỏi tác chiến. | Discovery — một phát hiện rõ ràng, không bài giảng | `N/A` | `F-02`, `F-03` (`SRC-592`, `SRC-604` tr. `68`), `F-01` (bối cảnh `H-21`) | `H-21` `VA-01` hoặc clip `AO-01` đã kiểm; sau đó `VF-03` (Huey) với nhãn chuyển thế hệ, UI nhẹ (`D-217`). |
| **`B04`** | `PHASE-04` | `0:36 - 0:51 (15s)` `VO[en; non_vo=2s; available=13s; rate=165 words/min; basis=effective; capacity=36 words; draft=33 words]` | Khép mốc `H-21` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam tính đến tháng `6/1964`. Dành nhịp cho payoff; chỉ sau đó gợi các hình dáng và câu chuyện khác ở Long. Không giữ đáp án để buộc click. | Resolution trước, curiosity mới sau | `N/A` | `F-01`, `I-01` | `VA-01` callback; `VF-04` (`CH-47`), `VA-12` (Cobra), `VA-17` (Skycrane) teaser đúng mẫu; không flash liên tục. |
| **`B05`** | `PHASE-04` *(Tail)* | `0:51 - 0:56 (5s)` `VO=N/A` *(Thẻ dẫn tập dài + nguồn)* | Giữ khung hình sạch với thẻ tiêu đề *The Helicopters of the Vietnam War Explained* và nhãn nguồn ngắn gọn, không đọc thêm lời thoại chồng cuối clip. | Chốt đường dẫn `D-088` sạch trên feed Shorts/Reels | `N/A` | `SRC-563`, `592`, `604`, `605` | Thẻ cầu nối `03 Editorial UI` (`D-217`, chuẩn vùng an toàn `9:16`, chừa lề phải `>= 15%` & đáy `>= 28%`). |

- **Tốc độ tham chiếu:** Tiếng Anh (`en`, giọng *Chuck Miller* bản ngắn tự nhiên, không tăng tốc giả tạo): **`rate=165 words/min`**, đơn vị `words`, cơ sở **`effective`** (đúng dải `160–180 WPM` cho Short `9:16` tại `03_STYLE_GUIDE.md` §4.2).
- **Cách tính:** `available = duration_s - non_vo`; `capacity = round(available * 165 / 60)` theo beat (làm tròn nửa lên). `56 s` tổng, `available = 44 s`, trần cộng từng beat `121` từ, draft `108` từ. Không tăng tốc giả tạo hoặc bắt buộc lấp đầy trần.

---

## 3. Kiểm tra tiến triển & cổng QG-4

- **Bàn giao:**
  - **Cho Tầng 5 (`write-script`):** `B01..B04` khoảng `108` từ, `B05` không lời. Giữ `H-21 Flying Banana`, mốc `December 1961` và `June 1964` theo `F-01`. Hook và payoff cùng một câu chuyện, không đẩy đáp án sang Long. Giọng Chuck Miller, tiếng Anh tự nhiên, dí dỏm nhẹ với biệt danh; không mã hiệu dày, không chi tiết vận hành `[BAN-06]`. CTA nhẹ sau khi đã trả lời; đúng title Long đã khóa.
  - **Cho Tầng 6 (`write-storyboard`):** Giữ safe zone `top >= 230 px`, `bottom <= 1382 px`, `right <= 918 px`, `source-tag y = 238 px` theo upstream; kiểm trên preview thực tế. Giữ tỷ lệ gốc và tắt âm gốc `VF-01,03,04`, ghi công NARA và nguồn theo manifest. Chủ động rà `AO-01` và phim đúng mẫu đã kiểm quyền trước khóa storyboard; nếu không có, dùng `VA-01` với bố cục editorial mạnh, không giả chuyển động rotor. UI tạo sinh chỉ trang trí trong `D-217`; không skeletal animation. Nhạc khám phá ngắn, không giả âm lịch sử. Tail `5 s` giữ title Long sạch.
- **Kết luận:** **`🟢 PASS` `QG-4`** (`v1.1` đã tái kiểm toàn diện ngày `2026-12-14`) cho `short/en`, Option **`3B: H-21 Shawnee`**. Khớp hoàn toàn [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) (`v1.2`), [`../long/04_STORY_ARCHITECTURE.md`](../long/04_STORY_ARCHITECTURE.md) (`v1.1`), [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`QG-2 PASS`) và [`assets/MANIFEST.md`](../assets/MANIFEST.md); ghi cùng trạng thái tại [`../TRACKING.md`](../TRACKING.md) và mở **Tầng 5 (`write-script`)**.

| Mã | Kết quả & dẫn chứng (`Revalidated v1.1 — 2026-12-14`) |
| :--- | :--- |
| `[QG4-CRIT-1]` | **🟢 PASS** — Triển khai `4` pha gọn sắc của Option `3B`, hook đúng `Flying Banana` ngay `0–3 s` và khép độc lập trước khi gợi bản dài (`D-088`). |
| `[QG4-CRIT-2]` | **🟢 PASS** — Đủ `8` cột cho `5` beat (`B01..B05`); kiểm toán học `56 s` (`available = 44 s`, trần cộng từng beat `121` từ, dự thảo `108` từ @ `165 words/min` `effective`) khớp `100%`. |
| `[QG4-CRIT-3]` | **🟢 PASS** — Đối soát trực tiếp `F-01..03`, `I-01` và tư liệu `VA-01` (`1963`), `VF-01,03,04`, `VA-12,17`; tách rõ năm chụp `1963` khỏi mốc đến `1961`, giữ `AO-01` rà bổ sung Tầng 6. |
| `[QG4-CRIT-4]` | **🟢 PASS** — Tuân thủ `HG-1 LOCKED` (`Option 3B`), giữ ranh giới bằng chứng tuyệt đối không suy diễn nguyên nhân thân cong và không đưa thao tác kỹ thuật (`[BAN-06]`). |
| `[QG4-CRIT-5]` | **🟢 PASS** — Tuân thủ `[RULE-04-SEPARATION]`: `0` lời thoại kịch bản và `0` danh sách cảnh/góc máy trong Architecture. |
| `[QG4-CRIT-6]` | **🟢 PASS** — Giữ lý do chọn `3B`, bàn giao `write-script` / `write-storyboard` và đồng bộ `100%` với `long/04 v1.1` & `short/03 v1.2`. |
