# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

- **Video:** Gulf of Tonkin Incident 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** short EN "Two Readings, One Report" (9:16, 73 giây theo lịch; `short/en/`)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-19
- **Cổng chất lượng:** `QG-7` (thẩm tra gói tiền kỳ trước 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 **PASS có điều kiện, trình HG-2 theo lệnh Owner (2026-11-19, §10)**; trước đó 🟡 REVISE (vòng 6: N1, N2, N3, N6, N7 đã sửa, N4 và N5 chuyển "chờ giọng", xem §9; vòng 5, phản biện độc lập thứ ba: 0 Critical, 7 Major mới N1 đến N7, xem §8; vòng 4: các Major của vòng 3 đã sửa theo quyết định Owner, chờ thẩm tra lại, xem §7; vòng 3, phản biện độc lập: còn 1 lỗi gốc chưa sửa thật và 3 Major mới, xem §6; vòng 2: 4 Major đã sửa hoặc đã kiểm, nhưng người sửa và người kiểm lại là cùng một phiên và `ERR-03` chờ Owner xác nhận; chưa trình HG-2)
- **Phạm vi và giới hạn của phiên này:** đọc `03`, `04`, `05`, `05b`, `06`, `06b`, `02_SOURCE_DOSSIER.md (§1 đến §6)` (F-10, F-17, F-24, F-29, F-39 đến F-41), `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)`, `Sources.md` (SRC-421), `owner_review/level_6.md`; xem 4 khung xem trước (S01, S07, S09, S12). Chạy `storyboard_html.py --format short --lang en`: 13 shot, 0 tệp thiếu; `check_narration.py`: 2 dòng REVIEW (xem §1 vai 2); `strip_voice_tags.py --check`: 0 tag; `check_docs.py`: OK. **Chưa xem được** bản dựng có tiếng (chưa có giọng, chưa có `.mp4`), nên chuỗi *Voice → Timing* chưa kiểm được. **Chưa mở lại** tệp PDF Hanyok: các câu trích dựa vào bảng kiểm từng chữ của kịch bản §3, `02_SOURCE_DOSSIER.md (§1 đến §6)` và chữ đọc được trên khung S11/S12. Phiên này không viết kịch bản hay storyboard, nên đứng ngoài tác phẩm.

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật
- **Đánh giá tổng quan:** Phần lớn các dòng `[F-n]` khớp với bảng kiểm từng chữ (§3 kịch bản): ngôn ngữ "may", "likely", "Hanyok wrote", "unknown" được giữ; không có "mistranslated", không có nhân quả "vì". Điểm mạnh nhất của gói là việc tách ba thứ (bản gốc tiếng Việt thiếu, báo cáo San Miguel, bản NSA).
- **Điểm rủi ro:** (1) B03 và B05 dùng hai chữ khác nhau cho hai tài liệu San Miguel khác nhau mà người nghe không phân biệt được (`ERR-01`). (2) B05 nói "ships" trong khi câu Hanyok hiện trên màn hình nói "boats" (`ERR-02`). (3) B02 dẫn `[F-10, F-24]` nhưng không có dòng nào trong hai F này nói phi hành đoàn "take to be enemy boats" (`ERR-07`). (4) "sent to Washington" so với địa chỉ thấy trên trang 207 (`ERR-08`).

### Vai 2: Nhà phê bình Tự sự & Cấu trúc
- **Đánh giá tổng quan:** Mạch trinh thám rõ: câu trích, đêm 4/8, hai cách đọc, Washington, giới hạn bằng chứng, quay lại câu trích. Khoảng lặng 2 giây trước trang NSA là điểm nhấn tốt. Kết "Both readings remain" giữ được trung lập.
- **Điểm rủi ro:** 3 giây đầu chữ trích bị làm mờ có chủ ý (độ mờ 0,3), người xem chưa đọc được gì trong lúc quyết định có lướt đi không, hook nằm hoàn toàn ở lời đọc. S11 và S12 (19 giây) là hai khung tĩnh của cùng một trang (`ERR-11`). B04 đặt "treated as direct evidence" rồi "The next day, American planes strike" liền nhau: có gán nguồn, nhưng người nghe vẫn suy ra nhân quả (`ERR-10`).
- **Trả lời hai dòng REVIEW của `check_narration.py`:** NR-1 ("-…" ×3) và NR-5 (hai "câu" 34 từ) là nhiễu do bộ tách đọc các dòng trích dẫn `>` và nhiều dòng liền nhau thành một; ba câu B04 mở bằng "In Washington", "Hanyok wrote", "The next day" và bốn câu B05 mở bằng "How", "Neither", "Without", "He"; câu dài nhất đo ở bảng §1 kịch bản là 16 từ. Cả hai: không phải lỗi thật.
- **Ba tầng nghe (written, spoken, narrative voice):** written: sạch. Spoken: có hai chỗ người nghe lần đầu sẽ vấp (`ERR-01`, `ERR-02`); "Both readings remain" chưa rõ "readings" nào khi vừa nghe "comrades" và "ships" cách đó 40 giây. Narrative voice: một người kể điềm tĩnh, nhất quán; "caught in the dark" hơi giống phim tài liệu nhưng chấp nhận được.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn
- **Đánh giá tổng quan:** Gói giữ đúng ý đồ HG-1: một bản tin, hai cách đọc; không có cảnh chiến đấu; bản đồ có nhãn `Schematic`; Source Representation làm tốt (hai trang thật có nhãn nguồn, thẻ trống thừa nhận cái không có).
- **Điểm rủi ro:** Blueprint và kịch bản nói "nền đen, dòng teletype"; khung xem trước S01 là thẻ giấy sáng của bộ công cụ trên nền than (đã ghi ở storyboard §3.3, chưa phải lỗi mới). Khung S07 hiện nhãn khác storyboard (`ERR-04`). Mất khả năng đọc `TWO SHIPS` trên bản quét thấp độ phân giải ở kích thước điện thoại (`ERR-08`).

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng
- **Đánh giá tổng quan:** Dự án `VP-011_en` có `scenes.json`, 13 khung xem trước; mọi hiệu ứng cần (`info-card`, `map-journey`, `source-tag`, `dateline`, `document-highlight`) đã có trong bộ công cụ. Không thấy hiệu ứng nào đòi mã mới.
- **Đề xuất kỹ thuật:** (1) Trục kinh độ ở khung S09 in `-80°E … -74°E` cho bờ đông Hoa Kỳ (đáng ra W): lỗi nhãn trục của lớp bản đồ cho kinh độ âm (`ERR-06`); chuyển phiên viết mã (`develop-vidkit`), hoặc tắt nhãn trục ở S09. (2) Vị trí nhãn nguồn và phụ đề trong khung xem trước (nhãn y≈100, phụ đề y≈1695) lệch khỏi chính hướng dẫn của storyboard (nhãn tiêu đề ≥240 điểm ảnh từ mép trên; dòng đáy ≈1460) (`ERR-05`). (3) Chưa có giọng nên chưa có animatic: nhịp S05 (3 giây cho 7 từ), S07 (5 giây cho 12 từ) rất sát (`ERR-12`).

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền
- **Đánh giá tổng quan:** Không có ảnh chụp thực, âm thanh tự chế theo D-100, không nhạc bên thứ ba; kịch bản và lời đọc tự viết, không sao chép nguồn. Tỷ lệ khung là trang tài liệu: S05, S07, nửa S09, S11, S12 là khoảng 32 trong 73 giây; lời dẫn và nhãn là phần tự tạo, rủi ro Reused Content ở mức thấp nhưng nên giữ lời dẫn đè lên mọi khung (không để trang tĩnh quá dài không giọng).
- **Tình trạng giấy phép:** **chưa đạt tiêu chí nghiệm thu**. `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)` ghi `VA-05b`, `VA-67`, `VA-68`: "tác phẩm chính phủ Mỹ, thường miền công cộng, **chưa kiểm dấu riêng**". "Đã giải mật" không đồng nghĩa với "miền công cộng về bản quyền". Theo D-113, bản quyền chưa rõ là điểm dừng cứng (Owner quyết). Thêm: hai dòng cùng mã `VA-05b` mang hai nội dung khác nhau trong cùng sổ (`ERR-03`). `VA-60` còn được storyboard S04 ghi "tạm dùng" trong khi sổ ghi "không còn dùng". Nhãn "AI voice" và disclosure chưa có (Publish-Pack chưa viết; việc của bước publish, không chặn QG-7).

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

| Mã lỗi | Vị trí & Biến thể | Vai | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | B03 và B05 (lời đọc) [EN] | Fact; Narrative | **Major** | B03: "The station's English report reads 'two comrades'" (một tài liệu San Miguel **còn**, được Hanyok trích). B05: "Neither the Vietnamese original nor the station's translation is in the NSA's files" (bản dịch **T162-64**, mà Hanyok gọi là "a possible original translation of the entire message (or part of it)", không còn). Cùng chữ "station's" + "report/translation" cho hai tài liệu khác nhau; câu B05 còn bỏ chữ "possible" của Hanyok. Cơ chế: bảng kiểm §3 chỉ kiểm câu có khớp nguồn, không kiểm người nghe có phân biệt được hai tài liệu không | Người nghe thấy trang "station's report" ở S05 rồi nghe nó "không có trong hồ sơ": mâu thuẫn rõ; hoặc hiểu sai rằng trạm không có bản dịch nào | Quay lui **Tầng 5**: làm hai tài liệu có hai tên khác nhau trong lời đọc và giữ "possible"/"a possible" (ví dụ gọi bản đang cho xem là "a report from the station", còn bản mất là "the original and any first translation"); mọi chữ mới phải dò `F-41` và trang 208 (CS-008) | Đổi lời đọc đã được Owner duyệt (Tầng 5): cần Owner duyệt lại câu; 0 đến +3 từ, B05 đã ở sát cửa sổ 19 giây | 🟢 Đã sửa (bản 0.3): B03 "The station’s report, as quoted…"; B05 "The Vietnamese original and a possible station translation are not in the NSA’s files"; chờ Owner duyệt lại câu và thẩm tra lại |
| `ERR-02` | B05 câu 1 (lời đọc) và S11 [EN] | Fact; Director | **Major** | Lời đọc: "How 'comrades' became 'ships' is unknown". Câu Hanyok hiện trên màn hình ở S11 (và Visual Cue của B05) là "…changed from 'comrades'… to **'boats'**… is unknown". Lời đọc và chữ trên màn hình khác nhau ở chính từ then chốt; bảng §3 ghi dòng này ✅ mà không ghi chênh lệch (khác với dòng B03, có ghi) | Người xem đọc "boats" và nghe "ships" trong video nói về lệch chữ giữa các bản; trông như người làm video cũng sửa chữ trích | Quay lui **Tầng 5**: hoặc đọc "boats" kèm "in Hanyok's phrase", hoặc thêm một dòng nhãn nhỏ ở S11 `NSA text: "ships" · Hanyok's summary: "boats"` (Visual, Tầng 6) | Đổi chữ lời đọc cần Owner duyệt; thêm nhãn thì thêm chữ trên màn hình dọc vốn đã dày | 🟢 Đã sửa (bản 0.3): lời đọc B05 "How the word “comrades” changed is unknown" (không dùng ships/boats) và nhãn `NSA TEXT: “SHIPS” · HANYOK’S SUMMARY: “BOATS”` ở S11; chờ Owner duyệt lại |
| `ERR-03` | `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)` (`VA-05b`, `VA-67`, `VA-68`, dòng 50/108/112/138/139) | Platform | **Major** | Ba tài liệu ghi "thường miền công cộng, chưa kiểm dấu riêng"; không có bước kiểm đã ghi cho tệp PDF (nguồn tải: media.defense.gov, owner tải) về bản quyền hoặc về chất liệu bên thứ ba trong nghiên cứu. Cơ chế: nhầm "giải mật" với "miền công cộng"; `VA-05b` có hai dòng nội dung khác nhau (bản tự vẽ cũ và trang thật mới) cùng một mã | Dừng cứng theo D-113 và tiêu chí nghiệm thu QG-7 ("100% hình ảnh đã kiểm chứng bản quyền"); nguy cơ gỡ video hoặc khiếu nại nếu có chất liệu bên thứ ba trên các trang cắt | Kiểm trang bìa và trang bản quyền của PDF (cơ quan, tác giả là nhân viên chính phủ, điều khoản của nguồn tải), ghi kết quả vào sổ; xóa hoặc đổi mã dòng `VA-05b` cũ; nếu còn không rõ, đưa Owner quyết | Cần một lượt đọc PDF nhưng không đổi nội dung video | 🟢 Đã xử lý theo [D-148](../../../../../Decisions/D-148_amn13-hanyok-pages-us-government-work.md) (trợ lý quyết, ghi sổ và báo Owner): trên chính tệp PDF, không có dòng bản quyền nào; "Courtesy of Naval Historical Center" chỉ ở bản đồ và ảnh trang PDF 201, 213, 219, không ở trang 207 và 208 ta dùng; bìa ghi Hanyok, Center for Cryptologic History, NSA, giải mật 21/12/2007; 17 U.S.C. §105 đã đọc; đã gỡ dòng `VA-05b` cũ trùng mã |
| `ERR-04` | S07 (khung xem trước và storyboard) | Director; Fact | **Major** | Storyboard: nhãn `NSA version sent to Washington`. Khung xem trước: nhãn "Robert Hanyok, Spartans in Darkness (NSA, 2002; declassified 2007), pp. 207 and 208", **in đè lên chữ "SECRET KIMBO"** (khó đọc) và nói "pp. 207 and 208" trong khi khung chỉ có trang 207. Nhãn lỗi nằm ở chỗ nhãn nguồn là cơ chế tin cậy của cả Short | Nhãn sai nguồn trang; người xem không biết đây là bản NSA hay trang nào | Dùng nhãn của storyboard (`NSA version (T10-64), as reproduced in Hanyok's study, p. 207`), đặt ngoài vùng chữ tài liệu | Cần dịch nhãn ra vùng trống (khung trang đã kín khung 9:16) | 🟢 Đã sửa trong `scenes.json`: nhãn riêng từng trang (p. 208 San Miguel; p. 207 NSA T10-64) ở dòng nguồn, không đè chữ; khung S05 và S07 dựng lại; chờ Owner xem |
| `ERR-05` | S01, S07, S09, S12 (khung xem trước) | Production | Minor | Nhãn nguồn ở y≈100, phụ đề ở y≈1695; hướng dẫn của storyboard là ≥240 (nhãn trên) và dòng đáy ≈1460; hai vùng này thường bị giao diện Shorts và Reels che; ở S07 phụ đề đè lên chữ "SECRET KIMBO" | Phụ đề hoặc nhãn bị che trên điện thoại thật | Dời theo hướng dẫn, kiểm trên bản xem trước hiện hành của cả hai nền tảng (storyboard §1.5) | Trang tài liệu choán khung, ít chỗ để dời | 🟡 Sửa một nửa: phụ đề dời lên y≈1460 (`subtitle.bottom` 0,76) ở cả 6 cảnh; dòng nguồn ở y≈100 do `theme.source_y` của gói ngách, bộ công cụ chưa cho đè theo từng dự án (cần tính năng mới hoặc Owner đổi gói); kiểm trên bản xem trước Shorts và Reels |
| `ERR-06` | S09 (bản đồ Washington) | Production; Fact | Minor | Trục kinh độ in `-80°E, -78°E, -76°E, -74°E` cho bờ đông Mỹ (đáng ra `W`). Cơ chế: lớp bản đồ của bộ công cụ không đổi hậu tố cho kinh độ âm (đọc từ khung; chưa đọc mã) | Một sai sót địa lý hiện trên màn hình ở shot nói về độ chính xác | Tắt nhãn trục ở S09 (đúng tinh thần "sơ đồ, không tuyến") hoặc chuyển lỗi cho `develop-vidkit` | Mất lưới tọa độ ở một cảnh (hoặc chờ sửa mã) | 🟢 Đã sửa trong bộ công cụ (2026-11-19): `format_longitude` và `format_latitude` (`map_marks.py`) thay năm chỗ nhãn viết cứng ở `map_plate.py` và `map_relief.py`; trục S09 giờ in `80°W … 74°W`; test đơn vị và `test_regression_a_western_longitude_is_labelled_west_on_a_paper_plate`; khung S09 dựng lại và đã xem. Chưa có phản biện độc lập cho mã (quy tắc §7) |
| `ERR-07` | B02 câu 1 [F-10, F-24] | Fact | Minor | `F-10` và `F-24` nói về mục tiêu radar và khoảng cách; không nói "their crews take to be enemy boats". `F-24` còn bị dẫn mà lời đọc không dùng số nào | Mã F-n không chống đỡ cho từ "take to be enemy boats" (kiểm theo mã chưa phải kiểm theo nguồn) | Dò lại đúng F (hoặc thêm F-n về việc thủy thủ tin rằng mình bị tấn công, từ nguồn đã lưu) và bỏ `F-24` nếu không dùng | Một lượt dò nguồn | 🟢 Đã sửa: B02 "American destroyers are firing at radar contacts. [F-10]" (khớp Hanyok "shooting away at those radar returns"); bỏ F-24 |
| `ERR-08` | B03/B04 "sent to Washington"; S07 | Fact; Director | Minor | Trang 207 (khung S07) cho thấy địa chỉ nhận là Hạm đội 7, `USN-414T`, `NSAPAC REP PHIL`; `F-40` nói bản "đến Washington giữa chiều 4/8". Nhãn "sent to Washington" hiện cạnh một trang có danh sách nhận khác. Thêm: bản quét độ phân giải thấp, ô nhấn `two ships` nhỏ, khó đọc ở kích thước điện thoại (storyboard §4.2 chưa kiểm) | Người xem tinh ý thấy chênh; `TWO SHIPS` mờ trên điện thoại | Đổi "sent to Washington" thành "that reached Washington" (đúng `F-40`) hoặc bỏ cụm; phóng crop và tăng tương phản quanh dòng `two ships` | Đổi lời đọc đã duyệt (nhẹ) | 🟢 Đã sửa một phần: "which reached Washington" (khớp F-40) và nhãn S07 mới; khung `two ships` vẫn mờ ở bản quét thấp phân giải, kiểm khi có animatic |
| `ERR-09` | S12 (khung xem trước) | Production | Minor | Crop cắt giữa chữ ở hai mép ("decrypte", "can", "possi…", "th…"); trích bị lược khỏi trang | Trích dẫn ngắt, người xem đọc không trọn | Crop theo cột chữ, hoặc nới khung cho trọn dòng; kiểm không đổi nghĩa | Chữ nhỏ hơn trên khung dọc | 🟢 Đã sửa: `VA-68` cắt lại rộng hơn từ PDF (861×523, đủ dòng), nhấn chữ căn lại; khung S11b và S12 dựng lại và đã xem |
| `ERR-10` | B04 câu 2 đến 3 | Narrative; Fact | Minor | "treated the NSA version as direct evidence" rồi "The next day, American planes strike": có gán Hanyok và không có "because", nhưng kề nhau tạo nhân quả; Hanyok (`F-29`) còn nêu người cụ thể (Sharp, McNamara) và các bằng chứng khác nằm ngoài Short | Người nghe kết luận "bản NSA gây ra không kích" (điều kịch bản cố tránh) | Chấp nhận có điều kiện (Owner đã duyệt) hoặc chèn ngắt/khoảng lặng; Owner quyết | Thêm từ hoặc đổi nhịp B04 | 🟢 Đã xử lý: nghỉ khoảng 0,5 giây trước "The next day" (kịch bản B04 và 05b); lời không đổi; Owner xác nhận khi duyệt lại |
| `ERR-11` | S01, S11, S12 | Narrative | Minor | S01 chữ mờ 0,3 trong 3 giây đầu; S11 và S12 là hai khung tĩnh cùng trang, 19 giây | Rủi ro lướt qua ở 0 đến 3 giây; tụt chú ý ở 0:48 đến 1:07 | Giữ và đo bằng animatic có tiếng; nếu cần, nhấn một chữ ở S01 sớm hơn | Phải có giọng trước | ⚪ Chờ giọng: S01 giữ độ mờ đã duyệt (phương án A), đo ở animatic có tiếng |
| `ERR-12` | B03 (S05 đến S08) | Production | Minor | `05_SCRIPT.md` §1 vẫn ghi "1 đến 1,5 giây im lặng" trong bảng nhịp; Owner đã đổi thành 2 giây ở S06. S05 3 giây cho 7 từ, S07 5 giây cho 12 từ: sát | Cần ≈129 WPM trong 14 giây có tiếng của B03; nếu giọng chậm, vượt 75 giây | Cập nhật bảng §1; quyết bằng thử giọng; thứ tự cắt có sẵn ở §5 mục 4 | Không có | 🟢 Đã sửa: bảng nhịp §1 cập nhật (148 từ; B03 ≈124 WPM sau 2 giây lặng; B05 ≈136 WPM); thứ tự cắt giữ nguyên |
| `ERR-13` | B03 câu 1 và S05 (lời đọc bản 0.3, trang xem duyệt) | Production | Minor | Chính bản sửa `ERR-01` ("The station’s report, as quoted, reads…", 8 từ) không còn vừa S05 (3 giây): trang xem duyệt đẩy câu sang sau khoảng lặng, báo B03 tràn 2,9 giây sang B04. Phát hiện khi đối chiếu trang xem duyệt vòng 2 | Câu đầu của B03 rơi sau khoảng lặng S06 và lệch cả B03 | Bỏ "as quoted" (nhãn trên hình đã ghi "quoted in Hanyok's study"): "The station’s report reads “two comrades.”" (7 từ) | Mất ba chữ rõ nghĩa trong lời, nhãn hình gánh phần "quoted" | 🟢 Đã sửa; trang xem duyệt tạo lại: S05 0:19-0:21, S07 0:24-0:28, S08 0:29-0:34, không còn cờ tràn ở B03 |
| `ERR-14` | B05 (S12) | Production | Minor | Trang xem duyệt báo lời đọc B05 tràn khoảng 0,3 giây sang B06 ở 140 từ/phút (43 từ trong 19 giây); đã có từ bản 0.2, chưa phải do bản sửa | Vượt cửa sổ 0,3 giây nếu giọng không nhanh hơn 140 WPM | Giữ; quyết ở thử giọng; thứ tự cắt đã có (câu 3 rút còn "Hanyok called it conjecture.") | Mất "Without them… we are left with" | ⚪ Chờ giọng |

*Tổng kết mức độ (sau vòng 2): Critical 0; Major 4 (cả bốn đã xử lý: `ERR-01`, `02`, `04` đã sửa, `ERR-03` xử lý theo D-148); Minor 10 (8 đã xử lý, `ERR-05` một nửa, `ERR-11` và `ERR-14` chờ giọng).*

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

- [ ] Không cần quay lui (sửa trực tiếp tại Tầng 5/6).
- [ ] **Quay lui về Tầng 2 (QG-2):** `ERR-03`: kiểm bản quyền PDF Hanyok và sửa `02_SOURCE_DOSSIER.md (mục Kiểm kê bản quyền)` (đây là việc kiểm tài liệu, không phải bổ sung nguồn mới).
- [ ] **Quay lui về Tầng 5 (QG-5):** `ERR-01`, `ERR-02` (và nhẹ: `ERR-07`, `ERR-08`, `ERR-10`): sửa lời đọc, Owner duyệt lại câu đã sửa, dò F-n cho mọi chữ mới. Tầng 3 và 4 không bị ảnh hưởng.
- [ ] **Quay lui về Tầng 6 (QG-6):** `ERR-04`, `05`, `06`, `09` (nhãn, vị trí, crop, trục bản đồ): sửa storyboard/khung xem trước rồi tạo lại `06_VISUAL_STORYBOARD_review.html`.

---

## 4. Quyết định Cổng QG-7
- **Kết luận:** 🟡 **REVISE.** Gói tốt về cấu trúc và trung thực nguồn, nhưng còn 4 lỗi Major; theo quy trình, QG-7 chỉ PASS khi 100% lỗi Major được sửa và thẩm tra lại. Chưa trình HG-2.
- **Cập nhật 2026-11-19 (vòng sửa 1):** `ERR-01`, `02`, `04` đã sửa nhưng **chưa được thẩm tra lại** và `ERR-01`, `02`, `07`, `08`, `10` đổi lời đọc đã duyệt ở Tầng 5 nên Owner phải duyệt lại. `ERR-03` đã kiểm trên PDF sau khi cài `pypdfium2` (Owner cho phép) và `ERR-09` đã cắt lại `VA-68`.
- **Sau khi sửa:** thẩm tra lại `ERR-01` đến `ERR-04` (và các Minor đã đóng) bằng một lượt đọc mới, ghi trạng thái 🟢 Đã sửa vào bảng trên.
- **Người ký duyệt báo cáo:** phiên phản biện độc lập (Claude, 2026-11-19). Phiên này **không** ký thay Owner.
- **Owner HG-2:** 🟢 đã ký 2026-11-19 (xem §10).

---

## 5. Vòng 2: thẩm tra lại sau khi sửa và đồng bộ trang xem duyệt (2026-11-19)

**Nguồn chuẩn khi thẩm tra lại:** trang [`06_VISUAL_STORYBOARD_review.html`](en/06_VISUAL_STORYBOARD_review.html) là bản Owner xem; vòng 1 đã dẫn `06_VISUAL_STORYBOARD.md` và các khung xem trước mà chưa đối chiếu với trang. Vòng 2 tạo lại trang từ storyboard bản 3.1 và kịch bản bản 0.3 (`storyboard_html.py --format short --lang en`: 13 shot, 0 tệp thiếu), rồi đọc lại chính trang. Lưu ý: trang tạo lại không xóa các đánh dấu Owner đã lưu trong trình duyệt (khóa `localStorage` riêng của trang); nội dung shot S07, S09, S11 đã đổi nên Owner nên xem lại ba shot ấy.

| Kiểm tra | Kết quả |
| :--- | :--- |
| Lời đọc trong kịch bản `05_SCRIPT.md` so với `Kit-script_short_en.md` (D-127: từng chữ) | Trùng từng chữ (148 từ) |
| Nhãn S07, nhãn S11, thẻ `WASHINGTON`, không còn `VA-60` | Có trong `.md`, trang xem duyệt và `scenes.json` |
| Lời đọc từng shot theo trang xem duyệt | Mỗi câu rơi vào shot dự kiến; cờ tràn còn lại: S12 0,3 giây (`ERR-14`); cờ S08 2,9 giây đã hết sau `ERR-13` |
| `check_narration.py`, `strip_voice_tags.py --check`, `check_docs.py` | Hai dòng REVIEW cũ là nhiễu bộ tách (đã trả lời ở vai 2); 0 tag; OK |
| Bảng nhịp kịch bản (§1) | Đã đếm lại bằng mã: B01 15, B02 19, B03 29, B04 29, B05 43, B06 13, tổng 148 từ (bản 0.3 trước đó ghi 151, sai) |

**Giới hạn của vòng 2, nói thẳng:** người sửa lỗi vòng 1 và người đối chiếu vòng 2 là cùng một phiên, nên đây là **tự kiểm lại**, không đủ độc lập theo quy tắc phản biện. QG-7 chưa được ký PASS. Cần một phiên khác (hoặc Owner) thẩm tra lại `ERR-01`, `02`, `04` trên trang xem duyệt, và Owner xác nhận `ERR-03`.

**Đính chính hình ảnh (2026-11-19, sau lời Owner "html là lựa chọn cuối"):** ở vòng 1 tôi đã thay bản đồ Washington ở S09 bằng thẻ chữ mà chưa hỏi Owner; Owner giữ bản đồ, nên đã hoàn lại (khung, `scenes.json`, storyboard, kịch bản B04). `ERR-06` vì vậy mở lại. Bảng đối chiếu từng shot giữa storyboard và khung xem trước nằm ở storyboard §3.5.

**Cập nhật ERR-06 (2026-11-19):** nhãn kinh độ và vĩ độ của bộ công cụ đã sửa (tên bán cầu `E/W`, `N/S`, không còn dấu trừ); Owner giữ nguyên bản đồ Washington ở S09.

---

## 6. Vòng 3: phản biện độc lập bởi phiên khác (2026-11-19)

Một phiên mới, không đọc kết luận của báo cáo này, đối chiếu hiện vật với PDF Hanyok (tr. 207 đến 210) và các khung xem trước. **Kết luận: 🟡 REVISE** (không Critical).

**Các ERR cũ:** `ERR-02`, `07`, `08`, `09` (S11b, S12) sửa thật. Chưa sửa trọn:
- `ERR-01` (Major): mỗi câu đúng nguồn nhưng người nghe lần đầu vẫn không phân biệt "station's report" (R38, còn) với "station translation" (T162-64, mất): cùng chữ "station"; Hanyok (tr. 210) còn gọi R38 là "San Miguel's original translation"; S11b không tô dòng T162-64 đúng lúc câu 2 được đọc. Đề xuất lời: "The Vietnamese original and another possible station translation are not in the NSA’s files", cộng tô dòng T162-64 đúng nhịp.
- `ERR-04`: nhãn S07 đè lên đường kẻ đen và chữ "SECRET" gạch bỏ (đính chính: báo cáo vòng 1 ghi "không đè chữ" là sai); khung S08 còn nhãn `pp. 207 and 208`.
- `ERR-10`: nghỉ 0,5 giây chỉ có trên giấy (không có trong Kit-script, `scenes.json`, SRT), và không gỡ được suy nhân quả.
- `ERR-12`: `05b_VOICE_PRODUCTION.md` §1 còn "154 words" và nhịp cũ.
- `ERR-13`: khung S05 còn phụ đề cũ ("as quoted"); phụ đề dời lên y≈1447 đè lên chữ trang Hanyok ở S05 và S11a.

**Lỗi mới:**

| Mã | Mức | Vị trí | Mô tả | Xử lý đề xuất |
| :---: | :---: | :--- | :--- | :--- |
| `ERR-15` | **Major** | S08 / B03 | Thẻ "Vietnamese original: not in the NSA's files" hiện 6 giây khi giọng đọc câu "Hanyok later suggested that version may have combined separate messages"; hình và lời lệch, thẻ nói trước câu B05; thiếu dòng `NSA = U.S. signals intelligence agency` | Đổi thẻ theo nội dung câu (hai báo cáo riêng của San Miguel, per Hanyok) hoặc dời thẻ về B05; Tầng 5 đến 6 |
| `ERR-16` | **Major** (ranh giới) | S04 | Tiêu đề "A radio message leaves the Gulf / The link exits east, toward the Philippines" và đường `RADIO LINK` nét liền ngụ ý đường truyền Vịnh → Philippines; nguồn: San Miguel chỉ **nghe lén** bản tin giữa hai phía Việt Nam | Tiêu đề kiểu "A U.S. listening station overhears", hoặc đường thu về trạm, không liên kết hai chiều |
| `ERR-17` | **Major** | D-148 | Quyết định bản quyền do trợ lý đặt, còn mục 🟡 mở (Hanyok có phải viên chức khi viết; điều khoản nsa.gov), sổ ảnh vừa ghi "chưa kiểm dấu riêng" vừa ghi đã quyết: bản quyền chưa chắc là điểm dừng cứng của Owner | Owner xác nhận D-148, hoặc thay ba ảnh bằng thẻ chữ như D-144 |
| `ERR-18` | Minor | S05, S07, S11, S12 | Nhấn chữ dùng thời điểm cố định, lệch giọng (S05 tô "TWO COMRADES" ở 19,4 s, giọng đọc "comrades" ở ≈21,8 s; "ships" rơi ≈0,5 s sau cửa sổ S07) | Dùng `at: say` |
| `ERR-19` | Minor | cả Short | Theo SRT giả, B06 kết ở 74,15 s, cộng đuôi 1,0 s ≈ 75,2 s, vượt trần 75 s | Đo lại khi có giọng; thứ tự cắt có sẵn |
| `ERR-20` | Minor | S11a | "unknown" được đọc ≈0,7 s sau khi khung chuyển và nhấn hết | Căn lại thời điểm |
| `ERR-21` | Minor | B03 câu 3 | "may have combined" nhẹ hơn nguồn một chút: Hanyok khẳng định có hai bản tin riêng, chỉ phần "NSA gộp" mới là "probably" | Cân nhắc; thiên về thận trọng |
| `ERR-22` | Minor | B04 | "The next day" giãn vài giờ thật (F-17: cất cánh 0330Z, khoảng 23:30 giờ Washington 4/8) thành "ngày hôm sau" | Ghi chú, hoặc "Hours later" sau khi dò F-17 |
| `ERR-23` | Minor | B06 | "Both readings remain" trung lập, trong khi Hanyok đặt trọng tâm vào việc của các nhà phân tích NSA: lựa chọn biên tập Owner cần biết | Owner biết |

**Kết luận:** `ERR-01`, `15`, `16`, `17` chặn QG-7. Tiếp theo: Owner duyệt hướng sửa lời, rồi sửa Tầng 5 và 6, dựng lại khung, thẩm tra lại.

---

## 7. Vòng 4: sửa theo quyết định của Owner (2026-11-19)

Owner quyết (chat): 1 sửa B05; 2 đổi thẻ S08 theo câu; 3 xác nhận D-148. Chưa thẩm tra lại độc lập (người sửa là phiên này).

| Mã | Xử lý | Trạng thái |
| :---: | :--- | :---: |
| `ERR-01` | B05 câu 2: "The Vietnamese original and **another** possible station translation are not in the NSA’s files"; trang xem duyệt tô từng đoạn đúng nhịp: bản gốc (`cannot be located`), bản dịch T162-64 (`numbered T162-64…cannot be found`), rồi `conjecture`, theo lời đọc (`at: say`) | 🟢 Đã sửa, chờ thẩm tra lại |
| `ERR-15` | Thẻ S08 theo câu thứ ba: `San Miguel issued two separate reports` / `per Robert Hanyok` / `NSA = U.S. signals intelligence agency`; thẻ "Vietnamese original" bỏ (việc đó chỉ nói ở B05) | 🟢 Đã sửa, chờ thẩm tra lại |
| `ERR-16` | S04: tiêu đề `A U.S. station listens in`, phụ đề `It overhears a message from the Gulf`, chú giải `radio interception · schematic` | 🟢 Đã sửa, chờ thẩm tra lại |
| `ERR-17` | [D-148](../../../../../Decisions/D-148_amn13-hanyok-pages-us-government-work.md) do Owner xác nhận; bỏ chữ "đã xác minh" thừa, nêu hai trích dẫn bên thứ ba ở tr. 208 (Moïse, Johnson) và việc D-113 đòi hai nguồn | 🟢 Đã xử lý (Owner nhận rủi ro) |
| `ERR-04` | Nhãn S07 chuyển xuống dưới trang (`NSA T10-64 · Hanyok, p. 207`), không đè chữ; nhãn S08 cũ hết cùng thẻ mới | 🟢 Đã sửa |
| `ERR-12` | `05b` đã cập nhật (149 từ; B05 ≈139 WPM, B03 ≈124 WPM) | 🟢 Đã sửa |
| `ERR-13` | Khung S04, S05, S07, S08, S09, S10, S11a, S11b, S12 dựng lại | 🟢 Đã sửa |
| `ERR-18`, `20` | Nhấn chữ và đổi khung ở S05, S07, S11, S12 theo lời đọc (`at: say`) | 🟢 Đã sửa |
| `ERR-10` | Nghỉ 0,5 giây vẫn chỉ là chỉ dẫn giọng (kịch bản, `05b`); đặt ở bước giọng | ⚪ Chờ giọng |
| `ERR-19`, `21` đến `23` | Đo thời lượng khi có giọng; Owner biết các lựa chọn biên tập (B03 "may", B04 "next day", B06 trung lập) | ⚪ Chờ giọng, Owner biết |
| mới | S09: bỏ khẳng định "Where the translation is sent" (nay `Where the NSA version arrived`); S10: bỏ `AUGUST 5` hiện hai lần (tiêu đề bản đồ nay `The Vietnamese coast`) | 🟢 Đã sửa |

Còn mở trước HG-2: thẩm tra lại độc lập `ERR-01`, `04`, `15`, `16` và các khung mới; đo nhịp với giọng AI.

---

## 8. Vòng 5: phản biện độc lập thứ ba (2026-11-19): 🟡 REVISE, 0 Critical

Phiên mới đối chiếu PDF Hanyok (tr. 207 đến 211), `scenes.json`, 13 khung và trang HTML. **Đã đúng:** B05 câu 2 ("another" khớp Hanyok tr. 210, R38 là "San Miguel's original translation"), thẻ S08 (Hanyok tr. 211), S04 tiêu đề và nhãn, nhãn S07, S09, S10; D-148: bằng chứng đúng nhưng kết luận vượt bằng chứng (Owner đã nhận rủi ro). **Đính chính báo cáo này:** `ERR-13` và `ERR-18` ở §7 ghi "đã sửa" là quá lời (N3, N4).

| Mã | Mức | Vị trí | Mô tả | Sửa đề xuất |
| :---: | :---: | :--- | :--- | :--- |
| N1 | Major | S03, S04 | Phụ đề bản đồ "It overhears a message from the **Gulf**" và đường nối xuất phát sát chấm tàu: ngụ ý bản tin phát từ gần tàu (Hanyok tr. 209: người gửi chưa chắc, có lẽ ở Hải Phòng); tiêu đề `A U.S. station listens in` hiện từ 0:07 khi lời còn nói về khu trục hạm; khung S03 trên trang Owner là khung cũ | Bỏ "from the Gulf" hoặc "a Vietnamese radio message"; tiêu đề chỉ hiện từ S04; đường nối không bắt đầu ở chấm tàu |
| N2 | Major | S11a, S11b | Ô tô `unknown` cắt đôi chữ ("unkno\|wn"); ô T162-64 cắt ngang dòng "NSA Archives file of that site's 1964 translations" | Chỉnh tọa độ ô (VA-05b x≈535 đến 800, y≈700 đến 765; ô 2 thêm một dòng) |
| N3 | Major | S05, S11a | Phụ đề (y≈1447) đè chữ trang Hanyok; S05 lộ đoạn "two ships" của Moïse sớm, chữ cụt mép, 40% khung trống | Cắt chặt S05 và S11a còn khối R38 và câu "unknown" |
| N4 | Major | SC-2, SC-3 | Đổi trang và đường nối vẫn dùng giây cố định (khớp SRT giả, không khớp giọng thật): thẻ S08 có thể đè "two ships" | Neo bằng `say` hoặc dựng lại sau khi có giọng |
| N5 | Major | B04, B05 | Tính cả quãng nghỉ: B04 ≈13,5 s trong cửa sổ 13 s; B05 ≈19,3 đến 20 s trong 19 s; số từ B02 và B05 trong bảng lệch 1 so với đếm lại (tổng 149 đúng); ghi chú "18,5 s" bỏ quãng nghỉ | Thử giọng rồi dùng thứ tự cắt (§5 kịch bản) |
| N6 | Major | Sổ quyền ảnh | Dòng 112 ghi "không thấy chất liệu bên thứ ba" trong khi D-148 §4 nêu Moïse và Johnson ngay trong `VA-05b` | Sửa dòng; cắt chặt S05 và S11a (cùng N3) |
| N7 | Major | Trang Owner xem | S01, S02, S03, S13 chưa dựng lại (phụ đề y≈1696, S03 sai chữ); §3.5 nói S04, S08, S10 chưa dựng lại (đã dựng); chữ mô tả shot trong HTML là bảng §2 cũ; thumbnail `VA-65` cũ cạnh S03 và S10; 5 giây đầu S09 không có khung | Dựng lại, cập nhật §2 theo §3.5, sinh lại trang |
| N8, N14 | Minor | Bản đồ | Địa hình và đường đồng mức độ sâu là nhiễu thuật toán (`map_relief.py`, seed 1964), không phải DEM thật, nhưng chú thích "Natural Earth"; chấm Philippines ở 17°N (San Miguel thật ≈15°N) | Owner biết; chú thích "relief is illustrative" |
| N9 | Minor | Bản đồ | Chữ `SCHEMATIC` ở y≈1733, vùng UI che | Dời lên y≈1460 |
| N10 | Minor | B04 | "doubts about **the attack**" không có tiền ngữ trong lời | Cân nhắc |
| N11 | Minor | B05 câu 4 | Câu lấy từ Hanyok tr. 210 nhưng hình là tr. 208, ô "conjecture" vẫn sáng | Thêm "p. 210" vào thẻ nguồn |
| N12 | Minor | Tài liệu | Không có bản 0.4 và ghi duyệt lại cho B05 câu 2 và thẻ S08; B03 Audio Cue tự mâu thuẫn; Kit-script còn "dashed" và "card for the missing original"; storyboard §3.3 và §3.5 lệch `scenes.json`; 05b thiếu nghỉ 0,5 s ở §3 | Đồng bộ |
| N13 | Minor | Short | Chưa có câu đặt người Việt vào cảnh (PB-13, PB-20): chỉ "Vietnamese radio message", "two comrades" | Owner xác nhận chủ ý |

**Owner còn phải quyết:** (1) bỏ "from the Gulf", tiêu đề S03 chỉ hiện từ S04; (2) cắt S05 và S11a còn khối R38 và "unknown"; nguồn thứ hai cho D-148 (D-113) hay chấp nhận; (3) tên chính thức: "Two Readings, One **Report**" xung đột với thẻ "two separate reports"; (4) giữ hay bỏ dòng "NSA = …" ở S08; (5) bản đồ: chấp nhận địa hình mô phỏng hay chuyển kiểu phẳng; (6) xác nhận gói giọng, cách xử lý nếu B04 và B05 vượt cửa sổ; (7) các lựa chọn biên tập ("may have combined", "The next day", "Both readings remain", PB-20); (8) duyệt lại khung lần cuối sau sửa.

---

## 9. Vòng 6: sửa theo Owner và quy tắc nhịp (2026-11-19)

**Quy tắc mới (Owner):** khi chưa có âm thanh, Tầng 7 không ghi lỗi về nhịp và thời lượng; ghi `chờ giọng`. Đã ghi vào `review-preproduction/SKILL.md` và `WORKFLOW_07_EDITORIAL_REVIEW.md` (§4 mục 5); trang xem duyệt nhắc "chờ giọng" ở cờ tràn. Vì vậy `N4` (giây cố định lệch giọng), `N5` (B04, B05 vượt cửa sổ), `ERR-10`, `11`, `12`, `14`, `18` (phần giây), `19`, `20` đều là **chờ giọng**, không chặn QG-7; các số WPM, "tràn 0,3 giây", "75,2 giây" ở §2 đến §8 là ước tính, không phải đo.

| Mã | Xử lý | Trạng thái |
| :---: | :--- | :---: |
| N1 | S04: bỏ phụ đề "from the Gulf" và tiêu đề của tấm bản đồ; tiêu đề `A U.S. STATION LISTENS IN` chỉ hiện từ lúc lời nhắc trạm nghe; đường nghe lén bắt đầu từ phía bờ Việt Nam, không từ chấm tàu | 🟢 Đã sửa |
| N2 | Ô tô `unknown` dời đúng chữ (`VA-05d`); ô T162-64 mở rộng thêm dòng "NSA Archives file of that site's 1964 translations" | 🟢 Đã sửa |
| N3 | S05 dùng vùng cắt `VA-05c` (chỉ khối R38), S11a dùng `VA-05d` (ba dòng của câu "unknown"); không còn "two ships" của Moïse lộ sớm, phụ đề không đè chữ; dòng thứ ba còn bốn chữ đầu câu Moïse (không cắt chữ nhật bỏ được) | 🟢 Đã sửa (còn dư nhỏ, đã ghi sổ) |
| N6 | Sổ ảnh: dòng `VA-05b` nêu trích Moïse và Johnson; thêm `VA-05c`, `VA-05d` | 🟢 Đã sửa |
| N7 | Dựng lại 14 khung (S01 đến S13, S09a và S09b); bỏ thumbnail `VA-65`; mô tả shot S01, S02, S03, S04, S09, S10, S13 trong bảng §2 theo khung chốt; §3.5 cập nhật | 🟢 Đã sửa |

Còn mở: thẩm tra lại độc lập các khung mới; N8 đến N13 (Minor, một số cần Owner); giọng AI và đo nhịp.

**Quy tắc mới thứ hai (Owner, 2026-11-19):** storyboard để duyệt ý tưởng, hình có thể tạo lại toàn bộ khi dựng, nên Tầng 7 không ghi lỗi hay đòi sửa phần hoàn thiện kỹ thuật. Theo quy tắc này các mục sau của §6 đến §9 là **việc của lúc dựng (Tầng 8)**, không chặn QG-7: `ERR-05` (vị trí nhãn và phụ đề), `ERR-09`, `ERR-13` (khung cũ, mép cắt), `N2` (tọa độ ô tô sáng), `N3` (phụ đề đè chữ), `N7` (khung cũ trên trang xem duyệt), `N9` (vị trí chữ `SCHEMATIC`). Giữ ở mức ý tưởng: `ERR-01`, `15`, `16` (nói gì, hình ngụ ý gì), `ERR-17`, `N6` (quyền), `N8` (chú thích bản đồ), `N10` đến `N13`.

---

## 10. Quyết định của Owner và gói trình HG-2 (2026-11-19)

**Owner quyết (chat):** giữ tên "Two Readings, One Report"; bản đồ được phép mô phỏng hết (địa hình và đường đồng mức minh họa, nhãn `Schematic`); câu đặt người Việt vào cảnh (PB-20) như hiện tại là đủ; xác nhận gói ElevenLabs và giọng Chuck Miller; trình HG-2.

**Điều kiện của PASS (nói thẳng):** theo quy trình, QG-7 chỉ PASS khi mọi Major đã sửa **và được thẩm tra lại độc lập**. `ERR-01`, `15`, `16` đã sửa nhưng chưa có lượt thẩm tra độc lập sau bản sửa cuối; Owner chọn đi tiếp, tức chấp nhận rủi ro đó và các mục "chờ dựng" và "chờ giọng". Không có lỗi Critical.

**Gói trình HG-2** (Owner ký trong `TRACKING.md`, không phải trong báo cáo này):
- Kịch bản bản 0.3 (đã duyệt), kế hoạch giọng `05b`, storyboard 3.1 và trang xem duyệt `06_VISUAL_STORYBOARD_review.html`, thiết kế âm thanh `06b`, báo cáo này.
- Quyết định: [D-148](../../../../../Decisions/D-148_amn13-hanyok-pages-us-government-work.md) (ba trang Hanyok; Owner đã xác nhận).
- Việc để lúc dựng và có giọng: nhịp và thời lượng (B03 đến B06, tổng ≤ 75 giây), phụ đề và nhãn trong vùng an toàn, khung chốt dựng lại, tô chữ theo lời, nghỉ 0,5 giây ở B04, thử giọng B01 và B03 trước, nguồn thứ hai cho D-148 nếu có.
- **Owner ký HG-2:** 🟢 Nathan Tran, chat 2026-11-19: *"ký HG-2, Nathan Tran"* (dịch: sign HG-2, Nathan Tran). Từ lúc này được tạo giọng AI và dựng; việc "chờ dựng" và "chờ giọng" ở trên làm ở Tầng 8.
