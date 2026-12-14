# 04 — Cấu trúc Chuyện kể (Story Architecture — Bản ngắn 9:16)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained — Funnel Short (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia` · [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md))
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.2 (Option 3B: H-21, HG-1 LOCKED)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất (`4` Pha Tuyến tính Sắc bén — Phương án `3B: H-21 Shawnee`):**
  1. `PHASE-01` (**Shape Hook**, `0:00–0:08`): Đặt ảnh hàng `H-21C Shawnee` thân cong trên sân bay `1963` (`VA-01`) đối chiếu thoáng với dáng tua-bin `UH-1` (`VF-01`) để kéo tò mò ngay bằng thị giác.
  2. `PHASE-02` (**The 1961 Arrival**, `0:08–0:21`): Neo mốc lịch sử thật (`11/12/1961` tàu `USNS Core` cập bến Sài Gòn với `8th` & `57th`, `H-21C` hai cánh quạt song song chở `20` lính, hành trình `80 knots`, `F-01`).
  3. `PHASE-03` (**The Heat & Piston Wall**, `0:21–0:36`): Giải thích ngắn gọn vì sao cỗ máy đầu thập niên `1960` hụt hơi — động cơ piston nặng (`~1 mã lực / 3 pound` trọng lượng động cơ) sụt công suất trong khí hậu nóng ẩm nhiệt đới (`F-02, F-03`), đối chiếu thẳng sang khối tua-bin gọn nhẹ của `UH-1` (`VF-03`).
  4. `PHASE-04` (**Retirement & Long-Form Bridge**, `0:36–0:56` gồm `5 s` giữ khung kết nối): Chốt mốc `H-21` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam tính đến `27/6/1964` (`F-01`) và bắc cầu phễu [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md) về tập dài **`The Helicopters of the Vietnam War Explained`**.
  - *So sánh phương án bị loại:* Hướng `UH-1D 184 lb` cũ nặng con số so sánh cho người xem lướt `9:16`; hướng `CH-54` đã được Owner đặt lại so sánh với `H-21` và chính thức chọn **`3B: H-21 Shawnee`** (`SRC-607`) để vừa có hình dáng "chuối bay" bắt mắt ngay trên feed, vừa là cửa mở tự nhiên dẫn sang toàn bộ thế hệ máy bay trong tập dài.
- **Dấu ấn cấu trúc:** `1` câu đố thị giác trực tiếp (*vì sao trực thăng Mỹ đời đầu ở Việt Nam lại có thân cong như trái chuối?*) $\rightarrow$ `1` lý do vật lý dễ hiểu (*động cơ piston nặng gặp khí hậu nóng ẩm*) $\rightarrow$ `1` cầu nối tập dài sạch gọn, `0` vòng lặp phụ rườm rà.
- **Thời lượng (`D-088` & `03_STYLE_GUIDE.md`):** **`0:56` (`56 s`)** (`51 s` mạch dẫn + `5 s` giữ khung kết nối/nguồn sạch ở cuối), đúng dải `50–60 s` đã duyệt ở `short/03 v1.2`.
- **Phạm vi được phép (`HG-1 LOCKED` — `short/03 v1.2` & `D-217`):** Dùng ảnh `T1` `VA-01` + phim `1080p` `VF-01` (ghi công `US National Archives · 127-R-4819`), `VF-03`, `VF-04` + lớp đồ họa chỉ dẫn thân cong & so sánh động cơ `03 Editorial UI` (`D-217`, `0` `T7`, `0` `T8`). Nếu đường truyền thông thoáng ở Tầng 6, `AO-01 LC-47746a` (`H-21` `1964`) có thể nâng cấp bổ sung cho `B02–B03`, không làm điều kiện chặn.

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :---: | :--- | :--- |
| **`PHASE-01`** *(Visual Oddity Hook)* | `0:00 – 0:08` (`8 s`) | Nhìn thấy ngay thân cong kỳ lạ của chiếc `H-21C` trên sân bay Việt Nam `1963` (`VA-01`), trái ngược hoàn toàn hình ảnh trực thăng Huey quen thuộc. | Đặt `VA-01` đúng vùng an toàn `9:16` (`y: 260–1320 px`) cùng đường viền chỉ dẫn `03 Editorial UI` (`D-217`), cắt nhanh sang `VF-01` ở nhịp cuối để chốt câu hỏi mở. |
| **`PHASE-02`** *(The 1961 Arrival)* | `0:08 – 0:21` (`13 s`) | Biết đây là `H-21C Shawnee` ("Flying Banana") mở màn kỷ nguyên trực thăng Mỹ ở miền Nam (`11/12/1961` trên tàu `USNS Core`, hai cánh quạt song song bỏ đuôi, chở `20` lính ở tốc độ `80 knots`, `F-01`). | Giữ nhịp cắt cận từng vùng trên `VA-01` + nhãn mốc `Dec 1961 · Saigon`; sẵn sàng thế bằng clip thật `AO-01` nếu kéo được ở Tầng 6. |
| **`PHASE-03`** *(Heat & Piston Wall)* | `0:21 – 0:36` (`15 s`) | Hiểu lý do vật lý khiến hình dáng ấy sớm tụt hậu: động cơ piston nặng nề (`~1 hp / 3 lb` trọng lượng máy) sụt lực nâng trong không khí nóng ẩm nhiệt đới (`F-02, F-03`), thua xa tua-bin gọn nhẹ của `UH-1`. | Chuyển mượt sang `VF-03` (`UH-1` bay qua bụi đỏ Lai Khê) + đồ họa đối sánh piston vs tua-bin `03 Editorial UI` (`D-217`), ngắt âm gọn `1 s` trước nhịp lật sang tua-bin. |
| **`PHASE-04`** *(Exit & Long-Form Bridge)* | `0:36 – 0:56` (`20 s`, gồm `5 s` tail) | Biết `H-21` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam tính đến `27/6/1964` (`F-01`), mở đầu cho hàng loạt hình dáng trực thăng kỳ lạ khác trong tập dài `EP-03` (`D-088`). | Chuyển nhanh hình sạch quyền của các thế hệ kế tiếp (`VF-04` `CH-47`, `VA-12` `AH-1G`, `VA-17` `CH-54`) dẫn về tiêu đề bản dài **`The Helicopters of the Vietnam War Explained`**; giữ `5 s` sạch kết thúc trong safe zone. |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp (`Loop State`) | Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) | Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6/T8`) |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **`B01`** | `PHASE-01` | `0:00 - 0:08 (8s)` `VO[en; non_vo=1s; available=7s; rate=165 words/min; basis=effective; capacity=19 words; draft=17 words]` | Khơi câu hỏi ngay tại giây đầu tiên bằng dáng cong đặc trưng của `H-21C Shawnee` năm `1963` tương phản với hình dáng quen thuộc của `UH-1`. | Chặn ngón tay lướt trên feed dọc `9:16` | `N/A` | `F-01`, `I-01` | `VA-01` (`T1-ARCHIVE`, trong safe zone `y: 260–1320 px`) + khung viền nét hình `03 Editorial UI` (`D-217`) đối sánh nhanh với `VF-01` (`T1-ARCHIVE`, `1080p`, ghi công NARA `127-R-4819`). |
| **`B02`** | `PHASE-02` | `0:08 - 0:21 (13s)` `VO[en; non_vo=1s; available=12s; rate=165 words/min; basis=effective; capacity=33 words; draft=30 words]` | Neo sự kiện tàu `USNS Core` cập bến Sài Gòn ngày `11/12/1961` mang theo hai đại đội trực thăng đầu tiên và mô tả cấu hình hai cánh quạt song song bỏ đuôi chở `20` lính (`80 knots`). | Xác thực vật thể kỳ lạ bằng bối cảnh lịch sử có thật | `N/A` | `F-01` (`SRC-563` tr. `13–14, 270`) | `VA-01` (`T1-ARCHIVE`) tách lớp chi tiết hai cụm cánh quạt & nhãn niên đại `Dec 1961 · Saigon` (`03 Editorial UI`, `D-217`); dự phòng nâng cấp Tầng 6: `AO-01 LC-47746a`. |
| **`B03`** | `PHASE-03` | `0:21 - 0:36 (15s)` `VO[en; non_vo=1s; available=14s; rate=165 words/min; basis=effective; capacity=39 words; draft=35 words]` | Giải thích lý do động cơ piston (`~1 mã lực / 3 pound` trọng lượng động cơ) sụt công suất mạnh trong khí hậu nóng ẩm nhiệt đới và vì sao động cơ tua-bin gọn hơn của `UH-1` thay đổi cuộc chơi. | Cung cấp khoảnh khắc vỡ lẽ vật lý rõ và gọn | `N/A` | `F-02`, `F-03` (`SRC-592`, `SRC-604` tr. `68`) | `VF-03` (`T1-ARCHIVE`, `UH-1` Lai Khê bụi đỏ) + thẻ đồ họa đối chiếu piston vs tua-bin `03 Editorial UI` (`D-217`), giữ `source-tag` tại `y = 238 px`. |
| **`B04`** | `PHASE-04` | `0:36 - 0:51 (15s)` `VO[en; non_vo=1s; available=14s; rate=165 words/min; basis=effective; capacity=39 words; draft=35 words]` | Chốt mốc `H-21` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam tính đến `27/6/1964`, dẫn mượt sang câu hỏi lớn hơn về toàn bộ đội hình máy bay hai phía bầu trời ở tập dài `EP-03` (`D-088`). | Chuyển tò mò đơn chiếc thành nhu cầu xem cả tập dài | `N/A` | `F-01`, `I-01` | Nhịp cắt nhanh `VF-04` (`T1-ARCHIVE`, `CH-47`) $\rightarrow$ `VA-12` (`T1-ARCHIVE`, mũi `AH-1G`) $\rightarrow$ `VA-17` (`T1-ARCHIVE`, `CH-54`) trong safe zone `9:16`. |
| **`B05`** | `PHASE-04` *(Tail)* | `0:51 - 0:56 (5s)` `VO=N/A` *(Thẻ dẫn tập dài + nguồn)* | Giữ khung hình sạch với thẻ tiêu đề *The Helicopters of the Vietnam War Explained* và nhãn nguồn ngắn gọn, không đọc thêm lời thoại chồng cuối clip. | Chốt đường dẫn `D-088` sạch trên feed Shorts/Reels | `N/A` | `SRC-563`, `592`, `604`, `605` | Thẻ cầu nối `03 Editorial UI` (`D-217`, chuẩn vùng an toàn `9:16`, chừa lề phải `>= 15%` & đáy `>= 28%`). |

- **Tốc độ tham chiếu:** Tiếng Anh (`en`, giọng *Chuck Miller* bản ngắn tự nhiên, không tăng tốc giả tạo): **`rate=165 words/min`**, đơn vị `words`, cơ sở **`effective`** (đúng dải `160–180 WPM` cho Short `9:16` tại `03_STYLE_GUIDE.md` §4.2).
- **Cách tính:** Theo Bước 4 `WORKFLOW_04`: `available = duration_s - non_vo`, `capacity = round(available * 165 / 60)`, giữ `draft` ở `~90%` trần `capacity`. Tổng thời lượng **`0:56` (`56 s`)**, tổng thời gian nói hiệu dụng `47 s`, trần `130` từ, dự kiến viết **`~117` từ** ở Tầng 5.

---

## 3. Kiểm tra tiến triển & cổng QG-4

- **Bàn giao:**
  - **Cho Tầng 5 (`write-script`):** Viết kịch bản `short/en/05_SCRIPT.md` theo đúng `4` nhịp `B01..B04` (`~117` từ, `0` từ tại `B05`), gọi rõ *"bent, twin-rotor H-21 — nicknamed the Flying Banana"* trước thông số; giữ đúng `2` mốc ngày (`December 1961`, `June 1964`) và dẫn đúng tựa đã khóa của bản dài (*The Helicopters of the Vietnam War Explained*). Không chạm chi tiết kỹ thuật lái/bảo dưỡng (`[BAN-06]`).
  - **Cho Tầng 6 (`write-storyboard`):** Dựng đúng vùng an toàn dọc `9:16` (`top >= 230 px`, `bottom <= 1382 px`, `right <= 918 px`, `source-tag` tại `y = 238 px`), khóa `fit: "contain"` và tắt âm gốc cho `VF-01, VF-03, VF-04`, ghi công NARA `127-R-4819` ở cuối/thẻ nguồn, và kiểm thử lại `AO-01 LC-47746a` (`1` lần nếu đường truyền thuận lợi) làm tùy chọn nâng cấp thay ảnh tĩnh ở `B02`.
- **Kết luận:** **🟢 PASS `QG-4`** cho nhánh **`short/en`** (`Profile A: Short 9:16`, Option **`3B: H-21 Shawnee`**, `ARTIFACT_VERSION: 1.0`). Khớp hoàn toàn `short/03 v1.2` (`HG-1 LOCKED`) và `02_SOURCE_DOSSIER.md` (`QG-2 PASS`); ghi cùng trạng thái tại [`../TRACKING.md`](../TRACKING.md), sẵn sàng mở **Tầng 5 (`write-script`)**.

| Mã | Kết quả & dẫn chứng |
| :--- | :--- |
| `[QG4-CRIT-1]` | **🟢 PASS** — Triển khai gọn `4` pha của `short/03 v1.2` (`Option 3B: H-21`), khóa hook hình dáng cong ở giây `0–3` và payoff cầu nối `D-088` ở giây `36–56`. |
| `[QG4-CRIT-2]` | **🟢 PASS** — Đủ `8` cột cho toàn bộ `B01..B05`; phép tính `VO @ 165 words/min (effective)` và `5 s` tail sạch khớp `100%` (`56 s` tổng, `~117` / `130` từ). |
| `[QG4-CRIT-3]` | **🟢 PASS** — Mọi beat nối đúng với `F-01`, `F-02`, `F-03`, `I-01` và bộ tư liệu sạch `VA-01`, `VF-01, VF-03, VF-04`, `VA-12, VA-17` + lớp đồ họa `03 Editorial UI` (`D-217`). |
| `[QG4-CRIT-4]` | **🟢 PASS** — Khóa đúng `HG-1` (`SRC-607: Option 3B H-21`), nêu rõ bối cảnh `12/1961–6/1964` và giới hạn vật lý piston mà không suy diễn hay hướng dẫn thao tác (`[BAN-06]`). |
| `[QG4-CRIT-5]` | **🟢 PASS** — Tuyệt đối tuân thủ `[RULE-04-SEPARATION]`: `0` câu thoại kịch bản và `0` danh sách cảnh/máy quay chi tiết trong Beat Sheet. |
| `[QG4-CRIT-6]` | **🟢 PASS** — Đối chiếu chọn `3B` vượt `CH-54` & `UH-1D 184 lb`, ghi đủ bàn giao Tầng 5 (`write-script`) và Tầng 6 (`write-storyboard`) khớp chữ ký `short/03 v1.2`. |
