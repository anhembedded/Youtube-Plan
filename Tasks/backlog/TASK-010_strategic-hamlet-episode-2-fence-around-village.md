# TASK-010 — Lập kế hoạch và sản xuất Tập 2: The Fence Around the Village (AMN-13)

**Status:** 🟡 In progress
**Priority:** P2
**Board:** Đã dựng bản `1080p` `VP-016_en` (`d2f4d2c675b2`) kèm `08_FINAL_QC.md` & `Publish-Pack.md` + 3 thumbnail; chờ Owner kiểm điện thoại (`HG-3`) và tải Private → Public.
**Source:** Owner giao lên kế hoạch cho Tập 2 (`the-fence-around-the-village`) kế thừa tư liệu từ Tập 1 (`strategic-hamlet-program-1962-1963`) ngày 2026-11-23.
**Risk:** 🟢 — Cần phân định rõ ranh giới dữ kiện và góc nhìn với Tập 1 & Tập 3 để không lặp lại học thuyết hay thống kê đã kể.
**Size:** M — Lập kế hoạch 8 tầng và triển khai Tập 2 từ kho tư liệu Việt–Mỹ đã xác minh ở Tập 1.
**Gate:** De-risk
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../Docs/Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [TASK-008](TASK-008_open-strategic-hamlet-video.md).

## 1. Context and problem

Tập 1 (*The Strategic Hamlet Program, 1962–1963*) đã hoàn tất bản dựng 1080p (`VP-014_en`) giải thích cơ chế chính sách và phép đếm số ấp, đồng thời khép lại bằng câu hỏi mở sang Tập 2 (*The Fence Around the Village*): đời sống thường ngày của người dân bên trong hàng rào đã thay đổi như thế nào. Kho nguồn đã thu thập cho Tập 1 (`SRC-448` `RAND RM-3208` 37 trang, `SRC-451` luận án Phạm Đức Thuận 259 trang, `SRC-440`, `SRC-441`, `SRC-445`, `SRC-452`, `SRC-453`, `SRC-454`, `SRC-456` và 16 clip `NARA NAID 28773/28774`) còn khoảng 75% dữ kiện về đời sống cư dân chưa được khai thác.

| ID | Vấn đề | Nguyên nhân | Liên hệ |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tập 2 mới có khung đề bài sơ bộ, chưa có định hướng Tầng 1 đầy đủ, bảng tách dữ kiện kế thừa từ Tập 1 và lộ trình 8 tầng chống trùng lặp. | Hồ sơ Tập 2 được mở giữ chỗ khi khởi tạo series ở `TASK-008`. | O2, O4, A25, R-34 |

## 2. Evaluation criteria

| ID | Tiêu chí | Cách kiểm | Xử lý |
| :--- | :--- | :--- | :--- |
| CR-1 | Định hướng Tầng 1 (`01_EDITORIAL_DIRECTION.md`) đạt chuẩn `QG-1`, trả lời 7 câu hỏi sàng lọc, khung 5 câu hỏi `[HUM-SCHEMA]` và tách biệt hoàn toàn với Tập 1 & Tập 3. | Đọc bảng ma trận chống trùng lặp 3 tập và bảng so sánh 3 góc tiếp cận trong `01_EDITORIAL_DIRECTION.md`. | PRB-1 |
| CR-2 | Sổ nguồn Tầng 2 (`02_SOURCE_DOSSIER.md`) bóc tách rõ các mệnh đề `F / I / H / U` chưa dùng từ kho nguồn Tập 1 cùng kế hoạch tái sử dụng ảnh, clip và âm thanh hợp lệ. | Kiểm bảng 24 mã bằng chứng và bảng kế thừa tài sản `VA-nn` trong `02_SOURCE_DOSSIER.md`. | PRB-1 |

## 3. Acceptance criteria

- [x] 1. Hoàn thành định hướng biên tập Tầng 1 ([`01_EDITORIAL_DIRECTION.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/01_EDITORIAL_DIRECTION.md)) cho Tập 2 theo `WORKFLOW_01`, gồm ma trận phân định nội dung với Tập 1 & Tập 3, 7 câu hỏi sàng lọc, 5 câu hỏi `[HUM-SCHEMA]` và bảng chọn Phương án B (`VD-01`) (O4, AC5).
- [x] 2. Hoàn thành hồ sơ kế thừa tư liệu & bổ sung 8 nguồn mới cho Sổ bằng chứng Tầng 2 ([`02_SOURCE_DOSSIER.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/02_SOURCE_DOSSIER.md), 30 mã `F/I/H/U`, 6 PDF mới `SRC-464`..`SRC-469`, 10 clip mới `VA-24a..j` từ `NARA NAID 652988`, 19 ảnh/trang tư liệu mới `VA-25a..k`, `VA-28..34b`, và bàn giao tại [`sources/README.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/sources/README.md)) cùng lộ trình 8 tầng trong [`TRACKING.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/TRACKING.md) và [`DECISIONS.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/DECISIONS.md) (O2, A25, R-34).
- [x] 3. Sửa đồng bộ Tầng 1–4 theo kết quả Phản biện độc lập (`DEF-01`..`DEF-07`) và nhận phê duyệt lại cổng cứng 🔴 `HG-1` từ Owner (sau quay lui 2026-11-23) (O4, AC5).
- [x] 4. Hoàn thành Bản cập nhật Cấu trúc chuyện kể Tầng 4 ([`long/04_STORY_ARCHITECTURE.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/04_STORY_ARCHITECTURE.md), `QG-4`).
- [x] 5. Viết kịch bản 3 lượt & hướng dẫn giọng Tầng 5 ([`long/en/05_SCRIPT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/en/05_SCRIPT.md), [`long/en/05b_VOICE_PRODUCTION.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/en/05b_VOICE_PRODUCTION.md)), qua Tầng 6–7 (`QG-6`, `QG-7` $\rightarrow$ 🔴 `HG-2`), và dựng xong bản `1080p` `VP-016_en` (`426.77 s`, `d2f4d2c675b2`) chờ Owner kiểm điện thoại (`🔴 HG-3`).

## 4. Approach

Đọc đối chiếu định hướng series ở Tập 1 (`strategic-hamlet-program-1962-1963/01_EDITORIAL_DIRECTION.md` §0) cùng kịch bản Tập 1 (`long/en/05_SCRIPT.md`) để khoanh vùng toàn bộ nội dung Tập 1 đã dùng; sau đó rà soát toàn văn `SRC-448_RAND_RM3208.pdf` (37 trang), `SRC-451_Pham-Duc-Thuan_luan-an.pdf` (259 trang) và 8 nguồn mới `SRC-464`..`SRC-471` để rút ra 30 mệnh đề bằng chứng về đời sống cư dân cho Tập 2, giải mã 5 ngầm định văn hóa cho khán giả quốc tế và thiết kế 6 mô-đun đạo diễn tại `long/03_DIRECTOR_BLUEPRINT.md`.

## 5. Output

| Nơi lưu | Thay đổi |
| :--- | :--- |
| `AMN-13 / Videos / the-fence-around-the-village` | `01_EDITORIAL_DIRECTION.md`, `02_SOURCE_DOSSIER.md`, `sources/README.md`, `long/03_DIRECTOR_BLUEPRINT.md`, `TRACKING.md`, `DECISIONS.md`. |
| `AMN-13 / Videos / README.md` & `Tasks / README.md` | Cập nhật trạng thái Tập 2 và `TASK-010`. |

## 6. Verification

Kiểm tra đủ 6 tiêu chí `QG1-CRIT-1..6` của `WORKFLOW_01`, 5 tiêu chí `QG2-CRIT-1..5` của `WORKFLOW_02`, 7 tiêu chí `QG3-CRIT-1..7` của `WORKFLOW_03`, chạy `status_page.py` và `check_docs.py` đạt `0` lỗi.

## Resume

- **Last verified (2026-11-23):** Đã hoàn tất sửa đồng bộ toàn bộ 7 khuyết tật `DEF-01`..`DEF-07` theo quyết định chốt `VD-04` (`DEF-01 B` & `DEF-05 1`) của Owner và kiểm định sạch trên toàn bộ 6 hồ sơ:
  1. [02_SOURCE_DOSSIER.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/02_SOURCE_DOSSIER.md) (`🟢 Passed QG-2`): Tách rạch ròi `I-19` (3/1962) và `I-25` (hậu ký 5–9/1964), sửa kho `SRC-467` thành `Cục văn thư và lưu trữ tỉnh An Giang (HS 381)`, khóa timecode sạch cho `VA-24a..j` (loại clapper, `CHƠN-THÀNH`, cảnh cạo râu và cấm ghép cảnh súng `VA-24i` lên câu tập gậy tre `I-11`), thêm địa bàn Cao nguyên cho `VA-25i`, loại ảnh Khu Trù mật `VA-32/34` và ghi nhận phê duyệt sử dụng `VA-06..10` (`VD-04`).
  2. [01_EDITORIAL_DIRECTION.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/01_EDITORIAL_DIRECTION.md) (`🟢 Passed QG-1`): Chuyển Bến Tượng 5–9/1964 xuống hậu ký sau 16/11/1963, tách nguyên nhân Củ Chi–Cà Mau ở Cầu nối 3, bỏ chữ "họp kín", xóa `VA-11..13` và quy hoạch đủ các tỉnh vào 3 vùng bản đồ.
  3. [long/03_DIRECTOR_BLUEPRINT.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/03_DIRECTOR_BLUEPRINT.md) (`🟡 Chờ duyệt lại HG-1`): Sửa toàn bộ mã `F/I/H/U`, sửa `2m` $\rightarrow$ `1,5m`, sửa `"bảng gỗ"` $\rightarrow$ `"bảng danh sách dán ảnh treo trên tường (I-14)"`, đồng bộ mốc giờ 4 khoảng lặng với Tầng 4.
  4. [long/04_STORY_ARCHITECTURE.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/04_STORY_ARCHITECTURE.md) (`🟡 Chờ chốt theo HG-1`): 5 phân đoạn / 23 nhịp (`B01`..`B23` = `9:00`), tách `B13` (hoài nghi năm 1962) khỏi `B19` (hậu ký Bến Tượng 5–9/1964 đặt sau `B17` 16/11/1963) và bỏ `H-01` khỏi `B20`.
- **Bổ sung sau review (2026-11-23):** Đã tách ảnh mở Long An, giờ cổng Tân Thành và hai mốc Bến Tượng; sửa nhãn clip chưa rõ địa điểm, cách dẫn `SRC-468` và cách quy thuộc nhận định RAND; đưa số liệu Đức Phổ và làm xâu vào Research Notes; chốt phương án hình và đoạn xem thử `B17–B19`.
- **Bổ sung Tầng 5 (2026-11-23):** Ghi duyệt `HG-1` (`VD-05`), kiểm 23 nhịp và bốn khoảng lặng rồi chốt `QG-4`. Kịch bản EN sau rà soát là `1,179` từ (`82` câu, sàng lọc lời dẫn `0` mục REVIEW), khoảng `9:26–9:46` gồm `7s` khoảng lặng, `15s` giữ hình (`B05` 4s, `B12` 5s, `B19` 6s) và `20s` thẻ kết; đã đồng bộ Đức Phổ (`I-20`), đi xâu 100 km (`I-08`), 6 xe ủi, 1.000 đồng, nhà vườn, tập gậy tre tuổi 50, lời hứa 20.000 tấn phân bón (`I-23`), đồng bộ 3 điểm giữ hình trong cả `05_SCRIPT.md` & `05b_VOICE_PRODUCTION.md`, sửa bảng phát âm TTS (`LAWNG AHN`, `ving lawng`, `kyen hwah`, `ting byen`, `tuhn tang`, `sawm hway`, `duhk foh`) và cập nhật Research Notes.
- **Đối chiếu lượt D (2026-11-23):** Đã sửa nhãn VA-24g, làm rõ căn cứ các nhóm năm hộ và lược số liệu làm xâu/Đức Phổ khỏi lời dẫn. Bản EN còn 1,064 từ, ước tính 8:35–8:53, giữ ba điểm dừng 4/5/6 giây. Còn chờ đọc thử để chốt thời lượng.
- **Nhịp đọc thử:** Thêm ba đoạn ngừng lời vào hồ sơ giọng EN (B05 4 giây, B12 5 giây, B19 6 giây). Đo lại khi thu thử, cập nhật mốc dựng ở Tầng 6.
- **NAR-01–04 (2026-11-23):** Đã thêm cầu nối các cộng đồng và nhãn địa bàn, giữ hai ví dụ ở B11, đưa số liệu công bố sang Research Notes, đánh dấu B20 là hồi tưởng 1962–1963. Bản EN 1,008 từ, ước tính 8:10–8:27, giữ ba đoạn ngừng lời 4/5/6 giây.
- **VD-06 và đồng bộ edit (2026-11-23):** Bản VI giữ toàn bộ 23 beat và mã chứng cứ. Storyboard tham chiếu review Tập 2 và VP-014_en Tập 1; sao bốn tệp dùng trong shot sang assets Tập 2.
- **Trang review HTML (2026-11-23):** Đã tạo 54 thẻ shot EN, 54 khung tham chiếu và kiểm tệp nguồn trong mỗi thẻ. Còn dựng bản xem thử chuyển động có lời và phụ đề.
- **Thử đồ họa chuyển động (2026-11-23):** Mẫu Canvas ở S12, S32, S50 chuyển sang nền than, giấy ngà, mực đen và nâu gỉ theo pack AMN-13; chữ trong khung dùng tiếng Anh. Mở mẫu từ storyboard, giữ nhịp 4/5/6 giây.
- **Rà lại 56 shot chuẩn Tập 1 (2026-11-23):** Đã phản biện bản cũ 54 shot (slide giấy trắng `VA-25h`, trang quét PDF tiếng Việt `SRC-468`, khung chớp trắng `S48`, khung đóng băng `VA-24b`, vết chữ Tập 1 mờ trên `EP02_selected-sources.png`) và dựng lại toàn bộ [`long/06_VISUAL_STORYBOARD.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/06_VISUAL_STORYBOARD.md) (56 shot · 8:58.50) + [`long/06b_AUDIO_DESIGN.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/06b_AUDIO_DESIGN.md) theo đúng chuẩn `VP-014_en` (bản đồ `CH-12 `map-journey`` nền tối, thẻ nổi `info-card`/`split-compare`/`question-card`, 56 khung xem trước sạch và trang review HTML `0` lỗi thiếu tệp / `0` tràn lời).
- **Phản biện Tầng 7 (`QG-7` PASS, 2026-11-23):** Hội đồng Phản biện Độc lập 5 vai ([`07_REVIEW_REPORT.md`](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/07_REVIEW_REPORT.md)) đã chấm **`🟢 PASS (QG-7)`** sau khi phúc kiểm 14/14 mục `ERR-01`..`ERR-14` (`0` Critical, `0` Major; sửa nốt link tương đối trong `Episode-Research-Notes.md`). `check_narration.py` (`73` câu, `0` REVIEW), `craft_signals.py` (`1` cảnh báo `CR-08` `JUSTIFIED`), `check_stock.py` (`0` thiếu), `storyboard_html.py` (`56` shot, `0` thiếu tệp, `0` tràn beat).
- **Dựng `VP-016_en`, `08_FINAL_QC.md` & `Publish-Pack.md` (2026-11-24..27):** Đã dựng xong bản `1920x1080` (`the-fence-around-the-village.mp4`, `426.77 s`, `160,880,024` bytes, `sha256_12: d2f4d2c675b2`, `-14.4 LUFS`, `-1.4 dBTP`, `0` `FLAG`), kèm `Publish-Pack.md`, 3 thumbnail A/B/C và `prepublish.py` `0` `FLAG`.
- **Unchecked:** Kiểm điện thoại thực tế của Owner (`🔴 HG-3`), tải Private → Public và xử lý bản Việt `long/vi` ở phiên riêng.
- **Blocker:** `Tier C` — Chờ Owner kiểm tra trên điện thoại (`🔴 HG-3`) và tải lên YouTube Studio.
- **Next action:** Owner xem `produce/VP-016_en/build/the-fence-around-the-village.mp4` trên điện thoại, ký `08_FINAL_QC.md` và tải Private → Public theo `long/en/publish/Publish-Pack.md`.
