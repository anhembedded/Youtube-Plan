# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Bản ngắn 9:16)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(phễu cho bản dài `The Helicopters of the Vietnam War Explained`, slug `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (`60–130 s` theo khung chuẩn, mục tiêu tập `56 s` trong dải `50–60 s`). Đối chiếu [`short/03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) (`v1.3`), [`short/04_STORY_ARCHITECTURE.md`](04_STORY_ARCHITECTURE.md) (`v1.1`), [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) (`v1.1`), [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`v1.0`) và Luật Ngách [`rules/00..03`](../../../rules/).
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (chưa thu/sinh giọng thật `Chuck Miller` & chưa dựng bản xuất bản; các thông số phụ thuộc tệp giọng hoặc bản dựng cuối được ghi rõ `chờ giọng` / `chờ dựng`, không tính thành lỗi `QG-7`).
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Thực hiện trong **phiên đánh giá tách biệt ngữ cảnh trên cùng mô hình ngôn ngữ** với phiên biên soạn kịch bản và phân cảnh; chỉ đọc gói hồ sơ, bảng kiểm và trực quan hóa 10 khung xem trước; không chỉnh sửa bất kỳ tệp nào thuộc Tầng 1–6 hay `TRACKING.md`.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia`)
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, short/03 v1.3, short/04 v1.1, short/en/05+05b v1.1, short/06 v1.5, short/06b v1.1` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 REVISE <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

> **Kết luận tóm tắt (`L3` đánh giá biên tập định tính, `Idea Stage`):** Gói nội dung gốc (`01`–`05b`) rất chắc tay: `7` câu thoại `T01..T07` (`101` từ) đạt `100%` độ chuẩn sử liệu (`F-01..F-03`, `I-01`), giữ đúng giọng *Observation-led Discovery* trên `Profile A`, sạch `check_narration.py` (`0 REVIEW`) và `strip_voice_tags.py` (`0` lỗi). Tuy nhiên, bước kiểm tra trực tiếp `10` khung xem trước `preview/S01..S10_preview.jpg` và đối chiếu `06`/`06b` phát hiện **`4` lỗi `Major`** (thiếu dòng ghi công bắt buộc `CC BY 3.0` `127-R-4819` trên `S10` dùng `VF-01`; rò rỉ mã nội bộ `VA-01` lên khung hình `S04` kèm lỗi hộp `PRIMARY RECORD` đè chữ `SAIGON HARBOR · DEC 1961`; đưa `VF-03` Huey vào nền `S06` khi lời thoại `T04` vẫn đang kể về `H-21` động cơ piston; và crop dọc giữa khung `720×480` SD ở `S07` trái quy chuẩn `fit: "contain"` / `1080 px` bề ngang) cùng **`3` lỗi `Minor`**. Toàn bộ `4` lỗi `Major` nằm ở Tầng 6 (`06`/`06b` + khung preview), **không cần quay lui Tầng 1–5**; cần chỉnh tại Tầng 6 và phúc kiểm trước khi mở `🔴 HG-2`.

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (Độ dài câu, chuỗi đồng độ dài, mẫu câu công thức) | `0 REVIEW` (`11/11 PASS`) | `14` phân đoạn (`7` câu thực): `Sentence lengths: 13 0 15 0 12 0 15 0 17 0 15 0 14 0` · `Rhythm buckets: M(13) S(0) M(15) S(0) M(12) S(0) M(15) S(0) L(17) S(0) M(15) S(0) M(14) S(0)`. Không quá 3 câu cùng nhóm liên tiếp, `0` câu vượt 18 từ. |
| `strip_voice_tags.py --markdown --check` (`05b`) | `Exit 0` (`0` tag cấm) | `removed 0 tag(s): none; characters 9312 -> 9312`. Toàn bộ `7` thẻ diễn xuất `§4` (`lightly amused`, `storytelling`, `observant`, `conversational`, `engaging`, `matter-of-fact`, `warmly`) nằm trong `--allow` và khớp từng chữ với `§3b` (`T01..T07`) sau khi bỏ tag. |
| `craft_signals.py` (`short`, `en`) | `2` cảnh báo (`CR-01`, `CR-08`) · `CR-02..07, 09..12` = `none` | **`CR-01` (`S01–S10` `wide`) -> `JUSTIFIED`:** Khung dọc `9:16` (`1080×1920`, vùng an toàn `x <= 918, y: 238..1340`) cần bề ngang `1080 px` (`WS`) để giữ trọn hai đầu cánh quạt trực thăng (`VA-32`, `VA-01`, `VF-04`, `VA-29`) theo `BP-05`, đồng thời đổi qua 6 bố cục chức năng. **`CR-08` -> Tách 2 phần:** `VA-32` (`S01–S03`) **`JUSTIFIED`** (một Master Frame liên tục cho *Spatial Reveal* trong `B01` theo `03` Module 2 & `03_STYLE_GUIDE.md` §1.4); ngược lại **`VF-07` (`S01, S02, S03, S05, S08`) -> `PROBLEM` (`Minor`, `ERR-05`)** vì bảng `06` ghi nền video `VF-07` nhưng 5 khung preview thực tế dùng nền tối phẳng `#0E1217` chuẩn `BP-05`. |
| `storyboard_html.py --check-previews` & Soi mắt 10 khung `preview/` | `10/10` khung có mặt (`0` thiếu tệp) | Đã mở kiểm trực tiếp `S01_preview.jpg`..`S10_preview.jpg`: phát hiện `ERR-01` (`S10`), `ERR-02` (`S04`), `ERR-03` (`S06`), `ERR-04` (`S07`), `ERR-05` (`S05`/`S01–03`), `ERR-06` (`S09`). |
| `check_stock.py` (`short`, `en`) | `Exit 0` (`4` mã trong kho, `0` thiếu) | `BGM-23`, `SFX-04`, `SFX-48`, `SFX-51` đều tồn tại trong kho âm thanh dùng chung (`Docs/Resources/Audio/`). |

### Bảng Kiểm Thủ công Ngôn ngữ Điện ảnh (`M-1` đến `M-6`, `cinematic-craft-lens.md`)

| Mã | Hạng mục kiểm thủ công | Bằng chứng đọc trực tiếp từ gói hồ sơ & khung xem trước |
| :---: | :--- | :--- |
| **`M-1`** | Dẫn motif xuyên chuỗi & nâng tầng ý nghĩa | Hình dáng cong hai cánh quạt `H-21` đi từ tò mò trực giác (`VA-32` `S01–03`) $\rightarrow$ chỉ rõ cấu trúc 2 rotor (`VA-01` `S05`) $\rightarrow$ khép mốc rút lui `1964` (`VA-01` `S08`), tăng dần ý nghĩa thay vì lặp vô hồn. |
| **`M-2`** | Cỡ cảnh, bố cục & cắt dựng phục vụ từng Beat | Tách rõ `6` nhiệm vụ hình: *Spatial Reveal* (`S01–03`), bản đồ *Progressive Reveal* (`S04`), chỉ dẫn bộ phận (`S05`), chữ nổi (`S06`), phim tư liệu (`S07`), callback/teaser/end card (`S08–10`). Tuy nhiên `S06` (nền `VF-03` Huey lộ sớm) và `S07` (crop dọc vỡ nét) làm giảm chức năng từng nhịp (`ERR-03`, `ERR-04`). |
| **`M-3`** | Kết nối cắt–âm thanh & nhãn xuất xứ xuyên cắt | `BGM-23` giữ một mạch tò mò, không chèn SFX phản xạ (`SFX-51` đã bỏ). Nhãn nguồn tách `Feb 1963` (`VA-32`/`VA-01`) khỏi `Dec 1961` (`S04`) và `June 1964` (`S08`), nhưng `S04` rò mã nội bộ `VA-01` (`ERR-02`), `S06` ghép `HQ USMC` với nền `DASPO` Huey (`ERR-03`), và `S10` bỏ sót ghi công `CC BY 3.0` `127-R-4819` (`ERR-01`). Đồng bộ cắt–tiếng thật ghi `chờ dựng` / `chờ giọng`. |
| **`M-4`** | Mở đầu, payoff trung tâm & đoạn kết | `S01–03` trả lời ngay tựa *Before the Huey: Vietnam's Flying Banana*; `S06–08` khép lý do giới hạn piston & mốc `6/1964`; `S09–10` dẫn sang `The Helicopters of the Vietnam War Explained` (chỉnh chữ `Watch Full Collection` sớm ở `S09`, `ERR-06`). |
| **`M-5`** | Shot đầu tiên (`S01`) tự hiểu khi tắt tiếng | `S01_preview.jpg` hiển thị rõ chiếc `H-21` thân cong bay trên sông kèm `VIETNAM · 1961–1964`, `ARCHIVAL PHOTO · U.S. ARMY (FEB 1963)` và tựa `Flying Banana / H-21C Shawnee · Twin-Rotor Transport` — hiểu ngay không cần tiếng. |
| **`M-6`** | Ánh sáng & bảng màu theo chuẩn ngách `AMN-13` | Nền `#0E1217`, chữ `#F4F1EA`, nhấn vàng đồng `#D4A34E` / `#DDA950`, cảnh báo san hô `#D94B34`, tô phụ đề `#D98852`, không hộp giấy kem (`0` thẻ `#E0D8C6` theo `BP-05`). |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu 100% `05_SCRIPT.md` (`T01..T07`) & Nhãn hình `06` với `02_SOURCE_DOSSIER.md` (`F-01..F-03`, `I-01`):**
  - `B01/T01` (*"Meet the Flying Banana, an early American troop transport in the Vietnam War"*, `[F-01]`): Khớp `F-01` (`SRC-563` ch. I, tr. `13–14, 270`: `8th` & `57th Transportation Companies` đưa `H-21C Shawnee` tới Sài Gòn `11/12/1961`, chở `20` lính; biệt danh *"Flying Banana"* xác nhận qua `VA-01`).
  - `B02/T02–T03` (*"In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. Look at that curved body, with one huge rotor at each end."*, `[F-01]`): Khớp chính xác mốc `12/1961`, địa điểm Sài Gòn, `2` đại đội Lục quân Mỹ và cấu trúc 2 cánh quạt song song quan sát trực tiếp trên `VA-32`/`VA-01`.
  - `B03/T04–T05` (*"Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat. The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions."*, `[F-01, F-02, F-03]`): Khớp `F-02` (`SRC-592` tr. `28–34`: `H-21` hụt công suất nặng trong nóng ẩm Việt Nam) và `F-03` (`SRC-604` tr. `68`: tua-bin khí trên `UH-1` đạt tỷ lệ công suất/trọng lượng vượt trội so với piston `~1 hp / 3 lb`). Đặc biệt, lời thoại giữ chuẩn mực nhân quả: **không** đổ lỗi khí hậu làm cong thân `H-21` và **không** khẳng định nóng ẩm là nguyên nhân duy nhất khiến `H-21` rút lui.
  - `B04/T06–T07` (*"By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. The Flying Banana was only the beginning of a very unusual collection of helicopters."*, `[F-01, I-01]`): Khớp `F-01` (`27/6/1964` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam) và `I-01` (sự chuyên môn hóa đa hình dáng). Không nâng hạng `H-01`/`U-01` thành `F`, không dính *Synthetic Event* hay *Reverse-Chronology*.
- **Kiểm tra `[RED-03]`, Giới hạn Nguồn, `[BAN-06]` & `Storytelling Fuel (SF-n)`:**
  - `0` suy diễn tâm lý phi công hay thợ máy (`[RED-03]` sạch; `SF-n` không có trích dẫn nhân chứng ép vào bài cơ chế kỹ thuật).
  - `0` nội dung hướng dẫn tháo lắp, bảo dưỡng, điều khiển bay hay thông số vũ khí (`[BAN-06]` đạt).
  - Tuy nhiên trên **nhãn hình `S04` & `S06`**, `S04_preview.jpg` ghi dòng `(VA-01 archival photo dated Feb 1963 · separate record)` (lọt mã nội bộ `VA-01` theo `CH-9` và đặt nhầm trên bản đồ `S04` thay vì khung `S05`, `ERR-02`), còn `S06_preview.jpg` ghép nhãn `HQ USMC History · Ch. 2 (Video context: DASPO)` trên nền phim `VF-03` (`UH-1` Huey) khi lời `T04` vẫn đang nói về thân `H-21` động cơ piston (`ERR-03`).
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias`:** `T07` (`[I-01]`) đóng vai trò câu chuyển biên tập nhẹ mở sang chuỗi hình ảnh thực tế đã có nguồn (`CH-47`, `AH-1G`, `CH-54`), không lặp cụm rào đón kiểu Wikipedia và không áp đặt nhận định vượt quá `F-01..03`.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging → Mở đầu:** Tựa khóa `Before the Huey: Vietnam's Flying Banana` (`40` ký tự — lưu ý `short/03` ghi nhầm `37` ký tự, `ERR-07`) khớp trực tiếp với giây `0` của `B01/T01` (*"Meet the Flying Banana..."*) và ảnh `VA-32`. Không hứa giải thích *"vì sao thân cong"* rồi đánh tráo câu trả lời bằng thời tiết.
- **Tiến triển & Payoff:** `4` pha (`B01` Shape Hook $\rightarrow$ `B02` 1961 Arrival & Twin Rotors $\rightarrow$ `B03` Heat & Turbine Shift $\rightarrow$ `B04` June 1964 Exit & Wider Fleet $\rightarrow$ `B05` Clean Tail) có cấu trúc một câu chuyện hoàn chỉnh, tự đứng vững độc lập (`D-088`), khép mốc `June 1964` trước khi mới mở teaser sang tập dài (`S09–10`).
- **Giọng kể, Nhịp 3 lớp văn nói (`written` / `spoken` / `narrative voice`) & `AA-22` / `AA-23`:**
  - *Lớp viết:* Ngữ pháp Anh chuẩn xác, sạch lỗi.
  - *Lớp nói:* Rõ chủ thể, tuân thủ *Function-First* (`"an early American troop transport"` trước `"H-twenty-one Shawnees"`), tối đa `2` mốc ngày (`December 1961`, `June 1964`), `0` từ nối công thức, độ dài câu `12–17` từ đạt chuẩn `check_narration.py` (`0 REVIEW`).
  - *Lớp giọng kể:* Giữ đúng sắc thái *Observation-led Discovery* tò mò tự nhiên, nhẹ nhàng, không giảng bài hay giọng quảng cáo (`S09` cần bỏ cụm *Watch Full Collection* sớm để giữ nhịp này đến `S10`, `ERR-06`).
  - *Parity `AA-22` & Quỹ từ `AA-23`:* `7/7` đơn vị đọc `T01..T07` khớp `100%` giữa `05_SCRIPT.md`, `05b §3b` và `05b §4`; `101` từ ở `165 WPM` ước tính `~36.7 s` trong `44 s` VO khả dụng (`56 s` tổng gồm `7 s` `non_vo` + `5 s` đuôi `B05`). *Lưu ý:* Thời lượng thật phụ thuộc take thu âm `Chuck Miller` (`chờ giọng`).
- **Phúc kiểm Giả định Khán giả (`AA-01`..`AA-24`, `D-160`) & `Mandatory Counter-Evidence` (`01` §5):**
  - Hiệu chỉnh đúng theo `International-EN` (`NO PRIOR MODEL`): giải thích biệt danh, vị trí Sài Gòn, vai trò 2 cánh quạt và khác biệt piston/tua-bin mà không ép học thuộc mã biến thể.
  - `Mandatory Counter-Evidence` (`01` §5): trong phạm vi lát cắt `56 s`, bản ngắn giữ trung thực giới hạn chứng cứ (không quy chụp thân cong do khí hậu, tách ngày ảnh `Feb 1963` khỏi sự kiện `Dec 1961`, nêu rõ phạm vi giới hạn trong `Episode-Research-Notes.md`).
  - Kiểm `AA-07` trực tiếp trên `preview/`: `S06_preview.jpg` dùng nền `VF-03` (`UH-1`) cho câu `T04` nói về `H-21` piston là điểm rò rỉ thị giác `AA-07` (`ERR-03`); `S05_preview.jpg` chữ `FRONT ROTOR` / `AFT ROTOR` mờ trên nền trời xám (`ERR-05`). Không còn khoảng trống hiểu ngữ cảnh `High` nào chưa được xử lý ngoại trừ các lỗi đã lập biên bản ở Mục 2.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp với `03_DIRECTOR_BLUEPRINT.md` (`HG-1` Option `3B`):** Giữ đúng trục `[AXIS-MIL]` + neo `[AXIS-HUM]` (`12/1961` Sài Gòn, không bịa nội tâm), bản sắc *Historical Aviation Adventure Documentary*, bảng màu *Battlefield Bronze* / *Strategic Hamlet* sạch bóng thẻ giấy kem (`BP-05`).
- **Điểm cần chấn chỉnh theo tầm nhìn đạo diễn:**
  - `06` §1 (dòng 26) tự cam kết *"S07 Huey xuất hiện đúng T05... Không chèn VF-01 vào câu giới thiệu H-21"*, nhưng `06` §2 (`S06`) lại lót `VF-03` (`UH-1`) làm video nền cho `T04` — làm lộ Huey trước khi lời thoại giới thiệu Huey (`ERR-03`).
  - `06` §2 ghi nền `VF-07` ở `S01–03, S05, S08`, trong khi bản xuất `v1.5` chuyển sang nền tối `#0E1217` chuẩn `BP-05` (`ERR-05`).
- **Âm thanh, khoảng lặng & bàn giao kết:** Một mạch `BGM-23` liền mạch, bỏ `SFX-51` máy móc, tắt tiếng gốc tư liệu, chừa `5 s` đuôi tĩnh ở `S10` để dẫn về bản dài `The Helicopters of the Vietnam War Explained` (không nhồi lời thoại CTA, tuân thủ `D-054` không chèn câu thúc ép bình luận/thích/đăng ký). Lưu ý `06b` dòng 20 cần sửa câu sai sự thật *"`VF-01` không còn dùng"* (`ERR-01`).

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `10/10` khung `preview/S01..S10_preview.jpg` theo `F-1`..`F-4` & `Platform Readiness`:**
  - **`S01_preview.jpg` (`B01/T01`):** *F-1:* Mắt nhìn ngay thân cong `H-21` trên sông (`VA-32`). *F-2:* `Flying Banana` / `H-21C Shawnee · Twin-Rotor Transport` rất nét. *F-3:* Sạch, không đụng mép. *F-4:* **Chênh** (`06` ghi zoom `1.72x`, nền `VF-07` và nhãn `Feb 1, 1963 · U.S. Army`, nhưng frame hiện `1.0x`, nền `#0E1217` và `ARCHIVAL PHOTO · U.S. ARMY (FEB 1963)` -> `ERR-05`).
  - **`S02_preview.jpg` & `S03_preview.jpg` (`B01/T01`):** *F-1..F-3:* Bố cục sạch, an toàn. *F-4:* Cả 3 khung `S01–S03` giống hệt nhau về zoom và tiêu đề (chỉ đổi phụ đề ở dưới) và không có nền `VF-07` như bảng `06` ghi (`ERR-05`).
  - **`S04_preview.jpg` (`B02/T02`):** *F-1:* Thẻ `December 11, 1961` + chấm đỏ `SAIGON PORT`. *F-2:* Đọc rõ. *F-3:* **VA CHẠM TRỰC TIẾP** — viền dưới khung `PRIMARY RECORD / U.S. Army CMH Pub 90-4 · Arrival 1961` cắt đè lên chữ vàng `SAIGON HARBOR · DEC 1961`; kinh tuyến `114°E` bị xén ở mép phải (`114`) và `HOANG SA (PARACELS)` chạm sát vùng rìa phải (`ERR-02`). *F-4:* Bản đồ tối đúng chuẩn *Natural Earth*, nhưng hộp văn bản in mã nội bộ `(VA-01 archival photo dated Feb 1963 · separate record)` (`ERR-02`).
  - **`S05_preview.jpg` (`B02/T03`):** *F-1:* Cặp `H-21` trên sân đỗ `VA-01`. *F-2:* **Độ tương phản thấp** — chữ vàng mảnh `FRONT ROTOR` và `AFT ROTOR` đặt thẳng trên nền trời xám sáng không viền/bóng nền nên khó đọc nhanh trên điện thoại (`ERR-05`), đường chỉ `AFT ROTOR` chạm sát đầu cánh sau gần chiếc thứ hai. *F-3:* Gần dưới `ARCHIVAL PHOTO · NARA CC22653` nhưng chưa đè. *F-4:* Khớp `VA-01`.
  - **`S06_preview.jpg` (`B03/T04`):** *F-1:* Tiêu đề `Heavy Piston Engine` + dòng nghiêng san hô `Struggled in Vietnam's tropical heat & heavy loads`. *F-2:* Nét. *F-3:* Sạch. *F-4:* Nhìn thấy bóng `UH-1` (`VF-03`) làm tối phía sau câu chuyện `H-21` piston, sai cam kết *Huey chỉ xuất hiện từ `T05`/`S07`* (`ERR-03`).
  - **`S07_preview.jpg` (`B03/T05`):** *F-1:* Bóng mờ `UH-1` bay trong bụi ở giữa khung. *F-2:* Chữ `GAS TURBINE ERA` đọc được, đặt trên dải tối. *F-3:* Sạch. *F-4:* **SAI KHUNG `fit: "contain"`** — bảng `06` §2 ghi `VF-03` giữ tỷ lệ nguyên gốc trên nền mờ với chữ đặt dưới khung clip, nhưng `S07_preview.jpg` lại crop dọc giữa khung SD `720×480` kéo full chiều cao `1920 px`, làm hình bị nhòe/vỡ chi tiết nặng và mất bối cảnh hai bên (`ERR-04`).
  - **`S08_preview.jpg` (`B04/T06`):** *F-1:* Hàng `H-21` (`VA-01`) + tiêu đề `H-21 Withdrawn`. *F-2..F-4:* Nét, tương phản cao, tách rạch ròi `ARCHIVAL PHOTO · NARA (FEB 1963)` với `SERVICE TIMELINE · JUNE 1964`, sạch vùng an toàn. **Đạt.**
  - **`S09_preview.jpg` (`B04/T07`):** *F-1:* Bụng rỗng `CH-54` (`VA-29`, `1788×1446` — `READY`) tràn `1080 px` ngang. *F-2..F-3:* Rõ nét, sạch safe zone. *F-4:* Chỉ thể hiện nhịp thứ 3 (`VA-29`) của chuỗi 3 nhịp (`VF-04` -> `VA-12` -> `VA-29`), gắn nhãn `(PD)` và dòng `Watch Full Collection on Where They Stood` sớm trước `S10` (`ERR-06`).
  - **`S10_preview.jpg` (`B05`):** *F-1:* `The Helicopters of the Vietnam War Explained`. *F-2..F-3:* Nét, gọn trong safe zone. *F-4:* Nền `VF-01` làm tối `38%` thiếu nhãn `source-tag` và **thiếu hẳn dòng ghi công bắt buộc `US National Archives · 127-R-4819 (CC BY 3.0)`** ở `Sources:` (`ERR-01`).
- **Kiểm tra tắt tiếng & Safe Zone `9:16`:** Ngoại trừ va chạm `PRIMARY RECORD` / rìa phải `114°E` tại `S04` (`ERR-02`) và độ tương phản nhãn `FRONT/AFT ROTOR` tại `S05` (`ERR-05`), toàn bộ `S01–S03`, `S08–S10` giữ vùng chữ, tựa và phụ đề nằm gọn trên `y ≈ 1340 px` (an toàn cho giao diện Shorts/Reels), và `S01`/`S04`/`S05`/`S08`/`S10` tự hiểu khi tắt tiếng.
- **Các hạng mục chuyển `chờ giọng` / `chờ dựng` sang Tầng 8 (`RULE-07-IDEA-LEVEL`):**
  1. `chờ giọng`: Tốc độ thực của take `Chuck Miller` (`165 WPM` mục tiêu trên `101` từ), phát âm `Saigon` / `Shawnees` / `Huey` / `turbine`, nhịp ngừng tự nhiên giữa `T01..T07` (Tầng 8 thực hiện, bằng chứng là bảng đo take `1x` + nghe thực tế; nếu sai phát âm hoặc gãy nhịp thì gen lại riêng câu lỗi hoặc nới timeline hình).
  2. `chờ dựng`: Khớp điểm cắt (`cut`) theo từ neo của take thật, chuyển động *Spatial Reveal* (`S01–03`), *4-stage Progressive Reveal* (`S04`), *Focus Transfer* (`S05`), 3 nhịp cắt `S09` (`VF-04 -> VA-12 -> VA-29`), chính tả chuẩn trên phụ đề (`timeline.json`), cân âm tổng thể `-14.0 LUFS (±1.0)` / `≤ -1.0 dBTP` + A/B `SFX-04/48` + `audition` `BGM-23`, và kiểm trên điện thoại thật (`HG-3`) (Tầng 8 thực hiện, bằng chứng là `video-check` + nghe/xem bản dựng; lỗi thì chỉnh timeline/mix tại Tầng 8).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`) & Pháp lý Bản quyền:**
  - `VA-32`, `VA-01`, `VA-12`, `VA-29`, `VF-03`, `VF-04`, `VF-07`: `100%` là `T1-ARCHIVE` thuộc `PD-USGov` (`🟢 CLEARED`), `0` `T7`, `0` `T8`, `0` ảnh `VA-08` hay thương tích `[BAN-01]`.
  - **`VF-01` (`S10`):** Thuộc `T1-ARCHIVE` giấy phép **`CC BY 3.0` (`🟢 CLEARED WITH CONDITIONS`)**, bắt buộc ghi công **`US National Archives · 127-R-4819`**. Vì `S10_preview.jpg` đang sử dụng `VF-01` làm nền chuyển động nhưng lại bỏ trống ghi công này trong cả `source-tag` lẫn mục `Sources:` (`ERR-01`), điều kiện cấp phép của `VF-01` hiện **chưa được đáp ứng**.
  - Kho âm thanh (`BGM-23`, `SFX-04`, `SFX-48`, `SFX-51`) sạch `check_stock.py` (`exit 0`).
- **Minh bạch AI, Truy vết `Episode-Research-Notes.md` & Chống lỗi *Inauthentic / Repetitious Content*:**
  - `Episode-Research-Notes.md` đã tách sạch mã nội bộ (`0` mã `SRC-n`/`F-n`/`VA-n` rò rỉ trong tệp publish), dẫn đúng nguồn sơ cấp (`CMH 90-4`, `Marines and Helicopters`, `CMH 90-28`) và có đủ `VA-32`, `VA-01`, `VF-01` (`127-R-4819 CC BY 3.0`), `VF-03`, `VF-04`, `VA-12`, `VA-29`.
  - Ngược lại, **khung hình `S04_preview.jpg`** lại tự làm rò mã nội bộ **`VA-01`** lên màn hình (`CH-9` không đạt, `ERR-02`).
  - Về chống slideshow tĩnh: thiết kế `BP-05` bỏ `100%` thẻ giấy kem, kết hợp *Spatial Reveal* (`S01–03`), bản đồ 4 nhịp (`S04`), phân tích rotor (`S05`), video-bed & phim thật (`S06–07`, `S09–10`), **không** phải chuỗi slide lặp lời thoại; xử lý `ERR-03` và `ERR-04` sẽ bảo đảm mạch phim vừa điện ảnh vừa không vỡ hình.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `B05` / `S10` (`short/06` dòng 44, `S10_preview.jpg`, `06b` dòng 20) | Vai 5 & Vai 1 | **Major** | `S10` dùng clip `VF-01` (`CC BY 3.0`) làm nền nhưng `S10_preview.jpg` không có `source-tag` và bỏ sót dòng ghi công bắt buộc `US National Archives · 127-R-4819 (CC BY 3.0)` (lại ghi `ARC 31818` của `S09`), trong khi `06b` dòng 20 ghi sai rằng `VF-01` không còn dùng. | Vi phạm điều kiện cấp phép `CC BY 3.0` (`CLEARED WITH CONDITIONS`) và trái cam kết ghi công ở `05_SCRIPT.md` `B05` / `MANIFEST.md`. | Bổ sung `US National Archives · 127-R-4819 (CC BY 3.0)` vào thẻ `Sources:` trên `S10` (và/hoặc `source-tag`), cập nhật `06` `S10` và sửa câu sai ở `06b` dòng 20. | Thêm 1 dòng nguồn ngắn ở thẻ cuối `S10`; không ảnh hưởng VO hay thời lượng. | `Open` |
| **`ERR-02`** | `B02` / `S04` (`S04_preview.jpg`) | Vai 4 & Vai 5 | **Major** | (1) Thẻ `FIRST DEPLOYMENT` in nguyên mã nội bộ **`VA-01`** lên màn hình (`(VA-01 archival photo dated Feb 1963 · separate record)`), dù `VA-01` là mã nội bộ cấm lộ (`CH-9`) và ảnh mở `S01–03` thực tế là `VA-32`. (2) Hộp `PRIMARY RECORD` góc trên trái đè cắt trực tiếp lên chữ vàng `SAIGON HARBOR · DEC 1961`, còn `114°E` bị xén và `HOANG SA` sát mép phải (`F-3`). | Lộ ký hiệu nội bộ ra video công khai (`CH-9`), làm bẩn mặt bản đồ và vi phạm kiểm tra không chồng chéo chữ (`F-3`) trên màn hình dọc. | Bỏ mã `VA-01` (sửa thành `Note: archival photos shown are dated Feb 1963` hoặc bỏ ngoặc không cần thiết vì `S01/S05` đã có nhãn ngày riêng); đẩy `SAIGON HARBOR · DEC 1961` xuống dưới hộp `PRIMARY RECORD` (hoặc gộp thành 1 dòng tiêu đề sạch không chồng) và chỉnh nhẹ khung kinh độ để `114°E` / `HOANG SA` lọt vào vùng thoáng. | Phải render lại `S04_preview.jpg` và đoạn bản đồ trong moving preview. | `Open` |
| **`ERR-03`** | `B03` / `S06` (`short/06` dòng 40 & 84, `S06_preview.jpg`) | Vai 1, Vai 2 & Vai 3 | **Major** | `04` (`B03`), `05` (`B03`) và chính `06` §1 dòng 26 quy định giữ nhận diện `H-21` ở nửa đầu `B03` (`T04` động cơ piston) và chỉ đưa `Huey` (`VF-03`) vào từ `T05` (`S07`). Nhưng `06` `S06` và `S06_preview.jpg` lại đặt `VF-03` (`UH-1` Lai Khê) làm nền cho `T04` (còn `06` §3.2 lại ghi nhầm thành `VF-07`). | Hình bóng `UH-1 Huey` hiện lộ phía sau câu chữ nói về động cơ piston yếu của `H-21` (`AA-07`), phá bất ngờ của cú chuyển sang Huey ở `S07` và mâu thuẫn nội bộ bảng `06`. | Đổi nền `S06` (`T04`) về ảnh `H-21` (`VA-01` hoặc `VA-32` làm tối/trình bày theo chữ nổi `D-217`, hoặc nền kết cấu tối trung tính không có bóng `UH-1`), giữ `VF-03` xuất hiện đúng nhịp tại `S07` (`T05`), và sửa mục `06` §3.2 cho khớp. | Giảm 1 đoạn video chuyển động ở `S06`, đổi lại giữ trọn mạch thị giác `H-21` -> `Huey` không gây nhầm mẫu máy bay. | `Open` |
| **`ERR-04`** | `B03` / `S07` (`short/06` dòng 19 & 41, `S07_preview.jpg`) | Vai 4 | **Major** | `Channel/Editorial-and-Trust.md` §2 (`fit: "contain"`), `03_STYLE_GUIDE.md` §1.4 (`BP-05`/`BP-06`) và `06` `S07` đều yêu cầu `VF-03` (`720×480` SD) giữ nguyên tỷ lệ ngang `1080 px` trên nền mờ tối và đặt tựa ở dưới khung clip. Ngược lại, `06` dòng 19 và `S07_preview.jpg` lại crop dọc giữa phóng lên đủ `1920 px` cao. | Phóng đại `4x` từ file `480p` làm hình `UH-1` trên `S07_preview.jpg` bị nhòe/vỡ chi tiết rõ rệt, mất hai bên cánh và không khớp với đặc tả `S07` (`F-4`). | Sửa `06` dòng 19 cho thống nhất với dòng 7 & dòng 41: dựng `S07` bằng `VF-03` giữ nguyên tỷ lệ ngang phủ `100%` bề ngang `1080 px` (`fit: "contain"` chuẩn `BP-06` ô 4), đặt tựa `GAS TURBINE ERA` hòa rìa tối dưới khung clip. | Không lấp toàn chiều cao `1920 px` bằng mặt clip gốc, nhưng bảo toàn độ nét `720×480` và toàn cảnh cất cánh ở Lai Khê. | `Open` |
| **`ERR-05`** | `B01–B02` / `S01–03, S05, S08` (`short/06`, `S01–03/05_preview.jpg`) | Vai 4 & Vai 3 | **Minor** | (1) `S05_preview.jpg`: chữ `FRONT ROTOR` & `AFT ROTOR` màu vàng mảnh trên nền trời xám sáng thiếu tương phản (`F-2`), mũi tên `AFT ROTOR` chỉ vào mép đầu cánh gần máy bay phía sau. (2) Bảng `06` vẫn ghi nền `VF-07` ở `S01–03, S05, S08` (gây cảnh báo `CR-08`) và ghi `1.72x` ở `S01`, trong khi các khung `S01–03` thực tế chạy nền `#0E1217` (`BP-05`) và đều hiện trạng thái toàn thân `1.0x` + tiêu đề ngay từ `S01` (`F-4`). | Khán giả điện thoại khó đọc nhanh nhãn rotor ở `S05`, và người dựng/Owner khó đối chiếu bảng `06` với `S01–03` nếu còn tên `VF-07` thừa. | Tăng độ tương phản nhãn `FRONT/AFT ROTOR` (viền tối/nền mờ nhẹ hoặc đặt mũi tên vào đúng trục rotor trước/sau của chiếc `H-21` tiền cảnh); xóa tham chiếu `VF-07` không dùng ở `S01–03, S05, S08` trong `06` để khớp `BP-05` (đồng thời xử lý sạch `CR-08`); xuất `S01_preview.jpg` thể hiện đúng điểm mở `1.72x` nếu cần minh họa *Spatial Reveal*. | Tinh chỉnh cục bộ tại Tầng 6, không chạm kịch bản. | `Open` |
| **`ERR-06`** | `B04` / `S09` (`S09_preview.jpg`) | Vai 2 & Vai 1 | **Minor** | `S09_preview.jpg` đặt dòng `Watch Full Collection on Where They Stood` sớm ngay dưới `CH-54 Skycrane` (lặp lại CTA của `S10` trước khi hết `T07`), và nhãn góc dùng `(PD)` thay cho địa danh/năm lịch sử (*Hill 680, Vietnam*). | Pha loãng tính khám phá của teaser `S09` trước khi chốt màn hình kết `S10`, và hiển thị thuật ngữ bản quyền `(PD)` thay vì nhãn lưu trữ thuần túy. | Đổi phụ tựa `S09` (`VA-29`) về mô tả vật thể ngắn gọn (ví dụ `Bare Open Spine · Heavy-Lift Crane`) để dành CTA cho `S10`; đổi nhãn góc thành `ARCHIVAL PHOTO · U.S. ARMY · HILL 680`. | Giữ ranh giới sạch giữa nội dung `B04` và đuôi CTA `B05`. | `Open` |
| **`ERR-07`** | `short/03` dòng 56, `short/04` dòng 5, `short/en/05` dòng 46, `short/06` dòng 77 | Vai 2 & Vai 4 | **Minor** | Lệch nhỏ siêu dữ liệu giữa các tệp sau các đợt cập nhật nhanh: `short/03` ghi tựa Short `37` ký tự (thực tế `Before the Huey: Vietnam's Flying Banana` là `40` ký tự, vẫn `<= 55`); `short/04` giữ tên tập cũ ở dòng tiêu đề đầu trang; `05_SCRIPT.md` `B01` dòng 46 vẫn nhắc cut thoáng `VF-01` dù `06` §1 dòng 26 đã bỏ hẳn `VF-01` khỏi `B01`; `06` §3.1 dòng 77 vẫn ghi `VA-17` thay vì `VA-29`/`VA-32`. | Không làm sai nội dung phim, nhưng gây nhiễu khi đối soát chéo giữa các tầng. | Đồng bộ các dòng tiêu đề/mô tả metadata ở `short/03`, `short/04`, ghi chú hình `B01` ở `05` (giữ nguyên `100%` 7 câu thoại `T01..T07`) và bảng §3.1 ở `06`. | Chi phí thấp (chỉ sửa vài dòng metadata, không đụng lời thoại hay cấu trúc). | `Open` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [ ] Không cần quay lui hệ thống (Đã sửa trực tiếp tại Tầng 5/6 và phúc kiểm đạt 100%).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Không — `01 v1.1` giữ nguyên.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Không — `F-01..03`, `I-01` và quyền kho `VA/VF` đều đã xác minh đủ.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Không — `short/03 v1.3` (`Option 3B`, `PACKAGING-LOCKED`) giữ nguyên (chỉ chỉnh số đếm ký tự `40` khi đồng bộ metadata).
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Không — cấu trúc `4` pha / `5` beat và `101` từ trên `56 s` hoàn toàn đạt.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Không cần viết lại lời thoại — `100%` câu đọc `T01..T07` trong `05`/`05b` giữ nguyên (chỉ cập nhật 1 dòng ghi chú hình tham khảo ở `B01` cho khớp `06`).
- [x] **Xử lý trực tiếp tại Tầng 6 (`QG-6`):** Toàn bộ `4` lỗi `Major` (`ERR-01..ERR-04`) và `2` lỗi `Minor` (`ERR-05..ERR-06`) phát sinh ở bố cục khung, nhãn ghi công và sự khớp nối giữa bảng `06`/`06b` với `preview/S04..S07, S10_preview.jpg`. Sau khi Tầng 6 chỉnh sửa và xuất lại `preview/` + `EP03_short_moving_preview.mp4`, Hội đồng sẽ phúc kiểm từng mã `ERR-01..07` để khóa `🟢 PASS (QG-7)`.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã thực hiện trong phiên đánh giá tách biệt ngữ cảnh ở `Idea Stage` (tách riêng `chờ giọng` / `chờ dựng`); cả 5 vai dẫn đủ mã `B01..B05`, `S01..S10`, `T01..T07`, `F-01..03`, `I-01`, `VA/VF` kèm kết quả chạy `check_narration.py`, `strip_voice_tags.py`, `craft_signals.py`, `storyboard_html.py`, `check_stock.py` và kiểm mắt `10/10` khung `preview/S01..S10_preview.jpg`.
- [x] `[QG7-CRIT-2]`: Lời dẫn `T01..T07` và cấu trúc `B01..B05` thực hiện đúng tựa khóa `Before the Huey: Vietnam's Flying Banana`, giữ giọng *Observation-led Discovery*, `AA-01..24` đã kiểm (còn `ERR-03` nền `S06` làm lộ Huey trước `T05` và `ERR-05` độ tương phản nhãn `S05` cần đóng).
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Đã ghi đủ `6` trường + mức độ cho `ERR-01..07`, nhưng hiện còn **`4` lỗi `Major` đang mở (`ERR-01..04`)** nên chưa đủ điều kiện `PASS`.
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..04]`, `[BAN-01]`, `[BAN-06]`, `0` `T7`, `0` `T8`; tất cả `T01..T07` giữ nguyên `Level Freezing` từ `F-01..03` và `I-01` (với lưu ý đóng `ERR-01` để hoàn tất điều kiện ghi công `CC BY 3.0` của `VF-01`).
- [ ] `[QG7-CRIT-5]`: Cửa mở `S01` tự hiểu khi tắt tiếng, nhưng bản đồ `S04` vướng va chạm `PRIMARY RECORD` / `114°E` & rò mã `VA-01` (`ERR-02`), `S06` vướng nền Huey sớm (`ERR-03`), và `S07` vướng crop dọc sai `fit: "contain"` (`ERR-04`).
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Các mệnh đề chính và nguồn ảnh/phim trong `05`/`06` truy vết khớp `short/en/publish/Episode-Research-Notes.md` (`CMH 90-4`, `Marines and Helicopters`, `CMH 90-28`, `VA-32`, `VA-01`, `VF-01`, `VF-03`, `VF-04`, `VA-12`, `VA-29`, `0` mã nội bộ trong bản công khai).
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): `N/A — Short` *(tuy vậy bản moving preview dọc `56 s` đã được liệt kê ở `06` §3.2 và sẽ cần cập nhật đồng bộ sau khi sửa `ERR-01..06`)*.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chờ đóng `ERR-01..04`, phúc kiểm đạt `🟢 PASS (QG-7)` rồi mới trình Owner ký 🔴 `HG-2`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** **`🟡 REVISE`** *(Chưa trình 🔴 `HG-2` cho tới khi Tầng 6 xử lý xong `ERR-01..04` và Hội đồng xác nhận `🟢 Đã sửa`)*
- **Ngày ra quyết định:** `2026-12-14`

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** [Chờ `QG-7` đạt `🟢 PASS` sau khi xử lý `ERR-01..07`]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
