# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản ngắn 9:16)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained — Funnel Short (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16` · **`REALIZATION_PROFILE`:** `Footage-Led Historical Encyclopedia` — *Observation-led Discovery* (`VF-01, 02, 03, 06`, `VA-05, 07` + đồ họa `T4`, `0` `T7`, `0` `T8` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md))
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia`)
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.0` *(đồng bộ [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.0`; trình Owner duyệt `HG-1`)*

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Thay vì tóm tắt nhồi nhét hàng chục loại trực thăng vào một phút ngắn ngủi, bản dọc `9:16` (phễu [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md)) kể **một câu chuyện vật lý và con người hoàn chỉnh, độ tò mò cực cao từ sổ bằng chứng `EP-03`**: tại sao giữa năm `1967`, chiếc trực thăng cứu thương mang chữ thập đỏ `UH-1D` tại vùng núi Tây Nguyên lại chỉ treo cẩu nổi **`184 pound`** trong cái nóng `95°F`—không đủ nhấc nổi một người lính bị thương—và cú thay động cơ tưởng như vô hình bên ngoài đã cứu thế giới tải thương *Dust Off* như thế nào.
- **Điều kiện đầu vào:**
  - [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) (`v1.1`), [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`🟢 PASS`: `F-03, F-04, F-05`, `SF-01, SF-05`, `SRC-563, SRC-604`) và [`../assets/MANIFEST.md`](../assets/MANIFEST.md).
  - Áp dụng đúng chuẩn tinh gọn `Profile A: Short 9:16` (`2–3` mệnh đề cốt lõi `F-03..05`, `3–5` tư liệu sạch quyền đã có trên đĩa).
- **Ràng buộc định dạng & ngách:**
  - Khung dọc `1080×1920`, thời lượng mục tiêu **`55–68 s`** (cửa sổ `60–130 s` của `[PLAT-SHORTS]`).
  - **Vùng an toàn `9:16` (`03_STYLE_GUIDE.md` §1.2):** Toàn bộ chủ thể chính, chữ `T4` và nhãn `source-tag` giữ gọn trong vùng `top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`).
  - **Phi thao tác & Phi bạo lực (`[BAN-01]`, `[BAN-06]`):** `0` cảnh máu me/thương tích cận mặt; `0` chỉ dẫn khởi động hay nâng cẩu chi tiết.
- **Phụ thuộc trọng yếu:** **Chạy ngay `0` phụ thuộc ngoài** bằng `VF-01` (`1080p` USMC `127-R-4819`), `VF-03` (`1040VI1524` Lai Khê cất cánh bụi đỏ), `VF-02` (`1080p` khoang cửa mở `UH-1`), `VA-07` (`93rd Evac` Dustoff sạch `1443×1175`), `VA-05` (`UH-1 CC0`).

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột `01` — Vật lý thiết kế thực địa `9:16`)* | **Cặp `UH-1D` (`L-11` engine: `184 lb` @ `95°F` Highlands hover) vs `UH-1H` (`L-13` engine: `1.063 lb`, `+27%` HP, `-9%` fuel)** (`F-03, F-04`, `SF-01`, `SRC-604` tr. `68–69`). | Ngoại hình gần như giống hệt nhưng chỉ một thông số động cơ trong khí nóng cao nguyên đã quyết định sống còn của phi vụ cẩu treo (`9/100` phi vụ Đại đội `498` phải hủy). |
| **`[AXIS-HUM]`** *(Điểm neo con người xác thực)* | **Phi vụ tải thương *Dust Off* (`850.000–900.000` lượt di tản `1962–1973`, khoảng một nửa là quân & dân Việt Nam)** (`F-05`, `SRC-604` tr. `116–117`). | Đưa con số vật lý `184 lb` trở về ý nghĩa thực của con người trên mặt đất mà không cần bi kịch hóa. |

**`[HUM-SCHEMA]`:** `N/A` tiểu sử một nhân vật trung tâm trong bản 60 giây (tập trung vào tập thể phi hành đoàn cứu thương *Dust Off* và đơn vị thử nghiệm vùng Cao nguyên; giữ câu hỏi rộng chuyển về bản dài).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo (dẫn Layer 0):** Đồng bộ [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md), [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md) & [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.2 (`Profile A: Short 9:16`). Người dẫn sắc sảo, tò mò thật; dùng cảnh động lịch sử ngay giây `0.0 s`.
- **Trình tự khám phá:** Nhìn trực thăng `UH-1` bay cất cánh (`VF-03`/`VF-01`) $\rightarrow$ nhận cú sốc con số **`184 lb`** trên bàn cân so sánh trực quan (`1` người lính + trang bị nặng hơn giới hạn đó) $\rightarrow$ hiểu cơ chế **không khí loãng & cái nóng `95°F`** làm cánh quạt "hụt hơi" $\rightarrow$ chứng kiến bước nâng cấp **`UH-1H` (`1.063 lb`)** mở khóa `5` người một lần tời $\rightarrow$ khép bằng quy mô **`850.000–900.000`** lượt di tản và cầu nối về bản dài `EP-03`.
- **Narrative Engine:** `Footage-led Discovery × Physical Constraint Hook` — *Why couldn't Vietnam's most famous helicopter hover-lift even ONE wounded soldier in the Central Highlands?*
- **Hai Engine & Payoff:** *Knowledge Engine* = hiểu `density altitude` (khí nóng/độ cao làm mất lực nâng cánh quạt) bằng trực giác không cần công thức; *Entertainment Engine* = cú xoay chuyển *"Aha! Hóa ra vỏ máy bay giữ nguyên mà trái tim động cơ thay đổi"* ngắn gọn, sảng khoái.
- **Hướng đề xuất & đánh đổi:** Đã loại phương án cắt nhanh **7 trực thăng trong 60 giây (`8 s/chiếc`)** vì gây bội thực tên mã trên màn hình điện thoại và phá chuẩn safe zone. Chọn **1 nghịch lý thiết kế sắc nhất** làm phễu kéo khán giả sang bản dài [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md).
- **Lựa chọn thay thế giữ dự phòng nếu Owner muốn:** Phễu #2 *"Why the U.S. Had to Thin the Huey Into a 36-Inch Cobra (`VA-05` vs `VA-12`)"* dùng chung mô hình `55–65 s`.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-EVIDENCE-COMPATIBLE` — trình khóa `HG-1`):**
  - **Tiêu đề chính đề xuất (`<= 55` ký tự):** **`Why the Huey Couldn't Lift One Soldier in Vietnam`** (`49` ký tự).
  - **Phương án A/B giữ lại:** **`One Engine Change That Saved Vietnam Medevac`** (`45` ký tự).
  - **Khung mở (`0–3 s`, tự hiểu khi tắt tiếng trong safe zone `y: 260–1320 px`):** Cảnh động `VF-03` (`UH-1` bay là là trên lớp bụi đỏ Lai Khê, crop/contain vừa khung dọc trung tâm) với thẻ chữ đậm rõ nét phía trên: **`MAX HOVER LIFT: 184 LB`** (dòng nhỏ gọn: *95°F · Central Highlands*).
- **Nhịp & Cầu nối (`~58–65 s`):**
  - `0–12 s`: Hook `VF-03` + phép thử `184 lb` (`498th Med Co` phải hủy `9/100` phi vụ tời vì không giữ nổi độ treo, `F-04`).
  - `12–34 s`: Giải thích trực quan khí nóng–cao nguyên làm hụt lực đẩy cánh quạt (`VF-08` góc nhìn núi cao nguyên) $\rightarrow$ so sánh đồ họa `T4` không công thức rườm rà.
  - `34–50 s`: Bước chuyển `UH-1D` $\rightarrow$ **`UH-1H` (`L-13`: `+27%` công suất, `-9%` nhiên liệu)** vọt lên **`1.063 lb`** (`VF-02` / `VA-05` + `VA-07` tải thương sạch cất cánh).
  - `50–62 s`: Ý nghĩa thực tế (`850.000–900.000` lượt di tản `Dust Off`, khoảng một nửa là người Việt, `F-05`) + kết chuyển về bản dài **`The Helicopters of the Vietnam War Explained`** (nút Related Video).

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~60 s`) | Người xem học gì và vì sao quan trọng | Giá trị & lý do đi tiếp | Bằng chứng & giới hạn |
| :--- | :--- | :--- | :--- |
| **1 · Hover Limit Hook (`0–12 s`)** | Chiếc trực thăng đa năng nổi tiếng nhất chiến tranh (`UH-1D`) có lúc chỉ treo cẩu được `184 lb` trên cao nguyên. | Nghịch lý vật lý ngay lập tức: *một người lính và cái cáng nặng hơn con số đó!* | `F-04`, `VF-03`. Thiết yếu. |
| **2 · Why Thin Hot Air Breaks Lift (`12–34 s`)** | Nhiệt độ `95°F` cộng độ cao vùng Tây Nguyên làm không khí loãng đi, khiến hai lá cánh quạt `UH-1D` hụt lực nâng ở độ cao trên `20 ft`. | Khán giả tự hiểu nguyên nhân môi trường chỉ qua cảnh cao nguyên + `1` hình đối sánh cánh quạt. | `F-04`, `VF-08`. Thiết yếu. |
| **3 · The Quiet `L-13` Upgrade (`34–50 s`)** | Gần như giữ nguyên thân vỏ, `UH-1H` (`7/1967`) đổi sang động cơ mạnh hơn `27%` và tốn ít hơn `9%` xăng — nâng ngưỡng treo lên **`1.063 lb`** (`5` cáng tời). | Giải tỏa câu đố (*Puzzle Pieces Clicking*) và thấy lý do `2.399` chiếc `UH-1H` phủ kín bầu trời sau này. | `F-03, F-04`, `VF-02`, `VA-07`. Thiết yếu (giữ rõ phạm vi tồn kho `~1973`). |
| **4 · Human Payoff & Long Bridge (`50–62 s`)** | Khép lại quy mô `850.000–900.000` lượt di tản *Dust Off* (một nửa là người Việt) và mở cánh cửa tới bản dài khám phá toàn bộ các dòng trực thăng hai phía. | Trọn vẹn câu chuyện trong `1` phút và kích thích tò mò xem các thiết kế cực đoan hơn (`CH-54`, `Cobra`, `Mi-6`) ở bản dài. | `F-05`, `VF-01`. Thiết yếu (`D-088`). |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác (`D-216`):** Chỉ `1` focal point mỗi cảnh đặt trọn trong vùng an toàn `y: 260–1320 px, x <= 910 px`; `source-tag` đặt ở góc trên trái `y = 238 px` (dưới ngưỡng `top >= 12%`) thay cho đáy `0.955` của bản dài để không dính UI TikTok/Shorts (`03_STYLE_GUIDE.md` §1.4). Phim `VF-01..03, 08` dùng `contain` gọn sắc hoặc zoom nhẹ giữ chi tiết trung tâm khung dọc (`480×360` không phóng quá bể hạt, ưu tiên đặt trên nền bảng *Field Guide* `#0F1216` kèm nhãn nguồn); tuyệt đối không dùng ảnh có vết thương cận mặt (`VA-08`).

| Bước chuyển | Hình cần thấy & nguồn | Quyền & nhãn công khai | Dự phòng |
| :--- | :--- | :--- | :--- |
| **Mở `184 lb` & bụi đỏ** | `VF-03` (`1040VI1524` Lai Khê) + thanh đối chiếu trọng lượng `184 lb` (`T4`). | `🟢 CLEARED PD-USGov` (`0` chữ nhỏ ở đáy). | Dùng `VF-01` (`1080p`) nếu cần độ nét tối đa ở giây `0`. |
| **Khí loãng cao nguyên** | `VF-08` (góc nhìn từ cửa `UH-1` xuống núi non cao nguyên) + đồ họa `95°F`. | `🟢 CLEARED PD-USGov`. | Cắt ảnh `VA-05` + bản đồ Tây Nguyên `T4`. |
| **Lột xác `1.063 lb` & *Dust Off*** | `VF-02` (`1080p` khoang mở `UH-1`) + `VA-07` (`UH-1` tải thương cất cánh sạch) + thang nhảy `184 -> 1.063 lb`. | `🟢 CLEARED WITH CONDITIONS` (ghi công `US National Archives · 127-R-4819` tại `y = 238 px`). | Ảnh `VA-05 CC0`. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Giọng đọc & mastering (`03_STYLE_GUIDE.md` §3.2 & §4.2):** Nhịp nhanh gọn trên feed (`160–175 WPM`, tiếng Anh rõ tự nhiên, không ép `retime` phá ngữ điệu), mastering `-14.0 LUFS / <= -1.0 dBTP`, nhạc nền nằm dưới giọng `12–26 dB`. Tắt hoàn toàn âm nền rè của băng lưu trữ gốc; thiết kế mạch âm thanh đơn giản (`mạch nhịp nhẹ` + tiếng gió cánh quạt thiết kế nhẹ ở mở đầu, phân tách minh bạch là âm thiết kế).
- **Silence Map:** Một nhịp hẫng âm thanh rất ngắn `~0.8 s` ngay khi con số **`184 lb`** xuất hiện trước khi chữ so sánh trọng lượng hiện ra; không lạm dụng khoảng dừng liên tục làm mất giữ chân giây đầu.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & Audience Contract (`NO PRIOR MODEL`):** Giải thích trực tiếp *"the U.S. Army's main utility helicopter—known as the Huey—"* trước khi đọc mã `UH-1D`/`UH-1H`; nhắc rõ quy mô `~half of those 850,000–900,000 Army medical flights carried Vietnamese soldiers and civilians` (`F-05`) để giữ chuẩn nhân văn và góc nhìn Việt Nam ngay cả trong lát cắt kỹ thuật 60 giây. Bàn giao cho Layer 4 chia `4–6` beat siêu gọn trước Layer 5.

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint (`Short v1.0`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Chỉ dùng `F-03, F-04, F-05` đã đóng băng ở `QG-2`; hoàn toàn phi thao tác, không viết lời thoại hay danh sách shot. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Bám trục `D-215` & `D-088`, mở giây `0–3 s` bằng footage thật `VF-03`/`VF-01` & nghịch lý `184 lb` hoàn toàn khớp `Title`. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Kết hợp `[AXIS-MIL]` (động cơ–nhiệt độ cao) & `[AXIS-HUM]` (`850.000–900.000` lượt di tản Mỹ–Việt). |
| `[QG3-CRIT-4]` | **🟢 PASS** — Âm thanh tinh gọn cho feed `9:16`, phân biệt âm thiết kế, một nhịp lặng `~0.8 s` có chủ đích. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Safe zone `9:16` tuân thủ từng pixel (`top >= 12%`, `bottom >= 28%`, `right >= 15%`), ngôn ngữ *Function-First*. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Lý giải rõ vì sao chọn `1` câu chuyện sắc nhất thay vì điểm nhanh nhiều loại máy bay. |
| `[QG3-CRIT-7]` | **🟢 PASS** — `100%` cảnh dựa trên clip & ảnh sạch sẵn trên đĩa, không phụ thuộc tài sản `🔴`. |
| `[QG3-CRIT-8]` | **⚪ Pending — chờ quyết định của Owner tại `🔴 HG-1`** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `[Chờ Owner — trình duyệt v1.0 ngày 2026-12-14]`
- **Hướng được duyệt, phiên bản và điều kiện:** `[Chờ Owner đồng bộ cùng long/03_DIRECTOR_BLUEPRINT.md]`
- **Packaging và `REVALIDATION_SCOPE`:** `[Chờ Owner khóa]`
