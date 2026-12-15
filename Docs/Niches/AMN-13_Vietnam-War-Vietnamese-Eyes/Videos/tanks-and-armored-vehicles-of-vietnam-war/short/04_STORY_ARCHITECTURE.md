# 04 — Cấu trúc Chuyện kể (Story Architecture — Bản ngắn 9:16)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, 03 v1.1 (HG-1 LOCKED SRC-634)` · `LAST_VALIDATED: 2026-12-15`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn (`Sequence Map`)

- **Cấu trúc đã chọn & Đối chiếu Trade-off (`M50 Ontos` — `4` Pha / `5` Beat, `HG-1 LOCKED`):**
  - *Lựa chọn cấu trúc:* Xây dựng một câu chuyện hoàn chỉnh độc lập dài **`1:03` (`63 s`)** xoay quanh chiếc xe thiết giáp **`M50 Ontos`** qua `4` pha: **Visual Hook ngoại hình (`0–7 s`) $\rightarrow$ Nghịch lý thiết kế chống tăng (`7–25 s`) $\rightarrow$ Nhịp chuyển trung tính & Vai trò thực địa Huế `1968` (`25–48 s`) $\rightarrow$ Payoff trọn vẹn & Cầu nối sang bản dài `16:9` (`48–63 s`)**.
  - *Bác bỏ & Đánh đổi:* Không làm Short điểm danh `6–8` loại xe (`~8 s/xe` dễ gãy ngữ cảnh và nhòe trên điện thoại) và không chọn `M113 ACAV` làm phễu đầu vì mạch Ấp Bắc (`F-03`) đòi hỏi trọng tâm `[STRICT NO-HUMOR ZONE]` nặng hơn nhịp tò mò nhanh của feed dọc Trụ cột 01. *Đánh đổi:* Không đại diện trực tiếp `PT-76/T-54/M48` ở phần thân Short để câu chuyện `Ontos` có đủ đất tự trả lời trọn vẹn, chỉ mở gợi tự nhiên ở câu kết `D-088`.
- **Dấu ấn cấu trúc (đối chiếu với [`EP-01` Short (`K-50M`)](../../weapons-of-the-vietnam-war-explained/short/04_STORY_ARCHITECTURE.md)):** Giữ tinh thần chọn **`1` hiện vật có sức hút thị giác cao nhất** để dẫn phễu cho bản dài (`D-088`); điểm riêng của `EP-06` là mở thẳng bằng **`VF-11` chuyển động thật (`DAR 4:3` đã kiểm `ffprobe`)**, áp dụng nguyên tắc *Dark Cinematic* mở rộng khung dọc sạch sẽ (không hộp đen nhỏ/viền vàng), tuyệt đối không dùng `"tiny tank"` hay `"The Thing"` (`U-02`), và đặt ranh giới trung tính rõ trước phần **Huế `1968` (`[NO-HUMOR ZONE]`)**.
- **Thời lượng dự kiến:** **`1:03` (`63 s`)** *(nằm gọn trong mốc tham chiếu `~60–65 s` / mục tiêu `60–75 s` của `short/03 v1.1`, không kéo dài độn giây)*.
- **Phạm vi được phép:** [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) **`v1.1`** (`HG-1 LOCKED`, `PACKAGING-LOCKED`: *The Strange Story of the M50 Ontos in Vietnam* `45` ký tự + khung mở `VF-11` `MEET THE ONTOS`), [`assets/MANIFEST.md`](../assets/MANIFEST.md) (`VF-11` `DAR 4:3`, `VA-10, VA-11, VA-12`), `0` mua `Tier C` (`VD-06`), `0` giả âm thanh cơ giới/súng/radio đồng bộ trên `VF-11` câm (`SRC-633`).

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm |
| :--- | :---: | :--- | :--- |
| **`PHASE-1` · Hook Ngoại hình (`Ontos`)** | `0:00 - 0:07` (`7s`) | Thấy ngay dáng xe bánh xích nhỏ mang **`6` khẩu pháo lớn** đang chạy, nghe phản ứng tự nhiên và biết tên **`M50 Ontos`** (*không gọi `"tiny tank"`*). | `VF-11` (`720×480` **`DAR 4:3`**, nhãn `U.S. DoD 1962 Demo` tại `y: 0.123`) đặt lớn rõ trong `y: 260–1320 px`, tựa mở tối giản `MEET THE ONTOS`; vào giọng sớm sau `0.5 s`. |
| **`PHASE-2` · Nghịch lý Chống tăng** | `0:07 - 0:25` (`18s`) | Biết chức năng ban đầu (*compact tracked anti-tank vehicle* mang `6` pháo không giật `106mm` cho các tiểu đoàn chống tăng TQLC), và nghịch lý thực địa: ít mục tiêu tăng nên cuối `1967` các tiểu đoàn bị thu gọn thành đại đội `~20` xe (`F-09`). | Cắt sang ảnh màu VN `VA-10` (`1967`) và ảnh bảo tàng rõ cụm `6` nòng + `.50` spotting rifles (`VA-12`), *light irony* gọn mà không bịa từ nguyên `"The Thing"` (`U-02`). |
| **`PHASE-3` · Nhịp chuyển & Huế `1968`** | `0:25 - 0:48` (`23s`) | Nhịp chuyển trung tính định vị **`Hue (central Vietnam)`** $\rightarrow$ hiểu cách `Ontos` đổi vai tại Huế `2/1968`: chi viện bộ binh TQLC mở lỗ qua tường gạch (`SRC-620`, phi thao tác `[BAN-06]`, `[NO-HUMOR ZONE]`). | `T4` map mini định vị Huế (`CH-12`, `D-147`) dẫn vào `VA-11` (`Hue 2/1968`, crop viền trắng, ghi công `USMC Archives`), hạ tông nhạc và giọng đọc điềm tĩnh tôn trọng. |
| **`PHASE-4` · Payoff & Phễu sang Bản dài** | `0:48 - 1:03` (`15s`) | Đóng trọn câu chuyện `Ontos` ngay trong Short (*mục đích thiết kế ban đầu bị thực địa viết lại*, `F-09, I-04`), rồi mở tò mò sang hàng loạt thiết giáp khác ở bản dài `16:9` (*The Tanks and Armored Vehicles of the Vietnam War*). | Giữ hình `Ontos` mạnh (`VA-10`/`VF-11`) cho tới cuối câu chuyện, chừa vùng sạch cho `Related Video` (`D-088`, không nhồi 3 ảnh nhỏ khó đọc ở `1.5–3 s` cuối). |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (`Beat Sheet` — `B01`..`B05`)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

| Beat # | Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng (`F/I/H/U`) | Điểm neo Thị giác (`Visual Anchor` & Trạng thái/Dự phòng) |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **`B01`** | `PHASE-1` | `0:00 - 0:07 (7s)` `VO[en; non_vo=1s; available=6s; rate=165 words/min; basis=effective; capacity=16 words; draft=14 words]` | Vào hình ngay (`0.5 s` mở mắt + `0.5 s` nhịp phản ứng): chiếc xe bọc thép 6 nòng kỳ lạ lăn xích ngang đồng trống; phản ứng ngắn có duyên từ hình dáng và gọi tên **`M50 Ontos`** (*tuyệt đối không gọi `"tiny tank"`*). | Hook thị giác & Định danh nhanh | `[OPEN-Q1]` | `F-09` | `VF-11` (`T1 CC0`, `720×480 DAR 4:3`, nhãn `FX-19` `U.S. DoD 1962 Demo` tại `y: 0.123`) + `MEET THE ONTOS` gọn trong `y: 260–1320 px`. |
| **`B02`** | `PHASE-2` | `0:07 - 0:25 (18s)` `VO[en; non_vo=1s; available=17s; rate=165 words/min; basis=effective; capacity=46 words; draft=41 words]` | Giải thích chức năng trước thuật ngữ (*light tracked antitank vehicle* mang `6` pháo không giật `106mm` + súng định điểm `.50` cal); nêu nghịch lý thực địa khi biên chế tiểu đoàn chống tăng TQLC phải thu gọn thành đại đội (`~20` xe) vào `12/1967` do ít mục tiêu tăng, đặt câu hỏi vậy sao nó vẫn ở lại Việt Nam? | Đặt nghịch lý thiết kế | `[ESCALATE-Q1]` | `F-09`, `F-02`, `I-04` | `VA-10` (`T1 PD` VN `1967` `1659×1082`) $\rightarrow$ `VA-12` (`T6 CC BY-SA 4.0` `4368×2912`, ghi công `Schierbecker`, crop dọc sạch cụm 6 nòng không vỡ hạt). |
| **`B03`** | `PHASE-3` | `0:25 - 0:34 (9s)` `VO[en; non_vo=1s; available=8s; rate=165 words/min; basis=effective; capacity=22 words; draft=19 words]` | **Nhịp chuyển trung tính (`1s` chuyển sắc & hạ nhịp nhạc):** Khép giọng hóm hỉnh, định vị nhanh **`Hue (central Vietnam)`** tháng `2/1968` trong chiến sự đô thị, đưa người xem bước vào bối cảnh mặt đất. | Chuyển tông & Định vị địa lý | `N/A` | `F-09` | Bản đồ dọc `T4` tối giản (`CH-12`, định vị `Hue`, Hoàng Sa/Trường Sa theo `D-147` nếu khung bao phủ) chuyển sang tông lạnh của `VA-11`. |
| **`B04`** | `PHASE-3` | `0:34 - 0:48 (14s)` `VO[en; non_vo=1s; available=13s; rate=165 words/min; basis=effective; capacity=35 words; draft=32 words]` | **`[NO-HUMOR ZONE]`:** Tại các tuyến phố Huế (`SRC-620` tr. `187, 190, 202`), Đại tá Hughes đánh giá `M50 Ontos` trở thành công cụ chi viện bộ binh thiết yếu giúp mở lỗ qua tường gạch dưới hỏa lực (*giữ nghiêm túc tôn trọng kíp xe, `0` mô tả thao tác/sức phá hủy `[BAN-06]`*). | Đảo ngược kỳ vọng & Tôn trọng thực địa | `[PAYOFF-Q1]` | `F-09`, `SRC-620` | `VA-11` (`T1 CC BY 2.0` Hue `2/1968`, `4208×2912`, cắt viền trắng, ghi công `USMC Archives` tại `y: 0.123`). |
| **`B05`** | `PHASE-4` | `0:48 - 1:03 (15s)` `VO[en; non_vo=2s; available=13s; rate=165 words/min; basis=effective; capacity=35 words; draft=31 words]` | Trả trọn câu hỏi Short (`Ontos` sinh ra để săn tăng nhưng được chiến trường viết lại vai trò `F-09, I-04`), rồi mở nhẹ sang những cỗ máy khác thường của cả hai phía trong bản dài **`The Tanks and Armored Vehicles of the Vietnam War`**; chừa `2s` cuối sạch chữ cho `Related Video`. | Payoff độc lập & Cầu nối `D-088` | `N/A` | `F-09`, `I-04`, `H-03` | Giữ hình `Ontos` sắc nét (`VA-10` hoặc hồi kết `VF-11`), giữ trống đáy `bottom >= 28%` (`y <= 1382 px`) & `right >= 15%` cho `Related Video`. |

- **Tốc độ tham chiếu & Phép tính VO (`WORKFLOW_04` Bước 4 + `03_STYLE_GUIDE.md` §4.2):**
  - Tốc độ tham chiếu tiếng Anh `Short 9:16`: **`165 words/min` (`basis=effective`)** (trong dải `160–180 WPM` của `Profile A` và khớp công thức `EP-01 short/04`; đã bao gồm nhịp nghỉ tự nhiên giữa câu, chỉ trừ riêng `non_vo` quan sát/chuyển trung tính/cuối `Related Video`).
  - Tổng hợp số liệu kế hoạch: **`63 s` (`1:03`)** = **`6 s` `non_vo`** + **`57 s` `available` VO** (`Capacity` tổng `154` từ; `Draft ceiling` tổng **`137` từ** $\approx 89\%$ sức chứa).

---

## 3. Kiểm tra Tiến triển & Cổng `QG-4`

- **Bàn giao sang Tầng 5 (`write-script`) & Tầng 6 (`write-storyboard`):**
  - *Bàn giao Tầng 5:* Khóa trần `137` từ toàn bài (`B01..B05`), kiểm qua **Cold Read + Expressive Read** toàn Short trước khi tách `T-ID`, bảo đảm giải thích chức năng trước tên gọi, **tuyệt đối không dùng `"tiny tank"` hay `"The Thing"` (`U-02`)**, và giữ `[NO-HUMOR ZONE]` hoàn toàn từ `B03`–`B04`.
  - *Bàn giao Tầng 6:* Giữ `VF-11` đúng **`DAR 4:3`** (`720×480` coded raster, `SAR 8:9`) lớn rõ trong `y: 260–1320 px` (`x <= 910 px`), phụ đề `size: 80` / `bottom: 0.705` / `max_chars: 33`, `FX-19` `source-tag` ở `y: 0.123`, **không** chèn tiếng động cơ/súng giả đồng bộ trên `VF-11` câm (`SRC-633`), và **không** nhồi 3 ảnh nhỏ khó đọc vào `2s` cuối.
- **Kết luận cổng `QG-4`:** **`🟢 PASS`** — Sẵn sàng mở **Tầng 5 (`write-script`)** song song với bản dài.

| Mã | Kết quả & dẫn chứng |
| :--- | :--- |
| `[QG4-CRIT-1]` | **🟢 PASS** — Chọn `1` câu chuyện hoàn chỉnh về `M50 Ontos` qua `4` pha khớp `short/03 v1.1` & phễu `D-088`, dành riêng `non_vo` ở `B01`, `B03`, `B05`. |
| `[QG4-CRIT-2]` | **🟢 PASS** — Đủ 8 cột chuẩn V3 (`B01..B05`); tổng `63 s` (`6 s non_vo + 57 s available`), trần `137/154` từ ở `165 words/min` (`basis=effective`) không trừ trùng nhịp thở. |
| `[QG4-CRIT-3]` | **🟢 PASS** — Truy nguyên chuẩn `F-09, F-02, I-04, H-03, U-02`; kiểm trực tiếp `ffprobe DAR 4:3` của `VF-11` và giấy phép `VA-10, VA-11, VA-12` trong `MANIFEST.md`. |
| `[QG4-CRIT-4]` | **🟢 PASS** — Thi hành `short/03 v1.1` (`HG-1 LOCKED`), bỏ `"tiny tank"` / `"The Thing"`, giữ `NO PRIOR MODEL` (`Function-First`, `1` địa danh `Hue`), giữ `[NO-HUMOR ZONE]` Huế `1968`. |
| `[QG4-CRIT-5]` | **🟢 PASS** — Giữ ranh giới Tầng 4 sạch: không có thoại Tầng 5 hay shot timecode Tầng 6, `100%` phi thao tác `[BAN-06]`. |
| `[QG4-CRIT-6]` | **🟢 PASS** — Lý giải rõ trade-off chọn `M50 Ontos` vs `M113 ACAV`, đối chiếu với `EP-01 short/04`, `0` phụ thuộc ngoài (`0` USD `Tier C`, `0` chặn `T8`). |
