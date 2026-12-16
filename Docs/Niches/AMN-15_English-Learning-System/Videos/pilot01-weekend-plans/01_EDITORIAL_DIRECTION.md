# 01 — Định hướng Biên tập (Editorial Direction)

> [Quy tắc biên tập AMN-15](../../rules/01_EDITORIAL_RULES.md) · Áp dụng D-231 tại lượt duyệt kế tiếp. Rà cách kế hoạch cuối tuần bị đảo lộn, phản ứng riêng của Gemma và Cap, payoff khi hai người kể lại đã làm gì, và cách cảnh tạo cơ hội hiểu cụm từ. Đối chiếu luôn lời hứa của packaging. Kết quả QG-1 bên dưới thuộc lượt duyệt trước D-231.

> **Bản review hiện hành (2026-12-14).** [v2.37](owner-review/qg7-v237/review.html) là bản Long EN 12:55,5 có bảy chương. Mức 4–5 phút trong hồ sơ dưới đây là định mức của phương án ban đầu. Mở rộng format đang chờ đối chiếu [addendum đạo diễn](long/03_DIRECTOR_BLUEPRINT.md) trước quyết định phát hành.


<!-- SCHEMA: EDITORIAL_DIRECTION_V4 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->

- **Phân loại Series:** Series Tập 1 (`L1` trong `MVP 20` cụm `SL-04 v0.4` — tự hiểu độc lập 100%)
- **Quản lý phiên bản & Phụ thuộc (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.1`
  - `UPSTREAM_DEPENDENCIES:` `Channel/README.md (CH-1..CH-10, AX-1..AX-7), D-204, D-206, D-207, D-214`
  - `UPSTREAM_VERSIONS:` `CH v1.0 (2026-12-03), SL-04 v0.4 (2026-12-02)`
  - `LAST_VALIDATED:` `2026-12-10`
  - `GATE_STATUS:` 🟡 CONDITIONAL PASS (QG-1) <!-- ENUM: "🟡 Draft", "🟢 PASS (QG-1)", "🟡 CONDITIONAL PASS (QG-1)", "🟠 REVISE (QG-1)", "⏸️ HOLD (QG-1)", "🔄 PIVOT (QG-1)", "🔴 REJECT (QG-1)" -->
  - `PACKAGING_STATUS:` `PACKAGING-LOCKED`
  - `INVALIDATED_BY:` `None`
  - `REVALIDATION_REQUIRED:` `No`

---

## 1. Hợp đồng Khán giả & Bảy Câu hỏi Sàng lọc (`RULE-01-AUDIENCE-CONTRACT`, `RULE-01-NARRATIVE-ENGINE`)

### 1.1. Hợp đồng Khán giả (`Audience Contract` — truyền xuống Tầng 3, 4, 5)
<!-- REQUIRED: AUDIENCE_CONTRACT -->
| Trường (`Field`) | Khai báo cụ thể cho tập này |
| :--- | :--- |
| **`Target Audience` (từ Layer 0)** | `International-EN` (người học ESL/EFL trình độ `A2→B1` toàn cầu, bao gồm người Việt; `CH-1`, `CH-2` *No Vietnamese Narration*) |
| **`Primary Viewer`** | Người trưởng thành/sinh viên `A2→B1` hiểu cấu trúc cơ bản nhưng hay lúng túng khi kế hoạch bị hủy hoặc đổi phút chót trong giao tiếp đời thực |
| **`Channel Familiarity`** | `New viewer` (Pilot 01 đầu tiên của kênh) |
| **`Subject Familiarity`** | `Beginner`–`General knowledge` (biết tiếng Anh cơ bản như *cancel, busy, maybe*, chưa quen sắc thái tự nhiên của `CK-01..CK-05`) |
| **`Language Accessibility`** | `International English (ESL-friendly)` — hội thoại tự nhiên tốc độ vừa phải (`A2→B1`), `0` lời dẫn tiếng Việt (`CH-2`), phụ đề Việt/đa ngữ chỉ là `CC` tùy chọn |
| **`Discovery Context`** | `Browse` / `Suggested` (Long-form `16:9`) + `Shorts feed` (`9:16` trích đối lập `1` tình huống từ tập chính) |
| **`Viewer Intent`** | Muốn xem một câu chuyện comic hài hước đời thường mà không bị cảm giác "ngồi học bài giảng ngữ pháp", rồi bất ngờ nhận ra mình tự hiểu hết cả `5` cụm câu |
| **`Prior Knowledge Floor & Ceiling`** | **Tối thiểu được phép giả định:** Biết từ vựng cơ bản (`Friday, coffee, work, sorry, weekend`). · **Trần chuyên sâu phù hợp:** Không dùng thành ngữ quá cổ hay tiếng lóng vùng miền hẹp ngoài `5` cụm mục tiêu `CK-01..CK-05` |
| **`Cultural Sensitivity / Perspective`** | Bối cảnh quán café đô thị, làm việc, nhắn tin hủy hẹn phổ quát; không mặc định văn hóa riêng của Mỹ hay Anh |
| **`Standalone Requirement`** | Tự hiểu được `100%` không cần xem tập khác (`AX-6`) |
| **`Assumption Status`** | `Plausible` (đã có nền giọng `S-1` & `Spike S-2`, nhưng độ hiểu `A38` trên người học thật chỉ kiểm chứng sau `EPIC-038C`) |

### 1.2. Bảy Câu hỏi Sàng lọc Chủ đề (`Screening Questions`)
<!-- REQUIRED: SEVEN_SCREENING_QUESTIONS -->
1. **Điểm neo cụ thể (Concrete Anchor):** `5` cụm giao tiếp khi vỡ kế hoạch cuối tuần (`CK-01` *I ended up...*, `CK-02` *It was pretty chill.*, `CK-03` *Something came up.*, `CK-04` *Can we take a rain check?*, `CK-05` *Let's play it by ear.*) neo qua tình huống đời thực của `Gemma` (`Jessica`) & `Cap` (`Mark`) (`PRE-SRC-01`, `PRE-SRC-02`).
2. **Cơ chế Dẫn chuyện & Điểm xuất phát Khán giả (`Narrative Engine` — `RULE-01-NARRATIVE-ENGINE`):**
   - *Cơ chế dẫn chuyện chọn lọc (công cụ biên tập, cho phép Hybrid):* `Hybrid: Human Conflict + Transformation` (một cuộc hẹn tối thứ Sáu bị kẹt deadline bất ngờ kéo theo chuỗi hiểu lầm nhẹ, xoay kế hoạch sang cuối tuần và kết thúc ở quán café sáng thứ Bảy).
   - *Trạng thái điểm xuất phát khán giả (`Audience Starting Point`):* `PLAUSIBLE` (người học `A2→B1` thường chỉ biết nói *"I am busy, sorry I cancel"* nhưng chưa nối được mạch hủy hẹn lịch sự – giữ hòa khí – xoay phương án mới).
   - *Cấu trúc tò mò:* `Observable Anchor` (tin nhắn *"Something came up..."* lúc `17:55` thứ Sáu khi `Gemma` đã sẵn sàng đi) → `Verified Discovery / Mechanism` (diễn biến hành động + giọng điệu `CH-6` + Foley SFX cho thấy rõ ý định & sắc thái từng cụm qua *Contextual Variation*) → `Curiosity Gap` (liệu `Cap` có bùng kèo thật hay có cú twist chuộc lỗi sáng hôm sau, và người xem tự bật ra câu đáp ở pha *Participate* / *Transfer* `AX-4`, `AX-7`).
3. **Câu hỏi cốt lõi (`Central Question`):** Khi một cuộc hẹn cuối tuần bị vỡ phút chót, `5` cụm tiếng Anh tự nhiên (`CK-01..CK-05`) thể hiện sắc thái **lịch sự, không gây căng thẳng và giữ mở cơ hội hẹn lại** như thế nào hoàn toàn qua tình huống mà **không cần một câu giải thích tiếng Việt nào**?
4. **Sơ bộ Chứng cứ & Bản quyền (`Evidence & Rights Summary`):** `PRE-SRC-01..03` đã đọc trực tiếp; `100%` nhân vật/cảnh dựng nội bộ bằng `vidkit.comic` + `6/6` `Character Bundles` (`C1`, `R-47`). **Lỗ hổng cho Layer 2:** chưa tra định nghĩa/collocation từ điển Anh–Anh (`Oxford / Cambridge`) cho từng cụm `CK-01..CK-05` (`QA-1`), và chưa chốt danh sách Foley SFX `CC0` sạch bản quyền (`C1`, `D-113`) theo phản hồi `Spike S-2`.
5. **Sức hút Đúng Định dạng & Giá trị Người xem (`Format-Matched Pull & Viewer Value`):**
   - *Theo `DUAL-SPLIT` (`LONG-FIT` `~4 phút` + `1` `SHORT` trích thử):*
     - **Long (`16:9`):** Title + Thumbnail đối lập tâm trạng *Gemma háo hức chuẩn bị đi vs Cap kẹt bug lúc 17:55*; `0:00–0:30` mở ngay bằng tiếng chuông tin nhắn + phản ứng `Gemma` (`AX-1`, không mở bằng định nghĩa).
     - **Short (`9:16`):** Cắt `1` tình huống đối lập *"Something came up — Can we take a rain check?"* (`0–3s` hook hình ảnh + SFX tin nhắn/thở dài, payoff hài ngắn).
   - *Hai engine trong cùng hành trình:* **Knowledge Engine:** nắm trọn ranh giới dùng `CK-01..CK-05` qua ngữ cảnh sống (`AX-2`, `AX-3`). **Entertainment Engine:** *sitcom timing* `Gemma` (năng lượng cao, bốc đồng) × `Cap` (tỉnh bơ, thực tế) + SFX Foley phong phú + cú twist cuối tuần. **Narrative Engine:** chuỗi `Experience → Discover → Reinforce → Participate → Transfer` (`CH-3`).
   - *Giá trị Người xem (`Viewer Value`):* **Click Promise:** Xem chuyện hủy kèo cuối tuần quen thuộc nhưng bằng tiếng Anh tự nhiên. · **Viewing Value:** Hiểu ngay tình huống nhờ nét vẽ comic & diễn xuất giọng. · **Payoff Value:** Tự nhận ra mình hiểu hết `5` cụm mà không cần dịch (`AX-6`). · **Memory Value:** Nhớ gắn với tình huống cụ thể (`rain check`, `play it by ear`). · **Channel Value:** Xác lập bản sắc *Zodiac Urban Pop* (`BP-20`) + đo tải giờ thật `KPI-7` (`R-42`, `C3`).
6. **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** Khi phải hủy hoặc dời hẹn ngoài ý muốn, người bản xứ không dùng từ nặng nề như *"cancel"* mà nối chuỗi `Something came up` → `take a rain check` → `play it by ear` để giữ sự thoải mái cho cả hai bên.
7. **Kết luận Định dạng, Thời lượng Tự nhiên & Phạm vi Layer 0:**
   - *Format Fit:* `DUAL-SPLIT` (`1` tập chính `16:9` + `1` Short `9:16` cắt thử theo `EPIC-038B` Scope).
   - *`ESTIMATED_NATURAL_RUNTIME`:* `~4.0–5.0 phút` cho tập dài (`5` cụm qua `3` hồi tình huống + `1` pha *Participate/Transfer*); `~25–35s` cho Short trích thử · *`Padding Risk`:* `LOW`.
   - *Scope Layer 0 & Ràng buộc `EPIC-038B`:*
     - Rủi ro theo dõi: `R-42` (tải giờ `KPI-7` so với trần `C3 = 35 giờ/tuần`), `R-43` (khác biệt nội dung `SRC-228`), `R-44` (*Split-Attention* & hiểu không cần dịch `A38`/`A41`), `R-45`/`R-46`/`R-47` (`0%` trẻ em, `100%` nguyên bản `C1`).
     - Ranh giới `AMN-15 DS-1..DS-5`: `DS-1` Không lời dẫn Việt (`CH-2`), `DS-2` `Show, Don't Explain` trong phần *Story Experience* & bổ sung **Spoken Chapter Orientation** bằng tiếng Anh A2–B1 tự nhiên (giọng `Jessica` hiện hành) tại ranh giới các chương học (`v2.21` Revision, không biến thành bài giảng ngữ pháp), `DS-3` *Sitcom Voice Acting & Sound Direction* (`CH-6`), `DS-4` *Master-Frame-First* `vidkit.comic` (`D-207`, không skeletal), `DS-5` *LINT-COMIC-SPLIT-ATTENTION* (`0` hiệu ứng nổ đè cụm mục tiêu).
     - Quy chuẩn `C5` (`SRC-228` nguyên bản, `"Narration: AI voice"` trong mô tả, `Not made for kids`) & `AX-1..AX-7`.

---

## 2. Sổ Bằng chứng Sơ bộ & Khả thi Thị giác – Sản xuất (`RULE-01-PRELIMINARY-EVIDENCE`, `RULE-01-FORMAT-AND-PRODUCTION`)

### 2.1. Sổ Bằng chứng Sơ bộ (`Preliminary Evidence Ledger` — chuyển giao `PRE-SRC-xx -> SRC-nnn` sang Tầng 2)
<!-- REQUIRED: PRELIMINARY_EVIDENCE_LEDGER -->
| Mã nguồn sơ bộ | Đường dẫn / Định danh (`URL / Locator`) | Loại nguồn | Mức tiếp cận (`Access Status`) | Mệnh đề được hỗ trợ (`Supported Claim`) | Độ mạnh (`Direct / Indirect / Contextual`) | Giới hạn đã biết (`Known Limitation`) | Khoảng trống cho Tầng 2 (`Research Gap`) |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| `PRE-SRC-01` | [Learning-Coverage-Matrix-MVP20.md](../../Research/Learning-Coverage-Matrix-MVP20.md) | Project design doc | `Full` | Tập `L1` phủ `CK-01..CK-05` theo `5` chức năng giáo dục `SL-04` | `Direct` | Bản quy hoạch nội bộ, chưa qua test người học thật `A38` | Tra từ điển Anh–Anh (*Oxford / Cambridge*) xác minh nghĩa & collocation từng cụm (`QA-1`) |
| `PRE-SRC-02` | [S1_voice-and-linguistic-qa.md](../../Research/S1_voice-and-linguistic-qa.md) | Internal QA & audio test | `Full` | Cặp giọng `Jessica` + `Mark` đọc tự nhiên đoạn đối đáp `CK-01..CK-05` (Khối B, owner nghe đạt `2026-12-02`) | `Direct` | Mới test mẫu hội thoại ngắn, chưa có SFX Foley | Xây dựng bảng *Sound Direction* (`CH-6`) + kho SFX `CC0` đầy đủ hơn `S-2` |
| `PRE-SRC-03` | [S2_cvls-coffee-spill-spike.md](../../Research/S2_cvls-coffee-spill-spike.md) | Spike benchmark | `Full` | `vidkit.comic` đạt `45.57 ms/khung` thuần CPU (`1080p`), `~0.98 giờ / 15s`; `SplitAttentionRule` đạt `0` lỗi | `Direct` | Đo trên `15s` `4` beats; tập `4` phút cần tái sử dụng nền & biến thể layer để giữ tải dưới `C3` | Xác định số lượng *Master Frame* tối ưu cho `4` phút để không vượt trần `C3` |

- **Phân định trạng thái hiện tại:** `Verified Observations` (`PRE-SRC-01..03` đã đọc trực tiếp; cặp giọng `Jessica + Mark` và tốc độ render `vidkit.comic` đã đo thật) · `Provisional Narrative Hypothesis` (câu chuyện vỡ kèo thứ Sáu + xoay kế hoạch sáng thứ Bảy truyền đạt đủ `CK-01..CK-05` không cần dịch) · `Unknowns` (độ hiểu `A38` trên người học thật; giờ sản xuất trọn tập `4` phút `KPI-7`; nguồn SFX `CC0` cụ thể).

### 2.2. Đánh giá Khả thi Hình ảnh Cấp Chiến lược (`Visual Feasibility`)
| Hạng mục | Đánh giá sơ bộ (không viết shot list hay áp đặt animation lên Tầng 3) |
| :--- | :--- |
| **Hero Visual & Availability** | Bộ `6/6` `Character Bundles` (`gemma`, `cap`, `rio`, `leo`, `archer`, `libby`) đã sẵn sàng kèm `ref_plates` (`BP-20`); `Spike S-2` đã chứng minh tạo `Master Frame` `1080p` đồng nhất bằng prompt + Owner gen. |
| **Primary / Comparative / Contextual Visuals** | Khung cảnh căn hộ tối thứ Sáu, góc làm việc bug laptop, quán café sáng thứ Bảy (`ref-09` đã có trong `visual-references/samples/`). |
| **Visual Diversity / Repetition / Resolution Risks** | Nguy cơ lặp cảnh nếu `4` phút chỉ đứng một góc bàn; cần luân chuyển `2–3` bối cảnh + cận cảnh biểu cảm (`Master-Frame-First` + tách lớp `2.5D`). |
| **Rights Risk & Public vs Commercial Distinction** | Hình ảnh do dự án tự tạo `100%` (`C1`, không rủi ro bản quyền bên thứ ba); riêng **SFX Foley & BGM** phải xác minh nguồn `CC0` / giấy phép thương mại YouTube (`D-113`, `Tầng 2`). |
| **Reconstruction / AI Illustration Dependency** | `100%` minh họa comic 2D đồng nhất theo `Character Consistency Bible v1.1` (`D-207`, không dùng tư liệu bên thứ ba, không skeletal). |
| **Missing Critical Assets** | Cần sinh bộ *Master Frame* theo storyboard ở Layer 6 (Owner thực hiện theo `.agents/rules/image-generation.md`) và kho SFX Foley `CC0` ở Layer 2/6. |
| **Visual Feasibility Verdict** | `VISUAL-RICH` (chờ xác minh nguồn SFX `CC0` ở Layer 2) |

---

## 3. Đóng gói Thử nghiệm (`PACKAGING-CANDIDATE` — `RULE-01-PACKAGING-AND-VALUE`)

> Hai phương án dưới đây thuộc lượt duyệt QG-1 lịch sử. Các title Long EN hiện hành dùng [Publish Pack v1.2](long/en/publish/Publish-Pack.md) và [Learner-Centric Packaging](../../rules/01_EDITORIAL_RULES.md#learner-centric-packaging).

**Thử nghiệm Short EN theo D-230.** Người học mới nhận ra nhu cầu xin gặp vào dịp khác ở đầu clip. CK-04 là mục tiêu chính, còn việc công việc phát sinh và lịch mới tạo ngữ cảnh. Gemma tự trào bằng cú match cut sau khi chốt lời hẹn. Fit 9:16 khoảng 21,5 giây là dự toán. Khóa thiết kế và kiểm nhịp trước khi áp dụng. [Blueprint Short v1.3](short/03_DIRECTOR_BLUEPRINT.md).

<!-- REQUIRED: PACKAGING_STRESS_TEST -->
- **Trạng thái đóng gói:** `PACKAGING-CANDIDATE`
- **Độ tin cậy dự báo hiệu quả (`Performance Confidence`):** `Unvalidated` (`EDITORIAL ESTIMATE`, chờ kiểm chứng ở `EPIC-038C`)

| Phương án Đóng gói | Tiêu đề ứng viên (`≤ 55` ký tự) | Số ký tự | Lời hứa nội dung thực tế (`Factual Promise`) | Ý tưởng Hình ảnh (`Thumbnail 16:9` / `Short 9:16`) | Kiểm tra `[RED-*]` |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Phương án A** | `When Weekend Plans Fall Through` | `31` | Câu chuyện tối thứ Sáu vỡ kèo và cách nói hủy/dời hẹn tự nhiên (`CK-01..CK-05`) không cần dịch | Chia đôi khung: bên trái `Gemma` háo hức cầm túi sắp đi, bên phải `Cap` mặt căng bên laptop báo lỗi `17:55` | `Pass` |
| **Phương án B** | `Can We Take a Rain Check? (Real English)` | `41` | Tình huống dùng `5` cụm dời hẹn tự nhiên trong giao tiếp bạn bè | Cận cảnh tin nhắn *"Something came up..."* + phản ứng bất ngờ của `Gemma`, không chữ Việt | `Pass` |

---

## 4. So sánh Góc Tiếp cận & Độ Phức tạp Sản xuất (`RULE-01-TRADE-OFF`)

<!-- REQUIRED: ANGLE_COMPARISON_TABLE -->
- **Góc tiếp cận được chọn:** **Phương án B — Câu chuyện liên hoàn 3 hồi (`Gemma × Cap` tối thứ Sáu → sáng thứ Bảy) + pha *Transfer* cuối tập.**
- **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** Khi phải hủy hoặc dời hẹn ngoài ý muốn, người bản xứ không dùng từ nặng nề như *"cancel"* mà nối chuỗi `Something came up` → `take a rain check` → `play it by ear` để giữ sự thoải mái cho cả hai bên.

| Phương án | Lăng kính & Cơ chế dẫn chuyện | Sức hút & Độ sâu (`Audience Appeal / Narrative`) | Tin cậy Bằng chứng & Hình/Quyền (`Evidence / Visual / Rights`) | Độ khó Nghiên cứu, Sản xuất & Rủi ro Sửa lại | Tiềm năng Lâu bền & Hợp kênh (`Evergreen / Channel Fit`) | Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Phương án A** | `5` tiểu phẩm rời rạc cho `5` cụm (`Situation Anthology`) | Mạch rời rạc, khó giữ người xem hết `4` phút; ít *running gag* | Cần nhiều bối cảnh khác nhau → dễ đội số Master Frame | Research: `LOW` · Prod: `HIGH` (nhiều cảnh riêng) · Revision: `MED` | Thấp hơn (khó gắn kết nhân vật) | ⚪ Loại |
| **Phương án B** | **1 câu chuyện liên hoàn 3 hồi (`Human Conflict + Transformation`)** với `Gemma × Cap` (`L1`) | Cao: có mâu thuẫn (`17:55` báo bận), hiểu lầm nhẹ, gỡ nút và *Transfer* cuối tập (`AX-1..AX-7`) | Cao: tái sử dụng `2–3` bối cảnh chính (`Master-Frame-First`), giọng `Jessica + Mark` đã duyệt ở `S-1` | Research: `LOW` · Prod: `MED` (kiểm soát được số Master Frame) · Revision: `LOW` | Rất cao: đúng format chuẩn `SL-04` (`L1` của `MVP 20`) | 🟢 **Chọn** |

---

## 5. Phạm vi Biên tập, Bằng chứng Trái chiều & Chống Trùng lặp Series (`RULE-01-RAZOR-AND-COUNTER`, `RULE-01-SERIES-BOUNDARY`)

<!-- REQUIRED: SCOPE_BOUNDARIES -->
- **Tập trung vào (`In-Scope`):**
  1. Dẫn dắt tự nhiên `5` cụm mục tiêu `CK-01..CK-05` (`I ended up...`, `It was pretty chill.`, `Something came up.`, `Can we take a rain check?`, `Let's play it by ear.`) qua `1` mạch truyện thống nhất.
  2. Thiết kế đủ `5` chức năng giáo dục (`Experience → Discover → Reinforce → Participate → Transfer`) không dùng lời dẫn tiếng Việt (`DS-1`, `DS-2`).
  3. Lớp âm thanh Foley SFX phong phú + kiểm *Split-Attention* (`DS-3`, `DS-5`).
- **Loại trừ (`Out-of-Scope`):** Giảng ngữ pháp chia thì quá khứ của `ended up`, bài tập dịch Việt–Anh, hook *"Đừng nói X"*, mở thêm nhân vật mới chưa có giọng ElevenLabs duyệt.
- **Bối cảnh Bắt buộc (`Required Context`):** Thể hiện rõ mức độ thân mật giữa bạn bè (`Gemma` & `Cap`) để người học hiểu `take a rain check` / `pretty chill` dùng tự nhiên trong giao tiếp thân mật–bán trang trọng, không dùng cho văn bản pháp lý.
- **Bằng chứng Trái chiều Bắt buộc (`Mandatory Counter-Evidence`):**
  - *Ngữ dụng:* `Can we take a rain check?` đôi khi bị người nghe hiểu là lời từ chối khéo vĩnh viễn nếu **không** đi kèm đề xuất thời điểm hoặc thái độ ấm áp (`play it by ear` + hành động chủ động hẹn lại hôm sau) — kịch bản phải thể hiện rõ sự chân thành của `Cap` để tránh hiểu sai thành né tránh.
  - *Giáo dục (`A38`):* Không có lời dẫn tiếng Việt có thể khiến người học `A2` yếu trượt nghĩa cụm `take a rain check` (thành ngữ bóng chày Mỹ) nếu hình ảnh/ngữ cảnh không làm rõ ý *"hẹn dịp khác"* — bắt buộc kiểm tra điểm này ở Layer 2 & 3.
- **Chống trùng lặp Series (`[RULE-01-SERIES-BOUNDARY]`):** Tập mở đầu `L1` của `MVP 20`; tách biệt hoàn toàn với `Spike S-2` (quán café đổ cà phê — `"I didn't mean to"`), không lặp lại cốt truyện đổ cà phê.

### 5.1. Insight, Trải nghiệm người xem & Truy vết mục tiêu

| Trường | Nội dung |
| :--- | :--- |
| Insight | Khi phải hủy hoặc dời hẹn ngoài ý muốn, người bản xứ không dùng từ nặng nề như *"cancel"* mà nối chuỗi `Something came up` → `take a rain check` → `play it by ear` để giữ sự thoải mái cho cả hai bên. |

## Trải nghiệm người xem
| Mã | Trải nghiệm mục tiêu trong Pilot 01 |
| :--- | :--- |
| AX-1 | Ngay `0:00–0:20` bước vào tình huống tin nhắn hủy kèo lúc `17:55` (*Experience*), không mở bằng giải thích |
| AX-2 | Hiểu `CK-01..CK-05` trực tiếp qua biểu cảm, hành động & ngữ cảnh biến thiên (*Contextual Variation*), `0` lời dẫn Việt |
| AX-3 | Cảm nhận rõ sự ấm áp, lịch sự và thái độ chân thành của `Cap` qua giọng `Mark` và biểu cảm |
| AX-4 | Pha `POV` `4.0s` cuối tập (*Participate / Meaningful Recall*) để người xem tự bật ra câu đáp |
| AX-5 | Nghe rõ nối âm, ngữ điệu tự nhiên (`Jessica` + `Mark`) đạt chuẩn `A2→B1` không cần bản dịch |
| AX-6 | Xem trọn tập độc lập `100%` (*Discovery Order*) và rời video với cảm giác tự hiểu trọn câu chuyện |
| AX-7 | Vận dụng được `take a rain check` / `play it by ear` vào tình huống mới ở pha *Transfer* cuối tập |

## Truy vết mục tiêu
| Mã | Đáp ứng ở Pilot 01 |
| :--- | :--- |
| O1 | Đo dữ liệu thực tế `Pilot 01` (`16:9` + `1` Short) làm đầu vào cho `EPIC-038C` |
| O2 | `100%` kịch bản, giọng AI và hình ảnh `vidkit.comic` tự làm (`C1`, `SRC-228`) |
| O3 | Đo giờ thật từng khâu AI & Owner vào `Results.md` (`KPI-7`, `R-42`) |
| O4 | Đủ `5` chức năng giáo dục + `AX-1..AX-7` |
| O5 | Lập đủ `Publish-Pack.md` (`"Narration: AI voice"`, `Not made for kids`) trước `HG-3` |
| AC1 | Pilot 01 hoàn chỉnh (`Long` + `Short`) để kiểm chứng ngách `AMN-15` |
| AC3 | Giờ làm thực tế nằm trong trần `C3 = 35 giờ/tuần` |
| AC4 | Người xem `A2→B1` hiểu trực tiếp qua ngữ cảnh không cần dịch (`A38`) |
| AC5 | Sẵn sàng xuất bản an toàn (`Publish-Pack.md` + `prepublish.py` `0` FLAG) |
| AC6 | Đầy đủ hồ sơ từ `01` đến `08` truy vết được trên `wip/amn15` |

---

## 6. Hợp đồng Bàn giao Nghiên cứu sang Tầng 2 (`Research Handoff Contract` — `RULE-01-HANDOFF-AND-GATE`)

<!-- REQUIRED: RESEARCH_HANDOFF_CONTRACT -->
| Hạng mục Bàn giao | Nội dung ràng buộc cho Tầng 2 (`WORKFLOW_02`) |
| :--- | :--- |
| **`CENTRAL QUESTION`** | Làm sao `5` cụm `CK-01..CK-05` tự bộc lộ đúng nghĩa và sắc thái giữ hòa khí khi vỡ kế hoạch cuối tuần hoàn toàn qua ngữ cảnh + diễn xuất (`No Vietnamese Narration`)? |
| **`WORKING NARRATIVE HYPOTHESIS`** | Mạch truyện 3 hồi (`Gemma × Cap` tối thứ Sáu → sáng thứ Bảy) đủ ngữ cảnh hình ảnh và âm thanh để người học `A2→B1` tự hiểu cả `5` cụm mà không cần giải thích tiếng Việt. |
| **`VERIFIED OBSERVATIONS` & `PRE-SRC` MAP** | Kế thừa `PRE-SRC-01` (`MVP 20 L1`), `PRE-SRC-02` (`S-1` Khối B `Jessica + Mark`), `PRE-SRC-03` (`S-2` `45.57 ms/khung`) thành `SRC-553..SRC-555`. |
| **`ESSENTIAL CLAIMS`** | (1) Định nghĩa & collocation chính xác của `CK-01..CK-05` từ từ điển Anh–Anh (`Oxford / Cambridge`); (2) Bẫy nghĩa của `take a rain check` (từ chối khéo vs dời hẹn thật); (3) Danh sách SFX Foley & BGM có giấy phép `CC0` / thương mại YouTube hợp lệ (`D-113`). |
| **`OPEN QUESTIONS` & `ALTERNATIVE EXPLANATIONS`** | `take a rain check` có cần một gợi ý thị giác rõ hơn (ví dụ tờ lịch / tin nhắn dời sang thứ Bảy) để người học `A2` không hiểu nhầm là *"kiểm tra thời tiết"*? |
| **`DISCONFIRMATION CRITERIA` (Tiêu chí Phản chứng)** | Nếu kiểm tra ngữ dụng cho thấy `take a rain check` không thể tự hiểu qua ngữ cảnh hình ảnh thông thường ở mức `A2` dù đã thêm gợi ý thị giác, phải đơn giản hóa ngữ cảnh hoặc thêm *English-only visual cue* rõ hơn (theo ngoại lệ có kiểm soát `SL-04 §1a`). |
| **`MINIMUM VISUAL & RIGHTS REQUIREMENTS`** | Xác minh `0` tư liệu bên thứ ba có bản quyền (`C1`); mọi SFX Foley & BGM tải về phải ghi rõ URL, tên tác giả/nguồn và giấy phép `CC0` / `YouTube Audio Library` trong `02_SOURCE_DOSSIER.md`. |
| **`OUT-OF-SCOPE` (Nhánh tránh sa đà)** | Không nghiên cứu lịch sử bóng chày của thành ngữ *rain check* quá `1` câu nền; không mở rộng sang `CK-06..CK-20`. |
| **`RESEARCH BUDGET` & `STOP CONDITIONS`** | **Ngân sách nghiên cứu:** `<= 0.5 giờ` (tra từ điển chuẩn + xác minh nguồn SFX `CC0`). · **Điều kiện dừng:** Đủ `5/5` hồ sơ cụm từ điển + `1` bộ nguồn SFX `CC0` sạch bản quyền. |
| **`ESCALATION CONDITIONS` & `REVERSE-SYNC TRIGGERS`** | Nếu không tìm được SFX `CC0` sạch hoặc phải mua gói trả phí → hỏi Owner (`Tier C`); nếu cần đổi cụm `CK-04` → quay về `QG-1`. |

---

## 7. Đánh giá Cổng `QG-1` (`Group A / B / C` & Trạng thái Đa trị)

<!-- REQUIRED: QG1_EVALUATION_CHECKLIST -->
| Mã tiêu chí | Nhóm | Trạng thái | Bằng chứng & Lập luận (`Evidence & Reasoning`) | Rủi ro còn mở (`Unresolved Risk`) | Hành động bắt buộc & Tầng phụ trách |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `[QG1-CRIT-01]` Layer 0 Binding & Precedence | A | `PASS` | Bám sát `CH-1..CH-6`, `AX-1..AX-7`, `DS-1..DS-5`, `C1/C5`, `D-204`, `D-207` | Không | Duy trì ở các tầng sau |
| `[QG1-CRIT-02]` Audience Contract & Starting Point | A/B | `PASS` | Xác định rõ `International-EN` (`A2→B1`), `PLAUSIBLE`, không bịa *Default Viewer Belief* | Chưa test `A38` trên người học thật | Đo ở `EPIC-038C` |
| `[QG1-CRIT-03]` Narrative Engine (No Forced Paradox) | B | `PASS` | `Hybrid: Human Conflict + Transformation` tự nhiên với kịch bản vỡ kèo | Không | Truyền sang Layer 3 |
| `[QG1-CRIT-04]` Preliminary Evidence & Assumptions | A/C | `CONDITIONAL` | Đã đọc trực tiếp `PRE-SRC-01..03`; còn thiếu tra từ điển Anh–Anh `CK-01..05` & nguồn SFX `CC0` | Hiểu sai sắc thái `take a rain check` | **Layer 2** tra từ điển chuẩn & khóa nguồn SFX `CC0` |
| `[QG1-CRIT-05]` Angle Trade-off & Complexity | B | `PASS` | So sánh 2 phương án, chọn `1` câu chuyện liên hoàn 3 hồi để kiểm soát số Master Frame (`R-42`) | Tải giờ `4` phút chưa đo thật | Đo `KPI-7` ở `Results.md` |
| `[QG1-CRIT-06]` Packaging Candidate, Value & Takeaway | B/C | `PASS` | 2 phương án tiêu đề `31` & `41` ký tự (`≤ 55`), `Performance Confidence: Unvalidated`, `Takeaway Insight` cụ thể | Chưa kiểm chứng CTR thật | Giữ `PACKAGING-CANDIDATE` tới `HG-1` |
| `[QG1-CRIT-07]` Format Fit, Visual & Rights Feasibility | B/C | `CONDITIONAL` | `DUAL-SPLIT` + `VISUAL-RICH` (`6/6` bundles sẵn sàng); cần xác minh giấy phép SFX `CC0` | Giấy phép âm thanh ngoài | **Layer 2** lập bảng quyền SFX `CC0` |
| `[QG1-CRIT-08]` Scope, Counter-Evidence & Series | A/B | `PASS` | Đã đưa bẫy nghĩa `take a rain check` và rủi ro `A2` vào `Mandatory Counter-Evidence` | Không | Layer 3 thiết kế visual cue rõ |
| `[QG1-CRIT-09]` Research Handoff, Separation & Gate | A/C | `PASS` | Đủ `Research Handoff Contract`, không viết lời thoại/shot list trong Layer 1 | Không | Chuyển Layer 2 |

- **Quyết định Cổng `QG-1` (`Gate Verdict`):** `CONDITIONAL PASS`
- **Điều kiện bắt buộc (`CONDITIONAL PASS` — CẤM qua Tầng 3 khi chưa giải quyết):**
  - *Chưa giải quyết:* (1) Xác minh định nghĩa & collocation Anh–Anh (`Oxford / Cambridge`) cho `CK-01..CK-05` (`QA-1`); (2) Xác minh danh sách SFX Foley & BGM `CC0` sạch bản quyền cho YouTube (`D-113`, `C1`). · *Tầng chịu trách nhiệm:* `Layer 2` · *Bằng chứng cần thu:* `02_SOURCE_DOSSIER.md` với bảng claim `F/I/H/U` cho `CK-01..CK-05` và bảng quyền SFX `CC0` (`Verified`). · *Tiêu chí hoàn thành:* `0` lỗ hổng `Essential Claims`, `0` mục bản quyền chưa rõ (`Tier C`). · *Hành động nếu không đạt:* `PIVOT` ngữ cảnh cụm từ hoặc hỏi Owner (`Tier C`).
