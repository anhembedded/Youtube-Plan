# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Tập 2 · *The Fence Around the Village* (`the-fence-around-the-village`)
- **Định dạng:** Bản dài 16:9 (`long/en`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngách:** `AMN-13` · *Where They Stood: Vietnam War*
- **Ngày lập:** 2026-11-23 (Tái thẩm tra & xác minh hoàn tất lần 2 cùng ngày) <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (Hội đồng phản biện độc lập thẩm tra gói tiền kỳ trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->
- **Tính độc lập & Giai đoạn thẩm định (`review-preproduction` §1, §3):**
  - **Độc lập về ngữ cảnh, không độc lập về mô hình:** Báo cáo này được thực hiện trong một phiên làm việc tách biệt hoàn toàn với tác giả của các tầng `01`–`06b`, nhưng vẫn trên cùng nền tảng mô hình AI; toàn bộ 14 khuyết tật (`ERR-01`..`ERR-14`) đã được tái thẩm tra độc lập sau khi nhóm tác giả chỉnh sửa.
  - **Giai đoạn Ý tưởng (Idea stage — trước khi thu giọng và dựng phim):** Hiện chưa có tệp thu âm giọng đọc (`.wav`/`.mp3`) và chưa dựng bản phim `.mp4` trong `produce/`. Do đó, các chi tiết phụ thuộc vào bản thu thật hoặc khâu dựng kỹ thuật (tốc độ đọc WPM thực tế, khớp mốc waveform từng giây, tọa độ hộp/mép crop vi chỉnh, hiệu ứng chuyển động bản đồ và âm lượng hòa trộn) được ghi nhận là **`chờ giọng`** hoặc **`chờ dựng`**, thuộc phạm vi Tầng 8 (`validate-production` / `review-video`).
  - **Tóm tắt Kết luận (Section A):** **🟢 PASS (`QG-7`) — Đủ điều kiện trình Owner xem xét phê duyệt 🔴 `HG-2`.** Sau vòng sửa đồng bộ, **13/14 khuyết tật (`ERR-01`..`ERR-13`, gồm 100% các lỗi Major `ERR-01`..`ERR-09`) đã được khắc phục hoàn toàn (`🟢 Đã sửa`)**, còn **`0` lỗi Critical**, **`0` lỗi Major**, và duy nhất **1 ghi chú `Minor` còn mở trong `ERR-14`** (sửa đường dẫn tương đối `../../../../Channel/Corrections-and-Updates.md` $\rightarrow$ `../../../../../Channel/Corrections-and-Updates.md` tại dòng 5 của `Episode-Research-Notes.md` để `check_docs.py` thoát mã 0 trước khi commit). Kịch bản `05_SCRIPT.md` (1.008 từ, 73 câu, `check_narration.py` 0 mục `REVIEW`) khớp 100% với 23 beat và 56 shot trong `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md` và `06_VISUAL_STORYBOARD_review.html` (56/56 shot có đủ thẻ phân loại `T1`–`T4` và 56/56 khung `long/preview/S01_preview.jpg`..`S56_preview.jpg` hợp lệ). `check_stock.py` thoát mã 0 (`19 codes, 0 missing`).

### Bảng Điểm Định tính (`L3` — Đánh giá biên tập sau tái thẩm tra, không phải dự đoán số liệu)

| # | Tiêu chí (`review-rubric-and-modes.md` §2) | Điểm định tính (`L3`) | Nhận xét sau tái thẩm tra |
| :---: | :--- | :---: | :--- |
| 1 | Phù hợp chiến lược & lời hứa kênh (`CH-6`) | **8.5 / 10** | Bám chặt trục `[AXIS-HUM]` gắn cơ chế `[AXIS-MIL]`, giữ giọng đĩnh đạc dựa trên hồ sơ. |
| 2 | Sức mạnh ý niệm trung tâm (`Insight`) | **8.5 / 10** | Vòng khép trang 13 (2/1963) $\leftrightarrow$ biên bản 16/11/1963 $\leftrightarrow$ hậu ký Bến Tượng 1964 sắc bén; `S48` đã dựng 2 cột đối chiếu sạch. |
| 3 | Cấu trúc truyện & tiến triển | **8.5 / 10** | 5 phân đoạn, 23 beat mạch lạc; hậu ký 1964 tách bạch sau mốc 16/11/1963; đã bỏ bảng hoàn thành `VA-25f/g` ở `B16`. |
| 4 | Thiết kế Hook & giữ chân (`AX-1`..`AX-3`) | **8.5 / 10** | `S03` và `S07` đã khóa đúng cảnh trẻ em sau kẽm gai (`VA-24j`), tạo sức nặng ngay 45 giây đầu. |
| 5 | Chính trực dữ kiện & ranh giới diễn giải | **8.5 / 10** | Đã sửa đơn vị `10 families` (`S08`), xóa gán nhầm `Lương Phú A` (`S02`), gắn đủ nhãn `ILLUSTRATIVE PHOTO` (`S14, S37, S44`), sửa kinh độ `°E`. |
| 6 | Ngôn ngữ nói & giọng đọc (`05` EN) | **8.5 / 10** | 73 câu gọn gàng, 0 dòng `REVIEW`, nhịp tự nhiên, vượt bài kiểm tra khán giả quốc tế `[ED-PRIN-06]`. |
| 7 | Kể chuyện bằng hình & âm thanh (`06`, `06b`) | **8.0 / 10** | 56 khung xem trước đồng bộ mô tả storyboard; các sơ đồ `S13, S30, S41, S43, S48` mạch lạc, sạch nền bảng chữ nhỏ. |
| 8 | Đóng gói & minh bạch nguồn (`CH-9`) | **8.0 / 10** | `Selected Sources`, `End Screen` và `Episode-Research-Notes.md` đã đủ credit `NARA 28773`, `SRC-471` (`CC`), `VA-25` và link sửa sai. |
| 9 | Khả thi dựng & đồng bộ hồ sơ | **8.5 / 10** | `1.008 từ · 73 câu` đồng bộ `05`–`06`–`06b`; `storyboard_html.py` khớp 23/23 beat và 56/56 thẻ `T1`–`T4`. |
| 10 | Sẵn sàng đo lường & kiểm soát biến | **Not assessable (❔)** | Thuộc giai đoạn sau thu âm/dựng (`chờ giọng` / `chờ dựng`). |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện & Sự thật (Fact & Evidence Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đánh giá tổng quan (Sau tái thẩm tra):**
  - **Kịch bản EN (`05_SCRIPT.md`):** Đối chiếu từng câu trong 73 câu thoại của `05_SCRIPT.md` với 31 mã `F/I/H/U` trong [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) xác nhận **100% tuyên bố bằng giọng đọc được gắn mã nguồn hợp lệ**, giữ nguyên nguyên văn lời đã duyệt `VD-06` (chỉ chuẩn hóa dấu `-` trong dòng tiêu đề beat để khớp công cụ). Quy gán rõ chủ thể cho mọi nguồn Việt–Mỹ, tách bạch mốc 1962–1963 trước `16/11/1963` với Hậu ký tháng 5–9/1964 (`I-25` ở `B19`), và đánh dấu `B20` là hồi tưởng 1962–1963.
  - **Chữ trên màn hình & Bản đồ (`06` & `long/preview/`):** Các lỗi dữ kiện/đơn vị ở vòng 1 đã được xử lý triệt để:
    - `S08_preview.jpg` (`ERR-02`): Đã sửa thành `Xóm Huế: 10 families (of 1,768 residents)`, khớp `I-01`, `B04` và `S09`.
    - `S02_preview.jpg` (`ERR-03`): Đã gỡ bỏ nhãn sai `Lương Phú A gate context` trên `VA-24b`, thay bằng `NARA 652988 · 1963 · location unverified`.
    - `S14_preview.jpg` (`ERR-04`): Đã sửa ngày trên thẻ thành `BẾN TƯỢNG · 22–26 MARCH 1962` khớp `I-19`.
    - `S19_preview.jpg` (`ERR-13`): Đã sửa câu phụ thành `Farmers turned over the bamboo they normally sold` bám sát `I-07`.
    - `S13_preview.jpg` (`ERR-07`): Đã nối 7 nhánh suối qua nút tụ điểm và phân bổ đều tới cả 5 trại `CAMP 1`..`CAMP 5`.
    - `S32`, `S39`, `S50` (`ERR-08`): Lưới kinh độ đã hiển thị chuẩn `104°E`, `106°E`, `108°E`.
- **Bảng Kiểm Chứng Cáo buộc Chính (Claim Ledger) & Công khai chứng cứ (`[QG7-CRIT-6]`):**
  - Toàn bộ `F-01..F-04` và `I-01..I-25` trong lời dẫn và thẻ hình đều truy nguyên được về nguồn sơ cấp/học thuật (`SRC-440`, `SRC-448`, `SRC-451`, `SRC-453`, `SRC-464`..`SRC-471`).
  - [`Episode-Research-Notes.md`](en/publish/Episode-Research-Notes.md) (`ERR-14`) đã bổ sung đầy đủ trích dẫn trang cho `VA-25b/c/d/e/k` (`SRC-464`), credit phim `NARA 28773` (`SRC-454`), ảnh `U.S. Army Signal Corps 111-CCV` (`SRC-471`: `CC22529, CC22534, CC22506, CC43419`), giới hạn `NARA 652988` (`SRC-470`), và đường dẫn tới [`Corrections-and-Updates.md`](../../../Channel/Corrections-and-Updates.md) *(lưu ý kỹ thuật nhỏ: liên kết trong `Episode-Research-Notes.md` dòng 5 hiện viết 4 cấp `../../../../Channel/...` thay vì 5 cấp `../../../../../Channel/...` nên `check_docs.py` còn báo 1 lỗi link hỏng cần sửa trước khi commit)*.
- **Kiểm tra ranh giới tâm lý `[RED-03]`:** **Đạt.** Không có suy diễn tâm lý nhân vật vượt ngoài lời chứng/tài liệu gốc.

### Vai 2: Nhà phê bình Tự sự & Cấu trúc (Narrative & Architecture Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Đánh giá tổng quan (Sau tái thẩm tra):**
  - Cấu trúc 5 phân đoạn (`SEQ-01`..`SEQ-05`) và 23 beat giữ trọn mạch kể từ cổng ấp Long An (`B01`), nghịch lý trang 13 (`B02`), Xóm Huế–Bến Tượng (`B04`–`B05`), sinh kế nhà–tre–thuốc lá (`B06`–`B08`), kiểm soát nội bộ đến giờ đóng cổng 18:00–06:00 (`B10`–`B13`), đồng bằng Vĩnh Long–Kiến Hòa (`B15`–`B16`), điểm lật 16/11/1963 (`B17`), hậu ký 1964 (`B19`) và câu hỏi dẫn Tập 3 (`B21`).
  - **Kiểm tra Khán giả Quốc tế (`[ED-PRIN-06]`):** Đạt cả 5 cầu nối (nhà vườn/mộ tổ tiên, quỹ tre 3 năm, giờ đóng cổng và đồng áng, 3 vùng bản đồ gom gọn địa danh kèm chức năng trước tên riêng, điểm tựa tập thể `201 families` và cầu nối độc lập 1962 / đảo chính 11/1963).
  - **Ba lớp người nghe (`D-055`) & `check_narration.py`:** `check_narration.py` xác nhận `73 sentences`, `0` dòng `REVIEW` (`NR-1`..`NR-9` PASS).
  - **Đồng bộ Tầng 5–6 (`ERR-05`, `ERR-12`):** `05_SCRIPT.md`, `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md` đã đồng bộ chính xác `1.008 từ · 73 câu`; `06_VISUAL_STORYBOARD_review.html` đã hiển thị đủ câu thoại cho cả 23/23 beat; `S30` đã bỏ trang văn bản Bình Thuận/Long An để giữ duy nhất địa bàn **An Giang** (`EP02-GFX-12`).
- **Điểm lưu ý tiếp theo:** Không còn lỗi ý tưởng hay đứt gãy mạch truyện; việc cân chỉnh độ ngân từng câu đọc ở `B05, B12, B19` thuộc `chờ giọng`.

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn (Director Vision Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Đánh giá tổng quan (Sau tái thẩm tra):**
  - Toàn bộ 4 điểm trượt khỏi Thiết kế đạo diễn (`03`) đã được khôi phục đúng tinh thần `HG-1`:
    1. `S42` và `S43` (`ERR-06`) đã loại bỏ hoàn toàn bảng thống kê `VA-25g/f`, đưa phần `B16` về đúng thước phim kênh rạch `VA-24c` (`00:13–00:20`, thư Heavner) và bảng 2 cột `split-compare` nền `#0F1216` (`EP02-GFX-13`).
    2. `S48` (`ERR-09`) đã dựng đúng bố cục 2 cột đối xứng giữa đoạn chữ trang 13 (`VA-25c` bên trái với vệt đồng `document-highlight`) và 2 kết luận ngày 16/11/1963 (`TTLTQG II` bên phải), không còn mất ký tự nối.
    3. `S45` (`ERR-11`) đã thống nhất giữa mô tả, cột Tài sản và khung xem trước nền lưới than `#0F1216` (`EP02-GFX-08`).
    4. `S02` (`ERR-03`) giữ đúng quy định chỉ định danh Lương Phú A cho `VA-24c`.

- **Đánh giá Tín hiệu Tay nghề Điện ảnh (`craft_signals.py` — `cinematic-craft-lens.md`):**
  *Sau khi sửa tiêu đề beat của `05_SCRIPT.md`, `craft_signals.py` đã đọc đủ 73 câu thoại và kiểm tra cả 12 tín hiệu `CR-01`..`CR-12`: 11/12 tín hiệu trả về `none` (kể cả `CR-06` và `CR-11`), chỉ còn `CR-08` được đánh dấu `TO ANSWER`.*

| ID | Shots | PROBLEM hay JUSTIFIED | Lý do (trích `02`, `03` hoặc `04`) | Hướng sửa |
| :--- | :--- | :--- | :--- | :--- |
| `CR-08` | `VA-25c`: `S06`, `S48`, `S49` | `JUSTIFIED` | Cố ý quay lại trang 13 ấn phẩm Sài Gòn 2/1963 (`F-04`) để khép vòng cảnh báo đầu phim (`B02`, `S06`) với kết luận 16/11/1963 (`B17`, `S48`) và giữ qua Khoảng lặng 4 (`B18`, `S49`), đúng Mô-đun 3 & §3.4 của `03_DIRECTOR_BLUEPRINT.md` và `B17–B18` của `04`. `S48` đã dựng thành bố cục 2 cột `split-compare` sạch sẽ. | Không đổi (mô-típ vòng khép có chủ đích). |

- **Kiểm tra thủ công `M-1` đến `M-6` (`cinematic-craft-lens.md`):**
  - `M-1` *(Mô-típ lặp ≥ 2 lần & trả nghĩa ở cao trào)*: Đạt (`VA-25c` ở `S06 -> S48 -> S49`; cổng ấp `S01/S02 -> S33/S38/S40`; tre `S19/S20`; nhà vườn `S15 -> S53`).
  - `M-2` *(Tốc độ cắt khớp chức năng nhịp)*: Đạt (nhịp 5–14s cho tư liệu/sơ đồ, 4 khoảng lặng `1.5–2.0s` ở `S07, S25, S38, S49`).
  - `M-3` *(Cắt cuối câu / đầu khoảng lặng)*: Đạt trên bảng kế hoạch `06b` (`chờ giọng` khóa theo WAV).
  - `M-4` *(Tương phản cỡ/sáng ở mở & cao trào)*: Đạt (`S06` macro sáng $\rightarrow$ `S07` cận tối; `S46–S47` thẻ than $\rightarrow$ `S48` đối chiếu 2 cột $\rightarrow$ `S49` cận trang 13 $\rightarrow$ `S50` bản đồ 1964).
  - `M-5` *(Shot đầu tự hiểu khi tắt tiếng)*: Đạt (`S01` phụ nữ đội nón lá dừng trước lính gác kiểm giấy tại hàng rào cổng ấp).
  - `M-6` *(Bảng màu theo cung cảm xúc)*: Đạt theo `06` §1 và hệ màu *Battlefield Bronze*.

- **Kiểm tra Khung hình Xem trước (`F-1`..`F-4` trên 56 khung `long/preview/S01_preview.jpg`..`S56_preview.jpg`, `EP02_selected-sources.png`, `EP02_end-screen.png`):**
  *Đã kiểm tra toàn bộ 20 khung hình được tái tạo (`S02, S03, S07, S08, S12, S13, S14, S19, S25, S30, S32, S37, S39, S40, S41, S42, S43, S44, S45, S48, S50`) bằng công cụ đọc ảnh bên cạnh 36 khung giữ nguyên đã duyệt từ lượt 1:*
  - **`S02_preview.jpg`:** Tựa `editorial-title` `THE FENCE AROUND THE VILLAGE` nổi bật giữa dải letterbox; nhãn `source-tag` trên cùng ghi đúng `NARA 652988 · 1963 · location unverified`. (`F-1..F-4`: Đạt).
  - **`S03_preview.jpg`:** Hiển thị rõ nhóm trẻ em đứng sát cột và hàng rào kẽm gai (`VA-24j` `00:25–00:31.5`), thẻ `question-card` `"What happened to daily life when a village had a gate?"` rõ nét bên trên-giữa không che mặt trẻ hàng dưới. (`F-1..F-4`: Đạt).
  - **`S07_preview.jpg`:** Cận cảnh hai em nhỏ nhìn thẳng xuyên qua mắt lưới kẽm gai (`VA-24j` `00:01.5–00:03.5`), không đặt chữ đè hình ngoài nhãn nguồn góc trên trái. (`F-1..F-4`: Đạt).
  - **`S08_preview.jpg`:** Bản đồ Vùng 1 đọc rõ `106°E`, `108°E`, thẻ `info-card` ghi chuẩn `Xóm Huế: 10 families (of 1,768 residents)`. (Vi chỉnh vị trí hộp `MARCH 1962 SHIFT` và nhãn `CỦ CHI`: `chờ dựng`).
  - **`S12_preview.jpg`:** Cảnh nông dân ngồi trên nóc lợp mái nhà lá (`VA-24e` `00:22–00:33`), sạch hoàn toàn mảng tối cửa sổ cũ. (`F-1..F-4`: Đạt).
  - **`S13_preview.jpg`:** 7 đường từ `7 STREAMS · LAI UYÊN` tụ về một nút giữa rồi tỏa ra đủ 5 ô `CAMP 1`–`CAMP 5` cạnh hộp `201 FAMILIES / 968 PEOPLE`. (`F-1..F-4`: Đạt).
  - **`S14_preview.jpg`:** Nhãn góc trên trái ghi rõ `ILLUSTRATIVE PHOTO | U.S. Army Signal Corps CC22529 · location & date unverified · PD`; thẻ phải ghi `BẾN TƯỢNG · 22–26 MARCH 1962`. (`F-1..F-4`: Đạt).
  - **`S19_preview.jpg`:** Cận bàn tay chẻ tre Thừa Thiên, thẻ `info-card` ghi đúng `Farmers turned over the bamboo they normally sold`. (`F-1..F-4`: Đạt).
  - **`S25_preview.jpg`:** Cận cảnh bàn chân trần ngập bùn đất ngay cạnh lưỡi cuốc đang xắn xuống (`VA-24d` `00:15.5–00:17.5`), không chữ nội dung. (`F-1..F-4`: Đạt).
  - **`S30_preview.jpg`:** Đồ họa sạch `EP02-GFX-12` trên nền than `#0F1216` trình bày 2 bậc `PRIORITY 1 · INSIDE THE HAMLET` và `PRIORITY 2 · LABOR CONTRIBUTION` của An Giang Archive HS 381, không còn chữ Bình Thuận/Long An. (`F-1..F-4`: Đạt).
  - **`S32_preview.jpg` & `S50_preview.jpg`:** Lưới kinh độ hiển thị chuẩn `104°E`, `106°E`, bản đồ Cà Mau và Bến Tượng 1964 rõ ràng. (`F-1..F-4`: Đạt; `S32` vi chỉnh khoảng hở chữ `CÀ MAU` và vòng sáng: `chờ dựng`).
  - **`S37_preview.jpg` & `S44_preview.jpg`:** Cả hai khung ảnh minh họa Signal Corps (`CC22506`, `CC22534`) đều đã gắn nhãn `ILLUSTRATIVE PHOTO | ... · location & date unverified · PD`. (`F-1..F-4`: Đạt).
  - **`S39_preview.jpg`:** Lưới kinh độ đã sửa thành `104°E`, `106°E`, `108°E`. (Vi chỉnh vị trí hộp `DELTA WATERWAYS` để không đè `VĨNH LONG`: `chờ dựng`).
  - **`S40_preview.jpg`:** Khung hình hiển thị trực diện cổng chào *"ẤP CHIẾN-LƯỢC LƯƠNG-PHÚ A"* (`VA-24c` `00:18–00:30.5`) với thẻ `info-card` đặt gọn phía dưới bên phải không che chữ trên cổng. (`F-1..F-4`: Đạt).
  - **`S41_preview.jpg` & `S43_preview.jpg` & `S45_preview.jpg`:** Các đồ họa `EP02-GFX-07`, `EP02-GFX-13`, `EP02-GFX-08` hiển thị sắc nét trên nền than `#0F1216`, khớp 100% mô tả `06_VISUAL_STORYBOARD.md`. (`F-1..F-4`: Đạt).
  - **`S42_preview.jpg`:** Xuồng trên kênh rạch Lương Phú A (`VA-24c` `00:13–00:20`) kèm thẻ `U.S. DIPLOMAT · EARLY 1962 / Saigon travelers visited Delta for Tết`. (`F-1..F-4`: Đạt).
  - **`S48_preview.jpg`:** Bố cục 2 cột cân đối: bên trái đoạn văn trang 13 được crop sạch với gạch đồng `document-highlight` dưới `"they were imprisoned"`, bên phải cột `16 NOV 1963 COUNCIL MINUTES · TTLTQG II` liệt kê rõ 2 nguyên nhân, không còn lỗi mất ký tự. (`F-1..F-4`: Đạt).
  - **Các khung giữ nguyên (`S01, S04–S06, S09–S11, S15–S18, S20–S24, S26–S29, S31, S33–S36, S38, S46–S47, S49, S51–S56`):** Đều đã kiểm đủ trong lượt 1 (`S55` `EP02_selected-sources.png` sạch vết Tập 1; `S56` `EP02_end-screen.png` giữ bố cục 2 cột chuẩn; các vi chỉnh chồng mép trên trang quét/sơ đồ `S04, S06, S09, S22, S28, S29, S36, S49` giữ thuộc `chờ dựng`).

### Vai 4: Kỹ sư Khả thi Sản xuất & Dựng (Production & Assembly Viability)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Đánh giá tổng quan (Sau tái thẩm tra):**
  - `check_narration.py`: `73 sentences`, `0` mục `REVIEW`.
  - `check_stock.py`: `19 codes, 0 missing and not declared new` (Exit `0`).
  - `craft_signals.py`: Đã đọc trọn 23 beat và 73 câu thoại, trả về `1` cờ `CR-08` (`JUSTIFIED`) và `0` cờ lỗi khác (`CR-01..CR-07, CR-09..CR-12` = `none`).
  - `storyboard_html.py`: Sinh `06_VISUAL_STORYBOARD_review.html` với `56 shots, 19 without a real asset yet, 0 named files missing` (`5` bản đồ `CH-12 `map-journey`` + `14` đồ họa `EP02-GFX-01..14`). Kiểm tra trực tiếp HTML xác nhận **23/23 beat khớp đúng số câu đọc (`0` beat trống)** và **56/56 shot có đủ thẻ `T1`–`T4`** (`S02` đã hiển thị đúng cột và thẻ).
  - `06b_AUDIO_DESIGN.md`: Đã đồng bộ `1.008 từ (73 câu)` ở dòng 13 và khớp toàn bộ 56 shot.
  - `check_docs.py`: Còn `1` lỗi liên kết hỏng tại dòng 5 `Episode-Research-Notes.md` (`../../../../Channel/Corrections-and-Updates.md` $\rightarrow$ cần đổi thành `../../../../../Channel/Corrections-and-Updates.md`, đã ghi nhận tại `ERR-14`).
- **Hạng mục hoãn sang Tầng 8 (`chờ giọng` / `chờ dựng`):**
  - `chờ giọng`: Đo tổng thời lượng thực trên bản thu `.wav` thật, khớp mốc từng shot theo waveform, kiểm tốc độ đọc thẻ `CR-11`, kiểm phát âm tên Việt theo `05b` §2, và dựng bản mẫu chuyển động có lời + phụ đề `B16–B20` (`03` §3.4, `[QG7-CRIT-7]`).
  - `chờ dựng`: Tinh chỉnh tọa độ tránh chồng mép chữ trên `S04, S06, S08, S09, S22, S28, S29, S32, S36, S39, S49` (`text_overlap: false`), xuất `19` tài sản đồ họa/bản đồ bằng `vidkit` (`scenes.json`), kiểm `fit: "contain"` cho toàn bộ `footage-clip`, kiểm tiêu đề nút phải `EP02_end-screen.png` theo trạng thái công khai Tập 3 khi phát hành, và khóa chuẩn loudness `-14.2 LUFS / ≤ -2.0 dBTP` theo `pack.json`.

### Vai 5: Chuyên viên Chính sách Nền tảng & Bản quyền (Platform Policy & Copyright)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Đánh giá tổng quan (Sau tái thẩm tra):**
  - 100% tài sản sử dụng trong 56 shot có quyền hợp lệ (`NARA 652988` `PD`, `NARA 28773` `Unrestricted`, `SRC-464` `Reproduction authorized`, `Signal Corps 111-CCV` `PD-USGov-Military-Army`, và `VA-06/VA-07` đã được Owner phê duyệt tại `VD-04`). Tuyệt đối không sử dụng `VA-32, VA-34a/b` (Khu Trù mật), `VA-33` (chưa duyệt quyền) hay `VA-25i` (Cao nguyên).
  - Không có rủi ro Reused / Inauthentic Content (`SRC-228`), không có `[BAN-01]`..`[BAN-05]`.
- **Tình trạng phân loại tư liệu (T1–T6) `[RED-04]`:** **Đạt 100%.** Không có `T7` (AI giả dạng ảnh tư liệu). Toàn bộ nhóm `T2-ILLUSTRATIVE` (`VA-24a/b/d/e/f/g/h/i/j`, `VA-17b/d/h`, `VA-28`, `VA-29`, `VA-30`, `VA-31`, `VA-06`) đều giữ nhãn phân biệt bối cảnh minh họa; `S14`, `S37`, `S44` và `S02` đã được khắc phục đúng chuẩn `[RED-04]` và `ES-05`.

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (Defect Log)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí & Biến thể (Shot / Phân đoạn / Ngôn ngữ) | Vai phản biện | Mức độ | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `S03`, `S07`, `S12`, `S25`, `S40` (`06` & `long/preview/`) [EN] | Vision Guardian / Narrative Critic | **Major** | Chọn sai khoảng timecode clip `VA-24c/d/e/j` khiến hình xem trước lệch mô tả storyboard (`F-4`: xe hơi, cửa sổ tối, người bước đi, mặt nước trống thay vì trẻ em sau kẽm gai, dựng mái nhà lá, chân trần bên lưỡi cuốc và cổng Lương Phú A). | Làm mất hình ảnh đinh và khiến Owner duyệt nhầm hình sai. | Sửa `In/Out` trong `06`: `S03` (`VA-24j` `00:25–00:31.5`), `S07` (`VA-24j` `00:01.5–00:03.5`), `S12` (`VA-24e` `00:22–00:33`), `S25` (`VA-24d` `00:15.5–00:17.5`), `S40` (`VA-24c` `00:18–00:30.5`) và tái tạo 5 preview. | Đã kiểm chứng trên cả 5 ảnh preview mới: khớp 100% mô tả. | 🟢 Đã sửa |
| **`ERR-02`** | `S08_preview.jpg` (`B04` / `info-card`) [EN] | Fact Auditor | **Major** | Thẻ `info-card` viết sai đơn vị `Xóm Huế: 10 of 1,768 residents` thay vì `10 families` (`I-01`). | Sai quy mô di dời và mâu thuẫn với lời đọc `B04` & thẻ `S09`. | Sửa thành `Xóm Huế: 10 families (of 1,768 residents)` và tái tạo `S08_preview.jpg`. | Khớp tuyệt đối với `I-01` và `B04`. | 🟢 Đã sửa |
| **`ERR-03`** | `S02` (`06` & `S02_preview.jpg`) [EN] | Fact Auditor / Policy & Copyright | **Major** | Gán sai nhãn `Lương Phú A gate context` cho clip `VA-24b` (chưa xác minh địa điểm trong `02` và `SRC-470`), trái `03` §3.4. | Khẳng định sai xuất xứ địa lý trên hình (`[RED-01]`, `[RED-04]`). | Đổi nhãn `source-tag` thành `NARA 652988 · 1963 · location unverified` và tái tạo `S02_preview.jpg`. | Giữ nguyên sự thật lưu trữ ở giây thứ 5. | 🟢 Đã sửa |
| **`ERR-04`** | `S14`, `S37`, `S44` (`06` & `preview/`) [EN] | Policy & Copyright / Fact Auditor | **Major** | Ảnh `T2-ILLUSTRATIVE` (`VA-28`, `VA-30`, `VA-29`) thiếu nhãn `ILLUSTRATIVE PHOTO · location & date unverified`; `S14` ghi ngày `APR 1962` thay vì `22–26 MARCH 1962`. | Gây hiểu nhầm là ảnh chứng cứ trực tiếp tại Bến Tượng/Củ Chi (`[RED-04]`). | Gắn nhãn `ILLUSTRATIVE PHOTO · U.S. Army Signal Corps ... · location & date unverified · PD` cho `S14, S37, S44`; sửa `S14` thành `BẾN TƯỢNG · 22–26 MARCH 1962`. | Dòng `source-tag` rõ ràng, gọn góc trên trái. | 🟢 Đã sửa |
| **`ERR-05`** | `05_SCRIPT.md` tiêu đề Beat, `06` dòng 6/25/105/137 & §4, `06b` dòng 13 [EN] | Production Viability / Narrative Critic | **Major** | Lệch số từ `1.008` vs `1.045`; dấu `–` trong tiêu đề beat `05` làm hỏng khớp lời ở `storyboard_html.py` & `craft_signals.py`; dấu `|` ở `S02` làm lệch cột HTML. | Trang review trống toàn bộ lời thoại 23 beat và mất thẻ `T2` của `S02`. | Sửa dấu `0:00 - 0:20` ở tiêu đề `05`, đổi `|` ở `S02` thành `·`, đồng bộ `1.008 từ · 73 câu` ở `06`/`06b`, chạy lại `storyboard_html.py` & `craft_signals.py`. | 0 đổi lời đọc `VD-06`; 23/23 beat và 56/56 thẻ đã khớp. | 🟢 Đã sửa |
| **`ERR-06`** | `S42`, `S43` (`06` & `preview/`) [EN] | Vision Guardian / Fact Auditor | **Major** | Đưa trang bảng hoàn thành `VA-25g/f` lên hình trái chỉ đạo của `03/04/05` (`B16`). | Rối mắt bởi bảng số nhỏ sai phạm vi tỉnh và trái lưỡi dao biên tập. | Thay `S42` bằng `VA-24c` (`00:13–00:20` xuồng trên kênh + thẻ Tết) và `S43` bằng bảng 2 cột `EP02-GFX-13` trên `#0F1216`. | Loại bỏ hoàn toàn bảng số p. 22–23 khỏi khung hình. | 🟢 Đã sửa |
| **`ERR-07`** | `S13_preview.jpg` (`B05` / `EP02-GFX-01`) [EN] | Fact Auditor / Vision Guardian | **Major** | Cả 7 đường từ `7 STREAMS` hội tụ duy nhất vào `CAMP 3`, bỏ trống `CAMP 1, 2, 4, 5`. | Gây hiểu nhầm toàn bộ 201 gia đình chỉ vào 1 trại. | Sửa sơ đồ `EP02-GFX-01` để 7 suối tụ về một nút trung tâm rồi tỏa đều vào cả `CAMP 1`..`CAMP 5`. | Thể hiện đúng mô hình 7 suối $\rightarrow$ 5 trại. | 🟢 Đã sửa |
| **`ERR-08`** | `S32_preview.jpg`, `S39_preview.jpg`, `S50_preview.jpg` (`map-journey`) [EN] | Fact Auditor / Vision Guardian | **Major** | Ký tự kinh độ góc trên trái hiển thị sai thành `104°F` (`S32, S39`) và `106°F` (`S50`). | Sai ký hiệu tọa độ bản đồ `T3`. | Chỉnh vị trí `SourceTag` map (`y=0.058`) để hiện trọn `104°E`, `106°E`, `108°E`. | Đã xác nhận `°E` rõ trên cả 3 bản đồ. | 🟢 Đã sửa |
| **`ERR-09`** | `S48` (`06` & `S48_preview.jpg`) [EN] | Vision Guardian | **Major** | `S48_preview.jpg` đặt hộp `info-card` đè lên `VA-25c` thay vì 2 cột `split-compare` như mô tả, và mất ký tự nối trong `"Injustice inside   people feel imprisoned"`. | Giảm sức nặng cảnh vòng khép cao trào `B17`. | Dựng lại `S48_preview.jpg` theo bố cục 2 cột `split-compare` (`VA-25c` cắt gọn bên trái vs `16 Nov 1963 Minutes` bên phải), không lỗi font. | Sạch và cân đối hơn rõ rệt. | 🟢 Đã sửa |
| **`ERR-10`** | `S44` (`06` dòng 67) [EN] | Production Viability / Vision Guardian | **Minor** | Còn sót đoạn ghi chú tự hỏi của tác giả trong ô Hành động dựng. | Kém chuyên nghiệp trên trang review HTML. | Xóa ghi chú nháp, giữ mô tả sạch của `VA-29`. | Đã dọn sạch trong `06`. | 🟢 Đã sửa |
| **`ERR-11`** | `S45` (`06` & `S45_preview.jpg`) [EN] | Vision Guardian | **Minor** | Mô tả `06` hứa chạy nền `VA-17b` mờ 75% nhưng cột Tài sản và preview không có `VA-17b`. | Bất nhất giữa mô tả và spec tài sản khi dựng `vidkit`. | Cập nhật mô tả `S45` khớp nền lưới than `#0F1216` (`EP02-GFX-08`) sạch sẽ. | Thống nhất spec giữa văn bản và ảnh preview. | 🟢 Đã sửa |
| **`ERR-12`** | `S30` (`06` & `S30_preview.jpg`) [EN] | Narrative Critic (`[ED-PRIN-06]`) / Fact Auditor | **Minor** | Trang quét `VA-25j` chứa chữ Bình Thuận + ảnh Long An nằm sau thẻ An Giang HS 381 (3 tỉnh trên 1 khung). | Dễ gây nhiễu địa danh cho khán giả đọc tiếng Anh. | Thay bằng đồ họa `EP02-GFX-12` trên `#0F1216` chỉ hiển thị duy nhất tỉnh An Giang (HS 381). | Khung hình tập trung, đúng `[ED-PRIN-06]`. | 🟢 Đã sửa |
| **`ERR-13`** | `S19_preview.jpg` (`B07`) [EN] | Fact Auditor | **Minor** | Chữ thẻ thêm `"without pay"` cho khoản tre vượt mô tả tóm tắt `I-07`. | Dễ bị soi chi tiết khi đối chiếu `I-07`. | Sửa thành `Farmers turned over the bamboo they normally sold`. | Bám sát nguyên văn `I-07`. | 🟢 Đã sửa |
| **`ERR-14`** | `06` dòng 7 & 99, `05b` §2, `Episode-Research-Notes.md` dòng 5 [EN] | Production Viability / Fact Auditor | **Minor** | `06` ghi 4 bản đồ nhưng liệt kê 5; link tới `06_MOTION_GRAPHICS_preview.html` cũ; `05b` còn `Đức Phổ`; Research Notes thiếu credit `NARA 28773`, `SRC-471`, trang `VA-25` và link sửa sai. | Thiếu đồng bộ tài liệu bàn giao sang Tầng 8 và trang công khai nguồn. | Đã sửa `5 cảnh bản đồ`, bỏ link HTML cũ, bỏ `Đức Phổ` ở `05b`, bổ sung credit & link sửa sai vào Research Notes; **riêng dòng 5 `Episode-Research-Notes.md` cần đổi `../../../../Channel/Corrections-and-Updates.md` thành `../../../../../Channel/Corrections-and-Updates.md`** để vượt `check_docs.py`. | Chỉ còn 1 đường dẫn tương đối (`Minor`, cần sửa trước khi render/commit). | 🟡 Còn 1 link |

### Danh sách hạng mục hoãn sang Tầng 8 (`chờ giọng` / `chờ dựng` — Không phải khuyết tật `QG-7`)
- **`chờ giọng`:** Khóa timecode 56 shot theo waveform `.wav` thật; kiểm tra tổng thời lượng thực tế, tốc độ đọc thẻ `CR-11`, điểm cắt câu `M-3`, phát âm tiếng Việt theo `05b` §2, và dựng đoạn mẫu chuyển động `B16–B20` có giọng đọc + phụ đề thật (`03` §3.4, `[QG7-CRIT-7]`).
- **`chờ dựng`:** Vi chỉnh tọa độ tránh chồng mép chữ trên `S04, S06, S08, S09, S22, S28, S29, S32, S36, S39, S49` (`text_overlap: false`); xuất `19` tài sản mới (`5` bản đồ `map-journey` + `14` đồ họa `EP02-GFX-01..14`) trong `vidkit`; kiểm `fit: "contain"` cho `footage-clip`; kiểm tra tiêu đề `"Episode 3 · Who Controlled the Village?"` trên `EP02_end-screen.png` theo trạng thái công khai Tập 3 khi phát hành; kiểm `luma_floor >= 18.0`, `still_seconds <= 7.5s` và `-14.2 LUFS / ≤ -2.0 dBTP` theo `pack.json`.

---

## 3. Khuyến nghị Quay lui (Backtrack Recommendations)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui (9/9 lỗi Major và 4/5 lỗi Minor ở Tầng 5/6 đã được sửa và xác minh đồng bộ; chỉ còn 1 đường dẫn tương đối `Minor` ở dòng 5 `Episode-Research-Notes.md` cần sửa trước khi commit; các tầng `01`, `02`, `03`, `04` và nội dung lời dẫn `VD-06` giữ nguyên hiệu lực).
- [ ] **Quay lui về Tầng 2 (QG-2):** Không cần.
- [ ] **Quay lui về Tầng 3 (QG-3):** Không cần.
- [ ] **Quay lui về Tầng 4 (QG-4):** Không cần.
- [ ] **Quay lui về Tầng 5 (QG-5):** Không cần (chỉ sửa định dạng gạch nối tiêu đề beat, không đổi bất kỳ từ nào trong lời dẫn `VD-06`).

---

## 4. Quyết định Cổng QG-7

<!-- REQUIRED: BOARD_VERDICT -->
- **Kết luận của Hội đồng:** **🟢 PASS (`QG-7`) — Đủ điều kiện trình Owner phê duyệt Cổng cứng `HG-2`** (`0` lỗi Critical, `0` lỗi Major; `ERR-01`..`ERR-13` đã xác minh `🟢 Đã sửa`; lưu ý dứt điểm 1 đường dẫn tương đối `Minor` ở dòng 5 `Episode-Research-Notes.md` trong `ERR-14` để `check_docs.py` đạt xanh 100% trước khi commit).
- **Đại diện Hội đồng phản biện:** Hội đồng phản biện độc lập 5 vai (phiên thẩm tra độc lập về ngữ cảnh, không độc lập về mô hình).
- **Ngày ra quyết định:** 2026-11-23

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [x] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh) để chuyển sang Quy trình 3 (Sản xuất Kỹ thuật & Thu âm).
- **Ý kiến chỉ đạo của Owner:** `"OKI pass, what next?"` (Owner phê duyệt `HG-2` ngày 2026-11-23).
- **Ngày duyệt:** `2026-11-23`
- **Chữ ký Owner:** `Nathan Tran`
