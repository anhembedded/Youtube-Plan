# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Bản dài 16:9)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9` (*Machines with Character* — *Observation-led Discovery × Natural Amused Storyteller*, `1920×1080 @ 30 fps`, tổng dựng `VP-042_en` đo thực tế **`468.50 s` / `7:48.50`** · `35` shot · `22` beat `B01..B22` · `70/70` tệp giọng `Chuck Miller · eleven_v4` đo thật **`384.08 s`**). Đối chiếu [`long/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`v1.1`, `HG-1 LOCKED`) và toàn bộ ràng buộc ngách `AMN-13`.
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Pre-Production Complete / Audio Measured / Preview & Moving Preview Built` — `70/70` tệp giọng MP3 thật (`384.08 s`, `145.4 WPM`, `max_zcr <= 0.4559`), `35/35` khung `long/en/preview/S01..S35_preview.jpg`, trang rà soát [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html), và đoạn *moving preview* **`77.75 s`** (`SC-S19..SC-S24b` trong `produce/VP-042_en/build/preview_77s_b11_b13.mp4`) đã dựng kiểm thực tế. Các hạng mục xuất `.mp4` đầy đủ `--quality final`, đo LUFS cuối & kiểm điện thoại thực tế tách rõ sang **`chờ dựng`** Tầng 8 sau khi Owner phê duyệt 🔴 **`HG-2`**.
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Thực thi qua hai phiên rà soát độc lập (*read-only*, ngữ cảnh sạch tách biệt hoàn toàn khỏi phiên viết `05` & dựng `06`): **Vòng 1 (`🟡 REVISE`)** mở kiểm `01..06b`, `timeline.json`, `35/35` khung `preview/` và khung chuyển tiếp `moving preview` phát hiện `3 Major, 3 Minor` (`ERR-01..ERR-06`); **Vòng 2 (`🟢 PASS (QG-7)`)** phúc kiểm độc lập toàn bộ `17` khung sửa, tọa độ `FX-08`, tệp `PL-301..337`, `timeline.json`, `05`/`06` và bản `preview_77s_b11_b13.mp4` dựng mới, xác nhận `6/6` lỗi đã đóng triệt để (`0` lỗi mở). *Công khai trung thực:* độc lập về ngữ cảnh hội thoại sạch, cùng họ mô hình nền tảng.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, long/03 v1.1 (HG-1), long/04 v1.1, long/en/05 v1.0, 05b v1.0 (70/70 TTS = 384.08s), 06 v1.0, 06b v1.0, VP-042_en` · `LAST_VALIDATED: 2026-12-15`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước & Sau Phúc kiểm (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả Vòng 1 | Kết quả Vòng 2 (Sau sửa `ERR-01..06`) | Bằng chứng & Giải trình |
| :--- | :---: | :---: | :--- |
| `check_narration.py ...long/en/05_SCRIPT.md --lang en` | `0 FAIL`, `3 REVIEW` (`NR-2/7/11`) | **`0 FAIL`, `3 REVIEW` — Không đổi thoại 100%** | `96 sentences`. Vector độ dài câu thực đo: `1 11 13 8 0 8 15 11 0 13 17 2 4 0 14 10 22 0 8 13 11 0 9 12 13 0 10 9 13 16 0 5 17 13 0 17 15 16 0 6 14 7 9 5 0 7 12 7 15 0 9 6 4 8 21 0 6 16 7 16 14 0 9 10 22 12 0 9 9 15 9 0 15 8 19 0 9 11 11 0 11 15 15 0 15 11 15 4 4 0 9 15 7 6 0 12`. Ba tín hiệu `REVIEW` (`NR-2` 6 cặp câu ngắn ngắt nhịp chủ ý *deadpan*; `NR-7` 3 câu hỏi rải đều; `NR-11` cụm Bến Hét điềm tĩnh `[NO-HUMOR ZONE]`) đều hợp lý trong ngữ cảnh nói; không câu nào `> 25` từ. |
| `craft_signals.py ... --format long --lang en` | `1 of 12 signals flagged` (`CR-09: JUSTIFIED`) | **`35 shots, 1 of 12 signals flagged` (`CR-09: JUSTIFIED`)** | `CR-01..CR-08, CR-10..CR-12` toàn bộ `none`; `CR-09` (`S01` `6.40 s`) mở bằng footage chuyển động thật `VF-11` (`1.50 s` trước tiếng + `3.92 s` `T01` + `0.98 s` nhìn dáng xe). |
| `check_stock.py ... --format long --lang en` | `13 codes, 0 missing` | **`13 codes, 0 missing and not declared new`** | `BGM-11/22/23/24/25/26`, `FX-08`, `SFX-04/05/25/28/48/51` đều `in stock` (`D-100`). |
| `storyboard_html.py --check-previews` & `VP-042_en` | `35/35` *(vướng `ERR-01..06`)* | **`35/35 shots rendered, 0 missing files`** (`0` issue) | `.\vidkit.cmd video-timeline` (`468.500 s, 212 clips, 0 issues`), `video-build --lint-only` (`exit 0`, `phase scene build: 35.51 s`, `phase lint: 0.34 s`); toàn bộ `10/10` plate `PL-401..410` kiểm `ffmpeg -v error = 0`; `17` khung sửa đổi (`S01,02,04,08,11,15,16,17,21,23,25,26,27,29,31,34,35`) đã xuất lại và kiểm mắt trực tiếp sạch hoàn toàn; `preview_77s_b11_b13.mp4` dựng mới đạt **`77.75 s`** (`8.81 MiB` / `9,240,657` bytes, `mean_volume -17.9 dB`, `max_volume -1.2 dB`). |

---

## 1. Đánh giá Điều hành & Báo cáo từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` (`T01..T70`) & Nhãn hình `06`/`preview/` với `02_SOURCE_DOSSIER.md` (`F-01..F-21`, `I-01..I-07`, `U-01..U-02`, `SRC-620..635`):**
  - Giải sớm `M50 Ontos` ngay `B01` (`T02–T03`, `F-12`) không giấu thông số; nêu đầy đủ `Mandatory Counter-Evidence`: khảo sát địa hình `1967 MACOV` `61% dry / 46% wet with organic support` (`B03`, `F-03`), chuyển đổi `20th Armor` + chi tiết *adding machine* (`B04`, `F-04`), Trung đoàn `202` thành lập `10/1959` (`B06`, `F-07`), Ấp Bắc `14+ gunners killed` & `46` khiên `ACAV` (`B07`, `F-08`), sẵn sàng cơ khí VNCH `>90%` (`B08`, `F-09`) vs hành quân Lào `10/11` (`B09`, `F-10`), khai tử `M114` (`1964/1973`) (`B10`, `F-11`), nóc xe `LVTP-5` theo hồi ức `William Weise` (`B12`, `F-14`), sự cố `Sheridan` `15/2/1969` (`B13`, `F-15`), `CIA/NPIC L-4878` & bè tre đồng bào Vân Kiều (`B14`, `F-16`), Bến Hét `3/1969` không thổi phồng (`B15`, `F-17`), mắc cạn Bến Hải `4/1972` (`B16`, `F-18`), Quảng Trị `1972` (`B17`, `F-19`), `500+` xe + xe `390, 843, R15` ngày `30/4/1975` (`B18`, `F-20`), `50–60%` phụ tùng & `26 acres` Okinawa (`B19`, `F-21`).
  - Xác nhận giữ chuẩn định danh **`T-54 #848 (HCMC Museum Relic)`** (`S31`), **`March 1969`** (`S27` Bến Hét, sửa lỗi năm `1968` của tệp nguồn), `1962 Demonstration` (`S01, S21`), `1967 Terrain Context` (`S15`), `1960s U.S. Training Footage` (`S23`). `0` giả lập kỹ thuật/sửa chữa (`[BAN-06]`), `0` `"The Thing"` / `"tiny tank"`.
- **Xử lý nhãn lịch sử & lỗi hiển thị từ Vòng 1:**
  - `ERR-01 (Major — S26 PL-320)`: Đã xóa mã nội bộ `SRC-622` đổi thành **`DECLASSIFIED RECORD · FEB 1968`** và tách dòng dưới tiêu đề `CIA / NPIC PHOTO ANALYSIS` thành mục riêng **`Vietnamese Witness Accounts: Van Kieu villagers built bamboo rafts across Se Pon`**.
  - `ERR-02 (Major — S29)`: Khôi phục đúng vĩ độ thật của Huế thành **`16.46`** (thay `16.05`).
  - `ERR-04 (Minor — S04 PL-304)`: Đổi nhãn dưới `VA-23` từ `U.S. & ARVN ARMOR` thành **`U.S. ARMOR (M48)`** tránh gây hiểu nhầm quân chủng trên ảnh gốc.
  - `ERR-06 (Minor — 05 §2 & T61)`: Thêm hộp ghi chú đối chiếu mốc thời gian ước lượng `04 v1.1` vs thực đo `384.08 s / 468.50 s` ở đầu `05_SCRIPT.md` §2 (`100%` lời giữ nguyên) và đồng bộ phụ đề `T61` thành **`carrier R15`** khớp `F-20`.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging $\rightarrow$ Mở đầu (`long/03 v1.1`):** Tiêu đề khóa *VIETNAM WAR ARMOR: The Ingenuity, Mistakes & Reality* + Thumbnail 3 lực lượng được phản chiếu trọn vẹn ngay Chặng 1 (`S01–S04`: mở lạnh `Ontos` $\rightarrow$ câu hỏi tại sao ba phía đều đưa thép vào địa hình bùn lầy VN).
- **Nhịp kể & `D-218`:** `931` đơn vị đọc (`384.08 s`, ~`145.4 WPM` rất khớp `148 WPM`), đan xen tự nhiên *dry wit* hành chính (`"Fair enough... though the mud disagreed."`, `"Paperwork took a little longer."`, `"$300,000 machine gun platform"`, `"The parts were there. The inventory was not."`) với các quãng lặng nghiêm trang (`2.00 s` trước Ấp Bắc, `1.00 s` trước Huế, `2.00 s` trước tai nạn Sheridan `15/2/1969`, `3.32 s` giữ khung kết nhân văn `B20`).
- **Phúc kiểm Giả định Khán giả (`AA-01..AA-24`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)):** `AA-07` (`S04, S14, S18, S26, S30`), `AA-22/23` (`70/70` tệp giọng trong `05` / `05b` khớp `1:1` trên `timeline.json` = `468.50 s`), và `Mandatory Counter-Evidence` không thiếu một điểm nào.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp `long/03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Thực hiện đầy đủ ngôn ngữ *Obsidian `#0F1216` & Battlefield Bronze*, `6` chế độ trình bày đa dạng (lẫn từ `4:3` đóng khung trên nền mờ, triptych/diptych phân tách hai bên `S04/S09/S28/S30`, `BP-03/04/05`, `3` bản đồ `FX-08`), `2–3` Sensory Anchors (*bùn đỏ M48, tiếng xích và pháo `106mm` qua tường Huế, hơi nóng nóc `LVTP-5`*).
- **Âm thanh, `[NO-HUMOR ZONE]` & End Screen (`06b v1.0`):** `11` phân khúc nhạc từ kho sẵn có `BGM-11/22..26` + `SFX-25` `-36 dB` + `10` cue giấy tờ/nhịp chuyển nhẹ (`0` tiếng súng/nổ/động cơ giả trên clip câm). Sau khi khắc phục `S21` & `S23`, đã dựng mới **`preview_77s_b11_b13.mp4`** (`77.75 s`, `mean -17.9 dB`, `max -1.2 dB`) xác nhận chuyển tông mượt từ *Ontos callback* (`S19`) $\rightarrow$ `1.0 s` cắt Huế (`S20`) $\rightarrow$ `LVTP-5` (`S21–S22`) $\rightarrow$ ngắt thẳng `Sheridan` tập trận sang `VA-16` tối (`S23–S24`). `S35` giữ sạch `2/3` màn phải suốt `15.0 s` cho End Screen bản địa trỏ sang *Weapons of the Vietnam War Explained*.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `35/35` `preview/S01..S35_preview.jpg` sau Vòng 2:**
  - **Cải thiện toàn diện bố cục chữ trên khung `4:3` & nền sáng (`ERR-03` `🟢 Đã sửa`):** Toàn bộ nhãn nguồn `src-S*` (`x: 0.1667` = `320 px`) và huy hiệu ngữ cảnh `PL-301, 332, 333, 334, 338` (`x = 320 px`) trên các cảnh `4:3` (`S01, S03, S05, S07, S13, S15, S16, S21, S23`) nay nằm **gọn bên trong khung `4:3` (`280..1640 px`)** trên dải fade Obsidian mịn viền trên `195 px` — `0` chữ nào vắt ngang đường phân tách trụ cột! Đồng thời tăng dải fade Obsidian sâu (`220–230 px`) sau `Gen. Le Xuan Kien` (`S17` `PL-313`) và `T-54 #848` (`S31` `PL-337`) giúp chữ nổi bật `>7:1` trước tán tre và cây cọ nắng.
  - **Bản đồ `FX-08` `S11`, `S25`, `S29` (`ERR-02` `🟢 Đã sửa`):** Đảo hợp lý thuộc tính `side` (`"r"` kéo nhãn sang trái đất liền, `"l"` kéo sang phải mặt biển thoáng) và cập nhật `window`: `S11` tách `Da Nang (1965)` khỏi `Hoàng Sa (Paracel)`; `S25` kéo `LANG VEI / KHE SANH (1968)` sạch sang trái Lào (`0` chạm đầu mũi tên hay `Hue`/`Hoàng Sa`); `S29` dùng đúng vĩ độ `Hue` (`16.46°N`), tách rõ `BEN HAI RIVER (APR 1972)`, `Quang Tri`, `Hue`, `Hoàng Sa`, `Trường Sa`, và dời `PL-336` lên góc trên-phải nền biển tối thoáng (`0` đè đường bờ).
  - **Kiểm tra `S26` (`ERR-05` `🟢 Đã sửa`):** Xác minh trực tiếp mảng điểm ảnh đáy-phải `y >= 980, x >= 1100` trên `PL-320` và `S26_preview.jpg` lệch tối đa `<= 1` mức RGB so với `#0F1216` (`0` chữ mờ thừa).
  - **Kiểm tra `S35` (`ERR-06` `🟢 Đã sửa`):** Đổi dòng nguồn thành `Series: Where They Stood · Next: Weapons of the Vietnam War` (`0` mã `EP-01`).
- **Tắt tiếng & `chờ dựng` Tầng 8:** Cả `3` bản đồ động và bộ thẻ đối chiếu `MACOV / Okinawa / Sources` tự hiểu khi tắt tiếng. Render `--quality final` `468.50 s`, quét loudness toàn bài & kiểm điện thoại thực tế thuộc Tầng 8 (`HG-3`).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`100% T1/T4/T6`, `0` `T7`, `0` tư liệu trả phí `Tier C`):** Giữ sạch quy chuẩn miễn phí bản quyền như cam kết `HG-1`, dùng đủ `16` ảnh `PD` + `7` ảnh `CC` + `10` clip `PD-USGov` (`0` `ITN Archive`, `0` ảnh sách thương mại `C1`, `0` `VA-08` biển quảng cáo lọt khung).
- **Khắc phục đầy đủ ghi công `CC BY` / `CC BY-SA` & Xóa sạch mã nội bộ (`ERR-01` & `ERR-04` `🟢 Đã sửa`):**
  - `src-S04`, `src-S12`, `src-S17`, `src-S26`, `src-S28`, `src-S30`, `src-S31`, `src-S33` ghi rõ từng tác giả theo giấy phép (`J. Schierbecker`, `Nick-D`, `Bukvoed`, `Z3144228`, `HappyMidnight`, `USMC Archives`).
  - `PL-329` (`S34_preview.jpg`) đã xóa sạch 100% mã `VA-11..VA-21`, `SRC-622`, `Episode-Research-Notes.md`; hiển thị đầy đủ 5 tác giả `CC`, `Max Smith (PD)`, cùng báo chí/bảo tàng Việt Nam (*Nhan Dan · Thanh Nien · Vietnam Nat'l Museum of History*).
- **Minh bạch AI & Chống Slideshow:** `0` chuỗi `info-card` lặp thoại, `0` SFX giả lập trên clip câm. Khai báo giọng AI (`ElevenLabs Chuck Miller`) & `Episode-Research-Notes.md` chuẩn bị tại Tầng 8 (`Publish-Pack.md`, `D-033`, `D-218`).

---

## 2. Bảng Tổng hợp Khuyết tật & Kết quả Phúc kiểm Vòng 2 (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Biện pháp xử lý đã thực thi & Phúc kiểm Vòng 2 | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `S17, S26, S34` (`PL-320`, `PL-329`, `src-S17/26`) | Vai 1 & 5 | `Major` | `PL-320` in mã nội bộ `SRC-622` và đặt dòng đồng bào Vân Kiều dưới tiêu đề `CIA / NPIC`; `PL-329` (`S34`) lộ mã `VA-11..21` & `Episode-Research-Notes.md`, đồng thời thiếu tên tác giả `Nick-D`, `Z3144228`, `HappyMidnight` và nguồn VN (*Nhân Dân / Thanh Niên / Bảo tàng LSQS*). | Lộ mã nội bộ lên khung hình công khai, gộp nhầm nhân chứng VN vào báo cáo CIA, và thiếu ghi công bắt buộc `CC BY-SA`. | Đổi `SRC-622 -> FEB 1968`, tách rõ mục **`Vietnamese Witness Accounts:`** trên `PL-320`; cập nhật `src-S17/26` ghi **`Nick-D (CC BY-SA 4.0)`**; viết lại trọn vẹn `PL-329` không còn `VA-nn` hay tên file `.md`, ghi đủ 5 tác giả CC + nguồn VN. **Phúc kiểm Vòng 2: Verified khớp 100%.** | Không có. | `🟢 Đã sửa` |
| **`ERR-02`** | `S11, S25, S29` (`FX-08`, `PL-336`) | Vai 1 & 4 | `Major` | Trong `FX-08`, `"side": "l"` vẽ chữ sang phải chấm điểm dẫn tới `Lang Vei` đè mũi tên & `Hoàng Sa` (`S25`), `Da Nang` sát `Hoàng Sa` (`S11`), `Quang Tri` chạm `Ben Hai` + `PL-336` cắt bờ biển (`S29`), và tọa độ `Hue` bị gõ nhầm `16.05` ở `S29`. | Sai tọa độ lịch sử của Huế trên bản đồ và rối chữ khó đọc trên di động. | Đảo `side` hợp lý trên cả 3 bản đồ, khôi phục **`Hue` lat = `16.46`**, dời `PL-336` lên góc trên-phải nền biển tối thoáng của `S29`. **Phúc kiểm Vòng 2: Verified trên `S11/S25/S29_preview.jpg` `0` đè chữ.** | Không có. | `🟢 Đã sửa` |
| **`ERR-03`** | `S01, S15, S16, S17, S21, S23, S31` | Vai 4 | `Major` | `src-S*` & `PL-332/333/334/338` xuất phát ở `x=150` trên trụ tối trái (`0..280`) rồi vắt ngang qua vạch dọc `x=280` vào vùng trời sáng clip `4:3`; `Gen. Le Xuan Kien` (`S17`) & `T-54 #848` (`S31`) chìm chữ trên nền tre/cọ nắng. | Gây gãy đường biên thẩm mỹ và mất độ tương phản chữ đọc trên di động. | Dời toàn bộ nhãn & nguồn cảnh `4:3` vào hẳn **`x = 320 px` (`x: 0.1667`)** trên dải scrim tối mịn viền trên (`PL-401..410` + PNG), tăng fade tối `220–230 px` cho `PL-312/313/324/337` và dựng mới `preview_77s_b11_b13.mp4`. **Phúc kiểm Vòng 2: Verified sắc nét.** | Che tối nhẹ phần viền trời `<=195 px` trên cùng của clip `4:3` để đảm bảo độ tương phản sạch. | `🟢 Đã sửa` |
| **`ERR-04`** | `S04` (`PL-304`, `src-S04`) | Vai 1 & 5 | `Minor` | Khung `VA-23` (lính Mỹ rửa xe `M48A3`) gán nhãn `U.S. & ARVN ARMOR`, dễ hiểu nhầm ảnh này chụp xe VNCH; `src-S04` ghi chung `Wikimedia (CC BY-SA)` thiếu tên `Nick-D`. | Chưa chính xác ở nhãn phụ và thiếu tên tác giả `VA-19`. | Đổi nhãn khung trái thành **`U.S. ARMOR (M48)`** và `src-S04` thành **`Credits: NARA (PD), U.S. Army (PD), Nick-D (CC BY-SA 4.0)`**. **Phúc kiểm Vòng 2: Verified trên `S04_preview.jpg`.** | Không có. | `🟢 Đã sửa` |
| **`ERR-05`** | `S26` (`PL-320`, `S26_preview.jpg`) | Vai 4 | `Minor` | Nghi vấn vệt chữ mờ ở vùng đáy phải `y ~ 990..1080` của `S26_preview.jpg`. | Gây cảm giác lỗi cắt khung ở góc dưới. | Kiểm định trực tiếp mảng điểm ảnh đáy-phải `PL-320` & `S26_preview.jpg` (`max diff <= 1` so với `#0F1216`) và dựng lại sạch hoàn toàn `PL-320`. **Phúc kiểm Vòng 2: Verified sạch 100%.** | Không có. | `🟢 Đã sửa` |
| **`ERR-06`** | `long/en/05_SCRIPT.md` §2, `S35` (`src-S35`), `T61` | Vai 1 & 2 | `Minor` | `05` §2 còn giữ khung giờ nháp `04 v1.1` (`0:00–10:05`) chưa ghi chú ánh xạ sang thời lượng đo thật `468.50 s`; `src-S35` còn mã `EP-01`; `T61` viết `R-15` có gạch nối. | Dễ nhầm khi đối chiếu chéo thời lượng & ký hiệu xe `R15`. | Thêm chú thích ánh xạ thời lượng thực đo ở đầu `05` §2 (`100%` lời giữ nguyên), đổi `src-S35` thành **`Series: Where They Stood · Next: Weapons of the Vietnam War`** và đổi phụ đề `T61` thành **`carrier R15`**. **Phúc kiểm Vòng 2: Verified 1:1.** | Không có. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui cấu trúc Tầng 1–5 (`ERR-01..ERR-06` đã được đóng trực tiếp tại `VP-042_en`, `long/en/05_SCRIPT.md`, `long/en/06_VISUAL_STORYBOARD.md`, chạy sạch `vidkit video-timeline` `0` issues, `video-build --lint-only` `exit 0`, xuất lại `17` khung preview & dựng lại đoạn `preview_77s_b11_b13.mp4` (`77.75 s`), tái tạo `06_VISUAL_STORYBOARD_review.html` `35/35` khung và phúc kiểm độc lập Vòng 2 xác nhận **`0` lỗi mở**).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / `Narrative Engine` / `Mandatory Counter-Evidence` / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `info-card` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Hoàn thành phản biện độc lập Vòng 1 & phúc kiểm độc lập Vòng 2 tách biệt khỏi phiên viết/dàn trang; 5 vai dẫn đủ Beat/Shot/Claim/Asset + đầu ra thật của `check_narration.py`, `craft_signals.py`, `check_stock.py`, `vidkit video-timeline`, `video-build --lint-only`, `preview_77s_b11_b13.mp4` và kiểm mắt `35/35` ảnh `preview/`.
- [x] `[QG7-CRIT-2]`: Lời thoại thật `70/70` MP3 (`384.08 s`) & storyboard `468.50 s` (`7:48.50`) đáp ứng trọn lời hứa packaging `Title A` đã khóa tại `HG-1`; `AA-01..24` (`D-160`) khớp `100%`, `0` khoảng trống hiểu mức `High`.
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Ghi đủ `ERR-01..ERR-06` theo bảng 6+ trường; `100%` lỗi (`3 Major`, `3 Minor`) đã chuyển `🟢 Đã sửa` và được phúc kiểm độc lập xác nhận (`0` lỗi mở).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..04]`, `[BAN-01]`, `[BAN-06]`; `0` `"The Thing"` / `"tiny tank"`; `0` `T7`; `100%` tài sản `PD / CC BY / CC BY-SA` ghi đủ tác giả hợp lệ (`J. Schierbecker`, `Nick-D`, `Bukvoed`, `Z3144228`, `HappyMidnight`, `USMC Archives`, `Max Smith`, `U.S. Army / NARA / DoD`).
- [x] `[QG7-CRIT-5]`: `S01` (`VF-11` chạy xích `1.50 s` trước lời) & cả `3` bản đồ `S11, S25, S29` (`FX-08`, nét đứt `D-108`, đủ `Hoàng Sa / Trường Sa` `D-147`) tự hiểu rõ nét khi tắt tiếng; `0` thẻ slideshow lặp thoại.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Bảng `PL-329` (`S34`) liệt kê sạch các nguồn học thuật/lưu trữ/báo chí Việt Nam & tác giả CC, hoàn thiện biên bản `Episode-Research-Notes.md` gắn vào `long/en/publish/Publish-Pack.md` ở Tầng 8.
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): Đã dựng lại và kiểm định trực tiếp đoạn *moving preview* **`77.75 s`** (`SC-S19..SC-S24b` tại `produce/VP-042_en/build/preview_77s_b11_b13.mp4`, `8.81 MiB` @ `960×540 30 fps`, `mean_volume -17.9 dB`, `max_volume -1.2 dB`), chứng minh chuyển nhịp *Ontos callback -> `1.0 s` neutral drop Huế -> LVTP-5 -> Sheridan $300k vs `2.0 s` strict no-humor break `15/2/1969`* mượt và rõ chữ.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Chờ Owner (**Nathan Tran** — `🔴 HG-2`) phê duyệt chính thức Gói Tiền kỳ Bản dài `16:9` để mở khóa Tầng 8 dựng bản cuối `.mp4`.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng (sau Phúc kiểm Vòng 2):** `🟢 PASS (QG-7)`
- **Ngày ra quyết định:** 2026-12-15

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ Bản dài `16:9` (`long/04 v1.1`, `long/en/05 v1.0`, `05b v1.0 70/70`, `06 v1.0`, `06b v1.0`, `VP-042_en`, `35/35` khung [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html) & `preview_77s_b11_b13.mp4`) để mở khóa Tầng 8 dựng bản cuối `.mp4` và trình 🔴 `HG-3`.
- **Ý kiến chỉ đạo của Owner:** Chờ Owner duyệt 🔴 `HG-2`.
- **Ngày duyệt:** —
- **Người duyệt:** Nathan Tran
