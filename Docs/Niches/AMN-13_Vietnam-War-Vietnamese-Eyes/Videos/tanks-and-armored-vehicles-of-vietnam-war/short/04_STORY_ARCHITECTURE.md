# 04 — Cấu trúc Chuyện kể (Story Architecture — Bản ngắn 9:16)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, 03 v1.1 (HG-1 LOCKED SRC-634)` · `LAST_VALIDATED: 2026-12-15` *(Revalidated theo [`SRC-635`](../../../Sources.md))*
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS <!-- ENUM: "🟡 Draft", "🟢 PASS", "REVISE", "HOLD", "BLOCKED" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn (`Sequence Map`)

- **Cấu trúc đã chọn & Đối chiếu Trade-off (`M50 Ontos` — `4` Pha / `5` Beat, `HG-1 LOCKED`):**
  - *Lựa chọn cấu trúc:* Xây dựng một câu chuyện hoàn chỉnh độc lập dài **`1:00` (`60 s`)** xoay quanh chiếc xe thiết giáp **`M50 Ontos`** qua `4` pha: **Visual Hook ngoại hình (`0–7 s`) $\rightarrow$ Nghịch lý thiết kế chống tăng (`7–25 s`) $\rightarrow$ Nhịp chuyển trung tính & Vai trò thực địa Huế `1968` (`25–48 s`) $\rightarrow$ Payoff trọn vẹn & Cầu nối sang bản dài `16:9` (`48–60 s`)**.
  - *Bác bỏ & Đánh đổi:* Không làm Short điểm danh `6–8` loại xe (`~8 s/xe` dễ gãy ngữ cảnh và nhòe trên điện thoại) và không chọn `M113 ACAV` làm phễu đầu vì mạch Ấp Bắc (`F-03`) đòi hỏi trọng tâm `[STRICT NO-HUMOR ZONE]` nặng hơn nhịp tò mò nhanh của feed dọc Trụ cột 01. *Đánh đổi:* Không đại diện trực tiếp `PT-76/T-54/M48` ở phần thân Short để câu chuyện `Ontos` có đủ đất tự trả lời trọn vẹn, chỉ mở gợi tự nhiên ở câu kết `D-088`.
- **Dấu ấn cấu trúc (đối chiếu với [`EP-01` Short (`K-50M`)](../../weapons-of-the-vietnam-war-explained/short/04_STORY_ARCHITECTURE.md)):** Giữ tinh thần chọn **`1` hiện vật có sức hút thị giác cao nhất** để dẫn phễu cho bản dài (`D-088`); điểm riêng của `EP-06` là mở thẳng bằng **`VF-11` chuyển động thật (`DAR 4:3` đã kiểm `ffprobe`)**, áp dụng nguyên tắc *Dark Cinematic* mở rộng khung dọc sạch sẽ (không hộp đen nhỏ/viền vàng), tuyệt đối không dùng `"tiny tank"` hay `"The Thing"` (`U-02`), và đặt ranh giới trung tính rõ trước phần **Huế `1968` (`[NO-HUMOR ZONE]`)**.
- **Thời lượng dự kiến:** **`1:00` (`60 s`)** *(cửa sổ thiết kế, không bắt buộc kéo đủ; nằm gọn trong mốc tham chiếu `~60–65 s` / mục tiêu `60–75 s` của `short/03 v1.1`, không kéo dài độn giây)*.
- **Phạm vi được phép:** [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) **`v1.1`** (`HG-1 LOCKED`, `PACKAGING-LOCKED`: *The Strange Story of the M50 Ontos in Vietnam* `45` ký tự + khung mở `VF-11` `MEET THE ONTOS`), [`assets/MANIFEST.md`](../assets/MANIFEST.md) (`VF-11` `DAR 4:3`, `VA-10, VA-11, VA-12`), `0` mua `Tier C` (`VD-06`), `0` giả âm thanh cơ giới/súng/radio đồng bộ trên `VF-11` câm (`SRC-633`).

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm |
| :--- | :---: | :--- | :--- |
| **`PHASE-1` · Hook Ngoại hình (`Ontos`)** | `0:00 - 0:07` (`7s`) | Thấy hình dáng → phản ứng tự nhiên → biết tên (`M50 Ontos`). Không teaser kéo dài, không gọi `"tiny tank"`. | `VF-11` `1962 Demo` (`DAR 4:3`), `MEET THE ONTOS`; giữ safe zone `y: 260–1320 px`. |
| **`PHASE-2` · Nghịch lý Chống tăng** | `0:07 - 0:25` (`18s`) | Mục đích ban đầu và nghịch lý biên chế; một nét *deadpan*, bỏ thông số phụ. | `VA-10`, `VA-12`; ghi nguồn/niên đại; không bịa từ nguyên `"The Thing"`. |
| **`PHASE-3` · Nhịp chuyển & Huế `1968`** | `0:25 - 0:48` (`23s`) | Hạ tông, định vị nhanh rồi giải vai trò lịch sử theo nguồn. Không joke. | `T4` định vị nếu cần + `VA-11`; hình không đứng yên chờ hết VO. |
| **`PHASE-4` · Payoff & Phễu sang Bản dài** | `0:48 - 1:00` (`12s`) | Kết câu chuyện độc lập, một lời mời xem thêm ngắn, `2 s` cuối sạch. | Giữ hình mạnh, `Related Video`; không collage nhỏ. |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (`Beat Sheet` — `B01`..`B05`)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A hoặc NONE khi không dùng) và Visual Anchor (VA-nn / T1–T6, hoặc T8 nếu track cho phép). -->

| Beat # | Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng (`F/I/H/U`) | Điểm neo Thị giác (`Visual Anchor` & Trạng thái/Dự phòng) |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| **`B01`** | `PHASE-1` | `0:00 - 0:07 (7s)` `VO[en; non_vo=1s; available=6s; rate=165 words/min; basis=effective; capacity=16 words; draft=13 words]` | Vào hình `VF-11` ngay, phản ứng ngắn như người kể vừa nhận ra hình dáng khác thường; gọi tên `M50 Ontos` sớm. Một cụm nói đời thường hoặc một tiếng cười tự nhiên nếu take phù hợp; **không gọi `"tiny tank"`**, không nói về hiệu năng vũ khí. | Visual surprise → phản ứng → định danh | `[OPEN-Q1]` | `F-09` | `VF-11` (`T1 CC0`, `720×480 DAR 4:3`, nhãn `FX-19` `U.S. DoD 1962 Demo` tại `y: 0.123`) + `MEET THE ONTOS` gọn trong `y: 260–1320 px`. |
| **`B02`** | `PHASE-2` | `0:07 - 0:25 (18s)` `VO[en; non_vo=1s; available=17s; rate=165 words/min; basis=effective; capacity=46 words; draft=36 words]` | Giải thích chức năng chống tăng ban đầu bằng ngôn ngữ dễ hiểu; kể nghịch lý ít mục tiêu tăng đối với đơn vị liên quan và việc thu gọn cuối `1967` theo `F-09`. Không liệt kê cỡ nòng, súng phụ hay quân số nếu không cần. Một phản ứng *deadpan* ngắn về sự lệch pha, rồi để câu hỏi vai trò thực tế dẫn sang `B03`. | Đảo kỳ vọng → tò mò về lời giải | `[ESCALATE-Q1]` | `F-09`, `F-02`, `I-04` | `VA-10` (`T1 PD` VN `1967` `1659×1082`) $\rightarrow$ `VA-12` (`T6 CC BY-SA 4.0` `4368×2912`, ghi công `Schierbecker`, crop dọc sạch cụm 6 nòng không vỡ hạt). |
| **`B03`** | `PHASE-3` | `0:25 - 0:31 (6s)` `VO[en; non_vo=1s; available=5s; rate=165 words/min; basis=effective; capacity=13 words; draft=10 words]` | Khép hẳn tông hài, định vị `Huế` miền Trung Việt Nam năm `1968` bằng hình/nhãn gọn. Chuyển nhanh tới ảnh thực địa; không dùng bản đồ như một slide độc lập nếu không thêm thông tin. | Trung tính → định vị → tiếp tục | `N/A` | `F-09` | Bản đồ dọc `T4` tối giản (`CH-12`, định vị `Hue`, Hoàng Sa/Trường Sa theo `D-147` nếu khung bao phủ) chuyển sang tông lạnh của `VA-11`. |
| **`B04`** | `PHASE-3` | `0:31 - 0:48 (17s)` `VO[en; non_vo=1s; available=16s; rate=165 words/min; basis=effective; capacity=44 words; draft=34 words]` | `[NO-HUMOR ZONE]` Vai trò chi viện bộ binh tại Huế theo `F-09/SRC-620`; quy gán `Hughes` khi sử dụng đánh giá của ông. Giải thích sự thay đổi vai trò ở mức lịch sử, không mô tả phương thức phá tường hoặc hiệu năng (`[BAN-06]`). Khán giả hiểu đáp án trước phần CTA. | Trả lời trọn nghịch lý → tôn trọng | `[PAYOFF-Q1]` | `F-09`, `SRC-620` | `VA-11` (`T1 CC BY 2.0` Hue `2/1968`, `4208×2912`, cắt viền trắng, ghi công `USMC Archives` tại `y: 0.123`). |
| **`B05`** | `PHASE-4` | `0:48 - 1:00 (12s)` `VO[en; non_vo=2s; available=10s; rate=165 words/min; basis=effective; capacity=27 words; draft=21 words]` | Một câu kết ngắn về khoảng cách giữa thiết kế và thực tế, giữ giọng ấm nhưng không bật cười trở lại sau Huế. Mời xem bản dài bằng một liên kết tự nhiên tới các thiết kế khác; không đọc toàn bộ title nếu đã hiện nhãn, không kéo dài CTA. Giữ `2 s` cuối sạch. | Dư âm → CTA duy nhất | `N/A` | `F-09`, `I-04`, `H-03` | Giữ hình `Ontos` sắc nét (`VA-10` hoặc hồi kết `VF-11`), giữ trống đáy `bottom >= 28%` (`y <= 1382 px`) & `right >= 15%` cho `Related Video`. |

- **Tốc độ tham chiếu & Phép tính VO (`WORKFLOW_04` Bước 4 + `03_STYLE_GUIDE.md` §4.2):**
  - Tốc độ tham chiếu tiếng Anh `Short 9:16`: **`165 words/min` (`basis=effective`)** (trong dải `160–180 WPM` của `Profile A` và khớp công thức `EP-01 short/04`; đã bao gồm nhịp nghỉ tự nhiên giữa câu, chỉ trừ riêng `non_vo` quan sát/chuyển trung tính/cuối `Related Video`).
  - Tổng hợp kế hoạch `v1.1`: **`60 s` (`1:00`)** = **`6 s` `non_vo`** + **`54 s` `available` VO**; tổng capacity từng beat **`146` từ** (*floor* từng cửa sổ); tổng *draft ceiling* **`114` từ**. Đây là trần tham chiếu, không phải quota; đo take thật và đồng bộ ở Tầng 5 (`D-212`). Với *draft ceiling* `114` từ, thời gian thoại ước tính khoảng `41.5 s`, cộng `6 s non_vo` khoảng `47.5 s`. Cửa sổ beat là biên dự phòng, không phải thời lượng bắt buộc: nếu take ngắn hơn thì rút timeline hoặc tái phân bổ có lý do kể chuyện, không giữ hình/nhạc tĩnh để lấp chênh lệch và không *retime* giọng để ép mốc.

---

### 2b. Chỉ đạo hài hước đương đại & nhịp kể (không phải lời thoại Tầng 5)

- **Persona:** người bạn hiểu lịch sử, tinh mắt, biết tự ngạc nhiên. Câu hài là phản ứng với điều khán giả vừa thấy hoặc vừa hiểu, không phải câu đùa viết sẵn gắn vào mỗi beat. Hình ảnh hoặc một chi tiết thật có thể tự là *punchline*. Đổi nhịp giữa câu ngắn, câu kể, khoảng nhìn và phản ứng; không mở mọi đoạn bằng *Well / Now / And then*.
- **Ngôn ngữ nói hiện đại, quốc tế:** ưu tiên *understatement*, *conversational aside*, *self-aware observation*, *incongruous analogy*, *callback*. Các mảnh ngôn ngữ tham khảo (không phải thoại episode): *Not exactly...*, *Turns out...*, *That's... unusual.*, *So much for that.*, *Fair enough.*, *Well, that took a while.*, *Some assembly required?*, *The plot thickens.* Chỉ chọn khi ý nghĩa rõ ngay cả với người không biết meme. Cho phép cụm meme đại chúng phù hợp nhưng không bắt buộc; tránh slang chóng lỗi thời, catchphrase lặp hoặc nhại giọng creator khác. Không dùng đoạn meme/âm thanh chưa kiểm quyền.
- **Timing:** cho mắt thấy *setup* trước phản ứng, chỉ một nhịp dừng nếu giúp *punchline*; không chèn stinger hay tiếng cười thu sẵn. Có thể audition một *chuckle* tự nhiên của narrator với cùng wording nếu model/allowlist cho phép, không đổi cấu hình voice. Không diễn giải vì sao câu đùa buồn cười; câu tiếp theo phải tiếp tục khám phá, không reset thành mục từ.
- **Tôn trọng:** không hài về thương vong, quốc tịch, người lính đang gặp hiểm nguy hoặc sự kiện bi thảm. Nhịp chuyển trung tính gồm cả wording, hình và nhạc; không coi một khoảng lặng cố định là đủ. Không bịa hội thoại, tâm lý hoặc dữ kiện để phục vụ joke. Không biến meme hiện đại thành tư liệu lịch sử.
- **Tham khảo văn hóa creator (kiểm tra `2026-12-15`):** *Ryan George — The First Guy To Ever Be A Historian* (`YouTube`, `2026-10-19`); *Chat History* (`YouTube`, `2026-01-02`); *Historically* (`dna.seedflows.ai`, `2026-11-08`); *The New Yorker — Best Jokes of 2026* (không sao chép thoại/giọng/format của creator khác).
- **Phân bổ cơ hội:** `B01` hình lạ và phản ứng thật ngắn; `B02` nghịch lý tự tạo nét hài; `B03–B04` trung tính/nhân văn; `B05` kết ấm, không thêm punchline. Không kéo dài Short để chứa thêm meme.
- **Test trước `QG-5`:** đọc liền lời sạch, không tag, không nhìn mã beat. Nếu câu hài dùng được cho bất kỳ hiện vật nào thì viết lại hoặc bỏ. Nếu bỏ joke khiến thông tin khó hiểu hơn thì kiểm lại mạch; nếu bỏ mà không mất gì thì cân nhắc cắt. Nghe thử nguyên đoạn `1×` với hình, so take có/không *chuckle*; không đánh giá qua số tag hoặc số câu đùa.

---

## 3. Kiểm tra Tiến triển & Cổng `QG-4` (`v1.1` Revalidated `2026-12-15`)

- **Bàn giao sang Tầng 5 (`write-script`) & Tầng 6 (`write-storyboard`):**
  - *Bàn giao Tầng 5:* Dùng trần tham chiếu **`114` từ** toàn bài (`B01..B05`), kiểm qua **Cold Read + Expressive Read** toàn Short theo §2b trước khi tách `T-ID`, định danh sớm ở `B01`, giải thích chức năng bằng lời đời thường ở `B02`, **tuyệt đối không dùng `"tiny tank"` hay `"The Thing"` (`U-02`)**, và giữ `[NO-HUMOR ZONE]` hoàn toàn từ `B03`–`B04`.
  - *Bàn giao Tầng 6:* Giữ `VF-11` đúng **`DAR 4:3`** (`720×480` coded raster, `SAR 8:9`) lớn rõ trong `y: 260–1320 px` (`x <= 910 px`), phụ đề `size: 80` / `bottom: 0.705` / `max_chars: 33`, `FX-19` `source-tag` ở `y: 0.123`, **không** chèn tiếng động cơ/súng giả đồng bộ trên `VF-11` câm (`SRC-633`), và **không** nhồi 3 ảnh nhỏ khó đọc vào `2 s` cuối.
- **Kết luận cổng `QG-4` (`v1.1`):** **`🟢 PASS`** — Đã tái thẩm định cấu trúc `60 s`, số học `B01..B05`, bằng chứng `F-09/I-04/U-02`, `ffprobe DAR 4:3` của `VF-11` và chạy `status_page.py` + `check_docs.py`; sẵn sàng mở **Tầng 5 (`write-script`)**.

| Mã | Kết quả & dẫn chứng (`Revalidated 2026-12-15`) |
| :--- | :--- |
| `[QG4-CRIT-1]` | **🟢 PASS** — Chọn `1` câu chuyện `M50 Ontos` qua `4` pha khớp `short/03 v1.1` & phễu `D-088`, dành riêng `non_vo` ở `B01, B03, B05`, bổ sung chỉ đạo `§2b` hài tự nhiên không quota. |
| `[QG4-CRIT-2]` | **🟢 PASS** — Đủ 8 cột (`B01..B05`); kiểm số học: `60 s` = `6 s non_vo + 54 s available`, tổng `capacity = 146` từ ở `165 WPM (effective)`, tổng `draft = 114` từ (`~47.5 s` ước tính sàn, đồng bộ theo take thật ở Tầng 5). |
| `[QG4-CRIT-3]` | **🟢 PASS** — Truy nguyên chuẩn `F-09, F-02, I-04, H-03, U-02`; kiểm trực tiếp `ffprobe DAR 4:3` của `VF-11` và giấy phép `VA-10, VA-11, VA-12` trong `MANIFEST.md`. |
| `[QG4-CRIT-4]` | **🟢 PASS** — Thi hành `short/03 v1.1` (`HG-1 LOCKED`), bỏ `"tiny tank"` / `"The Thing"`, giữ `NO PRIOR MODEL` (`Function-First`, `1` địa danh `Hue`), giữ `[NO-HUMOR ZONE]` Huế `1968`. |
| `[QG4-CRIT-5]` | **🟢 PASS** — Giữ ranh giới sạch Tầng 4 (`§2b` không viết thoại Tầng 5 hay shot timecode Tầng 6, `100%` phi thao tác `[BAN-06]`). |
| `[QG4-CRIT-6]` | **🟢 PASS** — Đối chiếu trade-off `M50 Ontos` vs `M113 ACAV`, `EP-01 short/04`, `0` USD `Tier C` (`VD-06`) và `0` blocker. |
