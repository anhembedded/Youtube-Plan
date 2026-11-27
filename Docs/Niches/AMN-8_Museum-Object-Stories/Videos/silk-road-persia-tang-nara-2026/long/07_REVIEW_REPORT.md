# TẦNG 7 · BÁO CÁO PHẢN BIỆN ĐỘC LẬP 5 VAI — `long/en` (`Vòng 7 · Rev 3 · VD-06`)

> **Trạng thái cổng `QG-7`:** `🟢 PASS (Vòng 7 · Rev 3)` · **Cổng kế tiếp:** `🔴 HG-2 — Chờ Owner duyệt lại` *(theo cơ chế Reset `TRACKING.md` §3 từ quyết định `VD-06`)*
> **Phạm vi & Giai đoạn kiểm tra (`[RULE-07-IDEA-LEVEL]`):** Kiểm tra ở **Giai đoạn Ý tưởng (Idea stage — trước khi thu âm `TTS` và trước khi dựng `.mp4` với `vidkit`)**. Các điểm thuộc giai đoạn sau (tốc độ đọc thực tế trên file `.mp3` thật, độ lệch cue từng giây trên thanh waveform, tọa độ hộp highlight/crop cuối trong `scenes.json`, safe-zone cắt pixel khi render) được ghi rõ **`chờ giọng`** hoặc **`chờ dựng`** và **không** phải blocker của `QG-7`.
> **Tuyên bố tính độc lập (`review-preproduction/SKILL.md` §1):** Phiên phản biện đóng mũ **QA / Policy Reviewer** (Hiến pháp §1), đối chiếu chéo toàn bộ gói hồ sơ Rev 3 (`01_EDITORIAL_DIRECTION.md`, `02_SOURCE_DOSSIER.md`, `long/03_DIRECTOR_BLUEPRINT.md`, `long/04_STORY_ARCHITECTURE.md`, `long/en/05_SCRIPT.md`, `long/en/05b_VOICE_PRODUCTION.md`, `long/06_VISUAL_STORYBOARD.md`, `long/06b_AUDIO_DESIGN.md`, `long/en/publish/Publish-Pack.md`), `14` đồ họa `T4` tái xuất, `77` ảnh `preview/Sxx_preview.jpg`, `preview_motion_82s.mp4`, trang HTML `06_VISUAL_STORYBOARD_review.html`, và kết quả chạy thực tế các công cụ kiểm tra. *(Lưu ý minh bạch: kiểm tra độc lập về vai trò, tiêu chuẩn và bằng chứng trên đĩa, thực hiện trên cùng hệ thống mô hình AI; quyền phê duyệt `🔴 HG-2` thuộc tuyệt đối về Chủ dự án Nathan Tran.)*

---

## Section A · Kết luận Điều hành & Điểm Biên tập Định tính (`L3`)

1. **Verdict `QG-7`:** **`🟢 PASS`** — **`0` lỗi Critical mở, `0` lỗi Major mở, `0` lỗi Minor mở.** Toàn bộ `19` vấn đề trong báo cáo phản biện sâu của Owner (`ISSUE-01`..`ISSUE-19` và các mục Mục 3–16 trong chỉ đạo `VD-06`, tương ứng hệ thống `AA-01`..`AA-24` thuộc `D-160`) đã được xử lý đồng bộ ở Tầng 2 (`02`), Tầng 3 (`03`), Tầng 4 (`04`), Tầng 5 (`05`/`05b`), Tầng 6 (`06`/`06b`), tài sản `T4` (`VA-19..22`), `Publish-Pack.md`, và đã xác minh trực quan trên `preview/` sau lần sửa đồ họa cuối cùng.
2. **Thang điểm Biên tập Định tính (`L3` — đánh giá chuyên môn biên tập theo rubric 1–10, KHÔNG phải dự báo retention hay số liệu YouTube Analytics thật):**

| # | Tiêu chí (`review-rubric-and-modes.md` §2) | Điểm (`L3`) | Cơ sở định tính trực tiếp từ gói Rev 3 |
| :--- | :--- | :---: | :--- |
| 1 | Strategic fit & audience promise (`CH-6`, `PB-21`) | `9.0 / 10` | Tiêu đề `How Persian Art Reached Ancient China and Japan` (`49` ký tự) mở thẳng đúng `B01` (`Japan + Persia`), giữ góc *Truy vết ngược* phân biệt 4 tầng bằng chứng. |
| 2 | Central insight strength (`D-035`, `D-036`) | `9.0 / 10` | Luận điểm trung tâm phân biệt rành mạch `Representation` vs `Artistic Influence` vs `Transmission` vs `Provenance`, kết về di sản chung vượt biên giới mà không dựng cầu nối giả. |
| 3 | Story architecture & progression (`04`, `AX-2`) | `9.0 / 10` | `23` Beats (`491 s = 8:11`), Opening nén còn `29 s` (`5.91% <= 6.0%`), `B12–B13` bối cảnh nén còn `36 s`, bản lề chuyển nửa sau rõ ràng, không false ending. |
| 4 | Hook & retention design (`AX-1`, `AX-3`) | `8.5 / 10` | `S01` cận cảnh mặt nạ `1949.158` sắc nét, mở câu hook không giả định gallery hay suy nghĩ khán giả, giải mã từng lớp sau `18 s` và giữ Open Loop tới Climax `B19` (`78.6%–84.9%`). |
| 5 | Factual integrity & interpretive discipline (`F-n`) | `9.5 / 10` | Tách *Primary* (`1949.158`, `1951.396`, `1931.450`) và *Context* (`1967.147`, `1955.295`), nắn đúng niên đại `612 → 618 → 630 → 651`, giới hạn suy rộng `752` / `4×` / `17th c.` Lawergren. |
| 6 | Spoken language & voice (`CH-8`, `D-055`, `AA-01..24`) | `9.0 / 10` | `91` câu = `1,061` từ @ `138 WPM`, **`Total REVIEW rows: 0`** (`check_narration.py`), câu dài nhất `19` từ (`<= 25`), tương phản nhịp `S/M/L` đều, `0` tag ElevenLabs trong lời đọc, giọng documentary thay vì bài giảng bảo tàng. |
| 7 | Visual storytelling & sound (`AX-6`, `AX-12`, `06b`) | `9.0 / 10` | `14` đồ họa `T4` dựng mới sắc nét, đã sửa triệt để tràn chữ `VA-19d` & `VA-22`, nền mở rộng studio `D-126` (`0` viền đen), `VA-22a` & `VA-22` chừa trống vùng phải `x=1228..1920` suốt `15 s` cuối cho End Screen. |
| 8 | Packaging & discoverability (`Publish-Pack.md`) | `9.0 / 10` | `Publish-Pack.md` đồng bộ trọn `49`-char title, `8` chapter khớp `8:11`, Description & Pinned Comment sạch copy-paste (`0` placeholder/draft note), hướng dẫn rõ cửa sổ End-Screen `15 s` (`7:56–8:11`). |
| 9 | Production feasibility & state sync (`CC0`, `SRC-248`) | `9.5 / 10` | `77/77` shots đủ asset (`0` thiếu, `0` vi phạm `D-113`, `0` `T7`), `30/30` mã `FX`/`BGM`/`SFX` có sẵn trong kho (`check_stock.py` exit `0`), sẵn sàng cho Tầng 8 sau `🔴 HG-2`. |
| 10 | Measurement & learning readiness | `chờ dựng / chờ xuất bản` | Chỉ đo được sau khi dựng (`vidkit`) và có ảnh chụp `YouTube Studio` tại `Results.md`. |

---

## Section B–C · Kết quả Kiểm tra Cơ học (Mechanical Checks — Đã chạy thực tế trên Rev 3)

| Công cụ / Kiểm tra | Lệnh / Đối tượng | Kết quả thực tế quan sát được | Trạng thái |
| :--- | :--- | :--- | :---: |
| **`check_narration.py`** | `long/en/05_SCRIPT.md --lang en` | **`91 sentences` · `Total REVIEW rows: 0`** · `NR-1..NR-11` toàn bộ **`PASS`** (`short: 1/91`, `questions: 2`, `max length: 19 <= 25`, `0` chuỗi `M/L > 3` liên tiếp). | 🟢 PASS |
| **WPM & Timing Budget (`AA-23`)** | Kiểm số từ `05_SCRIPT.md` @ `138 WPM` (`2.30 wps`) | `91` dòng thoại = **`1,061` từ** = `461.3 s` thoại + `7.0 s` khoảng lặng chủ ý (`1.5 + 2.0 + 3.5`) + `22.7 s` nhịp thở = **`491 s` (`8:11`)**. Cả `23` Beats đều còn biên dương `+0.6 s .. +1.5 s`. *(Đo trên waveform giọng TTS thật: `chờ giọng`.)* | 🟢 PASS |
| **Voice Tag & Parity (`05` ↔ `05b`)** | Kiểm regex tag & tách track `05b_VOICE_PRODUCTION.md` | `0` non-evidence tag trong `91` dòng thoại `05`; `0` tag (`[PAUSE]`/`[EMPHASIS]`/`[F-n]`) trong lời thoại `05b`; tổng từ 3 track khớp `342 + 574 + 145 = 1,061`. | 🟢 PASS |
| **`storyboard_html.py`** | `--format long --lang en` | Tạo `long/en/06_VISUAL_STORYBOARD_review.html`: **`77 shots, 0 without a real asset yet, 0 named files missing`**. | 🟢 PASS |
| **`check_stock.py`** | `--format long --lang en` | **`30 codes, 0 missing and not declared new`** (`BGM-01..05`, `SFX-01..03,05,06,08`, `19` mã `FX-*` đều `in stock`). | 🟢 PASS |
| **`craft_signals.py`** | `--format long --lang en` | **`77 shots, 3 of 12 signals flagged`** (`CR-04`, `CR-05`, `CR-08`; `9` tín hiệu còn lại `none`). Toàn bộ `3` cờ đã giải trình `JUSTIFIED` tại Phần E bên dưới. | 🟢 PASS |
| **Motion Preview (`S59..S70`)** | `long/en/preview/preview_motion_82s.mp4` | Xuất mới **`6.50 MB` (`84.0 s` phủ `S59..S70`)**, HUD `S62/S64/S65` đứng nét cố định với đường progress sweep vàng–đỏ và con trỏ di chuyển bản đồ `S69`. | 🟢 PASS |

---

## Section D · Kiểm toán Độc lập 5 Vai (`WORKFLOW_07` & `[QG7-CRIT-1..10]`)

### Vai 1 · Fact, Evidence & Spoken Attribution Auditor (`F/I/H/U`, `SRC-505..511`)
- **Mở đầu `0–30 s` (`B01–B02`, `S01–S05`):** Bỏ hoàn toàn giả định "gallery" vì CMA ghi `1949.158` *not currently on view* (`F-01`, `SRC-505`). Nêu rõ khoảng tuổi *thirteen centuries ago* (`683–752 CE`) và tách rạch ròi **Character** (*young Persian boy*) vs **Maker** (chế tác tại Nhật Bản, không rõ danh tính `U-01`).
- **4 tầng chứng cứ (`ISSUE-03`, `AA-15`):** Trong `B02`, `B06`, `B07`, `B19`, không đánh đồng sự giống nhau về hình dáng/hoa văn của chén bạc `1951.396` với tuyến truyền bá hay nguồn gốc chế tác trực tiếp; ghi đúng CMA là hoa văn *chased scrolling floral motif* (`F-05`, bỏ khẳng định độc tôn "kiểu Đường").
- **Phân định *Primary* vs *Contextual* (`AA-16`):** `B01–B11` và `B18–B20` giữ `1949.158`, `1951.396`, `1931.450` làm 3 trụ bằng chứng chính; `B12–B14` (`1967.147` lạc đà, `1955.295` ngựa Tam Thái, `63.175.1` túi yên Met *packed saddlebags* — bỏ cụm tự suy *"silk cargo"*) được dán nhãn ngữ cảnh giao lưu Đường rõ ràng cả ở lời đọc lẫn trên ảnh `S37/S41`.
- **Chuẩn hóa niên đại & giới hạn quy mô (`AA-18`, `AA-19`):** `B16–B17` (`VA-21c`) tách rạch ròi `612 CE` (Mimashi từ Baekje sang Nhật) → `618 CE` (lập nhà Đường) → `630 CE` (Kentoshi đi sứ biển) → `651 CE` (Sasanian sụp đổ). `B03` (`VA-20a`) giữ đúng `28.0 × 21.0 × 18.5 cm` và tách ghi chú JAANUS *"nearly four times larger than a human head"* (không rõ chiều cao hay thể tích) thành chú thích lưu trữ thay vì vẽ thanh cao gấp 4 lần cho mặt nạ Cleveland. `B18` không suy diễn vết mòn mặt nạ `752` sang `1949.158` và không mặc định mọi đàn *kugo* nhập kho năm `756`. `B19` (`VA-20b`, `VA-20e`) giữ phạm vi khảo sát của Bo Lawergren (`15–25`, phổ biến `~21` dây là số khảo sát chung đàn đứng; truyền thống Ba Tư tới TK 17 nhưng đàn gỗ Sasanian sớm chưa thấy mẫu vật còn lại trong khảo sát này — bỏ số `0` tuyệt đối). `B21` dùng *"consulted museum records do not name..."* (`U-01`) thay vì khẳng định không có bất kỳ mặt nạ nào còn chữ khắc.
- **Kết luận Vai 1:** `🟢 Sạch lỗi dữ kiện` — `0` claim vượt nguồn `F/I/H/U`, `100%` tag trong `05_SCRIPT.md` đối ứng khớp `02_SOURCE_DOSSIER.md`.

### Vai 2 · Retention, Narrative, Spoken Layer & Independent Audience Assumption Audit (`AA-01..24`, `D-160`)
- **Kiểm tra 3 lớp người nghe (`05_SCRIPT.md` Rev 3):**
  1. *Written:* Ngữ pháp chuẩn, bỏ hoàn toàn `"western"` mơ hồ địa lý (`B02`, `B06`, `B08` dùng `"Iranian"` / `"Persian"` / `"Central Asia"` theo chuẩn `AMN-8 International-EN`), bỏ `"silk road merchants"` đóng khung khuôn sáo và lặp cụm `"this/the same"` nối vội.
  2. *Spoken:* Cắt nhỏ câu dưới trần `25` từ (dài nhất `19` từ), không dồn hai mốc năm vào một câu (`NR-4 PASS`), giải thích nghĩa danh từ chuyên môn ngay lần đầu nghe (`Persia — ancient Iran`, `gigaku` = *masked theater performed at Buddhist temples*, `Sasanian`, `Sogdian`, `kugo`).
  3. *Narrative voice:* Chuyển từ văn phong đọc chú thích bảo tàng sang giọng phim tài liệu gợi tò mò có nhịp nghỉ chủ ý (`7.0 s` pause map tại `B09` `1.5 s`, `B15` `2.0 s`, `B23` `3.5 s`); không sử dụng câu chuyển công thức (`NR-6 PASS`) hay câu hỏi/kêu gọi sáo (`NR-10 PASS`).
- **Kiểm toán Độc lập `AA-01..24` (`D-160`, tách biệt khỏi mũ `AX` và Editorial):** Xác nhận toàn bộ `24/24` quy tắc `AA-01`..`AA-24` (đặc biệt `AA-13`..`AA-24` bổ sung từ Rev 2) đều đã thông suốt qua văn bản kịch bản, đồ họa bản đồ `VA-19` (*Outlines show present-day geography for reference*, không gán nhãn quốc gia `KOREA` hiện đại lên năm `612`), bảng WPM từng Beat ở `05_SCRIPT.md`, và cửa sổ End-Screen `15 s` (`7:56–8:11`).
- **Kết luận Vai 2:** `🟢 PASS` — Pass Log trong `05_SCRIPT.md` khớp `100%` số liệu thật `91` câu / `1,061` từ / `491 s`.

### Vai 3 · Director Vision, Format-Safe Silence Guardian & Cinematic Craft Lens
- **Đảm bảo tầm nhìn Đạo diễn (`03_DIRECTOR_BLUEPRINT.md`):** Giữ vững cặp đối lập thị giác `Macro ↔ Micro` (vết khắc đục gỗ `S59–S60` ↔ bản đồ đại lục `S05/S46`, điêu khắc đá *Ṭāq-e Bostān* `S32/S66` ↔ tượng đất nung `1931.450` `S28/S67`), duy trì `3` điểm lặng (`1.5 s`, `2.0 s`, `3.5 s` tổng `7.0 s`, không vượt trần Long `16:9`).
- **Giải trình từng cờ `craft_signals.py` (`3/12` cờ):**

| ID | Shots | Đánh giá (`PROBLEM` / `JUSTIFIED`) | Lý do trích dẫn gói (`02`, `03`, `04`) | Khắc phục |
| :--- | :--- | :--- | :--- | :--- |
| **`CR-04`** | `S65 (8 s)` | **`JUSTIFIED`** | `S65` là slide cao trào đối chứng **`STONE`** (Iran TK 17 / Sasanian) vs **`8th c.`** (Nara *kugo* gỗ) theo Blueprint Module 4 (`03`) và `B19` (`04`). Chữ đối chiếu 2 cột gồm 2 dòng chú thích giải nghĩa *Lawergren survey*; thời gian đọc ~6–7 s nên giữ khung chữ tĩnh `8 s` để đọc trọn không bị rung, kèm progress sweep nhẹ trong motion preview (`FX-26`). | Không đổi ở Layer 6; tinh chỉnh nhịp motion nền `chờ dựng`. |
| **`CR-05`** | `S62–S66 (8 s each)`; `S69–S74 (9 s each)` | **`JUSTIFIED`** | Cụm `S62–S66` (`8 s`) khớp tiết tấu đếm từng chứng cứ trước Climax `B18–B19` (`04`: `24 s / 3 shots`, `31 s / 4 shots`); cụm `S69–S74` (`9 s`) mở bước điềm tĩnh cho đoạn phản chứng đảo chiều TK 9 và ranh giới sử liệu `B20–B22` (`04`), mỗi shot đóng hết một ý/câu thoại thay vì cắt vụn. | Giữ nhịp điềm tĩnh có chủ đích ở bước chuyển cuối. |
| **`CR-08`** | `VA-01alt0`, `VA-01alt2`, `VA-02`, `VA-19a`, `VA-01alt1`, `VA-02b`, `VA-08`, `VA-03`, `VA-03b` (`3–7` shots) | **`JUSTIFIED`** | Đây là **`3` hiện vật trụ cột (`Primary`: `1949.158`, `1951.396`, `1931.450`)**, bản đồ khung xương Á–Âu `VA-19a` và bình Sasanian đối chiếu trực tiếp `VA-08` (`02_SOURCE_DOSSIER.md` §3). Việc gọi lại cùng cổ vật ở Hook (`B01`), phân tích cấu tạo (`B04/B07/B10`), đối chứng (`B18–B19`) và Đóng kết (`B23`) thực thi đúng **Motif Hồi quy (Return Motif)** trong Blueprint Module 4 (`03`), đồng thời luôn đổi khung/tiêu cự (`ECU` ↔ `Split` ↔ `WS`). | Không gộp hay thay cổ vật giả để tránh loãng tính chứng cứ. |

- **Kiểm tra thủ công `M-1`..`M-6` (`cinematic-craft-lens.md`):**
  - **`M-1` (Motif lặp >= 2 shot & trả nợ Climax):** *Motif Bề mặt gỗ & Vết thời gian* (`1949.158`: `S01`, `S59–S60` → *kugo* gỗ `S62–S66`); *Motif Đĩa/chén bạc Sasanian* (`1951.396` & `VA-06/VA-08`: `S04`, `S18–S26` → `S63`, `S73`); *Motif Nhạc cụ góc* (`1931.450`: `S28–S33` → Climax `S64–S68`). **Đạt.**
  - **`M-2` (Tốc độ máy/cắt khớp chức năng Beat):** Hook `S01–S05` cắt nhanh (`5–7 s`) với `Push-in`/`Split`; Context `S37–S46` nới nhịp (`7–10 s`) với `Slow Pan`; Silence `S26` (`1.5 s`), `S68` (`2.0 s`), `S77` (`3.5 s`) đứng êm `Static Hold`. **Đạt.**
  - **`M-3` (Cắt khớp cuối câu / điểm lặng):** Ví dụ `S25 → S26` (`2:34.5`) cắt ngay cuối câu sang khoảng lặng `1.5 s` của `B09`; `S67 → S68` (`6:57`) cắt ngay cuối câu sang `2.0 s` khoảng lặng `B19`; `S76 → S77` (`8:07.5`) cắt cuối câu hỏi sang `3.5 s` thẻ giấy im lặng `FX-21`. **Đạt.**
  - **`M-4` (Tương phản cỡ cảnh/ánh sáng ở Reveal & Climax):** Reveal `S03 (MS) → S04 (Split FX-06)` và Climax `S64 (CU infographic sáng) → S65 (WS đối ứng chữ đỏ STONE / vàng 8th c.) → S66 (Split đá sáng vs tượng tối) → S67 (ECU) → S68 (Split im lặng)`. **Đạt.**
  - **`M-5` (Shot đầu `S01` tự hiểu khi tắt tiếng):** `S01_preview.jpg` cho thấy cận mặt nạ gỗ cổ đại vỡ sơn mài ở giữa nền xám studio cùng nhãn nguồn nhỏ `1949.158` góc trên — người xem hiểu ngay đối tượng là mặt nạ cổ trưng bày bảo tàng mà chưa cần nghe thoại. **Đạt.**
  - **`M-6` (Ánh sáng/Màu sắc theo cung cảm xúc `03`):** Mở đầu nền xám studio cổ vật trung tính (`S01–S04`), chuyển bản đồ giấy kem ấm `#F3F0E9` ở các đoạn hành trình (`S05`, `S11`, `S21`, `S46`, `S52`, `S69`), bảng giải thích `T4` nền ảnh cổ vật làm nhòe dịu `FX-26` (không dùng nền đen), kết về thẻ giấy `FX-21` nền kem mực than (`S77`). **Đạt.**

### Vai 4 · Production Viability, Frame Inspection (`F-1..F-4`) & Mute-Comprehension Engineer
- **Kiểm tra `77` file `preview/Sxx_preview.jpg` (chạy thật & đọc trực tiếp qua `read_file`):**
  - *Ảnh đã sửa & phúc kiểm trực quan trực tiếp sau build cuối:* `VA-19d_map-east-china-sea-kentoshi.png` (rút ngắn nhãn `Kentoshi sea routes (northern & southern)` không còn chạm khung legend), `VA-22_fx21-silent-end-card.png` (bọc `SOURCES & RIGHTS` thành `2` dòng nằm gọn hoàn toàn bên trong viền thẻ kem, giải quyết triệt để lỗi tràn `"al Earth"` từng phát hiện khi soi trực quan!).
  - *Mẫu khung hình tiêu biểu kiểm bằng `read_file` (`S01`, `S04`, `S09`, `S11`, `S29`, `S37`, `S41`, `S50`, `S59`, `S62`, `S64`, `S65`, `S67`, `S70`, `S76`, `S77` — tất cả ở `long/en/preview/`):*
    - **`F-1` (Điểm nhìn đầu tiên):** `S01` mắt đi thẳng vào sống mũi và đôi mắt khoét rỗng của mặt nạ gỗ; `S04` mắt tách cân bằng giữa mặt nạ và chén bạc; `S65` mắt đọc thẳng chữ lớn `STONE` và `8th c.`. **Khớp stated job.**
    - **`F-2` (Khả năng đọc ở cỡ màn hình điện thoại):** Phụ đề dưới (`BeVietnamPro-Bold` trắng viền đen) và tiêu đề slide `T4` (`SourceSerif4-Semibold`) đều lớn, tương phản cao trên nền làm nhòe.
    - **`F-3` (Chồng lấn / chạm biên / vùng an toàn):** Sau khi sửa `VA-19d` & `VA-22`, không có chữ đè chữ hoặc tràn khung. Trên `S76` (`VA-22a`) và `S77` (`VA-22`), toàn bộ nội dung ép hẳn sang nửa trái (`x <= 1228`), giữ sạch vùng phải `x=1228..1920` trong `15 s` cuối (`7:56–8:11`, `AA-24`).
    - **`F-4` (Khớp cam kết bảng Shot):** Kiểm trực tiếp `S01` (`"carved this wooden mask thirteen centuries ago"`), `S04` (`"Chinese silver cup beside it... echoes an Iranian shape"`), `S09` (`"masked theater performed at Buddhist temples"`), `S11` (`VA-19b` `"Mimashi sailed from Baekje in Korea"`), `S29` (`"rests cleanly on a circular plinth"`), `S37` (`VA-20b` `15 to 25 strings`), `S41` (`"companion camel in New York carries packed saddlebags"`), `S50` (`VA-21c` `612 → 651`), `S59` (`"Widened eyeholes... on masks made for seven fifty-two ceremonies"`), `S62` (`VA-21e` `~650`), `S64` (`VA-20b`), `S65` (`VA-20e` `STONE` vs `8th c.`), `S67`, `S70` (đối xứng gốm Đường `1918.470` ↔ gốm Basra `1915.304`), `S76`, `S77` — **khớp `100%`**.
  - *Motion Preview (`preview_motion_82s.mp4`, `6.50 MB`, `84.0 s` phủ `S59..S70`):* Xác nhận `S62/S64/S65` giữ nguyên HUD đứng nét trên nền ảnh nhòe với thanh quét tiến độ màu san hô, `S69` chạy điểm đánh dấu theo tuyến biển thế kỷ 9; các thông số zoom/tọa độ thật khi render chính thức giữ ở trạng thái `chờ dựng`.

### Vai 5 · Platform Policy, Rights (`D-113`, `T1–T6`, `C2PA`) & Anti-Slideshow Specialist
- **`100%` Tài sản sạch bản quyền:** `34` ảnh chụp `CC0 1.0` / `Public Domain` (CMA Open Access trước 1970, The Met Open Access, Wikimedia Commons `CC0` *Shōsō-in* & *Ṭāq-e Bostān*) + `14` đồ họa/bản đồ `T4` dựng trực tiếp trên dữ liệu `Natural Earth (PD)` và ảnh `CC0` làm nhòe dịu (`0` vi phạm `D-113`, `0` ảnh `T7`, `0` ảnh AI tạo sinh, giữ đúng chính sách tách nhóm `6` ảnh cần quyền ở `02_SOURCE_DOSSIER.md` ngoài phim).
- **Khai báo AI (`CH-8`, `D-033`):** `05_SCRIPT.md`, `VA-22`, `Publish-Pack.md` đều giữ ghi chú minh bạch *"Narration: AI voice"* và không pha hình AI vào tư liệu bảo tàng thật.

---

## Section E · Sổ Xác minh Toàn bộ Lỗi Phản biện (`ISSUE-01..19` & Lỗi Tự kiểm) — 6 Trường Đầy đủ

| ID | Vị trí | Cơ chế lỗi ban đầu | Hậu quả nếu không sửa | Biện pháp sửa đã thực hiện | Đánh đổi khi sửa | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`ISSUE-01`..`02`** (`HIGH`) | `05` `B01` · `S01–S03` | Mở đầu giả định gallery thực (*"never on view"* `1949.158`), thiếu định vị Persia = Iran cổ, nhập nhằng *Character* vs *Maker*. | Khán giả quốc tế hiểu sai vị trí bảo tàng/địa lý và gán nhầm xuất xứ người tạc. | Bỏ *"gallery"*, mở thẳng tuổi *thirteen centuries ago*, chú thích Persia = ancient Iran, tách rạch ròi vai diễn Ba Tư và nghệ nhân Nhật (`05`, `S01–S03`). | Bổ sung ~6 từ dẫn nhập ngữ cảnh trong `B01`. | 🟢 Đã sửa |
| **`ISSUE-03`..`05`** (`CRITICAL` / `MED`) | `02`, `05` `B02–B05` · `VA-20a`, `VA-19b` | Đánh đồng hình tượng/dáng thức thành 1 tuyến truyền trực tiếp; gọi gigaku chỉ là *"temple dance"*; vẽ `4×` chiều cao vào `1949.158`; xem miêu tả biểu diễn là sử liệu cứng. | Sai lệch thesis trung tâm & thổi phồng kích thước hiện vật Cleveland (`28.0 cm`). | Tách 4 cấp độ bằng chứng (`AA-15`); sửa gigaku = *masked theater performed at Buddhist temples*; giữ đúng `28.0 cm` trên thanh tỷ lệ `VA-20a` và tách note JAANUS; rào *"historical accounts suggest"*. | Giảm bớt hiệu ứng "gây sốc thị giác" của biểu đồ `4×` cũ để giữ trung thực dữ kiện. | 🟢 Đã sửa |
| **`ISSUE-06`..`09`** (`HIGH` / `MED`) | `02`, `05` `B06–B09` · `06` `S18–S26` | Khẳng định độc tôn "kiểu Đường" & lặp motif Sasanian không chú giải; dịch *circular foot* thành *"rounded lotus base"*; đánh đồng *"western"* (Đông Tây) vs Tây Á. | Lẫn lộn mô tả thực địa hiện vật `1951.396`/`1931.450` và gây mơ hồ địa lý (`AMN-8`). | Chuyển sang *chased scrolling floral motif* (`F-05`); sửa *circular plinth* (`F-07`); thay `"western"` bằng `"Iranian"` / `"Persian"`; thu hẹp vai trò chén bạc về hình thức dáng cốc. | Tăng độ thận trọng ngôn từ ở `B06–B08`. | 🟢 Đã sửa |
| **`ISSUE-10`..`13`** (`MED` / `HIGH`) | `02`, `05` `B10–B15` · `VA-19c` | Gắn *tomb figurine* chưa rõ nguồn gốc/bối cảnh; trộn `1967.147`/`1955.295` chung hàng bằng chứng chính; gọi túi Met là *"silk cargo"*; trộn *Hu* = Ba Tư & Sogdian. | Khán giả hiểu nhầm 5 cổ vật ngang bằng vai trò chứng minh tuyến đường. | Gắn nhãn rõ *Primary* vs *Contextual* (`AA-16`); nén cụm bối cảnh `B12–B13` xuống `36 s`; sửa thành *packed saddlebags* (`S41`); tách người Sogdian nói tiếng Iran khỏi đánh đồng tuyệt đối người Ba Tư (`VA-19c`). | Thu ngắn thời lượng mô tả lạc đà & ngựa để tập trung 3 vật chứng chính. | 🟢 Đã sửa |
| **`ISSUE-14`..`19`** (`HIGH` / `CRITICAL`) | `02`, `04`, `05` `B16–B23` · `VA-21c/e`, `VA-20b/e`, `VA-22`, `05b`, `PP` | Đảo trình tự `651` trước `612`; suy rộng vết mòn `752` & *kugo* vào `756`; biến `15–25` dây chung của Lawergren thành đếm trên đá *Ṭāq-e Bostān* và khẳng định `0` đàn tuyệt đối; Pass C log sai lệch `05` thật; khung End-Screen quá hẹp. | Sai niên đại lịch sử lớn (`612` vs `651`), sai nguồn số liệu *kugo* và chèn thẻ End-Screen đè chữ `S76`. | Chỉnh `VA-21c` & `B16–B17` theo `612 → 618 → 630 → 651`; rào `752` & `756`; giữ `15–25` là khảo sát chung & *Persia to 17th c.*; viết lại Pass Log đúng `1,061` từ / `491 s`; chừa trống phải `15 s` cuối (`7:56–8:11`). | Tổng thời lượng co từ `10:30` xuống **`8:11`** (`491 s`) nhưng chặt nhịp hơn và khớp WPM từng Beat. | 🟢 Đã sửa |
| **`ERR-14`** *(Tự phát hiện khi soi ảnh Rev 3)* | `assets/images/VA-22_fx21-silent-end-card.png` & `VA-19d` | Dòng `SOURCES & RIGHTS` trên `VA-22` tràn chữ `"al Earth"` khỏi viền thẻ kem; nhãn legend `VA-19d` chạm nhẹ viền phải khung chú giải. | Gây lỗi thẩm mỹ trên khung hình kết thúc tĩnh `FX-21` và bản đồ `S55`. | Bọc `SOURCES & RIGHTS` xuống 2 dòng và rút nhãn `VA-19d` thành `Kentoshi sea routes (northern & southern)`, tái xuất PNG + `77` previews + `preview_motion_82s.mp4`, kiểm lại bằng `read_file`. | Thêm 1 lượt dựng lại ảnh & preview trước khi đóng `QG-7`. | 🟢 Đã sửa |

---

## Section F–K · Khớp Chéo Liên Tầng & Checklist Tự Kiểm `[QG7-CRIT-1..10]`

1. **Khớp chéo `03` ↔ `04` ↔ `05` ↔ `05b` ↔ `06` ↔ `06b` ↔ `Publish-Pack.md`:**
   - Tiêu đề khóa: `How Persian Art Reached Ancient China and Japan` (`49` ký tự) đồng nhất trên `01`, `03`, `05`, `Publish-Pack.md`.
   - `23` Beats (`B01`..`B23`) = `491 s` (`8:11`) khớp hoàn toàn giữa `04_STORY_ARCHITECTURE.md`, `05_SCRIPT.md`, `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md`, `77` Shots (`S01`..`S77`), `06_VISUAL_STORYBOARD_review.html`, và bảng Chapter của `Publish-Pack.md`.
   - `06_VISUAL_STORYBOARD.md` hoàn chỉnh bảng chọn 2 phương án mở/cao trào (`S01`, `S65`), so sánh điểm khác 2 video trước, và liệt kê toàn bộ asset `VA-01..26` có sẵn (`0` món còn `Required (mới)` mở).

2. **Tự kiểm điều kiện chấp nhận Tầng 7 (`WORKFLOW_07`):**
   - `[QG7-CRIT-1]` Đọc đủ gói & đối chiếu trực tiếp toàn bộ chuỗi dữ kiện–kịch bản–hình ảnh: **Có**
   - `[QG7-CRIT-2]` Thực thi 5 vai + Sổ 6 trường + Kiểm toán Độc lập `AA-01..24` (`D-160`): **Có**
   - `[QG7-CRIT-3]` Không có lỗi `Critical` hoặc `Major` còn mở: **Có (`0` Critical, `0` Major, `0` Minor)**
   - `[QG7-CRIT-4]` Kiểm soát phạm vi giai đoạn Ý tưởng (`[RULE-07-IDEA-LEVEL]`): **Có**
   - `[QG7-CRIT-5]` Đã đối chiếu toàn bộ `77` shots, `6`-cột thời lượng & mã kho (`check_stock.py` exit `0`, `storyboard_html.py` `0` thiếu): **Có**
   - `[QG7-CRIT-6]` Thực thi `craft_signals.py` (`3/12` giải trình `JUSTIFIED`) + `M-1..M-6` + kiểm ảnh `preview/` (`F-1..F-4`) bằng `read_file`: **Có**
   - `[QG7-CRIT-7]` Chốt `🟢 PASS (QG-7)` và cập nhật `TRACKING.md`: **Có**
   - `[QG7-CRIT-8]` Dừng ở cổng con người để trình **Owner ký duyệt `🔴 HG-2`**: **Đang chờ Owner**
   - `[QG7-CRIT-9]` Chỉ rõ tuyên bố độc lập vai QA / cùng mô hình & nhãn đánh giá `L3`: **Có**
   - `[QG7-CRIT-10]` Đối chiếu chuẩn `International-EN` (`AMN-8`), bỏ `"western"` mơ hồ, khóa `15 s` End-Screen sạch chữ: **Có**

---

## 🔴 CHỐT CỔNG CON NGƯỜI `HG-2` — CHỜ OWNER DUYỆT LẠI

- [ ] **Owner (`Nathan Tran`) duyệt Gói Tiền kỳ Rev 3 (`VD-06`):** Xác nhận giữ tiêu đề `How Persian Art Reached Ancient China and Japan` (`49` ký tự), kịch bản `05_SCRIPT.md` Rev 3 (`1,061` từ · `8:11`), bộ `VA-19..22` & `77` khung preview trên [`06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html) và video xem thử `preview_motion_82s.mp4`, cho phép mở khóa Tầng 8 (`validate-production`: tạo voice TTS theo `D-159` Option A và dựng video hoàn chỉnh với `vidkit`).
