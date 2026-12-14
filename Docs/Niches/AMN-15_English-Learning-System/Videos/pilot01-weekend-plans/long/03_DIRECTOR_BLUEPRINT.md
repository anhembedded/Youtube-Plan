# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1)

## 0. Addendum trình duyệt cho v2.37 · 2026-12-14

Bản đang phản biện là [bản dài bảy chương](04_STORY_ARCHITECTURE.md#0-bản-đồ-cấu-trúc-thực-tế-v239--2026-12-14) dài 12:55,5 ở 1080p30. Lời hứa năm cụm tiếng Anh qua chuyện Gemma và Cap vẫn là trục của bản này. Bản dựng bổ sung Notebook có ví dụ, Story Replay, Signature Outro, và Leo (Archel) ở cảnh quán. HG-1 ở đầu file thuộc bản thiết kế ban đầu. Addendum mô tả cut đang có để Owner quyết định về phần mở rộng. [Review v2.37](../owner-review/qg7-v237/review.html).

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Một tập sitcom hoạt họa `~4–5 phút` (`1920×1080 @ 24 fps`, *Zodiac Urban Pop*, **No Vietnamese Narration**) đưa người học `A2→B1` đi qua trọn vẹn một cú vỡ kèo tối thứ Sáu của `Gemma` (`Jessica`) và `Cap` (`Mark`) cho tới sáng thứ Bảy — để người xem **hiểu trực tiếp `5` cụm `CK-01..CK-05` qua tình huống, biểu cảm, Foley SFX và khoảng lặng *deadpan*** mà không cần một lời giải thích tiếng Việt nào.
- **Điều kiện đầu vào:** `01_EDITORIAL_DIRECTION v1.0` (`QG-1 CONDITIONAL PASS`), `02_SOURCE_DOSSIER v1.0` (`QG-2 CONDITIONAL PASS` — đã xác minh `5/5` cụm qua Cambridge `SRC-556`; còn `1` điều kiện mở là khóa tệp Foley SFX `CC0` `VA-04` trước `HG-2`).
- **Ràng buộc định dạng & ngách:** `CH-1..CH-6`, `AX-1..AX-7`, `DS-1..DS-5`, `C1/C5`, `D-204`, `D-207` (*Master-Frame-First* trên `vidkit.comic`, `0` skeletal, `0` hiệu ứng nổ đè lên cụm mục tiêu `LINT-COMIC-SPLIT-ATTENTION`, `Not made for kids`, `"Narration: AI voice"`).
- **Phụ thuộc trọng yếu:** (1) Owner duyệt `HG-1` & khóa `PACKAGING-LOCKED`; (2) Ở Layer 6 cần khóa tệp Foley SFX `CC0` (`VA-04`) + Owner sinh bộ *Master Frame* theo prompt (kiểm soát `<= 10–12` *Master Frame* tái sử dụng lớp để giữ tải dưới trần `C3`).

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| `Show, Don't Explain` & `Contextual Variation` (`CH-3`) | Chuỗi vỡ kèo & xoay kế hoạch giữa `Gemma` và `Cap` (`CK-01..CK-05`) | Cho thấy rõ ranh giới sử dụng thân mật, thiện chí và linh hoạt của cả `5` cụm (`F-01..F-05`, `I-01`) |
| `Sitcom Voice Acting & Sound Direction` (`CH-6`) | Tương phản năng lượng `Gemma` (bốc đồng, háo hức) × `Cap` (điềm tĩnh, *deadpan*) | Tạo *Entertainment Engine* và làm rõ sắc thái ngữ điệu không cần dịch (`SRC-554`, `SRC-555`) |

**`[HUM-SCHEMA]`:** `Gemma` (`23t`, `164 cm`, giọng `Jessica`) & `Cap` (`182 cm`, giọng `Mark`) là `2` nhân vật hư cấu chuẩn hóa trong `Character Consistency Bible v1.1` (`VA-01`). Không gán sự kiện lịch sử có thật (`N/A` nhân vật đời thực).

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo của video:** Giữ nguyên phong cách *Zodiac Urban Pop* (`BP-20`), nhịp kể *Watch & Discover* sống động (`AX-1`), `0` lời dẫn tiếng Việt (`CH-2`), `0` hook *"Đừng nói X"*. Nâng cấp mạnh lớp âm thanh Foley SFX (`VA-04`) so với `Spike S-2` (tiếng mưa, chuông tin nhắn, gõ phím vội, chuông cửa café, tách cà phê) để mỗi hành động đều có sức nặng vật lý.
- **Trình tự khám phá:** Người xem bước thẳng vào sự cố (`17:55` tối thứ Sáu `Gemma` đã xỏ giày sẵn sàng thì nhận tin `"Something came up"`), đoán lý do và cảm xúc của hai người qua biểu cảm + ngữ cảnh, gặp lại cụm câu ở sáng thứ Bảy (`Reinforce`), rồi tự bật câu trả lời ở tình huống `Transfer` cuối tập (`Discovery Before Answer`).
- **Narrative Engine & câu hỏi trung tâm:** `Hybrid: Human Conflict + Transformation` — giải đáp câu hỏi `CK-01..CK-05` giữ hòa khí và mở đường hẹn lại như thế nào hoàn toàn qua ngữ cảnh.
- **Hai engine & payoff thưởng thức:** **Knowledge Engine:** nắm đúng chức năng từng cụm trong chuỗi hủy–dời–kể lại (`F-01..F-05`). **Entertainment Engine:** tương phản *sitcom* giữa sự nôn nóng của `Gemma` và phản ứng điềm tĩnh của `Cap`, cộng tiếng Foley giòn và *deadpan pause*. **Narrative Engine:** khép vòng từ vỡ kèo thứ Sáu sang buổi café thư giãn sáng thứ Bảy.
- **Kết quả nhận thức (`Supported Payoff`):** Người xem tự hiểu `5/5` cụm (`F-01..F-05`, `I-01`) và thử trả lời tình huống `Transfer` cuối tập (`U-01` sẽ kiểm thực nghiệm ở `EPIC-038C`).
- **Hướng đề xuất & đánh đổi:** Chọn **câu chuyện liên hoàn 3 hồi + pha *Transfer* cuối (`10–12` Master Frames tái sử dụng lớp `2.5D`)** thay vì `5` tiểu phẩm rời. *Đánh đổi:* ít thay đổi bối cảnh hơn (`3` bối cảnh: căn hộ Gemma, góc laptop Cap, The Corner Café) nhưng giữ vững tải giờ dưới trần `C3` (`F-06`) và tăng chiều sâu nhân vật.
- **Dấu ấn & biến thể:** Giữ nhịp *Split-Attention* sạch (`0` SFX nổ đè cụm mục tiêu), bong bóng thoại bật đúng nhịp nhấn, và `1.0s` cắt nhạc *deadpan* ở cú chốt hài.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging và cửa mở:** Khung mở `0:00–0:20` khớp trực tiếp **Phương án A** (`When Weekend Plans Fall Through`): nửa khung `Gemma` háo hức soi gương cầm túi, nửa khung đồng hồ `17:55` & màn hình laptop `Cap` báo lỗi đỏ + tiếng chuông tin nhắn (`BUZZ!`). Giữ `PACKAGING-EVIDENCE-COMPATIBLE` cho tới khi Owner ký `HG-1` thành `PACKAGING-LOCKED`.
- **Nhịp & cầu nối độc lập:** Tự hiểu `100%` không cần tập trước (`AX-6`); không nhồi phụ đề Việt cứng lên khung hình (chỉ dùng `CC` tùy chọn).
- **Kết & hành động sau câu chuyện:** Kết bằng pha **Participate / Transfer (`AX-4`, `AX-7`)** dài `~30s`: đặt người xem vào góc nhìn `POV` gặp tình huống dời hẹn mới, chừa **`4.0s`** im lặng gợi nhớ trước khi đưa `1` câu đáp gợi ý tự nhiên.

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng | Người xem học gì và vì sao quan trọng | Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp | Bằng chứng và cấp thông tin |
| :--- | :--- | :--- | :--- |
| **Chặng 1 — Vỡ kèo thứ Sáu (`0:00–1:15`)** | Gặp `CK-03` (*Something came up*) & `CK-04` (*Can we take a rain check?*) khi `Cap` kẹt bug lúc `17:55`, kèm gợi ý lịch thứ Bảy để tránh hiểu nhầm từ chối thẳng (`SF-02`) | Háo hức → Hụt hẫng → Tò mò xem `Gemma` phản ứng ra sao và tối thứ Sáu của cô trôi đi thế nào | `F-01`, `F-03`, `I-01` (Thiết yếu) |
| **Chặng 2 — Tối mưa & Sáng thứ Bảy (`1:15–2:45`)** | Gặp `CK-01` (*I ended up...*), `CK-02` (*It was pretty chill.*) & `CK-05` (*Let's play it by ear.*) khi hai người gặp lại tại *The Corner Café* và kể chuyện tối qua | Ấm áp, hài hước nhẹ (*Gemma* lỡ thức cày phim/nấu ăn hỏng nhẹ nhưng vẫn vui; tương phản *Cap* điềm tĩnh) | `F-02`, `F-04`, `F-05`, `SF-01` (Thiết yếu) |
| **Chặng 3 — Củng cố & Tự đáp (`2:45–4:15`)** | Tái xuất hiện tự nhiên `5` cụm trong biến thể mới (*Reinforce*) + pha `POV` `4.0s` để người học tự bật câu (*Participate / Transfer*) | Cảm giác *"Ủa, mình hiểu hết và tự nói được rồi!"* (`AX-6`, `AX-7`) | `F-01..F-05`, `U-01` (Thiết yếu) |

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác:** *Master-Frame-First* (`vidkit.comic`), tỷ lệ người lớn `7.25–7.75H` (`BP-20`), phân tách rõ ánh sáng ấm của quán café sáng thứ Bảy với ánh đèn màn hình lạnh tối thứ Sáu (`SF-01`).
- **Điểm nhìn thấy được:**

| Khám phá / chuyển biến | Hình cần thấy, loại thể hiện & mã | Sẵn sàng / quyền | Tầng phụ trách & dự phòng |
| :--- | :--- | :--- | :--- |
| Hiểu `take a rain check` là dời hẹn | Tin nhắn + icon lịch chuyển từ *Fri 6PM* → *Sat 10AM* (`T5`) | `🟢 CLEARED` (`VA-02`) | Layer 6 prompt Master Frame + `ExtractedBubbleOverlay` |
| Hiểu `ended up` + `pretty chill` | Khung chia chéo `DiagonalSplit`: dự định đi tiệc vs cảnh mặc đồ ngủ ăn mì xem phim (`T5`) | `🟢 CLEARED` (`VA-02`) | `DiagonalSplitLayer` + `MasterFrameMotion` |
| Pha `Transfer` cuối tập | Khung `POV` đồng nghiệp rủ đi ăn trưa nhưng kẹt lịch + đồng hồ đếm `4.0s` (`T5`) | `🟢 CLEARED` (`VA-02`) | `DeadpanHold` + `VectorSpeechBubble` |

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe:** Giọng `Jessica` + `Mark` (`VA-03`, `CH-6`), nhạc nền lo-fi ấm chuyển nhịp theo 3 chặng, và **bộ Foley SFX `CC0` đa lớp** (mưa rơi bên cửa sổ, tiếng gõ phím gấp, tiếng *ping* tin nhắn, chuông cửa quán café, tiếng đặt tách sứ, tiếng bước chân).
- **Silence Map:** (1) Ngắt nhạc `0.6s` ngay lúc tin nhắn `"Something came up"` nổ *ping* ở Chặng 1; (2) Khoảng lặng `1.0s` *deadpan* trước câu chốt của `Cap` ở Chặng 2; (3) Khoảng im lặng nền nhẹ `4.0s` ở pha *Participate / Transfer* Chặng 3.

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & nguyên liệu:** Giữ `SF-01` (tương phản tối thứ Sáu vs sáng thứ Bảy) và `SF-02` (visual cue lịch hẹn để khóa nghĩa `rain check`).
- **Audience Contract:** Hội thoại tốc độ `A2→B1`, nhấn rõ các từ khóa `CK-01..CK-05` trong kịch bản giọng nhưng không tách rời thành đọc chép; tuyệt đối `0` lời dẫn Việt.

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint |
| :--- | :--- |
| `[QG3-CRIT-1]` | Pass — Bám `01_EDITORIAL_DIRECTION v1.0` & `02_SOURCE_DOSSIER v1.0`; giữ điều kiện khóa `VA-04` trước `HG-2` |
| `[QG3-CRIT-2]` | Pass — `Narrative Engine` + `6` modules đầy đủ, không viết lời thoại hay shot list |
| `[QG3-CRIT-3]` | Pass — `Module 3` bảo đảm tự hiểu `100%` không cần bản dịch (`CH-2`, `AX-1..AX-7`) |
| `[QG3-CRIT-4]` | Pass — Mọi Visual Payoff bám `F-01..F-05` & giới hạn `10–12` Master Frames (`F-06`) |
| `[QG3-CRIT-5]` | Pass — `Module 5` thiết kế rõ Foley SFX & `3` điểm *Silence Map* |
| `[QG3-CRIT-6]` | Pass — `Packaging` khớp khung mở `0:00–0:20`, giữ `PACKAGING-EVIDENCE-COMPATIBLE` chờ `HG-1` |
| `[QG3-CRIT-7]` | Pass — Bàn giao rõ ràng sang Layer 4 (`architect-story`) |
| `[QG3-CRIT-8]` | Pass — Owner duyệt `HG-1` (`2026-12-03`: *"Duyet"*) |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-03` — Owner: *"Duyet"* (bản gốc `v1.0`); cập nhật mở rộng `2026-12-03` — Owner: *"duyet"* cho `long/04_STORY_ARCHITECTURE.md v1.1` (bổ sung bối cảnh triển lãm đóng cửa + chợ nghệ thuật, giao Layer 6 tính số Master Frame tối ưu theo `C3`, `Selective Reinforcement` ở `B06`, và `7.0s` baseline Transfer đọc mẫu bằng giọng `Cap/Mark`).
- **Hướng được duyệt, phiên bản và điều kiện:** `Blueprint v1.0` + Addendum `04 v1.1` (`Long 16:9`, 3 hồi + Callback + Transfer `~220s`, giữ điều kiện khóa `VA-04` Foley SFX `CC0` trước `HG-2`)
- **Packaging và `REVALIDATION_SCOPE`:** `PACKAGING-LOCKED` (*When Weekend Plans Fall Through*)
