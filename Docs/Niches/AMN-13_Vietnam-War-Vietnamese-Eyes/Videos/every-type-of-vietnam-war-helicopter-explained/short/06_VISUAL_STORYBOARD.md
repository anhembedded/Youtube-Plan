# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard — Bản ngắn 9:16)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(phễu cho bản dài `The Helicopters of the Vietnam War Explained`, slug `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phân cảnh (`ACTIVE_STORYBOARD_PROFILE`):** `Profile A: Short 9:16` (`1080×1920`, *YouTube Shorts & Facebook Reels*, vùng an toàn bắt buộc `top >= 230 px`, `bottom <= 1382 px`, `right <= 918 px`, `source-tag` tại `y = 238 px`, toàn bộ clip lưu trữ giữ `fit: "contain"` theo [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.2, `0` `T7`, `0` `T8`, `0` `[BAN-06]`, khóa Phương án `3B: H-21`)
- **Ngôn ngữ kịch bản gốc (Baseline Language):** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.5` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.3 (Title synced & PACKAGING-LOCKED, SRC-609), short/04 v1.1 (🟢 PASS), short/en/05 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác & Thực thi (`RULE-06-PRODUCTION-GROUNDING` & `RULE-06-VALUE-ADD-VISUALS`)

**v1.5 — *Subject First — Container Last* (`BP-05`, bỏ `100%` thẻ giấy kem trên Short `9:16`).** Giữ nguyên `10` shot IDs / `5` beat / `56 s` (`T01..T07`). Loại bỏ toàn bộ thẻ giấy kem `#E0D8C6` khỏi bản Short: các ảnh ngang (`VA-32` `S01–03`, `VA-01` `S05/S08`, `VA-29` `S09`) **mở tràn `100%` bề ngang `1080 px`** theo đúng tỷ lệ gốc để bảo toàn trọn hai đầu cánh quạt mà không nhét vào hộp thẻ, đặt tựa chữ `SourceSerif4` (`Flying Banana`, `Twin Rotors`, `H-21 Withdrawn`, `CH-54 Skycrane`) trực tiếp trên dải tối chuyển mềm ở rìa dưới ảnh và lược bỏ văn bản mô tả lặp lời dẫn. `S04` giữ bản đồ tối 4 nhịp, `S07` (`VF-03`) & `S10` (`VF-01`) crop sạch pillarbox tràn full chiều cao `9:16`.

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
| **`S01`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:00 - 0:03 (~3s) | MS → WS · `Spatial Reveal` H-21 bay nghiêng trên nền video tối | Mở chặt `VA-32` (`1.72x` thân cong chữ U) trên nền video `VF-07` làm tối mượt (`30%`), bắt đầu kéo lùi mượt khi T01 vang lên để lộ hình hài `"chuối bay"`, nhãn `Feb 1, 1963 · U.S. Army` hiện đúng nhịp. | [HOOK-CONTRAST] Bắt mắt người xem mobile ngay giây `0.5` bằng thân cong lạ lẫm chuyển động có chủ đích (`Level 4`). | `Spatial Reveal` (`1.72x -> 1.0x`) liên tục suốt `S01–S02` trên nền `VF-07`. | `[Asset có sẵn: assets/images/VA-32_h21-inflight-banana-1963.jpg, assets/clips/VF-07_sanangelo_uh1-skyline-1968.mp4]` `[T1-ARCHIVE]` | BGM-23 · nền video `VF-07` làm tối; giữ màu ảnh gốc. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S02`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:03 - 0:06 (~3s) | WS · tiếp nối S01 (`Layer Reveal`) | Giữ master frame `VA-32` đã mở toàn thân, tựa vàng đồng `H-21C SHAWNEE · 'FLYING BANANA'` (`SourceSerif4`) hiện ở mốc `3.2 s` trực tiếp trên đường kẻ `1px`. | [PROOF] Định danh Flying Banana đúng lúc mắt vừa thấy hết 2 cánh quạt. | Không cut; chữ tên hiện theo lời trên nền `VF-07`. | `[Asset có sẵn: assets/images/VA-32_h21-inflight-banana-1963.jpg, assets/clips/VF-07_sanangelo_uh1-skyline-1968.mp4]` `[T1-ARCHIVE]` | BGM-23 · giữ màu gốc & bảng màu kênh; không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S03`** | B01 · T01 · Meet the Flying Banana, an early American troop transport in the Vietnam War. | 0:06 - 0:08 (~2s) | WS · tiếp nối S01 | Giữ `VA-32` đúng đối tượng T01 đến hết beat trên nền `VF-07`; mở dòng `Early U.S. Army twin-rotor transport` lúc `5.6 s` chuẩn bị chuyển sang bản đồ. | [BREATH] Giữ nhận diện đúng H-21 đến hết T01, tránh cắt sang Huey sai từ neo. | Không cut, chỉ nhịp thở rồi chuyển sang bản đồ tối `1961`. | [Asset có sẵn theo manifest: assets/images/VA-32_h21-inflight-banana-1963.jpg, assets/clips/VF-07_sanangelo_uh1-skyline-1968.mp4] [T1-ARCHIVE] | BGM-23 · giữ màu nguồn. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Liền S01–S03, không hard cut. |
| **`S04`** | B02 · T02 · In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. | 0:08 - 0:15 (~7s) | WS · bản đồ tối `9:16` `Progressive Reveal` | **`8–9.8s` Establish** bản đồ tối trống; **`9.8–11.5s` Focus** bật pin san hô `SAIGON PORT` + `Dec 11, 1961`; **`11.5–13.5s` Context** hiện `8th & 57th Cos.`; **`13.5–15s` Spec Lock** chốt `Twin-rotor H-21C`. Hoàn toàn phía trên phụ đề. | [ORIENTATION] Khám phá từng lớp thông tin đúng lúc narrator kể trên mobile mà không nhồi chữ ở giây `0`. | Push nhẹ `~3%` + 4 tầng *Progressive Reveal* + xung radar tại Sài Gòn. | [T4-EXPLANATORY: Natural Earth Dark Tactical Map 9:16] | BGM-23 · biển `#0E151E`, bờ `#D2A354`, xung `#D94B34`. SFX-04 tùy chọn ở mốc 9.8s | Giữ safe zone x<=918, y=238..1340; pin Saigon & scale bar tách hẳn phụ đề. Cut theo VO. |
| **`S05`** | B02 · T03 · Look at that curved body, with one huge rotor at each end. | 0:15 - 0:21 (~6s) | WS · detail study trên nền video | VA-01 nguyên dáng trên nền `VF-07` làm tối, hai mũi tên vàng mảnh chỉ `FRONT ROTOR` & `AFT ROTOR`; không spotlight dày. | `[PROOF]` Giúp người xem nhận diện ngay đặc điểm kỹ thuật mà lời dẫn vừa miêu tả | Cắt trở lại ảnh toàn thân trên nền chuyển động; giữ 1s nếu cadence cho phép. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg, assets/clips/VF-07_sanangelo_uh1-skyline-1968.mp4]` `[T1-ARCHIVE / T4-EXPLANATORY]` | BGM-23 · bảng chữ `#F4F1EA/#D4A34E`. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S06`** | B03 · T04 · Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat. | 0:21 - 0:28 (~7s) | WS · chữ nổi BP-04 trên nền video thật | Typography `Heavy Piston Engine` (`SourceSerif4`) & san hô `#D94B34` đặt trực tiếp không hộp viền trên nền video `VF-03` làm tối `38%` (gắn tag `Video context: DASPO`), không dùng slide giấy trống. | [PROOF] Nêu giới hạn piston trực tiếp trên nền phim chuyển động mà không giả cấu trúc cơ khí AI. | Cut sang chữ nổi trực tiếp trên `VF-03` đang bay, nhạc hạ nhẹ; không animation cơ khí. | `[Asset có sẵn: assets/clips/VF-03_foulke1524_uh1-laikhe-takeoff.mp4]` `[T4-EXPLANATORY / T1-ARCHIVE]` | BGM-23 · chữ `#F4F1EA/#D94B34` trên `VF-03` làm tối. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S07`** | B03 · T05 · The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions. | 0:28 - 0:36 (~8s) | WS · archival motion trên nền video mờ | VF-03 Huey Lai Khê giữ tỷ lệ nguyên gốc trên chính nền `VF-03` làm mờ tối, chữ `GAS TURBINE ERA` (`#DDA950`) đặt gọn phía dưới khung clip. | [PROOF] Tư liệu Huey minh họa thế hệ mới trên nền video đồng nhất không viền hộp chết. | Chuyển động thật, không zoom/loop; nhạc mở sáng. | `[Asset có sẵn: assets/clips/VF-03_foulke1524_uh1-laikhe-takeoff.mp4]` `[T1-ARCHIVE]` | BGM-23 · bảng màu kênh, giữ màu gốc `VF-03`. SFX-48 tùy chọn | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S08`** | B04 · T06 · By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. | 0:36 - 0:43 (~7s) | WS · callback H-21 trên nền video | VA-01 trở lại trên nền `VF-07` làm tối cùng tiêu đề đỏ san hô `JUNE 1964 · U.S. Army Combat Withdrawal`, ngày ảnh Feb 1963 rõ. | [PROOF] Khép chuyện H-21 trước khi dẫn Long. | Hold đủ T06 trên nền video chuyển động nhẹ, không shutter. | `[Asset có sẵn: assets/images/VA-01_h21-shawnee-flightline-1963.jpg, assets/clips/VF-07_sanangelo_uh1-skyline-1968.mp4]` `[T1-ARCHIVE]` | BGM-23 · chữ `#D94B34/#F4F1EA`. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; source-tag tách phụ đề. Cut theo VO; không flash. |
| **`S09`** | B04 · T07 · The Flying Banana was only the beginning of a very unusual collection of helicopters. | 0:43 - 0:51 (~8s) | WS · mở rộng thế giới máy bay `1080 px` tràn ngang | `VF-04` (`CH-47 Chinook` `0:43–0:46`) -> `VA-12` (`AH-1G Cobra` `0:46–0:48.5`) -> `VA-29` (`CH-54 Skycrane` bụng rỗng *Hill 680* `0:48.5–0:51`), tất cả **phủ trọn `100%` bề ngang `1080 px` không hộp viền** kèm tựa `SourceSerif4` hòa rìa tối dưới khung, giữ nguyên tỷ lệ và nhãn riêng từng nguồn. | [SCALE] Giữ đồng nhất nhịp thị giác tràn ngang `1080 px` trên cả clip phim lẫn ảnh tĩnh cho tới phút kết teaser. | Cắt 3 nhịp ngang `1080 px` nối tiếp trên `VF-04 -> VA-12 -> VA-29`, không flash, không SFX mỗi cut. | `[Asset có sẵn: assets/clips/VF-04_arc31818_ch47-sling-1968.mp4, assets/images/VA-12_ah1g-cobra-camau-1971.jpg, assets/images/VA-29_ch54-hill680-bare-spine-1968.jpg]` `[T1-ARCHIVE]` | Nền tối `#0E1217`; chữ trắng ngà hòa rìa ảnh/clip. BGM-23 · không SFX mặc định | Giữ safe zone x<=918, y=238..1340; tất cả clip/ảnh rộng trọn `1080 px`. |
| **`S10`** | B05 · VO=N/A | 0:51 - 0:56 (~5s) | WS · end card trên nền VF-01 | Title Long chính xác `The Helicopters of the Vietnam War Explained`, CTA trung tính *Watch next on Where They Stood* đặt trực tiếp trên nền video cánh quạt `VF-01` làm tối `38%`. | [ORIENTATION] CTA theo nền tảng trên nền chuyển động điện ảnh tối giản, 5s không thoại. | Giữ chữ tĩnh 5s trên `VF-01` trôi nhẹ, nhạc fade 53–56. | `[Asset có sẵn: assets/clips/VF-01_usmc_medina-rotor-hd-1967.mp4]` `[T4-EXPLANATORY / T1-ARCHIVE]` | BGM-23 · nền `VF-01` `38%`, chữ `#F4F1EA/#D2A354`. không SFX mặc định | Giữ safe zone x<=918, y=238..1340; 5s không VO, fade nhạc cuối. |

---

---

## 2a. Biên đạo Diễn tiến Thị giác (Motion Storyboard — `9:16 Level 3–4`)

| Shot | Ngôn ngữ Diễn tiến | Initial State | Visual Development | Discovery | Final State | Transition Motivation |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01–03`** | *Spatial Reveal* | `VA-32` zoomed `1.72x` vào thân cong chữ U | Kéo lùi mượt + mở chữ `FLYING BANANA` lúc `3.2 s` | Tự thấy dáng cong & 2 rotor bay trên sông Việt | Khung toàn thân ổn định + chú thích `U.S. Army` | Chuyển thẳng vào lịch sử mốc đến (`S04`) |
| **`S04`** | *Progressive Reveal* | Bản đồ tối `9:16` trống (`8–9.8s`) | Bật pin Saigon `Dec 11` $\rightarrow$ mở `8th/57th` $\rightarrow$ chốt `H-21C` | Không ngợp chữ trên màn hình điện thoại nhỏ | Toàn bộ hồ sơ khớp với lời câu `T02` | Trả về sân đỗ `VA-01` để chỉ 2 rotor (`S05`) |
| **`S05`** | *Focus Transfer* | `VA-01` nguyên dáng trên nền `VF-07` | Bật lần lượt mũi tên `FRONT ROTOR` $\rightarrow$ `AFT ROTOR` | Định vị trực quan hai đầu cánh quạt trước/sau | Cả 2 chốt vàng nằm gọn trên bầu trời trống | Mở động cơ piston bên trong (`S06`) |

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
- Kiểm tra trực tiếp trên `short/06_VISUAL_STORYBOARD.md v1.3`: `CR-02..CR-07`, `CR-09..CR-12` đều `none`. Hai tín hiệu còn lại được giải trình cụ thể:
  - **`CR-01` (`JUSTIFIED` · `S01–S10` `WS`):** Trên khung dọc `9:16` (`1080×1920`, vùng an toàn `x <= 918, y: 238..1340`), máy bay nằm ngang giữ cỡ `WS` để không cắt hai đầu rotor (`VA-32/01`) hay tải treo (`VF-04`), nhưng thay đổi luân phiên qua **6 bố cục chức năng trên nền video chuyển động** (*Hero Spatial Reveal `S01–S03` $\rightarrow$ Bản đồ tối 4 nhịp `Dec 1961` `S04` $\rightarrow$ Rotor callouts `S05` $\rightarrow$ Typography trực tiếp trên `VF-03` `S06` $\rightarrow$ Phim thật `VF-03` `S07` $\rightarrow$ Callback/Teaser/End card `S08–S10`*).
  - **`CR-08` (`JUSTIFIED` · `VA-32` ở `S01–S03`, `VF-07` làm nền video):** `S01–S03` là một Master Frame liên tục thực thi *Spatial Reveal* trên `VA-32`, `S04` là bản đồ tối 4 nhịp, `S06` dùng chữ nổi `BP-04` trên video `VF-03`, nên `VA-01` chỉ xuất hiện ở `S05` (rotor) và `S08` (callback 1964) trên nền video `VF-07` đồng bộ. Tiếp tục thay bằng `AO-01` nếu tìm được nguồn sạch trước `HG-2`.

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
- **Bản dựng chuyển động dọc `9:16` đầy đủ (`0:00–0:56` — `v1.5` *Subject First — Container Last* `BP-05`, `0` card giấy & `0` hộp nhỏ):** Đã xuất và kiểm mắt trực tiếp [`short/preview/EP03_short_moving_preview.mp4`](preview/EP03_short_moving_preview.mp4) (`1080×1920`, `24 fps`, `56.0 s`, `11.86 MiB`): mở tràn `100%` bề ngang `1080 px` không khung thẻ cho toàn bộ `S01–03` (`VA-32` -> tựa `Flying Banana` / `H-21C Shawnee`), *Progressive Reveal* 4 tầng trên bản đồ tối `9:16` (`S04`), `VA-01` `1080 px` kèm chỉ dẫn `FRONT -> AFT ROTOR` (`S05`), `VF-07` (`S06`), `VF-03` full-height (`S07`), `VA-01` `1080 px` callback 1964 (`S08`), cụm teaser `S09` trọn bề ngang `1080 px` (`VF-04` `CH-47 Chinook` -> `VA-12` `AH-1G Cobra` -> `VA-29` `CH-54 Skycrane`), và `S10` trên `VF-01` crop sạch `230 px` pillarbox, đo `ebur128` đạt `I: -13.9 LUFS` / `LRA: 1.8 LU` (về `-34.5 M` tại `56 s`).
- **Khung tĩnh & HTML:** Đã render lại `10/10` khung `v1.5` tại [`short/preview/`](preview/) và kiểm [`short/en/06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html).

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
