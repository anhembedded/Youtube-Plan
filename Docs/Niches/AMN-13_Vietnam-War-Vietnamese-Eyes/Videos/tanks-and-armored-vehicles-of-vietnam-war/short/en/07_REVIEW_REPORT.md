# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Bản ngắn 9:16)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (`1080×1920 @ 30 fps`, tổng dựng `VP-041_en` đo thực tế `58.80 s` · `11` shot · `5` beat `B01..B05` · `12/12` tệp giọng `Chuck Miller · eleven_v4` đo thật `47.28 s`). Đối chiếu [`short/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`v1.1`, `HG-1 LOCKED`) và toàn bộ ràng buộc ngách `AMN-13`.
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Pre-Production Complete / Audio Measured / Preview-Built` — `12/12` tệp giọng MP3 thật (`47.28 s`), `11/11` khung xem trước `short/en/preview/S01..S11_preview.jpg`, và `06_VISUAL_STORYBOARD_review.html` đã xuất từ `VP-041_en` & kiểm `--lint-only` (`0` lỗi). Các hạng mục xuất `.mp4` cuối (`--quality final`, đo LUFS hậu xuất trên tệp cuối, kiểm điện thoại thực tế & cấu hình `Publish-Pack`) tách rõ sang **`chờ dựng`** Tầng 8 sau khi Owner phê duyệt 🔴 **`HG-2`**.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Thực thi qua hai phiên rà soát độc lập (*read-only*, ngữ cảnh sạch tách biệt hoàn toàn khỏi phiên viết `05` & dựng `06`): **Vòng 1 (`🟡 REVISE`)** soi chéo `01..06b`, `MANIFEST.md`, `VP-041_en` và `11/11` ảnh `preview/` phát hiện `2 Major, 3 Minor` (`ERR-01..ERR-05`); **Vòng 2 (`🟢 PASS (QG-7)`)** phúc kiểm độc lập toàn bộ plate, `timeline.json`, `asset-register.md`, `06_VISUAL_STORYBOARD.md` và ảnh `preview/` đã dựng lại, xác nhận `5/5` lỗi đã đóng triệt để (`0` lỗi mở). *Công khai trung thực:* độc lập về ngữ cảnh hội thoại sạch, cùng họ mô hình nền tảng.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, short/03 v1.1 (HG-1), short/04 v1.1, short/en/05 v1.0, 05b v1.0 (12/12 TTS = 47.28s), 06 v1.0, 06b v1.0, VP-041_en` · `LAST_VALIDATED: 2026-12-15`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước & Sau Phúc kiểm (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả Vòng 1 | Kết quả Vòng 2 (Sau sửa `ERR-01..05`) | Bằng chứng & Giải trình |
| :--- | :---: | :---: | :--- |
| `check_narration.py ...short/en/05_SCRIPT.md --lang en` | `0 FAIL`, `1 REVIEW (NR-2)` | **`0 FAIL`, `1 REVIEW (NR-2)` — Nhất quán 100%** | `17 sentences` (gồm `5` dòng heading beat `= 0`). Vector thực tế: `1 6 5 0 9 11 8 4 9 0 12 11 10 0 11 10 0`. `NR-2` gắn cờ `sentences 3-4` (`"Well... that's one way to stand out."` `1w` pause + `"It's called the M50 Ontos."` `6w`, thực tế câu sau chỉ `5` từ nếu không tính rút gọn) — đúng dụng ý nhịp mở hook tự nhiên `T01 -> T02`, giữ nguyên `0` sửa thoại. |
| `craft_signals.py ... --format short --lang en` | `11 shots, 0 of 12 signals flagged` | **`11 shots, 0 of 12 signals flagged`** | `CR-01..CR-12` toàn bộ `none`. |
| `check_stock.py ... --format short --lang en` | `11 codes, 0 missing` | **`11 codes, 0 missing and not declared new`** | `BGM-22/23/24`, `FX-08/19`, `SFX-04/05/25/28/48/51` đều `in stock` (`D-100`). |
| `storyboard_html.py --check-previews` & `VP-041_en` | `11/11` *(vướng `ERR-01..05`)* | **`11/11 shots rendered, 0 missing files`** (`0` issue) | `.\vidkit.cmd video-timeline` (`58.800 s, 52 clips, 0 issues`), `video-build --lint-only` (`exit 0`, `phase scene build: 9.42 s`, `phase lint: 1.13 s`); `S01, S02, S04, S06, S10, S11` đã xuất lại và kiểm mắt trực tiếp sạch hoàn toàn. |

---

## 1. Đánh giá Điều hành & Báo cáo từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` (`T01..T12`) & Nhãn hình `06`/`preview/` với `02_SOURCE_DOSSIER.md` (`F-12`, `F-13`, `SRC-620`, `U-02`):**
  - `B01–B02` (`T01–T06`): Định danh ngay `M50 Ontos`, `six-gun` (`6 × 106mm recoilless rifles`), nhiệm vụ ban đầu là `anti-tank battalions` ít gặp tăng địch rồi co hẹp về cấp đại đội năm `1967` — khớp `100%` `F-12` (`SRC-620` tr. `187, 297`). Tuyệt đối không dùng `"The Thing"` (`U-02`) hay `"tiny tank"`.
  - `B03–B04` (`T07–T10`): Bước ngoặt Huế `2/1968` và quy gán trực tiếp **`Colonel Stanley Hughes`** mở đường xuyên tường gạch cùng thương vong kíp xe nặng nề khớp trọn `F-13` (`SRC-620` tr. `187`).
  - `B05` (`T11–T12`): Chốt ẩn dụ *reshaped by the ground* và cầu nối sang tập dài `16:9` hoàn toàn đúng `Scope Boundary`.
- **Xử lý ghi công & nhãn nguồn Vòng 1:**
  - `ERR-01 (Major — S04)`: Đã sửa `src-S04` từ `NARA / USMC 1966 Patrol` thành **`Footage: U.S. Army / DoD 1966 (PIN 27007 · PD)`** khớp `VF-05` và chữ `U.S. ARMY` hiện rõ trên thân xe trong `S04_preview.jpg`.
  - `ERR-02 (Major — S11)`: Đã thay thế `VA-21` (có biển thuyết minh trước bánh xích và thiếu tên tác giả) sang `VA-15` (`T-54 #843` Bảo tàng LSQS VN crop sạch hoàn toàn biển chữ) và cập nhật `src-S11`, `asset-register.md`, `06` thành **`Credits: U.S. Army / NARA (PD), Z3144228 (CC BY-SA 4.0)`**, bỏ chữ `"Wikimedia"` chung chung.
  - `ERR-04 (Minor — S01)`: Đã sửa `PIN 28715` thành **`ARC 28715`** (`VF-11`, `gov.archives.arc.28715`) khớp `assets/MANIFEST.md`.
- **`[RED-03]` & Spoken Attribution Alias:** `0` suy diễn tâm lý hay thoại bịa; quy gán tự nhiên (`Colonel Stanley Hughes`), `0` mã nội bộ `[F-nn]`/`VA-nn` xuất hiện trên khung hình hay lời đọc.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging $\rightarrow$ Mở đầu (`short/03 v1.1`):** Tiêu đề khóa *The Strange Story of the M50 Ontos in Vietnam* được trả lời ngay trong `0–6.38 s` (`S01–S02`: clip `VF-11` chạy xích `0.60 s` trước lời + `T01` `"Well... that's one way to stand out."` + `T02` `"It's called the M50 Ontos."`).
- **Giọng kể & `D-218`:** Toàn bài `112` từ (`47.28 s` giọng đọc thật `Chuck Miller · eleven_v4`) mượt tai, biến thiên nhịp `S–M` rõ (`1–12` từ/câu), có `setup -> contrast -> pivot ("So why keep it?") -> sober payoff (Hue 1968) -> warm funnel`. `NR-2` ở câu `3–4` là nhịp ngắt có chủ đích khi chuyển từ câu phản ứng `1` từ sang định danh `Ontos`.
- **Phúc kiểm Giả định Khán giả (`AA-01..AA-24`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)):** `AA-02` giải thích ngay hình thái `6` nòng `106mm` qua ảnh cận `S03`; `AA-07` đồng bộ `1:1` trên cả `11` khung `preview/`; `AA-22/23` khớp `100%` giữa `05` (`12/12` câu), `05b` và `VP-041_en/timeline.json` (`58.80 s`).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp `short/03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Giữ vững bảng màu *Obsidian `#0F1216` & Battlefield Bronze `#D6A84E / #F2EFE6 / #C46C4A`*, thẩm mỹ *Subject First / Anti-container* (`D-217`, `0` hộp viền cứng), ranh giới `[NO-HUMOR ZONE]` ngắt dứt khoát tại `S06` bằng **`1.05 s` lặng lời (`24.90–25.95 s`)** chuyển từ `BGM-24` sang `BGM-22` nghiêm trầm suốt Huế (`S07–S09`), kèm **`1.03 s` lặng lắng (`46.97–48.00 s`)** sau thương vong kíp xe trước khi khép ấm (`S10–S11`).
- **Âm thanh & Phễu (`D-088`):** `BGM-24 / 22 / 23` in stock, `0` SFX súng/nổ/động cơ giả trên `VF-11/05`. `S11` giữ `1.90 s` đuôi mở an toàn phần đáy (`>= 28%`) và lề phải (`>= 15%`) cho nút `Related Video` bản địa trỏ về bản dài.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `11/11` `preview/S01..S11_preview.jpg` sau Vòng 2:**
  - `S01` (`PL-401` + `PL-502`) & `S02` (`PL-501`): Tiêu đề `MEET THE M50 ONTOS` và đường kẻ mảnh vàng đồng đã được nâng gọn lên (`y = 265–382 px`), cách sạch mép khung `4:3` (`y = 430 px`) và vùng mờ trên của `VA-10` (`ERR-04` `🟢 Đã sửa`). `VF-11` & `VF-05` giữ chuẩn `DAR 4:3` (`1040×780`), `0` kéo giãn.
  - `S06` (`FX-08 map-journey` + `PL-511`): Sau khi tinh chỉnh `window: [101.8, 117.0, 5.2, 21.0]`, `subtitle_top: 0.62`, thêm gradient tối viền trên `0..430 px` và chữ biển **`E A S T   S E A`** (`x=775, y=695`), nhãn `FEBRUARY 1968 / HUE, CENTRAL VIETNAM` tách sạch hoàn toàn khỏi đường biên bắc, `0` chạm thước tỉ lệ bờ biển, và `TRƯỜNG SA (SPRATLY)` nằm gọn bên trên phụ đề (`ERR-03` `🟢 Đã sửa`). Có đủ `Hoàng Sa (Paracel)` & `Trường Sa (Spratly)` (`D-147`) + biên giới nét đứt (`D-108`).
  - `S07–S09` (`VA-11`): Cắt bỏ `100%` viền trắng và lỗ đục bìa phải của ảnh gốc; mô tả `06` `S08` khớp chân thực cảnh đường phố khói bụi sau cành cây trong `S08_preview.jpg` (`ERR-05` `🟢 Đã sửa`).
  - `S10` (`PL-509`): Cắt cận tháp pháo/cụm nòng góc trên và hạ nhẹ ánh sáng `-10%`, tách biệt rõ ràng về góc nhìn & chất cảm so với toàn cảnh bảo tàng ở `S03` (`ERR-05` `🟢 Đã sửa`).
  - `S11` (`PL-510`): Đổi hình đáy sang `VA-15` (`T-54 #843` Bảo tàng LSQS VN crop sạch người và biển chữ), dọn sạch 100% mảng trắng từng chắn bánh xích trái (`ERR-02` & `ERR-05` `🟢 Đã sửa`).
- **Tắt tiếng (`M-5`) & Hạng mục `chờ dựng` Tầng 8:** `S01–S06` tự kể mạch lạc ngay khi tắt tiếng (`MEET THE M50 ONTOS -> SIX 106MM -> RARELY MET ENEMY TANKS -> BATTALIONS SHRANK -> HUE FEB 1968`). Kiểm tổng dựng `.mp4` `--quality final`, loudness cuối & nghe thực tế trên điện thoại thực hiện ở Tầng 8 (`HG-3`).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`100% T1/T4/T6`, `0` `T7`, `0` tư liệu trả phí):** Tất cả hình ảnh & clip thuộc `MANIFEST.md` đã kiểm sạch (`VF-11/05` `PD-USGov`, `VA-10/03/23` `PD`, `VA-11` `USMC Archives CC BY 2.0`, `VA-12` `J. Schierbecker CC BY-SA 4.0`, `VA-15` `Z3144228 CC BY-SA 4.0`). Sau khi sửa `ERR-01/02/04`, `11/11` thẻ nguồn `FX-19` và `asset-register.md` khớp `100%` tác giả & giấy phép.
- **Minh bạch AI & Chống Slideshow:** `BGM-22/23/24` & `SFX-*` dùng kho nội bộ sẵn có (`0` chi phí mới), `0` âm thanh giả lập chiến đấu trên footage câm, `0` chuỗi `info-card` lặp thoại. Khai báo giọng AI (`ElevenLabs Chuck Miller`) & liên kết `Episode-Research-Notes.md` (bên phía bản dài `long/en`) đi vào `short/en/publish/Publish-Pack.md` tại Tầng 8 (`D-033`).

---

## 2. Bảng Tổng hợp Khuyết tật & Kết quả Phúc kiểm Vòng 2 (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Biện pháp xử lý đã thực thi & Phúc kiểm Vòng 2 | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `S04` (`src-S04`, `timeline.json`, `06:56`, `asset-register.md`) | Vai 1 & 5 | `Major` | `src-S04` ghi `Footage: NARA / USMC 1966 Patrol`, nhưng `VF-05` theo `MANIFEST.md` là `U.S. DoD PIN 27007` và thân xe tăng trong `S04_preview.jpg` sơn rõ ký hiệu `U.S. ARMY`. | Sai cơ quan quân chủng so với bằng chứng hiển thị trên hình. | Đã sửa thành **`Footage: U.S. Army / DoD 1966 (PIN 27007 · PD)`** tại `timeline.json`, `asset-register.md`, `06` và xuất lại `S04_preview.jpg`. **Phúc kiểm Vòng 2: Verified khớp 1:1.** | Không có. | `🟢 Đã sửa` |
| **`ERR-02`** | `S11` (`PL-510`, `src-S11`, `asset-register.md`, `06:63`) | Vai 5 | `Major` | `src-S11` ghi gộp `Wikimedia (CC BY-SA 3.0)` thiếu tên tác giả `HappyMidnight` cho `VA-21`, trong khi `VA-03` trên collage mang số `ARMY 50468` (Lục quân, không phải TQLC). | Thiếu tên tác giả bắt buộc của giấy phép `CC BY-SA` và ghi sai quân chủng `VA-03`. | Đổi ảnh cuối `PL-510` sang `VA-15` (crop sạch biển chữ) và cập nhật `src-S11` / `asset-register.md` / `06` thành **`Credits: U.S. Army / NARA (PD), Z3144228 (CC BY-SA 4.0)`**, bỏ `"Wikimedia"`. **Phúc kiểm Vòng 2: Verified sạch bản quyền.** | Dùng `T-54 #843` (`VA-15`) thay `#848` trên collage để vừa sạch biển chữ vừa rõ tên tác giả. | `🟢 Đã sửa` |
| **`ERR-03`** | `S06` (`FX-08`, `PL-511`, `S06_preview.jpg`) | Vai 4 | `Minor` | Bản đồ thiếu nhãn biển `EAST SEA`, `PL-511` chạm đường biên bắc, mốc `0` thước tỉ lệ chạm bờ biển và phụ đề chớm lên nhãn `TRƯỜNG SA (SPRATLY)`. | Giảm điểm hoàn thiện thẩm mỹ và khả năng đọc trên điện thoại. | Bổ sung gradient tối trên liền mạch `0..430 px`, thêm nhãn **`E A S T   S E A`**, chuyển `window: [101.8, 117.0, 5.2, 21.0]`, `subtitle_top: 0.62`, và tái kiểm `S06_preview.jpg`. **Phúc kiểm Vòng 2: Verified tách thoáng hoàn toàn.** | Hơi mở rộng xuống vĩ độ nam để chừa khoảng không phía trên phụ đề. | `🟢 Đã sửa` |
| **`ERR-04`** | `S01`, `S02` (`src-S01`, `PL-502`, `asset-register.md`) | Vai 1 & 4 | `Minor` | `src-S01` viết `PIN 28715` thay vì mã gốc `ARC 28715` (`gov.archives.arc.28715`); vạch vàng mảnh dưới `PL-502` (`y=405`) sát mép khung `4:3` / `VA-10`. | Lệch mã lưu trữ so với `MANIFEST.md` và chật mép khung tiêu đề mở. | Sửa thành **`ARC 28715`** trong `src-S01`, `asset-register.md` & `06`; nâng `PL-502` lên `y=265–382` tạo khoảng thở `>= 48 px` với `PL-401`. *(Đồng thời tách `hdr-s01-02` thành `hdr-s01` & `hdr-s02` giải quyết triệt để cảnh báo `TL-06`.)* **Phúc kiểm Vòng 2: Verified rõ thoáng.** | Không có. | `🟢 Đã sửa` |
| **`ERR-05`** | `S08`, `S10`, `S11` (`06:60`, `PL-509`, `PL-510`) | Vai 4 | `Minor` | Mô tả `06` `S08` nói `"dọc bức tường chắn"` vượt khung crop nhiều khói và cành cây; `S10` crop `VA-12` gần trùng `S03`; `VA-21` ở `S11` còn biển chữ trắng trước bánh xích. | Khác biệt nhẹ giữa lời mô tả bảng và góc crop thực; trùng bố cục `S03/S10`. | Sửa mô tả `S08` trong `06` khớp đúng cảnh crop khói/cây/phố vỡ; đổi `PL-509` (`S10`) sang cận góc cao cụm nòng & sườn tháp (`0.30..0.96`, tối `-10%`); đổi `S11` sang `VA-15` sạch biển chữ. **Phúc kiểm Vòng 2: Verified đạt 100%.** | Không có. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui cấu trúc Tầng 1–5 (`ERR-01..ERR-05` đã được xử lý trực tiếp tại `VP-041_en` & `short/en/06_VISUAL_STORYBOARD.md`, chạy sạch `vidkit video-timeline` `0` issues, `video-build --lint-only` `exit 0`, xuất lại `S01, S02, S04, S06, S10, S11_preview.jpg`, tái tạo `06_VISUAL_STORYBOARD_review.html` `11/11` khung và phúc kiểm độc lập Vòng 2 xác nhận **`0` lỗi mở**).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / `Narrative Engine` / `Mandatory Counter-Evidence` / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `info-card` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Hoàn thành phản biện độc lập Vòng 1 & phúc kiểm độc lập Vòng 2 tách biệt khỏi phiên viết/dàn trang; 5 vai dẫn đủ Beat/Shot/Claim/Asset + đầu ra thật của `check_narration.py`, `craft_signals.py`, `check_stock.py`, `vidkit video-timeline`, `video-build --lint-only` và kiểm mắt `11/11` ảnh `preview/`.
- [x] `[QG7-CRIT-2]`: Lời thoại thật `12/12` MP3 (`47.28 s`) & storyboard `58.80 s` đáp ứng trọn lời hứa packaging `M50 Ontos` đã khóa tại `HG-1`; `AA-01..24` (`D-160`) khớp `100%`, `0` khoảng trống hiểu mức `High`.
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Ghi đủ `ERR-01..ERR-05` theo bảng 6+ trường; `100%` lỗi (`2 Major`, `3 Minor`) đã chuyển `🟢 Đã sửa` và được phúc kiểm độc lập xác nhận (`0` lỗi mở).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..04]`, `[BAN-01]`, `[BAN-06]`; `0` `"The Thing"` / `"tiny tank"`; `0` `T7`; `100%` tài sản `PD / CC BY / CC BY-SA` khớp tên tác giả (`Z3144228`, `J. Schierbecker`, `USMC Archives`, `U.S. Army / NARA / DoD`).
- [x] `[QG7-CRIT-5]`: Cửa mở `S01` (`VF-11` chạy xích `0.60 s` trước lời) + bản đồ `S06` (`FX-08`, biên giới nét đứt `D-108`, đủ `Hoàng Sa / Trường Sa` `D-147` & `E A S T   S E A`) đọc hiểu mạch lạc khi tắt tiếng; vùng `Related Video` `S11` thoáng sạch.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Gắn kết sử dụng bộ `Episode-Research-Notes.md` công khai của tập `EP-06` tại Tầng 8 (`short/en/publish/Publish-Pack.md`).
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): `N/A — Bản Short 9:16` (`11/11` khung `1080×1920` đã kiểm `preview/`, `vidkit --lint-only` `exit 0`).
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chờ Owner (**Nathan Tran** — `🔴 HG-2`) phê duyệt chính thức Gói Tiền kỳ Bản ngắn `9:16` để mở khóa Tầng 8 dựng bản cuối `.mp4`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng (sau Phúc kiểm Vòng 2):** `🟢 PASS (QG-7)`
- **Ngày ra quyết định:** 2026-12-15

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ Bản ngắn `9:16` (`short/04 v1.1`, `short/en/05 v1.0`, `05b v1.0 12/12`, `06 v1.0`, `06b v1.0`, `VP-041_en`, `11/11` khung [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html)) để mở khóa Tầng 8 dựng bản cuối `.mp4` và trình 🔴 `HG-3`.
- **Ý kiến chỉ đạo của Owner:** Chờ Owner duyệt 🔴 `HG-2`.
- **Ngày duyệt:** —
- **Người duyệt:** Nathan Tran
