# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9` (`08:46` / `526 s` · `54` shot · `23` beat · `95` câu TTS đo thật `442.96 s`). Đối chiếu [`long/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) (`v1.3`, `HG-1 LOCKED`) và toàn bộ ràng buộc ngách `AMN-13`.
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Pre-Production Complete / Audio Measured / Preview-Pilot Built` — giọng đọc AI (`95/95` tệp `T01..T95` `Chuck Miller` `Eleven v4`), nhạc & SFX (`BGM-23..26`, `SFX-51..52`), `54/54` khung xem trước và `3` clip pilot `VP-038` (`135.5 s`) đã được tạo/đo kiểm thực tế; phần dựng ghép đủ `54` shot `1080p` (`8:46`) được bàn giao tới Tầng 8 sau khi Owner phê duyệt 🔴 **`HG-2`**.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Thực thi qua `3` phiên subagent `research` độc lập tách khỏi phiên viết (`33014170` Vai 1+5, `5f8f2e46` Vai 2+3, `7ed77aaa` Vai 4 — đọc trực tiếp toàn bộ hồ sơ + `54/54` khung preview + `VP-038`) và `1` vòng tái kiểm độc lập (`83a3d1a8`) xác nhận `0` lỗi tồn đọng. *Công khai trung thực:* độc lập về ngữ cảnh hội thoại sạch (*context-independent*), cùng họ mô hình nền tảng.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-13 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1, 03 v1.3, 04 v1.3, 05 v1.3, 05b 95/95, 06 v3.1, 06b v2.1` · `LAST_VALIDATED: 2026-12-13`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (Độ dài câu, chuỗi câu đồng độ dài, từ nối công thức, AI opener) | `4 REVIEW (đã giải trình ngữ cảnh)` (`0 FAIL`, `0` câu `>25` từ) | `111 sentences` (`95` câu thoại + `23` tiêu đề beat ngăn câu nối): `Sentence lengths: 10 7 9 10 5 12 9 10 18 11 0 5 6 9 10 8 12 12 0 12 5 13 17 12 10 19 9 13 9 17 14 13 16 15 0 9 12 6 21 0 9 11 10 8 8 7 12 8 13 6 9 14 9 6 7 0 10 16 10 0 4 10 12 16 15 0 16 8 15 11 0 13 15 10 0 8 23 13 6 4 12 10 12 8 10 0 17 23 12 0 10 6 11 11 13 0 10 8 15 15 12 0 16 0 18 7 11 15 8 18 0`. Các cảnh báo `NR-2` (câu `11-12` ở `B03`, `60-61` ở `B12`), `NR-8` (`"it is" x3`), `NR-9` (câu `64`: `"introduction of the"` / tương đương cấu trúc `of the`), và `NR-11` (`M x5` ở vài beat kể) là nhịp nói tự nhiên đã được khóa nguyên audio `Chuck Miller` `95/95` không retime. |
| `craft_signals.py` (`--format long --lang en`) | `1/12 cảnh báo: CR-08 JUSTIFIED` (`CR-01..07, 09..12`: `none`) | `54 shots`. `CR-08` (`VA-08`: `S01,23,25,27,51`; `VA-26`: `S04,05,06,14`; `VA-25`: `S06,10,14`; `VA-50`: `S19,20,52`; `VA-07`: `S23,24,26,27,29,51`) được phân loại **`JUSTIFIED`**: phục vụ cấu trúc 3 hồi có chủ đích (*Opening* $\rightarrow$ *Bàn hồ sơ `K-50M`* $\rightarrow$ *Collection Callback* `B22`). |
| `check_stock.py` (`--lang en`) & `strip_voice_tags.py` | `34 codes, 0 missing` · `0 banned tags` | Tất cả `BGM-23..26` & `SFX-51..52` đã có tệp thật `48 kHz` trong `Docs/Resources/Audio/` + kho fallback hợp lệ. |
| `storyboard_html.py --check-previews` & Kiểm mắt `preview/S01..S54_preview.jpg` | `54/54 shots rendered, 0 missing files` | Kiểm tra trực quan toàn bộ `54/54` khung xem trước + `EP01_moving_preview_3m24_4m37.mp4` + `3` clip `VP-038` (`footage-opening/armor-heavy/sky.mp4`); toàn bộ lỗi nhãn/license/crop/rò mã vòng 1 đã được sửa sạch và phúc kiểm bởi subagent `83a3d1a8`. |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP` — Bắt buộc dẫn mã Beat / Shot / Claim / Asset)

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` & Nhãn hình `06` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):**
  - Toàn bộ `F-01..F-15`, `I-01`, `H-01` và `[G-1..4]` khớp chứng cứ sơ cấp/thứ cấp tại [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md): `ARPA 1962` `5 ft / 90 lb` (`B02`, `F-01`), mẫu `21/30` *First Cavalry* (`B03`, `F-04`) giữ đúng phạm vi một nhóm phỏng vấn, `SKS` vs `AK-47` (`B04–B05`, `F-06`, `[G-1]`), `M79` `1960s` & `M60`/`RPD` (`B06–B07`, `F-07..08`), `M18A1 Claymore` & số liệu `CMH` về mìn (`B09`, `F-11`, phi thao tác `0` hướng dẫn), phả hệ `K-50M` (`B10–B12`, `F-05`, `1941 PPSh-41` -> `PRC Type 50` -> `1962 Z1` + `MAT-49` + `[G-3]`), `M48` `1965` / `M113 ACAV` theo kinh nghiệm VNCH / `PT-76 & T-54` (`B13`, `F-12`), `B40`/`B41` Quảng Trị `1972` & `M72` Tây Nguyên `1972` (`B14–B15`, `F-09..10`), `105mm M102` `1966`, `M107` Biên Hòa `1969` & `130mm M-46` (`B16–B18`, `F-13..14`, `[G-4]` không hiển thị thông số tầm bắn), và `H-21` `1961` / `UH-1` / `Cobra` `1967` / `B-52` `1965` / `SAM-2` (`B19–B21`, `F-15`).
  - Lỗi vòng 1 `[RED-04]` (dán nhãn `T1` chiến dịch sớm hơn năm chụp trên `VA-02`, `VA-03`, `VA-16`, `VA-17`, `VA-12`, `VA-20`; ghi sai `VA-04` thành `"Bình Định 1966"`, `VA-11` thành `"NARA"`, `VA-48` thành `"USAF"`, `VF-07b` thành `"ARVN Origin"`; năm suy diễn `"1957"`/`"1945"` ở `S06/S12/S14`) đã được sửa hoàn toàn thành `[T2-ILLUSTRATIVE]` và đúng cơ quan/niên đại trên `06`, `preview/`, và `VP-038`.
- **Kiểm tra `[RED-03]`, Giới hạn Nguồn & `Niche-Adaptive Storytelling Fuel (SF-n)`:** Kịch bản và nhãn đồ họa giữ `0` khẳng định sai niên đại/thành tích, giữ `0` bảng so số liệu `H-01` trên `S49` (`H-01` chuyển trọn vẹn vào `Episode-Research-Notes.md`), và không chèn trích dẫn tâm lý giả.
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias`:** Toàn tập sử dụng các cụm quy gán nói ngắn tự nhiên (*"a congressional inquiry"*, *"American researchers"*, *"Available records"*, *"Vietnamese military records"*) và không chứa thuật ngữ nội bộ `F-nn`/`VA-nn`/`VF-nn` trong thoại hay trên frame người xem.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging $\rightarrow$ Mở đầu (`B01` / `S01–S04`):** Mở lạnh trong `19 s` đi thẳng qua 3 thế hệ đối lập (*PPSh-41* `VA-08` $\rightarrow$ *B-52D* `VF-04` $\rightarrow$ rotor *UH-1* `VF-05b` $\rightarrow$ tủ súng `VA-26`), đáp ứng trọn vẹn lời hứa tiêu đề *Weapons of the Vietnam War Explained* và mở vòng lặp `[OPEN-Q1]` trước khi vào súng bộ binh.
- **Tiến triển và payoff:** Tập chuyển nhịp liên tục qua 4 động cơ khác nhau thay vì lặp danh mục: tương phản vật liệu (`B02–B05`), cú lừa thị giác `M79` + phá vỡ ngăn nắp qua `VA-50` + hạ trầm `B09`, micro-story bàn điều tra `K-50M` (`B10–B12`), bước nhảy quy mô thép & lao động Biên Hòa (`B13–B18`), mở rộng bầu trời + cầu nhạc `8.9 s` (`B19–B21`), và hồi ứng `VA-50` (`B22`, `[PAYOFF-Q1]`).
- **Giọng kể và nhịp:** Ngữ điệu tự nhiên, trò chuyện, hóm hỉnh đúng chỗ (`M79` `B06`, *"family tree"* `B11`) rồi lặng nghiêm trang ở `B09` và `B17`.
- **Phúc kiểm Giả định Khán giả & Chứng cứ (`AA-01..AA-24`, [D-160](../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)):** Đã khớp `1:1` mọi cửa sổ `8:46` (`526 s`), `95/95` câu TTS đo thật (`442.96 s`, `1,164` từ) trên `04 v1.3`, `05 v1.3`, `05b`, `06b v2.1`, `06 v3.1` (`AA-22/23` `0` sai lệch), đã bỏ lời hứa ảnh nhân danh `Lê Văn Ninh` (`AA-07` `B14`) và tách sạch `10 s Selected Sources` $\rightarrow$ `15 s End Screen` (`S53–S54`, `AA-24`) chừa trống vùng đáy `y=0.89` cho phụ đề `T95`.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp với `03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Giữ vững bản sắc *Illustrated Military Field Guide* & bảng màu *Battlefield Bronze* / *Historical Editorial Cinema* (`VP-037`), thực thi đủ 3 trường đoạn đinh (*Kinetic Opening*, *K-50M Layered Desk*, *War in the Sky*), đồng thời nâng tầm bằng `13` đoạn phim lịch sử `VF-02..VF-13` (`D-216`).
- **Âm thanh và khoảng lặng:** Đã thay bộ nhạc tài liệu buồn cũ bằng `4` bản nhạc + `2` SFX `48 kHz` hoàn chỉnh (`BGM-23..26`, `SFX-51..52`), giữ khoảng thở có lý do ở `B04` (`0.8 s`), `B08` (`0.8 s + 0.94 s`), `B10` (`0.8 s`), `B17` (`1.5 s + 2.92 s`), `B21` (`8.9 s`), `B22` (`3.72 s`), và đã nâng mix nhạc (`-12` đến `-20 dB` dưới VO) theo đúng kiểm nghe của Owner.
- **Bàn giao CTA / Màn hình kết:** `S53` giữ chuẩn nguồn công khai; `S54` ghép mượt `T95` outro (`9.68 s`, Phương án 2) với không gian phải sạch cho thẻ YouTube & nút Subscribe (`0` chữ *"coming soon"*).

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `preview/S01..S54_preview.jpg` (4 tiêu chí `F-1..F-4`) & `Platform Readiness`:**
  - Tất cả `10` clip SD/4:3 (`VF-02, 04, 04b, 07, 07b, 08, 08b, 10, 11, 12, 13`) và ảnh hẹp `VA-07` (`1066×323`) đều áp dụng `"fit": "contain"` trên nền tối lưới hoặc giấy editorial `VP-037`, không phóng vỡ pixel.
  - Các lỗi vòng 1 trên frame xem trước — `S27/S29` dính phụ đề burn-in, `S27/S28/S53` lộ hình `VA-41` (`STOCK CATCH / SELECTOR`), `S40` cắt mất đầu người thợ trên `VA-23`, `S49` chồng chữ nguồn lên thanh tiêu đề, `S54` đè credit vào vùng phụ đề đáy `y=0.89`, và `S03` sót chữ `VF-05b` trên `opening-title.png` — **toàn bộ đã được sửa và kiểm mắt lại 100%**.
- **Kiểm tra tắt tiếng:** Bàn hồ sơ `S23–S28`, đối chiếu vật liệu `S06` (`M14` vs `M16`), cú lừa báng gỗ `M79` (`S15`), sự hỗn độn của `VA-50` (`S19–S20`), thước phim sình lầy `M113` (`S31`), sự chênh lệch kích thước con người bên nòng pháo `S39–S40`, và đối xứng trời–đất `S47–S49` truyền đạt rõ khi tắt tiếng.
- **Các hạng mục bàn giao `chờ dựng` cho Tầng 8:**
  1. Dựng đủ timeline `54` shot (`8:46` / `526 s`, `1920×1080`) bằng Vidkit từ `95/95` tệp thoại đo thật `T01..T95` + `BGM-23..26` / `SFX-51..52` + `13` clip `VF-02..13` (`contain`, âm gốc tắt `100%`).
  2. Kiểm định xuất bản cuối (`video-review`, `-14.0 LUFS ± 1.0`, `True Peak <= -1.0 dBTP`, chữ & phụ đề Phương án A ở `y=0.89` đọc rõ trên điện thoại) trước 🔴 **`HG-3`**.

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`, `0` `T7`) & Pháp lý Bản quyền:**
  - `VA-01` (quân nhân vệ sinh M14 tháo rời) đã bị **`EXCLUDED`** theo `[BAN-06]` / `02_EVIDENCE_RULES.md` §3.1 khỏi `MANIFEST.md`, `02`, `04`, `05`, `06`, `VP-038` và `S07/S10` (thay bằng `VA-02` & `VA-25`).
  - `0` hình thương tích (`BAN-01`), `0` zoom vào chỉ dẫn sử dụng (`VA-41` `STOCK CATCH/SELECTOR`, `VA-31` tem Phần Lan), `0` sách bản quyền `DK/Osprey`, `0` clip chưa xin phép (`LoC RVN`, `TTU`, `Viện Phim VN` giữ loại trừ hoàn toàn theo `D-216`).
  - Toàn bộ tác giả `CC BY` / `CC BY-SA` (`NARA 127-R-4819 CC BY 3.0`, `Rama CC BY-SA 3.0 fr`, `Armémuseum CC BY-SA 4.0`, `Joe Loong CC BY-SA 2.0`, `User:Nemo5576 CC BY-SA 4.0`, `Joshbaumgartner CC BY-SA 4.0`, `kitmasterbloke CC BY 2.0`, `Atirador CC BY-SA 3.0`, `Bukvoed CC BY 3.0`, `Z3144228 CC BY-SA 4.0`, `M J Richardson CC BY-SA 2.0`) và `CC0` (`501ghost`, `ZiaLater`, `Gary Todd`, `Balon Greyjoy`) được ghi đúng điều kiện giấy phép trên cả khung hình lẫn [`long/en/publish/Episode-Research-Notes.md`](en/publish/Episode-Research-Notes.md).
- **Minh bạch AI, Truy vết `Research Notes` & Chống lỗi *Inauthentic / Repetitious Content*:**
  - `long/en/publish/Episode-Research-Notes.md` đã điền hoàn chỉnh bằng tiếng Anh (không còn placeholder `[...]`), gồm thư mục sơ/thứ cấp, bảng ánh xạ claim theo timecode `00:20–08:30`, giới hạn `H-01` & `G-1..4`, danh sách đầy đủ quyền `13` clip + ảnh `VA-*`, và khai báo minh bạch giọng đọc AI (`ElevenLabs Chuck Miller`), nhạc/SFX AI và texture đồ họa nền editorial (`Illustrative AI texture`).
  - Toàn bộ chuỗi `54` shot sử dụng linh hoạt `4` lớp hình (`Historical Footage`, `Archival Photography`, `Historical Editorial UI`, `Technical Presentation`) thay vì lặp hộp chữ slideshow.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | `S12` (`VA-28`) | Vai 5 | `Critical` | Khung `S12_preview.jpg` ghi sai giấy phép `"Public Domain Record"` thay vì `CC BY-SA 3.0 fr` (`Rama`) và kèm năm `"1945"` chưa kiểm cùng `[F-06]`. | Vi phạm điều kiện ghi công `CC BY-SA 3.0 fr` bắt buộc của tác giả `Rama`. | Sửa nhãn `S12` trong `06` & `S12_preview.jpg` thành `Photo: Rama · CC BY-SA 3.0 fr` và `"SKS · Soviet-Designed Carbine"`. | Tốn thêm chữ credit nhỏ ở góc trên trái. | `🟢 Đã sửa` |
| `ERR-02` | `VA-01` (`MANIFEST:12`, `02`, `04`, `05`, `06`, `S07/S10`) | Vai 5 | `Critical` | Ảnh `VA-01` thực tế chụp quân nhân cởi trần vệ sinh khung khóa nòng/nòng M14 tháo rời, vi phạm `[BAN-06]` / `02_EVIDENCE_RULES.md` §3.1. | Trưng bày súng tháo rời ngay ở phút đầu trái quy chuẩn an toàn kênh. | Chuyển `VA-01` sang `EXCLUDED ([BAN-06])` (`33/7/6 = 46`), thay bằng `VA-02` (`S07`) và `VA-25` (`S10`). | Không dùng ảnh chiến trường Củ Chi 1966 cho M14; bù bằng hiện vật Armémuseum chuẩn xác hơn. | `🟢 Đã sửa` |
| `ERR-03` | `S07, S08, S11, S16, S30, S31, S36, S44, S47`, `S06/S12/S14`, `VP-038` | Vai 1 & 5 | `Critical` | Dán nhãn `T1` chiến dịch sớm hơn năm chụp (`VA-02, 03, 16, 17, 12, 20`); ghi sai `"Bình Định 1966"` (`VA-04` là `1968`), `"NARA"` (`VA-11` là `USAHEC`), `"USAF"` (`VA-48` là `U.S. Army Signal Corps`), `"ARVN Origin"` (`VF-07b` là `U.S. 9th Div`), và ghi năm `"1957"`/`"1945"` chưa nguồn hóa. | Sai `[RED-04]` về tính trung thực niên đại ảnh và cơ quan lưu trữ. | Gắn `[T2-ILLUSTRATIVE]` & năm chụp thật cho toàn bộ ảnh minh họa chéo thời kỳ, sửa nhãn ở `06`, `preview/` và dựng lại `VP-038` (bổ sung `VA-17` ở `S31b`). | Phải đọc nhãn `Illustrative Photo` dài hơn ~3 từ ở vài góc ảnh. | `🟢 Đã sửa` |
| `ERR-04` | `Episode-Research-Notes.md`, `S53`, `S54`, `S27`, `S28`, `S29`, `S03` | Vai 4 & 5 | `Critical` | `Episode-Research-Notes.md` còn nguyên khung `[...]`; `S27/S29` dính phụ đề burn-in; `S27/S28/S53` lộ hình `VA-41` (`STOCK CATCH/SELECTOR`); `S53` thiếu ghi công `127-R-4819 CC BY 3.0` & `CC`; `S54` đặt credit đáy đụng `T95` `y=0.89`; `S03` & `opening-title.png` sót mã `UH-1 (VF-05b)`. | Thiếu hồ sơ công khai, lộ thao tác `[BAN-06]`, thiếu credit `CC BY 3.0` và đụng phụ đề. | Viết trọn `Episode-Research-Notes.md`; làm sạch `opening-title.png`, `S03/S27/S28/S29/S53/S54_preview.jpg` & xuất lại `footage-opening.mp4`; giữ `S28` chỉ trích đoạn `67.a`. | Cần render lại `VP-038` clip mở đầu (~60 s). | `🟢 Đã sửa` |
| `ERR-05` | `04`, `05`, `05b`, `06b`, `06` (`AA-22/23`, `§2`) | Vai 2 & 3 | `Major` | `05` & `05b` giữ cửa sổ `9:53` (`94/94`) thay vì `8:46` (`95/95`); `04` thiếu liệt kê `VF-04/05b/05/02/08b`; `06b` ghi `-13 dB` thay vì `-12 dB` (`VP-038` `BGM-25`) và còn chữ `"cần tạo mới"`. | Bất nhất tài liệu trước khi khóa `HG-2` (`AA-22/23`). | Đồng bộ `1:1` toàn bộ `23` beat `8:46 / 526 s`, `95/95 / 442.96 s / 1,164 từ`, `/IPA/` đầy đủ và thông số mix `-12..-20 dB`. | Mất 1 lượt rà chéo 5 file. | `🟢 Đã sửa` |
| `ERR-06` | `06_VISUAL_STORYBOARD.md`, `preview/S01..S54`, `S40`, `S49` | Vai 1, 4 & 5 | `Major` | Rò mã `[F-01..15]`, `[G-1]`, `[U-01]`, `[I-01]`, `[BAN-06]`, `VF-nn` trên văn bản màn hình `06` & `preview/`; `S40` cắt mất đầu người thợ `VA-23`; `S49` chồng chữ vào `source-tag`; `S22` màn tối mờ 12s. | Mã nội bộ gây nhiễu người xem, mất mặt nhân vật và lỗi layout `S49`. | Gỡ sạch mã nội bộ khỏi màn hình & preview, chỉnh khung `S40` thấy trọn đầu/mũ, hạ banner `S49` dưới `source-tag` và dựng lại `VP-038` `footage-sky.mp4`, thiết kế lại `S22`. | Không có đánh đổi xấu; tăng rõ độ sạch điện ảnh. | `🟢 Đã sửa` |
| `ERR-07` | `05b:663`, `06:1,62,163`, `06b:10,39,45`, `04`, `05`, `VP-038/asset-register.md`, `S50_preview` | Thẩm định viên tái kiểm (`83a3d1a8`) | `Minor` | `5` chi tiết dọn dẹp nhỏ phát hiện ở vòng tái kiểm (nhãn phiên bản `v3.0->v3.1`, ô bảng `BGM-23` `-14->-13`, `S21` `-28->-20`, `VA-25/27` `CC BY-SA 4.0` trong `asset-register`, text inset `S50` sát lề). | Không ảnh hưởng pháp lý hay khung hình phát chính nhưng làm giảm độ đồng nhất hồ sơ. | Chỉnh sạch trực tiếp cả `5` mục và xuất lại `S50_preview.jpg`. | Không đáng kể. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui hệ thống mới (Đợt bổ sung footage `D-216` từ `QG-6` về `QG-2` đã đóng xong tại `02 v2.1`; mọi khuyết tật `ERR-01..ERR-07` của vòng `QG-7` đã được sửa trực tiếp tại Tầng 2/4/5/6, dựng lại pilot `VP-038` & `54/54` khung preview và **phúc kiểm độc lập đạt `100%`**).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / `Narrative Engine` / `Mandatory Counter-Evidence` / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `info-card` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã chạy phản biện qua `3` phiên subagent độc lập về ngữ cảnh (`33014170`, `5f8f2e46`, `7ed77aaa`) + `1` phiên tái kiểm (`83a3d1a8`), công khai rõ giới hạn cùng mô hình nền tảng; cả 5 vai dẫn đủ mã Beat/Shot/Claim/Asset và kết quả công cụ cơ học (`check_narration.py`, `craft_signals.py`, `check_stock.py`, `strip_voice_tags.py`, `storyboard_html.py`).
- [x] `[QG7-CRIT-2]`: Kịch bản `05 v1.3` và storyboard `06 v3.1` khớp Packaging đã khóa (`HG-1` `SRC-586`), thực hiện đủ `AA-01..AA-24` với `0` sai lệch thời lượng `8:46` (`95/95` take TTS đo thật `442.96 s`), đã loại ảnh nhân danh `Lê Văn Ninh` ở `B14` và bảo toàn mạch mở–đỉnh–kết.
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Đã ghi đủ `ERR-01..ERR-07` theo bảng 6+ trường kèm mức độ; `100%` lỗi `Critical`, `Major` và `Minor` đã chuyển sang `🟢 Đã sửa` và được phúc kiểm lại bởi subagent `83a3d1a8` (`0` lỗi mở).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-*]` / `[BAN-*]`; đã loại `VA-01` (`[BAN-06]`), gắn `[T2-ILLUSTRATIVE]` & sửa niên đại/cơ quan (`[RED-04]`), giữ `0` `T7`, `0` thao tác/zoom controls (`VA-41` `STOCK CATCH/SELECTOR`), và xác thực quyền `PD/CC0/CC BY/CC BY-SA` cho `100%` ảnh, `13` clip `VF-02..13` và nhạc/SFX `48 kHz`.
- [x] `[QG7-CRIT-5]`: Kiểm khả năng hiểu khi tắt tiếng trên `54/54` khung xem trước, không có thẻ slideshow lặp thoại, giữ vùng an toàn `End Screen` `S54` (`credit` nâng lên `y<=0.72` tránh `y=0.89`) và khai báo rõ AI ở `S53`, `S54` & `Episode-Research-Notes.md`.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): [`long/en/publish/Episode-Research-Notes.md`](en/publish/Episode-Research-Notes.md) đã hoàn chỉnh bằng tiếng Anh với nguồn sơ/thứ cấp, claim-to-source timecode `00:20–08:30`, giới hạn `H-01` & `Gap 1..4`, danh sách bản quyền đầy đủ và khai báo AI.
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): Đã kiểm cả `EP01_moving_preview_3m24_4m37.mp4` (`73.00 s`) lẫn `3` clip pilot `VP-038` (`footage-opening.mp4` `19.0 s`, `footage-armor-heavy.mp4` `48.0 s`, `footage-sky.mp4` `68.5 s`; `-14.6..-15.1 LUFS`, Peak `<= -1.8 dBFS`) sau khi sửa xong `S01`, `S03`, `S31b VA-17`, `S44`, `S47b` và `S49`.
- [x] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Đã được Owner (**Nathan Tran** — `🔴 HG-2`) phê duyệt chính thức ngày `2026-12-13` (*"OK duyệt, tiếp đi nào"*), mở khóa Tầng 8 (`validate-production`) dựng bản chính thức `1080p` (`VP-039_en`).

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** `🟢 PASS (QG-7)`
- **Ngày ra quyết định:** 2026-12-13

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt Gói Tiền kỳ hoàn chỉnh (`04 v1.3`, `05 v1.3`, `05b 95/95`, `06 v3.1`, `06b v2.1`, `Episode-Research-Notes.md`, `54/54` khung HTML & `VP-038` clip thử nghiệm) để mở khóa Tầng 8 (`validate-production`: dựng trọn bộ `54` shot `1080p` `8:46` và trình kiểm tra phone 🔴 `HG-3`).
- **Ý kiến chỉ đạo của Owner:** *"OK duyệt, tiếp đi nào"* (mở khóa Tầng 8 dựng bản đầy đủ `VP-039_en`, giữ phụ đề Phương án A và các điều chỉnh đã chốt).
- **Ngày duyệt:** 2026-12-13
- **Người duyệt:** Nathan Tran
