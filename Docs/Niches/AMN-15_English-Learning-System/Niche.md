# AMN-15 — English Learning System (Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.3 (2026-12-02: chỉnh sửa ứng viên series `SL-04` lên `v0.2` — tách YPP vs mid-roll `SRC-57`, MVP `20` cụm, `4` format đa dạng, giữ nhánh THPT SGK để khảo sát phụ) · 0.2 (2026-12-02) · 0.1 (2026-12-02) |
| Trạng thái | Ứng viên ở **Discover mỏng** ([D-199](../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)); **chờ owner chốt [Q-047](../../README.md#5-open-question-register)** trước khi chạy `EPIC-036A`; chưa vào De-risk, chưa lập kênh, chưa cam kết sản xuất hay xây cơ sở dữ liệu |
| Nối với | [Discover của ngách](Research/Discover.md) · [Nguồn riêng](Sources.md) · [EPIC-036](../../../Tasks/epics/EPIC-036_discover-english-learning-system/README.md) · [Clarify G1, G2, G3](../../Project-Management/Initiation-phase/Clarify/Clarify.md) · [Niche-Criteria](../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |

## At a glance
| | |
| :--- | :--- |
| Ngách & phân cấp giá trị | Hệ thống học tiếng Anh cho người Việt với 4 tầng tách biệt: **Giá trị cốt lõi (`Core Value`)** là *Natural English* (dùng tiếng Anh tự nhiên trong đời thực); **Động cơ học (`Learning Engine`)** là *Spaced Repetition + Active Recall*; **Kênh thu hút (`Acquisition`)** là *Curriculum-based Learning*; **Hạ tầng (`Enabling Infrastructure`)** là `Vocabulary Database + vidkit` (chỉ là công cụ hỗ trợ, chưa cam kết xây dựng ở giai đoạn này). |
| Triết lý giáo dục (giả thuyết) | Người học không chỉ xem video để biết thêm tiếng Anh; mỗi video là một buổi thực hành được thiết kế để họ ghi nhớ, hiểu và sử dụng tiếng Anh tự nhiên hơn (chưa khóa thành quy chuẩn chính thức). |
| Điểm cần kiểm chứng | (1) Phân khúc: ưu tiên khảo sát **người lớn / sinh viên học lại (`SL-04`)**, giữ **THPT bám SGK (`SL-01`)** ở phạm vi phụ (không gộp chung một nội dung); (2) Chính sách *Made for Kids* ([SRC-86](../../README.md#7-source-register), [SRC-95](../../README.md#7-source-register)) và *Inauthentic Content* ([SRC-228](../../README.md#7-source-register)); (3) Mô hình *Learning Coverage Matrix* (`Re-exposure / Recognition / Active Recall / Transfer`, `MVP 20` cụm nếu vào De-risk) và `4` format đa dạng; (4) Tải thực tế + *linguistic QA* so với quỹ `C3 = 35 giờ/tuần` chia cho `4` ngách ([D-199](../../Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)). |
| Cần owner | Trả lời [Q-047](../../README.md#5-open-question-register) để khóa phân khúc ưu tiên, định dạng, giọng đọc và điểm vào trước `EPIC-036A`; xét Gate 2 sau `EPIC-036B`. |
| Tiếp theo | Khảo sát mỏng `EPIC-036A` (ngân sách đề xuất `4–6` giờ, ưu tiên `Mức 0`) sau khi `Q-047` đóng; chưa mở De-risk, chưa lập kênh, chưa xây `Vocabulary Database` hay kế hoạch `30` video. |

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Chưa khảo sát (`TODO → Discover phase`, [EPIC-036A](../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md)). Định hướng cần kiểm chứng: biến từng video thành buổi thực hành chủ động (*Level 1 Within-video Recall* độc lập thứ tự xem + *Level 2 Cross-video Spacing* giữa các bài), tách rạch ròi nhu cầu của **THPT** với **sinh viên / người đi làm học lại** ([Discover §1a–§1c](Research/Discover.md#1a-phân-cấp-giá-trị--triết-lý-giáo-dục)).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Chưa khảo sát (`TODO → Discover phase`). Đã xác minh nguồn chính thức: ngưỡng YPP mới từ `2027-02-01` (`1.000` sub + `8.000` giờ xem hoặc `20 triệu` Shorts trong 90 ngày, [SRC-340](../../README.md#7-source-register) — video dài dưới `8` phút vẫn tính giờ xem), còn `≥ 8` phút chỉ là điều kiện bật quảng cáo giữa video ([SRC-57](../../README.md#7-source-register)). Khảo sát cả `3` dải `4–6`, `8–10` và `12–15` phút + `Shorts` bổ trợ ở `EPIC-036A` (`Mức 0`).

## 3. Nguồn và quyền (DA-6)
Chưa khảo sát (`TODO → Discover phase`). Meta-analysis của **Kim & Webb (2022)** (`48` thí nghiệm, `3.411` người học, [SRC-543](../../README.md#7-source-register)) xác nhận tác động trung bình–lớn của *spaced practice* trong học ngoại ngữ nói chung, nhưng **không chứng minh** hiệu quả triển khai bằng video YouTube của `AMN-15`. Bản quyền sách giáo khoa (*Global Success*) cần kiểm tra riêng nếu dùng hướng thu hút theo chương trình (`Mức 0`).

## 4. Đối thủ (DA-7)
Chưa khảo sát (`TODO → Discover phase`). Bảng `5` video trong [SRC-542](../../README.md#7-source-register) gộp lẫn kênh thương hiệu cá nhân tổng hợp (`The Present Writer`) và tổ chức lớn (`BBC`); cần đo lại trực tiếp trên YouTube Việt Nam cho các truy vấn `Mức 0` ở `EPIC-036A`.

## 5. Chính sách và rủi ro (DA-8)
Chưa khảo sát theo ngách (`TODO → Discover phase`). Đã đối chiếu nguồn chính thức của YouTube:
- **Made for Kids ([SRC-86](../../README.md#7-source-register), [SRC-95](../../README.md#7-source-register)):** YouTube/FTC đánh giá tổng thể mục đích, đối tượng (dưới `13` tuổi, gồm cả *mixed audience*), chủ đề, ngôn ngữ, hình ảnh và cách thể hiện — không chỉ dựa vào nhãn lớp học.
- **Inauthentic Content ([SRC-228](../../README.md#7-source-register)):** Dùng chung khuôn mẫu không mặc nhiên vi phạm nếu từng video có trọng tâm, câu chuyện hoặc giá trị giáo dục khác biệt thực chất thay vì *"cảm giác giống hệt nhau giữa các video"*.

## 6. Sản xuất và chi phí (DA-9)
Chưa khảo sát (`TODO → Discover phase`). Chưa cam kết xây `Vocabulary Database`, ứng dụng học tập hay kế hoạch `30` video; cần kiểm chứng khả năng đảm bảo ngữ điệu tự nhiên (*Natural English*) và tải giờ thực tế (`Mức 1`).

## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Chưa tổng hợp (`TODO → Discover phase`, [EPIC-036B](../../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036B_synthesis.md)). Đã khóa `6` giả thuyết có thể bác bỏ `H1..H6` chia theo cổng kiểm chứng (`Discover` vs `De-risk`) tại [Discover §2a](Research/Discover.md#2a-giả-thuyết-có-thể-bác-bỏ-h1h6).

## 8. Chấm theo Niche-Criteria
Toàn bộ tiêu chí giữ ở trạng thái `❔` (`Unknown`) cho tới khi `EPIC-036A` có bằng chứng ([Discover §5](Research/Discover.md#5-chấm-theo-niche-criteria)).

## 9. Kết luận và bước tiếp
`AMN-15` ở trạng thái **Discover mỏng** (`D-199`). Bước tiếp theo: owner chốt [Q-047](../../README.md#5-open-question-register) → chạy `EPIC-036A` (`4–6` giờ đề xuất, ưu tiên `Mức 0`) → `EPIC-036B` → owner xét Gate 2. Không lập kênh, không mở De-risk, không sản xuất video và không xây `Vocabulary Database` trước Gate 2.
