# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản ngắn 9:16)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16` · **`REALIZATION_PROFILE`:** `Illustrated Military Field Guide` — *Machines with Character* (`T1/T4/T6` theo [`assets/MANIFEST.md`](../assets/MANIFEST.md); nền `Dark Cinematic` linh hoạt gọn nhẹ cho màn hình dọc [`SRC-633`](../../../Sources.md); không dùng `Tier C` trả phí và không chặn bởi `T8`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.1` — **`HG-1 LOCKED`** (`2026-12-15`, [`SRC-634`](../../../Sources.md) — *Short-native Visual Comedy & Complete Payoff*, đã kiểm `ffprobe DAR 4:3` của `VF-11`, đồng bộ `long/03 v1.1` & `VD-06`, `PACKAGING-LOCKED`).

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Một câu chuyện ngắn hoàn chỉnh về `M50 Ontos`, không phải bản tóm tắt Long. Cho người xem nhìn chiếc xe kỳ lạ đang chuyển động, nghe một phản ứng có duyên và sớm hiểu vai trò chống tăng ban đầu; sau đó khám phá sự khác biệt giữa mục đích thiết kế và vai trò lịch sử ở Việt Nam. Phần Huế `1968` kể bình tĩnh, tôn trọng con người; trả đáp án ngay trong Short trước khi mời xem Long.
- **Điều kiện đầu vào:**
  - [`01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) `v1.1`, [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) `v1.1` (`🟢 PASS QG-2`: `F-09`, `F-02`, `I-04`, `H-03`, `U-02`, `SRC-620`, `SRC-621`) và [`assets/MANIFEST.md`](../assets/MANIFEST.md).
  - Tuân thủ định mức `Profile A: Short 9:16` trong [`02_EVIDENCE_RULES.md`](../../../rules/02_EVIDENCE_RULES.md) §1.3 (`6–12` mệnh đề tinh gọn, `4–8` tư liệu sạch, ưu tiên `1` câu chuyện độc lập sắc nét; đối chiếu chuẩn thực hành từ [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md)).
  - **Chỉ thị Owner (`2026-12-15`, [`DECISIONS.md`](../DECISIONS.md) `VD-06` & `VD-07`):** Tuyệt đối **không bao giờ mua tư liệu trả phí (`Tier C`)**, phê duyệt triển khai **`M50 Ontos`** cho `Short 9:16` (theo đề xuất `02 v1.1` §5).
- **Ràng buộc định dạng & ngách (`Profile A: Short 9:16`):**
  - `9:16` (`1080×1920`), thời lượng mục tiêu **`60–75 s`** (`~60–65 s` tham chiếu trong `v1.1`, không quota lấp giây; trần `[PLAT-SHORTS]` `60–130 s`).
  - **Vùng an toàn dọc `9:16` ([`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.2):** Giữ chủ thể chính (`FOCUS_Y`) và toàn bộ chữ/nhãn ngoài phụ đề trong khung **`top >= 12%` (`>= 230 px`), `bottom >= 28%` (`y <= 1382 px`), `right >= 15%` (`x <= 918 px`)**; phụ đề `size: 80`, `bottom: 0.705`, `max_chars: 33` kèm track `*_CC_youtube.srt`; nhãn nguồn `FX-19` `source-tag` đặt ở `y: 0.123` (`236 px`), `x: 0.067` (`72 px`).
  - **Kỷ luật chứng cứ & phi thao tác (`[BAN-06]`, Revalidation `v1.1`):**
    1. **Không dùng bản dịch `"The Thing"`** cho tên `Ontos` (đã kiểm grep `SRC-620/621` xác nhận không tồn tại — giữ đúng `U-02`) và **không gọi `Ontos` là `"tiny tank"`** trong title, hook hay phụ đề.
    2. **Phân biệt bối cảnh clip/ảnh:** Bắt buộc ghi rõ `VF-11` là phim trình diễn Mỹ **`1962`**, tách biệt với ảnh thực địa Việt Nam `1967` (`VA-10`) và Huế `2/1968` (`VA-11`).
    3. **Phi thao tác & Tôn trọng:** Không mô tả kỹ thuật nạp bắn/thao tác 6 nòng hay biến việc bắn xuyên tường gạch thành hiệu năng sát thương; giữ **`[NO-HUMOR ZONE]`** hoàn toàn khi chạm Huế `1968` và tổn thất kíp `Ontos` (`SRC-620` tr. `190`).
- **Phụ thuộc trọng yếu:** **Không dự kiến mua tư liệu (`0` USD `Tier C`);** toàn bộ asset đã có và kiểm tra xong trong [`assets/MANIFEST.md`](../assets/MANIFEST.md): **`VF-11`** (`720×480` coded raster, `SAR 8:9`, **`DAR 4:3`**, `CC0`, `0` lỗi giải mã), **`VA-10`** (`1659×1082` `PD`), **`VA-11`** (`4208×2912` `CC BY 2.0` — cắt viền trắng, ghi công `USMC Archives`), **`VA-12`** (`4368×2912` `CC BY-SA 4.0` — ghi công `Schierbecker`) và đồ họa/bản đồ `T4` tự dựng.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** *(Trụ cột 01 — Thiết kế & Chuyển vai `9:16`)* | **Xe thiết giáp nhẹ `M50 / M50A1 Ontos` (`6` nòng `106mm` + `4` súng định điểm `.50` cal)** từ tiểu đoàn chống tăng TQLC tới đại đội thu gọn (`12/1967`) và vai trò yểm trợ bộ binh tại Huế (`2/1968`) [`F-09, I-04`]. | Hình dáng khác thường giúp khán giả nhìn thấy ngay sự lệch pha giữa mục đích thiết kế ban đầu (*chống tăng*) và nhiệm vụ thực tế tại Việt Nam (*mở đường cho bộ binh*). |
| **`[AXIS-HUM]`** *(Điểm neo thực tế có nguồn)* | **Thủy quân Lục chiến Hoa Kỳ tại Huế (`2/1968`) & đánh giá của Đại tá Stanley S. Hughes** (`SRC-620` tr. `187, 190, 202`). | Neo câu chuyện từ hình thù kỳ lạ về lại giá trị thực tế đối với lính bộ binh ngoài đường phố Huế và cái giá của kíp xe; giữ nguyên ranh giới không bịa suy nghĩ hay lời nói (`[RED-03]`). |

- **`[HUM-SCHEMA]`:** `N/A` cho tiểu sử một cá nhân (điểm tựa là chiếc xe `M50 Ontos` và bối cảnh sử dụng tập thể của lực lượng `USMC` tại `Huế 1968`, đồng bộ ngoại lệ Trụ cột 01 ở `long/03 v1.1`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo (dẫn Layer 0):** Đồng bộ `long/03 v1.1`, [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md) §3.1–3.2 (`[ED-PRIN-04]`), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) (`Profile A: Short 9:16`), và [`Best-Practice-Visuals/README.md`](../../../Channel/Best-Practice-Visuals/README.md) (chống đóng hộp, giữ chủ thể lớn rõ trên điện thoại). Người kể *Natural Amused Storyteller* giữ sự duyên dáng tinh tế ở ngoại hình ban đầu rồi chuyển tông điềm tĩnh khi đi vào bối cảnh đường phố Huế `1968`.
- **Trình tự khám phá:** `VF-11` (`1962` demo có nhãn) cho thấy hình dáng trước; *reaction* ngắn $\rightarrow$ nhận diện `M50 Ontos` và mục đích chống tăng $\rightarrow$ phát hiện nghịch lý trong bối cảnh sử dụng $\rightarrow$ chuyển trung tính sang ảnh Huế `VA-11` và vai trò chi viện ở mức lịch sử $\rightarrow$ payoff cụ thể về chiếc xe, rồi một cầu nối Long. Không kể dài biên chế đơn vị; số liệu cuối `1967` chỉ dùng nếu cần làm rõ chuyển vai. Không hứa giải thích lý do kỹ thuật vì sao chính xác sáu nòng khi dossier chưa chứng minh.
- **Narrative Engine & câu hỏi mở:** `Observation-led Discovery × Object Discovery` — *What was this oddly shaped armored vehicle doing in Vietnam?* Câu hỏi có thể trả lời trực tiếp từ `F-09`, không biến thành phân tích thiết kế chi tiết hoặc khẳng định toàn cuộc chiến hiếm trận đấu tăng.
- **Hai engine & payoff thưởng thức:**
  - *Knowledge Engine:* Phân biệt mục đích thiết kế ban đầu (*antitank*) với cách sử dụng thực tế trong chiến tranh Việt Nam (*yểm trợ bộ binh tại đô thị Huế `1968`*, không nhầm lẫn sang biệt danh `"The Thing"` chưa kiểm chứng `U-02` và không gọi là `"tiny tank"`).
  - *Entertainment Engine:* Hình dáng tự tạo setup; narrator phản ứng ngắn như đang cùng xem với khán giả. Ví dụ audition ngoài lời chính thức: *Well... that’s certainly one way to stand out in a parking lot.* hoặc *Now that’s an unusual silhouette.* Thử một *chuckle* nhỏ nếu tự nhiên, không quota, không làm chậm hook. Không lặp joke sau khi vào Huế; cú đảo kỳ vọng là payoff, không phải trò đùa về hỏa lực.
- **Kết quả nhận thức (`Supported Payoff`):** Người xem hiểu rõ chiếc `Ontos` vốn có nhiệm vụ chống tăng và được sử dụng trong một vai trò khác tại Việt Nam (`F-09`). Đây là một kết luận cụ thể về hiện vật, không cần bài học chung chung về mọi cỗ máy hay mọi cuộc chiến. Bản dài mở rộng ra các loại xe khác, không giữ lại câu trả lời để ép click.
- **Hướng đề xuất & đánh đổi:** Chọn **`M50 Ontos`** thay vì **`M113 ACAV`** (được giữ làm dự phòng): `M113 ACAV` có câu chuyện ứng biến VNCH rất hay nhưng gắn chặt với mất mát nặng nề tại Ấp Bắc (`F-03` `[STRICT NO-HUMOR ZONE]`), khó giữ cân bằng nhẹ nhàng/tò mò trong `65` giây phễu giải trí; ngược lại `Ontos` có `VF-11` chuyển động rõ + `VA-10/11/12` sắc nét, phù hợp hơn cho vai trò phễu của Trụ cột 01 (tương tự lựa chọn `K-50M` đơn chiếc sắc nét của [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md)).
- **Dấu ấn & biến thể:** Dark Cinematic là phong cách ánh sáng và typography, không phải hộp đen chứa một ảnh nhỏ. `VF-11` có coded raster `720×480` với **`SAR 8:9`, `DAR 4:3` (đã xác nhận qua `ffprobe` `2026-12-15`)**. Chủ thể lớn, nguồn gọn, tận dụng không gian dọc bằng cách bố trí hình và chữ có dụng ý, không dùng texture/viền vàng để lấp trống.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-EVIDENCE-COMPATIBLE` $\rightarrow$ chờ `HG-1` để khóa `PACKAGING-LOCKED`):**
  - *Tiêu đề chính đề xuất (`<= 55` ký tự):* **`The Strange Story of the M50 Ontos in Vietnam`** (`45` ký tự). Lời hứa về câu chuyện lịch sử được trả đủ, không hỏi lý do kỹ thuật của con số sáu.
  - *Phương án A/B giữ lại:* **`Vietnam War Armor: Meet the M50 Ontos`** (`37` ký tự). **Không gọi `Ontos` là `"tiny tank"` trong title, hook hay subtitle; không dùng `"The Thing"` khi chưa đủ nguồn.** Đây là ứng viên packaging chờ khóa tại `HG-1`.
  - *Khung mở `0–3 s`:* `VF-11` chuyển động ngay, nhãn `U.S. DoD 1962 Demonstration` rõ (`y: 0.123`), không logo intro. Chữ tối giản **`MEET THE ONTOS`** hoặc thử chỉ dùng tên nhỏ và để hình tự kể. Narrator vào sớm sau nửa nhịp nhìn; không cần giữ ảnh tĩnh đến khi đọc hết tiêu đề.
- **Nhịp & cầu nối độc lập (`~60–65 s` tham chiếu trong mục tiêu `60–75 s`; không quota lấp giây):**
  - `0–7 s`: Hình chuyển động và phản ứng có duyên; tên `Ontos` xuất hiện sớm. Nếu joke không tự nhiên, để hình dẫn và dùng một câu hỏi tò mò thay thế.
  - `7–25 s`: Cho biết nhiệm vụ ban đầu và nghịch lý thực địa. Chỉ một chi tiết tổ chức nếu cần; nối bằng nghĩa, không liệt kê thông số.
  - `25–48 s`: Chuyển tông trung tính, mở ảnh thực địa Huế `1968` và kể vai trò lịch sử tổng quát theo `F-09`. Bản đồ mini chỉ dùng nếu giúp định vị nhanh. Không mô tả cách khai hỏa hoặc hiệu năng phá hủy.
  - `48–65 s`: Trả payoff cụ thể trước; sau đó gợi một câu về những thiết kế khác trong Long. Chừa khoảng cuối rất ngắn cho `Related Video` nếu cần, không thẻ CTA dài, không kéo thêm giây để đủ target.
- **Kết & CTA:** Kết luận về `Ontos` một cách gọn và tự nhiên, sau đó mời khám phá thêm các phương tiện khác trong video dài (`The Tanks and Armored Vehicles of the Vietnam War`). Giữ một hình cuối mạnh hoặc tối đa một montage ngắn nếu tạo giá trị; không thêm nhiều ảnh chỉ để bán Long. `Related Video` chỉ trỏ đến nội dung đã công khai/đủ điều kiện. Không dùng tiếng cười ở phần kết gắn trực tiếp với Huế.

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng (`~60–65 s` tham chiếu) | Người xem học gì và vì sao quan trọng | Giá trị giải trí & lý do đi tiếp | Bằng chứng và giới hạn |
| :--- | :--- | :--- | :--- |
| **1 · Hook (`0–7 s`)** | Nhận diện `Ontos` qua hình dáng khác thường và tên xe. | Visual trước, *reaction* sau; không bắt buộc joke. | `F-09`, `VF-11` (`1962` demo, `DAR 4:3`), `VA-10` (VN `1967`). |
| **2 · Nghịch lý (`7–25 s`)** | Vai trò chống tăng ban đầu và bối cảnh ít mục tiêu đối với đơn vị được nói tới; biên chế cuối `1967` chỉ là hỗ trợ nếu cần. | Một phát hiện làm thay đổi cách nhìn hình ban đầu; nối sang câu hỏi chiếc xe có vai trò gì tại Việt Nam. | `F-09`, `I-04`, `VA-10/12`; không khái quát toàn cuộc chiến. |
| **3 · Huế (`25–48 s`)** | Vai trò chi viện trong bối cảnh đô thị, được trình bày ở mức lịch sử khái quát. | Tông trung tính, hình archival và một câu chuyện rõ, không hô hào hay so sánh sức phá hủy. | `F-09`, `SRC-620` tr. `187, 190, 202`, `VA-11`; `T4` định vị tùy nhu cầu. |
| **4 · Payoff (`48–65 s`)** | Trả đáp án về sự chuyển vai của `Ontos` rồi mở ra những loại xe khác. | Đủ thỏa mãn kể cả không bấm Long; CTA nhẹ, không kéo dài. | `F-09`, `I-04`, `H-03` (giả thuyết hiệu suất). |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác:** Một điểm nhìn chính mỗi nhịp, kiểm vùng an toàn `9:16` theo §1. `VF-11` (`720×480` coded raster, `DAR 4:3` đã xác minh) đặt lớn nhất có thể theo tỷ lệ `4:3` mà không mất thân xe hoặc nhãn. Không tạo khung giấy, viền vàng, *blur-fill* tùy tiện hay panel thông số. Có thể chuyển toàn cảnh sang chi tiết thật hoặc ảnh đối chứng khi VO đưa thông tin mới. Không zoom mặc định hoặc *skeletal animation*; tránh một ảnh đứng qua nhiều câu chỉ vì thiếu footage. Nếu không có ảnh mới, rút lời phụ thay vì thêm filler.

| Khám phá, giải thích hoặc chuyển biến | Hình và claim để đối chiếu | Sẵn sàng / quyền / nhãn công khai | Tầng phụ trách & phương án dự phòng |
| :--- | :--- | :--- | :--- |
| **1. `Ontos` chuyển động & cận màu tại VN** | `VF-11` (`1962` demo, `720×480` `DAR 4:3`) $\rightarrow$ cắt nối sang `VA-10` (`1967`, `1659×1082`) và `VA-12` (`4368×2912`) [`F-09`]. | **Đã có (`MANIFEST`):** `VF-11` (`CC0`), `VA-10` (`PD`), `VA-12` (`CC BY-SA 4.0`, ghi công `Schierbecker`). Nhãn bắt buộc trên `VF-11`: `U.S. DoD 1962 Demo`. | `Layer 6`: giữ đúng `DAR 4:3` cho `VF-11`; crop dọc sạch quanh cụm `6` nòng trên `VA-10/12` mà vẫn giữ đủ thân xe nhận diện (`0` vỡ pixel). |
| **2. Vị trí Huế `1968` & ảnh thực địa đường phố** | Nhịp chuyển với bản đồ dọc tối giản `T4` (`CH-12`, định vị `Huế` với ngữ cảnh miền Trung VN, Hoàng Sa/Trường Sa nếu khung bao phủ `D-147`) + `VA-11` (`Huế 2/1968`) [`F-09`]. | **Đã có (`MANIFEST`):** `VA-11` (`4208×2912`, `CC BY 2.0`, crop viền trắng, ghi công `USMC Archives`); bản đồ `T4` tự dựng `vidkit`. | `Layer 6`: chuyển tông màu lạnh/trung tính ở Huế; không zoom quá mức làm nhòe hạt ảnh lịch sử `VA-11`. |
| **3. Kết và cầu nối Long** | Giữ hình `Ontos` mạnh ở payoff; tùy chọn `VA-02/03`, `VA-23`, `VA-15` trong montage gọn chỉ khi câu mời Long cần mở phạm vi [`I-04`]. | **Đã có (`MANIFEST`):** `VA-02/03/23` (`PD`, `03/23` crop viền), `VA-15` (`CC BY-SA 4.0`, ghi công & nhãn museum đúng). | Giữ vùng `Related Video`; không biến `1.5–3 s` cuối thành ba hình nhỏ không đọc được. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe (`CH-11`, [`D-100`](../../../../../Decisions/D-100_amn13-sound-self-made.md), [`D-138`](../../../../../Decisions/D-138_all-channels-music-range-12-to-26.md), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §3–§4, [`SRC-633`](../../../Sources.md)):**
  - *Giọng EN:* `~160–175 WPM` tham chiếu; giữ nguyên voice preset. Nói tự nhiên với *contractions*, nhấn nhẹ *reaction*, thử nụ cười nghe được hoặc *chuckle* ngắn nếu hợp hình; không ép cười. *Cold Read* nguyên Short rồi *Expressive Read*, sau đó mới tách `T-ID`. Giữ tag ngoài script và chỉ dùng tag được phép ở `05b` sau audition (`strip_voice_tags.py`). Chuyển trung tính trước Huế; payoff rõ, CTA thân thiện nhưng không trở lại giọng đùa ngay sau cảnh đau thương.
  - *Nhạc & sound:* Một motif tò mò nhẹ; giảm *density* trước *reaction* để hình và câu nói tự tạo nhịp, hạ nhạc khi chuyển Huế, kết gọn. **Không mặc định tiếng động cơ/xích, súng, tiếng radio, *laugh track* hoặc meme SFX; không giả âm gốc trên `VF-11` câm (`-an`).** *Texture* trừu tượng chỉ khi bổ trợ hình, thử `VO+BGM` trước. Audition kho và tạo cue mới nếu chất lượng không đủ; giữ mục tiêu master (`-14.0 LUFS ±1.0`) và dải âm `12–26 dB` (`D-138`).
- **Silence Map:** Không ép quota; giữ `1` nhịp chuyển trung tính rõ rệt (`~0.6–0.9 s` trước khi vào ảnh **Huế `2/1968` `VA-11`**) để cắt ranh giới an toàn giữa phần mở tò mò và `[NO-HUMOR ZONE]`.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & `Level Freezing`:** Nêu đúng vai trò thiết kế chống tăng ban đầu vs nhiệm vụ chi viện đô thị tại Huế (`SRC-620/621`), tuyệt đối giữ `U-02` (**không** khẳng định biệt danh `"The Thing"` và **không** gọi là `"tiny tank"`), giữ `[BAN-06]` (chỉ kể vai trò lịch sử tổng quát, không biến phá tường thành bảng hiệu năng vũ khí).
- **Audience Contract:** `Track EN`, `NO PRIOR MODEL`; giới thiệu `Ontos` bằng chức năng thông thường trước thuật ngữ nếu cần (*"a compact armored vehicle carrying six recoilless rifles — the M50 Ontos"*), định vị `Hue (central Vietnam)`, không yêu cầu xem Long trước. Tầng 4–5 kiểm từng câu có thêm thông tin và nối ý tự nhiên; Tầng 6 dựng toàn Short để xem `1x` trên điện thoại cả bật/tắt tiếng, kiểm hình đủ lớn, provenance, khoảnh khắc *reaction* và nhịp chuyển tông. Không tự chấm PASS vì đủ asset.

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint `v1.1` (Revalidated `2026-12-15`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Đồng bộ `01 v1.1`, `02 v1.1`, `long/03 v1.1` (`F-09, F-02, I-04, H-03, U-02`) và `VD-06`/`VD-07`; bỏ `"The Thing"` & `"tiny tank"`, `100%` phi thao tác `[BAN-06]`, `0` phụ thuộc `Tier C`. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Kế thừa `rules/00..03` và [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md), nối thẳng hook `6` nòng `VF-11` với `Title` trong `0–3 s`. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Điểm tựa `[AXIS-MIL]` (`M50 Ontos`) gắn tự nhiên với `[AXIS-HUM]` (`USMC` tại Huế `1968`); `HUM-SCHEMA = N/A` hợp lý và giữ `[NO-HUMOR ZONE]`. |
| `[QG3-CRIT-4]` | **🟢 PASS** — Đồng bộ `03_STYLE_GUIDE.md` §3.2 #1 (`SRC-633`): xác nhận `VF-11` câm (`-an`), cấm giả âm cơ giới/súng/radio đồng bộ như âm gốc, đặt `1` nhịp chuyển trung tính trước Huế `1968`. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Khóa `Track EN`, `NO PRIOR MODEL`, `Function-First`, `1` địa danh (`Hue`) trong safe zone `9:16` (`y: 260–1320 px`, `x <= 910 px`). |
| `[QG3-CRIT-6]` | **🟢 PASS** — Đã đối chiếu đánh đổi giữa `M50 Ontos` (chọn) và `M113 ACAV` (dự phòng), đồng thời kế thừa cấu trúc `1` hiện vật sắc nét từ [`EP-01 short/03`](../../weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md). |
| `[QG3-CRIT-7]` | **🟢 PASS** — Đã kiểm `ffprobe` trực tiếp `VF-11` (`720×480` coded raster, `SAR 8:9`, **`DAR 4:3`**) vào [`MANIFEST.md`](../assets/MANIFEST.md), đủ `VA-10/11/12` + `T4` map mini (`0` phụ thuộc ngoài), giữ vùng `Related Video`. |
| `[QG3-CRIT-8]` | **🟢 PASS — Đã duyệt tại `HG-1` (`2026-12-15`, [`SRC-634`](../../../Sources.md))**: Owner xác nhận *"Duyệt HG-1. next"*, khóa `PACKAGING-LOCKED` cho `short/03 v1.1` đồng bộ `long/03 v1.1` và mở đường sang Tầng 4 (`architect-story`). |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-15` — Owner trong chat: *"Duyệt HG-1. next"* ([`SRC-634`](../../../Sources.md)).
- **Hướng được duyệt, phiên bản và điều kiện:** `short/03_DIRECTOR_BLUEPRINT.md` **`v1.1`** — nhánh phễu **`M50 Ontos`** (`~60–65 s` tham chiếu trong dải `60–75 s`), `0` dùng `"The Thing"` & `"tiny tank"`, ghi rõ `VF-11` là phim `1962` (`DAR 4:3`), không giả âm thanh cơ giới/súng đồng bộ trên clip câm, giữ `[NO-HUMOR ZONE]` ở Huế `1968`, đồng bộ [`../long/03_DIRECTOR_BLUEPRINT.md`](../long/03_DIRECTOR_BLUEPRINT.md) **`v1.1`**.
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** **`PACKAGING-LOCKED`** — **`The Strange Story of the M50 Ontos in Vietnam`** (`45` ký tự; giữ `Vietnam War Armor: Meet the M50 Ontos` `37` ký tự làm A/B test) + hình mở `VF-11` (`MEET THE ONTOS`). Mọi thay đổi trọng yếu về đối tượng, lời hứa hoặc quy mô cần `reverse-sync` phần bị ảnh hưởng.

### Revision notes — v1.1 / Bàn giao

- Tích hợp trọn vẹn bản chỉnh sửa `03_DIRECTOR_BLUEPRINT_AMN13_EP06_Short_v1.1.md` của Owner (`SRC-633`): giữ schema, sáu Module, tám tiêu chí `QG-3`, quyết định `VD-06`, không viết beat sheet hay script ở Tầng 3.
- Đã hoàn tất **revalidation thực tế trong repo (`2026-12-15`)**: chạy `ffprobe` xác nhận `VF-11` hiển thị chuẩn **`DAR 4:3`** (`720×480` coded raster, `SAR 8:9`) vào [`MANIFEST.md`](../assets/MANIFEST.md), đồng bộ nguyên tắc âm thanh clip câm & Dark Cinematic linh hoạt vào [`rules/03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md), và chạy `status_page.py` + `check_docs.py`.
- Không tự ý nâng claim hay giấy phép; audition giọng (`Tầng 5`) và xem `1x` bản dựng trên điện thoại (`Tầng 6–8`) giữ đúng theo lộ trình. `HG-1` giữ **OPEN** chờ Owner duyệt.
