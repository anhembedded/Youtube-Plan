# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản ngắn 9:16)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16` · **`REALIZATION_PROFILE`:** `Illustrated Military Field Guide` — *Machines with Character* (`T1/T4/T6` theo [`assets/MANIFEST.md`](../assets/MANIFEST.md); nền `Dark Cinematic D-217` linh hoạt gọn nhẹ cho màn hình dọc; không dùng `Tier C` trả phí và không chặn bởi `T8`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.0` — Đồng bộ `long/03 v1.0`, chờ Owner ký duyệt `HG-1` (`PACKAGING-EVIDENCE-COMPATIBLE`, giữ `QG3-CRIT-8` ở trạng thái Pending).

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Thay vì tóm tắt `9–10` loại xe vào `1` phút, bản **`Short 9:16`** (phễu [`D-088`](../../../../../Decisions/D-088_amn13-start-shorts-long-form-main.md)) kể **một câu chuyện hoàn chỉnh có visual hook tức thì từ kho `EP-06`**: đưa chiếc xe bánh xích nhỏ mang **6 khẩu pháo không giật `106mm` — `M50 Ontos`** lăn xích ra giữa màn hình (`VF-11` — ghi rõ phim trình diễn Mỹ `1962`), để sự kỳ dị của hình dáng tự tạo tiếng cười ngạc nhiên trong vài giây đầu (*"Well, that's certainly one way to stand out..."*), rồi dẫn qua nghịch lý chuyển vai từ *"tiểu đoàn săn tăng nơi ít có tăng đối phương"* sang vai trò thực địa tại **Huế năm `1968`** (chuyển tông tôn trọng, không đùa trên chiến đấu/tổn thất) và mở cầu nối tự nhiên sang bức tranh đa lực lượng ở bản dài `16:9`.
- **Điều kiện đầu vào:**
  - [`01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) `v1.1`, [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) `v1.1` (`🟢 PASS QG-2`: `F-09`, `F-02`, `I-04`, `H-03`, `U-02`, `SRC-620`, `SRC-621`) và [`assets/MANIFEST.md`](../assets/MANIFEST.md).
  - Tuân thủ định mức `Profile A: Short 9:16` trong [`02_EVIDENCE_RULES.md`](../../../rules/02_EVIDENCE_RULES.md) §1.3 (`6–12` mệnh đề tinh gọn, `4–8` tư liệu sạch, ưu tiên `1` câu chuyện độc lập sắc nét; đối chiếu chuẩn thực hành từ [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md)).
  - **Chỉ thị Owner (`2026-12-15`, [`DECISIONS.md`](../DECISIONS.md) `VD-06`):** Tuyệt đối **không bao giờ mua tư liệu trả phí (`Tier C`)**, phê duyệt triển khai **`M50 Ontos`** cho `Short 9:16` (theo đề xuất `02 v1.1` §5).
- **Ràng buộc định dạng & ngách (`Profile A: Short 9:16`):**
  - `9:16` (`1080×1920`), thời lượng mục tiêu **`60–75 s`** (cửa sổ thử `60–90 s` trong `01 v1.1` và `60–130 s` của `[PLAT-SHORTS]`).
  - **Vùng an toàn dọc `9:16` ([`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.2):** Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/nhãn ngoài phụ đề trong khung **`top >= 12%` (`>= 230 px`), `bottom >= 28%` (`y <= 1382 px`), `right >= 15%` (`x <= 918 px`)**; phụ đề `size: 80`, `bottom: 0.705`, `max_chars: 33` kèm track `*_CC_youtube.srt`; nhãn nguồn `FX-19` `source-tag` đặt ở `y: 0.123` (`236 px`), `x: 0.067` (`72 px`).
  - **Kỷ luật chứng cứ & phi thao tác (`[BAN-06]`, Revalidation `v1.1`):**
    1. **Không dùng bản dịch `"The Thing"`** cho tên `Ontos` (đã xác nhận bằng grep trực tiếp rằng `SRC-620/621` không chứa bản dịch này — giữ đúng `U-02`).
    2. **Phân biệt bối cảnh clip/ảnh:** Bắt buộc ghi rõ `VF-11` là phim trình diễn Mỹ **`1962`**, tách biệt với ảnh thực địa Việt Nam `1967` (`VA-10`) và Huế `2/1968` (`VA-11`).
    3. **Phi thao tác & Tôn trọng:** Không mô tả kỹ thuật nạp bắn/thao tác 6 nòng hay biến việc bắn xuyên tường gạch thành hiệu năng sát thương; giữ **`[NO-HUMOR ZONE]`** hoàn toàn khi chạm Huế `1968` và tổn thất kíp `Ontos` (`SRC-620` tr. `190`).
- **Phụ thuộc trọng yếu:** Hoàn toàn **không chặn (`0` phụ thuộc ngoài)**: dùng ngay **`VF-11`** (`720×480` master `CC0`), **`VA-10`** (`1659×1082` `PD`), **`VA-11`** (`4208×2912` `CC BY 2.0` — cắt viền trắng, ghi công `USMC Archives`), **`VA-12`** (`4368×2912` `CC BY-SA 4.0` — ghi công `Schierbecker`) và đồ họa/bản đồ `T4` tự dựng.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột 01 — Thiết kế & Chuyển vai `9:16`)* | **Xe thiết giáp nhẹ `M50 / M50A1 Ontos` (`6` nòng `106mm` + `4` súng định điểm `.50` cal)** từ tiểu đoàn chống tăng TQLC tới đại đội thu gọn (`12/1967`) và vai trò yểm trợ bộ binh tại Huế (`2/1968`) [`F-09, I-04`]. | Hình dáng khác thường giúp khán giả nhìn thấy ngay sự lệch pha giữa mục đích thiết kế ban đầu (*chống tăng*) và nhiệm vụ thực tế tại Việt Nam (*mở đường cho bộ binh*). |
| **`[AXIS-HUM]`** *(Điểm neo thực tế có nguồn)* | **Thủy quân Lục chiến Hoa Kỳ tại Huế (`2/1968`) & đánh giá của Đại tá Stanley S. Hughes** (`SRC-620` tr. `187, 190, 202`). | Neo câu chuyện từ hình thù kỳ lạ về lại giá trị thực tế đối với lính bộ binh ngoài đường phố Huế và cái giá của kíp xe; giữ nguyên ranh giới không bịa suy nghĩ hay lời nói (`[RED-03]`). |

- **`[HUM-SCHEMA]`:** `N/A` cho tiểu sử một cá nhân (điểm tựa là chiếc xe `M50 Ontos` và bối cảnh sử dụng tập thể của lực lượng `USMC` tại `Huế 1968`, đồng bộ ngoại lệ Trụ cột 01 ở `long/03 v1.0`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo (dẫn Layer 0):** Đồng bộ `long/03 v1.0`, [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md) §3.1–3.2 (`[ED-PRIN-04]`), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) (`Profile A: Short 9:16`), và [`Best-Practice-Visuals/README.md`](../../../Channel/Best-Practice-Visuals/README.md) (chống đóng hộp, giữ chủ thể lớn rõ trên điện thoại). Người kể *Natural Amused Storyteller* giữ sự duyên dáng tinh tế ở ngoại hình ban đầu rồi chuyển tông điềm tĩnh khi đi vào bối cảnh đường phố Huế `1968`.
- **Trình tự khám phá:** Nhìn thấy hình dáng khó tin của `Ontos` đang chạy (`VF-11` `1962`) $\rightarrow$ nhận ra câu hỏi *"tại sao lại chế ra thứ trông như hộp thép gắn `6` ống khổng lồ này?"* $\rightarrow$ biết nó vốn sinh ra để săn xe tăng, đến nơi lại ít gặp tăng nên bị cắt xuống quy mô đại đội (`~20` xe, `12/1967`) $\rightarrow$ bất ngờ khi chứng kiến vai trò thật tại Huế `2/1968` (`VA-11`) $\rightarrow$ nhận ra bức tranh rộng hơn và bước sang bản dài `16:9`.
- **Narrative Engine & câu hỏi mở:** `Observation-led Discovery × Object Discovery` — *Why did the Marines send a tiny tracked box with six big guns into a war with barely any tank battles?*
- **Hai engine & payoff thưởng thức:**
  - *Knowledge Engine:* Phân biệt mục đích thiết kế ban đầu (*antitank*) với cách sử dụng thực tế trong chiến tranh Việt Nam (*yểm trợ bộ binh tại đô thị Huế `1968`*, không nhầm lẫn sang biệt danh `"The Thing"` chưa kiểm chứng `U-02`).
  - *Entertainment Engine:* Visual comedy tự nhiên từ dáng xe `6` nòng ở phần mở (*"Well, that's certainly one way to stand out in a parking lot."*), cú đảo ngược kỳ vọng giữa lý thuyết và thực tế, rồi đọng lại bằng sự tôn trọng thực địa.
- **Kết quả nhận thức (`Supported Payoff`):** Thấy rõ rằng trong Chiến tranh Việt Nam, giá trị của một cỗ máy hiếm khi nằm ở việc nó trông giống sách giáo khoa đến đâu, mà ở việc người lính thực sự xoay xở với nó ra sao ngoài thực địa (`F-09, I-04`), đồng thời mở cửa tò mò sang hàng loạt thiết giáp khác ở bản dài `EP-06`.
- **Hướng đề xuất & đánh đổi:** Chọn **`M50 Ontos`** thay vì **`M113 ACAV`** (được giữ làm dự phòng): `M113 ACAV` có câu chuyện ứng biến VNCH rất hay nhưng gắn chặt với mất mát nặng nề tại Ấp Bắc (`F-03` `[STRICT NO-HUMOR ZONE]`), khó giữ cân bằng nhẹ nhàng/tò mò trong `65` giây phễu giải trí; ngược lại `Ontos` có `VF-11` chuyển động rõ + `VA-10/11/12` sắc nét, phù hợp hơn cho vai trò phễu của Trụ cột 01 (tương tự lựa chọn `K-50M` đơn chiếc sắc nét của [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md)).
- **Dấu ấn & biến thể:** *Battlefield Bronze* / *Dark Cinematic* mở rộng khung dọc hợp lý cho clip `4:3` (`720×480` `VF-11`) thay vì ép khung hộp nhỏ, nhãn nguồn rõ trên safe zone trên (`y: 0.123`), không chữ lặp lời thoại.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-EVIDENCE-COMPATIBLE` $\rightarrow$ chờ `HG-1` để khóa `PACKAGING-LOCKED`):**
  - *Tiêu đề chính đề xuất (`<= 55` ký tự):* **`Why This Vietnam-Era Machine Carried 6 Big Guns`** (`48` ký tự).
  - *Phương án A/B giữ lại:* **`This Tiny Armored Box Had 6 Massive Guns`** (`41` ký tự). *(Tuyệt đối không dùng `"The Thing"` trong tiêu đề hay chữ trên hình.)*
  - *Khung mở `0–3 s` trên feed dọc (tự hiểu khi tắt tiếng):* Đoạn đầu `VF-11` (`M50 Ontos` lăn xích ngang đồng trống, `720×480` hiển thị lớn thoáng ở tâm khung `y: 400–1250 px`, gắn nhãn nguồn `U.S. DoD 1962 Demonstration` ở `y: 0.123`), chữ mở tối giản trên vùng thoáng: **`6 GUNS. TINY TANK.`** (`0` logo intro, `0` câu đùa che hình).
- **Nhịp & cầu nối độc lập (`~60–75 s`):**
  - `0–12 s`: Hook thị giác (`VF-11` + `VA-10`) và câu hỏi ngạc nhiên về dáng xe `6` nòng.
  - `12–34 s`: Giải mã nguồn gốc *chống tăng* và nghịch lý thực địa (ít mục tiêu tăng $\rightarrow$ thu gọn tiểu đoàn thành đại đội `~20` xe cuối `1967`).
  - `34–54 s`: Nhịp chuyển trung tính $\rightarrow$ vai trò thực tế trên đường phố **Huế `2/1968`** (`VA-11`), giúp bộ binh mở lỗ qua tường gạch (`SRC-620`).
  - `54–68 s`: Payoff tổng quát (`I-04`) và cầu nối phễu (`D-088`) về bản dài **`The Tanks and Armored Vehicles of the Vietnam War`**. Giải thích chức năng (*"a light tracked anti-tank vehicle with six recoilless rifles"*) ngay từ đoạn đầu (`Function-First Terminology`).
- **Kết & hành động sau câu chuyện:** Gói lại ngắn gọn rằng `Ontos` chỉ là một trong nhiều thiết kế *"không giống sách giáo khoa"* ở Việt Nam (gợi nhẹ xe lội nước, xe nhôm và tăng hạng trung ở hai phía), nối nút **Related Video** (YouTube Shorts) / bình luận ghim (Reels) sang bản dài `EP-06`, không kéo dài lời kêu gọi rỗng.

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~60–75 s`) | Người xem học gì và vì sao quan trọng | Giá trị giải trí & lý do đi tiếp | Bằng chứng và giới hạn |
| :--- | :--- | :--- | :--- |
| **1 · Hook Ngoại hình (`0–12 s`)** | Nhận diện ngay chiếc xe nhỏ mang cụm **`6` khẩu pháo không giật `106mm`** (`M50 Ontos`) cùng câu hỏi tại sao nó xuất hiện ở đây. | *Visual wit* tự nhiên từ hình dáng khó tin trên *footage* `VF-11` & ảnh màu `VA-10`; người xem tự mỉm cười trước khi narrator bình ngắn. | `F-09`, `VF-11` (ghi nhãn `1962`), `VA-10` (`PD` VN `1967`). Thiết yếu. |
| **2 · Nghịch lý Chống tăng (`12–34 s`)** | Nó vốn được chế cho **các tiểu đoàn chống tăng (`Antitank Battalions`)**, nhưng đến `12/1967` do ít mục tiêu tăng đối phương nên bị cắt gọn thành đại đội (`~20` xe). | *Light irony* giữa mục tiêu trên bản vẽ và thực địa (`"Built for tank battles... in a war where American forces rarely met tanks"` $\rightarrow$ mở tò mò: vậy giữ nó lại làm gì?). | `F-09`, `F-02`, `I-04`, `VA-12` (bảo tàng `T6`, thấy rõ `6` nòng + `.50` cal). Thiết yếu. |
| **3 · Bước ngoặt Huế `1968` (`34–54 s`)** | Nhịp chuyển trung tính vào chiến trường đô thị **Huế `2/1968`**: `Ontos` trở thành xe chi viện tầm gần cho bộ binh TQLC mở đường qua tường gạch (`SRC-620`). | Lật ngược kỳ vọng bằng ảnh thật tại Huế (`VA-11`): cỗ máy tưởng thừa thãi hóa ra cực kỳ hữu dụng khi đổi vai, giữ nghiêm túc hoàn toàn (`[NO-HUMOR ZONE]`). | `F-09`, `SRC-620` tr. `187, 190, 202`, `VA-11` (`CC BY 2.0`), `T4` map mini `Huế`. Thiết yếu. |
| **4 · Payoff & Phễu sang Bản dài (`54–68 s`)** | Rút ra bài học gọn (`I-04`): thiết kế ngoài sách vở chỉ có nghĩa khi đối diện bùn đất và thực địa; dẫn sang toàn bộ dàn xe đa lực lượng ở `EP-06` (`16:9`). | Trả lời trọn câu hỏi Short mà không biến thành teaser rỗng; kích hoạt nhu cầu xem tiếp bản dài (`D-088`). | `I-04`, `H-03`. Thiết yếu — cầu nối phễu. |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác:** Giữ `1` *focal point* mỗi nhịp trong vùng an toàn `9:16` (`y: 260–1320 px`, `x <= 910 px`). Với clip `4:3` (`VF-11` `720×480`), phóng cân đối phủ rộng ngang khung `1080 px` trên nền tối chuyển sắc mượt (*không nhốt vào khung hộp nhỏ*), luôn giữ nhãn provenance `FX-19` `source-tag` ở `y: 0.123` (`236 px`). Không *skeletal animation*, không *zoom* bắt buộc mọi ảnh tĩnh nếu đã đổi góc/chủ thể sạch.

| Khám phá, giải thích hoặc chuyển biến | Hình và claim để đối chiếu | Sẵn sàng / quyền / nhãn công khai | Tầng phụ trách & phương án dự phòng |
| :--- | :--- | :--- | :--- |
| **1. `Ontos` chuyển động & cận màu tại VN** | `VF-11` (`1962` demo, `720×480`) $\rightarrow$ cắt nối sang `VA-10` (`1967`, `1659×1082`) và `VA-12` (`4368×2912`) [`F-09`]. | **Đã có (`MANIFEST`):** `VF-11` (`CC0`), `VA-10` (`PD`), `VA-12` (`CC BY-SA 4.0`, ghi công `Schierbecker`). Nhãn bắt buộc trên `VF-11`: `U.S. DoD 1962 Demo`. | `Layer 6`: crop dọc sạch quanh cụm `6` nòng trên `VA-10/12` mà vẫn giữ đủ thân xe nhận diện (`0` vỡ pixel). |
| **2. Vị trí Huế `1968` & ảnh thực địa đường phố** | Nhịp chuyển với bản đồ dọc tối giản `T4` (`CH-12`, định vị `Huế` với ngữ cảnh miền Trung VN, Hoàng Sa/Trường Sa nếu khung bao phủ `D-147`) + `VA-11` (`Huế 2/1968`) [`F-09`]. | **Đã có (`MANIFEST`):** `VA-11` (`4208×2912`, `CC BY 2.0`, crop viền trắng, ghi công `USMC Archives`); bản đồ `T4` tự dựng `vidkit`. | `Layer 6`: chuyển tông màu lạnh/trung tính ở Huế; không zoom quá mức làm nhòe hạt ảnh lịch sử `VA-11`. |
| **3. Nháy nối sang bản dài `EP-06`** | Lướt nhanh có nhịp (`Visual Montage`) ảnh sạch `VA-02/03` (`M113`), `VA-23` (`M48` bùn) và `VA-15` (`T-54` bảo tàng) trong `1.5–3 s` cuối [`I-04`]. | **Đã có (`MANIFEST`):** `VA-02/03/23` (`PD`, `03/23` crop viền), `VA-15` (`CC BY-SA 4.0`). | `Layer 6`: không thêm chữ/nhãn mới rối mắt cuối khung dọc; giữ vùng sạch cho `Related Video`. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe (`CH-11`, [`D-100`](../../../../../Decisions/D-100_amn13-sound-self-made.md), [`D-138`](../../../../../Decisions/D-138_all-channels-music-range-12-to-26.md), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §3–§4):**
  - *Giọng EN:* Nhịp nhanh vừa trên feed dọc (`~160–175 WPM` tham chiếu ở `Profile A`, không ép tốc độ đọc), giữ chất tò mò thân thiện tự nhiên ở 20 giây đầu (*observational amusement*) rồi chuyển sang giọng điềm tĩnh, chắc gọn từ lúc vào **Huế `1968`**.
  - *Nhạc & Âm thanh thiết kế:* `1` motif nhạc nhẹ có nhịp gõ tinh tế (`-12` đến `-26 dB` dưới giọng, master `-14.0 LUFS ±1.0`), hạ mỏng nhạc nền khi chuyển sang đường phố Huế; âm thanh thiết kế rất tiết chế (tiếng máy nhẹ xa, tiếng giấy hồ sơ), **không** giả lập âm thanh chiến đấu hay hiệu ứng meme.
- **Silence Map:** Không ép quota; giữ `1` nhịp chuyển trung tính rõ rệt (`~0.6–0.9 s` trước khi vào ảnh **Huế `2/1968` `VA-11`**) để cắt ranh giới an toàn giữa phần mở tò mò và `[NO-HUMOR ZONE]`.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & `Level Freezing`:** Nêu đúng vai trò thiết kế chống tăng ban đầu vs nhiệm vụ chi viện đô thị tại Huế (`SRC-620/621`), tuyệt đối giữ `U-02` (**không** khẳng định biệt danh `"The Thing"`), giữ `[BAN-06]` (chỉ kể vai trò lịch sử tổng quát, không biến phá tường thành bảng hiệu năng vũ khí).
- **Audience Contract (`Track EN`, `NO PRIOR MODEL`):** Giải thích rõ bằng chức năng trước mã hiệu (*"a lightweight tracked vehicle carrying six recoilless rifles — the M50 Ontos"*); định vị ngắn `Huế (central Vietnam)` theo `Toponym Budget <= 3` và đảm bảo người xem hiểu trọn vẹn dù chưa từng xem tập nào của kênh.

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint `v1.0` |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Bản ngắn `9:16` đồng bộ `100%` với `01 v1.1` & `02 v1.1` (`F-09, F-02, I-04, H-03, U-02`), bỏ `"The Thing"`, giữ `100%` phi thao tác `[BAN-06]` và không sử dụng `Tier C`. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Kế thừa `rules/00..03` và `EP-01 short/03`, nối thẳng hook `6` nòng `VF-11` vào lời hứa `Title` trong `0–3 s`. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Điểm tựa `[AXIS-MIL]` (`M50 Ontos`) gắn tự nhiên với `[AXIS-HUM]` (`USMC` tại Huế `1968`); `HUM-SCHEMA = N/A` hợp lý và giữ `[NO-HUMOR ZONE]`. |
| `[QG3-CRIT-4]` | **🟢 PASS** — Âm thanh (`CH-11`, `D-138`) tách biệt *designed sound* với `VF-11` câm và đặt `1` nhịp chuyển trung tính trước Huế `1968`. |
| `[QG3-CRIT-5]` | **🟢 PASS** — `Track EN`, `NO PRIOR MODEL`, `Function-First`, `1` địa danh (`Huế`) trong safe zone `9:16`. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Đã cân nhắc đánh đổi giữa `M50 Ontos` (chọn) và `M113 ACAV` (dự phòng), đồng thời kế thừa cấu trúc `1` hiện vật sắc nét của [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md). |
| `[QG3-CRIT-7]` | **🟢 PASS** — Đủ Visual Payoff hoàn chỉnh với `VF-11`, `VA-10/11/12` + `T4` map mini (`0` phụ thuộc ngoài), dẫn phễu sạch sang `long`. |
| `[QG3-CRIT-8]` | ⚪ **Pending — chờ quyết định của Owner** (`HG-1` cho bản Blueprint `v1.0`). |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** [Chờ Owner duyệt bản `short/03_DIRECTOR_BLUEPRINT.md v1.0` đồng bộ với `long/03 v1.0`]
- **Hướng được duyệt, phiên bản và điều kiện:** [Chờ Owner — đề xuất: `short/03 v1.0` nhánh phễu `M50 Ontos` (`~60–75 s`), `0` dùng `"The Thing"`, ghi rõ `VF-11` là phim `1962`, giữ `[NO-HUMOR ZONE]` ở Huế `1968`]
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** Dự kiến khóa `PACKAGING-LOCKED`: **`Why This Vietnam-Era Machine Carried 6 Big Guns`** (`48` ký tự; giữ `This Tiny Armored Box Had 6 Massive Guns` làm A/B test) + hình mở `VF-11` (`6 GUNS. TINY TANK.`).
