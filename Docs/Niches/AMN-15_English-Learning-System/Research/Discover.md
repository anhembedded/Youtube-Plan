# Discover — AMN-15 English Learning System (epic theo dõi: EPIC-036)

| Field | Value |
| :--- | :--- |
| Version | 1.0 (2026-12-02: hoàn tất `EPIC-036A` đo `13` truy vấn YouTube VN `SRC-544.tsv` và `EPIC-036B` tổng hợp `DA-10`, chấm `Niche-Criteria`, đối chiếu Clarify, lập `R-42..R-47`, `A38..A43`, trình Gate 2) · 0.3 · 0.2 · 0.1 |
| Độ dày | Mỏng (mặc định, [D-015](../../../Decisions/D-015_operating-system-thin-discover-independent-review.md)): ưu tiên bằng chứng ảnh hưởng trực tiếp tới Gate 2 (`Mức 0`) |
| Time-box | Đề xuất `4–6` giờ làm việc (đã hoàn tất trong `1` phiên làm việc 2026-12-02) |
| Status | **Xong Discover mỏng — chờ owner quyết Gate 2** (chưa kiểm độc lập, tạm dừng từ [D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md)) |
| Inputs | [SRC-544](../../../Evidence/SRC-544.tsv), [SRC-542](../../../README.md#7-source-register), [SRC-543](../../../README.md#7-source-register), [SRC-27](../../../README.md#7-source-register), [SRC-54](../../../README.md#7-source-register), [SRC-56](../../../README.md#7-source-register), [SRC-57](../../../README.md#7-source-register), [SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register), [SRC-114](../../../README.md#7-source-register), [SRC-228](../../../README.md#7-source-register), [SRC-340](../../../README.md#7-source-register), [SRC-341](../../../README.md#7-source-register), [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md), [D-200](../../../Decisions/D-200_amn15-discover-scope-q047.md), [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |
| Next step | Owner quyết **Gate 2** của `AMN-15` (mở De-risk hẹp theo `SL-04` kèm thu xếp `C3`, hoặc giữ ở Discover) |

**Câu hỏi nghiên cứu:** *Ở phân khúc người lớn / sinh viên học lại (kèm đối chứng nhánh THPT SGK), mô hình thực hành Natural English kết hợp Active Recall / Cross-video Spacing (`SL-04`) có chỗ đứng khả thi trước đối thủ YouTube VN, quy định YouTube (`Made for Kids`, `Inauthentic Content`, YPP 2027) và quỹ `35 giờ/tuần` chia `4` ngách (`C3`, [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)) không?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | **Đủ cơ sở trình Gate 2 có điều kiện theo hướng `SL-04` (Người lớn / Sinh viên mất gốc); loại nhánh THPT SGK làm mũi nhọn chính.** Số đo `SRC-544.tsv` (`124` kết quả trên `13` truy vấn VN) cho thấy nhu cầu giao tiếp tự nhiên, phản xạ và truyện song ngữ rất lớn (`100k–3,6M` lượt), trong khi từ vựng Unit THPT `Global Success` bị `VietJack`/`OLM`/giáo viên phủ kín và video mới chỉ đạt `25–923` lượt. |
| Mạnh nhất | `DA-1`, `DA-7` (`H6`): thị trường VN đang tách rời thành `3` mảnh (nói mẹo phương pháp, đọc 100 câu thụ động, truyện không có *Active Recall*); chưa thấy đối thủ kết hợp đồng thời *Discovery-first* + *sắc thái Natural English* + *Active Recall & Coverage Matrix* ở định dạng gọn (`4–15` phút). |
| Rủi ro lớn nhất | `DA-9` & `C3` (`R-42`, `A43`): quỹ `35 giờ/tuần` đang chia cho `4` ngách active (`AMN-8`, `AMN-13`, `AMN-14`, `AMN-15`); `DA-8` (`R-43`, `A40`): nguy cơ *Inauthentic Content* nếu chuỗi video AI bị xem là lặp khuôn; `DA-9` (`R-44`, `A41`): độ tự nhiên ngữ điệu AI cho *Natural English*. |
| Chuyển De-risk | `A38` (`H2` giữ chân với thực hành *Natural English*), `A39` (`H3` giữ chân qua khoảng chờ *Active Recall*), `A40` (tính nguyên bản *Inauthentic Content*), `A41` (*linguistic QA* + độ tự nhiên giọng AI), `A42` (`H4` tỷ lệ quay lại theo *Coverage Matrix*), `A43` (`H5` giờ làm `KPI-7` dưới trần `C3`). |
| Giới hạn | `SRC-544.tsv` đo trang đầu tìm kiếm YouTube VN tại `1` thời điểm (`2026-12-02`), không đo lượng tìm kiếm tuyệt đối hay dữ liệu `Shorts` riêng; RPM tiếng Việt (`CR-38`) chưa đo; bài báo Kim & Webb (2022) bị chặn truy cập tự động (`HTTP 403` trên Wiley), giữ ở mức tham khảo thứ cấp ([SRC-543](../../../README.md#7-source-register)). |

## 1. Context
[D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) mở `AMN-15` vào Discover mỏng (nâng trần active lên `4` ngách) và [D-200](../../../Decisions/D-200_amn15-discover-scope-q047.md) chốt phạm vi `Q-047`: ưu tiên khảo sát `SL-04` (người lớn / sinh viên học lại), giữ THPT SGK (`SL-01`) ở phạm vi phụ để đối chứng, long-form làm chính (`4–6`, `8–10`, `12–15` phút) + `Shorts` bổ trợ, giọng AI song ngữ kèm *linguistic QA*.

### 1a. Phân cấp giá trị & Triết lý giáo dục
Bốn tầng vai trò tách biệt (xem chi tiết tại [Series-28-Day-Evaluation](Series-28-Day-Evaluation.md)):

| Tầng | Thành phần | Vai trò với `AMN-15` |
| :--- | :--- | :--- |
| **Core Value** | *Natural English* | Học cách chọn từ, cụm từ, sắc thái và ngữ điệu tự nhiên trong đời thực. |
| **Learning Engine** | *Spaced Repetition + Active Recall* | Giúp người học tự gợi nhớ và vận dụng qua từng phiên học. |
| **Acquisition** | *Learning by Entertainment* & tìm kiếm tình huống (thay SGK) | Thu hút người xem bằng câu chuyện/tình huống thú vị thay vì phụ thuộc sách giáo khoa đã bão hòa. |
| **Enabling Infrastructure** | *Learning Coverage Matrix* (`Markdown/CSV`) + `vidkit` | Công cụ theo dõi độ phủ cụm câu; **chưa xây phần mềm hay `Vocabulary Database`**. |

**Triết lý giáo dục đề xuất (giả thuyết cần kiểm chứng):** *"Người học không chỉ xem video để biết thêm tiếng Anh. Mỗi video là một buổi thực hành được thiết kế để họ có thể ghi nhớ, hiểu và sử dụng tiếng Anh tự nhiên hơn."*

### 1b. Ba cấp độ triển khai Spaced Repetition
| Cấp độ | Cơ chế | Trạng thái phạm vi |
| :--- | :--- | :--- |
| **Level 1 — Within-video Recall** | Từ/cụm xuất hiện lại trong cùng video qua câu hỏi gợi nhớ | Kiểm chứng ở De-risk (`A39`) |
| **Level 2 — Cross-video Spacing** | Cụm xuất hiện lại qua *Learning Coverage Matrix* (*Re-exposure / Recognition / Active Recall / Transfer*) | Kiểm chứng trên `MVP 20` cụm nếu vào De-risk (`A42`) |
| **Level 3 — Personalized Spaced Repetition** | Lịch ôn cá nhân hóa theo từng người dùng | **Ngoài phạm vi ban đầu** |

### 1c. Phân khúc người học mục tiêu
| Phân khúc | Nhu cầu chính | Kết quả đối chứng `SRC-544.tsv` |
| :--- | :--- | :--- |
| **Tiểu học / THCS** | Từ vựng theo bài học | **Loại:** rủi ro *Made for Kids* / *mixed audience* ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)). |
| **THPT (SGK *Global Success*)** | Từ vựng Unit & ôn thi | **Bác làm mũi nhọn chính (`H1` yếu):** phủ dày bởi `VietJack`, `OLM`, giáo viên; video mới chỉ đạt `25–923` lượt. |
| **Người lớn / Sinh viên học lại (`SL-04`, Chọn)** | Giao tiếp thực tế, phản xạ, kể chuyện | **Có khoảng trống (`H6`):** cầu `100k–3,6M` lượt; tách biệt rõ với học sinh phổ thông. |

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nội dung nhắm người học dưới `13` tuổi hoặc *mixed audience* rơi vào **Made for Kids** | YouTube/FTC xét tổng thể mục đích, chủ đề, hình ảnh, ngôn ngữ ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)) | CR-36, C5, O1 |
| PRB-2 | Video từ vựng/quiz dùng giọng AI lặp khuôn dễ bị gán **Inauthentic Content** | Dùng template hợp lệ nếu mỗi tập có trọng tâm/câu chuyện khác biệt ([SRC-228](../../../README.md#7-source-register)); đọc danh sách câu khô sẽ vi phạm `C5 c` | C5, R-43, AC1 |
| PRB-3 | YouTube đưa người xem vào video theo thứ tự ngẫu nhiên (*Discovery Order*), không theo lịch học | Video phụ thuộc bài trước làm người xem mới thoát sớm; phải tách *Learning / Publishing / Review Schedule* | CR-42, CR-39, O5 |
| PRB-4 | Tổng công suất toàn dự án là `35 giờ/tuần` cho `4` ngách (`C3`, [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)) | Mở chuỗi nhiều video dài ngay lập tức sẽ làm vỡ tải `AMN-8`, `AMN-13`, `AMN-14` | C3, CR-37, CR-44, R-42 |
| PRB-5 | Nhánh từ vựng THPT *Global Success* đã bão hòa bởi kênh học liệu lớn (`VietJack`, `OLM`) | Lượt xem video từ vựng Unit mới rất thấp (`25–923` lượt, `SRC-544.tsv`) | CR-31, CR-32 |
| PRB-6 | Dạy *Natural English* bằng giọng AI khi owner không phải bản ngữ có rủi ro sai sắc thái/ngữ điệu | Giọng AI đơn điệu hoặc ghép cụm thiếu tự nhiên làm hỏng giá trị cốt lõi | CR-37, CR-41, R-44 |

### 2a. Giả thuyết có thể bác bỏ (`H1..H6`)
| Mã | Giả thuyết | Kết quả ở Discover (`SRC-544.tsv`) | Trạng thái & bước tiếp |
| :--- | :--- | :--- | :--- |
| **H1 — Curriculum Search** | Cầu từ vựng SGK THPT còn trống | **Bác làm mũi nhọn chính:** `VietJack`/`OLM` phủ kín; video mới đạt `25–923` lượt | Đã kiểm (`SL-01` không chọn làm chính) |
| **H2 — Natural English** | Người học quan tâm dùng tự nhiên, không chỉ mẹo | Giao tiếp tự nhiên & phản xạ có cầu `100k–2,89M` lượt, nhưng chưa đo tỷ lệ chọn thực hành vs mẹo | Chuyển De-risk (`A38`) |
| **H3 — Active Recall** | Người xem chịu thực hành gợi nhớ trong video | Không đo được từ tìm kiếm; kênh *8S* / *Henry* có view ổn nhưng chưa đo tụt giữ chân | Chuyển De-risk (`A39`) |
| **H4 — Learning Continuity** | Người xem quay lại chuỗi bài (*Level 2*) | Chưa đo được ngoài kênh thật | Chuyển De-risk (`A42`) |
| **H5 — Production Economics** | Sản xuất + *linguistic QA* vừa phần tải `C3` | Chưa đo giờ dựng thực tế | Chuyển De-risk (`A43`) |
| **H6 — Competitive Advantage** | Có khoảng trống kết hợp *Story + Nuance + Recall* | **Chưa bị bác:** 3 nhóm đối thủ trên trang đầu tách rời nhau (`SRC-544.tsv`) | Kiểm chứng thực tế bằng Pilot (`A38`) |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| SL-01 | Học sinh THPT (SGK *Global Success* + thực tế) | **Không chọn làm mũi nhọn chính** (`H1` yếu trong `SRC-544.tsv`: cạnh tranh trực diện `VietJack`, `OLM`, view mới `25–923`). |
| SL-02 | Sinh viên / Người đi làm học lại (tổng quát, không cấu trúc lộ trình) | Gộp vào `SL-04` khi có ma trận độ phủ cụm câu. |
| SL-03 | Bám SGK Tiểu học / THCS (`lớp 5–6`) | **Bị loại ở Lớp 0:** rủi ro *Made for Kids* ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)). |
| **SL-04 (Chọn)** | **Tiếng Anh giao tiếp tự nhiên qua tình huống & gợi nhớ (`Learning by Entertainment`, `4` format *Situation / Nuance / Stories / Memory Challenge*)** | Khảo sát chi tiết tại [Series-28-Day-Evaluation v0.2](Series-28-Day-Evaluation.md); đối tượng người lớn/SV A2→B1; nếu vào De-risk thử `1` Pilot trước khi mở `MVP 20` cụm (`12–16` video). |

## 4. Evidence areas

### DA-1 Định vị và góc
- **Số đo thị trường Việt Nam (`SRC-544.tsv`, 2026-12-02):**
  - Cụm từ khóa *Global Success lớp 10–12* trả về kết quả áp đảo từ `VietJack THPT Official`, `Học trực tuyến OLM`, `Thầy Nguyễn Thành Luân`, `Ms Kathy`, `Jellyfish Chanel`; các video từ vựng Unit mới đăng (`2 ngày – 8 tháng`) chỉ đạt `25` đến `688` lượt xem (`Unit 4 lớp 10`: `576` lượt sau 1 tháng; `Unit 7 lớp 11`: `93` lượt sau 2 ngày; `Unit 7 lớp 12`: `25` lượt sau 2 ngày).
  - Ngược lại, nhóm từ khóa giao tiếp tự nhiên, phản xạ và truyện song ngữ đạt lượng xem lớn và có kênh mới hoạt động tốt (`Tiếng Anh 5 Phút`: `149.683` lượt sau 2 tháng; `TaleTalk English`: `103.125` lượt sau 4 tháng; `NTT294`: `198.813` lượt sau 11 tháng).
- **Định vị chọn (`SL-04`):** Tập trung vào khoảng trống **thực hành sắc thái tự nhiên kết hợp gợi nhớ chủ động qua câu chuyện/tình huống** (*Learning by Entertainment*) cho người lớn & sinh viên mất gốc; không đặt tiêu đề bắt lỗi kiểu *"Đừng nói X"*.
- **Kết luận:** Không loại ngách; bác hướng SGK làm mũi nhọn chính, chốt góc `SL-04`.

### DA-2 Tâm lý khán giả
- **Cơ chế tâm lý:** Hai động lực chính là cảm giác *"À, hóa ra mình hiểu trực tiếp được!"* (*Discovery-first*, `PSY-4`) và nhu cầu nâng cao năng lực giao tiếp thật (`ND-2`, [Demand-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Demand-Criteria.md)).
- **Cơ sở phương pháp (`SRC-543`):** Meta-analysis *Kim & Webb (2022)* (`48` thí nghiệm, `3.411` người học) ủng hộ hiệu quả của *spaced practice* trong học ngoại ngữ nói chung (lưu ý: đây là tài liệu thứ cấp đã kiểm tìm kiếm học thuật, bản toàn văn Wiley chặn truy cập tự động `HTTP 403`, và kết quả chung không mặc nhiên chứng minh hiệu quả định dạng video YouTube của `AMN-15`).
- **Kết luận:** Không loại ngách; chuyển giả thuyết giữ chân đoạn *Active Recall* (`A39`) và hiệu quả *Coverage Matrix* (`A42`) sang De-risk; đầu ra là bảng `AX-1..AX-7`.

#### §4.2a Trải nghiệm người xem (`AX-1..AX-7`)
*(Bản nháp cho `AMN-15`; mọi brief video kế thừa khi qua Gate 2.)*

| ID | Người xem cần | Bằng chứng / Cơ sở | Đo bằng |
| :--- | :--- | :--- | :--- |
| AX-1 | Trong 15–30 giây đầu thấy ngay một tình huống giao tiếp sống hoặc câu hỏi sắc thái gợi tò mò, không mở bằng bài giảng ngữ pháp khô | `SRC-56` (Intro 30s); `SL-04` §3 | `Intro 30s` (`YouTube Studio`); `KPI-1` |
| AX-2 | Được nghe ngữ cảnh trước (*Discovery-first*) để tự đoán ý trước khi nghe giải thích nghĩa và sắc thái | Triết lý `SL-04` (`Series-28-Day-Evaluation` §3) | Giữ chân đoạn đầu (`KPI-2`) |
| AX-3 | Hiểu rõ **tại sao** người bản xứ chọn cụm câu đó theo sắc thái, mức trang trọng, cảm xúc — không bị dạy kiểu *"câu đúng ngữ pháp là sai"* | `Series-28-Day-Evaluation` §3 (sắc thái) | Bình luận phản hồi; kiểm *linguistic QA* |
| AX-4 | Có cơ hội chủ động bật ra câu trả lời (*Active Recall*) với thời gian chờ hợp độ khó (`2–15s`), dùng được cả khi chỉ nghe tai nghe | `SRC-543` (nguyên lý *active practice*); `SL-04` §4 | Giữ chân quanh đoạn dừng (`A39`) |
| AX-5 | Nghe được ngữ điệu, trọng âm và nối âm tự nhiên, tin tưởng độ chuẩn ngôn ngữ dù là giọng AI | `CR-37`, `R-44` | Test nghe trước đăng (`A41`); tỷ lệ bình luận sửa lỗi |
| AX-6 | Xem trọn một tập **độc lập 100%** không cần xem tập trước, nhưng người xem cũ vẫn nhận ra cụm quen trong bối cảnh mới | `CR-42`, `SL-04` §4 (*Discovery Order*) | Tỷ lệ thoát đầu video; người xem quay lại (`A42`) |
| AX-7 | Rút ra được một tình huống áp dụng ngay trong đời thật (*Transfer*: nói được `1` câu phản xạ tự nhiên cuối video) (`O4`, `AC5`) | Clarify `O4`, `AC5` | Bình luận đặt câu; lượt lưu (`KPI-4`) |

### DA-3 Xã hội và văn hóa
- **Khán giả mục tiêu:** Người Việt trưởng thành (sinh viên, người đi làm, người mất gốc A2→B1) muốn nói tiếng Anh tự nhiên hơn thay vì dịch từng chữ.
- **Nhạy cảm văn hóa & độ tuổi:** Tách hoàn toàn khỏi trẻ em dưới `13` tuổi (`SRC-86`, không dùng nhân vật hoạt hình thiếu nhi hay nhãn tiểu học). Lưu ý không dùng từ ngữ thô tục hoặc tình huống nhạy cảm gây hạn chế quảng cáo.
- **Kết luận:** Không loại ngách cho đối tượng người lớn/SV.

### DA-4 Hành vi trên nền tảng
- **Định dạng & thời lượng (`SRC-544.tsv`):** Các video giao tiếp/phản xạ/truyện có lượt xem cao trải rộng từ `4–6` phút (`Tiếng Anh 5 Phút` `4:51` `149k`), `8–15` phút (`What's Up English` `10:36–11:47` `192k–2,57M`, `Đồn Như Lời` `12:37` `360k`, `Tiếng Anh Giao Tiếp 8S` `12:55` `135k`, `English Avenue` `13:35` `3,6M`) tới `20–60` phút (`English Unleashed` `22:16`, `NTT294` `43:22`).
- **Ngưỡng tính giờ xem (`SRC-340`, `SRC-57`):** Video dài dưới `8` phút **vẫn tính vào `8.000` giờ xem YPP**; `≥ 8` phút chỉ mở thêm tùy chọn mid-roll. Không khóa cứng thời lượng trong Discover; chọn dải `4–6`, `8–10`, `12–15` phút theo mục tiêu học tập.
- **Kết luận:** Không loại ngách; hiệu quả từng format (`Situation`, `Nuance`, `Stories`, `Memory Challenge`) và hành vi quay lại (`H4`) chuyển De-risk.

### DA-5 Thị trường
- **Cầu đã chứng minh (`CR-32` ✅, `SRC-544.tsv`):** Hàng chục video tiếng Việt về giao tiếp tự nhiên, phản xạ và truyện song ngữ đạt `100.000` tới `3.600.000` lượt xem (nhiều video mới 2–11 tháng vẫn đạt `103k–198k` lượt).
- **Kiếm tiền (`SRC-114`, `SRC-340`):** YouTube Partner Program mở cho Việt Nam; ngưỡng từ `2027-02-01` là `1.000` sub + `8.000` giờ xem hoặc `20 triệu` Shorts/90 ngày.
- **RPM giáo dục tiếng Anh VN (`CR-38`):** **Unknown** — chưa có nguồn đo doanh thu thực tế; thu nhập quảng cáo VN thường thấp (`R-5`, `R-46`), phương án sản phẩm bổ trợ xét ở Plan.
- **Kết luận:** Không loại ngách; ghi nhận rủi ro `R-46` về RPM.

### DA-6 Nguồn và quyền
- **Kho nguồn (`CR-23` ✅):** Đề xuất gốc đã có `115` cụm giao tiếp tự nhiên; kho sắc thái, tình huống công sở/đời sống và truyện tình huống vượt xa `50+` tập.
- **Bản quyền (`C1`, `CR-34` ✅, `SRC-54`):** Cụm từ giao tiếp thông dụng và hội thoại/tình huống tự viết `100%` không thuộc bảo hộ bản quyền diễn đạt. **Quy tắc cứng:** tuyệt đối không cắt ghép audio/clip từ `BBC`, `VOA`, `British Council` hay bài học `Global Success` (NXBGDVN giữ bản quyền).
- **Khả năng tự kiểm chứng (`CR-41` 🟡):** Owner hiểu tiếng Anh nhưng không phải người bản ngữ; bắt buộc dùng quy trình *linguistic QA* (đối chiếu từ điển collocation/ngữ cảnh) cho mọi câu mẫu trước khi thu/tạo giọng (`R-44`).
- **Kết luận:** Không loại ngách; cần kiểm định quy trình *linguistic QA* ở De-risk (`A41`).

### DA-7 Đối thủ
- **Phân tích 3 nhóm đối thủ trên trang đầu (`SRC-544.tsv`):**
  1. *Kênh nói về phương pháp* (`The Present Writer` `782k`/`1,08M`, `Duy Thanh Nguyen` `654k`, `Đồn Như Lời` `48k`): chỉ giải thích *cách học* Active Recall / Spaced Repetition, **không** cung cấp bài thực hành.
  2. *Kênh đọc danh sách 100 câu / phản xạ 8 giây* (`CATENGLISH` `2,89M`, `KISS English` `684k`, `Henry English` `183k`, `Tiếng Anh Giao Tiếp 8S` `135k`, `NTT294` `198k`): video dài 12–60 phút liệt kê câu rời rạc, thiếu cốt truyện, thiếu phân tích sắc thái và dễ lặp khuôn.
  3. *Kênh truyện song ngữ / Graded Reader* (`English Avenue` `3,60M`, `English Unleashed` `1,55M`, `Tiếng Anh Song Ngữ` `961k`, `TaleTalk English` `103k`): tập trung nghe thụ động, không có bài tập gợi nhớ chủ động hay giải thích sắc thái cho người Việt.
- **Khoảng trống (`CR-31` 🟡, `H6`):** Còn khoảng trống cho kênh kết hợp **tình huống/câu chuyện giải trí + giải thích sắc thái *Natural English* + *Active Recall* đa dạng** — nhưng các từ khóa lớn đã có đối thủ lâu năm nên phải đo sức hút kênh mới (`A38`).
- **Kết luận:** Không loại ngách; không chọn nhánh SGK THPT do bão hòa nặng.

### DA-8 Chính sách và rủi ro
- **Made for Kids ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)):** Loại bỏ nhánh tiểu học/THCS và tuyệt đối không dùng hình ảnh/nhân vật trẻ em → đặt kênh `Not made for kids` (đối tượng người lớn/SV), giữ nguyên bình luận, thông báo, end screen và quảng cáo cá nhân hóa.
- **Inauthentic Content ([SRC-228](../../../README.md#7-source-register), [SRC-341](../../../README.md#7-source-register)):** Khuôn mẫu không tự động vi phạm nếu mỗi video có nội dung giáo dục thực chất, câu chuyện/tình huống riêng (áp dụng `4` format đa dạng thay vì đọc danh sách câu lặp lại). Tuy nhiên, kết hợp giọng AI + không lộ mặt vẫn mang rủi ro khi xét duyệt YPP (`R-43`, `A40`).
- **Khai báo AI (`C5 d`, `D-018`):** Giọng đọc AI (không nhân vật trông như thật) ghi rõ `"Narration: AI voice"` trong mô tả theo quy chuẩn chung của dự án.
- **Kết luận:** Không loại ngách; chuyển kiểm soát chất lượng từng video theo `SRC-228` sang De-risk (`A40`).

### DA-9 Sản xuất và chi phí
- **Công cụ giọng (`SRC-27`, `D-006`):** ElevenLabs (`Starter` `$6/tháng` `30k` credits hoặc `Creator` `$22/tháng` `121k` credits; hỗ trợ mô hình đa ngôn ngữ EN + VI). Rủi ro cần kiểm ở De-risk là ngữ điệu trêu đùa/cảm xúc/nối âm (`A41`).
- **Hình ảnh & dựng (`CR-35` ✅):** Giao diện tình huống, thẻ đối chiếu sắc thái, thanh nhịp *Active Recall* và hình minh họa khái niệm tự dựng được bằng `vidkit` (`0` bản quyền).
- **Tải giờ làm việc (`C3 = 35 giờ/tuần` chia `4` ngách, `R-42`):** Đây là **điểm nghẽn lớn nhất** — `AMN-8`, `AMN-13`, `AMN-14` đều đang dở ở De-risk. Nếu `AMN-15` vào De-risk, không được mở ngay chuỗi `12–16` video MVP mà phải thử **`1` test giọng + `1` tập Pilot** để đo `KPI-7` (`A43`), hoặc tạm dừng 1 ngách khác.
- **Kết luận:** Chuyển đo giờ `CR-22` / `KPI-7` và bài nghe giọng `A41` sang De-risk.

### DA-10 Hệ thống và phản chứng
- **Ba câu hỏi bác bỏ (`Niche-Criteria §1`):**
  1. *Video số 50 lấy nguyên liệu ở đâu?* Từ kho cụm câu giao tiếp tự nhiên, sắc thái ngữ cảnh, hội thoại công sở/đời sống và truyện tình huống (`>50` chủ đề, `CR-23` ✅).
  2. *Khán giả có nhờn sau 3 video không?* Nguy cơ cao nếu mọi video đều chạy cùng một khuôn 5 nhịp hoặc đọc danh sách câu như kênh `8S`/`CATENGLISH` (`PSY-2`); phòng ngừa bằng `4` format luân phiên (*Situation / Nuance / Stories / Memory Challenge*) và câu chuyện mới ở mỗi tập.
  3. *Biến số nào bị bỏ sót có thể giết ngách?* (a) **Tụt giữ chân tại khoảng dừng *Active Recall* (`H3`)** khiến thuật toán ngừng đề xuất; (b) **Phân tán công suất `4` ngách (`C3`)** khiến cả 4 kênh đều dở dang không đạt `8.000` giờ xem; (c) **Giọng AI đọc thiếu sắc thái cảm xúc** làm sụp lời hứa cốt lõi *Natural English*.
- **Ba bẫy hệ thống & `TR-1..TR-5` ([Failure-Traps](../../../Project-Management/Initiation-phase/Discover/Frameworks/Failure-Traps.md)):**
  - *Đứt nguồn:* Không xảy ra (`>50` cụm tình huống tự viết).
  - *Nhờn cảm xúc / lặp khuôn:* Phòng bằng `4` format & *Discovery-first* (không mở bằng đọc định nghĩa khô).
  - *Mất lợi thế bất đối xứng:* Vì AI dễ tạo video đọc câu, lợi thế duy nhất là **thiết kế trải nghiệm thực hành + *Coverage Matrix* + kiểm duyệt sắc thái (`linguistic QA`)**.
  - `TR-1` (giọng/hình AI lộ giả → mất tin): kiểm thử giọng AI song ngữ trước khi làm Pilot (`A41`), ghi nhãn minh bạch (`C5 d`).
  - `TR-2` (chỉ có view không có sub/quay lại): đo `KPI-3` & returning viewers (`A42`) trên Pilot/MVP.
  - `TR-3` (đồ họa/sản xuất quá tải `C3`): giới hạn `1` test giọng + `1` Pilot đo `KPI-7` trước khi mở `MVP 20` cụm (`A43`).
  - `TR-4` (bản quyền): cấm tuyệt đối clip BBC/VOA/SGK (`C1`).
  - `TR-5` (nản sớm trước khi tích lũy đủ thư viện): tách rõ *Publishing Schedule* khỏi *Learning Schedule* 28 ngày (`SL-04` §4).

## 5. Chấm theo Niche-Criteria
*(Áp dụng cho góc chọn **`SL-04`** — Người lớn / Sinh viên mất gốc, `4` format, long-form + `Shorts` bổ trợ; mọi ô ✅ đều có mảng nuôi và `SRC` đi kèm.)*

| Lớp | Tiêu chí | Mức | Mảng | Bằng chứng |
| :--- | :--- | :-: | :--- | :--- |
| 0 | CR-36 An toàn chính sách & không Made for Kids | ✅ | DA-3, DA-8 | Đối tượng người lớn/SV, không hình ảnh/nhân vật trẻ em ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)) |
| 0 | CR-35 Hình không cần dữ liệu khó | ✅ | DA-9 | Đồ họa hội thoại/sắc thái tự dựng bằng `vidkit`, không cần tư liệu hiếm; `CR-22` đo ở De-risk |
| 0 | CR-40 Remake, không copy | ✅ | DA-6, DA-8 | Tình huống & hội thoại tự viết 100%, không dùng BBC/VOA/SGK ([SRC-54](../../../README.md#7-source-register), [SRC-341](../../../README.md#7-source-register)) |
| 0 | CR-42 Trọn nội dung trong một video độc lập | 🟡 | DA-1, DA-4 | Thiết kế độc lập theo *Discovery Order*, nhận định; đo giữ chân thật ở De-risk (`A38`) |
| 0 | CR-41 Owner kiểm chứng được nguồn | 🟡 | DA-6 | Owner đọc hiểu tiếng Anh nhưng không phải bản ngữ; cần *linguistic QA* (`R-44`, `A41`) |
| 1 | CR-31 Cung đúng chủ đề còn trống | 🟡 | DA-1, DA-7 | Khoảng trống kết hợp *Story + Nuance + Recall* (`SRC-544.tsv`), nhưng từ khóa chung có nhiều đối thủ lớn (`H6`) |
| 1 | CR-33 Lợi thế khó sao chép của owner | 🟡 | DA-1, DA-3 | Lợi thế ở kiến trúc thực hành & *Coverage Matrix*, chưa phải chuyên môn bản ngữ độc quyền |
| 1 | CR-30 Chạm một nhu cầu có nguồn | ✅ | DA-2, DA-3 | `ND-2` năng lực giao tiếp thực tế; nhu cầu tìm kiếm lớn ở `SRC-544.tsv` |
| 1 | CR-43 Câu mở trong giây đầu | 🟡 | DA-2, DA-4 | Nhận định: mở bằng tình huống/sắc thái (*Discovery-first*); đo `KPI-1` / `Intro 30s` ở De-risk |
| 1 | CR-32 Nhu cầu kế bên đã chứng minh | ✅ | DA-5, DA-7 | Nhiều video đạt `100k–3,6M` lượt xem trên YouTube VN (`SRC-544.tsv`) |
| 2 | CR-23 Kho nguồn đủ lớn | ✅ | DA-6 | `115` cụm khởi đầu + kho tình huống đời sống/công sở vượt `50+` tập ([SRC-542](../../../README.md#7-source-register)) |
| 2 | CR-34 Quyền của nguồn | ✅ | DA-6 | Cụm câu phổ thông & tình huống tự viết không vướng bản quyền ([SRC-54](../../../README.md#7-source-register)) |
| 2 | CR-38 Doanh thu (RPM) | ❔ | DA-5 | Chưa có nguồn đo RPM mảng học tiếng Anh VN (`R-46`) |
| 2 | CR-39 Lâu bền và giữ chân | 🟡 | DA-4 | Nội dung evergreen nhưng giữ chân qua *Active Recall* & quay lại chưa đo (`A39`, `A42`) |
| 2 | CR-37 Hợp một người, giọng AI | 🟡 | DA-9 | ElevenLabs trong `C2` (`SRC-27`), nhưng ngữ điệu AI tự nhiên cần test thực tế (`A41`) |
| 2 | CR-22 Chi phí hình mỗi video | ❔ | DA-9 | Đo giờ và chi phí trên Pilot 01 ở De-risk (`A43`) |
| 2 | CR-44 Nhịp đăng của loạt thử | 🟡 | DA-6, DA-9 | Chưa đo giờ làm 1 tập dưới trần `C3 = 35 giờ/tuần` chia `4` ngách (`R-42`, `A43`) |
| 2 | CR-24 Khoảng trống tiếng Anh theo mẫu | — | — | `N/A` — kênh dạy tiếng Anh cho khán giả Việt Nam (`Domestic-VN`) |

## 6. Đối chiếu Clarify
| Mã Clarify | Với ngách này | Trạng thái |
| :--- | :--- | :--- |
| P1–P5 | Giải quyết `P2` (có ứng viên rõ góc), `P4` (*Active Recall* & *Discovery-first* giữ người xem), `P5` (kiểm chứng bằng `1` Pilot + `Shorts` thay vì làm cả khóa học). Rủi ro `P1` (RPM Việt Nam thấp, `R-46`) chuyển Plan | Đã trả lời (`DA-1, DA-2, DA-5`) |
| O1–O5, DL1–DL4 | Phục vụ `O1` qua đường `8.000` giờ xem (`SRC-340`), `O2` bằng `vidkit` + *Coverage Matrix*, `O4` trực tiếp qua *Transfer* cuối bài (`AX-7`); `DL1..DL4` mở sau Gate 2 | Đã trả lời / chuyển De-risk |
| G1 | Đề xuất chọn góc `SL-04` (bỏ mũi nhọn THPT SGK); quyết định thuộc owner ở **Gate 2** | Chờ Gate 2 |
| G2, G3, G4, G5, G8 | Chốt tạm cho Discover ở [D-200](../../../Decisions/D-200_amn15-discover-scope-q047.md): người Việt học tiếng Anh (`SL-04`), long-form chính + Shorts bổ trợ, AI song ngữ + `vidkit`, tình huống tự viết (`C1`) | Đã trả lời (xác nhận lại ở Gate 2) |
| G6, G7, G9 | Tiền từ YPP Việt Nam (`G6`, `SRC-114`); giữ chân & quay lại (`G7`) + ngưỡng loạt thử (`G9`) chuyển De-risk / Plan | `TODO → De-risk phase, then Plan phase` |
| C1 | Ví dụ, hội thoại, câu chuyện tự viết `100%`; cấm clip BBC/VOA/SGK ([SRC-54](../../../README.md#7-source-register), `DA-6`) | Đạt |
| C2, C3, C4 | Ngân sách `C2` dùng gói ElevenLabs sẵn có (`D-006`, `SRC-27`). **Căng nhất là `C3` (`35 giờ/tuần` cho `4` ngách, `D-199`)**: đòi hỏi test hẹp (`1` Pilot) hoặc tạm dừng 1 ngách khác nếu vào De-risk (`R-42`) | **Điểm căng cần owner quyết ở Gate 2** |
| C5, C6, C7, C8 | Tránh *Made for Kids* ([SRC-86](../../../README.md#7-source-register)), xử lý *Inauthentic Content* bằng `4` format ([SRC-228](../../../README.md#7-source-register)), khai AI trong mô tả (`C5 d`), không lưu video trong repo (`C6`), owner tại VN (`C8`, `SRC-114`), duyệt mức C (`C7`) | Đạt điều kiện khung (`A40` đo khi xét YPP) |
| A4, A6, A8, A9 | Chuyển kiểm soát sắc thái tiếng Anh (`A41`), thực hành áp dụng (`A38`, `A39`), đăng chéo (`A8`), chuyển đổi giờ xem sang YPP (`A9`, `A42`) sang De-risk | `TODO → De-risk phase` |
| AC1, AC3, AC4, AC5, AC6 | Đo `KPI-1..KPI-7` ở loạt thử (`AC6`), giờ công trong `C3` (`AC3`), bài tập *Transfer* (`AC5`), đà tới `8.000` giờ (`AC1`), quyết định dữ liệu (`AC4`) | `TODO → De-risk phase` |
| R | `6` rủi ro riêng (`R-42..R-47`) ghi vào `Approach §7` | Đã ghi (`§6a2`) |

## 6a. Giả định rủi ro nhất (vào sổ giả định)
*(Xếp theo Impact × Uncertainty; đồng bộ vào `Docs/README.md §6`.)*

| A | Giả định | Kiểm bằng (spike S hoặc KPI) |
| :--- | :--- | :--- |
| A38 | (AMN-15) Người lớn / sinh viên VN xem hết video thực hành *Natural English* (`SL-04`) chứ không chỉ xem video mẹo học hay đọc 100 câu thụ động (`H2`, `H6`, `CR-31`) | `Intro 30s` (`SRC-56`), `KPI-1`, `KPI-2` trên Pilot 01 |
| A39 | (AMN-15) Khoảng chờ *Active Recall* (`2–15s` theo độ khó) trong video dài không làm sụt biểu đồ giữ chân và người xem chịu tự bật câu (`H3`, `CR-39`) | Đường giữ chân tại các mốc Recall & bình luận thực hành của Pilot 01 |
| A40 | (AMN-15) Chuỗi `4` format dùng giọng AI song ngữ vẫn qua xét duyệt *Inauthentic Content* (`SRC-228`, `C5 c`, `R-43`) | Kiểm đối chiếu `CR-7` / `SRC-228` trên bản dựng thử & kết quả xét duyệt YPP |
| A41 | (AMN-15) Giọng AI ElevenLabs kết hợp *linguistic QA* cho ngữ điệu, nối âm và sắc thái tự nhiên đủ thuyết phục người học nhại theo (`CR-37`, `CR-41`, `R-44`) | Spike test âm thanh AI (`S-1` trước dựng Pilot) + phản hồi nghe của owner |
| A42 | (AMN-15) *Learning Coverage Matrix* trên `MVP 20` cụm (`12–16` video) tạo được hành vi quay lại xem chuỗi tập tiếp theo (`Level 2`, `H4`, `A9`) | Tỷ lệ người xem quay lại & CTR màn hình kết / danh sách phát trong loạt thử |
| A43 | (AMN-15) Sản xuất `1` video `AMN-15` + `Shorts` bổ trợ nằm trong phần tải phân bổ bền vững từ `C3 = 35 giờ/tuần` chia cho `4` ngách (`H5`, `CR-22`, `R-42`) | Đo giờ thực tế (`KPI-7`) trên Pilot 01 |

## 6a2. Rủi ro (ghi ở Approach §7)
| R | Rủi ro của ngách | Cách xử lý |
| :--- | :--- | :--- |
| R-42 | (AMN-15) Mở De-risk thứ `4` song song `AMN-8`, `AMN-13`, `AMN-14` làm vỡ quỹ `35 giờ/tuần` (`C3`) | Thử hẹp (`1` spike giọng + `1` Pilot đo `KPI-7`) hoặc tạm dừng 1 ngách ít ưu tiên trước khi mở `MVP 20` cụm (`A43`) |
| R-43 | (AMN-15) Bị YouTube đánh *Inauthentic Content* (`SRC-228`) nếu video bài học/Quiz dùng giọng AI lặp khuôn thiếu khác biệt | Luân phiên `4` format (`Situation / Nuance / Stories / Memory Challenge`), mỗi tập có tình huống mới độc lập (`A40`) |
| R-44 | (AMN-15) Giọng AI thiếu tự nhiên về ngữ điệu/nối âm hoặc kiểm duyệt sắc thái thiếu chuẩn xác làm mất uy tín *Natural English* | Spike test giọng AI (`A41`) + quy trình *linguistic QA* bắt buộc đối chiếu từ điển/ngữ cảnh (`D-200`) |
| R-45 | (AMN-15) Người xem tua qua đoạn *Active Recall* (`H3`) hoặc không quay lại chuỗi bài (`H4`) | Thử nghiệm thời lượng chờ theo độ khó (`2–15s`), câu chuyện lôi cuốn (*Discovery-first*) và đo retention từng đoạn (`A39`, `A42`) |
| R-46 | (AMN-15) RPM mảng học tiếng Anh tiếng Việt thấp (`CR-38 = Unknown`), đạt YPP nhưng doanh thu quảng cáo thấp (`O1`) | Theo dõi RPM thật khi đủ ngưỡng; tính sản phẩm học tập/bổ trợ ở Plan |
| R-47 | (AMN-15) Dùng tư liệu SGK/BBC/VOA (`C1`) hoặc để lọt dấu hiệu nhắm trẻ em dưới `13` tuổi (*Made for Kids*, `SRC-86`) | `100%` hội thoại/tình huống tự viết; đối tượng người lớn/SV, không hình ảnh/nhân vật trẻ em |

## 6b. Discover findings (`AMN-15 DS`)
| ID | Phát hiện | Ảnh hưởng (mã P, O, AC, C, G, A, R) | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Từ vựng THPT *Global Success* (lớp 10–12) đã bị `VietJack`, `OLM`, giáo viên phủ kín; các video từ vựng Unit mới đăng chỉ đạt `25–923` lượt xem | `G1`, `G2`, `CR-31`, `CR-32` (`SL-01` không chọn làm mũi nhọn chính) | `SRC-544.tsv` (`34` dòng truy vấn SGK THPT) |
| DS-2 | Thị trường tiếng Việt cho giao tiếp tự nhiên, phản xạ và truyện song ngữ đạt `100k–3,6M` lượt xem và tách làm `3` nhóm rời nhau (nói mẹo phương pháp, đọc 100 câu thụ động, truyện thiếu *Active Recall*) | `P4`, `O4`, `G1`, `A38`, `CR-31`, `CR-32` | `SRC-544.tsv` (`90` dòng `9` truy vấn giao tiếp/phản xạ/truyện) |
| DS-3 | Chính sách *Made for Kids* xét tổng thể mục đích/hình ảnh/đối tượng dưới `13` tuổi, còn *Inauthentic Content* cho phép series có cấu trúc tương tự nếu giá trị giáo dục từng tập khác biệt; mọi video dài `< 8` phút vẫn tính vào `8.000` giờ YPP 2027 | `C5`, `O1`, `G3`, `R-43`, `R-47`, `A40` | [SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register), [SRC-228](../../../README.md#7-source-register), [SRC-340](../../../README.md#7-source-register), [SRC-57](../../../README.md#7-source-register) |
| DS-4 | Nghiên cứu Kim & Webb (2022) chứng minh nguyên lý *spaced practice* trong học ngoại ngữ nói chung (`48` thí nghiệm, `3.411` người), không chứng minh hiệu quả định dạng video YouTube `AMN-15`; lịch `115` cụm cần kiểm toán bằng *Learning Coverage Matrix* trên quy mô `MVP 20` cụm nếu vào De-risk | `O2`, `O5`, `A39`, `A42`, `R-45` | [SRC-543](../../../README.md#7-source-register), [Series-28-Day-Evaluation](Series-28-Day-Evaluation.md) |
| DS-5 | Tổng công suất `C3 = 35 giờ/tuần` đang chia cho `3` ngách De-risk dở dang (`AMN-8`, `AMN-13`, `AMN-14`); mở De-risk thứ `4` không thể mở ngay chuỗi `12–16` video mà phải đi qua spike giọng + `1` Pilot đo `KPI-7` (hoặc tạm dừng 1 ngách khác) | `C3`, `O2`, `AC3`, `A43`, `R-42` | [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md), [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) |

## 7. Chuyển De-risk
| Câu hỏi | Vì sao không trả lời được ở Discover | Đo bằng |
| :--- | :--- | :--- |
| Giọng AI song ngữ có đủ tự nhiên cho sắc thái/nối âm *Natural English* không? | Phải nghe file âm thanh thử trên kịch bản thật | `A41` (Spike test giọng trước dựng Pilot) |
| Người xem có ở lại qua đoạn chờ *Active Recall* (`2–15s`) và xem hết video thực hành không? | Chỉ thị trường thật mới cho biểu đồ giữ chân | `A38`, `A39`, `KPI-1`, `KPI-2` trên Pilot 01 |
| *Learning Coverage Matrix* trên `MVP 20` cụm có kéo người xem quay lại giữa các tập không? | Cần tối thiểu chuỗi `12–16` video có người xem thật | `A42`, `KPI-3`, returning viewers |
| `1` video long-form `AMN-15` + `Shorts` bổ trợ tốn bao nhiêu giờ trong quỹ `C3`? | Phải bấm giờ sản xuất thực tế | `A43`, `CR-22`, `KPI-7` |

## 8. Conclusion and Gate 2
- **Kết luận:** Không có tiêu chí Lớp 0 nào loại góc **`SL-04`** (người lớn / sinh viên học lại, `4` format *Learning by Entertainment*, `100%` tình huống tự viết). Ngược lại, nhánh THPT SGK (`SL-01`) không đủ khoảng trống để làm mũi nhọn chính (`DS-1`). Biến số chặn lớn nhất là tải công suất `C3 = 35 giờ/tuần` khi đã có `3` ngách De-risk đang mở (`DS-5`).
- **Đề xuất cho owner (Gate 2):**
  - **Phương án A (Khuyến nghị PM — *Gate 2 PASS có điều kiện*):** Duyệt `AMN-15` qua Gate 2 theo góc **`SL-04`** (bỏ mũi nhọn SGK), nhưng **khóa phạm vi De-risk bước 1 chỉ gồm `1` Spike kiểm âm thanh giọng AI (`A41`) + `1` tập Pilot đầu tiên đo `KPI-7` (`A43`)** (chưa mở `MVP 20` cụm `12–16` video nếu chưa rà tải `C3` hoặc tạm dừng 1 ngách ít ưu tiên trong `AMN-8`/`AMN-14`).
  - **Phương án B (*Giữ ở Discover*):** Giữ `AMN-15` ở Discover chờ `AMN-13` hoặc `AMN-14` hoàn tất loạt thử rồi mới mở De-risk.
- **Owner duyệt:** Gate 2 của `AMN-15` (mở De-risk hẹp theo A hay giữ theo B).

## Sources
- **[SRC-544](../../../Evidence/SRC-544.tsv):** Kết quả trang đầu tìm kiếm YouTube Việt Nam (`hl=vi&gl=VN`, `13` truy vấn, `124` dòng, đo `2026-12-02`).
- **[SRC-542](../../../README.md#7-source-register), [SRC-543](../../../README.md#7-source-register), [SRC-27](../../../README.md#7-source-register), [SRC-54](../../../README.md#7-source-register), [SRC-56](../../../README.md#7-source-register), [SRC-57](../../../README.md#7-source-register), [SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register), [SRC-114](../../../README.md#7-source-register), [SRC-228](../../../README.md#7-source-register), [SRC-340](../../../README.md#7-source-register), [SRC-341](../../../README.md#7-source-register):** Các nguồn chính sách YouTube, bản quyền, công cụ và học thuật đã dẫn ở [Docs/README.md §7](../../../README.md#7-source-register).
