# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản ngắn 9:16)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana — Funnel Short (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16` · **`REALIZATION_PROFILE`:** `Historical Aviation Adventure Documentary` — *Footage-led Historical Discovery × Mechanical Paradox* (`VF-01`, `VF-03` + `VA-01`, kết hợp lớp UI/đồ họa [`D-217`](../../../../../Decisions/D-217_all-projects-ai-generated-ui-and-decorative-graphics.md); `0` `T7`, `0` `T8` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md); giữ `AO-01 LC-47746a` tùy chọn Tầng 6)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia`)
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.3` — Locked Option **`3B` (`H-21 Shawnee` — *"The Flying Banana"*)** & Reverse-Synced Short Title **`Before the Huey: Vietnam's Flying Banana`** *(Owner duyệt [`SRC-607`](../../../Sources.md) & [`SRC-609`](../../../Sources.md), `PACKAGING-LOCKED`, đồng bộ [`short/en/05_SCRIPT.md`](en/05_SCRIPT.md) `v1.1`)*

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo (Phương án `3B` được Owner chọn tại `HG-1`):** Bản dọc `9:16` (phễu [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md)) mở bằng một câu hỏi nhìn thấy ngay trong `3` giây đầu: đặt bóng dáng cong kỳ lạ của chiếc **`H-21C Shawnee`** (*"The Flying Banana"*, `VA-01`) đối chiếu cạnh hình dáng trực thăng tua-bin **`UH-1 Huey`** (`VF-01` / `VF-03`) để khán giả tự hỏi vì sao trực thăng Mỹ đời đầu vào miền Nam Việt Nam cuối năm `1961` lại có hình dáng như thế — và vì sao động cơ piston nóng bức (`~1 hp / 3 lb` trọng lượng động cơ) khiến nó nhanh chóng nhường bầu trời lại cho thế hệ trực thăng tua-bin vào giữa năm `1964` (`F-01, F-02, F-03`).
- **Điều kiện đầu vào:**
  - Đồng bộ [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.2`, [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) `v1.1`, [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`F-01`, `F-02`, `F-03`, `I-01`) và [`../assets/MANIFEST.md`](../assets/MANIFEST.md).
  - Áp dụng đúng chuẩn tinh gọn `Profile A: Short 9:16` (`1–2` mệnh đề cốt lõi `F-01..F-03`, `3–4` tư liệu sạch quyền đã xác minh + đồ họa đối chiếu `D-217`).
- **Ràng buộc định dạng & ngách:**
  - Khung dọc `1080×1920`, thời lượng mục tiêu **`50–60 s`** (không kéo runtime bằng lặp cảnh hay nhồi thông số).
  - **Vùng an toàn `9:16` (`03_STYLE_GUIDE.md` §1.2):** Toàn bộ chủ thể chính, chữ `T4` và nhãn `source-tag` giữ trong khung thoáng `top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`).
  - **Phi thao tác & Phi bạo lực (`[BAN-01]`, `[BAN-06]`):** Chỉ giải thích bối cảnh lịch sử (`11/12/1961` tàu `USNS Core` cập bến Sài Gòn đến `27/6/1964` rút khỏi Lục quân Mỹ tại Việt Nam), cấu trúc hai cánh quạt song song và giới hạn vật lý piston trong khí hậu nhiệt đới; **tuyệt đối không** hướng dẫn kỹ thuật lái, bảo dưỡng hay bay chiến thuật.
- **Tư liệu thực thi & dự phòng đã kiểm:**
  - Đường truyền Archive.org (`AO-01 LC-47746a`) hiện nghẽn băng thông khi kiểm tải nhanh (`45 s`, [`VD-06`](../DECISIONS.md)), nên tuyến chính chạy ngay bằng ảnh lưu trữ NARA `VA-01` (`1361×1049`, hàng `H-21` trên đường băng `2/1963`), phim động `1080p` `VF-01` & `VF-03` (`UH-1` làm đối trọng tua-bin thực địa) cùng lớp `03 Historical Editorial UI` (`D-217`); giữ `AO-01` ở trạng thái tùy chọn nâng cấp nếu đường truyền thông thoáng ở Tầng 6.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột `01` — Phát hiện hình dáng & giới hạn công nghệ `9:16`)* | **Trực thăng hai cánh quạt `H-21C Shawnee` ("The Flying Banana", `1961–1964`) đối chiếu `UH-1 Huey`** (`F-01`, `F-02`, `F-03`, `SRC-563` tr. `13–14, 270`). | Một khung hình đủ đặt dấu hỏi: trước khi chiếc Huey trở thành biểu tượng, bầu trời Việt Nam từng mở màn bằng cỗ máy thân cong gắn động cơ piston ồn và nóng này. |
| **`[AXIS-HUM]`** *(Neo bối cảnh con người không gượng gạo)* | **Hai đại đội `8th` & `57th` cập cảng Sài Gòn ngày `11/12/1961` trên tàu `USNS Core` và những phi công–tổ lái trực tiếp vật lộn với khí hậu nóng ẩm nhiệt đới (`VA-01`)**. | Đặt máy bay vào thời điểm thật (`12/1961–6/1964`) với quy mô `20` lính mỗi chuyến chở quân mà không bịa nội tâm tổ lái. |

**`[HUM-SCHEMA]`:** `N/A` tiểu sử cá nhân riêng (giữ góc nhìn thiết kế–lịch sử đại chúng; không suy diễn cảm xúc người đứng cạnh đường băng trong `VA-01`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo:** Đồng bộ hoàn toàn [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.2` (*Historical Aviation Adventure Documentary*, `Battlefield Bronze / editorial print`, nhẹ nhàng tò mò, không giọng đọc bảng thông số).
- **Trình tự khán giả:** Bắt gặp ngay đường thân cong kỳ lạ của **`H-21C Shawnee`** trên đường băng Việt Nam (`VA-01`) đối chiếu thoáng với **`UH-1`** (`VF-03`) $\rightarrow$ nghe câu chuyện chuyến tàu `USNS Core` đưa hai đại đội đầu tiên đến Sài Gòn cuối `1961` (`F-01`) $\rightarrow$ hiểu nút thắt vật lý (`1 mã lực` cần tới `~3 pound` động cơ piston, cộng khí hậu nóng ẩm làm tụt lực nâng, `F-02, F-03`) $\rightarrow$ thấy lý do Lục quân Mỹ phải rút `H-21` khỏi chiến trường giữa `1964` để chuyển sang động cơ tua-bin $\rightarrow$ mở cầu nối tự nhiên sang bản dài `EP-03`.
- **Narrative Engine:** `Footage-led Historical Discovery × Visual Shape Surprise`.
- **Lý do chốt `3B`:** `H-21 Shawnee` vừa tạo ấn tượng thị giác tức thì trên màn hình dọc (*"con chuối bay"*), vừa đóng vai trò **chương mở đầu tự nhiên** cho cả bản dài (*The Helicopters of the Vietnam War Explained*), giúp khán giả xem xong Short muốn bấm tiếp sang tập dài để gặp những hình dáng dị biệt khác (`CH-54`, `HH-3E`, `Mi-6`).

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-LOCKED` — Owner khóa `2026-12-14` tại `HG-1` & cập nhật tại [`SRC-609`](../../../Sources.md)):**
  - **Tiêu đề chính (`<= 55` ký tự):** **`Before the Huey: Vietnam's Flying Banana`** (`40` ký tự — cập nhật đồng bộ với câu mở `05 v1.1`).
  - **Biến thể A/B:** **`Why Early Vietnam Helicopters Bent Like Bananas`** (`48` ký tự) · **`Why This 1961 Chopper Looked Like a Banana`** (`42` ký tự).
  - **Khung mở (`0–3 s`, vùng an toàn `y: 260–1320 px`):** Đặt ảnh thật hàng `H-21C` trên đường băng `1963` (`VA-01`) làm chủ thể trung tâm kết hợp khung đồ họa chỉ đường thân cong `03 Historical Editorial UI` (`D-217`), đối chiếu nhanh bóng cánh quạt `UH-1` (`VF-01`); không chèn chữ giật gân hay khung cảnh báo giả.
- **Nhịp & Cầu nối (`~54–58 s`):**
  - `0–8 s`: Hook hình dáng cong của `H-21` (`VA-01`) đặt câu hỏi vì sao trực thăng Mỹ đời đầu trông lạ như vậy.
  - `8–21 s`: `11/12/1961` — tàu `USNS Core` đưa hai đại đội đầu tiên mang `H-21C` (`~80 knots`, chở `20` lính, hai cánh quạt song song bỏ cánh quạt đuôi) vào Sài Gòn (`F-01`).
  - `21–36 s`: Gặp khí hậu nóng ẩm Việt Nam (`F-02, F-03`): động cơ piston nặng (`~1 hp / 3 lb`) hụt công suất rõ rệt so với động cơ tua-bin gọn nhẹ trên chiếc Huey (`VF-01` / `VF-03`).
  - `36–51 s`: Trước `27/6/1964`, `H-21` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam (`F-01`), mở đầu cuộc bùng nổ hàng loạt hình dáng trực thăng mới trong bản dài **`The Helicopters of the Vietnam War Explained`** (`D-088`).

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~56 s`) | Người xem học gì và vì sao quan trọng | Giá trị & lý do đi tiếp | Bằng chứng & giới hạn |
| :--- | :--- | :--- | :--- |
| **1 · Shape Hook (`0–8 s`)** | Thấy `H-21C Shawnee` ("Flying Banana") với thân cong ngược đời hoàn toàn khác `UH-1`. | Giữ chân ngay ở `3` giây đầu feed dọc bằng hình dáng thật. | `F-01`, `VA-01`, `VF-01`. Thiết yếu. |
| **2 · The 1961 Arrival (`8–21 s`)** | `11/12/1961`, hai đại đội trực thăng đầu tiên cập bến Sài Gòn bằng `H-21C` hai cánh quạt song song chở `20` người. | Nối trực tiếp hình dáng lạ với khoảnh khắc lịch sử mở màn kỷ nguyên trực thăng ở Việt Nam. | `F-01` (`SRC-563` tr. `13–14, 270`), `VA-01`. Thiết yếu. |
| **3 · Heat & Engine Wall (`21–36 s`)** | Động cơ piston cồng kềnh (`~1 hp / 3 lb` trọng lượng động cơ) sụt lực nâng mạnh trong nhiệt ẩm nhiệt đới, thua xa động cơ tua-bin gọn nhẹ của `UH-1`. | Cảm giác vỡ lẽ *"nguyên nhân vật lý"* thay vì đọc thông số suông. | `F-02`, `F-03` (`SRC-592`, `SRC-604`), `VF-03`. Thiết yếu. |
| **4 · Turnover & Bridge (`36–56 s`)** | Rút khỏi tác chiến Lục quân Mỹ tính đến `27/6/1964`, mở đường cho toàn bộ thế hệ trực thăng mới trong tập dài `EP-03` (`D-088`). | Chốt gọn nhận thức lịch sử và dẫn mượt sang bản dài *The Helicopters of the Vietnam War Explained*. | `F-01`, `I-01`, `VF-01`. Thiết yếu. |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Bản sắc & Safe Zone (`9:16`):** Nền *Battlefield Bronze* / giấy lưu trữ sạch (`Historical Aviation Adventure`), `source-tag` đặt ở `y = 238 px` trong vùng an toàn; phân tách rõ ảnh `T1-ARCHIVE` (`VA-01`), phim `T1-ARCHIVE` (`VF-01`, `VF-03`, ghi công `US National Archives · 127-R-4819` cho `VF-01`) với lớp đồ họa chỉ dẫn/đối chiếu `03 Editorial UI` (`D-217`).

| Bước chuyển | Hình cần thấy & nguồn | Quyền & nhãn công khai | Dự phòng |
| :--- | :--- | :--- | :--- |
| **Thân cong `H-21` 1963** | `VA-01` (`111-CCV-100-CC22653`, `1361×1049`, hàng `H-21` trên sân bay `2/1963`) + đồ họa nét chỉ hình dáng `03 Editorial UI` (`D-217`). | `🟢 CLEARED` (`PD-USGov`). | Nếu kéo được `AO-01 LC-47746a` ở Tầng 6: chèn đoạn `H-21` cất cánh thật thay một nửa thời lượng ảnh tĩnh `VA-01`. |
| **Đối trọng tua-bin `UH-1`** | `VF-01` (`127-R-4819`, `1080p`) & `VF-03` (`Lai Khê`, `PD-USGov`) + đồ họa đối sánh tỷ lệ piston/tua-bin `T4` (`D-217`). | `🟢 CLEARED` (`CC BY 3.0` ghi công NARA `127-R-4819` / `PD-USGov`). | Không thiếu vì `VF-01..03` đã nằm sẵn trên đĩa. |
| **Cầu nối tập dài `EP-03`** | Nhịp cắt nhanh lưới các thế hệ kế tiếp đã sạch quyền (`VF-04` `CH-47`, `VA-12` `AH-1G`, `VA-17` `CH-54`) dẫn về tiêu đề bản dài. | `🟢 CLEARED` (`PD-USGov`). | Giữ `VF-04` + thẻ tiêu đề `EP-03` sạch tối giản. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Giọng & Nhạc (`Curious retro / adventure`):** Giữ cấu hình giọng `Eleven v4` thống nhất với bản dài (`160–180 WPM` tự nhiên theo `03_STYLE_GUIDE.md` §4.2, không kéo nén âm), âm gốc `VF` tắt sạch, nhạc nhịp hàng không cổ điển nhẹ có đoạn ngắt gọn `~0.6 s` khi so ảnh piston với tiếng cánh quạt tua-bin thiết kế.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Audience Contract (`NO PRIOR MODEL`):** Gọi ngay *"the bent, twin-rotor H-21 — nicknamed the Flying Banana"* trước khi nêu thuật ngữ động cơ piston vs tua-bin; dùng tối đa `2` mốc ngày ngắn (`December 1961`, `June 1964`) và dẫn mượt về [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md).

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Short Blueprint (`v1.2 — Option 3B`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Chỉ dùng `F-01`, `F-02`, `F-03`, `I-01` đã khóa ở `QG-2`; phi thao tác tuyệt đối, không viết lời thoại hay shot list. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Đồng bộ triết lý `Historical Aviation Adventure` với `long/03 v1.2`; mở `0–3 s` bằng dáng cong `H-21` gây tò mò ngay lập tức. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Giữ `[AXIS-MIL]` + neo bối cảnh `12/1961` Sài Gòn `[AXIS-HUM]`, `0` suy diễn nội tâm. |
| `[QG3-CRIT-4]` | **🟢 PASS** — Tách âm thiết kế vs tư liệu, nhịp ngừng hợp feed dọc. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Tuân thủ vùng an toàn `9:16` (`03_STYLE_GUIDE.md` §1.2), *Function-First*. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Owner đã chốt phương án **`3B` (`H-21 Shawnee`)** và `PACKAGING-LOCKED` tại [`SRC-607`](../../../Sources.md). |
| `[QG3-CRIT-7]` | **🟢 PASS** — Bộ tư liệu tuyến chính (`VA-01`, `VF-01`, `VF-03`, `VF-04` + lớp đồ họa `03 Editorial UI` [`D-217`](../../../../../Decisions/D-217_all-projects-ai-generated-ui-and-decorative-graphics.md)) đã sạch quyền và sẵn sàng chạy ngay không cần chờ `AO-01`. |
| `[QG3-CRIT-8]` | **🟢 PASS — Owner đã phê duyệt & khóa `🔴 HG-1` (`2026-12-14`, [`SRC-607`](../../../Sources.md): *"3B đi. và sang tần 4"*).** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-14` (`SRC-607` & `SRC-609`): Owner chốt **`3B đi. và sang tần 4`** và xác nhận **`ok`** đổi tựa chính bản ngắn sang **`Before the Huey: Vietnam's Flying Banana`** (đồng bộ từ `short/en/05 v1.1`), giữ **`PACKAGING-LOCKED`** và mở tiếp **Tầng 6 (`write-storyboard`)**.
- **`REVALIDATION_SCOPE`:** Đồng bộ `short/03 v1.2` + `long/03 v1.2`, `D-217`, `VA-01 + VF-01/03/04`. Nếu tải thêm được `AO-01 LC-47746a` ở Tầng 6, chỉ cập nhật cục bộ ô tư liệu trong Beat Sheet mà không mở lại `HG-1`.
