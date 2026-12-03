# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Hồ sơ Định mức Nghiên cứu (`ACTIVE_RESEARCH_PROFILE`):** **`SHORT-ONLY`** (`6–12` mệnh đề, `4–8` tư liệu hình `9:16`)
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn bằng chứng](../../rules/02_EVIDENCE_RULES.md).
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟢 Pass (QG-2) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-2)" -->

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Bảo tàng) | Tác giả & Tên tài liệu / Hồ sơ / Hiện vật | Năm / Thời kỳ | Lưu trữ cục bộ trong `Docs/Evidence/` (hoặc Permalink / ID vĩnh viễn) | Ghi chú & Độ tin cậy |
| :---: | :--- | :--- | :---: | :--- | :--- |
| [`SRC-476`](../../Sources.md) | Sơ cấp (Hiện vật bảo tàng & ảnh lưu trữ `CC0 1.0`) | Bảo tàng Lịch sử Quốc gia (Hà Nội) — Hiện vật *Bộ Bàn đèn Thuốc phiện* (`LSb.38536` / `372 CR Bis`), ảnh Daderot (`DSC05594.JPG`) & Gary Todd (`9735501443`); kèm bộ ảnh màu thực địa Hà Nội của Léon Busy (Musée Albert-Kahn) | `1914–1917` & TK 20 | [`Docs/Evidence/SRC-476.txt`](../../../../Evidence/SRC-476.txt) & [`assets/images/`](assets/images/) | **Cao:** Ảnh hiện vật thật tại bảo tàng & ảnh màu cùng thời kỳ xác nhận `CC0 1.0` qua Wikimedia Commons API. |
| [`SRC-477`](../../Sources.md) | Thứ cấp (Chuyên khảo sử học) & Sơ cấp (Văn bản luật, Bảo tàng) | (1) Chantal Descours-Gatin (1992), *Quand l'opium finançait la colonisation de l'Indochine* (L'Harmattan); (2) Philippe Le Failler (2001), *Monopole et prohibition de l'opium en Indochine* (L'Harmattan); (3) *Loi du 12 juillet 1916* (Pháp chính quốc); (4) Bảo tàng Lịch sử Quốc gia (`baotanglichsu.vn` — triều Minh Mạng & *Tuyên ngôn Độc lập* 02/09/1945) | `1820s–1945` / xuất bản `1992`, `2001` | [`Docs/Evidence/SRC-477.txt`](../../../../Evidence/SRC-477.txt) | **Cao:** Kết hợp sử liệu kinh tế học thuật Pháp, văn bản luật chính quốc 1916 và tư liệu bảo tàng/sơ cấp phía Việt Nam (`[RULE-02-MULTI-SOURCE-BALANCE]`). |

---

## 2. Sổ Bằng chứng & Đóng băng Phân loại (Evidence Ledger — `RULE-02-FREEZING`)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Level Freezing enforced; no later layer may inflate certainty. Source conflict calibration per [RED-01]. Every I-n MUST include a <= 5-word Spoken Attribution Alias. Zero narration sentences here. -->
- `F-n` (Fact): Dữ kiện vật chất, mốc thời gian, văn bản luật hoặc số liệu đã xác thực trong tư liệu lưu trữ.
- `I-n` (Interpretation): Nhận định sử học hoặc tuyên bố lịch sử gắn rõ chủ thể (kèm **Spoken Attribution Alias ≤ 5 từ**).
- `H-n` (Hypothesis): Điểm diễn giải đa chiều hoặc nguyên nhân phức hợp (không quy giản một chiều).
- `U-n` (Unknown / Unverified): Thông số hoặc tiểu sử hiện vật bị khuyết trong hồ sơ công khai.

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi (chỉ ghi sự thật, không mớm lời thoại) | Nguồn (`SRC-xx`) | Vị trí trang / ID / Trích đoạn | Nhãn gán nguồn văn nói (`Spoken Alias ≤ 5 từ`, bắt buộc cho `I-n`) | Xử lý Bất định & Mâu thuẫn nguồn `[RED-01]` |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| `F-01` | Fact | Hiện vật **Bộ Bàn đèn Thuốc phiện** đang trưng bày tại **Bảo tàng Lịch sử Quốc gia** (Hà Nội), thuộc giai đoạn **triều Nguyễn / thời Pháp thuộc (thế kỷ 20)**, chất liệu gồm **gỗ, kim loại, sứ, thủy tinh**; trên thân ống tẩu ghi hai mã kiểm kê **`LSb.38536`** và **`372 CR Bis`**. | `SRC-476` | `SRC-476.txt` mục 5 & ảnh `VA-01`, `VA-02` | — | ✅ Quan sát trực tiếp nhãn trưng bày và mã sơn trên hiện vật thật. |
| `F-02` | Fact | Bộ hiện vật gồm: một khay kim loại chạm hoa viền uốn lượn, ống tẩu gỗ/trúc dài có bọc kim loại và đầu ngà, chụp đèn thủy tinh khắc hoa đặt trên đế kim loại trổ lọng, hai chén sứ trắng (một lục giác, một tròn), ba hộp tròn nhỏ, một chén gốm men lam và bộ dụng cụ kim loại mảnh (tiêm/nạo). | `SRC-476` | Ảnh `VA-01` & `VA-02` | — | ✅ Kiểm chứng trực tiếp từng món trên hai góc chụp bảo tàng. |
| `F-03` | Fact | Bộ ảnh màu chụp tại **Hà Nội giai đoạn `1914–1917`** của Léon Busy (lưu trữ Musée Albert-Kahn) ghi lại bộ dụng cụ bàn đèn đặt trên sập gỗ, với ngọn đèn thủy tinh đang thắp sáng đặt ngay cạnh **ấm trà sứ hoa lam, bốn chén trà và hộp mây đan** trong không gian sinh hoạt tầng lớp trung lưu và khá giả. | `SRC-476` | `SRC-476.txt` mục 5 & ảnh `VA-03`..`VA-05` | — | ✅ Tư liệu ảnh màu đồng đại tại Hà Nội, khớp cấu tạo với hiện vật `LSb.38536`. |
| `F-04` | Fact | Trước khi Pháp thiết lập bộ máy cai trị thuộc địa, triều đình nhà Nguyễn — đặc biệt dưới thời **vua Minh Mạng** — từng ban hành nhiều biện pháp nghiêm cấm và trừng trị việc tàng trữ, buôn bán và hút thuốc phiện. | `SRC-477` | `SRC-477.txt` mục 4 (`baotanglichsu.vn`) | — | ✅ Đối chứng bối cảnh lịch sử Việt Nam trước thời thuộc địa. |
| `F-05` | Fact | Tại Đông Dương, sau giai đoạn thí điểm ở Nam Kỳ (`1881`), Toàn quyền **Paul Doumer** (nhậm chức `1897`) lập Ngân sách Chung Đông Dương năm **`1898`** và kiện toàn **Công quản Thuốc phiện (*Régie générale de l'opium*)**, thu mua nguyên liệu thô (chủ yếu từ Ấn Độ và bổ sung từ Vân Nam/vùng cao), nấu tinh chế tập trung tại **Nhà máy thuốc phiện Sài Gòn** rồi đóng hộp phân phối qua các tiệm hút có môn bài. | `SRC-477` | `SRC-477.txt` mục 1–2 (Descours-Gatin 1992; Le Failler 2001) | — | ✅ Dữ kiện thể chế được xác nhận chéo bởi hai chuyên khảo sử học độc lập. |
| `F-06` | Fact | Nguồn thu từ công quản thuốc phiện đóng góp khoảng **`20%–25%`** (có giai đoạn vượt **`30%`**) tổng thu **Ngân sách Chung Đông Dương (*Budget général*)** vào cuối thế kỷ 19 – đầu thế kỷ 20; đến năm **`1938`** vẫn chiếm khoảng **`15%`** tổng thu thuế thuộc địa. | `SRC-477` | `SRC-477.txt` mục 1–2 (tổng hợp OFDT / Cairn / OpenEdition từ Descours-Gatin 1992 & Le Failler 2001) | *"sử gia Chantal Descours-Gatin"* | ✅ **Đã chốt phạm vi (`Budget général`):** Tỷ trọng `~20%–25%` (~1/4, ~7–8 triệu / ~27–32 triệu piastres đầu thập niên 1900) được đối chiếu chéo từ tổng hợp học thuật của Descours-Gatin (`1992`) & Le Failler (`2001`); kịch bản Tầng 5 giữ nguyên phạm vi *"ngân sách chung Đông Dương"* và gán đúng tác giả. *(Ghi chú trung thực: số trang bản in giấy của sách 1992 chưa tra trực tiếp qua bản PDF.)* |
| `F-07` | Fact | Ngày **`12/07/1916`**, Pháp ban hành luật cấm chất ma túy (*Loi du 12 juillet 1916*) nghiêm cấm tàng trữ, buôn bán và hút thuốc phiện tập thể tại **chính quốc Pháp**; trong khi tại Đông Dương, **Công quản Thuốc phiện** vẫn được duy trì hoạt động hợp pháp để thu ngân sách. | `SRC-477` | `SRC-477.txt` mục 3 (`Loi du 12 juillet 1916`, Le Failler 2001) | — | ✅ Căn cứ văn bản luật năm 1916 đối chiếu với thực tế duy trì *Régie* ở Đông Dương. |
| `I-01` | Interpretation | Các nhà nghiên cứu lịch sử thuộc địa chỉ ra rằng sự tương phản giữa lệnh cấm ở chính quốc Pháp (`1916`) và việc tiếp tục duy trì độc quyền bán thuốc phiện ở Đông Dương phản ánh sự ưu tiên cân đối ngân sách thuộc địa lên trên sức khỏe cộng đồng bản xứ. | `SRC-477` | `SRC-477.txt` mục 2–3 (Philippe Le Failler 2001) | *"sử gia Philippe Le Failler"* | 💬 Quy gán rõ ràng, không dùng giọng châm biếm ngoài nguồn. |
| `I-02` | Interpretation | Trong *Tuyên ngôn Độc lập* ngày **`02/09/1945`**, Chủ tịch Hồ Chí Minh cáo buộc chính quyền thực dân dùng độc quyền thuốc phiện và rượu cồn để làm suy nhược nòi giống Việt Nam. | `SRC-477` | `SRC-477.txt` mục 4 (`baotanglichsu.vn`) | *"Tuyên ngôn Độc lập 1945"* | 💬 Dẫn đúng văn bản lịch sử phía Việt Nam và thời điểm 1945. |
| `H-01` | Hypothesis | Nhãn trưng bày tại Bảo tàng Lịch sử Quốc gia ghi *"Thực dân Pháp dùng để mê hoặc người bản xứ"*; về trọng tâm động cơ của bộ máy thuộc địa, sử liệu kinh tế nhấn mạnh nhu cầu **lấy nguồn thu ngân sách tự chủ cho Đông Dương**, song hành với nhận định về **hệ quả làm suy yếu phản kháng xã hội**. | `SRC-476`, `SRC-477` | `VA-01` (nhãn tủ kính) & `SRC-477.txt` mục 1, 4 | *"hai góc nhìn sử liệu"* | ⚖️ Giữ song hành hai lớp phân tích (tài chính và xã hội) theo `[RED-01]`. |
| `U-01` | Unknown | Cổng thông tin công khai của Bảo tàng Lịch sử Quốc gia hiện **chưa công bố kích thước (`cm`) từng món** của bộ hiện vật `LSb.38536` / `372 CR Bis` và chưa ghi tên chủ nhân cá nhân trước khi nhập kho bảo tàng. | `SRC-476`, `SRC-477` | `SRC-477.txt` mục 4 | *"hồ sơ bảo tàng"* | 📖 **Tuân thủ `CH-13`, `CH-16`:** Không tự ước lượng kích thước hay bịa tiểu sử chủ nhân (`[RED-03]`). |

### 2.1. Nguyên liệu Kể chuyện Sống (Storytelling Fuel — `RULE-02-STORYTELLING-FUEL`)

<!-- REQUIRED: STORYTELLING_FUEL_TABLE -->
<!-- PURPOSE: Cấp nguyên liệu thật cho Hook 0-3s và cảm xúc/tương phản ở Tầng 5 mà không vi phạm [RED-03]. -->

| Mã neo | Loại nguyên liệu (`Verbatim Quote` / `Physical-Visual Contrast`) | Nội dung nguyên bản / Thông số vật lý cụ thể | Mã mệnh đề & Nguồn (`F-n` / `I-n`, `SRC-xx`) | Ứng dụng gợi ý cho Tầng 3–5 (Hook / Twist / Đối chiếu) |
| :---: | :--- | :--- | :---: | :--- |
| `SF-01` | `Physical-Visual Contrast` | Khay kim loại chạm hoa, đôi chén sứ trắng và hộp tròn nhỏ nhìn như bộ đồ trà; nhưng đặt vắt ngang phía trên là ống tẩu gỗ bịt ngà có lỗ gắn nõ và chụp đèn thủy tinh cao cổ để giữ lửa liên tục. | `F-02` (`SRC-476`, `VA-01`) | Mồi thị giác `0–3 s`: đánh vào ngộ nhận "bộ trà cổ". |
| `SF-02` | `Physical-Visual Contrast` | Trên ảnh màu Hà Nội `1914–1917` (`VA-03`), ngọn đèn thủy tinh bàn đèn đang cháy sáng đặt sát cạnh ấm trà sứ men lam và 4 chén trà trên cùng một mặt phản gỗ. | `F-03` (`SRC-476`, `VA-03`) | Minh họa thực tế lịch sử: hiện vật không giấu trong ngõ tối mà đi thẳng vào sinh hoạt hàng ngày. |
| `SF-03` | `Verbatim Quote` | Nhãn tủ kính Bảo tàng Lịch sử Quốc gia: *"Gỗ, kim loại, sứ, triều Nguyễn, thế kỷ 20 / Thực dân Pháp dùng để mê hoặc người bản xứ."* | `F-01`, `H-01` (`SRC-476`, `VA-01`) | Đối chứng vật chứng gốc trong tủ kính. |
| `SF-04` | `Verbatim Quote` | Trích *Tuyên ngôn Độc lập* (`02/09/1945`): *"Chúng dùng thuốc phiện, rượu cồn để làm cho nòi giống ta suy nhược."* | `I-02` (`SRC-477`, `baotanglichsu.vn`) | Tiếng nói sơ cấp phía Việt Nam chốt tầng bối cảnh cuối (giữ nguyên trích dẫn chính xác). |

---

## 3. Rà soát Bản quyền, Phân loại Thị giác (`T1–T7`) & Độ phủ Định dạng (`RULE-02-VISUAL-CLASSES`)

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Mã `VA-nn` | Tên tư liệu / Hình ảnh / Bản đồ / Clip | Lớp thị giác (`T1–T6`) | Nguồn & Giấy phép | Trạng thái Quyền | Độ sẵn sàng Kỹ thuật (`Platform Readiness: Độ phân giải, Khung 9:16 vs 16:9, Clean In/Out`) |
| :---: | :--- | :---: | :--- | :---: | :--- |
| `VA-01` | Ảnh chính diện **Bộ Bàn đèn Thuốc phiện (`372 CR Bis`)** — thấy rõ khay chạm hoa, chén sứ, tiêm nạo, đèn thủy tinh và nhãn tủ kính | `[T1-ARCHIVE]` | Bảo tàng LSQG / Daderot ([`SRC-476`](../../Sources.md)) · [`assets/images/VA-01_opium-set-daderot.jpg`](assets/images/VA-01_opium-set-daderot.jpg) · `CC0 1.0` | 🟢 Tự do sử dụng | `2560 × 1707 px` (`1,56 MB`) · Rất sắc nét cho `Macro Push-in` (`AX-6`) vào chén sứ, đèn thủy tinh, ống tẩu trên khung `9:16`. |
| `VA-02` | Ảnh góc nghiêng **Bộ Bàn đèn Thuốc phiện (`LSb.38536`)** — thấy mã kiểm kê sơn trắng trên thân ống tẩu | `[T1-ARCHIVE]` | Bảo tàng LSQG / Gary Todd ([`SRC-476`](../../Sources.md)) · [`assets/images/VA-02_opium-set-gary-todd.jpg`](assets/images/VA-02_opium-set-gary-todd.jpg) · `CC0 1.0` | 🟢 Tự do sử dụng | `2560 × 1707 px` (`1,74 MB`) · Rất nét cho `9:16` toàn cảnh hoặc `Macro Push-in` vào ống tẩu `LSb.38536` và nhãn tủ kính. |
| `VA-03` | Ảnh màu thực địa **Bộ dụng cụ bàn đèn đang thắp đèn cạnh ấm trà tại Hà Nội (`1914–1917`)** | `[T2-ILLUSTRATIVE]` | Léon Busy / Musée Albert-Kahn ([`SRC-476`](../../Sources.md)) · [`assets/images/VA-03_hanoi-opium-kit-1914.jpg`](assets/images/VA-03_hanoi-opium-kit-1914.jpg) · `CC0 1.0` | 🟢 Tự do sử dụng | `1280 × 1726 px` (`653 KB`) · Khung đứng tự nhiên (`9:16 crop-safe`), `>= 1080 px` chiều ngắn! Bắt buộc gắn chú thích niên đại *"Hà Nội, 1914–1917"*. |
| `VA-04` | Ảnh màu thực địa **Hai người đàn ông trung lưu bên sập gỗ có bàn đèn tại Hà Nội (`1914–1917`)** | `[T2-ILLUSTRATIVE]` | Léon Busy / Musée Albert-Kahn ([`SRC-476`](../../Sources.md)) · [`assets/images/VA-04_hanoi-opium-smokers-1914.jpg`](assets/images/VA-04_hanoi-opium-smokers-1914.jpg) · `CC0 1.0` | ⚠️ Hạn chế cho TikTok (`Out-of-Scope` §5 `01_EDITORIAL_DIRECTION.md`) | `1280 × 949 px` (`381 KB`) · **Cảnh báo bộ lọc chất cấm TikTok:** ảnh có người cầm tẩu cạnh đèn cháy; **không đưa vào khung hình TikTok**, chỉ giữ trong `assets/images/` làm tư liệu đối chứng hoặc dùng `VA-03` và `VA-05` thay thế hoàn toàn. |
| `VA-05` | Ảnh màu thực địa **Bộ dụng cụ bàn đèn tầng lớp khá giả tại Hà Nội (`1914–1917`)** | `[T2-ILLUSTRATIVE]` | Léon Busy / Musée Albert-Kahn ([`SRC-476`](../../Sources.md)) · [`assets/images/VA-05_hanoi-wealthy-opium-kit-1914.jpg`](assets/images/VA-05_hanoi-wealthy-opium-kit-1914.jpg) · `CC0 1.0` | 🟢 Tự do sử dụng | `1280 × 1726 px` (`550 KB`) · Khung đứng tự nhiên (`9:16 crop-safe`), `>= 1080 px` chiều ngắn; cho thấy sự tinh xảo và phổ biến của bộ bàn đèn thời kỳ đó (*"Hà Nội, 1914–1917"*). |
| `VA-06` | **Thẻ dữ liệu tỷ trọng ngân sách (`20–25%`, `>30%`, `15%`)**, **Bản đồ đối chiếu Pháp – Đông Dương (`1916`)** & **Thẻ hồ sơ `end-card`** | `[T4-EXPLANATORY]` | Đồ họa tự dựng bằng `vidkit` từ dữ liệu `F-05`..`F-07` (`SRC-477`, Natural Earth) | 🟢 Tự do sử dụng | `1080 × 1920 px` (`9:16` chuẩn `vidkit`, thẻ kết `end-card` im lặng theo `D-156`). |

- **Kết luận Độ phủ Hình ảnh (`Visual Coverage Verdict`):**
  - *Tổng số tư liệu sạch khả dụng cho TikTok (`🟢 Tự do sử dụng`, `T1–T6`):* **`5` tư liệu** (`VA-01`, `VA-02`, `VA-03`, `VA-05` ảnh `CC0` không có thao tác hút trong `assets/` + `VA-06` đồ họa `T4` tự dựng bằng `vidkit`), đạt chuẩn **`4–8` tư liệu cho hồ sơ `SHORT-ONLY` (`60–120 s`)** (`VA-04` loại khỏi khung chính để tránh bộ lọc chất cấm TikTok).
  - *Đánh giá độ phủ & Cảnh báo sớm:* **PASS** — Đủ phủ toàn bộ `~90–110 s` cho nhánh `short/vi` mà không cần lặp ảnh tĩnh hoặc sinh ảnh `T7`.

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [x] `[QG2-CRIT-1]` (`[RULE-02-EVIDENCE]`, `[RULE-02-FREEZING]`): `11/11` mệnh đề (`F-01`..`F-07`, `I-01`..`I-02`, `H-01`, `U-01`) đã phân hạng đầy đủ, khớp ngân sách `6–12` mệnh đề của `SHORT-ONLY`; giữ nguyên giới hạn khuyết kích thước `U-01` và đa chiều động cơ `H-01` (không lạm phát sự thật).
- [x] `[QG2-CRIT-2]` (`[RULE-02-UNCERTAINTY]`, `[RULE-02-MULTI-SOURCE-BALANCE]`): Đã cân bằng hai luồng nguồn độc lập: sử liệu kinh tế & luật học thuật Pháp (`Descours-Gatin 1992`, `Le Failler 2001`, `Loi 1916`) + nguồn bảo tàng/sơ cấp Việt Nam (`baotanglichsu.vn`, `SRC-476`); biên độ số liệu (`20–25%`, đỉnh `>30%`, `15%` năm 1938) được ghi trung thực tại `F-06`.
- [x] `[QG2-CRIT-3]` (`[RULE-02-LOCAL-STORE]`): Đã lưu hồ sơ nguồn tại [`Docs/Evidence/SRC-476.txt`](../../../../Evidence/SRC-476.txt), [`Docs/Evidence/SRC-477.txt`](../../../../Evidence/SRC-477.txt) và tải tư liệu ảnh sạch vào `assets/`.
- [x] `[QG2-CRIT-4]` (`[RULE-02-STORYTELLING-FUEL]`): Cả hai dòng `I-01`, `I-02` đều có *Spoken Alias* `<= 5` từ; Bảng `2.1` trích xuất `4` neo `SF-01`..`SF-04` (gồm tương phản vật lý và trích dẫn nguyên văn) phục vụ Hook `0–3 s` và đỉnh Twist.
- [x] `[QG2-CRIT-5]` (`[RULE-02-RIGHTS-GATE]`, `[RULE-02-VISUAL-CLASSES]`): `100%` tư liệu thuộc `T1`, `T2`, `T4` (`0` `T7`, `0` ảnh vướng bản quyền chờ duyệt); đã loại `VA-04` khỏi khung chính TikTok (chứa người cầm tẩu), giữ `5` tư liệu sạch (`VA-01`/`VA-02` `2560×1707 px`, `VA-03`/`VA-05` `1280×1726 px` + `VA-06`) đạt chuẩn `PASS` độ phủ `SHORT-ONLY`.
- [x] `[QG2-CRIT-6]` (`[RULE-02-REVERSE-SYNC]`, `[RULE-02-SEPARATION]`): Đã đồng bộ ngược sang `01_EDITORIAL_DIRECTION.md` (gắn cờ `[PROVISIONAL]` cho cụm *"1/4 ngân sách"* đối chiếu với biên độ `F-06` và khóa `Out-of-Scope` loại bỏ thao tác hút); không có câu lời thoại đọc nào trong sổ nguồn.
- [x] `[QG2-CRIT-7]` (`Niche-Specific Handoff Binding`): `N/A — Standard Niche Archive` (lưu trữ tại `Docs/Evidence/` và `assets/` của video theo quy chuẩn `AMN-8`; `Episode-Research-Notes.md` sẽ trích xuất ở Tầng 8 `publish/`).
