# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản ngắn 9:16)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained — Funnel Short (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16` · **`REALIZATION_PROFILE`:** `Historical Aviation Adventure Documentary` — *Footage-led Historical Discovery × Illustrated Curiosity* (`VF-01, VF-02, VF-04` + `VA-17, VA-18`, kèm phương án thay thế `H-21` `VA-01 / AO-01`, `0` `T7`, `0` `T8` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md))
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia`)
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** REVISE <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.1` — Synced to [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.1` *(chuyển trọng tâm sang phát hiện thị giác độc lập `CH-54 Skycrane` hoặc `H-21 "Flying Banana"` theo Module 6 `long/03 v1.1`; `HG-1 OPEN`)*

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo (chuyển từ số liệu sang phát hiện thị giác theo `long/03 v1.1` Module 6):** Thay vì kể một phép thử số liệu `UH-1D/H` khô cứng, bản dọc `9:16` (phễu [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md)) đặt người xem ngay trước **một câu đố nhìn thấy bằng mắt trong 3 giây đầu**: sau khung cảnh những chiếc trực thăng thân đầy đặn quen thuộc (`VF-01/02`), màn hình đưa thẳng ra **`CH-54 Tarhe` ("Skycrane")** (`VA-17` Việt Nam, `VA-18`) — chiếc trực thăng đã bỏ trống hoàn toàn phần thân bụng giữa để biến thành một *"khung xương sống bay"* khổng lồ, giải thích gọn lịch sử vì sao người ta cần hình dáng kỳ dị ấy cho những khối hàng cồng kềnh mà không chiếc máy bay thân kín nào nhét vừa. *(Phương án dự bị B: `H-21 "Flying Banana"` nếu Owner muốn kéo clip `AO-01 LC-47746a` trước `HG-2`.)*
- **Điều kiện đầu vào:**
  - Đồng bộ [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.1`, [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) `v1.1`, [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`F-07`, `F-01`, `SF-04`) và [`../assets/MANIFEST.md`](../assets/MANIFEST.md).
  - Áp dụng đúng chuẩn tinh gọn `Profile A: Short 9:16` (`1–2` mệnh đề cốt lõi `F-07` / `F-01`, `4–5` tư liệu sạch quyền đã xác minh).
- **Ràng buộc định dạng & ngách:**
  - Khung dọc `1080×1920`, thời lượng mục tiêu **`50–65 s`** (không kéo runtime bằng lặp cảnh hay số liệu).
  - **Vùng an toàn `9:16` (`03_STYLE_GUIDE.md` §1.2):** Toàn bộ chủ thể chính, chữ `T4` và nhãn `source-tag` giữ trong khung thoáng `top >= 12%` (`>= 230 px`), `bottom >= 28%` (`<= 1382 px`), `right >= 15%` (`<= 918 px`).
  - **Phi thao tác & Phi bạo lực (`[BAN-01]`, `[BAN-06]`):** Chỉ dừng ở hình dáng bên ngoài, chức năng và bối cảnh lịch sử (`1966`, khoang tháo rời); **tuyệt đối không** giải thích kỹ thuật treo móc dây cẩu hay tối ưu tải trọng chiến thuật.
- **Phụ thuộc trọng yếu:** `CH-54` hiện có ảnh lưu trữ `T1` sắc nét tại Việt Nam (`VA-17` `2957×2111`) và ảnh màu `T6` bảo tàng (`VA-18` `3840×2560`, cần ghi công `Alan Wilson CC BY-SA 2.0`), cùng `VF-01/02/04` làm đối trọng chuyển động thật; riêng `H-21 Flying Banana` có sẵn ảnh `VA-01` và cần kéo thêm `AO-01 LC-47746a` nếu muốn mở đầu bằng phim thật của `H-21`.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột `01` — Phát hiện hình dáng & lịch sử thiết kế `9:16`)* | **Trực thăng cần cẩu bay `CH-54 Tarhe` ("Skycrane", `1966`)** (`F-07`, `SF-04`, `SRC-563` tr. `119, 274`) *(hoặc đối ứng `H-21 Shawnee` "Flying Banana" `F-01`)*. | Một khung hình đủ gây tò mò tự nhiên: vì sao bỏ luôn cả khoang thân máy bay để chỉ giữ lại xương sống, buồng lái và bốn chân cao? |
| **`[AXIS-HUM]`** *(Neo bối cảnh con người không gượng gạo)* | **Con người đứng cạnh gầm khung rỗng trên sân bay Việt Nam (`VA-17`) và nhu cầu chở các khối trang bị/buồng phẫu thuật nguyên khối** (`SRC-563` tr. `274`). | Neo tỷ lệ khổng lồ vào kích thước con người đứng bên dưới trên đường băng thật mà không cần bịa kịch tính. |

**`[HUM-SCHEMA]`:** `N/A` tiểu sử cá nhân riêng (giữ câu chuyện thiết kế–quy mô đại chúng; tuyệt đối không suy diễn tâm lý nhân sự mặt đất trong ảnh `VA-17`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo:** Đồng bộ hoàn toàn [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) `v1.1` (*Historical Aviation Adventure Documentary*, `Battlefield Bronze / editorial print`, nhẹ nhàng tò mò, không giọng thuyết trình thông số).
- **Trình tự khán giả:** Nhìn thoáng bóng trực thăng quen thuộc trong chiến tranh (`VF-01` hoặc `VF-02`) $\rightarrow$ bất ngờ khựng lại trước bức ảnh thật chiếc **`CH-54` khuyết sạch bụng giữa** (`VA-17`) $\rightarrow$ nhìn rõ tỷ lệ con người đứng dưới gầm máy bay $\rightarrow$ hiểu lý do lịch sử (đôi khi thứ cần chở là cả một buồng phẫu thuật dã chiến hay khẩu pháo nguyên khối không nhét vừa bất kỳ khoang kín nào, đến mức tự trọng `20.700 lb` lại cẩu nổi đúng `20.760 lb`, `F-07`) $\rightarrow$ mở cầu nối tự nhiên sang bản dài `EP-03`.
- **Narrative Engine:** `Footage-led Historical Discovery × Visual Scale Surprise`.
- **Hướng đề xuất & đánh đổi:** Bỏ hướng cũ (`UH-1D` `184 lb` nặng số liệu & dễ bị lặp cảm giác bài toán động cơ) theo góp ý `long/03 v1.1` Module 6. Chọn **`CH-54 Skycrane` (chạy ngay bằng `VA-17/18 + VF-01/04`)** làm hướng đề xuất chính, đồng thời giữ **`H-21 Flying Banana` (`VA-01 + AO-01`)** làm phương án B cho Owner chọn tại `HG-1`.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-EVIDENCE-COMPATIBLE` — trình khóa `HG-1`):**
  - **Tiêu đề chính đề xuất (`<= 55` ký tự):** **`The Vietnam Helicopter That Threw Away Its Body`** (`48` ký tự).
  - **Biến thể A/B / Phương án B (`H-21`):** **`Why This Helicopter Had No Middle`** (`34` ký tự) · *(Nếu chọn phương án `H-21`: `Why Early Vietnam Choppers Looked Like Bananas`, `47` ký tự).*
  - **Khung mở (`0–3 s`, vùng an toàn `y: 260–1320 px`):** Đặt ảnh thật `CH-54` tại Việt Nam (`VA-17`) ở trung tâm với người lính đứng bên dưới làm thước đo tỷ lệ; nhãn biên tập nhỏ gọn không giật gân, tránh mọi chữ debug hay khung vàng toàn màn hình.
- **Nhịp & Cầu nối (`~50–62 s`):**
  - `0–12 s`: Hook thị giác `VA-17` + tương phản với khoang kín `UH-1` (`VF-02`).
  - `12–32 s`: Giải thích trực quan ý tưởng *cần cẩu bay có phần bụng rỗng* (`VA-18` đối chiếu `VA-17`) và con số một dòng duy nhất dễ nhớ: nặng `~20.700 lb`, cẩu đúng cỡ trọng lượng của chính nó (`F-07`).
  - `32–46 s`: Các loại tải bất ngờ thay cho cabin cố định (`buồng phẫu thuật dã chiến`, `máy ủi`, `máy bay hỏng`, `pháo hạng nặng`, đối chiếu `VF-04` cảnh cẩu nặng thật).
  - `46–58 s`: Khép nhận thức (*"Một cuộc chiến không chỉ có một hình dáng trực thăng"*) và mở cầu nối `D-088` về bản dài **`The Helicopters of the Vietnam War Explained`**.

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~55 s`) | Người xem học gì và vì sao quan trọng | Giá trị & lý do đi tiếp | Bằng chứng & giới hạn |
| :--- | :--- | :--- | :--- |
| **1 · Visual Oddity (`0–12 s`)** | Thấy chiếc trực thăng khuyết mất toàn bộ phần thân giữa trên sân bay Việt Nam `~1966`. | Tò mò thị giác tức thì trên feed dọc (*"Phần bụng máy bay đâu rồi?"*). | `F-07`, `VA-17`, `VF-02`. Thiết yếu. |
| **2 · Why Strip the Cabin? (`12–32 s`)** | Cabin kín giới hạn kích thước hàng; tháo bỏ bụng máy bay biến toàn thân thành khung cẩu nặng bằng chính tự trọng của nó (`~20.700 lb`). | Cảm giác *"puzzle clicking"* khi nhìn cấu trúc xương sống rỗng `VA-18`. | `F-07`, `SF-04`, `VA-18`. Thiết yếu (giữ nhãn bảo tàng `T6`). |
| **3 · Real Wartime Jobs (`32–46 s`)** | Chở cả khoang phẫu thuật, máy ủi, thu hồi máy bay hỏng và pháo lớn mà không phụ thuộc khoang chứa cố định. | Thấy quy mô khác biệt so với hình ảnh Huey chở quân thông thường (`VF-04`). | `F-07`, `VF-04` *(hoặc clip `CH-54` bổ sung nếu tìm được)*. Thiết yếu. |
| **4 · Long-Form Bridge (`46–58 s`)** | `CH-54` chỉ là một trong nhiều hình dáng dị biệt cùng bay trên bầu trời Việt Nam (`D-088`). | Chuyển mượt sang bản dài khám phá đủ các lực lượng & hai phía Việt Nam. | `I-01`, `VF-01`. Thiết yếu. |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Bản sắc & Safe Zone (`9:16`):** Nền *Battlefield Bronze* / giấy lưu trữ sạch (`Historical Aviation Adventure`), `source-tag` đặt ở `y = 238 px` trong vùng an toàn; phân tách rạch ròi `T1-ARCHIVE` (`VA-17`, `VF-01/02/04`) với `T6-CONTEMPORARY` (`VA-18` + ghi công `Alan Wilson CC BY-SA 2.0`). Kiểm thử thêm khả năng tìm clip động đúng `CH-54` (hoặc `H-21` từ `AO-01`) trước `HG-2` để tránh lệ thuộc quá nhiều vào ảnh tĩnh.

| Bước chuyển | Hình cần thấy & nguồn | Quyền & nhãn công khai | Dự phòng |
| :--- | :--- | :--- | :--- |
| **Khoang rỗng `CH-54`** | `VA-17` (`NARA Vietnam Photo Service`, `2957×2111`) + `VF-02` (`1080p` `UH-1` khoang kín đối chiếu). | `🟢 CLEARED` (`PD-USGov` / `127-R-4819 CC BY 3.0`). | Nếu chọn phương án `H-21`: thay bằng `VA-01` + `AO-01`. |
| **Cận cảnh khung xương** | `VA-18` (`CH-54A #18438`, `3840×2560`). | `🟢 CLEARED WITH CONDITIONS` (ghi công `Alan Wilson CC BY-SA 2.0`, nhãn bảo tàng `T6`). | Cắt góc chi tiết khác trên `VA-17`. |
| **Cảnh cẩu thực địa** | `VF-04` (`ARC 31818` `CH-47` cẩu nặng thật, gắn chú thích đúng mẫu *CH-47 heavy lift*) hoặc clip `CH-54` nếu tìm được trước `HG-2`. | `🟢 CLEARED PD-USGov` (cấm dán nhầm nhãn `VF-04` thành `CH-54`!). | Đồ họa tỷ lệ kích thước `T4` sạch. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Giọng & Nhạc (`Curious retro / adventure`):** Giữ cấu hình giọng `Eleven v4` thống nhất với bản dài (nhịp nhanh hơn hợp `9:16` nhưng không `retime` cưỡng bức), âm gốc `VF` tắt sạch, nhạc nhịp khám phá hàng không nhẹ nhàng, chừa `~0.8 s` dừng tự nhiên đúng lúc ảnh `VA-17` lộ phần thân rỗng.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Audience Contract (`NO PRIOR MODEL`):** Gọi rõ *"flying crane helicopter"* trước mã hiệu `CH-54 Tarhe`; chỉ dùng `1` mốc niên đại (`1966`) và `1` cặp số tỷ trọng dễ hình dung; dẫn mượt về [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md).

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Short Blueprint (`v1.1`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Chỉ dùng `F-07` & `I-01` đã khóa ở `QG-2`; phi thao tác tuyệt đối, không viết lời thoại hay shot list. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Đồng bộ triết lý `Historical Aviation Adventure` với `long/03 v1.1`; mở giây `0–3 s` bằng hình dáng `CH-54` gây tò mò tức thì. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Giữ `[AXIS-MIL]` + neo tỷ lệ con người mặt đất `[AXIS-HUM]`. |
| `[QG3-CRIT-4]` | **🟢 PASS** — Tách âm thiết kế vs tư liệu, nhịp lặng quan sát tự nhiên. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Tuân thủ safe zone `9:16`, *Function-First*. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Đối chiếu xong đánh đổi giữa phương án `UH-1D 184 lb` cũ và phát hiện thị giác `CH-54` / `H-21`. |
| `[QG3-CRIT-7]` | **CONDITIONAL (đồng bộ `long/03 v1.1`)** — Kiểm khả năng bổ sung `1` clip động đúng mẫu `CH-54` hoặc kéo `AO-01` (`H-21`) trước khi khóa Layer 4 để không dựa hoàn toàn vào ảnh tĩnh. |
| `[QG3-CRIT-8]` | **⚪ Pending — HG-1 OPEN; chờ Owner duyệt đồng bộ với `long/03 v1.1`** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `[Chờ Owner — trình v1.1 ngày 2026-12-14]`
- **Lựa chọn cho Owner:** Chốt **`CH-54 Skycrane`** (`VA-17/18`, chạy ngay) hay **`H-21 "Flying Banana"`** (`VA-01` + kéo `AO-01`), hay quay lại `UH-1D/H`?
- **Packaging và `REVALIDATION_SCOPE`:** `[Chờ Owner khóa]`
