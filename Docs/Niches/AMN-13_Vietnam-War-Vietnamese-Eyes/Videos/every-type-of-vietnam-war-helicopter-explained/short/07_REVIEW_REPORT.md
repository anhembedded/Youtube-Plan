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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.3` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, short/03 v1.3, short/04 v1.1, short/en/05+05b v1.1, short/06 v1.7, short/06b v1.2, Episode-Research-Notes.md, rules/03_STYLE_GUIDE.md` · `LAST_VALIDATED: 2026-12-14` *(Xác nhận sạch 100% sau khi chỉnh đồng bộ 2 chi tiết chữ nhỏ ở `06 §2a` & `06b §3`)*
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

> **Kết luận tóm tắt (`L3` đánh giá biên tập định tính, `Idea Stage` — Tái kiểm `v1.7` Final Director Polish):** Đã tiến hành tái kiểm độc lập toàn bộ gói `v1.7` trước `HG-2` (`short/06 v1.7`, `short/06b v1.2`, `short/en/publish/Episode-Research-Notes.md`, `rules/03_STYLE_GUIDE.md`), đối chiếu thực tế tệp `EP03_short_moving_preview.mp4` (`1080×1920`, `24 fps`, `54.58 s`, `6.33 MiB`) và `BGM-23` (`90.0 s`), cùng kiểm tra trực tiếp các khung xem trước `S01`, `S04`, `S06`, `S07`, `S10`. Xác nhận gói đã khóa chặt **Natural Runtime** (`56 s` chỉ là trần tham khảo, Tầng 8 căn theo take thật `Chuck Miller` giữ nguyên `05b v1.1`, đuôi `S10` `~3–5 s` gọn tự nhiên), bảo toàn **Visual Variety** (`MS` `1.55x` ở `S01` $\rightarrow$ `WS` `1080 px` không cắt rotor ở `S02–03`, `S05`, `S07` `fit: "contain"`, `S09`), hoàn tất audition `BGM-23` (`90.0 s`), xóa sạch tham chiếu `VF-07` ở `§2a S05`, khép `AO-01` tại `Alternatives §2b` và đồng bộ checklist về `v1.7`. Giữ nguyên **`0` lỗi `Critical` / `Major` / `Minor`**, chốt **`🟢 PASS (QG-7)`** sẵn sàng trình Owner ký 🔴 **`HG-2`**.

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary — `v1.6`)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (Độ dài câu, chuỗi đồng độ dài, mẫu câu công thức) | `0 REVIEW` (`11/11 PASS`) | `14` phân đoạn (`7` câu thực giữ nguyên): `Sentence lengths: 13 0 15 0 12 0 15 0 17 0 15 0 14 0` · `Rhythm buckets: M(13) S(0) M(15) S(0) M(12) S(0) M(15) S(0) L(17) S(0) M(15) S(0) M(14) S(0)`. Không quá 3 câu cùng nhóm liên tiếp, `0` câu vượt 18 từ. |
| `strip_voice_tags.py --markdown --check` (`05b`) | `Exit 0` (`0` tag cấm) | `removed 0 tag(s): none; characters 9312 -> 9312`. Toàn bộ `7` thẻ diễn xuất `§4` nằm trong `--allow` và khớp từng chữ với `§3b` (`T01..T07`). |
| `craft_signals.py` (`short`, `en`) | `2` cảnh báo (`CR-01`, `CR-08`) · `CR-02..07, 09..12` = `none` | **`CR-01` (`S02–S10` `wide`) -> `JUSTIFIED`:** Theo `rules/03_STYLE_GUIDE.md` §1.4 cập nhật, đạo diễn chủ động chọn `MS` (`1.55x`) ở `S01` để siết đường cong thân máy bay rồi mới mở `WS` `1080 px` (`fit: "contain"`) từ `S02` trở đi để giữ trọn hai đầu cánh quạt (`VA-32/01`, `VF-03/04`, `VA-12/29`) qua 6 bố cục chức năng. **`CR-08` (`VA-32` ở `S01–03`; `VA-01` ở `S05, S06, S08`) -> `JUSTIFIED`:** `VA-32` (`S01–03`) là một Master Frame liên tục cho *Spatial Reveal*; `VA-01` phục vụ 3 chức năng riêng biệt (*chỉ 2 rotor `S05` -> nền tối chữ hạn chế piston `S06` -> callback 1964 `S08`*), và tham chiếu `VF-07` đã được gỡ hoàn toàn khỏi `06` gồm cả `§2a S05`. |
| `storyboard_html.py --check-previews`, `EP03_short_moving_preview.mp4` & Soi khung | `10/10` khung có mặt (`0` thiếu tệp) | Đã mở kiểm trực tiếp lại `S01`, `S04`, `S06`, `S07`, `S10` (`v1.7`), kiểm tra `ffprobe` trên `EP03_short_moving_preview.mp4` (`1080×1920`, `24 fps`, `h264/aac`, `54.58 s`, `6.33 MiB`) và `short/en/06_VISUAL_STORYBOARD_review.html`. |
| `check_stock.py` (`short`, `en`) & Audition `BGM-23` | `Exit 0` (`4` mã trong kho, `0` thiếu) | `BGM-23` (`90.0 s` xác minh thực tế qua `ffprobe`), `SFX-04`, `SFX-48`, `SFX-51` có trong kho (`Docs/Resources/Audio/`). |

### Bảng Kiểm Thủ công Ngôn ngữ Điện ảnh (`M-1` đến `M-6`, `cinematic-craft-lens.md` — `v1.6`)

| Mã | Hạng mục kiểm thủ công | Bằng chứng đọc trực tiếp từ gói hồ sơ & khung xem trước `v1.6` |
| :---: | :--- | :--- |
| **`M-1`** | Dẫn motif xuyên chuỗi & nâng tầng ý nghĩa | Hình dáng cong hai cánh quạt `H-21` đi từ cận thân cong mở màn (`VA-32` `S01` `1.55x` $\rightarrow$ `S02–03` `1.0x`) $\rightarrow$ chỉ rõ 2 rotor (`VA-01` `S05`) $\rightarrow$ nền tối giải thích giới hạn piston (`VA-01` `S06`) $\rightarrow$ khép mốc rút lui `1964` (`VA-01` `S08`), tăng dần ý nghĩa mà không lộ `Huey` sớm. |
| **`M-2`** | Cỡ cảnh, bố cục & cắt dựng phục vụ từng Beat | Tách rõ `6` nhiệm vụ hình: `MS -> WS` *Spatial Reveal* (`S01–03`), bản đồ tối *Progressive Reveal* (`S04`), chỉ dẫn bộ phận (`S05`), chữ nổi trên nền `H-21` (`S06`), phim `VF-03` `fit: "contain"` `1080×730 px` (`S07`), callback/teaser/end card (`S08–10`). |
| **`M-3`** | Kết nối cắt–âm thanh & nhãn xuất xứ xuyên cắt | `BGM-23` giữ một mạch tò mò, không SFX phản xạ. Nhãn nguồn tách rạch ròi `Feb 1963` (`VA-32`/`VA-01`) khỏi `Dec 1961` (`S04`) và `June 1964` (`S08`); `S04` sạch mã nội bộ; `S06` hợp nhất nguồn `HQ USMC History Ch. 2 · NARA Feb 1963`; `S10` ghi công đủ `US National Archives · 127-R-4819 (CC BY 3.0)`. Đồng bộ cắt–tiếng thật giữ `chờ dựng` / `chờ giọng`. |
| **`M-4`** | Mở đầu, payoff trung tâm & đoạn kết | `S01–03` trả lời ngay tựa *Before the Huey: Vietnam's Flying Banana*; `S06–08` khép lý do giới hạn piston & mốc `6/1964` trên đúng `H-21` trước khi sang `Huey`; `S09–10` giữ teaser sạch CTA rồi dẫn sang `The Helicopters of the Vietnam War Explained` tại `S10`. |
| **`M-5`** | Shot đầu tiên (`S01`) tự hiểu khi tắt tiếng | `S01_preview.jpg` (`1.55x`) hiển thị cận rõ thân cong chữ U đặc trưng của chiếc `H-21` cùng hai cánh quạt trên sông, kèm `VIETNAM · 1961–1964` và `ARCHIVAL PHOTO · U.S. ARMY (FEB 1963)` — thu hút và tự hiểu ngay không cần tiếng. |
| **`M-6`** | Ánh sáng & bảng màu theo chuẩn ngách `AMN-13` | Nền `#0E1217`, chữ `#F4F1EA`, nhấn vàng đồng `#D4A34E` / `#DDA950`, cảnh báo san hô `#D94B34`, tô phụ đề `#D98852`, không hộp giấy kem (`0` thẻ `#E0D8C6` theo `BP-05`). |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu 100% `05_SCRIPT.md` (`T01..T07`) & Nhãn hình `06` với `02_SOURCE_DOSSIER.md` (`F-01..F-03`, `I-01`):**
  - `B01/T01` (*"Meet the Flying Banana, an early American troop transport in the Vietnam War"*, `[F-01]`): Khớp `F-01` (`SRC-563` ch. I, tr. `13–14, 270`: `8th` & `57th Transportation Companies` đưa `H-21C Shawnee` tới Sài Gòn `11/12/1961`, chở `20` lính; biệt danh *"Flying Banana"* xác nhận qua `VA-01`).
  - `B02/T02–T03` (*"In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. Look at that curved body, with one huge rotor at each end."*, `[F-01]`): Khớp chính xác mốc `12/1961`, địa điểm Sài Gòn, `2` đại đội Lục quân Mỹ và cấu trúc 2 cánh quạt song song quan sát trực tiếp trên `VA-32`/`VA-01`.
  - `B03/T04–T05` (*"Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat. The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions."*, `[F-01, F-02, F-03]`): Khớp `F-02` (`SRC-592` tr. `28–34`: `H-21` hụt công suất nặng trong nóng ẩm Việt Nam) và `F-03` (`SRC-604` tr. `68`: tua-bin khí trên `UH-1` đạt tỷ lệ công suất/trọng lượng vượt trội so với piston `~1 hp / 3 lb`). Lời thoại giữ chuẩn nhân quả: không đổ lỗi khí hậu làm cong thân `H-21` và không khẳng định nóng ẩm là nguyên nhân duy nhất khiến `H-21` rút lui.
  - `B04/T06–T07` (*"By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. The Flying Banana was only the beginning of a very unusual collection of helicopters."*, `[F-01, I-01]`): Khớp `F-01` (`27/6/1964` rút khỏi tác chiến Lục quân Mỹ tại Việt Nam) và `I-01` (sự chuyên môn hóa đa hình dáng). Không nâng hạng `H-01`/`U-01` thành `F`, không dính *Synthetic Event* hay *Reverse-Chronology*.
- **Kiểm tra `[RED-03]`, Giới hạn Nguồn, `[BAN-06]`, Nhãn hình `v1.6` & `Storytelling Fuel (SF-n)`:**
  - `0` suy diễn tâm lý phi công hay thợ máy (`[RED-03]` sạch; `SF-n` không có trích dẫn nhân chứng ép vào bài cơ chế kỹ thuật).
  - `0` nội dung hướng dẫn tháo lắp, bảo dưỡng, điều khiển bay hay thông số vũ khí (`[BAN-06]` đạt).
  - Phúc kiểm nhãn hình `v1.6`: `S04_preview.jpg` đã xóa mã `VA-01` và ghi `Flightline photo dated Feb 1963 (separate record)`; `S06_preview.jpg` đặt nhãn `HQ USMC History Ch. 2 · NARA Feb 1963` trên đúng ảnh `VA-01` (`H-21C`); `S10_preview.jpg` hiển thị đầy đủ `US National Archives · 127-R-4819 (CC BY 3.0)`.
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias`:** `T07` (`[I-01]`) đóng vai trò câu chuyển biên tập nhẹ mở sang chuỗi hình ảnh thực tế đã có nguồn (`CH-47`, `AH-1G`, `CH-54`), không lặp cụm rào đón kiểu Wikipedia và không áp đặt nhận định vượt quá `F-01..03`.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging → Mở đầu:** Tựa khóa `Before the Huey: Vietnam's Flying Banana` (`40` ký tự — đã sửa đếm đúng `40` ký tự trong `short/03` và đồng bộ tiêu đề ở `short/04`) khớp trực tiếp với giây `0` của `B01/T01` (*"Meet the Flying Banana..."*) và khung mở `1.55x` của `VA-32`. Không hứa giải thích *"vì sao thân cong"* rồi đánh tráo bằng thời tiết.
- **Tiến triển & Payoff:** `4` pha (`B01` Shape Hook $\rightarrow$ `B02` 1961 Arrival & Twin Rotors $\rightarrow$ `B03` Heat & Turbine Shift $\rightarrow$ `B04` June 1964 Exit & Wider Fleet $\rightarrow$ `B05` Clean Tail) là câu chuyện độc lập trọn vẹn (`D-088`), khép mốc `June 1964` trước khi mới mở teaser sang tập dài (`S09–10`, đã bỏ cụm CTA sớm ở `S09`).
- **Giọng kể, Nhịp 3 lớp văn nói (`written` / `spoken` / `narrative voice`) & `AA-22` / `AA-23`:**
  - *Lớp viết:* Ngữ pháp Anh chuẩn xác, sạch lỗi.
  - *Lớp nói:* Rõ chủ thể, tuân thủ *Function-First* (`"an early American troop transport"` trước `"H-twenty-one Shawnees"`), tối đa `2` mốc ngày (`December 1961`, `June 1964`), `0` từ nối công thức, độ dài câu `12–17` từ đạt chuẩn `check_narration.py` (`0 REVIEW`).
  - *Lớp giọng kể:* Giữ đúng sắc thái *Observation-led Discovery* tò mò tự nhiên, nhẹ nhàng, không giảng bài hay giọng quảng cáo.
  - *Parity `AA-22` & Quỹ từ `AA-23`:* `7/7` đơn vị đọc `T01..T07` khớp `100%` giữa `05_SCRIPT.md`, `05b §3b` và `05b §4`; `101` từ ở `165 WPM` ước tính `~36.7 s` trong `44 s` VO khả dụng (`56 s` tổng gồm `7 s` `non_vo` + `5 s` đuôi `B05`). Thời lượng thật ghi `chờ giọng`.
- **Phúc kiểm Giả định Khán giả (`AA-01`..`AA-24`, `D-160`) & `Mandatory Counter-Evidence` (`01` §5):**
  - Hiệu chỉnh đúng theo `International-EN` (`NO PRIOR MODEL`): giải thích biệt danh, vị trí Sài Gòn, vai trò 2 cánh quạt và khác biệt piston/tua-bin mà không ép học thuộc mã biến thể.
  - `Mandatory Counter-Evidence` (`01` §5): trong phạm vi lát cắt `56 s`, bản ngắn giữ trung thực giới hạn chứng cứ (không quy chụp thân cong do khí hậu, tách ngày ảnh `Feb 1963` khỏi sự kiện `Dec 1961`, nêu rõ phạm vi giới hạn trong `Episode-Research-Notes.md`).
  - Kiểm `AA-07` trên `preview/` bản `v1.6`: `S06_preview.jpg` giữ `VA-01` (`H-21`) suốt `T04` (không còn lộ `Huey`), và `S05_preview.jpg` bổ sung nền pill tối cho `FRONT ROTOR` / `AFT ROTOR` đọc rõ tức thì (`0` khoảng trống `High` chưa xử lý).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp với `03_DIRECTOR_BLUEPRINT.md` (`HG-1` Option `3B`):** Giữ đúng trục `[AXIS-MIL]` + neo `[AXIS-HUM]` (`12/1961` Sài Gòn, không bịa nội tâm), bản sắc *Historical Aviation Adventure Documentary*, bảng màu *Battlefield Bronze* / *Strategic Hamlet* sạch bóng thẻ giấy kem (`BP-05`).
- **Xác nhận đồng bộ tầm nhìn trong `v1.7`:** `06 v1.7` khóa rõ **Natural Runtime** (`56 s` chỉ là mốc trần tham khảo; đuôi `S10` `~3–5 s` gọn tự nhiên theo nhịp take `Chuck Miller` giữ nguyên `05b v1.1`), giữ **Visual Variety** (`MS` `1.55x` ở `S01` $\rightarrow$ `WS` `1080 px` không cắt rotor ở `S02–03`, `S05`, `S07` `fit: "contain"`, `S09`), xóa tham chiếu `VF-07` khỏi `§2a S05` (nền `#0E1217`), khép `AO-01` tại `Alternatives §2b` (`task-992` nghẽn `9.2 KiB/s`), và đồng bộ toàn bộ `§2c`/`§4` checklist về `v1.7` (`0` chữ `v1.1` lỗi thời). Đã phúc kiểm bổ sung: `06` `§2a` dòng 54 đã đồng bộ `1.55x` khớp `S01`/`§2c`, và `06b` `§3` dòng 67 đã đồng bộ `fade tự nhiên cuối tail` khớp **Natural Runtime** (`0` điểm lệch chữ còn lại).
- **Âm thanh, khoảng lặng & bàn giao kết:** `06b v1.2` xác nhận đã audition trực tiếp `BGM-23` (`90.0 s` — đủ phủ toàn Short không lặp), tắt toàn bộ âm gốc `VF-03/04/01`, giữ đuôi `S10` gọn tự nhiên `~3–5 s` dẫn về bản dài `The Helicopters of the Vietnam War Explained` (tuân thủ `D-054`).

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `10/10` khung `preview/S01..S10_preview.jpg` bản `v1.6` (`F-1`..`F-4` & `Platform Readiness`):**
  - **`S01_preview.jpg` (`B01/T01`):** *F-1:* Mắt nhìn thẳng vào đường cong chữ U `1.55x` của chiếc `H-21` (`VA-32`). *F-2:* `VIETNAM · 1961–1964` và `ARCHIVAL PHOTO · U.S. ARMY (FEB 1963)` rất rõ. *F-3:* Sạch, không đụng mép. *F-4:* Khớp đặc tả `1.55x` mở màn *Spatial Reveal* trên nền `#0E1217`. **Đạt.**
  - **`S02_preview.jpg` & `S03_preview.jpg` (`B01/T01`):** *F-1..F-4:* Đã mở toàn thân `1.0x` trọn `1080 px` bề ngang (đủ cả 2 đầu cánh quạt), tựa `Flying Banana / H-21C Shawnee · Twin-Rotor Transport` sắc nét, khớp bảng `06 v1.6`. **Đạt.**
  - **`S04_preview.jpg` (`B02/T02`):** *F-1:* Thẻ `December 11, 1961` + chấm đỏ `SAIGON PORT`. *F-2:* Nét. *F-3:* Hộp `PRIMARY RECORD / U.S. Army CMH Pub 90-4 · Arrival 1961` tách hẳn lên trên `SAIGON HARBOR · DEC 1961` (**`0` chồng chéo**); kinh tuyến `114°E` và `HOANG SA (PARACELS)` / `TRUONG SA (SPRATLYS)` nằm gọn bên trong khung phải. *F-4:* Đã xóa sạch mã nội bộ `VA-01`, hiển thị `Flightline photo dated Feb 1963 (separate record)`. **Đạt.**
  - **`S05_preview.jpg` (`B02/T03`):** *F-1:* Cặp `H-21` trên sân đỗ `VA-01`. *F-2:* Hai nhãn `FRONT ROTOR` và `AFT ROTOR` có hộp pill tối và đường chỉ viền tối nổi bật rõ ràng trên nền trời xám. *F-3:* Tách dưới `ARCHIVAL PHOTO · NARA CC22653`, an toàn. *F-4:* Khớp `06 v1.6`. **Đạt.**
  - **`S06_preview.jpg` (`B03/T04`):** *F-1:* `Heavy Piston Engine` + `Struggled in Vietnam's tropical heat & heavy loads`. *F-2..F-3:* Nét, sạch safe zone. *F-4:* Nền là `VA-01` (`H-21`) làm tối `20%` kèm badge `ARCHIVAL PHOTO / HQ USMC History Ch. 2 · NARA Feb 1963`, **`0` bóng dáng `Huey` sớm**. **Đạt.**
  - **`S07_preview.jpg` (`B03/T05`):** *F-1:* Hai chiếc `UH-1` (`VF-03`) bay qua bụi đỏ Lai Khê. *F-2:* `TURBINE ADVANTAGE · LAI KHE`, `ARCHIVAL FILM · U.S. ARMY / DASPO`, `Gas Turbine Era / More Shaft Power for Engine Weight` đọc sắc nét. *F-3:* Sạch safe zone. *F-4:* Giữ đúng `fit: "contain"` trọn bề ngang `1080×730 px` theo `BP-06`, hình ảnh rõ nét tự nhiên không vỡ pixel. **Đạt.**
  - **`S08_preview.jpg` (`B04/T06`):** *F-1:* `VA-01` callback + `H-21 Withdrawn`. *F-2..F-4:* Sắc nét, tách `ARCHIVAL PHOTO · NARA (FEB 1963)` khỏi `SERVICE TIMELINE · JUNE 1964`, sạch safe zone. **Đạt.**
  - **`S09_preview.jpg` (`B04/T07`):** *F-1:* Bụng rỗng `CH-54` (`VA-29`, `1788×1446` — `READY`) tràn `1080 px` ngang. *F-2..F-3:* Rõ nét, sạch safe zone. *F-4:* Nhãn góc `ARCHIVAL PHOTO · U.S. ARMY (HILL 680)` (bỏ `(PD)`), dòng mô tả `Heavy-Lift Skycrane · 1 of Many Designs` (bỏ CTA sớm). **Đạt.**
  - **`S10_preview.jpg` (`B05`):** *F-1:* `The Helicopters of the Vietnam War Explained`. *F-2..F-3:* Nét, gọn trong safe zone. *F-4:* Nền `VF-01` có đủ badge góc trên trái `VIDEO CONTEXT / US National Archives · 127-R-4819 (CC BY 3.0)` và dòng cuối `Sources: U.S. Army CMH Pub 90-4 & 90-28 · HQ USMC / NARA 127-R-4819 (CC BY 3.0) · 111-CCV-100-CC22653`. **Đạt.**
- **Kiểm tra tắt tiếng & Safe Zone `9:16`:** Toàn bộ `10/10` khung đều giữ chữ, tựa, nhãn nguồn và phụ đề trong vùng an toàn `9:16`, tự hiểu khi tắt tiếng ở `S01`, `S04`, `S05`, `S08`, `S10`.
- **Các hạng mục chuyển `chờ giọng` / `chờ dựng` sang Tầng 8 (`RULE-07-IDEA-LEVEL`):**
  1. `chờ giọng`: Tốc độ thực của take `Chuck Miller` (`165 WPM` mục tiêu trên `101` từ), phát âm `Saigon` / `Shawnees` / `Huey` / `turbine`, nhịp ngừng tự nhiên giữa `T01..T07` (Tầng 8 thực hiện, bằng chứng là bảng đo take `1x` + nghe thực tế; nếu sai phát âm hoặc gãy nhịp thì gen lại riêng câu lỗi hoặc nới timeline hình).
  2. `chờ dựng`: Khớp điểm cắt (`cut`) theo từ neo của take thật, chuyển động *Spatial Reveal* (`S01–03`), *4-stage Progressive Reveal* (`S04`), *Focus Transfer* (`S05`), 3 nhịp cắt `S09` (`VF-04 -> VA-12 -> VA-29`), chính tả chuẩn trên phụ đề (`timeline.json`), cân âm tổng thể `-14.0 LUFS (±1.0)` / `≤ -1.0 dBTP` + A/B `SFX-04/48` + `audition` `BGM-23`, và kiểm trên điện thoại thật (`HG-3`) (Tầng 8 thực hiện, bằng chứng là `video-check` + nghe/xem bản dựng; lỗi thì chỉnh timeline/mix tại Tầng 8).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`) & Pháp lý Bản quyền:**
  - `VA-32`, `VA-01`, `VA-12`, `VA-29`, `VF-03`, `VF-04`: `100%` là `T1-ARCHIVE` thuộc `PD-USGov` (`🟢 CLEARED`), `0` `T7`, `0` `T8`, `0` ảnh `VA-08` hay thương tích `[BAN-01]`.
  - `VF-01` (`S10`): Thuộc `T1-ARCHIVE` giấy phép `CC BY 3.0` (`🟢 CLEARED WITH CONDITIONS`); hiện đã hiển thị đủ ghi công `US National Archives · 127-R-4819 (CC BY 3.0)` trên cả `VIDEO CONTEXT` lẫn `Sources:` ở `S10_preview.jpg` và trong `Episode-Research-Notes.md`.
  - Kho âm thanh (`BGM-23`, `SFX-04`, `SFX-48`, `SFX-51`) sạch `check_stock.py` (`exit 0`).
- **Minh bạch AI, Truy vết `Episode-Research-Notes.md` & Chống lỗi *Inauthentic / Repetitious Content*:**
  - `100%` khung hình `S01..S10` và `Episode-Research-Notes.md` sạch mã nội bộ (`0` rò rỉ `SRC-n`/`F-n`/`VA-n` sau khi sửa `S04`).
  - Thiết kế `BP-05`/`BP-06` bỏ `100%` thẻ giấy kem, phối hợp *Spatial Reveal* (`S01–03`), bản đồ 4 nhịp (`S04`), phân tích rotor (`S05`), chữ nổi nền `VA-01` (`S06`), phim lưu trữ `fit: "contain"` (`S07`, `S09`, `S10`), vượt xa dạng slideshow tĩnh lặp lời thoại.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `B05` / `S10` (`short/06` dòng 44, `S10_preview.jpg`, `06b` dòng 20) | Vai 5 & Vai 1 | **Major** | `S10` dùng clip `VF-01` (`CC BY 3.0`) làm nền nhưng `S10_preview.jpg` không có `source-tag` và bỏ sót dòng ghi công bắt buộc `US National Archives · 127-R-4819 (CC BY 3.0)`, trong khi `06b` dòng 20 ghi sai rằng `VF-01` không còn dùng. | Vi phạm điều kiện cấp phép `CC BY 3.0` (`CLEARED WITH CONDITIONS`) và trái cam kết ghi công ở `05_SCRIPT.md` `B05` / `MANIFEST.md`. | Bổ sung `US National Archives · 127-R-4819 (CC BY 3.0)` vào badge lẫn `Sources:` trên `S10`, cập nhật `06` `S10` và sửa `06b` dòng 20. | Thêm 1 dòng nguồn ngắn ở thẻ cuối `S10`; không ảnh hưởng VO hay thời lượng. | **🟢 Đã sửa** *(Xác minh trên `S10_preview.jpg`, `06 v1.6` & `06b` dòng 20)* |
| **`ERR-02`** | `B02` / `S04` (`S04_preview.jpg`) | Vai 4 & Vai 5 | **Major** | (1) Thẻ `FIRST DEPLOYMENT` in mã nội bộ `VA-01` lên màn hình (`CH-9`). (2) Hộp `PRIMARY RECORD` góc trên trái đè cắt lên chữ vàng `SAIGON HARBOR · DEC 1961`, còn `114°E` bị xén và `HOANG SA` sát mép phải (`F-3`). | Lộ ký hiệu nội bộ ra video công khai (`CH-9`), làm bẩn mặt bản đồ và vi phạm kiểm tra không chồng chéo chữ (`F-3`). | Bỏ mã `VA-01` (sửa thành `Flightline photo dated Feb 1963 (separate record)`); tách `PRIMARY RECORD` khỏi `SAIGON HARBOR · DEC 1961` và nới biên Đông (`115.6°E`) để `114°E` & `HOANG SA` lọt vùng thoáng. | Render lại `S04_preview.jpg` và đoạn bản đồ trong moving preview. | **🟢 Đã sửa** *(Xác minh trên `S04_preview.jpg` & `06 v1.6`)* |
| **`ERR-03`** | `B03` / `S06` (`short/06` dòng 40 & 84, `S06_preview.jpg`) | Vai 1, Vai 2 & Vai 3 | **Major** | `04` (`B03`), `05` (`B03`) và `06` §1 quy định giữ nhận diện `H-21` ở `T04` và chỉ đưa `Huey` (`VF-03`) vào từ `T05` (`S07`), nhưng `S06_preview.jpg` đặt `VF-03` (`UH-1`) làm nền cho `T04` (và `06` §3.2 ghi nhầm `VF-07`). | Hình bóng `UH-1` hiện lộ phía sau câu chữ nói về động cơ piston của `H-21` (`AA-07`), phá bất ngờ của cú chuyển sang `Huey` ở `S07`. | Đổi nền `S06` về `VA-01` (`H-21C`) làm tối `20%` kèm badge `HQ USMC History Ch. 2 · NARA Feb 1963`, giữ `VF-03` xuất hiện đúng nhịp tại `S07` (`T05`), đồng bộ `06` §3.2. | Giảm 1 đoạn clip nền ở `S06`, giữ trọn mạch thị giác `H-21` -> `Huey` chính xác. | **🟢 Đã sửa** *(Xác minh trên `S06_preview.jpg` & `06 v1.6`)* |
| **`ERR-04`** | `B03` / `S07` (`short/06` dòng 19 & 41, `S07_preview.jpg`) | Vai 4 | **Major** | `Editorial-and-Trust.md` §2 (`fit: "contain"`), `03_STYLE_GUIDE.md` §1.4 (`BP-05`/`BP-06`) và `06` `S07` yêu cầu `VF-03` (`720×480` SD) giữ nguyên tỷ lệ ngang `1080 px`, nhưng `06` dòng 19 và `S07_preview.jpg` lại crop dọc giữa kéo cao `1920 px`. | Phóng đại `4x` từ file `480p` làm `UH-1` trên `S07_preview.jpg` bị nhòe/vỡ chi tiết và mất toàn cảnh hai bên (`F-4`). | Sửa `06` dòng 19 và dựng `S07` bằng `VF-03` `fit: "contain"` trọn `1080×730 px` bề ngang với tựa `Gas Turbine Era` hòa rìa tối dưới khung clip. | Không lấp toàn chiều cao `1920 px`, nhưng bảo toàn độ nét `720×480` và toàn cảnh Lai Khê. | **🟢 Đã sửa** *(Xác minh trên `S07_preview.jpg` & `06 v1.6`)* |
| **`ERR-05`** | `B01–B02` / `S01–03, S05, S08` (`short/06`, `S01–03/05_preview.jpg`) | Vai 4 & Vai 3 | **Minor** | `S05_preview.jpg` chữ vàng `FRONT ROTOR`/`AFT ROTOR` mờ trên trời xám (`F-2`); `06` §2 còn sót tham chiếu `VF-07` thừa (`CR-08`); `S01–03` đều hiện khung `1.0x` thay vì `S01` mở chặt `Spatial Reveal`. | Khán giả điện thoại khó đọc nhanh nhãn rotor ở `S05`, bảng `06` lệch với nền `#0E1217` thực tế. | Bổ sung nền pill tối + mũi tên viền tối cho `FRONT/AFT ROTOR` (`S05`); gỡ `VF-07` khỏi `06`; dựng `S01` ở mức mở chặt `1.55x` tách biệt với `S02–03` `1.0x`. | Tinh chỉnh cục bộ tại Tầng 6, không chạm kịch bản. | **🟢 Đã sửa** *(Xác minh trên `S01`, `S05_preview.jpg` & `06 v1.6`)* |
| **`ERR-06`** | `B04` / `S09` (`S09_preview.jpg`) | Vai 2 & Vai 1 | **Minor** | `S09_preview.jpg` đặt dòng `Watch Full Collection on Where They Stood` sớm trước `S10`, và nhãn góc dùng `(PD)` thay vì địa danh lịch sử (*Hill 680*). | Pha loãng tính khám phá của teaser `S09` trước khi chốt màn hình kết `S10`. | Đổi phụ tựa `S09` về `Heavy-Lift Skycrane · 1 of Many Designs` và nhãn góc thành `ARCHIVAL PHOTO · U.S. ARMY (HILL 680)`. | Giữ ranh giới sạch giữa nội dung `B04` và đuôi CTA `B05`. | **🟢 Đã sửa** *(Xác minh trên `S09_preview.jpg` & `06 v1.6`)* |
| **`ERR-07`** | `short/03` dòng 56, `short/04` dòng 5, `short/en/05` dòng 46, `short/06` dòng 77 | Vai 2 & Vai 4 | **Minor** | Lệch nhỏ siêu dữ liệu: `short/03` ghi `37` ký tự (thực tế `40`); `short/04` giữ tên tập cũ; `05` `B01` dòng 46 còn nhắc cut `VF-01`; `06` §3.1 ghi `VA-17` thay cho `VA-29`/`VA-32`. | Gây nhiễu nhẹ khi đối soát chéo giữa các tầng. | Đồng bộ `40` ký tự ở `03`, tiêu đề `Before the Huey...` ở `04`, ghi chú hình `B01` (`VA-32`) ở `05` (giữ nguyên `7` câu thoại `T01..T07`) và `VA-29`/`VA-32` ở `06` §3.1. | Chi phí thấp (chỉ sửa vài dòng metadata, `0` sửa thoại). | **🟢 Đã sửa** *(Xác minh trực tiếp trên `short/03`, `04`, `05`, `06 v1.6`)* |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] **Không cần quay lui hệ thống (Đã sửa trực tiếp tại Tầng 6 cùng đồng bộ metadata nhẹ và phúc kiểm đạt 100%).**
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Không — `01 v1.1` giữ nguyên.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Không — `F-01..03`, `I-01` và quyền kho `VA/VF` đều đã xác minh đủ.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Không — `short/03 v1.3` (`Option 3B`, `PACKAGING-LOCKED`) giữ nguyên (đã sửa đếm `40` ký tự).
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Không — cấu trúc `4` pha / `5` beat và `101` từ trên `56 s` giữ nguyên (đã đồng bộ dòng tiêu đề đầu tệp).
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Không — `100%` 7 câu thoại `T01..T07` giữ nguyên (chỉ đồng bộ ghi chú hình `B01` khớp `VA-32`, giữ `11/11 PASS` trên `check_narration.py`).
- [x] **Khắc phục & Phúc kiểm tại Tầng 6 (`QG-6` -> `QG-7 PASS`):** Toàn bộ `ERR-01..ERR-07` đã đóng từ `v1.6` và được tái kiểm đồng bộ đầy đủ trên bản đánh bóng `v1.7` (`short/06 v1.7`, `short/06b v1.2`, `Episode-Research-Notes.md`, `rules/03_STYLE_GUIDE.md`, `EP03_short_moving_preview.mp4` `54.58 s` / `6.33 MiB`, `10/10` khung preview, `check_narration.py`, `craft_signals.py`, `storyboard_html.py`, `check_stock.py`, `strip_voice_tags.py` và `check_docs.py`).

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã thực hiện trong phiên đánh giá tách biệt ngữ cảnh ở `Idea Stage` (tách riêng `chờ giọng` / `chờ dựng`); cả 5 vai dẫn đủ mã `B01..B05`, `S01..S10`, `T01..T07`, `F-01..03`, `I-01`, `VA/VF` kèm kết quả chạy `check_narration.py`, `strip_voice_tags.py`, `craft_signals.py`, `storyboard_html.py`, `check_stock.py`, `check_docs.py` và kiểm mắt `10/10` khung `preview/S01..S10_preview.jpg` bản `v1.6`.
- [x] `[QG7-CRIT-2]`: Lời dẫn `T01..T07` và cấu trúc `B01..B05` thực hiện đúng tựa khóa `Before the Huey: Vietnam's Flying Banana`, giữ giọng *Observation-led Discovery*, `AA-01..24` đã phúc kiểm trên `v1.6` (`S06` giữ `VA-01` `H-21`, `S05` tăng tương phản nhãn rotor, `0` khoảng trống `High` chưa xử lý).
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Đã ghi đủ `6` trường + mức độ cho `ERR-01..07`; **`0` lỗi `Critical`, `0` lỗi `Major`, `0` lỗi `Minor` còn mở** (`100%` đã đóng trạng thái `🟢 Đã sửa`).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..04]`, `[BAN-01]`, `[BAN-06]`, `0` `T7`, `0` `T8`; tất cả `T01..T07` giữ nguyên `Level Freezing` từ `F-01..03` và `I-01`; `100%` tài sản sạch quyền và đủ ghi công `CC BY 3.0` (`US National Archives · 127-R-4819` trên `S10`).
- [x] `[QG7-CRIT-5]`: Cửa mở `S01` (`1.55x`) tự hiểu khi tắt tiếng, bản đồ `S04` sạch `0` mã nội bộ & `0` va chạm chữ (`115.6°E` bao trọn `114°E` & `HOANG SA`), `S07` giữ chuẩn `fit: "contain"` `1080×730 px`, toàn bộ `10/10` khung giữ đúng vùng an toàn `9:16`.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Các mệnh đề chính và nguồn ảnh/phim trong `05`/`06 v1.7` truy vết khớp `short/en/publish/Episode-Research-Notes.md` (`9:16 · Natural Runtime`, `CMH 90-4`, `Marines and Helicopters`, `CMH 90-28`, `VA-32`, `VA-01`, `VF-01` `127-R-4819 CC BY 3.0`, `VF-03`, `VF-04`, `VA-12`, `VA-29`, `0` mã nội bộ trong bản công khai).
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): `N/A — Short` *(bản dựng xem thử chuyển động dọc `EP03_short_moving_preview.mp4` dài `54.58 s`, `6.33 MiB`, `1080×1920`, `24 fps` đã được xác minh trực tiếp trong đợt tái kiểm `v1.7`)*.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Đã đạt `🟢 PASS (QG-7)` trên bản `v1.7`, trình Owner ký duyệt 🔴 `HG-2` trước khi thu/sinh giọng thật và dựng bản cuối.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** **`🟢 PASS (QG-7)`** *(Đủ điều kiện trình gói tiền kỳ `short/en` cùng trang review HTML và báo cáo này lên Owner để ký 🔴 `HG-2`)*
- **Ngày ra quyết định:** `2026-12-14`

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner duyệt tại 🔴 `HG-2`]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
