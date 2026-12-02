# Discover — AMN-15 English Learning System (epic theo dõi: EPIC-036)

| Field | Value |
| :--- | :--- |
| Version | 0.3 (2026-12-02: chỉnh sửa `SL-04` lên `v0.2` — tách YPP vs mid-roll `SRC-57`, MVP `20` cụm + *Coverage Matrix*, `4` format & sắc thái, giữ `SL-01` THPT SGK là hướng khảo sát phụ) · 0.2 (2026-12-02) · 0.1 (2026-12-02) |
| Độ dày | Mỏng (mặc định, [D-015](../../../Decisions/D-015_operating-system-thin-discover-independent-review.md)): ưu tiên bằng chứng ảnh hưởng trực tiếp tới Gate 2 (`Mức 0`) |
| Time-box | Đề xuất ban đầu `4–6` giờ làm việc (ngân sách đề xuất, chưa phải ước tính chi tiết từ nội dung `EPIC-036A`) sau khi chốt [Q-047](../../../README.md#5-open-question-register) |
| Status | **Khởi tạo — chờ owner trả lời [Q-047](../../../README.md#5-open-question-register) để chạy `EPIC-036A`** (chưa mở De-risk, chưa sản xuất video, chưa xây `Vocabulary Database`) |
| Inputs | [SRC-542](../../../README.md#7-source-register), [SRC-543](../../../README.md#7-source-register), [SRC-57](../../../README.md#7-source-register), [SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register), [SRC-228](../../../README.md#7-source-register), [SRC-340](../../../README.md#7-source-register), [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md), [Clarify](../../../Project-Management/Initiation-phase/Clarify/Clarify.md), [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |
| Next step | Owner chốt [Q-047](../../../README.md#5-open-question-register) → chạy [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md) (`Mức 0` trước) → [EPIC-036B](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md) → owner duyệt Gate 2 |

**Câu hỏi nghiên cứu:** *Ở một phân khúc người học Việt Nam cụ thể (ưu tiên đề xuất: THPT), mô hình thực hành Natural English kết hợp Active Recall / Cross-video Spacing có chỗ đứng khả thi trước đối thủ hiện hữu, quy định YouTube (`Made for Kids`, `Inauthentic Content`, YPP 2027) và quỹ `35 giờ/tuần` chia `4` ngách (`C3`, [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)) không?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | Chưa khảo sát; đang chờ owner chốt phân khúc & phạm vi [Q-047](../../../README.md#5-open-question-register) trước khi đo thực địa. |
| Giả thuyết giá trị | *Natural English* là giá trị cốt lõi; *Spaced Repetition + Active Recall* (Level 1–2) là động cơ học; *Curriculum* chỉ là kênh thu hút; `Vocabulary Database + vidkit` chỉ là hạ tầng hỗ trợ (chưa cam kết xây dựng). |
| Rủi ro & phản chứng chính | `H1`, `H2`, `H6` kiểm sơ bộ ở Discover (cầu SGK/Unit, nhu cầu *Natural English* vs chỉ cần đáp án, đối thủ sẵn có); `H3`, `H4`, `H5` chuyển kiểm chứng thật ở De-risk; ranh giới *Made for Kids* ([SRC-86](../../../README.md#7-source-register)) và *Inauthentic Content* ([SRC-228](../../../README.md#7-source-register)). |
| Chuyển De-risk | Các giả thuyết hành vi người học (`H3` Active Recall, `H4` quay lại ôn tập, `H5` chi phí sản xuất & kiểm duyệt ngôn ngữ). |
| Giới hạn | Điểm số (`8,5/10`…) và bảng 5 video trong [SRC-542](../../../README.md#7-source-register) không dùng làm Fact. Nghiên cứu **Kim & Webb (2022)** ([SRC-543](../../../README.md#7-source-register)) xác nhận nguyên lý *spaced practice* trong học ngoại ngữ nói chung, **không** chứng minh hiệu quả định dạng video YouTube của `AMN-15`. |

## 1. Context
Owner mở ngách `AMN-15` vào Discover mỏng và nâng trần số ngách active lên `4` ([D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)) dựa trên bản đề xuất đầu vào ([SRC-542](../../../README.md#7-source-register)). Bản `v0.2` phân tách rõ cấu trúc giá trị sản phẩm, triết lý giáo dục, 3 cấp độ triển khai *Spaced Repetition*, các phân khúc người học, giả thuyết bác bỏ `H1..H6` và thứ tự ưu tiên khảo sát `Mức 0..2` để giữ đúng tinh thần Discover mỏng — không xây `Vocabulary Database`, ứng dụng học tập hay kế hoạch `30` video trước Gate 2.

### 1a. Phân cấp giá trị & Triết lý giáo dục
Bốn tầng vai trò tách biệt (không xếp ngang hàng; giá trị khán giả không bị hy sinh để ép theo công cụ):

| Tầng | Thành phần | Vai trò với `AMN-15` |
| :--- | :--- | :--- |
| **Core Value** (Giá trị mang lại) | *Natural English* | Học cách chọn từ, cụm từ và diễn đạt tự nhiên trong đời thực; vẫn có lý do tồn tại nếu không bám SGK. |
| **Learning Engine** (Phương pháp) | *Spaced Repetition + Active Recall* | Giúp người học tự gợi nhớ và vận dụng kiến thức qua từng phiên học. |
| **Acquisition** (Thu hút) | *Curriculum-based Learning* | Điểm đầu vào tiếp cận nhu cầu tìm kiếm sẵn có theo chương trình học. |
| **Enabling Infrastructure** (Hạ tầng) | `Vocabulary Database + vidkit` | Công cụ hỗ trợ sản xuất; **chưa cam kết xây dựng** ở giai đoạn Discover. |

**Triết lý giáo dục đề xuất (giả thuyết cần kiểm chứng, chưa phải quy chuẩn chính thức):** *"Người học không chỉ xem video để biết thêm tiếng Anh. Mỗi video là một buổi thực hành được thiết kế để họ có thể ghi nhớ, hiểu và sử dụng tiếng Anh tự nhiên hơn."*

| Kênh học từ vựng thông thường | `AMN-15` hướng tới |
| :--- | :--- |
| Cung cấp kiến thức; người xem nghe và chép | Thiết kế trải nghiệm thực hành; người xem chủ động suy nghĩ |
| Học nghĩa từ đơn lẻ; lặp lại nguyên câu mẫu | Học cách dùng tự nhiên; gợi nhớ trong ngữ cảnh mới |
| Xem xong từng video rời rạc; đo bằng số từ đã xem | Tiến bộ qua chuỗi video; đo bằng khả năng nhớ và vận dụng |

### 1b. Ba cấp độ triển khai Spaced Repetition
| Cấp độ | Cơ chế | Trạng thái phạm vi |
| :--- | :--- | :--- |
| **Level 1 — Within-video Recall** | Từ xuất hiện nhiều lần trong **cùng một video** qua các nhiệm vụ gợi nhớ khác nhau; độc lập thứ tự xem | Trọng tâm kiểm chứng ở De-risk (`H3`) |
| **Level 2 — Cross-video Spacing** | Từ đã học tái xuất hiện tự nhiên trong bài học, hội thoại, truyện ngắn tiếp theo | Giả thuyết kiểm chứng ở De-risk (`H4`) |
| **Level 3 — Personalized Spaced Repetition** | Lịch ôn tập cá nhân hóa theo trạng thái quên/nhớ của từng người | **Ngoài phạm vi ban đầu** (không xây app/nền tảng ở giai đoạn này) |

### 1c. Phân khúc người học mục tiêu (cần chốt ở Q-047)
Không mặc định gộp học sinh phổ thông và người lớn học lại chung một loại nội dung:

| Phân khúc | Nhu cầu chính | Lợi thế | Hạn chế & Rủi ro |
| :--- | :--- | :--- | :--- |
| **Tiểu học** | Từ vựng theo bài học | Nhu cầu lặp lại hằng năm | Rủi ro cao *Made for Kids* ([SRC-86](../../../README.md#7-source-register)), thiết kế bài học khác hẳn |
| **THCS** | Từ vựng, bài kiểm tra | Lượng tìm kiếm theo Unit | Một phần đối tượng dưới `13` tuổi (rủi ro *mixed audience* [SRC-86](../../../README.md#7-source-register)) |
| **THPT (Đề xuất ưu tiên)** | Thi cử, từ vựng, giao tiếp | Giao điểm SGK + tiếng Anh thực tế; tự học chủ động trên YouTube | Cạnh tranh cao với các kênh luyện thi |
| **Sinh viên** | Giao tiếp, lấy lại gốc | Hợp góc *Natural English* | Ít phụ thuộc sách giáo khoa |
| **Người đi làm** | Giao tiếp thực tế | Tiềm năng sản phẩm trả phí dài hạn | Cạnh tranh với nhiều thương hiệu lớn |

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nếu nội dung nhắm tới khán giả dưới `13` tuổi hoặc bị phân loại *mixed audience*, video rơi vào **Made for Kids** | YouTube/FTC xét tổng thể mục đích, chủ đề, ngôn ngữ, hình ảnh, không chỉ nhãn lớp học ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)) | CR-36, C5, O1 |
| PRB-2 | Sinh nhiều video từ cùng một khuôn bài học/quiz làm nội dung *"cảm giác giống hệt nhau giữa các video"* (*Inauthentic Content*) | Dùng template không sai nếu mỗi video có giá trị giáo dục thực chất và trọng tâm riêng ([SRC-228](../../../README.md#7-source-register)), nhưng lạm dụng sẽ vi phạm `C5 c` | C5, R-17, AC1 |
| PRB-3 | YouTube không xếp lịch ôn tập cá nhân hóa như Anki; video phụ thuộc bài trước làm người xem mới thoát sớm | Người xem đến rải rác qua Tìm kiếm/Đề xuất; *Level 3* ngoài phạm vi nên phải tựa vào *Level 1* độc lập và *Level 2* | CR-42, CR-39, O5 |
| PRB-4 | Tải sản xuất bài học thiết kế công phu và kiểm duyệt ngôn ngữ có nguy cơ vượt phần công suất trong quỹ `35 giờ/tuần` chia cho `4` ngách | Đã mở `3` ngách khác ở De-risk ([D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)) | C3, CR-37, CR-44, R-18 |
| PRB-5 | Bằng chứng đầu vào ([SRC-542](../../../README.md#7-source-register)) trộn kênh cá nhân lớn (`The Present Writer`) với tổ chức (`BBC`), và gộp nhiều phân khúc khác nhau | Thiên lệch người sống sót; chưa rõ người học mục tiêu cần *Natural English* hay chỉ cần đáp án/mẹo thi | CR-31, CR-32, CR-33 |
| PRB-6 | Dạy *Natural English* bằng giọng AI dễ mất uy tín nếu ngữ điệu hội thoại thiếu tự nhiên hoặc chọn cụm từ sai ngữ cảnh | Ngữ điệu thực tế là cốt lõi của lời hứa giá trị nhưng khó kiểm soát bằng giọng tổng hợp và người không phải bản ngữ | CR-37, CR-41, C1 |

### 2a. Giả thuyết có thể bác bỏ (`H1..H6`)
| Mã | Giả thuyết | Tín hiệu phản chứng | Cổng kiểm chứng |
| :--- | :--- | :--- | :--- |
| **H1 — Curriculum Search** | Nhu cầu tìm từ vựng theo chương trình đủ lớn và còn khoảng trống | Lượng tìm kiếm theo Unit quá thấp hoặc đối thủ đã phủ kín dày đặc | **Discover** (`EPIC-036A`, `Mức 0`) |
| **H2 — Natural English** | Người học mục tiêu quan tâm cách dùng tự nhiên ngoài điểm số | Người xem ở phân khúc chọn chủ yếu chỉ tìm đáp án và mẹo làm bài thi | **Discover** (`EPIC-036A`, `Mức 0`) |
| **H3 — Active Recall** | Người xem chịu dừng lại tự trả lời trong bài tập *Level 1* | Tỷ lệ rời bỏ tăng mạnh ngay tại các đoạn chờ gợi nhớ | **De-risk** (nếu qua Gate 2) |
| **H4 — Learning Continuity** | Người xem quay lại xem tiếp chuỗi bài học (*Level 2*) | Tỷ lệ xem lặp / chuyển tiếp gần bằng không, chỉ xem đơn lẻ | **De-risk** (nếu qua Gate 2) |
| **H5 — Production Economics** | Chi phí giờ công thiết kế bài học & kiểm duyệt ngôn ngữ nằm trong `C3` | Giờ làm một video vượt phần công suất bền vững của ngách | **De-risk** (nếu qua Gate 2) |
| **H6 — Competitive Advantage** | Có khoảng trống trải nghiệm thực hành khác với đối thủ hiện có | Đối thủ đã làm cùng trải nghiệm thực hành với chất lượng vượt trội | **Discover** (`EPIC-036A`, `Mức 0`) |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| **SL-01** | **Hướng phụ (`Q-047`): Học sinh THPT (SGK + thực tế)** — kết nối từ vựng/ngữ cảnh chương trình THPT (`Acquisition`) với *Natural English* (`Core Value`) & *Level 1–2 Recall* | Giữ ở phạm vi khảo sát phụ trong `EPIC-036A` để kiểm chứng cầu tìm kiếm SGK và ranh giới bản quyền trước khi loại hay giữ ([SRC-86](../../../README.md#7-source-register)). |
| SL-02 | **Sinh viên / Người đi làm học lại** — *Natural English* + *Real English* + *Active Recall* (tổng quát, không bám SGK) | Hợp *Core Value*, không vướng bản quyền SGK; dễ kết hợp định hướng giải trí kết hợp học tập. |
| SL-03 | **Bám SGK Tiểu học / THCS (`lớp 5–6` trở lên)** theo bản gốc [SRC-542](../../../README.md#7-source-register) | Rủi ro cao *Made for Kids* / *mixed audience* ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)) và tách biệt thiết kế nội dung so với người lớn. |
| **SL-04** | **Ứng viên series chính đề xuất (`Q-047`): Series giao tiếp tự nhiên (MVP `20` cụm nếu vào De-risk; `4` format *Situation / Nuance / Story / Memory Challenge*)** | Thiết kế `v0.2` tại [Series-28-Day-Evaluation](Series-28-Day-Evaluation.md): chỉ là **một ứng viên series** trong `AMN-15`, khảo sát cả `3` dải thời lượng (`4–6`, `8–10`, `12–15` phút) + Shorts bổ trợ, tách `4` loại lịch và *Learning Coverage Matrix*. |

## 4. Evidence areas
**Thứ tự ưu tiên trong `EPIC-036A` (`4–6` giờ đề xuất):** tập trung **`Mức 0`** trước (ai là khán giả cụ thể; họ đang học tiếng Anh trên YouTube thế nào; đối thủ thiếu gì; `AMN-15` khác biệt ở đâu; trở ngại chính sách/bản quyền); tiếp đến **`Mức 1`** (đảm bảo chất lượng *Natural English*, định dạng hợp nguồn lực); **`Mức 2`** (RPM, mở rộng sản phẩm bổ trợ dài hạn) chỉ ghi nhận tín hiệu cơ bản.

### DA-1 Định vị và góc
Chưa làm (`Mức 0`) — chờ [Q-047](../../../README.md#5-open-question-register) và [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md).

### DA-2 Tâm lý khán giả
Chưa làm (`Mức 0`) — chờ [Q-047](../../../README.md#5-open-question-register) và [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md).

### DA-3 Xã hội và văn hóa
Chưa làm (`Mức 0`) — chờ [Q-047](../../../README.md#5-open-question-register) và [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md).

### DA-4 Hành vi trên nền tảng
Chưa làm (`Mức 0`/`Mức 1`) — chờ [Q-047](../../../README.md#5-open-question-register) và [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md).

### DA-5 Thị trường
Chưa làm (`Mức 0`/`Mức 2`) — đã có mốc YPP 2027 ([SRC-340](../../../README.md#7-source-register): video dài `< 8` phút vẫn tính giờ xem hợp lệ) và mốc mid-roll `≥ 8` phút ([SRC-57](../../../README.md#7-source-register)); RPM giáo dục VN giữ `Chưa đo` (`EPIC-036A`).

### DA-6 Nguồn và quyền
Chưa làm (`Mức 0`/`Mức 1`) — đã có [SRC-543](../../../README.md#7-source-register) (Kim & Webb 2022 về *spaced practice* nói chung, không chứng minh hiệu quả video YouTube); cần kiểm tra riêng bản quyền *Global Success* nếu giữ nhánh SGK.

### DA-7 Đối thủ
Chưa làm (`Mức 0`) — kiểm chứng `H1`, `H2`, `H6` trên YouTube VN ở [EPIC-036A](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md).

### DA-8 Chính sách và rủi ro
Chưa làm (`Mức 0`) — đã đối chiếu khung chính thức *Made for Kids* ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)) và *Inauthentic Content* ([SRC-228](../../../README.md#7-source-register)); đánh giá cụ thể theo phân khúc chốt ở `Q-047`.

### DA-9 Sản xuất và chi phí
Chưa làm (`Mức 1`) — kiểm định tính tự nhiên giọng nói và tải giờ (`H5` sơ bộ) sau khi chốt `Q-047`.

### DA-10 Hệ thống và phản chứng
Chưa làm — tổng hợp ở [EPIC-036B](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md).

## 5. Chấm theo Niche-Criteria
Toàn bộ giữ ở trạng thái `❔` (`Unknown`) cho tới khi `EPIC-036A` thu thập đủ bằng chứng.

| Lớp | Tiêu chí | Mức | Mảng | Bằng chứng |
| :--- | :--- | :-: | :--- | :--- |
| 0 | CR-36 An toàn chính sách & không Made for Kids | ❔ | DA-3, DA-8 | Khung [SRC-86](../../../README.md#7-source-register), [SRC-228](../../../README.md#7-source-register); chờ chốt phân khúc `Q-047` |
| 0 | CR-35 Hình không cần dữ liệu khó | ❔ | DA-9 | Chưa đo (`EPIC-036A`) |
| 0 | CR-40 Remake, không copy | ❔ | DA-6, DA-8 | Chưa đo bản quyền SGK (`EPIC-036A`) |
| 0 | CR-42 Trọn nội dung trong một video độc lập | ❔ | DA-1, DA-4 | Chưa đo (`EPIC-036A`) |
| 0 | CR-41 Owner kiểm chứng được nguồn | ❔ | DA-6 | Chưa đo (`EPIC-036A`) |
| 1 | CR-31 Cung đúng chủ đề còn trống | ❔ | DA-1, DA-7 | Chưa đo (`EPIC-036A`) |
| 1 | CR-33 Lợi thế khó sao chép của owner | ❔ | DA-1, DA-3 | Chưa đo (`EPIC-036A`) |
| 1 | CR-30 Chạm một nhu cầu có nguồn | ❔ | DA-2, DA-3 | Chưa đo (`EPIC-036A`) |
| 1 | CR-43 Câu mở trong giây đầu | ❔ | DA-2, DA-4 | Chưa đo (`EPIC-036A`) |
| 1 | CR-32 Nhu cầu kế bên đã chứng minh | ❔ | DA-5, DA-7 | Chưa đo (`EPIC-036A`) |
| 2 | CR-23 Kho nguồn đủ lớn | ❔ | DA-6 | Chưa đo (`EPIC-036A`) |
| 2 | CR-34 Quyền của nguồn | ❔ | DA-6 | Chưa đo (`EPIC-036A`) |
| 2 | CR-38 Doanh thu (RPM) | ❔ | DA-5 | Chưa đo (`Mức 2`, `EPIC-036A`) |
| 2 | CR-39 Lâu bền và giữ chân | ❔ | DA-4 | Chưa đo (`EPIC-036A`) |
| 2 | CR-37 Hợp một người, giọng AI | ❔ | DA-9 | Chưa đo (`EPIC-036A`) |
| 2 | CR-22 Chi phí hình mỗi video | ❔ | DA-9 | Chưa đo (`EPIC-036A`) |
| 2 | CR-44 Nhịp đăng của loạt thử | ❔ | DA-6, DA-9 | Chưa đo (`EPIC-036A`) |

## 6. Đối chiếu Clarify
| Mã Clarify | Với ngách này | Trạng thái |
| :--- | :--- | :--- |
| P1–P5 | Khả năng tạo thu nhập (`P1`), chọn ngách (`P2`), giữ người xem quay lại (`P4`) và cần bằng chứng sớm (`P5`): kiểm ở `DA-1`, `DA-2`, `DA-5` | `TODO → Discover phase` (`EPIC-036A/B`) |
| O1–O5, DL1–DL4 | Góp vào đường bật kiếm tiền (`O1`) và quy trình lặp lại (`O2`); phần áp dụng (`O4`) gắn trực tiếp với triết lý thực hành *Active Recall* | `TODO → Discover phase` (`EPIC-036A/B`) |
| G1 | Quyết định mở `AMN-15` ở [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md); quyết định vào De-risk chờ Gate 2 | Chờ Gate 2 |
| G2, G3, G4, G5, G8 | Phân khúc người học Việt Nam, định dạng (`16:9` + Shorts phễu vs Shorts-first), giọng đọc và nguồn ngữ liệu | Chờ [Q-047](../../../README.md#5-open-question-register) & `EPIC-036A` |
| G6, G7, G9 | Kiếm tiền YouTube Việt Nam (`G6`, `C8`) và tín hiệu giữ chân/ngưỡng loạt thử | `TODO → Discover phase, then De-risk phase` |
| C1 | Ví dụ, hội thoại và minh họa phải tự viết 100%; cần kiểm tra riêng giới hạn pháp lý khi tham chiếu tên chương trình/Unit sách giáo khoa | `TODO → Discover phase` (`DA-6`, `Mức 0`) |
| C2, C3, C4 | Ngân sách (`C2`) chưa đặt; tổng công suất `4` ngách là `35 giờ/tuần` (`C3`, `D-170`, `D-199`), ưu tiên Discover gọn (`4–6` giờ đề xuất) | `TODO → Discover phase` (`DA-9`, `EPIC-036B`) |
| C5, C6, C7, C8 | Kiểm kỹ *Made for Kids* ([SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register)), *Inauthentic Content* ([SRC-228](../../../README.md#7-source-register)), khai báo AI (`C5 d`), không lưu video trong repo (`C6`), owner tại Việt Nam (`C8`), duyệt mức C (`C7`) | `TODO → Discover phase` (`DA-8`, `Mức 0`) |
| A4, A6, A8, A9 | Kiểm soát độ tự nhiên/chính xác tiếng Anh (`A4`), giá trị thực hành (`A6`), đăng chéo (`A8`), đường từ lượt xem sang bật kiếm tiền (`A9`) | `TODO → Discover phase, then De-risk phase` |
| AC1, AC3, AC4, AC5, AC6 | Đường tới YPP 2027 ([SRC-340](../../../README.md#7-source-register)), quy trình lặp lại (`AC3`), đủ quyết định (`AC4`), thực hành áp dụng (`AC5`), loạt thử (`AC6`) | `TODO → Discover phase, then De-risk phase` |
| R | Rủi ro riêng của `AMN-15` ghi vào `Approach §7` khi hoàn tất `EPIC-036B` | Chờ `EPIC-036B` |

## 6a. Giả định rủi ro nhất (vào sổ giả định)
Chưa lập — hoàn tất tại [EPIC-036B](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md) sau khi `EPIC-036A` thu thập bằng chứng.

## 6a2. Rủi ro (ghi ở Approach §7)
Chưa lập — hoàn tất tại [EPIC-036B](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md).

## 6b. Discover findings (AMN-15 DS)
Chưa lập — hoàn tất tại [EPIC-036B](../../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md).

## 7. Chuyển De-risk
Các giả thuyết hành vi sản phẩm không giải được bằng bàn giấy: `H3` (*Within-video Recall*), `H4` (*Cross-video Spacing*), và `H5` (chi phí sản xuất & kiểm duyệt ngôn ngữ thực tế); chi tiết chốt sau `EPIC-036A` và `EPIC-036B`.

## 8. Conclusion and Gate 2
- **Kết luận:** Chưa đủ dữ liệu; mới ở khung Discover mỏng `v0.2` theo [D-199](../../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md).
- **Đề xuất cho owner:** Trả lời [Q-047](../../../README.md#5-open-question-register) để mở khóa `EPIC-036A`.
- **Owner duyệt:** Gate 2 của `AMN-15` (sau khi xong `EPIC-036B`).

## Sources
- **[SRC-86](../../../README.md#7-source-register), [SRC-95](../../../README.md#7-source-register):** YouTube Help về *Made for Kids* (đánh giá tổng thể mục đích, đối tượng dưới 13 tuổi, *mixed audience*, chủ đề, hình ảnh, ngôn ngữ) và tác động hạn chế tính năng/quảng cáo cá nhân hóa.
- **[SRC-228](../../../README.md#7-source-register):** YouTube Help về *Inauthentic Content* (khuôn mẫu không mặc nhiên vi phạm nếu mỗi video có trọng tâm, câu chuyện hoặc giá trị giáo dục khác biệt rõ rệt).
- **[SRC-340](../../../README.md#7-source-register), [SRC-57](../../../README.md#7-source-register):** YouTube Help về ngưỡng YPP áp dụng từ `2027-02-01` (`1.000` sub + `8.000` giờ xem trong 365 ngày hoặc `20 triệu` Shorts trong 90 ngày; video dài dưới `8` phút vẫn tính giờ xem) và điều kiện mid-roll (`≥ 8` phút khi đã bật kiếm tiền).
- **[SRC-542](../../../README.md#7-source-register):** Lệnh mở ngách 15, tăng trần WIP `+1` và bản đề xuất đầu vào do owner cung cấp (2026-12-02; điểm số và bảng đối thủ chưa kiểm chứng).
- **[SRC-543](../../../README.md#7-source-register):** Kim, S. K., & Webb, S. (2022), *"The Effects of Spaced Practice on Second Language Learning: A Meta-Analysis"*, *Language Learning* (`48` thí nghiệm, `3.411` người học, Hedges' `g = 0.81`).
