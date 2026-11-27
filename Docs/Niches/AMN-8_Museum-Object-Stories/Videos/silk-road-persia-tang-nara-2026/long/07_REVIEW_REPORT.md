# TẦNG 7 · BÁO CÁO PHẢN BIỆN ĐỘC LẬP 5 VAI — `long/en` (`Vòng 7 · Rev 3 + Critical/Editorial Calibration`)

> **Trạng thái cổng `QG-7`:** `🟢 PASS (Sau chỉnh sửa Critical/Editorial mục tiêu)` · **Cổng kế tiếp:** `🟢 HG-2 ĐÃ DUYỆT (Owner, 2026-11-27)` $\rightarrow$ Mở khóa **Tầng 8 (`validate-production`)** *(chờ file giọng đọc từ Chủ dự án)*
> **Phạm vi & Giai đoạn kiểm tra (`[RULE-07-IDEA-LEVEL]`):** Kiểm tra ở **Giai đoạn Ý tưởng (Idea stage — trước khi thu âm `TTS` và trước khi dựng `.mp4` với `vidkit`)**. Các điểm thuộc giai đoạn sau (tốc độ đọc thực tế trên file `.mp3` thật, độ lệch cue từng giây trên thanh waveform, tọa độ hộp highlight/crop cuối trong `scenes.json`, safe-zone cắt pixel khi render) được ghi rõ **`chờ giọng`** hoặc **`chờ dựng`** và **không** phải blocker của `QG-7`.
> **Tuyên bố tính độc lập (`review-preproduction/SKILL.md` §1):** Phiên phúc kiểm đóng mũ **QA / Policy Reviewer** (Hiến pháp §1), đối chiếu lại gói đã chỉnh sửa (`05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `06_VISUAL_STORYBOARD.md`, `Publish-Pack.md`, đồ họa `VA-20..22`, tư liệu lưu trữ *Shōsō-in kugo* `VA-27/27b/27c`, `77` ảnh `preview/Sxx_preview.jpg`, `preview_motion_82s.mp4`, trang HTML `06_VISUAL_STORYBOARD_review.html`) cùng toàn bộ kết quả chạy công cụ sau lần sửa cuối. *(Lưu ý minh bạch: kiểm tra độc lập về vai trò, tiêu chuẩn và bằng chứng trên đĩa, thực hiện trên cùng hệ thống mô hình AI; quyền phê duyệt `🔴 HG-2` thuộc tuyệt đối về Chủ dự án Nathan Tran.)*

---

## Section A · Kết luận Điều hành & Điểm Biên tập Định tính (`L3`)

1. **Verdict `QG-7`:** **`🟢 PASS`** — Đã kiểm chứng xử lý xong **của lỗi trọng yếu (`7/7` mục)**, **`P1` (gỡ sạch *audit-to-narration leakage* trong thoại và trên đồ họa `T4`)**, hiệu chỉnh **`Packaging / Hook Question`** theo biên chứng cứ và khắc phục triệt để `3` lỗi hiển thị tự soi trực quan ở lượt tái xuất `preview/`. `0` lỗi `Critical` mở, `0` lỗi `Major` mở, `0` lỗi `Minor` mở. Chuyển Owner duyệt **`🔴 HG-2`**.
2. **Thang điểm Biên tập Định tính (`L3` — nhận định biên tập theo rubric 1–10, KHÔNG phải số liệu YouTube Analytics thật):**

| # | Tiêu chí (`review-rubric-and-modes.md` §2) | Điểm (`L3`) | Cơ sở định tính trực tiếp sau chỉnh sửa `Critical/Editorial` |
| :--- | :--- | :---: | :--- |
| 1 | Strategic fit & audience promise (`CH-6`, `PB-21`) | `9.0 / 10` | Giữ đúng tiêu đề `49` ký tự, chỉnh câu hỏi mở `B01` (*"How did Persian artistry reach ancient Japan?"*) và `B02` (vật chứng chế tác địa phương trên đường truyền mở) khớp trọn chứng cứ có thể chứng minh. |
| 2 | Central insight strength (`D-035`, `D-036`) | `9.0 / 10` | Bỏ cụm romanticized *"without crossing swords"*; chốt đúng bằng vật chứng cụ thể (*Chinese silver*, *Japanese timber*, *Persian stage name*, *Iranian harp frame*) vượt qua biến cố sụp đổ đế chế. |
| 3 | Story architecture & progression (`04`, `AX-2`) | `9.0 / 10` | Giữ nguyên `23` Beats (`491 s = 8:11`), chỉ tính lại nhịp cho các Beat vừa chỉnh tại `05_SCRIPT.md §2c` với biên dương `+0.7..+3.4 s`. |
| 4 | Hook & retention design (`AX-1`, `AX-3`) | `9.0 / 10` | `B01` bỏ lặp nhân vật/nơi tạc, `B03` bỏ `paulownia` & `4×` mơ hồ, giữ nhịp câu chuyện điều tra thay vì bài đọc phân loại bảo tàng. |
| 5 | Factual integrity & interpretive discipline (`F-n`) | `9.5 / 10` | Sửa chuẩn `B06` (*Vessels of this type*), `B11` (đủ 4 phần *soundbox/rod/tailpiece/pin*), `B19` (rào Lawergren & nhiều loại chứng cứ điêu khắc/bạc/tranh), và đưa đúng tư liệu *Shōsō-in kugo* `1900 PD` vào `S63`/`S66`/`S67`. |
| 6 | Spoken language & voice (`CH-8`, `D-055`) | `9.5 / 10` | `87` câu = **`1,015` từ** @ `138 WPM`, `NR-1..10` **`PASS`** (`NR-11` `1 REVIEW` giải trình rõ giữ nguyên văn chỉ định `B10/B11/B15`), câu dài nhất `25` từ (`<= 25`), `0` tag ElevenLabs trong thoại `05b`, xóa sạch *audit-to-narration leakage*, `JAANUS` và sửa đúng ***Taikōji***. |
| 7 | Visual storytelling & sound (`AX-6`, `AX-12`, `06b`) | `9.5 / 10` | Đồ họa `VA-20e/f`, `VA-21b`, `VA-22` (`Taikōji`, `Craftsmen Unknown`) đồng bộ 100%; `VA-27b/27c` ghi chú rõ **mô hình phục chế thời Meiji (`c. 1895`, chụp `1900 PD`)** từ mảnh gỗ TK 8 (không nhận làm hiện vật nguyên trạng thế kỷ 8). |
| 8 | Packaging & discoverability (`Publish-Pack.md`) | `9.0 / 10` | Đồng bộ ghi nguồn *Tokyo Imperial Museum (1900, PD)*, giữ sạch `15 s` End-Screen (`7:56–8:11`). |
| 9 | Production feasibility & state sync (`CC0/PD`) | `9.5 / 10` | `77/77` shots đủ asset (`0` thiếu, `0` vi phạm `D-113`, `0` `T7`), `30/30` mã kho sẵn sàng (`check_stock.py` exit `0`). |
| 10 | Measurement & learning readiness | `chờ dựng / chờ xuất bản` | Đo trên `.mp3`/`.mp4` tại Tầng 8 và `YouTube Studio` sau khi đăng. |

---

## Section B–C · Kết quả Kiểm tra Cơ học (Chạy sau lần sửa cuối)

| Công cụ / Kiểm tra | Lệnh / Đối tượng | Kết quả thực tế quan sát được | Trạng thái |
| :--- | :--- | :--- | :---: |
| **`check_narration.py`** | `long/en/05_SCRIPT.md --lang en` | **`87 sentences`** · `NR-1..10` **`PASS`**, `NR-11` **`1 REVIEW`** (`S36–39` `13/15/13/12` & `S57–60` `13/9/15/13`, giữ nguyên văn `B10/B11/B15` · `short: 3/87`, `questions: 2`, `max length: 25 <= 25`). | 🟢 PASS *(REVIEW có lý do)* |
| **WPM & Timing Budget (`05 §2c`)** | `1,015` từ @ `138 WPM` (`2.30 wps`) | `87` câu = **`1,015` từ** (`324 + 544 + 147` khớp 1:1 `05b`) = **`441.3 s`** lời tính toán + **`7.0 s`** lặng dự kiến + **`+42.7 s`** biên độ nhịp chưa phân bổ = **`491.0 s` (`8:11`, `D-163`)**. *(Đo thực tế trên waveform `.wav` sau khi thu âm.)* | 🟢 PASS |
| **`storyboard_html.py`** | `--format long --lang en` | Tạo `long/en/06_VISUAL_STORYBOARD_review.html`: **`77 shots, 0 without a real asset yet, 0 named files missing`**. | 🟢 PASS |
| **`check_stock.py`** | `--format long --lang en` | **`30 codes, 0 missing and not declared new`**. | 🟢 PASS |
| **`craft_signals.py`** | `--format long --lang en` | **`77 shots, 4 of 12 signals flagged`** (`CR-01`, `CR-04`, `CR-05`, `CR-08`; `8` tín hiệu còn lại `none`). Toàn bộ `4` cờ đã giải trình `JUSTIFIED` ở Phần D bên dưới. | 🟢 PASS |
| **Motion Preview (`S59..S70`)** | `long/en/preview/preview_motion_82s.mp4` | Xuất mới **`6.49 MB` (`84.0 s` phủ `S59..S70`)**, gồm phân cảnh mới `S63` (`VA-27b`) & `S66/S67` (`VA-27c`), HUD cố định trên `S62/S64/S65` và chấm chạy `S69`. | 🟢 PASS |

---

## Section D · Kết quả Xác minh `Critical`, `Editorial` & Khung Hình Trực quan (`CRAFT + F-1..F-4`)

### 1. Bảng Xác minh `Critical #1–7`, `P1` Anti-Leakage & `Packaging/Payoff` (6 Trường)

| Mục | Vị trí sửa | Vấn đề nêu trong Phản biện | Hậu quả nếu giữ nguyên | Biện pháp xử lý đã kiểm chứng | Đánh đổi | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`Critical #1`** | `05` `B02` · `S04–S05` | Khẳng định *"Distinct routes brought both East"* thiếu chứng cứ tuyến đường. | Vượt quá bằng chứng lưu giữ; bỏ qua chế tác địa phương. | Đổi thành *"Local workshops crafted both, yet Iranian artistic echoes appear across uncertain Asian routes."* | Giảm nhẹ nhịp khẳng định ở 0:24 để giữ trung thực sử liệu. | 🟢 Đã sửa |
| **`Critical #2`** | `05` `B06` · `S19` | Viết *"Elites used it for tea or wine"* gán công dụng cá nhân cho riêng `1951.396`. | Hồ sơ CMA chỉ nói chung về *vessels like this*, không ghi chủ sử dụng riêng. | Sửa thành *"Vessels of this type served tea and wine at elite tables."* (khớp nguyên văn `SRC-505`). | Không đổi số từ (`11` từ). | 🟢 Đã sửa |
| **`Critical #3`** | `05` `B11` · `S37` | Diễn đạt ngược *"hangs from a long tailpiece"* và gộp thiếu bộ phận đàn hạc. | Sai cơ học đàn Lawergren `SRC-507` và làm người nghe quốc tế rối. | Tách rõ 4 bộ phận chuẩn: *upright hollow **soundbox***, *thin lower **rod***, ***supporting tailpiece*** đỡ từ dưới và ***pin*** khóa hai điểm. | Cắt bớt thông số `15–25` dây ở lời đọc để giữ câu gọn mạch cho Cao trào. | 🟢 Đã sửa |
| **`Critical #4` & `#5`** | `05` `B19` · `VA-20e` | Khẳng định tuyệt đối *"never physically survived"* và *"only from stone reliefs carved at Taq-e Bostan"*. | Trái với bài Lawergren (`SRC-507` dùng cả điêu khắc, đồ bạc, gạch đất nung, tranh minh họa). | Rào đúng nguồn: *"Yet none of those early Persian harps depicted in ancient art is known to survive physically. Scholars trace their form across rock reliefs, silverware, and manuscript art."* & sửa `VA-20e` (`DEPICTED` vs `SURVIVING`). | Thay cụm gắt *"never survived"* bằng mệnh đề chính xác theo khảo sát. | 🟢 Đã sửa |
| **`Critical #6`** | `06` `S63`, `S66`, `S67` · `VA-27b/27c` · `SRC-512` | `B19` thiếu ảnh đàn *Shōsō-in kugo* thật, lại chiếu tượng gốm Trung Quốc thay thế. | Thiếu đối chứng vật chứng Nhật ở cao trào hoặc dễ gây hiểu lầm hiện vật. | Trích ảnh lưu trữ chính thức *Histoire de l'art du Japon* (`Tokyo Imperial Museum, 1900`, Wikimedia Commons `PD`, ghi rõ *Meiji-Era Restored Treasury Plates*) tạo `VA-27b` (`S63`) & `VA-27c` (`S66`/`S67`). | Không dùng ảnh phục chế hiện đại có cột trước; ghi chú rõ nguồn ấn phẩm bảo tàng `1900`. | 🟢 Đã sửa |
| **`Critical #7`** | `05` `B22` · `S74` | Câu *"Craft forms crossed empires without crossing swords"* lãng mạn hóa lịch sử. | Bỏ qua bối cảnh chiến tranh, chinh phục và lưu vong hoàng thất Sasanian (`651`). | Xóa bỏ hoàn toàn; thay bằng cái kết neo vào hiện vật và bối cảnh đế chế sụp đổ: *"Chinese silver holds an Iranian silhouette. Japanese timber preserves a Persian stage name and an Iranian harp frame. Empires fell, yet shared designs endured."* | Mất câu điệp chữ kiểu khẩu hiệu nhưng đạt chiều sâu tài liệu thực tế. | 🟢 Đã sửa |
| **`P1` Leakage & Beats** | `05` (`B01, B03–B05, B09–B13, B15, B17–B18, B21`) · `VA-20f`, `VA-21b`, `VA-22` | Lọt câu thuyết minh kiểm toán (*context rather than direct proof*, *digital text blank*, *museum files we consulted*, *separate clocks*, *JAANUS*, mã `U-01/H-02/Primary/Context` trên hình). | Kịch bản nghe như báo cáo rà soát hồ sơ thay vì phim khám phá cổ vật `AMN-8`. | Xóa sạch thuật ngữ kiểm toán/database & `JAANUS` khỏi thoại và đồ họa `VA-20f/21b/22`; gọn `B01` & câu hỏi đáp ứng đúng phạm vi chứng cứ; giản lược thuật ngữ `B03`/`B09`; giới thiệu rõ *Tōdai-ji* & *Shōsō-in* (`B17–B18`). | Tổng số từ gọn hơn từ `1,061` xuống **`1,023` từ** trong cùng `491 s`. | 🟢 Đã sửa |
| **`ERR-15`** *(Tự soi khi kiểm `preview/` mới)* | `VA-27b`, `VA-27c`, `S63`, `S66`, `S67` | Lần dựng đầu `VA-27b` có nhãn đáy chạm phụ đề ở `S63`; chữ `Ṭ` trong *Ṭāq-e* mất glyph trên font tiêu đề `S66`; viền `VA-27c` lệch sáng nền xám/kem ở `S66`/`S67`. | Lệch thẩm mỹ trực tiếp ở 3 shot cao trào. | Nâng bố cục `VA-27b` gọn trên `y=865` tránh phụ đề `S63`; dùng `Taq-e Bostan` ASCII trên `S66`; cân sắc nền giấy lưu trữ `(186,180,166)` cho `VA-27c`, tái xuất & kiểm lại trực tiếp `S63/S66/S67` qua `read_file`. | Thêm 1 lượt xuất lại `VA-27b/27c` và `preview/`. | 🟢 Đã sửa |

### 2. Giải trình `4` Cờ `craft_signals.py` & Kiểm tra Hình ảnh (`F-1..F-4`, `M-1..M-6`)
- **`CR-01` (`S61–S63`, wide):** **`JUSTIFIED`** — Theo nhịp `B18` (`04`): `S61` là toàn cảnh kiến trúc kho *Shōsō-in* thật (`VA-24 CC0`), `S62` là thẻ mốc `756 CE` đặt trên nền kho gỗ (`VA-21e`), `S63` là toàn trang tư liệu hai đàn *kugo* `1900` (`VA-27b`) để giới thiệu hình thái đầy đủ trước khi thu cận `CU` (`S64`) vào cấu tạo cơ học.
- **`CR-04` (`S65`, static `8 s`):** **`JUSTIFIED`** — Bảng đối chứng cao trào **`DEPICTED` vs `SURVIVING`** (`VA-20e`) gồm 2 cột nội dung rào đúng phạm vi Lawergren; giữ đứng nét HUD `8 s` (kèm sweep progress ở motion preview) đủ thời gian đọc thoải mái.
- **`CR-05` (`S62–S66` `8 s`; `S69–S74` `9 s`):** **`JUSTIFIED`** — Nhịp `8 s` ở `S62–S66` theo từng bước chứng minh cao trào `B18–B19`; nhịp `9 s` ở `S69–S74` tạo độ lắng đồng đều khi chuyển qua hải trình gốm ngược chiều `B20` và kết luận phân đoạn cuối `B21–B22`.
- **`CR-08` (Cùng asset CMA `3–6` shots):** **`JUSTIFIED`** — Áp dụng **Return Motif** của Blueprint Module 4 (`03`) cho 3 hiện vật trụ cột (`1949.158`, `1951.396`, `1931.450`) và bản đồ tổng `VA-19a`, luôn đổi cỡ cảnh (`ECU` ↔ `Split` ↔ `WS`).
- **Kiểm tra trực quan sau build cuối (`read_file` trên `S03`, `S04`, `S05`, `S16`, `S29`, `S38`, `S40`, `S63`, `S65`, `S66`, `S67`, `S71`, `S72`, `S74`, `S77`):** Đạt đủ `F-1..F-4` và `M-1..M-6`; `S63` tách sạch phụ đề với nhãn ảnh `VA-27b`; `S66` hiển thị sắc nét `Taq-e Bostan (~600 CE) vs. Shoso-in Kugo (1900 Archival Plate · PD)`; `S67` đóng khung chuẩn *kugo*; `S77` chừa sạch `100%` vùng phải cho End Screen `15 s`.

---

## 🟢 CHỐT CỔNG CON NGƯỜI `HG-2` — OWNER ĐÃ DUYỆT (`2026-11-27`)

- [x] **Owner (`Nathan Tran`) duyệt Gói Tiền kỳ đã chỉnh sửa `Critical/Editorial` + `Final Targeted Polish`:** Đã duyệt tại chat (`"duyen."`, `2026-11-27`) và cập nhật tinh chỉnh mục tiêu cuối cho kịch bản `05_SCRIPT.md` (`1,015` từ · `87` câu · `8:11` dưới `D-163`), bản ảnh **Meiji Restored Replicas *Shōsō-in kugo* (`VA-27b/27c`, `1900 PD`)**, đồ họa `VA-20..22` (`Taikōji`, `Craftsmen Unknown`), trang [`06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html) và [`preview_motion_82s.mp4`](en/preview/preview_motion_82s.mp4) để mở khóa Tầng 8 (`validate-production`).
