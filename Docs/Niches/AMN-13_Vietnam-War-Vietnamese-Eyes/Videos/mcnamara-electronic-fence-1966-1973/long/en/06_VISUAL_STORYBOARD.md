# 06 — Phân cảnh & Thiết kế Hình ảnh (Visual Storyboard — Bản dài 16:9)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

> **Cập nhật đồng bộ v3 (`2026-12-21`, `DEF-02`):** Track hình thực tế trong [`produce/VP-047_en/timeline.json`](../../../produce/VP-047_en/timeline.json) (`81` clips, sinh bởi `rebuild_v2.py`) đã thay thế toàn bộ đoạn phim lệch (`VF-02/06/07/09/13`, `VF-10 5–15 s` có thi thể, `VF-12 0–80 s`) bằng `7` đoạn `CC0` NARA/DoD mới (`VF-15a..d` *Bugging the Battlefield*, `VF-16` McNamara, `VF-17` Thailand, `VF-19` DMZ) + `11` ảnh hiện vật `VA-*` (đài bán dẫn, `ADSID` bảo tàng USAF, `IBM 360/65`, `EC-121R`, `Operation Niagara`, xe đạp thồ/Trường Sơn). Chi tiết kiểm khung ghi tại [`assets/MANIFEST.md`](assets/MANIFEST.md) §3.

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`, `30 fps`, **`S01..S22`** đồng bộ **`1:1`** với [`05_SCRIPT.md`](05_SCRIPT.md) `v1.8` & [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) `v1.8`)
- **Hồ sơ Phong cách & Tham chiếu Kênh:** [`03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md) (*Obsidian `#0E1217` / `#0F1216`, Ivory `#F4F1EA`, Bronze `#D4A34E`, Coral `#D94B34`, **`Subject First — Container Last`** & **`0` side-blur***, [D-217](../../../../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)) & [`Channel/Best-Practice-Visuals/README.md`](../../../../Channel/Best-Practice-Visuals/README.md).
- **Tài liệu nguồn đồng bộ:**
  - Script & Voice (`QG-5`): [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.8`, `2619` từ) & [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) (`v1.8`, **`239` clip `T01..T239`**, `17:20.24` VO thuần @ `145.4 WPM` mốc tạm *Chuck Miller* — **ĐÃ ĐO `ffprobe` take thật `Michael Tran` (150.8 WPM)**)
  - Kho tư liệu (`QG-2b`): [`assets/MANIFEST.md`](assets/MANIFEST.md) (**`10` clip `VF-01,03,04,05,09,10,11,12,13,14` `PD-USGov`**, `VA-25/26` thật `ADSID/ACOUSID` *“cây nhiệt đới”*; loại `VF-02/06/07`, `VA-13/15/24`)
  - Thiết kế âm thanh (`QG-6b`): [`06b_AUDIO_DESIGN.md`](06b_AUDIO_DESIGN.md) (`v1.9`, **`39` cue `SIL-01..SIL-39` = `91.80 s`** + **`95.50 s` nhịp thở câu**, `BGM-27`/`BGM-28`, `SFX-54..63`)
- **Ngôn ngữ kịch bản gốc (Baseline Language):** Tiếng Anh
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20` (cập nhật đồng bộ `VP-047_en` `2026-12-21`)
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.9` · `UPSTREAM_VERSIONS: 05 v1.8, 05b v1.8, 06b v1.9` · `MEASURED_RUNTIME: 20:46.54` (`1246.54 s` — đã render preview `VP-047_en`)
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển `QG-7` 5 vai trước 🔴 **HG-2**)
- **Trạng thái:** 🟡 Draft **`v1.9`** — Đồng bộ **`1:1`** với `VP-047_en/timeline.json` (video-first ~`88%` phim tư liệu `VF-*` đã kiểm khung 5s `OVERLAPS: 0`, duy nhất `VA-25` làm hero artifact photo, `SIL-01..SIL-39` = `91.80 s`, `BGM-27/28`, `SFX-54..63`). Chờ Owner duyệt nhịp & âm thanh trước khi xuất `final` `1080p @ 30 fps`.

---

## 1. Nguyên tắc Thị giác & Kỷ luật Thực thi (`v1.8` · `D-217`)

1. **Tỷ lệ khung `VF-01..VF-07` (`320×240`, `4:3`) & `0` Side-Blur:** Hiển thị trong cửa sổ lưu trữ `4:3` trên nền **`#0E1217`** thuần hòa mép ngang mịn (**bỏ `100%` side-blur**), kèm badge `ARCHIVAL FILM` (`dz=0.0`).
2. **Toàn vẹn chứng cứ & `NO-HUMOR ZONE`:** `0` ảnh AI giả tư liệu. **Chỉ `S09` (`B09`, `VF-01`) là ứng viên bật tiếng gốc lịch sử (`8–12 s`, `-6 dB` + limiter)**; `VF-02..VF-07` **`mute`** (`VF-04` bắt buộc `mute` theo `[BAN-02]`/`[BAN-05]`). `0` SFX nổ/súng/máy bay giả trên footage câm. Hạ sạch tông hài tại **`B09/S09`**, **`B11/S11`**, **`B19/S19`**.
3. **Hai cảnh kết chuẩn `EP-06`:** **`S21` (`Selected Sources`, `11 s`, `VO=N/A`)** trên nền `#0F1216` và **`S22` (`Native End Screen` / `B22` Closing CTA)** chừa sạch vùng phải `x > 640` cho thẻ YouTube.
4. **Chống đóng hộp (`Subject First — Container Last`):** Không đóng card viền vàng quanh hiện vật đơn lẻ. Xoay vòng cut/hold theo ý câu; ảnh `CC BY` / `CC BY-SA` (`VA-09..VA-12`, `VA-16..VA-20`) bắt buộc gắn credit gọn góc dưới.
5. **Cảnh báo `Tier C` còn mở:** Chân dung `Robert McNamara` (`VA-23`), `Nguyễn Bá Tòng` (bài `Cựu chiến binh VN` / `QĐND`) chưa tải — nếu chưa duyệt quyền trước TTS/render, giữ caption trung tính hoặc đổi câu nhắc ảnh ở `B19` theo [`05_SCRIPT.md §3`](05_SCRIPT.md).

---

## 2. Phân cảnh Chi tiết (`S01..S22` · Planning Window `18:12.74`)

### `S01` — U Bo — Two Objects, Two Worlds
- **Khớp Beat & Cụm từ neo:** `B01` (`T01–T13`, `13` clip, `150` từ) · *"A transistor radio."*
- **Thời lượng (`Window & ~s`):** 0:00.00 - 0:59.24 (59.24s; VO thật 58.24s + silence 1.0s)
- **Cỡ cảnh & Bố cục:** CU → MS → CU · `VA-11` lệch trái `#0E1217`, cắt `VA-07` full-width, `VF-01` `4:3` `0` side-blur
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [HOOK-CONTRAST] Radio analog minh họa đơn độc, rồi ảnh/footage thực của trung tâm máy tính; màn hình phân biệt illustration và archive. Reveal tên Nguyễn Bá Tòng trên ảnh xác minh được; không giả ảnh ông thời chiến.
- **Mục đích Thị giác:** Một radio đời thường xuất hiện cạnh một dự án khổng lồ; mở nghịch lý và giới thiệu người kể chuyện thực sự ngay trong phút đầu.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-11` (radio minh họa) + `VA-07` (đường Trường Sơn) + `VF-01` (`mute`, bối cảnh) · `[T2-ILLUSTRATIVE]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-23 motif A (plucked soft + air) — tiết chế, không trailer hit · SFX-54 (radio trừu tượng rất ngắn, chỉ trên `VA-11`, tắt khi lời vào) + room tone nhẹ · **Khoảng không lời:** `SIL-01` (1.0s) — Hold 2 vật (radio minh họa + trung tâm máy tính) trước câu hỏi mở đầu
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S02` — A Billion-Dollar Proposal — What Was the Bet?
- **Khớp Beat & Cụm từ neo:** `B02` (`T14–T24`, `11` clip, `153` từ) · *"Meet Robert McNamara, America's secretary of defense."* · **[CTA #1: Early Soft CTA liền mạch, không sting]**
- **Thời lượng (`Window & ~s`):** 0:59.24 - 1:57.16 (57.92s; VO thật 57.12s + silence 0.8s)
- **Cỡ cảnh & Bố cục:** MCU → Bản đồ khái quát VN–Lào–Thái Lan (`D-147`) · `INITIAL ESTIMATE · 1966` (`dz=0.0`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [ORIENTATION] Chân dung McNamara và bản đồ khái quát Việt Nam–Lào–Thái Lan, không chấm vị trí thiết bị. Mốc $1B ghi INITIAL ESTIMATE · 1966; không dùng tổng chi thực tế. Không hiển thị cả biểu đồ kết quả từ đầu.
- **Mục đích Thị giác:** Cung cấp giá trị sớm: giải thích quy mô, thời điểm và lời hứa; thiết lập góc nhìn kênh, CTA nhẹ rồi chuyển sang nguồn gốc.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-02` (`mute`, nền thay tạm `VA-23` McNamara) + `VA-04` (ống cảm biến) + `VA-08` (đường Trường Sơn) · `[T1-ARCHIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-23 motif B (discovery) — hạ nhẹ dưới cụm `initial estimate` & Early Soft CTA · `0` SFX sting ở CTA; room tone liền mạch · **Khoảng không lời:** `SIL-02` (0.8s) — Nhịp thở ngắn sau Early Soft CTA trước khi quay về năm 1966
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S03` — The Problem That Wouldn't Go Away
- **Khớp Beat & Cụm từ neo:** `B03` (`T25–T36`, `12` clip, `131` từ) · *"By early nineteen sixty-six, Operation Rolling Thunder, the American bombing campa..."*
- **Thời lượng (`Window & ~s`):** 1:57.16 - 2:54.18 (57.02s; VO thật 55.52s + silence 1.5s)
- **Cỡ cảnh & Bố cục:** WS → MS · Cửa sổ `4:3` `0` side-blur xen kẽ ảnh `VA-14` toàn ngang
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [CONTEXT] Tư liệu Rolling Thunder đã duyệt và ảnh McNamara; đổi từ cảnh rộng sang chi tiết báo cáo, rồi bản đồ khái quát nguồn cung. Không đồng nhất ảnh bất kỳ với một sự kiện cụ thể.
- **Mục đích Thị giác:** Khán giả hiểu tại sao ý tưởng có sức hấp dẫn trước khi phán xét; đưa con người, bối cảnh và giới hạn nhận thức thay vì chế nhạo.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-03` (`mute`, 1966) + `VF-05` (`mute`, 1966) + `VA-14` (đường Trường Sơn) · `[T1-ARCHIVE]` + `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-25 neutral low pulse — giảm độ bận khi nhắc chiến tranh · `0` SFX nổ/máy bay; room tone `SFX-25` (-36 dB) chỉ khi nối take · **Khoảng không lời:** `SIL-03` (1.5s) — Khoảng nhìn ảnh bối cảnh cuối beat — không VO, không SFX
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S04` — Scientists Enter the Picture
- **Khớp Beat & Cụm từ neo:** `B04` (`T37–T50`, `14` clip, `153` từ) · *"One of the people who proposed a barrier was Roger Fisher, a Harvard law professor."*
- **Thời lượng (`Window & ~s`):** 2:54.18 - 3:58.78 (64.60s; VO thật 63.60s + silence 1.0s)
- **Cỡ cảnh & Bố cục:** Đồ họa tối giản 2 cách hình dung: hàng rào giấy vs. mạng thông tin (`#0E151E`, `dz=0.0`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [EXPLAINER] Hai cách hình dung trừu tượng: hàng rào trên giấy và một mạng thông tin. Đồ họa tối giản, không bản thiết kế, không thông số triển khai. Ảnh/tài liệu JASON chỉ dùng nếu xác minh đúng.
- **Mục đích Thị giác:** Chuyển từ vấn đề sang một lựa chọn thực sự, không đọc lịch sử theo kiểu danh sách; làm rõ JASON là nhóm nghiên cứu.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-05` (`mute`) + `VF-06` (`mute`, cắt bỏ intro BMEWS) + đồ họa `T4` hai nhánh · `[T4-EXPLANATORY]` + `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-25 analytical — chuyển sắc tò mò, không tick theo chữ · `0` tick theo chữ; khoảng thoáng tự nhiên · **Khoảng không lời:** `SIL-04` (1.0s) — Cho mắt so sánh 2 nhánh (hàng rào giấy vs. mạng thông tin)
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S05` — A Name for Every Folder
- **Khớp Beat & Cụm từ neo:** `B05` (`T51–T64`, `14` clip, `139` từ) · *"In September nineteen sixty-six, Lieutenant General Alfred Starbird was put in cha..."*
- **Thời lượng (`Window & ~s`):** 3:58.78 - 4:56.40 (57.62s; VO thật 56.72s + silence 0.9s)
- **Cỡ cảnh & Bố cục:** MS · Nhãn hồ sơ xuất hiện tuần tự, tách 2 nhánh trên canvas `#0E1217` (không đóng hộp đơn lẻ)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [COMIC-TIMING] Tên mã xuất hiện lần lượt như vài nhãn hồ sơ, rồi nhóm lại thành hai nhánh PHYSICAL BARRIER / ELECTRONIC SURVEILLANCE. Không biến thành timeline dài; bản đồ khái quát không chi tiết.
- **Mục đích Thị giác:** Nhịp vui sau giải thích, nhưng kết thúc bằng orientation quan trọng: physical barrier không đồng nghĩa Igloo White.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-07` (`mute`, cắt bỏ intro NATO 1963) + đồ họa nhãn hồ sơ `PHYSICAL BARRIER / ELECTRONIC SURVEILLANCE` · `[T4-EXPLANATORY]` + `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-24 dry wit (nhẹ) — chỉ quanh joke `filing cabinet`, thưa khi phân nhánh · `SFX-28` tiếng giấy rất khẽ (chỉ nếu có chuyển động hồ sơ); `0` laugh track · **Khoảng không lời:** `SIL-05` (0.9s) — Comedy pause sau joke `filing cabinet` — không laugh track
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S06` — The Difference Between Hearing and Seeing
- **Khớp Beat & Cụm từ neo:** `B06` (`T65–T84`, `20` clip, `145` từ) · *"Let's play a little game."*
- **Thời lượng (`Window & ~s`):** 4:56.40 - 5:56.96 (60.56s; VO thật 58.56s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Plate minh họa phòng ngủ (dấu hỏi trước đáp án) → cut `VA-03`/`VA-04` (`contain`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [VIEWER-INFERENCE] Minh họa phòng ngủ trung tính; cho thấy biểu tượng dấu hỏi trước khi hiện đáp án. Sau đó ảnh hiện vật bảo tàng hoặc illustration hình dáng tổng thể, không sơ đồ tháo gỡ/cấu tạo/độ nhạy. Khi nhắc mìn, cắt sang hình tôn trọng con người, không đặc tả.
- **Mục đích Thị giác:** Khán giả tham gia bằng thử nghiệm vô hại, tự phát hiện ý nghĩa của dữ liệu; đưa thuật ngữ dễ hiểu, không kỹ thuật vận hành.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-03` (thả cảm biến `1967`) + `VA-04` (ống thả `Igloo White`) + `VA-13` (bối cảnh cảm biến rừng) · `[T1-ARCHIVE]` + `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Tắt nhạc hoàn toàn ở ví dụ phòng ngủ (`SIL-06`) → trở lại neutral/restrained cuối beat · `TBD-Night-window` (tiếng động gia đình nguyên bản không nhận dạng nguồn) trước `SIL-06` · **Khoảng không lời:** `SIL-06` (2.0s) — Discovery pause sau tiếng động ngoài phòng ngủ để khán giả tự đoán
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S07` — A Computer With Its Own Building
- **Khớp Beat & Cụm từ neo:** `B07` (`T85–T95`, `11` clip, `137` từ) · *"Across the Mekong from Laos, in Nakhon Phanom, Thailand, was the center of Igloo W..."*
- **Thời lượng (`Window & ~s`):** 5:56.96 - 6:51.82 (54.86s; VO thật 53.36s + silence 1.5s)
- **Cỡ cảnh & Bố cục:** WS → CU · Bản đồ rộng `Nakhon Phanom` (`D-147`) + ảnh `IBM 360/65` ghi rõ `CC BY-SA 4.0`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [SCALE/REVEAL] Ảnh trung tâm Task Force Alpha và IBM nếu có nguồn đúng; không mô phỏng giao diện nhận dạng, quy trình tác chiến, bản đồ tọa độ hoặc thời gian phản ứng. Trên màn hình minh họa chỉ có một reading và dấu hỏi, ghi rõ illustration.
- **Mục đích Thị giác:** Đổi tầm nhìn từ vật nhỏ sang một môi trường làm việc khổng lồ; khán giả thấy giới hạn màn hình thời kỳ đó.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-09`/`VA-17` (`IBM 360/65`, `CC BY-SA 4.0`) + `VA-10`/`VA-18` (tủ máy `CC BY 2.0`) + `VA-01`/`VA-21` (`EC-121`) · `[T6-CONTEMPORARY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-25 industrial scale (phiên bản khác B03/B04) — không hum đều xuyên chương · `SFX-55` (hum phòng máy minh họa rất nhẹ trên plate `IBM 360/65`, tắt trước punchline) · **Khoảng không lời:** `SIL-07` (1.5s) — Reveal quy mô phòng máy `IBM 360/65` trước punchline `own office`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S08` — Seriously? That Was a Design Proposal?
- **Khớp Beat & Cụm từ neo:** `B08` (`T96–T109`, `14` clip, `132` từ) · *"An American officer in nineteen seventy-one compared the electronic network to a p..."*
- **Thời lượng (`Window & ~s`):** 6:51.82 - 7:44.58 (52.76s; VO thật 51.76s + silence 1.0s)
- **Cỡ cảnh & Bố cục:** MS · Cắt dứt sang sketch hài dán nhãn `PROPOSED / ABANDONED`, hạ sạch tông hài ở câu cuối
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [CONTRAST] Chuyển từ ảnh phòng máy sang sketch hài không có cấu tạo kỹ thuật; nhãn PROPOSED / ABANDONED. Minh họa pinball đời thường, không mô phỏng chiến trường thành game. Kết bằng ảnh yên tĩnh để trả nhịp.
- **Mục đích Thị giác:** Một câu chuyện hài tỉnh bơ cho thấy trí tưởng tượng kỹ sư và bối cảnh địa phương; không biến thành giai thoại sai về thiết bị đã triển khai.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-09` (tạo tương phản từ phòng máy) + sketch minh họa `PROPOSED / ABANDONED` + đồ họa pinball đời thường · `[T2-ILLUSTRATIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-24 dry wit nhẹ → hạ hoàn toàn trước câu cuối chuyển `B09` · `0` cartoon SFX / boing / shutter / laugh track · **Khoảng không lời:** `SIL-08` (1.0s) — Deadpan pause sau joke email hủy dự án, hạ sạch tông hài trước `B09`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S09` — The Wall That Didn't Become the Whole Story
- **Khớp Beat & Cụm từ neo:** `B09` (`T110–T122`, `13` clip, `144` từ) · *"Work on the physical barrier began in nineteen sixty-seven."*
- **Thời lượng (`Window & ~s`):** 7:44.58 - 8:46.34 (61.76s; VO thật 59.76s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** WS `4:3` `VF-01` `0` side-blur → 2 nhánh `PHYSICAL BARRIER FADES / ELECTRONIC NETWORK CONTINUES`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [TRANSITION] Tư liệu DMZ và Khe Sanh đã xác minh ở mức bối cảnh, không mô tả vị trí, diễn biến tác chiến hoặc hiệu quả từng đòn; thẻ 1967–1969 chỉ hiện mốc liên quan. Sau đó hai nhánh visual: physical barrier fades / electronic network continues.
- **Mục đích Thị giác:** Giải quyết số phận phần hàng rào vật lý sớm, chuyển sang điện tử; tránh nhầm thời điểm kết thúc.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-01` (**ứng viên archival audio `8–12 s`** Khe Sanh, `-6 dB` + limiter) + `VA-05` (`750×536`, khung vừa) + `VA-24` (Melvin Laird bối cảnh `1968–69`) · `[T1-ARCHIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** NO-HUMOR ZONE: BGM-09 tối giản hoặc im hẳn khi nhắc Khe Sanh, không drone dọa nạt · **Ứng viên `VF-01` archival audio (`8–12 s`, `-6 dB` + limiter, nhãn `Archival Audio · U.S. DoD DIMOC`)**; `0` SFX giả · **Khoảng không lời:** `SIL-09` (2.0s) — NO-HUMOR ZONE — khoảng lặng sau Khe Sanh trước chuyển chính sách
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S10` — Across the Mekong — Trường Sơn
- **Khớp Beat & Cụm từ neo:** `B10` (`T123–T134`, `12` clip, `124` từ) · *"Trường Sơn."*
- **Thời lượng (`Window & ~s`):** 8:46.34 - 9:38.76 (52.42s; VO thật 49.92s + silence 2.5s)
- **Cỡ cảnh & Bố cục:** Bản đồ khái quát `Trường Sơn` → montage tĩnh chậm các ảnh đường rừng & xe đạp thồ (`D-217`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [POV-SHIFT] Bản đồ khu vực rộng, chuyển sang ảnh núi/rừng/đường và chân dung công nhân đường nếu nguồn phù hợp; không truy vết chi tiết tuyến hoặc phương thức vận tải. Cho thấy Trường Sơn là dãy núi gắn với một mạng đường, không chỉ một con đường.
- **Mục đích Thị giác:** Đưa điểm nhìn Việt Nam thành trải nghiệm không gian và con người; mở chương bằng hình và âm thanh thay vì câu hỏi mới.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-07`, `VA-08`, `VA-14`, `VA-15`, `VA-22` (đường Trường Sơn, ảnh dọc `contain`) + `VA-06`/`VA-16` (xe đạp thồ `CC0`/`CC BY-SA 4.0`) · `[T1-ARCHIVE]` + `[T6-CONTEMPORARY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-10 motif `Trường Sơn` mở ấm dần — không nhạc khải hoàn · Room tone / ambience rừng thiết kế (`-34..-36 dB`, ghi rõ thiết kế, không radio giả) · **Khoảng không lời:** `SIL-10` (2.5s) — Ambient/motif mở sang không gian dãy núi `Trường Sơn` không thoại
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S11` — Work That Had to Continue
- **Khớp Beat & Cụm từ neo:** `B11` (`T135–T141`, `7` clip, `105` từ) · *"A road doesn't repair itself."*
- **Thời lượng (`Window & ~s`):** 9:38.76 - 10:19.24 (40.48s; VO thật 38.48s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** MS chậm, tôn trọng con người, giữ ảnh đủ lâu; `0` ảnh thương vong gây sốc
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [HUMAN-SCALE] Ảnh lưu trữ đúng bối cảnh người sửa đường, rừng và đường hư hại. Không chọn ảnh thương vong để sốc; không nhầm ảnh minh họa với hình của một nhân vật cụ thể. Giữ ảnh đủ lâu để người xem quan sát người lao động.
- **Mục đích Thị giác:** Khoảng lặng cảm xúc, cho thấy stakes con người; không lặp luận điểm bằng lời giảng.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-08`, `VA-15`, `VA-22` (đường rừng Trường Sơn) + `VF-04` (**BẮT BUỘC `MUTE`** theo `[BAN-02]`/`[BAN-05]`) · `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** NO-HUMOR ZONE: BGM-09 thưa, rút về room tone ở câu thương vong · Room tone `SFX-25` (-36 dB); `0` tiếng nổ giả, `VF-04` **bắt buộc `MUTE`** · **Khoảng không lời:** `SIL-11` (2.0s) — Emotional pause (NO-HUMOR ZONE) — nhạc rút về room tone
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S12` — Meet Nguyễn Bá Tòng
- **Khớp Beat & Cụm từ neo:** `B12` (`T142–T150`, `9` clip, `128` từ) · *"Tòng was serving with a Trường Sơn engineering unit in nineteen seventy, at a plac..."*
- **Thời lượng (`Window & ~s`):** 10:19.24 - 11:10.32 (51.08s; VO thật 50.08s + silence 1.0s)
- **Cỡ cảnh & Bố cục:** Placeholder/caption lịch sự tên `Nguyễn Bá Tòng · U Bò 1970` trên nền bối cảnh, không giả ảnh nhân vật
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [HUMAN-ANCHOR] Chân dung xác minh được của Nguyễn Bá Tòng, mốc U Bò 1970 trong chữ nhỏ; ảnh minh họa bối cảnh khác gắn nhãn. Không dựng lại hành động nhận dạng/thao tác ngoài thực địa.
- **Mục đích Thị giác:** Trả lại chủ thể đã gieo ở mở đầu; giới thiệu ngắn, rõ vì sao lời kể của ông quan trọng, không hư cấu tâm lý.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-14` + `VA-22` (bối cảnh `U Bò` minh họa có nhãn) · **Lưu ý `Tier C`:** chân dung `Nguyễn Bá Tòng` chưa tải (chờ duyệt quyền) · `[T1-ARCHIVE]` + `[Tier C Pending]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-23 discovery trở lại rất nhẹ — không trailer hit · `0` SFX; ưu tiên nghe rõ phát âm `Nguyễn Bá Tòng` & `U Bò` · **Khoảng không lời:** `SIL-12` (1.0s) — Nhịp thở trước khi nhắc tên `Nguyễn Bá Tòng · U Bò 1970`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S13` — The Museum Label That Wasn't There
- **Khớp Beat & Cụm từ neo:** `B13` (`T151–T164`, `14` clip, `115` từ) · *"One thing I appreciate about museums is the little label."*
- **Thời lượng (`Window & ~s`):** 11:10.32 - 12:00.16 (49.84s; VO thật 47.84s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Full-screen `#0E1217` — để hình tự kể `2 s` trước khi hiện nhãn `cây nhiệt đới` sau câu hỏi
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [OBJECT-REVEAL] Ảnh hiện vật cây nhiệt đới đã xác minh, nếu không có dùng illustration đánh dấu. Bố cục full-screen, reveal nhãn tên sau 2s. Không mô tả thu hồi, vô hiệu hóa hoặc mổ thiết bị.
- **Mục đích Thị giác:** Visual reveal: cảm nhận sự khác biệt giữa hiện vật đã có chú thích và sự không chắc chắn khi gặp vật lạ; không kể chi tiết kỹ thuật.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-04` (ống cảm biến) + `VA-13` (hiện vật bảo tàng CIA PD) + khoảng reveal nhãn `2 s` · `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-23 thưa, giữ tò mò, dứt gọn cuối câu cắt sang radio · Room tone nhẹ trong `SIL-13`; `0` âm cơ khí giả · **Khoảng không lời:** `SIL-13` (2.0s) — Discovery pause để khán giả tự nhìn hiện vật trước nhãn `cây nhiệt đới`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S14` — The Radio Returns — The Account, Not a Verdict
- **Khớp Beat & Cụm từ neo:** `B14` (`T165–T178`, `14` clip, `165` từ) · *"The radio."*
- **Thời lượng (`Window & ~s`):** 12:00.16 - 13:07.80 (67.64s; VO thật 65.84s + silence 1.8s)
- **Cỡ cảnh & Bố cục:** Split/match-cut sạch không viền vàng · thẻ nhỏ `Vietnamese veteran account, published 2022` (`dz=0.0`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [PAYOFF] Đặt radio và ảnh thiết bị trong hai khung hoặc nối hình bằng match cut. Thẻ nhỏ 'Vietnamese veteran account, published 2022'. Không sơ đồ trận địa, vị trí, khoảng cách, trình tự hành động, loại máy bay/bom, hoặc hình tái dựng trận đánh. Forest archive chỉ làm bối cảnh có nhãn.
- **Mục đích Thị giác:** Payoff chính: đưa giai thoại đúng mức chứng cứ, đủ rõ và có sự tương phản; không giảng lại nguyên lý hay mô phỏng quy trình đánh lừa.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-11`/`VA-12` (đài bán dẫn minh họa `CC BY-SA 2.0` / `CC BY 2.0`) match-cut với `VA-13` + `VA-07` · `[T2-ILLUSTRATIVE]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-23 rút nhịp khi chuyển sang hệ quả; không stinger thắng lợi · `SFX-54` reprise rất ngắn trên `VA-11/12` rồi rút ngay; `0` fake broadcast / tiếng bom · **Khoảng không lời:** `SIL-14` (1.8s) — Giữ hình sau câu kết quả giai thoại, tách rõ trước thành ngữ
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S15` — People, Not Just Gadgets
- **Khớp Beat & Cụm từ neo:** `B15` (`T179–T189`, `11` clip, `132` từ) · *"Some veterans describe road crews making use of stone left behind by the very dest..."*
- **Thời lượng (`Window & ~s`):** 13:07.80 - 14:01.78 (53.98s; VO thật 52.48s + silence 1.5s)
- **Cỡ cảnh & Bố cục:** MS → Card văn bản tối giản trích dẫn 1 dòng nguồn `2004`, không tái dựng chiến trường
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [CONTEXT/CONTRAST] Hình người sửa đường có xuất xứ, đất đá và rừng bị hư hại; chuyển sang ảnh bài Air Force & Space Forces đúng thời kỳ xuất bản, không minh họa kỹ thuật đối phó/giả lập chiến trường.
- **Mục đích Thị giác:** Mở rộng câu chuyện từ nghịch lý radio đến công việc và suy nghĩ của con người; nối hai nguồn thay vì nhồi mẹo chiến trường.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-16` (`CC BY-SA 4.0`) + `VA-06` (`CC0`) + `VA-07` + card trích dẫn hồi cứu `Air Force Association (2004)` · `[T6-CONTEMPORARY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-10 trung tính ấm — không hiệu ứng chiến trường · `0` SFX nổ hoặc máy phát · **Khoảng không lời:** `SIL-15` (1.5s) — Để ảnh đường & người lao động tự kể, không punchline
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S16` — The Scoreboard on Paper
- **Khớp Beat & Cụm từ neo:** `B16` (`T190–T204`, `15` clip, `153` từ) · *"Six thousand."*
- **Thời lượng (`Window & ~s`):** 14:01.78 - 15:05.78 (64.00s; VO thật 62.00s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Full-width `#0E151E` · mở dần `3` stage, chữ lớn đọc rõ trên điện thoại, tách biệt `DISPUTED ESTIMATES`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [VIEWER-INFERENCE / DATA] Hiện ba mức báo cáo lần lượt (6,000; 10,000; 20,000), luôn giữ nhãn REPORTED DESTROYED OR DAMAGED, theo mùa khô; không gán toàn bộ cho Igloo White. Sau hold, hiện riêng điều chỉnh Senate và CIA/DIA nếu đã kiểm, nhãn DISPUTED ESTIMATES / NOT VERIFIED TOTALS; không trộn chung đơn vị. Nếu chữ nhỏ, chia hai cảnh.
- **Mục đích Thị giác:** Payoff tuyến kết quả: để khán giả đọc con số trước, phát hiện khoảng cách giữa reported/verified; dùng joke văn phòng, không châm biếm thương vong.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** Đồ họa `T4` ba mức báo cáo (`6,000` / `10,000` / `20,000` — luôn giữ nhãn `REPORTED DESTROYED OR DAMAGED`) + khung riêng điều chỉnh `Senate ~30%` / `CIA/DIA ~75%` · `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-25 thưa, bỏ tick từng số; lắng xuống sau joke `spreadsheet` · `0` tick từng số; `0` SFX sau câu đùa `spreadsheet` · **Khoảng không lời:** `SIL-16` (2.0s) — Để khán giả tự đọc chart `6k/10k/20k` trước câu hỏi `spreadsheet`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S17` — The Network Beyond the Numbers
- **Khớp Beat & Cụm từ neo:** `B17` (`T205–T215`, `11` clip, `135` từ) · *"It was still growing."*
- **Thời lượng (`Window & ~s`):** 15:05.78 - 15:58.50 (52.72s; VO thật 50.72s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Callback bản đồ `B02` (đổi nhãn) → ảnh đường rừng Trường Sơn & người lao động
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [RECONTEXTUALIZATION] Bản đồ khái quát từ B02 trở lại với nhãn NETWORK CONTINUED; không vẽ chiến thuật, tuyến né, ngụy trang, số liệu đường nếu chưa xác minh. Chuyển người làm đường và phương tiện lưu trữ không gán nhầm địa điểm.
- **Mục đích Thị giác:** Mở rộng từ scoreboard đến lịch sử, không khẳng định phiến diện mọi biện pháp vô hiệu. Trả motif bản đồ và con người.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** Bản đồ khái quát `B02` trở lại (`NETWORK CONTINUED`) + `VA-14` + `VA-08` + `VA-22` · `[T4-EXPLANATORY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-10 motif `Trường Sơn` reprise có chiều sâu (không triumph) · Room tone nhẹ trong `SIL-17` · **Khoảng không lời:** `SIL-17` (2.0s) — Non-VO tư liệu người và đường Trường Sơn trước khi chuyển `1972`
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S18` — The Machines Go Quiet
- **Khớp Beat & Cụm từ neo:** `B18` (`T216–T222`, `7` clip, `76` từ) · *"By nineteen seventy-two, Commando Hunt was coming to an end."*
- **Thời lượng (`Window & ~s`):** 15:58.50 - 16:33.06 (34.56s; VO thật 32.56s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Dissolve chậm từ phòng máy/máy bay sang mốc `1972–1973`, nền `#0E1217` sạch
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [RESOLUTION] Mốc 1972–73, ảnh tài liệu Hiệp định Paris đã xác minh; dissolve từ phòng máy lưu trữ đã gắn nhãn sang hiện vật, không tái dựng việc tháo máy cụ thể khi thiếu tư liệu.
- **Mục đích Thị giác:** Khép tiến trình thời gian, cho cảm xúc chuyển từ ồn ào công nghệ sang lịch sử con người; không đọc thêm danh sách số liệu.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VF-02` (`mute`) + `VA-01` (`EC-121`) + card mốc `1972–1973 · Paris Peace Accords` · `[T1-ARCHIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-25 lắng dần về texture thưa rồi tan · `0` card-close / shutter · **Khoảng không lời:** `SIL-18` (2.0s) — Nhạc lắng xuống texture thưa khi công nghệ khép lại
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S19` — The Man in the Photograph
- **Khớp Beat & Cụm từ neo:** `B19` (`T223–T230`, `8` clip, `104` từ) · *"Here is Nguyễn Bá Tòng beside one of those remarkable objects in a museum."*
- **Thời lượng (`Window & ~s`):** 16:33.06 - 17:15.54 (42.48s; VO thật 40.48s + silence 2.0s)
- **Cỡ cảnh & Bố cục:** Tập trung chủ thể, không khung huân chương giả, `NO-HUMOR ZONE`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [HUMAN RESOLUTION] Ảnh Nguyễn Bá Tòng cùng hiện vật chỉ dùng nếu xác minh identity/caption/rights; không dùng ảnh không rõ nguồn. Tập trung chủ thể, tránh khung thưởng huân chương giả.
- **Mục đích Thị giác:** Khép tuyến Nguyễn Bá Tòng và định vị nhân văn, không tạo giật gân hoặc suy đoán ngày vinh danh.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-13` (hiện vật) + `VA-06` (`CC0`) · **Lưu ý `Tier C`:** ảnh ông `Nguyễn Bá Tòng` cùng hiện vật chưa tải — nếu không duyệt quyền sẽ đổi câu dẫn theo `05_SCRIPT §3` · `[T1-ARCHIVE]` + `[Tier C Pending]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** NO-HUMOR ZONE: BGM-10 ấm trung tính, không epic · `0` hiệu ứng giả ghi âm nhân vật · **Khoảng không lời:** `SIL-19` (2.0s) — NO-HUMOR ZONE — khoảng lặng nhân văn trên hiện vật/tư liệu
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S20` — One Object, A Different Way to See It
- **Khớp Beat & Cụm từ neo:** `B20` (`T231–T237`, `7` clip, `76` từ) · *"So we end up with two objects."*
- **Thời lượng (`Window & ~s`):** 17:15.54 - 17:47.34 (31.80s; VO thật 28.80s + silence 3.0s)
- **Cỡ cảnh & Bố cục:** Callback 2 vật (`radio` + `cảm biến`), kết full-width sạch `#0E1217`, không viền vàng
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [MOTIF / FINAL IMAGE] Trở lại radio + hiện vật bảo tàng, phân biệt radio minh họa không phải vật gốc. Cắt sang ảnh cuối full width, không viền vàng hoặc montage nhắc lại toàn bộ. Sau 3s chuyển thẻ nguồn gọn khi cần.
- **Mục đích Thị giác:** Kết bằng trải nghiệm và một phản chiếu có cá tính, không rao giảng; trả callback tiếng động đời thường một lần, chừa hình kết.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `VA-12`/`VA-19`/`VA-20` (radio minh họa) + `VA-13` (cảm biến) + `VA-06` (`CC0`) full-width cuối · `[T2-ILLUSTRATIVE]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-22/23 reprise ấm, nhường khoảng thở ở `SIL-20` · Callback tiếng động đời thường cực khẽ từ `B06` (nếu phù hợp sau audition); `0` âm đóng sách · **Khoảng không lời:** `SIL-20` (3.0s) — Final image hold full-width trước thẻ nguồn & End Screen
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

### `S21` — Selected Sources (`VO=N/A`)
- **Khớp Beat & Cụm từ neo:** Nguồn chọn lọc (`05_SCRIPT.md §3`, không đọc thành VO)
- **Thời lượng (`Window & ~s`):** 17:47.34 - 17:58.34 (11.00s)
- **Cỡ cảnh & Bố cục:** Thẻ chữ tối giản trên nền `#0F1216`, nhóm ngắn dễ đọc trên điện thoại
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Nguồn FRUS 1964–68, Air & Space Forces Magazine (2004), Cựu chiến binh VN (2022), QĐND, PD-USGov / CC BY attributions
- **Mục đích Thị giác:** `[TRANSPARENCY]` Chứng cứ hậu trường (`Evidence Behind the Story`)
- **Chuyển động Máy & Đồ họa:** `STATIC_HOLD` sạch, không hiệu ứng chạy chữ
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Obsidian `#0F1216` + Ivory `#F4F1EA` · BGM-22/23 fade mỏng, `0` SFX
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Chừa sạch biên điện thoại

### `S22` — Closing CTA — Native End Screen
- **Khớp Beat & Cụm từ neo:** `B22` (`T238–T239`, `2` clip, `22` từ) · *"If you'd like to discover more stories through Vietnamese eyes, subscribe to Where..."* · **[CTA #2: Closing CTA + Native End Screen]**
- **Thời lượng (`Window & ~s`):** 17:58.34 - 18:12.74 (14.40s; VO thật 6.40s + silence 0.0s + tail 8.0s)
- **Cỡ cảnh & Bố cục:** End screen sạch, không chữ đè vùng thẻ Subscribe/Playlist thực của Studio
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [END-SCREEN] Nền tối sạch, chủ thể/motif nhỏ ở trái chỉ nếu không tranh chấp native end screen. Playlist và subscribe theo vùng safe zone thực của Studio; không mặc định S30 cũ.
- **Mục đích Thị giác:** CTA riêng sau kết cảm xúc; nghỉ ngắn trước khi mời theo dõi, không bóp phần kết hoặc kéo dài bằng thoại.
- **Chuyển động Máy & Đồ họa:** Cắt theo ý câu (`3–8 s`/ảnh tĩnh), ưu tiên footage thật; `0` side-blur, tách text ở lớp `dz=0.0`
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** Nền tối `#0F1216` sạch, motif radio mờ bên trái (`x < 640`), chừa sạch `x > 640` cho native YouTube End Screen · `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** BGM-11 hoặc reprise fade tự nhiên dưới End Screen — `0` SFX · `0` SFX · **Khoảng không lời:** `—` (0.0s) — Không có silence cue ngoài tail End Screen
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` hoặc Hard Cut theo nhịp ý · Safe Zone phụ đề đáy sạch

---

## 3. Thực thi Hình ảnh Đồng bộ `VP-047_en` `v1.9` (`20:46.54`)

> Mục này là **nguồn sự thật hiện hành** khớp `1:1` với `produce/VP-047_en/timeline.json` và bản preview đã render (`mcnamara-electronic-fence-1966-1973_preview.mkv`, `20:46.54`). Các mục `S01..S22` ở §2 giữ làm dấu vết lập kế hoạch `v1.8`.

### 3.1 Cấu trúc Video-First & Hero Plates
- **Phim tư liệu thật (`57/65` ≈ `88%` clip):** dùng `10` clip `PD-USGov` đã kiểm khung từng 5 giây (`OVERLAPS: 0`).
  - **Khoảng lỗi đã loại bỏ hoàn toàn:** `VF-01 @ 14–23s & 34–53s` (talking head), `VF-03 @ 34–43s` (màn xanh camera slate `BEN CAT - LONG THANH`), `VF-09 @ 34–43s` (khung tối), `VF-10 @ 14–28s` (cảnh nhạy cảm), `VF-12 @ 62–90s` (bục phát biểu LBJ), `VF-13 @ 72–90s` (banner Airborne).
- **Hero artifact photo duy nhất:** `PL_SPLIT_B13_SENSOR` (`BP-11`, dùng ảnh thật **`VA-25`** `ADSID/ACOUSID` *“cây nhiệt đới”* từ National Museum of the U.S. Air Force, `PD-USGov`). Đã loại hẳn `VA-13` (CIA Elephant Counter).
- **Tấm nền bắt buộc theo `Best-Practice-Visuals`:** `PL_B02_OPENING_TITLE` (`BP-09`), `PL_MAP_OVERVIEW` & `PL_MAP_CORRIDOR` (`BP-10`, dữ liệu thật `Natural Earth ne_50m`, đủ nhãn `HOANG SA` / `TRUONG SA` / `BIEN DONG / EAST SEA` theo `D-147`), biểu đồ `B16` không viền đè trực tiếp trên video, `OV_S21` (`Selected Sources`), `OV_S22` (`BP-12` Native End Screen).

### 3.2 Khoảng nghỉ & Nhịp âm thanh đồng bộ
- Toàn bộ **`39` khoảng nghỉ đạo diễn `SIL-01..SIL-39` (`95.80 s`)** + **`95.50 s` nhịp thở câu** + nhạc nền **`BGM-27`/`BGM-28`** + **`SFX-54..63`** được liệt kê chi tiết tại [`06b_AUDIO_DESIGN.md §3`](06b_AUDIO_DESIGN.md).
- **Lưu ý trước bản `final`:** Phụ đề nhúng trong preview hiện là `50` anchor cue; trước khi render `final 1080p @ 30 fps` sẽ sinh lại SRT đầy đủ `239` cue từ `assets/voice/durations.json`.

### 3.3 Bản đồ Chương & Màn hình Chuyển chương Dark Cinematic (`CH01..CH06`)
- **Mở đầu / Hook (`S01..S02` đến `T22`):** Nghịch lý radio vs. dự án 1 tỷ USD → giới thiệu người kể Việt Nam (`T20`) → Early Soft CTA (`T21–T22`).
- **`CH01` — `PART I · 1966: The Billion-Dollar Bet`** (`PL_CH01.jpg`, **`3.0 s` ngay sau `T22` CTA**, `SFX-63` `-20 dB`): Washington, Rolling Thunder & JASON (`B02` `T23–T24`, `B03`, `B04`).
- **`CH02` — `PART II · 1966–1968: Listening to the Forest`** (`PL_CH02.jpg`, **`3.0 s` sau `B04`**, `SFX-63` `-20 dB`): `Igloo White`, ví dụ phòng ngủ, `IBM 360/65`, pinball & đề xuất bị hủy (`B05..B08`).
- **`CH03` — `PART III · 1967–1969: The Wall Fades`** (`PL_CH03.jpg`, **`3.5 s` sau `B08`**, accent Coral, `SFX-62` `-18 dB`): đổi tông sang `NO-HUMOR ZONE`, Khe Sanh & `Commando Hunt` (`B09`).
- **`CH04` — `PART IV · TRƯỜNG SƠN: Beneath the Trees`** (`PL_CH04.jpg`, **`3.5 s` sau `B09`**, `SFX-59` `-20 dB`): `Trường Sơn`, đường dây vận tải, Nguyễn Bá Tòng & mở hộp *“cây nhiệt đới”* (`B10..B13`).
- **`CH05` — `PART V · THE COUNTER-STORY: A Radio and a Scoreboard`** (`PL_CH05.jpg`, **`3.0 s` sau `B13`**, `SFX-54` `-16 dB`): giai thoại radio, *gậy ông đập lưng ông*, bảng điểm `6k/10k/20k` & hai phía màn hình (`B14..B17`).
- **`CH06` — `PART VI · 1972–1973: When the Machines Fell Silent`** (`PL_CH06.jpg`, **`3.5 s` sau `B17`**, `SFX-62` `-18 dB`): Hiệp định Paris, Nguyễn Bá Tòng & dư âm kết → `S21` (`Selected Sources`) → `S22` (`Closing CTA / End Screen`).
