# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard — Bản ngắn 9:16)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(phễu cho bản dài `The Helicopters of the Vietnam War Explained`, slug `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phân cảnh (`ACTIVE_STORYBOARD_PROFILE`):** `Profile A: Short 9:16` (`1080×1920`, *YouTube Shorts & Facebook Reels*, vùng an toàn bắt buộc `top >= 230 px`, `bottom <= 1382 px`, `right <= 918 px`, `source-tag` tại `y = 238 px`, toàn bộ clip lưu trữ giữ `fit: "contain"` theo [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.2, `0` `T7`, `0` `T8`, `0` `[BAN-06]`, khóa Phương án `3B: H-21`)
- **Ngôn ngữ kịch bản gốc (Baseline Language):** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.3 (Title synced & PACKAGING-LOCKED, SRC-609), short/04 v1.1 (🟢 PASS), short/en/05 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác & Thực thi (`RULE-06-PRODUCTION-GROUNDING` & `RULE-06-VALUE-ADD-VISUALS`)

**v1.1 — Mobile Visual Story & Sound Polish.** 10 shot IDs / 5 beat / 56s tham chiếu. Short kể câu chuyện H-21 độc lập. S01–S03 là một master frame liên tục, không ba lần cắt cùng một ảnh. Chỉ dùng lại VA-01 khi có công việc mới: nhận diện, mốc lịch sử, cấu hình rotor, payoff rút khỏi tác chiến. Không bắt buộc cắt mỗi vài giây.

- **Master-frame-first:** Dựng bố cục hoàn chỉnh trước rồi tách thành lớp ảnh/phim thật, giấy/nền, typography động, nhãn nguồn, annotation. Không ép thiết kế vào danh sách FX có sẵn. AI chỉ tạo vật liệu trang trí trống (giấy ngà, film edge, tab, khung mực, ánh sáng nền); không tạo máy bay, người, ảnh lịch sử, chữ nguồn giả. Gắn disclosure theo D-217 khi dùng. Không skeletal animation, không 2.5D warp, không sửa nội dung chứng cứ.
- **Grammar:** ưu tiên full-frame archive, exhibition hero, editorial dossier và comparison có mục đích; không lặp pan/zoom, spotlight, grid, nền side-blur. Chuyển động phim thật giữ `fit: "contain"`, tỷ lệ và tốc độ gốc; bố cục ngoài khung nguồn thiết kế chủ động. Không loop/hold kéo dài để đủ giây. Mỗi cửa sổ dài là cụm nhịp hình, không mặc định một ảnh kéo hết cửa sổ; nếu chưa đủ asset đúng mẫu, rút thời lượng hoặc mở discovery, không dùng nhầm mẫu.
- **Evidence:** giữ nhãn riêng cho từng ảnh/clip, tách thời điểm ảnh khỏi sự kiện, không giả cùng cảnh/cùng tỷ lệ, không vẽ tuyến hoặc cấu trúc chưa có chứng cứ. Kiểm quyền/crop/attribution theo manifest trước render. `VA-08` loại bỏ; `0 T7`, `0 T8`, `[BAN-01/06]`. Không đổi HG-1, lời dẫn, title hoặc voice configuration.
- **Timing:** Mốc shot là cửa sổ tham chiếu; T-ID trùng giữa hai shot là một câu VO liên tục, không gen lại. Sau take thật, căn cut theo từ neo và cadence, không retime VO, không kéo dài hình để lấp giây. Nếu cần retime các shot, cập nhật storyboard và audio cùng lúc, giữ đuôi đã khóa.
- **9:16:** 1080×1920, safe zone x<=918, y=238..1340, source-tag y=238, phụ đề y=1210..1330; kiểm trên mobile. Không phóng ảnh ngang đến mất rotor. `AO-01` task-992 báo 9.2 KiB/s; chủ động tìm bản hợp pháp thay thế nếu có, nhưng không dùng AI làm H-21 giả.
- **Master frames:** S01–03 hero H-21, S04 date dossier, S05 rotor detail, S06/S07 thế hệ piston–turbine, S08 callback, S10 end card. Chữ, giấy và ảnh tách lớp, không dùng viền vàng toàn khung. S07 Huey xuất hiện đúng T05; S08 36–43s, S09 43–51s là mốc đề xuất, kiểm lại take thật. S10 51–56s không VO. Không chèn VF-01 vào câu giới thiệu H-21; không giả footage lịch sử.

## 2. Bảng Phân cảnh Chi tiết 10 Trường (10-Field Shot-by-Shot Table)

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->
<!-- PARSER_CONTRACT: Giữ đúng 10 cột dữ liệu để tương thích 100% với storyboard_html.py và craft_signals.py -->

| Shot # | Khớp Beat & Cụm từ neo (`Beat & Anchor Cue`) | Thời lượng (`Window & ~s`) | Cỡ cảnh & Bố cục (`Framing`) | Nội dung Hình ảnh & Lớp Chữ trên hình (`Visual & On-Screen Text`) | Mục đích Thị giác (`Visual Purpose`) | Chuyển động Máy & Đồ họa (`Camera & FX Motion`) | Tư liệu Nguồn & Phân loại (`T1`–`T6`) | Ánh sáng, Bảng màu & Cue Âm thanh | Chuyển cảnh & Kiểm tra Safe Zone |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:00 - 0:03 (~3s) | WS · hero frame H-21 | VA-01 nguyên tỷ lệ, lấy một chiếc rõ thân cong và cả hai rotor, bố cục dọc aviation editorial giấy ngà/olive; nhãn ảnh Feb 1963 · NARA ngay frame đầu, không logo. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | [HOOK-CONTRAST] Cho khán giả thấy H-21 ngay giây đầu. | Tĩnh; T01 vào ~0.5s, không bắt buộc zoom. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg]` `[T1-ARCHIVE]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S02`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:03 - 0:06 (~3s) | WS · tiếp nối S01 | Giữ master frame S01, tên Flying Banana nhỏ, ảnh không đổi. Không thêm một crop chỉ để có shot. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | [PROOF] Định danh Flying Banana mà không cần đổi khung. | Không cut; chữ tên hiện theo lời. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg]` `[T1-ARCHIVE]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S03`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:06 - 0:08 (~2s) | WS · tiếp nối S01 | Giữ H-21 đúng đối tượng T01 đến hết beat; không chèn Huey khi đang nói H-21. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | [BREATH] Giữ nhận diện đúng H-21 đến hết T01, tránh cắt sang Huey sai từ neo. | Không cut, chỉ nhịp thở rồi chuyển trang mốc lịch sử. | [Asset có sẵn theo manifest: assets/images/VA-01_h21-shawnee-flightline-1963.jpg] [T1-ARCHIVE] | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S04`** | B02 · T02 · In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. | 0:08 - 0:15 (~7s) | WS · dossier mốc đến | Trang giấy ngà trống, Dec 1961 · Saigon / USNS Core (F-01, chỉ ghi nếu xác nhận source). VA-01 có thể giữ một khung nhỏ ghi Photo Feb 1963; không giả ảnh cập cảng. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | [ORIENTATION] Mốc đến và ngày ảnh tách rõ. | Cắt sang layout hồ sơ riêng; mốc xuất hiện cùng T02. | [Asset có sẵn theo manifest: assets/images/VA-01_h21-shawnee-flightline-1963.jpg] [T1-ARCHIVE] [T4-EXPLANATORY: UI / nền trang trí cần dựng, không phải tư liệu lịch sử] | BGM-23 · parchment / aviation blue; giữ màu nguồn. SFX-04 tùy chọn, không quá một tick | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S05`** | B02 · T03 · Look at that curved body, with one huge rotor at each end. | 0:15 - 0:21 (~6s) | WS · detail study | VA-01 nguyên dáng, hai rotor được chỉ bằng hai nét mực nhỏ có nguồn; không spotlight dày hay zoom qua mất đầu đuôi. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | `[PROOF]` Giúp người xem nhận diện ngay đặc điểm kỹ thuật mà lời dẫn vừa miêu tả | Cắt trở lại ảnh toàn thân; giữ 1s nếu cadence cho phép. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg]` `[T1-ARCHIVE / T4-EXPLANATORY]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S06`** | B03 · T04 · Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat. | 0:21 - 0:28 (~7s) | WS · editorial explanation | Trang giải thích Piston engine / Tropical heat; dùng nền giấy trống và chữ dữ liệu, không minh họa động cơ ẩn bằng AI. Không nói nhiệt tạo thân cong. | [PROOF] Nêu giới hạn piston, không giả cấu trúc kỹ thuật. | Cut đơn giản, nhạc hạ nhẹ; không animation cơ khí. | [T4-EXPLANATORY: UI / nền trang trí cần dựng, không phải tư liệu lịch sử] | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S07`** | B03 · T05 · The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions. | 0:28 - 0:36 (~8s) | WS · archival motion | VF-03 Huey Lai Khê giữ tỷ lệ và nhãn nguồn; nhãn Gas turbine; footage minh họa đời máy bay, không chứng minh mức công suất. | [PROOF] Tư liệu Huey minh họa thế hệ mới; dữ kiện công suất theo F-03, không chứng minh bằng cảnh bụi. | Chuyển động thật, không zoom/loop; nhạc mở sáng. | `[Asset có sẵn: assets/clips/VF-03_foulke1524_uh1-laikhe-takeoff.mp4]` `[T1-ARCHIVE]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. SFX-48 tùy chọn nếu không che từ turbine | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S08`** | B04 · T06 · By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. | 0:36 - 0:43 (~7s) | WS · callback H-21 | VA-01 trở lại với U.S. Army combat withdrawal · June 1964, ngày ảnh Feb 1963 rõ. VA-01: NARA 111-CCV-100-CC22653 · Feb 1963. | [PROOF] Khép chuyện H-21 trước khi dẫn Long. | Hold đủ T06, rút nếu take ngắn; không shutter. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg]` `[T1-ARCHIVE]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S09`** | B04 · T07 · The Flying Banana was only the beginning of a very unusual collection of helicopters. | 0:43 - 0:51 (~8s) | WS · mở rộng thế giới máy bay | VF-04 Chinook → VA-12 Cobra → VA-17 Skycrane, mỗi cut có nhãn đúng nguồn; nếu take ngắn chọn 2 hình dễ nhìn nhất. Payoff T07, không ép 3s/mẫu. VF-04: NARA ARC 31818; VA-12: SP5 Austin / NARA; VA-17: U.S. Army Vietnam Photo Service (đối chiếu manifest). | [SCALE] Teaser đúng mẫu, nhịp tự nhiên sau payoff. | Cắt theo nhịp nói, không flash; không SFX mỗi cut. | `[Asset có sẵn: assets/clips/VF-04_arc31818_ch47-sling-1968.mp4, assets/images/VA-12_ah1g-cobra-camau-1971.jpg, assets/images/VA-17_ch54-tarhe-vietnam.jpg]` `[T1-ARCHIVE]` | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S10`** | B05 · VO=N/A | 0:51 - 0:56 (~5s) | WS · end card editorial dọc | Title Long chính xác, CTA trung tính Full documentary / Watch next; chỉ ghi Related Video nếu đã gắn, không hứa link below cho cả hai nền tảng. Nền giấy/aviation blue tĩnh, nguồn đầy đủ theo assets thực dùng. | [ORIENTATION] CTA theo nền tảng và nguồn sạch, 5s không thoại. | Giữ 5s, nhạc fade 53–56; không thêm chuyển động. | [T4-EXPLANATORY: UI / nền trang trí cần dựng, không phải tư liệu lịch sử] | BGM-23 · parchment / aviation blue; giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. 5s không VO, fade nhạc cuối. |

---

## 2b. Phương án xử lý hình ảnh (`RULE-06-ALTERNATIVES`)
<!-- REQUIRED: ALTERNATIVES_TABLE. Ghi phương án chọn. -->
| Shot | Phương án | Mô tả Ý tưởng Thị giác & Chuyển động | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| S01–S03 | A | Một master frame H-21 liên tục | Rõ vật thể, không cắt lặp | Chọn |
| S01–S03 | B | Cắt crop ảnh rồi Huey | Dễ hiểu nhầm vật thể và lặp | Không chọn |
| S04–S06 | A | Hồ sơ mốc, ảnh rotor, trang giải thích piston | Mỗi bố cục có nhiệm vụ khác | Chọn |
| S04–S06 | B | Tìm AO-01 đúng mẫu, quyền rõ | Tốt hơn nếu đủ chất lượng và đúng bối cảnh | Tùy kết quả discovery |
| S09–S10 | A | Teaser ngắn sau payoff, end card tĩnh | Không làm Short thành quảng cáo | Chọn |

### 2c. Phản hồi Tín hiệu Thủ công (`craft_signals.py` — `2/12` signals flagged)
- Kiểm tra trực tiếp trên `short/06_VISUAL_STORYBOARD.md v1.1`: `CR-02..CR-07`, `CR-09..CR-12` đều `none`. Hai tín hiệu còn lại được giải trình cụ thể:
  - **`CR-01` (`JUSTIFIED` · `S01–S10` `WS`):** Trên khung dọc `9:16` (`1080×1920`, vùng an toàn `x <= 918, y: 238..1340`), các máy bay nằm ngang phải giữ cỡ toàn thân `WS` để không cắt mất hai đầu rotor (`VA-01`) hoặc dây treo (`VF-04`), nhưng thay đổi luân phiên giữa **6 bố cục chức năng** (*Hero mở liên tục `S01–S03` $\rightarrow$ Dossier `Dec 1961` `S04` $\rightarrow$ Rotor detail `S05` $\rightarrow$ Trang giải thích giấy ngà `S06` $\rightarrow$ Phim thật `S07` $\rightarrow$ Callback/Teaser/End card `S08–S10`*).
  - **`CR-08` (`JUSTIFIED` · `VA-01` ở `S01, S02, S03, S04, S05, S08`):** `S01–S03` là **một Master Frame liên tục** không cắt ghép lặp ảnh; `S06` đã tách hẳn khỏi `VA-01` sang trang giải thích giấy ngà (`T4`); các lần trở lại ở `S04` (ảnh phụ nhỏ cạnh dossier `Dec 1961`), `S05` (chỉ 2 rotor) và `S08` (callback rút quân `Jun 1964`) đều mang nhiệm vụ mới theo Phương án `3B` (`short/03 v1.3`). Tiếp tục thay bằng clip `AO-01` nếu tìm được đường dẫn sạch trước `HG-2`.

## 3. Bảng Phụ thuộc Tư liệu / Hiệu ứng & Kiểm tra Moving Preview
### 3.1. Bảng Kiểm kê Phụ thuộc (`Dependency & Open Items Table`)
| Hạng mục, mã Shot | Trạng thái | Chứng cứ, quyền và đường dẫn/spec | Phương án dự phòng hoặc trạng thái hình xem trước | Phụ trách, khi nào dùng dự phòng và minh chứng cần có |
| :--- | :---: | :--- | :--- | :--- |
| VA-01, VA-12, VA-17 | REVALIDATE | assets/images, nguồn theo manifest | S01–03 một frame; S05/S08 chức năng mới | Tầng 6 kiểm mắt, quyền |
| VF-03, VF-04 | REVALIDATE | assets/clips, contain, âm gốc tắt | Chỉ đúng mẫu, không loop | Tầng 6 kiểm clip và nguồn |
| AO-01 LC-47746a | OPEN — discovery có giới hạn | task-992 báo 9.2 KiB/s | Tìm bản hợp pháp; dùng ảnh nếu không có | Ghi kết quả trước HG-2 |
| T4 master frames | TO CREATE | D-217, không chữ/nguồn giả | Tự dựng nếu đạt chuẩn | Owner xem frame trước triển khai |
| BGM-23 / SFX | REVALIDATE | 06b v1.1 | Audition, bỏ cue thừa | Tầng 6/8 |

### 3.2. Kiểm tra Đoạn Xem thử Chuyển động (`Procedure 6`)
- **Bản dựng chuyển động dọc `9:16` đầy đủ (`0:00–0:56`):** Đã xuất và kiểm mắt trực tiếp [`short/preview/EP03_short_moving_preview.mp4`](preview/EP03_short_moving_preview.mp4) (`1080×1920`, `24 fps`, `56.0 s`, `2.77 MiB`), dùng `PlayResX=1080 / PlayResY=1920` `.ass` giữ phụ đề trọn vẹn trong vùng an toàn điện thoại (`y ~ 1250 px`, `x <= 900 px`), mở liên tục `S01–S03` (`0–8s`) không hard cut, trang giấy ngà `S06` không lặp `VA-01`, `VF-03` & `VF-04` đặt `fit: "contain"` trong safe zone, thẻ kết `S10` tĩnh `5 s` fade nhạc `I: -13.9 LUFS` về `-34.5 M` tại `56 s`.
- **Khung tĩnh & HTML:** Đã render lại `10/10` khung `v1.1` tại [`short/preview/`](preview/) và kiểm [`short/en/06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html): `10 shots, 0 without a real asset yet, 0 named files missing, Rendered frames: 10/10`.

## 4. Kiểm tra Trước Cổng QG-6 (Evaluation Matrix — 1:1 Rule Binding)
<!-- REQUIRED: STORYBOARD_EVALUATION_CHECKLIST -->
- [x] `[QG6-CRIT-1]`: Đủ 10 cột, `S01..S10`, `T01..T07`.
- [x] `[QG6-CRIT-2]`: Đúng nguồn, tách `Dec 1961` vs `Photo: Feb 1963`, `0` `T7`/`T8`/`VA-08`.
- [x] `[QG6-CRIT-3]`: Căn `56 s` tham chiếu (`S01–03` liên tục, `5 s` tail `S10`), chờ `Chuck Miller` take thật để khớp cut tại Tầng 8.
- [x] `[QG6-CRIT-4]`: Kiểm chặt safe zone `9:16` (`x <= 918 px`, `source-tag` `y=238`, phụ đề `y <= 1340 px`) trên cả 10 khung và file MP4 dọc.
- [x] `[QG6-CRIT-5]`: Đồng bộ `short/06b_AUDIO_DESIGN.md v1.1` (`check_stock.py` `exit 0`, `4` mã trong kho); audition chờ `HG-2`.
- [x] `[QG6-CRIT-6]`: Đã ghi Alternatives §2b và giải trình `CR-01 / CR-08` tại §2c (`craft_signals.py`).
- [x] `[QG6-CRIT-7]`: Đã render `10/10` frame `v1.1` và HTML mới (`0` missing files).
- [x] `[QG6-CRIT-8]`: Thẻ `S10` `5 s` sạch sẽ dẫn **`The Helicopters of the Vietnam War Explained`** (CTA trung tính theo nền tảng).
- [x] `[QG6-CRIT-9]`: Long `60–90s` N/A cho Short; đã xuất & kiểm đầy đủ bản chuyển động dọc `56.0 s` (`EP03_short_moving_preview.mp4`) theo `03_STYLE_GUIDE.md` §1.4.
- [x] `[QG6-CRIT-10]`: Đồng bộ `short/en/publish/Episode-Research-Notes.md`, sạch `check_stock`/`check_docs`, sẵn sàng sang `QG-7` $\rightarrow$ `HG-2`.
