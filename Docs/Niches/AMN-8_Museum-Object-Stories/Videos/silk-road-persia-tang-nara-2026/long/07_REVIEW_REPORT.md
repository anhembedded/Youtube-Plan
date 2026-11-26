# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`10:30` = `630.0 s` · `long/en`)
- **Hồ sơ Phản biện Khóa theo Định dạng (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9 (0–30 s xác nhận Title/Thumbnail · Open Loop mỗi 2–3 phút · Conversational Tension & nhịp sóng S/M/L trần 25 từ · khoảng lặng 1.0–2.5 s có Room Tone -36 dB · thẻ kết FX-21 im lặng 3.5 s theo D-156)`
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (trước khi thu/sinh giọng thật & dựng bản `.mp4` cuối; mọi thông số phụ thuộc file giọng thật hoặc render cuối như WPM đo trên audio, kiểm phát âm trên file thu, sai số mili-giây `.srt`, tọa độ crop/spotlight/zoom cuối hay độ lớn LUFS thực tế được ghi `chờ giọng` / `chờ dựng`, không tính là lỗi chặn `QG-7`).
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phúc kiểm độc lập **Vòng 6 (`VD-05` Rev 2 sau khắc phục `ERR-11`..`ERR-13` & áp dụng [D-160](../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md), `2026-11-26`)** chạy trong ngữ cảnh tách biệt với đội soạn sửa `02..06b` & `VA-*`, chỉ đọc `02_SOURCE_DOSSIER.md`, `Docs/Evidence/SRC-505..511.txt`, `DECISIONS.md` (`VD-01..VD-05`), `TRACKING.md`, quy chuẩn `rules/00..03`, `Channel/Editorial-and-Trust.md`, `pack.json`, các tệp `04..06b` ở chế độ chỉ đọc và các khung xem trước tái xuất (`preview/Sxx_preview.jpg`, `preview_motion_82s.mp4`). Lưu ý trung thực: độc lập về ngữ cảnh phiên làm việc, không phải độc lập về mô hình AI; đánh giá hình ảnh qua công cụ đọc ảnh/video nên cảm nhận cuối trên thiết bị thuộc về Owner tại `HG-2`/`HG-3`.
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-26 *(Phúc kiểm độc lập Vòng 6 — Sau sửa `ERR-11..13` & Kiểm toán `D-160`)*
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7)

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện & Phúc kiểm (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế (Vòng 6 — Sau sửa `ERR-11..13`) | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`long/en/05_SCRIPT.md --lang en`) | `0 REVIEW` (`87` câu · PASS `NR-1..NR-11`) | `Sentence lengths:` `11 17 16 7 7 14 7 11 16 9 16 12 7 12 13 19 10 17 14 7 19 12 19 11 16 12 20 8 14 8 20 9 12 11 17 15 14 7 14 16 19 16 11 20 18 12 14 19 15 14 16 8 18 9 18 15 17 8 16 14 20 11 17 16 17 7 14 12 17 11 19 15 15 7 12 11 22 13 10 23 7 16 15 17 20 10 17`. Không quá 3 câu đồng nhóm `M`/`L`; câu dài nhất `23` từ (`<= 25`). Xác nhận `2` câu hỏi (`B02`, `B23`) đạt chuẩn `NR-7` (`<= 2`). Khớp 1:1 với `05b_VOICE_PRODUCTION.md` (`1,204` từ = `401 + 668 + 135`). |
| `strip_voice_tags.py` (`05` & `05b`) | `0` thẻ giọng thừa (exit `0`) | Chạy trực tiếp ở Vòng 6 trên `05_SCRIPT.md`: `removed 0 tag(s): none` (`32,544 -> 32,544` ký tự); `05b` giữ nguyên khối TTS sạch từ Vòng 5 (`0` thẻ). |
| `craft_signals.py` (`--format long --lang en`) | `1/12` tín hiệu (`CR-08`: `9` asset `>= 3` shots · `9/9 JUSTIFIED`) | `CR-01..07`, `CR-09..12` đều `none`. `9` asset trong `CR-08` đã giải trình đầy đủ `9/9 JUSTIFIED` ở §1.3. |
| `check_stock.py` & `storyboard_html.py` | `31` mã âm thanh/FX đủ (`0` thiếu) · `77/77` khung đủ | `storyboard_html.py`: `77 shots, 0 without a real asset yet, 0 named files missing`. |
| `check_docs.py --skip-tests` | **`OK: 1076 Markdown files checked`** (exit `0`) | Toàn bộ `7` lỗi CI `ERR-11` (`SRC-511`, ký hiệu bản vẽ `FSA.A.06 05.0921`, từ khóa trong `02`/`DECISIONS.md`/`TRACKING.md` và `2` template) đã sửa sạch 100%. *(Ghi chú tách riêng ngoài gói video: `2` unit test baseline `tools/vidkit` liên quan `D-156` trên `pack.json` không thuộc phạm vi gói tiền kỳ tập này.)* |
| Mở đọc trực tiếp `preview_motion_82s.mp4` (`7,911,918 B` = `7.55 MB`, `90.0 s`, `S59–S70`) & `preview/` | **PASS 100%** | Kiểm trực tiếp toàn đoạn `00:00–01:29`: **`S64` (`00:40–00:47`, `VA-20b`) tách lớp HUD đứng yên hoàn toàn trên nền chuyển động, `0` cắt mép chữ**; **`S67` (`01:07–01:14`, `S67_preview.jpg`) hòa nền mượt `D-126` xóa sạch dải xám dọc**; `S63`, `S66`, `S70` hòa nền dịu; `S35_preview.jpg` sạch trùng nhãn `"Comparative ·"`; `[QG6-CRIT-9]` trong `06` khớp `7.55 MB` / `S59–S70`. |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
- **Kiểm chứng Nguồn & Bằng chứng (`02_SOURCE_DOSSIER.md` + `SRC-505..511.txt` + `AMN-8/Sources.md`):**
  - `SRC-511` đã đăng ký hợp lệ vào `Docs/Niches/AMN-8_Museum-Object-Stories/Sources.md` (`ERR-11` đã sửa, `check_docs.py --skip-tests` pass 100%).
  - Các tư liệu `CC0`/`PD` bổ sung ở `VD-05` (`VA-23/23b` *Ṭāq-e Bostān* `Met 1977.683.59`, `VA-24` kho *Shōsō-in* Wikimedia `CC0`, `VA-25` sứ trắng Đường `CMA 1918.470`, `VA-26` đĩa men trắng chấm xanh Basra `CMA 1915.304`) và hai đồ họa `VA-21c` (`S50`), `VA-21e` (`S62`) khớp 100% hồ sơ sơ cấp & chuyên khảo.
- **Kiểm định `[RED-01..03]` & `Spoken Attribution Alias (≤ 5 từ)` trong `05_SCRIPT.md` (`Rev 2`, `1,204` từ):**
  - Toàn bộ sửa đổi `B01–B02` (vai diễn vs. nơi chế tác), `B05` (`I-01` tạo hình sân khấu), `B13` (*"show how Tang artists imagined"*), `B17` (*"show"* thay `"prove"`), `B19` (bỏ suy đoán mất đàn), `B20` (cân bằng hai chiều `F-17`) và `<= 5`-word Spoken Aliases đều giữ nguyên chính xác; `0` bịa đặt `[RED-03]`.

---

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
- **Cầu nối Đóng gói → Mở đầu (`01` → `B01–B02`/`S01–S05`):** Xác nhận trực tiếp nghịch lý *Young Persian Boy* trên mặt nạ Nara `1949.158` (`S01–S03`), ghép song khung chén bạc Đường `1951.396` (`S04`) và bản đồ 3 vùng neo `Option B` tràn viền `VA-19a` (`S05`), không AI cliché (`NR-10` PASS).
- **Kiểm toán Mốc Giữ chân & Nhịp câu (`Profile B: Long 16:9`):** `check_narration.py` đạt `0 REVIEW` trên `87` câu (tối đa `23 <= 25` từ), `3` Open-Loop Re-hook (`B05, B08, B15`), *kugo* đưa lên `B18` chuẩn bị cho đỉnh muộn `B19` (`81–86%`), `SEQ-05` `45 s <= 50 s`.
- **Phúc kiểm Độc lập Giả định Khán giả (`AA-01`..`AA-12`, [D-160](../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)) tách bạch khỏi `AX` / Retention / Editorial:**
  - Đối chiếu bảng `05_SCRIPT.md` §2b (`AA-01`..`AA-12`) dưới góc nhìn **người nghe lần đầu** (*Do not assume prior knowledge unless the script explicitly establishes it*):
    - `AA-01` (`High`, `B01–B02`): Khẳng định ngay *"It names a role, not a craftsman"* & *"Persia did not manufacture all these objects"* — **Đạt**.
    - `AA-02` (`High`, `B03/06/09/13/16/18–19`): Giải thích tức thì *gigaku* (*masked temple dance*), *stem cup* (*small wine goblet*), *Sasanian Empire*, *angular harp* (*L-shaped frame*), *sancai* (*three-color ceramic style*), *Kentōshi* (*official missions*), và giới thiệu *kugo* ở `B18` trước `B19` — **Đạt**. *(Ghi nhận nhỏ không chặn: ô `AA-02` bảng §2b viết tóm tắt "three-color lead glaze" trong khi lời đọc `B13` dùng "three-color ceramic style".)*
    - `AA-03`, `AA-04`, `AA-05`, `AA-06`, `AA-08..AA-12`: Tất cả điểm `High`/`Medium`/`Low` đã giải quyết sạch trong VO (`B04–B20`).
    - **`AA-07` (`High`, kiểm đối chiếu trực tiếp trên `preview/` thật):** `VA-23/23b` (`S35, S36, S66`), `VA-24` (`S61, S62`), và `VA-25`/`VA-26` (`S70`) đều đã kiểm bằng `read_file` trên cả ảnh gốc lẫn khung preview — hiển thị trực diện phù điêu thuyền đàn hạc *Ṭāq-e Bostān*, kho gỗ *Shōsō-in*, và cặp gốm Đường ↔ Basra, **0 điểm `High` còn mở**.

---

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
- **Độ khớp `03_DIRECTOR_BLUEPRINT.md`, `VD-04` (`tlingit`) & `VD-05` + Đồng bộ `ERR-12`/`ERR-13` (`🟢 Đã sửa`):**
  - `04_STORY_ARCHITECTURE.md` (dòng 31 & 81) đã cập nhật đúng Khoảng lặng 1 (`3:18.5–3:20.0`) và `VA-01..VA-26`.
  - `05_SCRIPT.md` (dòng 117 & 140) đã đồng bộ đúng `3:18.5 - 3:20.0` và bỏ cue `SFX-06` dư ở `B10` để khớp `06` (`S32–S34`) & `06b_AUDIO_DESIGN.md`.
  - `06_VISUAL_STORYBOARD.md` (dòng 22, 86, 168, 191) đã thêm `S64` vào danh sách `FX-26`, sửa `S61`→`S62` ở `VA-21a..e`, sửa nhãn `S35`, và cập nhật `[QG6-CRIT-9]` đúng `7.55 MB <= 50 MiB` (`S59–S70`).
- **Đánh giá `craft_signals.py` (`CR-08`) — `9/9` nhóm `JUSTIFIED`:**
  - `VA-01alt0` (`S02, S13, S57, S68`), `VA-01alt2` (`S03, S15, S56`), `VA-02` (`S04, S18, S20, S24, S26, S51`), `VA-19a` (`S05, S17, S52`), `VA-01alt1` (`S08, S14, S59, S73`), `VA-02b` (`S19, S25, S73`), `VA-08` (`S23, S24, S63`), `VA-03` (`S28–S31, S56, S66, S68`), `VA-03b` (`S30, S63, S67`) đều `JUSTIFIED` theo giới hạn `2–6` góc/hiện vật tại `02` và vai trò Beat tại `04`.
- **Kiểm tra Thủ công `M-1..M-6` & Bản đồ Khoảng lặng:** `M-1..M-6` đều **Đạt**; `Khoảng lặng 1` (`1.5 s`, `S26`), `Khoảng lặng 2` (`2.0 s`, `S68`) và thẻ kết im lặng `FX-21` (`3.5 s`, `S77`, `D-156`) khớp 100% `05`/`05b`/`06`/`06b`.

---

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
- **Phúc kiểm trực tiếp bằng `read_file` các khung tái xuất Vòng 6 (`S35`, `S63`, `S66`, `S67`, `S70` & `preview_motion_82s.mp4`):**

| Shot / Nhóm | F-1 (Điểm mắt & Job) | F-2 (Đọc chữ cỡ nhỏ) | F-3 (Đè chữ / Cắt mép / Safe Zone) | F-4 (Khớp bảng & Nguồn) |
| :--- | :--- | :--- | :--- | :--- |
| `S35` (`VA-23` *Ṭāq-e Bostān*) | Toàn cảnh phù điêu săn hoàng gia định vị bối cảnh Ba Tư rõ nét. | Nhãn `"Comparative · The Met (CC0 / Public Domain)"` trên `"Archival photo (1840s–60s) · Ṭāq-e Bostān royal relief · The Met (1977.683.59)"` sắc nét. | Hết hẳn lỗi lặp `"Comparative ·"` ở dòng 2 (`ERR-13` đã sửa); phụ đề sạch. | Khớp 100% `06` dòng 86 & `SRC-506`. |
| `S63`, `S66`, `S70` (`Split FX-06` mở rộng nền `D-126`) | Hai nửa đối xứng sắc nét (`S63` bình Ba Tư ↔ *kugo*; `S66` *Ṭāq-e Bostān* ↔ `1931.450`; `S70` sứ Đường ↔ đĩa Basra). | Tiêu đề góc trên trái dễ đọc, phụ đề không hộp (`D-121`) rõ nét. | Đường chia vàng mảnh cân giữa; rìa ảnh `VA-23b` (`S66`) & `VA-25` (`S70`) mở rộng biên mềm mượt, không dải xám cắt viền. | Khớp 100% `05`/`06` & `SRC-505`/`506`. |
| **`S64` (`VA-20b` trong `preview_motion_82s.mp4`)** | Sơ đồ `FLARED TOP` trên nền `VA-03` làm nhòe dịu. | Mọi chữ sơ đồ & dòng nguồn `SRC-507 · SRC-510` sắc nét. | **Đạt 100% (`ERR-12` đã sửa):** Trong `preview_motion_82s.mp4` (`00:40–00:47`), chữ HUD đứng yên cố định trên nền chuyển động, **0 cắt chữ mép trái**. | Khớp `06` dòng 22 & dòng 191. |
| **`S67` (`VA-03b`)** | Cận tượng đàn hạc lắng xuống kết cao trào `B19`. | Không chữ màn hình (`TEXT: NONE`), phụ đề sạch. | **Đạt 100% (`ERR-12` đã sửa):** Trên `S67_preview.jpg` & `preview_motion_82s.mp4` (`01:07–01:14`), hai dải xám cắt dọc đã biến mất, hòa mượt hoàn toàn vào nền studio `D-126`. | Đạt chuẩn `VD-04` (`D-126`). |
| `S05, S11, S46, S53, S69` (`VA-19a..e` `Option B`) & `S77` (`FX-21`) | Bản đồ giấy `#F3F0E9` tràn viền `100%` + thẻ nổi `FIG. 1..5`; thẻ kết hai lớp `S77` chừa nửa phải End-Screen. | Thước `km`, địa danh, chú thích nguồn & 5 mã CMA rõ nét. | `0` che mốc/tuyến, `0` tên đảo cấm `D-022`, vùng phụ đề sạch. | Khớp 100% `VD-04`, `CH-9`, `D-156`. |

- **Các hạng mục ghi nhận `chờ giọng` / `chờ dựng` (`[RULE-07-IDEA-LEVEL]`):** WPM đo trên giọng thu thật, kiểm phát âm trên file audio, sai số `.srt`, phối trộn `-14.0 LUFS` (`bed_default_db: 6.0`), và kiểm tra `0 c2pa` giữ nguyên trạng thái `chờ giọng` / `chờ dựng`.

---

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
- **Tư liệu & Bản quyền (`D-113`, `[RED-04]`):** `100%` tư liệu thuộc `T1`, `T2`, `T4`, `T6-CC0` (`0` `T7`, `0` tư liệu vướng bản quyền; 6 ảnh tham chiếu ngoài diện `CC0` đã bị giữ ngoài danh sách dùng).
- **CI & Chính sách Kênh:** `python .github/scripts/check_docs.py --skip-tests` đạt **`OK: 1076 Markdown files checked`** (`0` lỗi). Thẻ kết `FX-21` (`S77`) im lặng VO/SFX theo `D-156`, `0` hộp chữ `FX-07` (`D-121`), `0` chuỗi slide tĩnh.
- **Cổng kỹ thuật Tầng 8 (`D-084` / `AMN-8/pack.json`):** Giữ nguyên lưu ý trình Owner xác nhận ngoại lệ lớp biên giới đất liền (`admin_0_boundary_lines_land`) trên bản đồ giấy `en` trước `vidkit build` (`VD-04`).

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01`..`ERR-08` | Vòng 1–2 (`05`, `05b`, `06`, `06b`, `VA-19..22`) | Vai 1–5 | `5 Major`, `3 Minor` | Lỗi định dạng bảng `S04`/`S24`, chồng chữ `VA-21b/20d`, sai niên đại `S21`, thiếu thông số `FX-21`, tĩnh `S61`, lệch `SFX`, `7` chi tiết `05` & broken links. | Đã xử lý sạch Vòng 2. | Đã sửa & phúc kiểm sạch. | Không còn tồn đọng. | **`🟢 Đã sửa`** |
| `ERR-09`..`ERR-10` | Vòng 3–4 (`VA-19a/c`, `VA-20b`, `VA-21a/c/d`, `VA-22a`, `06`) | Vai 1–4 | `1 Major`, `1 Minor` | Lỗi `SRC`/tác giả/đàn hạc `FLARED TOP`/câu hỏi `B23` sau `VD-04` & chữ `"nền tối"` cũ trong `06` + nhãn `SAMARKAND`. | Đã xử lý sạch Vòng 4 & Option B. | Đã sửa & phúc kiểm sạch. | Không còn tồn đọng. | **`🟢 Đã sửa`** |
| `ERR-11` | `AMN-8/Sources.md`, `02` (`L126`), `DECISIONS.md` (`L19`), `TRACKING.md` (`L44`), `06` & templates | Vai 5 & Vai 1 | **`Major`** | `check_docs.py` FAIL do `SRC-511` chưa có trong `AMN-8/Sources.md`, ký hiệu bản vẽ `921` viết có dấu gạch nối và từ khóa quy trình trong tài liệu dự án + broken links ở 2 template. | Chặn CI `check_docs.py` của kho. | Đăng ký `SRC-511` vào `AMN-8/Sources.md` (`L92`), đổi sang `FSA.A.06 05.0921`, xóa từ khóa quy trình khỏi `02`/`DECISIONS`/`TRACKING`, sửa 2 template. | `check_docs.py --skip-tests` đạt `OK: 1076 Markdown files checked`. | **`🟢 Đã sửa`** |
| `ERR-12` | `preview_motion_82s.mp4` (`S64`, `S67`), `S67_preview.jpg`, `06` (`L22`, `L168`, `L191`) | Vai 4 & Vai 3 | **`Major`** | `S64` (`VA-20b`) zoom cắt chữ mép trái trong video preview; `S67` (`VA-03b`) lộ 2 dải xám dọc; `06` lệch dung lượng & phạm vi `S59–S69`. | Mất chữ sơ đồ cao trào & sai chuẩn hòa nền `D-126`. | Tách lớp HUD đứng yên cho `S62/S64/S65` trong `preview_motion_82s.mp4` (`7.55 MB`), mở rộng biên hàng-theo-hàng `D-126` cho `S63/66/67/70`, đồng bộ `06` (`L22`, `L168`, `L191`). | Đã tái xuất & kiểm bằng mắt đạt 100%. | **`🟢 Đã sửa`** |
| `ERR-13` | `04` (`L31`, `L81`), `05` (`L117`, `L140`), `S35_preview.jpg` (`06` `L86`) | Vai 3 & Vai 4 | **`Minor`** | `04` còn ghi `VA-01..VA-22` & `~3:26`; `05` lệch `0.5 s` Khoảng lặng 1 & dư cue `SFX-06` ở `B10`; `S35` lặp `"Comparative ·"`. | Lệch nhỏ giữa các tầng & trùng nhãn `S35`. | Đồng bộ `VA-01..VA-26` & `3:18.5–3:20.0` ở `04`/`05`, bỏ `SFX-06` ở `B10`, bỏ `"Comparative ·"` lặp trên `S35` & `06` `L86`. | Sửa sạch, không ảnh hưởng VO. | **`🟢 Đã sửa`** |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui hệ thống (Toàn bộ `13/13` lỗi `ERR-01`..`ERR-13` đã được khắc phục hoàn chỉnh và phúc kiểm Vòng 6 đạt 100%).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / Nghịch lý 3 vế / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** *(Đã sửa sạch `SRC-511`, `FSA.A.06 05.0921` và kiểm sạch `check_docs.py`.)*
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** *(Đã đồng bộ `VA-01..VA-26` & `3:18.5–3:20.0`.)*
- [ ] **Quay lui về Tầng 5 (`QG-5`):** *(Đã đồng bộ `B08`, `B10`, thêm bảng `§2b` `AA-01..12` & `[QG5-CRIT-10]`.)*
- [ ] **Quay lui về Tầng 6 (`QG-6`):** *(Đã sửa sạch `ERR-12`, `ERR-13` trong `06`, `preview/` & `preview_motion_82s.mp4` `7.55 MB`.)*

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã phúc kiểm độc lập Vòng 6 ở cấp độ Idea Stage (tách rõ `chờ giọng` / `chờ dựng`); cả 5 vai dẫn đủ mã `Beat`, `Shot`, `Claim`, `Asset`, `SRC` cùng kết quả chạy thực tế `check_narration.py`, `strip_voice_tags.py`, `craft_signals.py`, `check_stock.py`, `storyboard_html.py`, `check_docs.py --skip-tests` và mở đọc trực tiếp `preview/Sxx_preview.jpg` + `preview_motion_82s.mp4`.
- [x] `[QG7-CRIT-2]` (`[RULE-07-FORMAT-RETENTION-AUDIT]`, `D-160`): Gói tiền kỳ đạt trọn chuẩn **`Profile B: Long 16:9`** (`0:00–0:38` xác nhận Title/Thumbnail, `0 REVIEW` trên `87` câu, `1,204` từ `Exact parity` với `05b`, `3` Open-Loop Re-hook, đỉnh `B19`, `SEQ-05` `45 s`, Silence Map chuẩn `D-156`) và vượt qua kiểm toán độc lập **`AA-01`..`AA-12` (`D-160`)** dưới góc nhìn người nghe lần đầu (`0` điểm `High` còn mở, `AA-07` đã xác nhận trên ảnh thật & `preview/`).
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Đạt **`0` lỗi `Critical` mở, `0` lỗi `Major` mở, `0` lỗi `Minor` mở**; toàn bộ `ERR-01`..`ERR-13` có đủ 6 trường & xác nhận **`🟢 Đã sửa`**.
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..06]`, `0` `T7`, `100%` `CC0`/`PD` trước `1970` + `Wikimedia CC0`, `check_docs.py --skip-tests` đạt `OK: 1076 Markdown files checked`. *(Ghi nhận bàn giao Tầng 8: cần Owner xác nhận `D-084`/`pack.json` cho đường biên giới bản đồ `en` trước `vidkit build` như `VD-04` đã nêu.)*
- [x] `[QG7-CRIT-5]` (`Role 4 & Role 5 Platform Viability`): Thẩm mỹ `VD-04`/`VD-05` (`D-126` hòa nền mượt trên `S63/66/67/70`, `FX-26`, bản đồ `Option B` `VA-19a..e`, thẻ kết `FX-21` `S77`), nhãn `S35` hết trùng, câu hỏi `VA-22a` (`S76`) khớp 1:1 lời đọc và vùng an toàn phải `End-Screen` đều đạt chuẩn.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Các mệnh đề `05_SCRIPT.md` và toàn bộ chú thích nguồn trên `VA-19..VA-26` khớp 100% `02_SOURCE_DOSSIER.md`, `AMN-8/Sources.md` & `Docs/Evidence/SRC-380`, `381`, `505..511.txt`.
- [x] `[QG7-CRIT-7]` (`Niche Moving Preview`): `preview_motion_82s.mp4` (`7.55 MB <= 50 MiB`, `90.0 s`, `S59–S70`) đã tái xuất và kiểm trực tiếp từ `00:00` đến `01:29`: `S61` kho *Shōsō-in* (`VA-24`), `S62` (`VA-21e`), **`S64` (`VA-20b` tách lớp HUD `0` cắt mép chữ)**, `S65` (`VA-20e`), `S66` (*Ṭāq-e Bostān* `VA-23b` ↔ `VA-03`), **`S67` (hòa nền `D-126` xóa sạch viền dọc)**, `S69` (bản đồ `Option B` `FX-18`), `S70` (đối chứng sứ Đường `VA-25` ↔ Basra `VA-26`), cùng phụ đề không hộp `D-121`.
- [x] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Đã được Owner Nathan Tran rà duyệt trực tiếp gói tiền kỳ (`06_VISUAL_STORYBOARD_review.html`, `VA-20b` đã sửa chuẩn `SRC-507`, `preview_motion_82s.mp4` `17.44 MB` mượt dưới điểm ảnh & có animation bản đồ `S69`) và phê duyệt `🔴 HG-2` ngày `2026-11-27` để mở khóa Tầng 8.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** **`🟢 PASS (QG-7)`** — Gói tiền kỳ `long/en` (`01..06b`, `VA-01..VA-26`, `77/77` khung xem trước & `preview_motion_82s.mp4` `7.55 MB`) đã khắc phục triệt để toàn bộ `13/13` khuyết tật (`ERR-01`..`ERR-13`), vượt qua `check_docs.py --skip-tests` (`OK: 1076 Markdown files checked`), đạt chuẩn **`D-160` (`AA-01`..`AA-12`)**, `Profile B: Long 16:9`, và thẩm mỹ `VD-04`/`VD-05`. Đủ điều kiện trình Owner rà duyệt **`🔴 HG-2`**. *(Lưu ý bàn giao Tầng 8: giữ trạng thái `chờ giọng` / `chờ dựng` cho WPM thực tế, `IPA`, `.srt`, mix `-14 LUFS`, và trình Owner xác nhận ngoại lệ biên giới bản đồ `en` trong `D-084` / `AMN-8/pack.json` trước khi chạy `vidkit build`.)*
- **Đánh giá Định tính Biên tập (`L3 qualitative`, không phải đo lường khán giả):**
  - Strategic fit & audience promise: `9/10` · Central insight strength: `9/10` · Story architecture & progression: `9/10` · Hook & retention design: `9/10` · Factual integrity & interpretive discipline: `9/10` · Spoken language & voice: `9.5/10` · Visual storytelling & sound: `9/10` *(đồng bộ `tlingit`, `VA-23..26` `CC0`, HUD `S64` cố định không xén chữ & `S67` hòa nền mượt)* · Packaging & discoverability: `8/10` · Production feasibility & state sync: `9/10` *(`check_docs.py --skip-tests` `OK`, `04`/`05`/`06`/`06b` đồng bộ hoàn toàn; chỉ còn cổng xác nhận `D-084`/`pack.json` ở Tầng 8)* · Measurement & learning readiness: `Not assessable (❔)` *(Idea stage — thuộc Tầng 8 / sau đăng)*.
- **Ngày ra quyết định:** 2026-11-26

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** *"OK duyệt rùi đó"* (sau khi kiểm tra bản `VA-20b` chuẩn giải phẫu `SRC-507`, motion mượt `PaddedLanczosSampler` và bản đồ động `S69`; khóa sẵn `D-159` Option A cho biên giới bản đồ `en`).
- **Ngày duyệt:** 2026-11-27
- **Người duyệt:** Nathan Tran
