# 03 — Bản Thiết kế Đạo diễn (Director Blueprint · Bản dài 16:9 Tiếng Anh)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** How Persian Art Reached Ancient China and Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`~9:30`, thuộc chuẩn `8–15 phút` theo [D-114](../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn Khóa theo Định dạng (`ACTIVE_DIRECTING_PROFILE`):** **`Profile B: Long 16:9`** *(`0–30 s` xác nhận lời hứa Title/Thumbnail · Open Loop mỗi `2–3 phút` · khoảng lặng `1.0–2.5 s` có chọn lọc trên nền Room Tone `-36 dB`)*
- **Biến thể mục tiêu:** Bản dài tiếng Anh (`long/en`, `International-EN`)
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../rules/01_EDITORIAL_RULES.md), [Quy chuẩn bằng chứng](../../../rules/02_EVIDENCE_RULES.md), [Quy chuẩn thị giác & âm thanh](../../../rules/03_STYLE_GUIDE.md), [`Channel/Editorial-and-Trust.md`](../../../Channel/Editorial-and-Trust.md).
- **Cổng chất lượng:** `QG-3` — 🔴 **HUMAN GATE 1 (Owner Review)**
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn, Tính khả thi Tư liệu & Điểm mới (Director Statement & Feasibility)

<!-- REQUIRED: VISION, CREATIVE_FEASIBILITY, NOVELTY -->
- **Tầm nhìn trải nghiệm người xem (Channel Orientation):** Người kể mang giọng **điềm tĩnh, tự tin, kiềm chế** của một người dẫn đường quan sát hiện vật bảo tàng (`CH-8`, `CH-16`, `CH-17`, [D-034](../../../../../Decisions/D-034_channel-tone-warm-conversational.md), [D-102](../../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), [D-118](../../../../../Decisions/D-118_amn8-literary-voice-central-idea.md)), giữ tỷ lệ **`80%` căng thẳng trò chuyện giàu quan sát vật lý / `20%` lắng đọng nhận thức** (*"A new way of seeing"*, `CH-6`). Khán giả `International-EN` bước vào một mặt nạ gỗ Nara tưởng thuần Nhật, rồi từng bước lần ngược chuỗi bằng chứng qua cung đình Trường An và thương lộ Trung Á để nhận ra: những hình khối từng gắn với đế chế Ba Tư Sasanian vẫn sống âm thầm bên trong di sản Đông Á ngay cả khi quê hương gốc của chúng đã đổi thay.
- **Bám sát tư liệu thật & Yêu cầu kỹ thuật (`[RULE-03-CREATIVE-FEASIBILITY]`):**
  - *Tư liệu nền (`T1–T6` từ [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md)):* Toàn bộ 5 hồi neo chặt vào **`38` tư liệu sạch** đã kiểm định (`16` ảnh `[T1-ARCHIVE]` `CC0 1.0` của 5 cổ vật CMA `1949.158`, `1951.396`, `1931.450`, `1967.147`, `1955.295`; `18` ảnh `[T2-ILLUSTRATIVE]`/`[T6-CONTEMPORARY]` `CC0`/`Public Domain` sạch trước `1970` từ CMA, The Met & Wikimedia Commons; `4` cụm đồ họa/bản đồ `[T4-EXPLANATORY]` `1920×1080`), đạt **`Visual Coverage Verdict: PASS`** (`0` `Tier C`, `0` `T7`, `0` `LOW-RES`). Tách bạch rõ **nhóm hiện vật chứng cứ chính (`Primary`: `1949.158`, `1951.396`, `1931.450`, *Shōsō-in*)** với **nhóm hiện vật bối cảnh (`Contextual`: lạc đà `1967.147`, ngựa `1955.295`, tượng Met)**, đồng thời khóa đúng cấp độ `F/I/H/U` (tách *Representation / Artistic Influence / Transmission / Provenance*, không suy diễn `752` Shōsō-in riêng cho `1949.158`, không phủ định tuyệt đối đàn hạc tại Iran ngoài phạm vi khảo sát của Lawergren).
  - *Yêu cầu kỹ thuật mới (`[TECH-REQUEST]`):* `Không — Dùng năng lực dựng hiện có của vidkit` (mở rộng nền hòa sắc với cổ vật `D-126` & song khung `split-compare` trên nền xám bảo tàng `[171,171,171]` — cấm nền đen trơn `VD-04`; chữ slide/timeline `timeline` viết trực tiếp trên ảnh cổ vật làm nhòe `night-grade`; bản đồ giấy `map-journey` `look: "paper"` có đường biên giới đất liền Natural Earth theo chỉ đạo `2026-11-26`; thẻ kết giấy hai lớp `end-card` im lặng theo `D-156`; đổi lớp nhạc nền `BGM Cue Reset` mỗi `2–3 phút`).
- **Điểm khác biệt so với 2 video gần nhất của kênh (`[RULE-03-NOVELTY]`):**
  1. Hai tập gần nhất của `AMN-8` ([`tlingit-warrior-dagger-2026`](../../tlingit-warrior-dagger-2026/short/03_DIRECTOR_BLUEPRINT.md) và [`indochina-opium-smoking-set-2026`](../../indochina-opium-smoking-set-2026/short/03_DIRECTOR_BLUEPRINT.md)) đều là **Shorts `9:16` đơn vật (~2 phút)**; tập này là **tập Long-form `16:9` (`10–12 phút`) dạng *Multi-Object Reverse Forensic Trail* (truy vết ngược qua 5 cổ vật nối 3 nền văn minh)**.
  2. Khác cả với tập Long-form trước đó (`southern-tour-scrolls-2026`, lia tuyến tính từ phải sang trái dọc một cuộn lụa duy nhất), tập này vận hành bằng **đối chiếu song khung bảo tàng (Ba Tư Sasanian ↔ Đường Trường An ↔ Nara)** kết hợp `BGM Cue Reset` theo từng chặng địa lý và bước ngoặt đảo ngược kỳ vọng (*hiện vật ở Nhật giữ nguyên cấu tạo Ba Tư đã mất tích tại Iran*).
- **Ranh giới bất biến (`[RULE-03-SEPARATION]`):** Tuyệt đối không viết lời thoại đọc thành tiếng, câu trích nguyên văn hoàn chỉnh hay bảng chia shot chi tiết ở tầng này.

---

## 2. Đan cài Hai Trục Nội dung & Điểm tựa Con người (`RULE-03-DUAL-AXIS` & `RULE-03-HUMAN-SCHEMA`)

<!-- REQUIRED: MACRO_AXIS, MICRO_AXIS, HUMAN_ANCHOR -->
| Trục nội dung (theo `00_PROJECT_CONSTITUTION.md` của ngách) | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm (dẫn mã `F/I/H/U`) |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`Macro Axis` — Mạng lưới giao thương, di cư & tiếp biến Á–Âu TK 7–8)** | Phải luôn neo vào vật chứng hữu hình và hệ quả con người cụ thể | Sự sụp đổ của đế chế Sasanian (`651 SCN`), dòng hoàng thất tị nạn tới triều Đường (`Pērōz` `670–673`, `Narseh` `707–709`), mạng lưới thương nhân Sogdiana (*Hồ*), làn sóng chuộng phong vị Ba Tư ở Trường An đầu TK 8, và sứ đoàn *Kentōshi* (`630–838`) đưa văn hóa lục địa vượt biển sang Nara (`F-07`, `F-11`, `F-12`, `F-15`..`F-17`, `I-03`, `I-04`, `I-06`). |
| **Trục Vi mô (`Micro Axis` — 5 cổ vật cụ thể & dấu vết chế tác/sử dụng)** | Phải phản chiếu được mạng lưới lịch sử đứng sau từng món đồ | Giải phẫu trực tiếp 5 cổ vật tại Cleveland: mặt nạ gỗ hông `1949.158` (`28 cm`), chén bạc mạ vàng `1951.396` (`9 cm`), tượng nữ nhạc công đàn hạc góc `1931.450` (`32,1 cm`), tượng lạc đà `1967.147` (`79,4 cm`), và tượng ngựa Tam Thái `1955.295` (`76,8 cm`), cùng các vết khoét rộng lỗ mắt ở mặt nạ `752 SCN` và mẫu đối chứng Sasanian/Đường tại CMA & The Met (`F-01`..`F-06`, `F-08`, `F-13`, `F-14`). |

### Hồ sơ Con người (`Collective Human Anchor` cho hiện vật khuyết danh / `U-01`)
<!-- SCHEMA: CHARACTER_OR_COLLECTIVE_ANCHOR -->
- **Chế độ áp dụng:** `Điểm tựa tập thể xác thực (Collective Human Anchor)` — toàn bộ 5 cổ vật chính đều khuyết tên nghệ nhân và chủ nhân cá nhân (`U-01`), nên tuyệt đối không bịa tâm trạng hay tiểu sử cá nhân (`[RED-03]`, `CH-16`), mà neo vào các nhóm người có thật trong sử liệu.
1. **Bối cảnh & Vai trò (Context / Role):** Ba nhóm chủ thể lịch sử liên hoàn: (a) **Thương nhân Sogdiana (*người Hồ*) và người Ba Tư tị nạn tại Trường An** sau năm `651 SCN` (`F-11`, `F-12`, `I-04`); (b) **Thợ bạc, thợ gốm và dàn nhạc nữ cung đình nhà Đường** (`F-03`, `F-04`, `F-14`, `H-01`); (c) **Nghệ nhân tạc tượng Phật (*busshi*) và diễn viên kịch múa chùa Phật thời Nara** (`F-07`, `F-08`, `F-16`).
2. **Biến cố / Trải nghiệm thực tế (Lived Event):** Khi đế chế Sasanian tan rã giữa thế kỷ 7 (`651 SCN`), con người, kỹ nghệ chạm bạc, nhạc cụ và mô-típ nghệ thuật Tây–Trung Á di chuyển theo tuyến lạc đà qua sa mạc vào các đô thị Trường An, Lạc Dương, rồi tiếp tục theo sứ đoàn *Kentōshi* và nghệ sĩ từ bán đảo Triều Tiên sang Nara (`F-07`, `F-11`, `F-12`, `F-16`, `H-03`).
3. **Lựa chọn & Hành động (Decision / Action):** Thay vì sao chép thụ động, nghệ nhân Đường giữ dáng chén chân cao Sasanian nhưng chạm hoa văn bản địa (`1951.396`, `F-03`, `H-01`); nhạc công Đường đưa đàn hạc góc Tây Á vào dàn nhạc triều đình (`1931.450`, `I-02`); còn tại Nara, các diễn viên thực sự đeo những chiếc mặt nạ *gigaku* khổng lồ diễn các vai ngoại quốc như cậu bé Ba Tư trong lễ hội chùa (`F-02`, `F-08`).
4. **Cái giá & Hệ quả (Cost / Consequence):** Tên từng người thợ và diễn viên đã chìm vào quên lãng (`U-01`), và bản thân các theo khảo sát của Bo Lawergren không còn cây đàn hạc Ba Tư thời kỳ đầu nào tự thân sót lại (`F-10`, dù truyền thống này ở Iran kéo dài tới TK 17); nhưng tại Nhật Bản, những mặt nạ khoét rộng lỗ mắt vì dùng nhiều lần (`F-08`) và những cây đàn *kugo* thế kỷ 8 trong kho *Shōsō-in* (`F-10`, `F-15`) lại trở thành chứng tích vật chất giữ hộ ký ức của nền văn minh đã khuất.
5. **Tiếng nói trực tiếp (Direct Verified Voice):** Không có nhật ký cá nhân của thợ vô danh (`U-01`); thay bằng **dấu vết sử dụng vật lý thật** `SF-05` (lỗ mắt khoét rộng và lỗ mép mũ vải trên mặt nạ lễ `752 SCN`, `F-08`) và biên niên sơ cấp `F-07` (*Nihon shoki* `720 SCN`).

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: CENTRAL_IDEA, DRAMATIC_QUESTION, COGNITIVE_EPIPHANY, MODULE1_ALTERNATIVES -->
| Phương án | Ý niệm trung tâm & Câu hỏi kịch tính | Điểm bùng nổ nhận thức (Cognitive Epiphany + mã `F/I`) | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A** | **Truy vết ngược qua di sản (*The Reverse Forensic Trail*):** Mở từ nghịch lý của một khuôn mặt Ba Tư nằm trong mặt nạ chùa Nhật thế kỷ 8 (`1949.158`), lần ngược từng lớp chứng cứ về cung đình Đường và tuyến sa mạc để hỏi: *Bằng cách nào dấu ấn Ba Tư lại ẩn mình bền bỉ bên trong những cổ vật tưởng chừng thuần Đông Á?* | Khi đối chiếu cây đàn hạc góc trên tượng Đường (`1931.450`) với phát hiện của Bo Lawergren (`F-10`, `SF-03`) và kho *Shōsō-in* (`F-15`): tại chính quê hương Iran không còn cây đàn hạc cổ nào sống sót, nhưng đàn *kugo* thế kỷ 8 tại Nhật Bản lại giữ trùng khớp sát sao cấu tạo đàn Ba Tư Sasanian dưới lớp vỏ văn hóa Đông Á. | Đòi hỏi kiểm soát chặt mạch chuyển địa lý ngược chiều (`Nara → Chang'an → Central Asia → Nara`) qua bản đồ `map-journey` để khán giả không rối dòng thời gian; bù lại mở đầu cực sắc theo đúng *Object-First* (`CH-6`). | 🟢 **Khuyến nghị** |
| **Phương án 1B** | **Hành trình tuyến tính từ Tây sang Đông (*Linear Chronicle: Persia `651` → Chang'an → Nara `756`*):** Kể từ sự sụp đổ của triều Sasanian ở Iran rồi xuôi theo Con đường Tơ lụa sang Trung Hoa và Nhật Bản. | Thấy rõ trình tự nhân quả lịch sử theo năm tháng từ Tây sang Đông. | Đẩy mặt nạ Nara (`1949.158`) xuống tận hồi cuối, làm 3 phút đầu dễ sa vào tóm tắt lịch sử Đế chế Sasanian thay vì neo vào vật chứng bảo tàng bất ngờ ngay từ `0–30 s`. | ⚪ Dự phòng |

- **Ý niệm trung tâm (Central Idea):** Những di sản ta tưởng là thuần chất một quốc gia Đông Á thường mang trong mình bộ khung và ký ức của những nền văn minh cách đó nửa vòng trái đất — đôi khi dấu vết cấu tạo ấy còn tồn tại bền bỉ ở nơi xa nhất sau khi bản gốc đã phai mờ ở chính nơi sinh ra.
- **Câu hỏi kịch tính (Dramatic Question):** Vì sao dấu ấn nghệ thuật của một đế chế Ba Tư xa xôi lại ẩn sâu trong mặt nạ lễ chùa Nhật Bản, chén uống rượu cung đình Đường và dàn nhạc Trường An thế kỷ 8 — và bằng cách nào những hình hài ấy vượt qua sa mạc lẫn đại dương để tồn tại?

### Module 2: Chuyển hóa Khán giả, Cầu nối Đóng gói & Đường cong Nhịp điệu (`Packaging Bridge & Pacing Arc`)
<!-- REQUIRED: PACKAGING_BRIDGE, AUDIENCE_TRANSFORMATION, ARC_MAPPING, CTA_PLAN -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge`, `[RULE-03-OPENING-HOOK]`):**
  - *Title / Thumbnail từ Tầng 1:* Working Title A `How Persian Art Reached Ancient China and Japan` (`49` ký tự) + Thumbnail chia đôi tương phản mặt nạ `1949.158` (`Made in Japan`) bên chén bạc `1951.396` với nhãn `PERSIA → JAPAN?`.
  - *Cách xác nhận ngay ở `0:00–0:36` (`Click-Promise Validation`, `<= 80` từ):* Mở trực diện bằng cận cảnh mặt nạ gỗ `1949.158` (`VA-01`, **không giả định trưng bày gallery** `AA-13`), giải thích ngay Ba Tư là vùng gắn với Iran ngày nay và tách rõ *nhân vật Ba Tư (character)* vs. *mặt nạ chế tác tại Nhật (made in Japan)*, rồi đặt cạnh chén bạc `1951.396` để phân biệt *hình tượng* vs. *ảnh hưởng dáng đồ bạc*.
- **Sự chuyển hóa của người xem (Before → After):**
  - *Trước khi xem (`Default Viewer Belief`):* Nhìn mặt nạ Nara, chén bạc Đường hay tượng ngựa *sancai* như những di sản bản địa biệt lập, và mặc định Con đường Tơ lụa chỉ là con đường xuất khẩu tơ lụa một chiều từ Trung Quốc sang phương Tây.
  - *Sau khi xem (`Takeaway Insight`):* Nhìn thấy các dấu ấn hình tượng, dáng đồ bạc và nhạc cụ từ Ba Tư trong nghệ thuật Trung Hoa và Nhật Bản cổ đại; biết phân biệt 4 tầng chứng cứ (*Representation / Artistic Influence / Transmission / Provenance*) và phân biệt hiện vật bằng chứng chính với hiện vật bối cảnh.
- **Đường cong Nhịp điệu theo `Profile B — Long 16:9` (5 Act, mục tiêu `9:30` = `570 s`):**
  1. `Act I (0:00 – 0:36)`: Xác nhận lời hứa Title/Thumbnail trên `1949.158` & `1951.396` (`<= 80` từ, tách character/maker & representation/influence).
  2. `Act II (0:36 – 3:08)`: Giải phẫu công năng mặt nạ *gigaku* (`28 cm`, `612 SCN` Mimashi từ Baekje, tái dựng lễ hội & ranh giới sử liệu `H-02`/`U-01`) → `RE-HOOK 1` sang Trường An → đối chiếu **chén bạc `1951.396`** (`9 cm`) bên bộ đồ bạc **Sasanian (`VA-06..09`, `VA-11..12`)** + *Khoảng lặng 1 (`1.5 s` tại `~2:58`)* → `RE-HOOK 2`.
  3. `Act III (3:08 – 6:02)`: Mở cửa **dàn nhạc Trường An** qua **nữ nhạc công đàn hạc `1931.450`** (`32,1 cm`, bệ tròn *circular plinth*, *Ṭāq-e Bostān* `VA-23/23b` + Lawergren) → lùi gọn sang **bối cảnh thương lộ (`40 s` cho `B12–B13`)** qua lạc đà `1967.147` + Met túi yên (`AA-16`) & ngựa `sancai` `1955.295` + kỵ sĩ Met → tiền bạc Sasanian & thương nhân **Sogdiana** → chốt **trình tự thời gian (`612→618→630→651`, Pērōz)** + `RE-HOOK 3` vượt biển.
  4. `Act IV (6:02 – 8:46)`: Sứ đoàn *Kentōshi* (`630–838`, tuyến trung gian đa nhánh `H-03`) → mặt nạ lễ `752 SCN` tại **Shōsō-in** (`SF-05`) & kho **Shōsō-in (`VA-24`, `756 SCN`, giới thiệu *kugo*)** → **Đỉnh Cao trào (`7:24–8:00`, `78–84%`)**: đối ứng khảo cổ Lawergren (tại Ba Tư đàn hạc tiếp tục tới **TK 17**, nhưng các mẫu Sasanian sớm trong khảo sát chỉ còn trên phù điêu *Ṭāq-e Bostān* trong khi *kugo* thế kỷ 8 còn nguyên vật lý tại Nara) + *Khoảng lặng 2 (`2.0 s`)* → chiều ngược lại TK 9 (`F-17`: sứ Đường → gốm men trắng Tây Á) & giới hạn hồ sơ `U-01`/`H-03`.
  5. `Act V (8:46 – 9:30`, **`44 s <= 50 s`**): Đúc kết Insight trung tâm, đặt `1` câu hỏi mở neo thẳng vào 3 vật chứng (*Nara mask, silver cup, angular harp*, `CH-12`, `D-054`), chừa vùng **YouTube End-Screen `15 s` cuối (`9:15–9:30`, `AA-24`)** và giữ `3.5 s` cuối thẻ `end-card` **im lặng hoàn toàn (`D-156`)**.
- **Cầu nối Series & Hành động sau câu chuyện (`CTA Plan`, `[QG3-CRIT-7]`):**
  - *Series Context Bridge:* `N/A — Tập độc lập (Standalone)`.
  - *Post-Story Action:* Đặt gọn trong `Act V` (`44 s <= 50 s`): `1` câu hỏi mở neo thẳng vào 3 vật chứng (*"Between the Nara mask, the silver cup, and the angular harp, which connection surprised you most?"*, `CH-12`, `D-054`), đi kèm cửa sổ End-Screen `15 s` cuối và thẻ `end-card` im lặng `3.5 s` (`D-066`, `D-156`) + bình luận ghim tóm nguồn sạch.

### Module 3: Kiến trúc Phơi bày Thông tin & Bảng Mốc Giữ chân (`Open Loops & Retention Checkpoints`)
<!-- REQUIRED: PLANTING_INFO, DELAYED_REVEAL, RETENTION_CHECKPOINT_TABLE, MODULE3_ALTERNATIVES -->
| Phương án Phơi bày | Trình tự Gieo thông tin (`Plants`) → Trì hoãn (`Delayed Reveal`) → Cú lật (`Twist`) | Đánh đổi giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án 3A** | **Gieo khuôn mặt Nara (`Act I`) → Lật bộ khung kim khí Sasanian (`Act II`) → Mở dàn nhạc & thương lộ Sogdiana (`Act III`) → Nổ bằng chứng sống sót ở Shōsō-in (`Act IV`):** Giữ phát hiện của Bo Lawergren (`F-10`: đàn Ba Tư biến mất tại Iran nhưng còn nguyên ở Nhật) và tính sử dụng thật `752 SCN` (`SF-05`) tới `Act IV`. | Giữ được chuỗi leo thang từ *nghịch lý cục bộ* sang *cơ chế xuyên lục địa* rồi mới tới *ý nghĩa bảo tồn lịch sử*, giúp giữ lực hút suốt 10–12 phút mà không bị rơi nhịp ở giữa. | 🟢 **Khuyến nghị** |
| **Phương án 3B** | **Lần lượt giải phẫu 5 cổ vật theo danh mục bảo tàng (1949.158 → 1951.396 → 1931.450 → 1967.147 → 1955.295)** với cấu trúc giống nhau cho từng món. | Dễ kiểm soát độ dài từng phần, nhưng tạo cảm giác 5 tiểu phẩm tách rời lặp khuôn (*templated* — rủi ro `R-14`/`R-17`) và thiếu cú nổ nhận thức cuối phim. | ⚪ Dự phòng |

#### Bảng Mốc Giữ chân Bắt buộc (`Retention Checkpoint Table` — `Profile B: Long 16:9`)
| Mốc thời gian / Điểm chuyển Act | Cơ chế Giữ chân (`Click-Promise` / `Mini-Payoff + Open Loop`) | Dữ kiện & Tư liệu neo (`F/I/H/U`, `VA-nn`, `SF-nn`) | Câu hỏi mở giữ người xem đi tiếp (không phải câu thoại) |
| :--- | :--- | :---: | :--- |
| **Mốc 1: `0:00–0:30` (`Act I` Open)** | Xác nhận ngay lời hứa Title/Thumbnail: khuôn mặt Ba Tư nằm trong mặt nạ lễ chùa Nara `710–794` đặt cạnh chén bạc Đường `1951.396` | `F-01`, `F-02`, `F-03`, `VA-01`, `VA-02`, `SF-01`, `SF-06` | Vì sao một nhân vật Ba Tư lại xuất hiện giữa nghi lễ Phật giáo Nhật Bản thế kỷ 8? |
| **Mốc 2: `~2:30` (`Act I → Act II`)** | `Mini-Payoff 1`: Giải mã *gigaku* từ lục địa (`612 SCN`) và nét mặt Trung Á (`I-01`) → `Open Loop 1`: Nhảy sang Trường An đặt chén bạc `9 cm` (`1951.396`) cạnh bạc Sasanian | `F-03`, `F-07`, `F-13`, `I-01`, `VA-02`, `VA-06`, `VA-11`, `SF-02` | Nếu giới tinh hoa Đường dùng chén uống rượu mang dáng Sasanian, những thứ gì khác từ Ba Tư đã bước vào đời sống Trường An? |
| **Mốc 3: `~5:30` (`Act II → Act III`)** | `Mini-Payoff 2`: Chứng minh tiếp biến có chọn lọc (dáng Sasanian, hoa văn Đường `H-01`) → `Open Loop 2`: Mở vào dàn nhạc đàn hạc góc (`1931.450`) và tuyến lạc đà/ngựa (`1967.147`, `1955.295`) | `F-04`, `F-05`, `F-06`, `F-11`, `F-12`, `I-04`, `VA-03`, `VA-04`, `VA-05`, `VA-10`, `SF-04` | Thứ âm nhạc nào đi cùng giới quý tộc Đường đó, và hạ tầng nào chở văn hóa xuyên sa mạc tới Trường An? |
| **Mốc 4: `~8:00` (`Act III → Act IV`)** | `Mini-Payoff 3`: Khớp xong mạng lưới Sogdiana & người tị nạn Sasanian `651 SCN` tại Trường An → `Open Loop 3`: Sứ đoàn *Kentōshi* vượt biển Hoa Đông tới Nara | `F-11`, `F-12`, `F-16`, `I-04`, `VA-19`, `VA-21` | Điều gì giúp các hình mẫu Ba Tư vượt qua biển Hoa Đông để vào tận kho hoàng gia Nhật Bản? |
| **Mốc 5: `~8:45` (`Act IV` Climax)** | `Payoff & Epiphany`: Nối *Kentōshi* với đại lễ Tōdai-ji `752` & kho *Shōsō-in* `756` + đối chiếu Bo Lawergren (`F-10`): cấu tạo đàn hạc Ba Tư không còn sót ở Iran lại hiện hữu sát sao trên đàn *kugo* thế kỷ 8 tại Nara | `F-08`, `F-09`, `F-10`, `F-15`, `F-16`, `F-17`, `VA-19`, `VA-20`, `VA-21`, `SF-03`, `SF-05` | Khi cấu tạo gốc đã biến mất tại quê hương mà lại tồn tại sát sao ở nơi cách đó nửa lục địa, "di sản thuần túy" thực chất được tạo nên từ điều gì? |

### Module 4: Ngữ pháp Thị giác & Bảng màu (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: PALETTE, CAMERA_GRAMMAR, VISUAL_MOTIFS, ASSET_CLASSES, MODULE4_ALTERNATIVES -->
| Phương án Thị giác | Ngữ pháp khung hình, Nhịp đổi trạng thái hình & Motif chủ đạo | Ánh xạ lớp tư liệu (`T1–T6`) & Vùng an toàn `16:9` | Đánh đổi sản xuất | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 4A** | **Phòng trưng bày hòa nền cổ vật (`D-126`, nền xám `[171,171,171]`) + Slide phủ trên ảnh làm nhòe (`night-grade`) + Song khung `split-compare` + Bản đồ giấy có biên giới (`map-journey` `look: "paper"`):** Giữ nguyên màu gốc hiện vật (`AX-12`); tuyệt đối không dùng nền đen trơn (`VD-04`); mọi ảnh CMA đứng/vuông (`VA-01`, `VA-03`, `VA-04`) mở rộng nền hòa mượt (`D-126`) hoặc đặt song khung `16:9` trên nền xám studio/hiện vật, xen kẽ `Macro Push-in` (`>= 2.5–3 s` hold time) trên ảnh `3400–4000 px`. Nhịp cắt `4–10 s/cảnh` (`03_STYLE_GUIDE.md` §1.3). | `T1-ARCHIVE` (`16` ảnh CMA `2344–3400 px`), `T2-ILLUSTRATIVE` (`13` ảnh CMA/Met `1936–4000 px` gắn nhãn `"Comparative · [Museum]"`), `T4-EXPLANATORY` (`VA-19..VA-22` `1920×1080`, bản đồ giấy `#F3F0E9` có biên giới đất liền, chữ slide viết trực tiếp lên cổ vật làm nhòe theo chuẩn `tlingit`). | Cần căn feather mềm chỗ nối nền mở rộng (`0` vệt nối `D-126`) và kiểm độ tương phản chữ viền tối trên ảnh nhòe; đổi lại triệt tiêu hoàn toàn viền đen chết và đồng bộ 100% mỹ học `tlingit-warrior-dagger-2026`. | 🟢 **Khuyến nghị** |
| **Phương án 4B** | **Toàn màn hình `16:9` đơn ảnh (Crop ngang & Ken Burns chậm):** Phóng cắt trực tiếp từng ảnh đứng `2344×3400` cho vừa khung ngang `16:9` kết hợp lia dọc chậm. | Dùng cùng bộ `T1`/`T2`/`T4`, ít phải ghép song khung. | Dễ cắt cụt phần đầu hoặc chân đế tượng `1931.450` / `1967.147` khi ép khung đứng vào tỉ lệ `16:9`, và làm khán giả khó so sánh trực tiếp nét chạm Sasanian với Đường trên cùng một khung nhìn. | ⚪ Dự phòng |

- **Bảng màu, Tỷ lệ cỡ cảnh & Motif Thị giác (`03_STYLE_GUIDE.md` §1 & `tlingit-warrior-dagger-2026`, `VD-04`):**
  - *Bảng màu:* Theo chuẩn `AMN-8/pack.json` và tập gần nhất `tlingit-warrior-dagger-2026`: nền xám trung tính bảo tàng `[171, 171, 171]` / nền mở rộng hòa mượt từ sắc xám studio của từng hiện vật (`D-126`, cấm nền đen trơn `#111215`), thẻ bản đồ & thẻ kết dùng giấy bảo tàng ấm `#F3F0E9` (`paper`), mực than `#1F1F21` (`ink`), nhấn vàng đồng `#CEAF5B` (`accent`) & đồng sẫm `#967A34` (`accent_deep`), chữ trơn trắng `#FFFFFF` viền tối mảnh `[20,20,20]` (`Be Vietnam Pro` / `Source Serif 4`, tuyệt đối không đóng hộp `D-121` trừ thẻ kết 2 lớp `end-card`). Các bảng chữ dạng slide viết trực tiếp trên ảnh cổ vật làm nhòe nhẹ (`night-grade` + lớp dịu vừa đủ giữ nét chạm khắc lấp ló).
  - *Tỷ lệ cỡ cảnh:* `~40%` Macro/ECU soi chi tiết chạm khắc & vết sử dụng (`AX-6`), `~35%` song khung đối chiếu `split-compare` & toàn cảnh vật thể, `~25%` bản đồ động `map-journey` (`<= 3` vùng neo: *Sasanian Iran → Sogdiana / Chang'an → Nara*), sơ đồ `VA-20`, dòng thời gian `VA-21` và thẻ kết `VA-22`. Chuyển động thẳng một hướng (`move()`), giữ cận `>= 2.5–3.0 s`, cấm zoom-out giật ngược (`AX-12`).
  - *Motif thị giác xuyên suốt:* **Đường nối hai nửa (Split Echo)** — liên tục đặt cạnh nhau hình dáng ngoại lai (*Ba Tư Sasanian*) và chất liệu/hoa văn Đông Á (*Đường – Nara*) để mắt khán giả tự nhận ra lớp trầm tích trước khi lời kể gọi tên.

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng theo Định dạng (`Format-Safe Silence Map`)
<!-- REQUIRED: BGM_CHARACTER, FOLEY_AMBIENCE, SILENCE_MAPPING -->
- **Nhạc nền chủ đạo (BGM Family & Level):** Nhạc cụ mộc giao thoa Á–Âu tĩnh tại (tiếng đàn dây gảy mộc mạc, sáo trầm kết hợp cello/ambient bảo tàng nhẹ nhàng), giữ mức chuẩn **`bed_default_db: 6.0`** trong `pack.json` theo [D-156](../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md). Thực hiện **`BGM Cue Reset`** mỗi `2–3 phút` tương ứng khi đổi vùng địa lý (`Act I` Nara nghi lễ tĩnh → `Act II–III` Trường An & thương lộ → `Act IV` *Shōsō-in* lắng sâu) để chống tê liệt thính giác (`03_STYLE_GUIDE.md` §2.1).
- **Tiếng động & Không gian nền (SFX & Ambience Families — không gọi tên tệp cụ thể ở Tầng 3):**
  - Âm chuyển máy phóng cận êm (`whoosh-soft`) khi nối giữa các cổ vật hoặc cắt song khung.
  - Điểm nhấn chuông/âm mộc nhẹ (`chime-spotlight`) khi rọi sáng chi tiết chạm bạc hoặc bản đồ.
  - Âm sóng biển rất khẽ dưới phân cảnh sứ đoàn *Kentōshi* vượt biển Hoa Đông (`Act IV`).
  - **Quy tắc im lặng thẻ kết (`D-156`):** Thẻ kết `end-card` (`3–4 s` cuối) **tuyệt đối không gắn bất kỳ SFX nào**, chỉ giữ nhạc nền hạ êm và tiếng nền phòng.
- **Bản đồ khoảng lặng (`Silence Mapping` — tuân thủ `Profile B: Long 16:9`):**
  - *Khoảng lặng 1 (`1.5 s` trên nền Room Tone `-36 dB`, tại `~5:15` cuối đoạn chén bạc `Act II`):* Đặt ngay sau khi đặt chén bạc Đường `9 cm` cạnh hồ sơ Sasanian (`SF-02`), cho mắt khán giả tự soi nét chạm trước khi chuyển sang dàn nhạc Trường An ở `Mốc 3 (~5:30)`.
  - *Khoảng lặng 2 (`2.0 s` trên nền Room Tone `-36 dB`, tại `~8:55` đỉnh `Act IV`):* Đặt ngay sau phát hiện của Bo Lawergren (`F-10`, `SF-03`) rằng không một cây đàn hạc Ba Tư cổ nào còn sót tại Iran trong khi cấu tạo đó vẫn hiện hữu sát sao trên đàn *kugo* thế kỷ 8 tại Nhật Bản — tạo độ ngân suy tư cho cú bùng nổ nhận thức.
  - *Khoảng lặng kết (`3.5 s` cuối trên thẻ `end-card`, không lời đọc, không SFX):* Tuân thủ [D-156](../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md).

### Module 6: Góc nhìn Tác giả, Điểm neo Giác quan (`SF-n`) & Giải mã Khán giả (`RULE-03-AUDIENCE-CALIBRATION`)
<!-- REQUIRED: AUTHORIAL_STANCE, SENSORY_ANCHORS, AUDIENCE_CALIBRATION -->
- **Góc nhìn tác giả (Authorial Stance):** Đứng ở vị trí người dẫn đường khách quan, tôn trọng di sản đa văn hóa (`CH-7`, `CH-13`, `CH-16`): không thần bí hóa nghi lễ *gigaku* hay biến nhân vật ngoại quốc thành trò cười (`[RED-06]`), không thêu dệt cảm xúc nội tâm nghệ nhân vô danh (`[RED-03]`), và sẵn sàng nói thẳng những chỗ sử liệu khuyết hoặc kịch bản cổ đã thất truyền (`H-02`, `U-01`, `U-02`).
- **3 Điểm neo Giác quan rút từ `02_SOURCE_DOSSIER.md` §2.1 (`SF-n`):**
  1. **Tương phản quy mô đầu người và mặt nạ (`SF-01`, `SF-05`, `F-01`, `F-08`):** Chiếc mặt nạ gỗ `28 cm` trùm kín cả đầu (ở dòng *gigakumen* lớn gấp tới 4 lần đầu người (không quy đổi thành chiều cao `4×`)) với sống mũi cao Ba Tư và những lỗ mắt bị khoét rộng do được đeo diễn lặp lại ở Tōdai-ji năm `752 SCN`.
  2. **Nghịch lý sinh tồn của cây đàn hạc (`SF-03`, `F-09`, `F-10`):** Trích dẫn nguyên gốc của Bo Lawergren đối chứng hình chạm Ṭāq-e Bostān (ca. `600 SCN`) với đàn *kugo* thế kỷ 8 tại Nhật Bản — thứ đã mất dạng tại quê nhà nhưng sống lại ở cực Đông châu Á.
  3. **Tương phản vật lý từ chén bạc bàn tiệc tới đoàn thồ sa mạc (`SF-02`, `SF-04`, `F-03`, `F-05`, `F-06`):** Đặt chiếc chén bạc nhỏ gọn `9 cm` cạnh đôi tượng đất nung cao `76,8 cm` và `79,4 cm` để khán giả cảm nhận bằng mắt sự dịch chuyển từ thủ công tinh xảo sang quy mô vận tải lục địa.
- **Giải mã Trải nghiệm cho Khán giả `International-EN` (`[RULE-03-AUDIENCE-CALIBRATION]`):**
  - *Bản đồ tối đa `3` vùng neo (`map-journey`):* Gom gọn chỉ trong 3 điểm neo trực quan (*Đế chế Sasanian / Tây Á → Trung Á & Trường An nhà Đường → Nara Nhật Bản*) để khán giả EN không bị quá tải địa danh.
  - *Giải mã 4 điểm mù từ `01_EDITORIAL_DIRECTION.md` §4.1:*
    1. **Ngộ nhận Con đường Tơ lụa một chiều:** Giải mã bằng cặp đối chiếu thị giác tức thì (`VA-06`/`VA-11` bạc Sasanian → `VA-02` chén bạc Đường) thay vì giảng lý thuyết thương mại; đồng thời giữ cân bằng hai chiều ở `Act IV` (`F-17`).
    2. **Đánh đồng Ba Tư TK 7–8 với Iran Hồi giáo hiện đại:** Đặt mốc rõ đế chế **Sasanian (`224–651 SCN`)** và cầu nối **Sogdiana Trung Á** trên bản đồ + dòng thời gian `VA-21` ngay trước khi nói tới làn sóng ảnh hưởng vào Trường An (`F-11`, `F-12`).
    3. **Hình dung Đường và Nara như xã hội khép kín:** Dùng dàn nhạc nữ Đường (`VA-03`, `VA-13b`), ngựa/lạc đà tùy táng (`VA-04`, `VA-05`) và sứ đoàn *Kentōshi* (`F-16`) cho thấy Trường An là đô thị đa sắc tộc và Nara chủ động cử người vượt biển sang học hỏi.
    4. **Hiểu nhầm mặt nạ *Gigaku* là mặt nạ quỷ/tượng thờ:** Giới thiệu **công năng trước thuật ngữ** — cho thấy mặt sau rỗng trùm kín đầu (`VA-01alt4`) và lỗ mắt/miệng diễn viên trước khi gọi tên *gigaku* là kịch múa câm lễ hội chùa Phật đã thất truyền (`F-01`, `F-07`).

---

## 4. Rà soát Cổng QG-3 & Phê duyệt của Owner (`🔴 HG-1`)

<!-- REQUIRED: QG3_EVALUATION_CHECKLIST, OWNER_APPROVAL_BLOCK -->
- [x] `[QG3-CRIT-1]` (`[RULE-03-CREATIVE-FEASIBILITY]`, `[RULE-03-FACT-BASED]`, `[RULE-03-SEPARATION]`): Cả 6 Module đã hoàn thiện; mọi bước ngoặt đều neo vào `F-01..F-17`, `I-01..I-06`, `H-01..H-03`, `U-01..U-02`, `SF-01..SF-06` và `33` tư liệu `T1/T2/T4` đã duyệt (`0` `[TECH-REQUEST]` mới ngoài năng lực `vidkit`; `0` lời thoại hay bảng chia shot rò vào Tầng 3).
- [x] `[QG3-CRIT-2]` (`[RULE-03-OPENING-HOOK]`): Khóa đúng `Profile B: Long 16:9`; Module 2 nối thẳng Working Title A & Split Thumbnail vào `0:00–0:30` (*Click-Promise Validation*), và Module 3 lập đủ **Bảng Mốc Giữ chân** đồng bộ với 5 Act tại `0:00–0:30`, `~2:30`, `~5:30`, `~8:00` và `~8:45`.
- [x] `[QG3-CRIT-3]` (`[RULE-03-DUAL-AXIS]`, `[RULE-03-HUMAN-SCHEMA]`): Cân bằng hai trục *Macro (Sasanian → Sogdiana/Đường → Kentōshi/Shōsō-in) ↔ Micro (5 cổ vật CMA & dấu vết vật lý)*; áp dụng `Collective Human Anchor` cho nhóm nghệ nhân, thương nhân và diễn viên vô danh (`U-01`) thay cho bịa tiểu sử cá nhân.
- [x] `[QG3-CRIT-4]` (Module 5 Silence Map): Tuân thủ `Profile B: Long 16:9` với `2` khoảng lặng chiến lược `1.5 s` & `2.0 s` trên nền Room Tone `-36 dB` sau các bước ngoặt lớn + thẻ kết `end-card` im lặng `3.5 s` (`D-156`).
- [x] `[QG3-CRIT-5]` (`[RULE-03-AUDIENCE-CALIBRATION]`): Giải mã đầy đủ 4 điểm mù của khán giả `International-EN` bằng cấu trúc đối chứng, giới thiệu công năng trước thuật ngữ và giới hạn bản đồ `<= 3` vùng neo.
- [x] `[QG3-CRIT-6]` (`[RULE-03-ALTERNATIVES]`, `[RULE-03-NOVELTY]`): Đủ 2 phương án thực sự khác biệt cho Module 1 (`1A` vs `1B`), Module 3 (`3A` vs `3B`), và Module 4 (`4A` vs `4B`) kèm khuyến nghị; nêu rõ điểm mới so với 2 tập gần nhất của `AMN-8`.
- [x] `[QG3-CRIT-7]` (Module 2 CTA Plan): Chốt vị trí và cơ chế CTA trong `Act V` (`<= 45–50 s`): `1` câu hỏi mở neo chi tiết vật chất (`CH-12`, `D-054`, tránh khuôn `D-061`) + thẻ `end-card` im lặng (`D-066`, `D-156`) + bình luận ghim nguồn sạch.
- [x] `[QG3-CRIT-8]` (`[RULE-03-HUMAN-GATE]`): Owner (`Nathan Tran`) đã phê duyệt `🔴 HG-1` ngày `2026-11-26` (`VD-03`: `"làm theo khuyến nghị 1A + 3A + 4A"`), mở khóa Tầng 4 (`04_STORY_ARCHITECTURE.md`).

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)
- [x] Phê duyệt Bản thiết kế đạo diễn để mở khóa Tầng 4 (Cấu trúc chuyện kể) và Tầng 5 (Kịch bản).
- **Phương án Owner chọn (Module 1 / 3 / 4) & Chỉ đạo:** `"làm theo khuyến nghị 1A + 3A + 4A"` (`VD-03`)
- **Ngày duyệt:** 2026-11-26
- **Người duyệt:** Nathan Tran
