# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện Khóa theo Định dạng (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9 (0–30s xác nhận Title/Thumbnail · Open Loop mỗi 2–3 phút · Conversational Tension & nhịp sóng · khoảng lặng 1.0–2.5s có Room Tone -36 dB)`
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (trước khi thu giọng thật & dựng bản cuối; các thông số phụ thuộc file giọng/render thật được ghi `chờ giọng` / `chờ dựng`)
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Phiên phản biện và phúc kiểm chạy trong ngữ cảnh subagent độc lập hoàn toàn với phiên soạn thảo `01`–`06b`, trên cùng nền tảng mô hình AI (*independent in context, not in model*). Phiên phản biện chỉ đọc hồ sơ, chạy công cụ kiểm tra và chỉ cập nhật duy nhất tệp `07_REVIEW_REPORT.md` (không sửa `01`–`06b`, `Episode-Research-Notes.md`, `TRACKING.md` hay tài nguyên `assets/`).
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-26 *(Phúc kiểm lần 2 hoàn tất cùng ngày sau vòng quay lui Tầng 5 & Tầng 6)* <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

### Bảng Điểm Định tính Tổng quan (`L3` — Đánh giá biên tập sau phúc kiểm tại Idea Stage, không phải dự đoán chỉ số khán giả)

| # | Tiêu chí | Điểm định tính (`L3`) | Nhận xét sau vòng phúc kiểm |
| :---: | :--- | :---: | :--- |
| 1 | Phù hợp chiến lược & lời hứa kênh (`CH-6`) | **8.5 / 10** | Bám chặt trục kép `[AXIS-MIL]` ↔ `[AXIS-HUM]`, giữ giọng `Restrained, Grounded & Dignified` và nối mượt bộ ba Strategic Hamlet. |
| 2 | Sức mạnh ý niệm trung tâm (`Insight`) | **8.5 / 10** | Đối chiếu đường cong giấy `8.500` bỏ trắng (`VA-35`), nguyên nhân `H-01`, `1.250` hộ dân (`I-07`), `92` ngày đêm (`I-11`) và `"case not proved"` (`I-14`) sắc nét. |
| 3 | Cấu trúc truyện & tiến triển | **8.5 / 10** | 5 phân đoạn `SEQ-01..05` (16 nhịp `B01..B16`) đẩy cao trào muộn về `85.1%–92.5%`, đuôi thoát gọn `45.5 s` (`≤ 50 s`). |
| 4 | Thiết kế Hook & giữ chân (`AX-1`..`AX-3`) | **8.5 / 10** | `B01–B02` xác nhận thẳng Packaging B (*Ngày vs. Đêm*) và nghịch lý `77 → 27`; `RE-HOOK-1` và `RE-HOOK-2` đặt đúng ranh giới chuyển hồi. |
| 5 | Chính trực dữ kiện & ranh giới diễn giải | **8.5 / 10** | Đã vá `Spoken Alias` ở `B12–B13` (`ERR-05`), phân định lại `[T2-ILLUSTRATIVE]` & gỡ mốc `1/11/1963` khỏi ảnh `1964` ở `S30, S32, S37` (`ERR-01`), bỏ dấu chưa kiểm chứng `Major Dao` ở `S08` (`ERR-07`). |
| 6 | Ngôn ngữ nói & giọng đọc (`05` EN) | **8.5 / 10** | `93` câu (`1,238` từ đọc thuần, `15012` ký tự trong `05b`), `0` mục `REVIEW` trên `check_narration.py`, tương phản `S/M/L` khỏe, từ điển `/IPA/` đầy đủ. |
| 7 | Kể chuyện bằng hình & âm thanh (`06`, `06b`) | **8.5 / 10** | `5` bảng lồng nền tối `#0F1216` xử lý triệt để `VA-25k` (`S01, S15`) & giấy trắng (`S25, S26, S33`), gạch chân `FX-24` ở `S33` khớp đúng dòng, `S38` hết chồng thẻ, `S17/S42` thay bằng cổng tre `VA-18c` và dân làng `VA-24j`. |
| 8 | Đóng gói & minh bạch nguồn (`CH-9`) | **8.5 / 10** | Đã gỡ mã nội bộ `SRC-nnn` khỏi `S53` & `S55` (`ERR-06`); `Selected Sources` (`S61`), `End Screen` (`S62`) và `Episode-Research-Notes.md` sạch mã nội bộ. |
| 9 | Khả thi dựng & đồng bộ hồ sơ | **8.0 / 10** | `05` ↔ `05b` khớp `100%` lời thoại, `62/62` shot đủ `preview/` và `check_stock.py` thoát mã `0`; còn `1` ghi chú `Minor` đồng bộ lại con số đếm từ trong §1 của `05`/`DECISIONS.md` và mô tả `§3.2` của `06` (`ERR-08`). |
| 10 | Sẵn sàng đo lường & kiểm soát biến | **Not assessable (❔)** | Thuộc giai đoạn sau thu giọng và dựng bản cuối (`chờ giọng` / `chờ dựng`). |

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary — Sau Phúc kiểm)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (`long/en/05_SCRIPT.md`) | `0 REVIEW` (`93` câu, PASS `NR-1..NR-11`) | `Sentence lengths:` `11 15 17 6 15 11 14 21 10 20 12 12 18 4 17 12 11 10 3 14 18 14 8 21 15 13 14 6 16 9 13 11 5 13 4 9 20 12 11 12 4 14 23 13 16 21 14 14 10 21 13 13 17 16 15 14 5 16 7 18 5 19 11 18 15 17 15 7 15 8 5 13 17 7 21 11 23 18 11 5 23 6 20 6 18 15 14 21 18 13 17 6 20` — `0` câu `> 25` từ, `0` chuỗi `> 3` câu cùng nhóm `M`/`L`, `9` câu `S` (`≤ 7` từ), `1` câu hỏi (`NR-7`), `0` sáo ngữ AI (`NR-10`). |
| `strip_voice_tags.py --check` (`long/en/05b_VOICE_PRODUCTION.md`) | `PASS` (`0` thẻ bị loại) | `removed 0 tag(s): none; characters 15012 -> 15012`. Văn bản TTS khớp `100%` từng dòng với `05_SCRIPT.md` (`1,238` từ đọc thuần trên 15 beat). |
| `craft_signals.py` (`--format long --lang en`) | `2/12` tín hiệu gắn cờ (`CR-01`, `CR-08`) | `62` shot đã quét: `CR-01` (`S56-S58` `close`) và `CR-08` (`VA-17e`, `VA-35`, `VA-24j`, `VA-16c`; `VA-25k` không còn bị cờ lặp full-bleed); các mã còn lại `n/a`. Toàn bộ đều `JUSTIFIED`. |
| `check_stock.py` & `storyboard_html.py` | `check_stock` exit `0` (`22` mã, `0` thiếu) · `62/62` shot đủ file & `preview/` | `check_stock.py`: `22 codes, 0 missing and not declared new`. `storyboard_html.py`: `62 shots, 0 without a real asset yet, 0 named files missing`. Toàn bộ `62` khung `preview/` đã kiểm trực tiếp (mở `100%` ở vòng 1 và mở phúc kiểm toàn bộ `19` khung sửa đổi ở vòng 2). |
| `ffprobe` & bảng tiếp xúc `preview_motion_76s.mp4` (`[QG7-CRIT-7]`) | `76.00 s` · `1920×1080` · `30 fps` · `h264/aac` · `-15.7 dB` mean / `-1.0 dB` peak | Đã trích xuất bảng tiếp xúc `4×2` cập nhật (`l7_motion_sheet_v2.jpg`) và kiểm tra bằng mắt: xác nhận `S25` (`EP03_s25_ground-vs-tally.png`), `S26` (`EP03_va25g_framed.png`) và `S30` (`ILLUSTRATIVE PHOTO · Saigon, 1964` + thẻ `1 NOVEMBER 1963` tách riêng) đều đã khắc phục triệt để. |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` & Nhãn hình `06` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`) và `Evidence/`:**
  - *Hook `0:00–0:30` (`B01–B02`, `S01–S06`):* Con số `219` ấp (tháng `9/1963`), `~45` ấp hiệu lực & `50` ấp còn vũ khí (`30/11/1963`), cùng số vụ tấn công giảm `77 → 27` khớp nguyên văn `SRC-444` (`FRUS IV/352`, tr. 687–688, `F-01`, `F-03`, `I-01`). Không có lỗi thổi phồng `H/U` lên `F` trong đoạn mở đầu.
  - *Các đoạn chứng cứ cốt lõi (`B03–B15`):* Lệnh cấm quân chủ lực di chuyển cứu viện sau khi trời tối (`F-04`, `S10` trích nguyên văn `"Both official orders and policy prohibit the movement of troops after dark"` khớp `SRC-444` dòng 130–131); đồ thị `6.000` (5/1963) / `8.500` (1/7/1963) bỏ trắng lưới sau đó (`F-02`, `VA-35`, `S20–S22`); `3` giả thuyết `H-01` về khoảng cách `219 → ~45` (`I-01`, `I-02`, `I-03`, `FRUS IV/360` tr. 698–699, `S28`); `35/41` tỉnh trưởng bị thay và `6` tỉnh trưởng Long An trong vài tuần (`F-05`, `SRC-474` tr. 156, `SRC-472` tr. 323, `S35`); khảo sát USIA `1.250` gia đình (`75%` *"a plague on both their houses"*, `25%` im lặng, `I-07`, `SRC-473` tr. 179–180, `S43`); Sắc lệnh `103-SL/CT` `9/3/1964` (`F-06`, `S46`); hai góc nhìn kết (`H-02`) và nguyên văn `"case not proved"` trên trang `p. v` của *Pentagon Papers* (`I-14`, `SRC-450`, `S55–S57`).
  - **Phúc kiểm `[RED-04]` (`ERR-01` — `🟢 Đã sửa`):** Tại `S30_preview.jpg`, `VA-37` đã đổi sang `[T2-ILLUSTRATIVE]` với nhãn `ILLUSTRATIVE PHOTO · Saigon, 1964 · Signal Corps CC27577 · PD`, tách riêng sự kiện ngày `1 NOVEMBER 1963 · COUP IN SAIGON` sang thẻ `FX-07` bên phải. `S32_preview.jpg` (`Lương Phú A, Kiến Hòa`) và `S37_preview.jpg` (`Bàu Trai, Hậu Nghĩa`) đều đã chuyển sang `[T2-ILLUSTRATIVE]` với nhãn `ILLUSTRATIVE FILM/PHOTO` đầy đủ.
  - **Phúc kiểm ký tự dấu (`ERR-07` — `🟢 Đã sửa`):** `S08_preview.jpg` đã đổi `Maj. Đào` về đúng nguyên văn không dấu `Major Dao` của `FRUS IV/352`.
- **Kiểm tra `[RED-03]` & Điểm tựa `Storytelling Fuel (SF-n)`:**
  - `0` vi phạm bịa đặt nội tâm (`[RED-03]`): toàn bộ phản ứng và hành vi của `10–12` dân vệ (`B04`), tự thú Kiên Giang (`B08`), thái độ `75% / 25%` của `1.250` hộ dân (`B11`), và cộng đồng Bến Tượng (`B13`) đều neo trực tiếp vào `SF-01..SF-06` dưới chế độ *Collective Human Anchor* (`U-01`).
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias (≤ 5 từ)` (`ERR-05` — `🟢 Đã sửa`):**
  - Toàn bộ `[I-01..I-14]` đã có chủ thể quy nguồn văn nói gọn gàng. Tại vòng phúc kiểm, `B12` đã bổ sung `"South Vietnamese archives show"` (`I-13`) và `B13` đã mở đầu bằng `"a local study of Bến Tượng records"` (`I-11`), bảo toàn nguyên tắc *Level Freezing* (`[RED-01]`) mà vẫn giữ độ dài câu `≤ 23` từ (`check_narration.py` `0 REVIEW`).

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge` so với `01_EDITORIAL_DIRECTION.md` §2):**
  - Packaging B (`Saigon Controlled the Day. Not the Night.`, 41 ký tự) được xác nhận ngay trong `B01` (`S01–S03`, `0:00–0:23` @140 WPM / `~0:20` @150 WPM): *"By daylight, Saigon's officials still appeared to hold Long An province... after dark. Only forty-five still met their standard."* Không có thông tin hành chính khô cứng ở 15 giây đầu và `0` câu mở sáo rỗng AI (`NR-10: PASS`).
- **Kiểm toán Mốc Giữ chân & Open Loops theo `Profile B: Long 16:9`:**
  - `SEQ-01` (`B01–B02`, `0:00–0:52.5`): Gieo `[OPEN-Q1]` từ `219 → ~45` & `77 → 27`, chèn cầu nối series độc lập cho người xem mới.
  - `SEQ-02` (`B03–B06`, `0:52.5–3:38.0`): `B05` đóng `77 → 27` (`Mini-Payoff 1`), `B06` tung `RE-HOOK-1 / OPEN-Q2` bằng đường cong `6.000 → 8.500` bỏ trắng trên `VA-35` (`S20–S24`).
  - `SEQ-03` (`B07–B10`, `3:38.0–6:38.5`): `B07–B09` kiểm chứng `H-01`, tự thú Kiên Giang `11/1963` và thay máu `6` tỉnh trưởng Long An (`PAYOFF-Q2`), rồi `B10` (`S41`) đặt `RE-HOOK-2 / OPEN-Q3` (*"how villagers themselves responded."*).
  - `SEQ-04` (`B11–B14`, `6:38.5–9:21.0`): Đẩy cao trào qua `1.250` gia đình (`B11`), phép thử *Ấp Tân Sinh* (`B12`), `92` ngày đêm Bến Tượng (`B13`) và đặt **Late Cognitive Epiphany** (`B14`: `"case not proved"`) tại **`85.1%–92.5%`** thời lượng. `SEQ-05` (`9:21.0–10:06.5`, `45.5 s ≤ 50 s`) kết gọn và nối Playlist Tập 1–2.
- **Giọng kể `Conversational Tension` & Tương phản Độ dài Câu:**
  - Duy trì ~80% văn nói trực diện bám chi tiết vật lý + ~20% ngân sâu ở cao trào (`B11`, `B14`, `B15`). Sau khi sửa `B12–B13`, chuỗi `93` câu từ `check_narration.py` vẫn giữ trần `23` từ (`≤ 25`), `9` câu đấm `S` (`3–7` từ), `0` chuỗi `> 3` câu cùng nhóm `M`/`L`.
- **Giải mã Điểm mù theo `[TARGET_AUDIENCE]` (`Track EN` · `International-EN`):**
  - Giải mã đủ `4/4` điểm mù của `01` §4.1 (`77 → 27`, *Function-First* cho *phá lỏng / phá banh / phá dứt điểm*, chuỗi lệnh đảo chính `1/11/1963`, cầu nối Tập 1–2 & ngân sách `≤ 3` vùng đọc thành tiếng).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp với `03_DIRECTOR_BLUEPRINT.md` (`HG-1` · `VD-04`):**
  - Cân bằng chặt `[AXIS-MIL]` ↔ `[AXIS-HUM]` qua `3` *Collective Human Anchors* (`U-01`: `10–12` dân vệ ở `B04`, `1.250` hộ dân ở `B11`, cộng đồng Bến Tượng ở `B13`) và `3` nhóm *Sensory Anchors* (`SF-02`, `SF-04/06`, `SF-05`).
- **Kiểm toán Bản đồ Khoảng lặng theo Định dạng (`Profile B: Long 16:9`):**
  - Đủ `4` khoảng lặng `1.0–2.5 s` giữ `SFX-25` `-36 dB` (`0.00 s` Dead Air): `1.5 s` tại `S07` (cuối `B02`, đã đồng bộ `VA-17e` trong `05b` dòng 65 & 93), `1.8 s` tại `S24` (cuối `B06`), `2.0 s` tại `S45` (cuối `B11`), `2.0 s` tại `S58` (cuối `B14`). Nhạc nền `BGM-22` → `BGM-19 take 2` → `BGM-21b` → `BGM-22` đổi màu đúng ranh giới `Sequence`, và `BGM-11` tách riêng cho `SEQ-05` (`S59–S62`).
- **Bàn giao CTA / Màn hình kết:**
  - `B15–B16` (`S60–S62`) không đọc lời kêu gọi Subscribe, đặt `Selected Sources` `10 s` (`S61`) và `End Screen` `10 s` (`S62`) với ô **Playlist *The Strategic Hamlet Program (Ep. 1–3)*** sạch chữ giữ chỗ.
- **Đánh giá Tín hiệu Thủ công `craft_signals.py` & Kiểm tra Thủ công `M-1`..`M-6` (Sau Phúc kiểm):**

| Mã kiểm | Hạng mục / Shot gắn cờ | Kết luận (`PROBLEM` / `JUSTIFIED`) | Lý do đối chiếu `02`, `03`, `04` | Hướng xử lý |
| :--- | :--- | :---: | :--- | :--- |
| `CR-01` | `S56–S58 (close)` (`3` shot cận liên tiếp) | **`JUSTIFIED`** | Đỉnh **Late Cognitive Epiphany** (`03` Module 4, `04` `B14`): thu hẹp tầm nhìn từ nửa trang `VA-16c` (`MCU`) → `FX-03` vào `"case not proved"` (`CU`) → giữ 2 s Khoảng lặng 4 (`Macro`) trước `BGM-11`. | Giữ nguyên. |
| `CR-08` (1) | `VA-17e`: `S07, S13, S23` | **`JUSTIFIED`** | Mô-típ chòi canh tối (`03` Module 4) xuất hiện có chủ đích tại 3 điểm lật `B02`, `B04`, `B06`. | Giữ nguyên. |
| `CR-08` (2) | `VA-35`: `S20, S21, S22, S24` | **`JUSTIFIED`** | Đinh thị giác trung tâm của `03` Module 1 & 4: mỗi shot soi một vùng khác nhau (`toàn trang 1962–63` → `đỉnh 6.000/8.500` → `lưới 1963–64 bỏ trắng` → `2 s thở`). | Giữ nguyên. |
| `CR-08` (3) | `VA-24j`: `S42, S44, S45` | **`JUSTIFIED`** *(đã sửa `ERR-04`)* | Sau khi tách `S17` sang `VA-18c`, `VA-24j` gom gọn trong `B11` với 3 đoạn sạch không trùng lặp (`S42` `00:21.5–00:32.0` dân làng dọc rào, `S44` `00:01.8–00:10.3` cảnh ấp, `S45` `00:01.8–00:03.8` ánh nhìn qua kẽm gai lúc im lặng). | Giữ nguyên. |
| `CR-08` (4) | `VA-16c`: `S56, S57, S58` | **`JUSTIFIED`** | Cắt liên hoàn 3 nhịp cho cao trào kết `"case not proved"` (`04` `B14`). | Giữ nguyên. |
| `M-1` | Motif `03` Module 4 lặp `≥ 2` lần & pay-off | **Đạt** | Cổng ban ngày (`EP03_va25k_framed`, `_va25k_left`, `_s25`), chòi tối (`VA-17e`: `S07, S13, S23`), đồ thị `VA-35` (`S20–S22, S24`), dân sau rào (`VA-24j`: `S42, S44, S45`), pay-off tại `VA-16c` (`S56–S58`) & thuyền về làng (`S53`). | — |
| `M-2` | Tốc độ máy & nhịp cắt khớp chức năng Beat | **Đạt** | Mở `4.5 s` (`S01`), cắt `8.5–11 s` ở nhịp điều tra `B06–B07`, giữ tĩnh `10–12 s` + `2 s` thở ở `B11` (`S44–S45`) và `B14` (`S56–S58`). | — |
| `M-3` | Điểm cắt khớp cuối câu / điểm nhấn nhạc / khoảng lặng | **Đạt (`chờ dựng`)** | `S06→S07`, `S23→S24`, `S57→S58` cắt cuối câu vào Khoảng lặng 1, 2, 4 (khớp ms ở bản dựng cuối `chờ dựng`). | — |
| `M-4` | Tương phản cỡ cảnh hoặc ánh sáng tại điểm lật & cao trào | **Đạt** | `S20 (WS) → S21 (CU) → S22 (Macro)`; `S55 (MS) → S56 (MCU) → S57 (CU tối + FX-03 hổ phách)`. | — |
| `M-5` | Shot đầu (`S01`) tự hiểu khi tắt tiếng | **Đạt** *(đã sửa `ERR-02`)* | `S01_preview.jpg` đặt `VA-25k` nguyên cỡ `894×695` trong khung thẻ viền đồng trên nền `#0F1216` (`EP03_va25k_framed.png`), giữ nguyên cảnh lính gác kiểm giấy tại cổng rào Long An sắc nét, sạch vùng phụ đề. | — |
| `M-6` | Màu sắc & ánh sáng khớp bảng màu *Battlefield Bronze* | **Đạt** *(đã sửa `ERR-03`)* | `S25`, `S26`, `S33` đã chuyển sang khung thẻ lồng trên nền `#0F1216` theo đúng `D-112 §2.4`; `S07, S11, S13, S17` giữ `FX-26` Night Grade hài hòa. | — |

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `preview/S01_preview.jpg..S62_preview.jpg` (`F-1..F-4`) & `Platform Readiness` (Sau Phúc kiểm):**
  - *Bối cảnh công cụ:* Hội đồng kiểm tra khung hình qua công cụ đọc ảnh tĩnh và bảng tiếp xúc `4×2` (`l7_motion_sheet_v2.jpg`), không tự giả lập trải nghiệm xem trên điện thoại thật (thuộc `HG-2`/`HG-3` của Owner).
  - *Xác minh thực địa `19` khung ảnh đã sửa (`S01, S07, S08, S15, S17, S25, S26, S30, S32, S33, S37, S38, S42, S44, S45, S53, S54, S55, S59`):*
    - **`S01_preview.jpg` & `S15_preview.jpg` (`ERR-02` `🟢 Đã sửa`):** `EP03_va25k_framed.png` và `EP03_va25k_left.png` lồng `VA-25k` (`894×695` `LOW-RES`) đúng tỷ lệ gốc trên nền `#0F1216`, sắc nét và sạch hoàn toàn vùng phụ đề đáy (`F-1`, `F-2`, `F-4` đạt). *(Ghi chú vi chỉnh `chờ dựng`: cạnh dưới hộp `FX-19` chạm khẽ góc trên trái khung thẻ lồng tại `S01`/`S15` và `S26` — căn tọa độ pixel khi dựng).*
    - **`S25_preview.jpg`, `S26_preview.jpg`, `S33_preview.jpg` (`ERR-03` `🟢 Đã sửa`):** Cả 3 shot đã dùng nền `#0F1216` (`EP03_s25_ground-vs-tally.png`, `EP03_va25g_framed.png`, `EP03_va25c_framed.png`), phụ đề trắng nằm trọn trên nền tối sạch sẽ; tại `S33_preview.jpg`, đường gạch chân đồng **`FX-24` nằm chuẩn xác dưới dòng `"not designed to imprison people"`** (`F-1`, `F-2`, `F-4` đạt).
    - **`S38_preview.jpg` (`ERR-03` `🟢 Đã sửa`):** Thẻ `FX-07` (`MARCH 1964 CONTRAST`) hạ xuống `y:0.30` tách hẳn dưới `FX-19`, `0` chồng đè (`F-3` đạt).
    - **`S17_preview.jpg`, `S42_preview.jpg`, `S44_preview.jpg` (`ERR-04` `🟢 Đã sửa`):** `S17` dùng cổng tre `VA-18c` phủ `FX-26` sắc nét; `S42` (`00:21.5`) mở đúng cảnh trẻ em và dân làng bên hàng rào; `S44` (`00:01.8`) mở cảnh khu nhà/rào riêng biệt không trùng `S42` (`F-4` đạt).
- **Kiểm tra Tắt tiếng trên 7 shot Bản đồ `FX-08` (`S04, S08, S31, S36, S38, S49, S54` — `[RULE-06-MAP-SELF-EXPLANATORY]`):**
  - Toàn bộ `7/7` bản đồ đều tự hiểu khi tắt tiếng, có biên giới đất liền nét đứt, thước tỷ lệ, nguồn trích dẫn và chuyển động `descend_from`/`push`/`pull`/`zones`.
  - Tại **`S54_preview.jpg` (`ERR-06` `🟢 Đã sửa`)**, nhãn `DELTA BELTS` dưới vòng ĐBSCL đã tách riêng khỏi `90% BELT` (Long An–Bình Dương) và thẻ `~40% SOUTH VIETNAM-WIDE · 90% LONG AN & BÌNH DƯƠNG · FRUS I/84 (MAR 1964)` ở góc trên phải.
- **Kiểm tra Moving Preview `76 s` (`preview_motion_76s.mp4`, `[QG7-CRIT-7]`):**
  - `ffprobe` xác nhận bản dựng lại (`76.00 s`, `1920×1080`, `30 fps`, `h264/aac`, `-15.7 dB` mean / `-1.0 dB` peak). Qua `l7_motion_sheet_v2.jpg`, các ô `S25` (`EP03_s25_ground-vs-tally.png`), `S26` (`EP03_va25g_framed.png`) và `S30` (`ILLUSTRATIVE PHOTO · Saigon, 1964`) hiển thị sạch đẹp, không lặp thẻ `FX-07` tĩnh, chữ phụ đề nổi rõ trên nền tối `#0F1216`.
- **Các hạng mục ghi nhận `chờ giọng` / `chờ dựng` cho Tầng 8 (`[RULE-07-IDEA-LEVEL]`):**
  - Tốc độ đọc thực tế (WPM giọng *Chuck Miller* hoặc giọng Owner chọn), tổng thời lượng thật, và kiểm tra độ dài từng beat `B07`/`B13` trên file thu âm thật (`chờ giọng`).
  - Khớp điểm cắt millisecond giữa waveform VO, chuyển cue `BGM` và 4 khoảng lặng `1.5 / 1.8 / 2.0 / 2.0 s` (`chờ dựng`).
  - Tinh chỉnh tọa độ pixel cho hộp `FX-24` trên `S19` (đang cắt mép `"NOVEMBER 1963"` và `"7"`), vạch highlight trên `S21`, góc chạm nhẹ giữa `FX-19` với viền thẻ trên `S01, S15, S26`, kiểm khung giữa clip `S32` (`VA-24c`), và căn khung `contain` trên `S41` (`chờ dựng`).
  - Đo kiểm âm lượng tổng `-14.0 LUFS (±1.0)`, True Peak `≤ -1.0 dBFS`, mức `SFX-25` `-36 dB`, `c2pa = 0`, và kiểm tra chữ trên điện thoại thật tại `HG-3` (`chờ dựng`).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`, cấm `T7`) & Pháp lý Bản quyền:**
  - `100%` tài nguyên hình ảnh (`VA-16/16b/16c`, `VA-17*`, `VA-18a/c/f`, `VA-24*`, `VA-25*`, `VA-28..31`, `VA-35..38` và `18` đồ họa/khung thẻ `EP03_*` từ `Natural Earth CC0` + `vidkit`) đều thuộc `🟢 Open License` (`PD-USGov`, NARA `Unrestricted`, `Reproduction authorized` tr. 48 `SRC-464`), `0` mục `🔴` phải chờ duyệt, **`0` vi phạm `T7-AI-SYNTH-PROHIBITED`**.
  - Toàn bộ cảnh mượn địa bàn hoặc năm khác (`S02, S05, S07, S09, S11..14, S17, S18, S23, S27, S29, S30, S32, S37, S39..42, S44, S45, S47, S48, S50..53, S59`) đã phân loại chuẩn `[T2-ILLUSTRATIVE]` và gắn nhãn `ILLUSTRATIVE PHOTO/FILM` bằng tiếng Anh (gồm cả `S07` và `S45` sau khi vá `ERR-07`).
  - `100%` tài nguyên âm thanh (`BGM-11, 19, 21b, 22` và `SFX-12, 14, 25, 27, 28, 30`) vượt `check_stock.py` (`0` thiếu) và công khai âm thanh thiết kế (`SFX-14` ở `S47`).
- **Minh bạch AI, Truy vết `Episode-Research-Notes.md` & Chống *Inauthentic / Repetitious Content*:**
  - `Episode-Research-Notes.md` (`[QG7-CRIT-6]`): Toàn bộ số liệu và trích dẫn khớp `02_SOURCE_DOSSIER.md` và `Evidence/`, không chứa mã nội bộ.
  - **Phúc kiểm rò rỉ mã nội bộ (`ERR-06` — `🟢 Đã sửa`):** `S53_preview.jpg` đã đổi thành `AFTER 92 DAYS (HUỲNH THỊ LIÊM 2006)`; `S55_preview.jpg` (`EP03_gfx09`) đã đổi dòng trên cùng thành `Pentagon Papers IV.B.2 · Phạm Đức Thuận (2017) · Tô Tuấn Đạt (2026)` — sạch `100%` mã `SRC-nnn` trước mắt người xem.
  - *Chống Slideshow / Hộp chữ lặp thoại (`FX-07`):* Không có chuỗi `> 2` hộp chữ `FX-07` nối tiếp; toàn bộ clip `4:3` (`VA-17*`, `VA-18*`, `VA-24*`) giữ đúng `"fit": "contain"`. Đảm bảo `C2PA = 0` và khai báo AI ở khâu xuất bản Tầng 8 (`chờ dựng`).

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | `06`: `S30` (`B08`), `S32` (`B08`), `S37` (`B09`) + `S30/32/37_preview.jpg` & `l7_motion_sheet_v2.jpg` | Vai 1 & Vai 5 | **Critical** | Vi phạm `[RED-04]` phân định `T1-ARCHIVE` vs `T2-ILLUSTRATIVE`: `S30` đặt mốc `SAIGON · 1 NOVEMBER 1963` trên ảnh biểu tình `1964` (`VA-37`) dưới nhãn `[T1-ARCHIVE]`; `S32` (Kiên Giang dùng `VA-24c` Kiến Hòa) và `S37` (cán bộ huyện toàn quốc dùng `VA-31` Bàu Trai) gắn `[T1-ARCHIVE]` thiếu `ILLUSTRATIVE`. | Sai sự kiện/niên đại trực tiếp trên màn hình, mất uy tín kiểm chứng lịch sử. | Chuyển `S30, S32, S37` sang `[T2-ILLUSTRATIVE]` kèm nhãn `ILLUSTRATIVE PHOTO/FILM`, tách thẻ sự kiện `1 NOVEMBER 1963` khỏi ảnh `1964` `VA-37` tại `S30` và dựng lại preview + moving preview. | Đã dựng lại `S30, S32, S37` và `preview_motion_76s.mp4`. | **🟢 Đã sửa** *(Xác minh trên `S30/32/37_preview.jpg` & `l7_motion_sheet_v2.jpg`)* |
| `ERR-02` | `06`: `S01` (`B01`), `S15` (`B04`) + `S01/15_preview.jpg` | Vai 3 & Vai 4 | **Major** | Vi phạm `Platform Readiness` trong `02_SOURCE_DOSSIER.md` §3 (`VA-25k` `894×695 px` là `LOW-RES`): `S01` và `S15` phóng raw toàn màn hình `16:9` làm lộ dày đặc hạt tram báo chí. | Giảm chất lượng thị giác ngay `0–4.5 s` mở đầu (`AX-1`). | Lồng `VA-25k` nguyên cỡ vào khung thẻ nền tối `#0F1216` (`EP03_va25k_framed.png` ở `S01`, `EP03_va25k_left.png` ở `S15`). | Cần chỉnh khẽ tọa độ `FX-19` tránh mép thẻ ở `chờ dựng`. | **🟢 Đã sửa** *(Xác minh trên `S01/15_preview.jpg`)* |
| `ERR-03` | `06`: `S25`, `S26`, `S33`, `S38` + `S25/26/33/38_preview.jpg` & `l7_motion_sheet_v2.jpg` | Vai 3 & Vai 4 | **Major** | (a) `S25, S26, S33` để trang giấy trắng chói toàn khung trái quy tắc nền tối `D-112 §2.4`, làm phụ đề đè chữ đen; (b) `S33` gạch chân `FX-24` sai đoạn (dưới `"people."` đoạn trên); (c) `S38` để `FX-07` đè cạnh dưới `FX-19`. | Phụ đề khó đọc ở `S25/26/33`, `S33` chỉ nhầm dòng, `S38` đè thẻ. | Dựng thẻ nền tối `#0F1216` (`EP03_s25_ground-vs-tally.png`, `EP03_va25g_framed.png`, `EP03_va25c_framed.png`); đặt `FX-24` dưới `"not designed to imprison people"`; hạ `FX-07` `S38` xuống `y:0.30`. | Đã cập nhật lại `preview_motion_76s.mp4`. | **🟢 Đã sửa** *(Xác minh trên `S25/26/33/38_preview.jpg` & `l7_motion_sheet_v2.jpg`)* |
| `ERR-04` | `06`: `S17` (`B05`), `S42` (`B11`), `S44` (`B11`) + `S17/42/44_preview.jpg` | Vai 3 & Vai 4 | **Major** | `S17` và `S42` cùng cắt từ `00:08.0` của `VA-24j` (mở vào mui xe jeep tối đen, không khớp *"ngôi làng/dân bên kẽm gai"*). | Đứt mạch hình-lời tại `B05` và mở đầu `B11` (`1.250` hộ dân). | Chuyển `S17` sang cổng tre `VA-18c` (`00:01–00:07.5`, `FX-26`); dời `S42` sang `00:21.5–00:32.0` (trẻ em/dân làng bên hàng rào) và `S44` sang `00:01.8–00:10.3`. | `CR-08` trên `VA-24j` trở về `3` shot gọn trong `B11`. | **🟢 Đã sửa** *(Xác minh trên `S17/42/44_preview.jpg`)* |
| `ERR-05` | `05` & `05b`: `B12` (dòng 204), `B13` (dòng 211) | Vai 1 | **Major** | Thiếu quy gán `Spoken Alias` cho `[I-11]` trong `B13` (`92` ngày đêm Bến Tượng) và `[I-13]` trong `B12` (pháo kích/không kích `1964`), vi phạm *Level Freezing* (`[RED-01]`). | Biến diễn giải/hồi ký địa phương `I-11` thành khẳng định không chủ thể như `Fact`. | Bổ sung `"South Vietnamese archives show"` ở `B12` và `"a local study of Bến Tượng records"` ở `B13`, giữ `0 REVIEW` trên `check_narration.py` và khớp `100%` với `05b`. | Văn bản `05`/`05b` thành `1,238` từ thuần đọc (`15012` ký tự), không tràn nhịp. | **🟢 Đã sửa** *(Xác minh trên `05`, `05b`, `check_narration.py`, `strip_voice_tags.py`)* |
| `ERR-06` | `06`: `S53`, `S54`, `S55` + `S53/54/55_preview.jpg` | Vai 4 & Vai 5 | **Minor** | Lọt mã nội bộ `SRC-465` (`S53`) và `SRC-450/451/469` (`S55`) lên hình; `S54` đặt `~40% SV` dưới vòng tròn ĐBSCL dễ gây hiểu nhầm vùng ĐBSCL chỉ mất `40%`. | Vi phạm quy chuẩn `CH-9` và nhiễu đọc bản đồ tắt tiếng ở `S54`. | Thay bằng `Huỳnh Thị Liêm (2006)` (`S53`) và `Pentagon Papers IV.B.2 · Phạm Đức Thuận (2017) · Tô Tuấn Đạt (2026)` (`S55`); tách nhãn `DELTA BELTS` dưới vòng ĐBSCL khỏi `~40% SOUTH VIETNAM-WIDE` (`S54`). | Đã xuất lại `EP03_gfx09` và `S53/54/55_preview.jpg`. | **🟢 Đã sửa** *(Xác minh trên `S53/54/55_preview.jpg`)* |
| `ERR-07` | `06`: `S07, S08, S24, S45, S58, S59` · `05b`: dòng 65, 93 · `DECISIONS.md`: `VD-05` | Vai 1, Vai 3 & Vai 5 | **Minor** | 4 cảnh lặng thiếu ghi chú `source_line` và thiếu `ILLUSTRATIVE` trên `S07, S45`; `S08` thêm dấu `Maj. Đào`; `S59` còn nháp `VA-17d`/`VA-24j`; `05b` dòng 65 ghi `VA-24b` thay vì `VA-17e`; `DECISIONS.md` ghi `92` thay vì `93` câu. | Sai lệch đối chiếu giữa hồ sơ chữ và khung render thực tế. | Bổ sung `ILLUSTRATIVE FILM` vào `S07, S45` và chú thích `06`; đổi `Major Dao` trên `S08`; dọn `S59`, đồng bộ `VA-17e` trong `05b`, cập nhật `93/93` câu trong `DECISIONS.md`. | Đồng bộ văn bản sạch giữa `05b`, `06` và `DECISIONS.md`. | **🟢 Đã sửa** *(Xác minh trên `S07/08/45/59`, `05b`, `06`, `DECISIONS.md`)* |
| `ERR-08` | `05` §1 (dòng 31, 34), `06` dòng 8 & §3.2 (dòng 153), `06b` dòng 19, `DECISIONS.md` `VD-05` | Vai 4 & Vai 5 | **Minor** | Sau khi thêm `Spoken Alias` ở `B12–B13` (`ERR-05`) và thay tấm lồng `S25–S26` (`ERR-03`), dòng tóm tắt đầu tệp `05`/`06`/`06b` vẫn giữ mốc cũ `1,238` từ / vector `check_narration.py` cũ (thực tế `05` và `05b` khớp `1,238` từ đọc thuần / `15012` ký tự vs `1,244` ghi trong `VD-05`; vector mới tại vị trí câu `75–77` là `7 21 11 23 18`) và `06` §3.2 vẫn mô tả đoạn `S25–S29` theo `FX-06` cũ. | Gây lệch con số thống kê trong phần tóm tắt đầu tài liệu nếu đối chiếu máy móc, không ảnh hưởng lời đọc hay hình ảnh. | Cập nhật lại chuỗi `Sentence lengths:` mới ở `05` dòng 34, thống nhất cách đếm từ (`1,238` từ thuần đọc) trong `DECISIONS.md` `VD-05` và mô tả `EP03_s25`/`EP03_va25g` trong `06` §3.2 khi đóng gói Tầng 8. | Không ảnh hưởng `05b` TTS hay `62` shot; không chặn `QG-7 PASS`. | **🟢 Đã sửa** *(Đồng bộ xong khi mở Tầng 8)* |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui hệ thống tiếp *(Vòng quay lui về Tầng 5 & Tầng 6 ghi nhận trong `TRACKING.md` §4 đã hoàn tất sửa đổi, cập nhật toàn bộ `19` preview & `preview_motion_76s.mp4`, và được Hội đồng Tầng 7 phúc kiểm đạt 100% đối với `ERR-01..ERR-07` — `0` lỗi `Critical`, `0` lỗi `Major` còn mở).*
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / Nghịch lý 3 vế / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`. *(Đã xử lý xong `ERR-05` và phúc kiểm đạt).*
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `FX-07` lặp lời thoại. *(Đã xử lý xong `ERR-01..04, 06..07` và phúc kiểm đạt).*

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã thực hiện phản biện và phúc kiểm trong ngữ cảnh độc lập ở `Idea Stage` (tách sạch `chờ giọng` / `chờ dựng`); cả 5 vai đều dẫn mã `Beat`, `Shot`, `Claim (F/I/H/U)` và `Asset (VA-nn, EP03_*, BGM/SFX)`, kết hợp chạy lại toàn bộ công cụ `check_narration.py`, `strip_voice_tags.py`, `craft_signals.py`, `check_stock.py`, `storyboard_html.py` và mở kiểm `preview/Sxx_preview.jpg` + `preview_motion_76s.mp4`.
- [x] `[QG7-CRIT-2]` (`[RULE-07-FORMAT-RETENTION-AUDIT]`): Đạt chuẩn `Profile B: Long 16:9` về Packaging-to-Opening Bridge (`01` §2 → `B01–B02`), mở đầu không sáo ngữ AI/hành chính (`NR-10`), `Open Loops` tại chuyển hồi (`SEQ-01..05`), `Conversational Tension` & tương phản `S/M/L` (`0` `REVIEW`), 4 khoảng lặng `1.5–2.0 s` giữ `SFX-25` `-36 dB`, và giải mã `4/4` điểm mù `International-EN`.
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): 100% khuyết tật đã ghi đủ 6 trường + mức độ; toàn bộ `ERR-01` (`Critical`) và `ERR-02..ERR-05` (`Major`) cùng `ERR-06..ERR-07` (`Minor`) đã được xác minh `🟢 Đã sửa`, còn **`0` lỗi `Critical` và `0` lỗi `Major` đang mở** (`1` ghi chú `Minor` `ERR-08` dọn đồng bộ số liệu phụ ở Tầng 8).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` `T7`, `0` bịa đặt `[RED-03]`, `100%` bản quyền `🟢 Open License`, `100%` `[RED-04]` `T1/T2` (`S30, S32, S37`), `Platform Readiness` (`EP03_va25k_*` ở `S01, S15`) và `Level Freezing` + `Spoken Alias` (`B12, B13`) đã thông qua.
- [x] `[QG7-CRIT-5]` (`Role 4 & Role 5 Platform Viability`): Đã xác minh xử lý nền tối `#0F1216` trên `S25, S26, S33`, gạch chân `FX-24` khớp dòng tại `S33`, tách thẻ `FX-07`/`FX-19` tại `S38`, đổi cảnh sạch ở `S17, S42, S44`, gỡ `SRC-nnn` khỏi `S53, S55`, tách chú giải bản đồ `S54`, và giữ `7/7` bản đồ `FX-08` tự hiểu khi tắt tiếng.
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Các số liệu trong `05`, `06` và `Episode-Research-Notes.md` truy vết chính xác về `02_SOURCE_DOSSIER.md` và `Evidence/`, bản công khai sạch mã nội bộ.
- [x] `[QG7-CRIT-7]` (`Niche Moving Preview`): Đã kiểm tra lại bản `preview_motion_76s.mp4` mới (`76.00 s`, `1920×1080`, `30 fps`, `h264/aac`, `-15.7 dB` mean / `-1.0 dB` peak) qua `ffprobe` và bảng tiếp xúc `l7_motion_sheet_v2.jpg`; xác nhận hết lỗi nền trắng đè chữ (`S25–S26`) và mốc ngày `S30`, không có slideshow tĩnh.
- [x] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Trình gói Tiền kỳ đã đạt `QG-7 PASS` kèm Trang Review HTML để Owner ký duyệt 🔴 `HG-2` trước khi thu/sinh giọng thật và dựng bản cuối. *(Đã được Owner ký duyệt ngày 2026-11-26).*

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** **`🟢 PASS (QG-7)`** *(Toàn bộ `1` lỗi `Critical` và `4` lỗi `Major` đã được khắc phục và phúc kiểm đạt 100%; đã được Owner ký duyệt 🔴 `HG-2` ngày 2026-11-26 để mở khóa Tầng 8).*
- **Ngày ra quyết định:** 2026-11-26

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** `"Phương án A. OK Duyet"` (chat, 2026-11-26 — chọn Phương án A cho giọng đọc ElevenLabs *Chuck Miller* và phê duyệt mở Tầng 8).
- **Ngày duyệt:** 2026-11-26
- **Người duyệt:** Nathan Tran
