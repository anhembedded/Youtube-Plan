# 03 — Bản Thiết kế Đạo diễn (Director Blueprint · Bản sửa theo Review HG-1)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels/TikTok (9:16, mục tiêu ~120 giây theo [D-114](../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ gốc ưu tiên:** Tiếng Việt (`short/vi`, kênh TikTok tiếng Việt theo [D-048](../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md))
- **Ngách:** AMN-8 — Museum Object Stories (`Objects of Asia`)
- **Ngày lập:** 2026-11-22 (cập nhật theo điều kiện HG-1 cùng ngày) <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../rules/01_EDITORIAL_RULES.md), [Quy chuẩn bằng chứng](../../../rules/02_EVIDENCE_RULES.md), [Quy chuẩn thị giác & âm thanh](../../../rules/03_STYLE_GUIDE.md).
- **Cổng chất lượng:** `QG-3` — 🔴 **HUMAN GATE 1 (Owner Review)**
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn & Mạch Chuyện Duy nhất (Director Statement)

<!-- REQUIRED: VISION, DIRECTING_PRINCIPLES -->
- **Người kể & Điểm nhìn (Channel Orientation):** Người kể là người dẫn đường điềm tĩnh, tự tin, sáng rõ cho khán giả phổ thông (`CH-8`, `CH-16`, `CH-17`, [D-102](../../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), [D-118](../../../../../Decisions/D-118_amn8-literary-voice-central-idea.md)). Mọi câu chuyện đều xuất phát từ pho tượng đang hiện trên màn hình và quay trở về giúp người xem **hiểu pho tượng theo một cách mới** (*"After watching, does the viewer understand the object in a way they could not before?"*).
- **Một câu chuyện chính duy nhất (Single Spine):**
  > *Một pho tượng mang hình dáng của một Hoàng hậu, nhưng lại được thể hiện trong ngôn ngữ tạo hình của Phật giáo. Để hiểu vì sao, chúng ta nhìn lại cuộc đời người phụ nữ gắn với pho tượng ấy và truyền thống tượng hậu Phật thế kỷ XVII.*
  Hai tuyến phụ (biến cố hôn nhân năm 1630 và truyền thống *tượng hậu Phật*) chỉ phục vụ trực tiếp cho trục chính này, không cạnh tranh hay biến video thành bản tin hậu cung.
- **Phân tách ba lớp nhận thức trong thiết kế (`HG-1` Điều kiện 4 & 5):**
  1. **Sự kiện (`F-01`..`F-08`):** Chất liệu gỗ mít sơn son thếp vàng, kích thước `111 cm`, nguồn gốc từ **chùa Mật Sơn (Thanh Hóa)** đưa về **Bảo tàng Mỹ thuật Việt Nam (Hà Nội) năm 1992** (là **cùng một pho tượng**, `F-02`), mũ Phật A Di Đà, thủ ấn, áo rồng chầu phượng, biến cố năm 1630, việc trùng tu chùa Bút Tháp (1647), định nghĩa *tượng hậu Phật*.
  2. **Diễn giải học thuật (`I-01`, `I-02`):** Pho tượng thuộc dòng *tượng chân dung hậu Phật* kết hợp nét tả thực nhân thế với **quy ước ước lệ trang nghiêm của tượng thờ tôn giáo** (không khẳng định là bản sao sinh học chính xác tuyệt đối gương mặt ngoài đời của bà, `I-02`).
  3. **Ý niệm đạo diễn:** Sự đồng hiện của hai hệ thống biểu tượng (hoàng cung và Phật giáo) trên cùng một pho tượng giúp người xem đọc được cách người Việt thế kỷ XVII tưởng niệm một nhân vật lịch sử — không trình bày ý niệm này như ý định chắc chắn trong đầu nghệ nhân xưa.
- **Khác biệt với 2 video liền trước (`RULE-03-NOVELTY`):** Chuyển từ tranh cuộn ngang (`Video 08`) và vũ khí kim loại (`Video 09`) sang **điêu khắc gỗ sơn son thếp vàng dọc 9:16**, dùng kỹ thuật quét trục dọc có nhịp dừng nhận thức kết hợp tiếng chuông đồng `SFX-08_bowl` (`CH-11`).
- **Ranh giới bất biến:** Không viết lời thoại hay câu dẫn nguyên văn ở tầng này.

---

## 2. Cân bằng Hai trục Biên tập: Bối cảnh Triều chính – Tín ngưỡng & Số phận Con người (Dual-Axis Interlocking)

<!-- REQUIRED: MILITARY_AXIS, HUMAN_AXIS, INTERLOCKING_MECHANISM -->
| Trục nội dung | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm |
| :--- | :--- | :--- |
| **Trục Thiết chế Triều đình & Tín ngưỡng (Court & Religious Institution Axis)** | Đặt pho tượng vào đúng thiết chế lễ giáo Nho gia thế kỷ XVII và thực hành tín ngưỡng *tượng hậu Phật* trong chùa Việt | Ghi nhận khách quan cuộc can gián của các đại thần Nguyễn Thực, Nguyễn Danh Thế năm 1630 trước cuộc hôn nhân phá vỡ tôn ti thông thường (`F-06`, `H-01`), và thiết chế *tiền chủ hậu Phật* cho phép người có công đức với chùa được tạc tượng phụng thờ (`F-08`, `I-01`). |
| **Trục Số phận Con người (Human Experience Axis)** | Đặt cuộc đời bà Trịnh Thị Ngọc Trúc vào bối cảnh lịch sử xác thực, không suy diễn tâm lý hay tô hồng cảm xúc | Tóm gọn thân thế bà Trịnh Thị Ngọc Trúc (`F-05`, `F-06`), lựa chọn xuất gia và công đức trùng tu chùa Bút Tháp cùng con gái Công chúa Lê Thị Ngọc Duyên năm 1647 (`F-07`), dùng đúng chứng cứ sử liệu mà không dùng các từ cảm tính chưa kiểm chứng (*"tình yêu"*, *"cấm kỵ"*, *"tai tiếng"*). |

### Hồ sơ Nhân vật trung tâm theo Schema 5 Câu hỏi (`[HUM-SCHEMA]`): Hoàng hậu Trịnh Thị Ngọc Trúc (1595–1660)
<!-- SCHEMA: CHARACTER_PROFILE_LIST -->
1. **Bối cảnh lịch sử:** Con gái Thanh Đô Vương Trịnh Tráng; từng kết hôn với Cường Quận công Lê Trụ (tôn thất nhà Lê, vai bác họ vua Lê Thần Tông) và có 4 người con (`F-05`).
2. **Trải nghiệm thực tế:** Sau khi Lê Trụ bị tống giam vì tội mưu nghịch, năm Canh Ngọ 1630 bà được gả cho vua Lê Thần Tông (kém bà 12 tuổi) và lập làm Hoàng hậu, trở thành tâm điểm của những lá sớ can gián từ các quan đại thần Nho giáo (`F-06`, `H-01`).
3. **Lựa chọn & Hành vi:** Giữ ngôi vị hoàng hậu qua biến cố triều chính; cuối đời quy y Phật pháp (pháp danh Diệu Viên, pháp hiệu Pháp Tính) và cùng con gái là Công chúa Lê Thị Ngọc Duyên hưng công trùng tu chùa Bút Tháp năm 1647 (`F-07`).
4. **Cái giá & Hệ quả:** Sử quan Nho giáo đương thời ghi chép cuộc hôn nhân năm 1630 với thái độ phê phán khắt khe (`H-01`, `U-01`); song trong không gian Phật giáo, công đức của bà được ghi nhận qua hệ thống tượng thờ tại chùa Mật Sơn (`F-02`, `F-08`, `I-01`).
5. **Tiếng nói trực tiếp / Dấu vết nguyên bản:** Văn bia chùa Bút Tháp (1647), ghi chép năm Canh Ngọ 1630 trong *Đại Việt sử ký toàn thư*, và chính pho tượng gỗ mít sơn son thếp vàng lưu giữ tại Bảo tàng Mỹ thuật Việt Nam (`F-01`..`F-07`).

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn (Đã chỉnh sửa theo HG-1)

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính — **Đã chốt Phương án `1A` (Giải đáp sớm trong 15s đầu)**
<!-- REQUIRED: CENTRAL_IDEA, DRAMATIC_QUESTION, COGNITIVE_EPIPHANY -->
- **Phương án đã chọn (`1A` — Đã điều chỉnh nhịp mở):** *Câu đố thị giác Phật hay Hoàng hậu — giải đáp sớm để mở câu chuyện:*
  - `0–3s`: Cận cảnh chi tiết bất thường trên pho tượng (tượng Phật A Di Đà nhỏ trên đỉnh mũ miện và bàn tay kết ấn Vô Úy, `F-03`).
  - `3–8s`: Kéo khung lộ ra phẩm phục Hoàng hậu (áo vân kiên chạm rồng chầu phượng và gương mặt nữ giới, `F-04`).
  - `8–15s`: Xác nhận ngay danh tính — **đây là tượng Hoàng hậu Trịnh Thị Ngọc Trúc** (Bảo vật Quốc gia tại Bảo tàng Mỹ thuật Việt Nam, `F-01`) — rồi mới đặt **Câu hỏi kịch tính xuyên suốt:** *Tại sao một bà Hoàng hậu thời Lê Trung Hưng lại được tạc trong ngôn ngữ tạo hình của Phật giáo?*
- **Ý niệm trung tâm (Central Idea — `CH-17`):** Pho tượng không giấu đi thân phận Hoàng hậu hay những sóng gió lịch sử của bà Ngọc Trúc; nó đặt phẩm phục triều đình ngay bên trong tư thế tĩnh lặng của nhà Phật để tưởng niệm một con người có thật qua lăng kính công đức.
- **Điểm bùng nổ nhận thức (Cognitive Epiphany):** Ở pha 4 (`70–105s`), khi người xem hiểu khái niệm **tượng hậu Phật** bằng ngôn ngữ đơn giản (`F-08`: người có công với chùa được tạc tượng phụng thờ ngay trong chùa) và nhận ra pho tượng tại Bảo tàng Mỹ thuật Việt Nam vốn đặt thờ tại chùa Mật Sơn từ thế kỷ XVII (`F-02`).

---

### Module 2: Chuyển hóa Khán giả & Cung bậc Cảm xúc (120 giây — Đã tái phân bổ tỷ trọng)
<!-- REQUIRED: AUDIENCE_TRANSFORMATION, EMOTIONAL_CURVE -->
- **Sự chuyển hóa của người xem (Transformation):**
  - *Trước khi xem:* Thấy một pho tượng gỗ sơn son thếp vàng thoạt nhìn giống tượng Phật hoặc Bồ Tát trong bảo tàng.
  - *Sau khi xem:* Hiểu rõ từng chi tiết trên tượng (mũ Phật A Di Đà, thủ ấn, áo rồng phượng), biết về cuộc đời đầy biến cố của Hoàng hậu Trịnh Thị Ngọc Trúc và hiểu được thực hành tín ngưỡng **tượng hậu Phật** của người Việt thế kỷ XVII (`AX-7`, `F-08`, `I-01`).
- **Hành động sau câu chuyện (CTA — `QG3-CRIT-7`):** Một câu hỏi mở tinh tế (`CH-12`, [D-054](../../../../../Decisions/D-054_amn8-subtle-comment-prompt-every-video.md)) ở `105–116s` mời người xem tự quan sát lại toàn bộ pho tượng sau khi đã biết câu chuyện đằng sau, đi cùng thẻ hồ sơ bảo tàng 2 lớp (`CH-9`, `VA-05`). Bình luận ghim nhắc lại câu hỏi và liệt kê nguồn (`AX-8`, `AX-9`).
- **Nhịp kể & Phân bổ thời lượng 5 pha (120 giây, theo chỉ đạo Owner tại HG-1):**
  1. **Pha 1 — Câu đố thị giác & Nhận diện hiện vật (`0–15s`, 12,5%):** Từ chi tiết Phật giáo trên mũ miện (`0–3s`) $\rightarrow$ lộ phẩm phục rồng phượng (`3–8s`) $\rightarrow$ xác nhận ngay danh tính tượng Hoàng hậu Trịnh Thị Ngọc Trúc tại Bảo tàng Mỹ thuật VN và đặt câu hỏi *tại sao?* (`8–15s`).
  2. **Pha 2 — Đọc pho tượng (`15–35s`, 16,7%):** Dẫn mắt đọc rõ gương mặt (kết hợp tả thực và ước lệ trang nghiêm, `I-02`), cổ cao ba ngấn, áo vân kiên rồng chầu phượng, hai ấn tay và kích thước thật `111 cm` bằng gỗ mít sơn son thếp vàng (`F-01`, `F-03`, `F-04`).
  3. **Pha 3 — Cuộc đời & Biến cố 1630 (`35–70s`, 29,2%):** Chỉ giữ thông tin cần thiết để hiểu hoàn cảnh nhân vật: thân thế con chúa Trịnh Tráng, từng là vợ Lê Trụ (`F-05`), việc lập hậu năm 1630 cùng vua Lê Thần Tông và sự phản đối của các quan Nho giáo (`F-06`, `H-01`) — giữ giọng điềm tĩnh, không biến thành phiên tòa scandal.
  4. **Pha 4 — Cuối đời & Giải mã Tượng hậu Phật (`70–105s`, 29,2%):** Bước ngoặt quy y và công đức trùng tu chùa Bút Tháp năm 1647 cùng con gái Lê Thị Ngọc Duyên (`F-07`, đối chứng ảnh `VA-02`), nối mạch từ nơi thờ gốc chùa Mật Sơn về Bảo tàng Mỹ thuật Việt Nam năm 1992 (`F-02`), và **giải thích rõ ràng, dễ hiểu khái niệm *tượng hậu Phật* (`F-08`, `I-01`)**.
  5. **Pha 5 — Trở lại pho tượng & Kết (`105–120s`, 12,5%):** Trở lại toàn cảnh pho tượng với một nhận thức mới hoàn chỉnh (`AX-7`), câu hỏi mở `CH-12` và thẻ hồ sơ bảo tàng `end-card` (`VA-05`).

---

### Module 3: Kiến trúc Phơi bày Thông tin — **Đã chốt Phương án `3A` (Điều chỉnh tỷ trọng, không trì hoãn danh tính)**
<!-- REQUIRED: PLANTING_INFO, DELAYED_REVEAL, THE_TWIST -->
- **Nguyên tắc phơi bày (`3A` điều chỉnh):** Giải mã hiện tượng thị giác trên pho tượng trước (`0–8s`) $\rightarrow$ xác nhận danh tính ngay (`8–15s`) $\rightarrow$ đọc chi tiết pho tượng (`15–35s`) $\rightarrow$ kể biến cố 1630 như hoàn cảnh lịch sử (`35–70s`) $\rightarrow$ quay trở lại chính pho tượng để giải thích *tượng hậu Phật* (`70–105s`), để **pho tượng và lịch sử cùng giải thích lẫn nhau**.
- **Sử dụng kỹ thuật nối kiểu `3B` cục bộ:** Tại đoạn chuyển từ Pha 3 sang Pha 4, gắn trực tiếp sự kiện quy y (chữ sử) với chi tiết tượng Phật A Di Đà trên vương miện và thủ ấn (hình ảnh trên tượng) để mạch nhận thức không bị đứt.

---

### Module 4: Ngữ pháp Thị giác & Bảng màu — **Đã chốt Phương án `4A` + Kiểm thử Crop 9:16 Thực tế**
<!-- REQUIRED: PALETTE, CAMERA_GRAMMAR, VISUAL_MOTIFS, ASSET_CLASSES -->
- **Bảng màu & Vùng an toàn TikTok:** Sắc đỏ son – vàng thếp – gỗ mít nguyên bản của `VA-01` trên nền tối bảo tàng `#111215`; chữ trơn trắng ngà `#EDEDED` (`CH-15`, [D-121](../../../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)); điểm tập trung mắt `y = 860`, phụ đề `48 px` tại `y = 1460` ([D-029](../../../../../Decisions/D-029_subtitles-lower-focal-point-higher.md)).
- **Kết quả kiểm tra Crop 9:16 thực tế trên ảnh gốc `VA-01` (`3648 × 5472 px`, tỷ lệ `2:3`):**
  - *Toàn cảnh full-height 9:16:* Cắt từ chiều cao gốc `5472 px` theo tỷ lệ `9:16` cho khung `3078 × 5472 px` (chỉ xén `285 px` nền trắng hai bên mép, **giữ trọn vẹn 100% pho tượng từ chóp mũ miện xuống hết bệ gỗ** mà không mất bất kỳ phần tay hay đầu gối nào).
  - *Các khung cận cảnh Macro:* Mũ miện Phật A Di Đà (`~1640×2915 px`), gương mặt & cổ ba ngấn (`~1824×3242 px`), thủ ấn & áo vân kiên (`~2006×3566 px`) đều vượt xa độ phân giải xuất `1080×1920`, đảm bảo sắc nét tuyệt đối khi xuất video.
- **Thời lượng giữ hình theo nhận thức (không áp dụng máy móc 2,5–3s):** Thời gian dừng hoặc lia chậm trên mỗi chi tiết phụ thuộc trực tiếp vào lượng thông tin người xem cần quan sát trong câu chuyện (`AX-6`), kết hợp `4B` (đối chứng nhẹ hoặc cắt chuyển sạch) chỉ ở 1 nhịp ngắn khi nhắc Công chúa Lê Thị Ngọc Duyên (`VA-02`).
- **Phân loại tư liệu & Kho B-roll bối cảnh đa dạng (`D-113`):** Hoàn toàn **không giới hạn ở 1 tấm ảnh**. Video sử dụng **9 ảnh bảo tàng thật `CC0 / Public Domain` (`3464×5182` đến `5187×3369 px`)** gồm hiện vật chính `[T1-ARCHIVE]` (`VA-01`), các hiện vật đối chứng & bối cảnh `[T2-ILLUSTRATIVE]` (`VA-02`..`VA-04` tượng Công chúa Lê Thị Ngọc Duyên & Quận chúa Trịnh Thị Ngọc Cơ, `VA-06` tượng Quan Âm Hội Hà, `VA-07` Quan Âm Bút Tháp 1657, `VA-08` tượng hậu Phật Quận chúa Yên, `VA-09` lan can đá Bút Tháp 1647, `VA-10` Nghê sơn thếp đền vua Lê Thanh Hóa) và đồ họa bảo tàng `[T4-EXPLANATORY]` (`VA-05`); mỗi ảnh minh họa đều có nhãn chữ nhỏ ghi rõ tên hiện vật trên màn hình (`CH-9`). 0% ảnh AI (`T7`).

---

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng (Audio Grammar & Silence Mapping)
<!-- REQUIRED: BGM_CHARACTER, FOLEY_AMBIENCE, SILENCE_MAPPING -->
- **Nhạc nền chủ đạo (BGM — [D-117](../../../../../Decisions/D-117_amn8-southern-tour-background-music-required.md)):** Nhạc cụ mộc phương Đông trầm tĩnh (đàn tranh/tỳ bà thưa nhịp phối pad/cello ambient ở mức −22 dB đến −25 dB dưới giọng đọc).
- **Tiếng động (`CH-11`, `SFX-01`..`SFX-08`):** `SFX-08_bowl` (chuông đồng thiền trầm) mở đầu trên hình tượng Phật A Di Đà và đặt ở Pha 4 khi giải thích *tượng hậu Phật*; `SFX-02_chime` chuyển nhịp; `SFX-05_card` & `SFX-07_linger` cho thẻ hồ sơ cuối `end-card`.
- **Bản đồ khoảng lặng (`[QG3-CRIT-4]`):**
  - *Khoảng lặng 1 (cuối Pha 1, ~giây 14–15,5):* Nghỉ giọng `1,5 giây` ngay sau khi đặt câu hỏi *"Vì sao một Hoàng hậu lại được tạc như Phật?"*, giữ âm nền bảo tàng (−36 dB) và dư âm chuông đồng trên toàn cảnh pho tượng.
  - *Khoảng lặng 2 (Pha 4, ~giây 98–99,5):* Nghỉ giọng `1,5 giây` ngay sau khi giải thích xong khái niệm *tượng hậu Phật* để người xem kịp nhìn lại sự hòa quyện giữa áo rồng phượng và đôi tay kết ấn trước khi vào phần kết.

---

### Module 6: Góc nhìn Tác giả & Điểm neo Giác quan (Authorial Perspective & Sensory Anchors)
<!-- REQUIRED: AUTHORIAL_STANCE, SENSORY_ANCHORS -->
- **Góc nhìn tác giả (`CH-13`, `CH-16`):** Khách quan, điềm tĩnh, trung thực với bằng chứng; nêu rõ sự khác biệt giữa ghi chép của sử quan Nho giáo (`H-01`, `U-01`) với truyền thống tôn vinh công đức của nhà chùa (`F-08`), không phán xét và không hư cấu tâm lý.
- **Ba điểm neo giác quan:** (1) Lớp sơn son thếp vàng đỏ thẫm – vàng kim trên gỗ mít (`F-01`); (2) Bàn tay kết ấn Vô Úy đặt trước áo vân kiên chạm rồng chầu phượng (`F-03`, `F-04`); (3) Tiếng chuông đồng thiền trầm `SFX-08_bowl` (`CH-11`).

---

## 4. Rà soát Cổng QG-3 & Phê duyệt của Người phụ trách (Owner Sign-off — 🔴 HG-1)

- [x] `[QG3-CRIT-1]` Đủ 6 module đạo diễn chi tiết, bám 1 trục chuyện duy nhất và phân bổ 120s cân đối (`0–15 / 15–35 / 35–70 / 70–105 / 105–120`).
- [x] `[QG3-CRIT-2]` Giải đáp sớm nghịch lý Phật / Hoàng hậu trong 15s đầu và dẫn tới cách hiểu mới về pho tượng ở cuối phim.
- [x] `[QG3-CRIT-3]` Cân bằng hai trục (Thiết chế triều đình/tín ngưỡng & Số phận con người) kèm `[HUM-SCHEMA]`, loại bỏ hoàn toàn từ ngữ cảm tính chưa có căn cứ.
- [x] `[QG3-CRIT-4]` Bản đồ khoảng lặng chỉ rõ 2 vị trí, giữ âm nền −36 dB.
- [x] `[QG3-CRIT-5]` Owner đã phê duyệt chính thức (`PASS 🔴 HG-1`, 2026-11-22).
- [x] `[QG3-CRIT-6]` Đã chốt **`1A + 3A + 4A`** theo lựa chọn có điều kiện của Owner và kiểm thử crop 9:16 thực tế trên `VA-01`.
- [x] `[QG3-CRIT-7]` Đã chốt câu hỏi mở `CH-12` + bình luận ghim nguồn, không mồi tương tác thô.

<!-- REQUIRED: OWNER_APPROVAL_BLOCK -->
- [x] Phê duyệt bản thiết kế đạo diễn đã sửa để mở Tầng 4 (`04_STORY_ARCHITECTURE.md`) và Tầng 5 (`vi/05_SCRIPT.md`).
- **Quyết định sơ bộ của Owner (2026-11-22):** *"Chọn `1A + 3A + 4A`, có điều kiện chỉnh sửa trước khi duyệt HG-1."*
- **Xác nhận sau sửa (2026-11-22):** *"Ok chuyển"* (Okay, proceed — Nathan Tran duyệt HG-1 sau khi đã hoàn tất 6 điều kiện chỉnh sửa và bổ sung kho 9 ảnh B-roll `CC0 / PD`).
- **Chữ ký Owner:** Nathan Tran (2026-11-22)
