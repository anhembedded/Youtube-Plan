# EPIC-016K — Hậu kiểm một video trong một đến hai lượt giải mã

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — nhiều bộ lọc in chung một luồng; rủi ro là đọc nhầm số của bộ lọc này thành của bộ lọc kia và một hàng kiểm báo PASS sai
**Size:** M — `media` (bộ đo), cổng đo của `qa`, đối tượng giả trong test
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (đo)

---

## 1. Context and problem

### 1.1 Context
`video-review` (và bước 4 của `video-make`) hỏi tệp video năm câu: độ lớn âm, khoảng lặng, độ sáng từng khung, khung đen, khung đứng. `FfmpegMeter` chạy một lượt ffmpeg cho mỗi câu, mỗi lượt giải mã lại cả tệp: 16,1 s cho một video 23,4 s trên máy đo. D-116 đã định gộp các bộ lọc vào một lượt; EPIC-014B mới bỏ được lượt đo lặp. Với video dài 8 đến 15 phút (D-114), thời gian này tăng theo độ dài.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-17`; `modules/qa.md`, `modules/media.md`; task EPIC-014B (phép thử một lượt cho tờ ghép đã chậm hơn).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-17 | Hậu kiểm giải mã cả tệp một lần cho mỗi câu hỏi | Cổng đo có năm phương thức rời, mỗi phương thức tự chạy ffmpeg | C3, O2 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-4 | Tốc độ được đo | Số lượt ffmpeg cho các hàng kiểm: từ 5 về 1 hoặc 2; thời gian `video-review --no-sheets` trên video mốc: hôm nay 16,1 s, chỉ tiêu e.g. còn một nửa | PRB-17 |
| CR-2 | Kết quả không đổi | Bảng hậu kiểm của video mốc và của `VP-001_en` bằng hệt trước, từng hàng, từng số | PRB-17 |
| CR-6 | Chạy với mọi ffmpeg đang dùng | Đọc đúng đầu ra của ffmpeg 6.1 (máy đám mây) và của bản trên máy owner | PRB-17 |

## 3. Acceptance criteria
- [ ] 1. Các số đo của một tệp đến từ tối đa hai lượt ffmpeg (một chuỗi bộ lọc hình, một chuỗi bộ lọc tiếng, hoặc cả hai trong một lượt); test mô-đun đếm số lượt bằng một bộ chạy lệnh giả. (CR-4; C3)
- [ ] 2. Cổng đo của `qa` có một lời gọi "đo tất cả" trả về một kiểu giá trị; các nơi gọi dùng nó; đối tượng giả trong `tests/fakes/` cập nhật. (CR-4; AC3)
- [ ] 3. Bảng hậu kiểm của video mốc và của một bản dựng `VP-001_en` bằng hệt trước và sau, từng hàng. (CR-2; O2)
- [ ] 4. Việc đọc đầu ra chắc chắn: dòng của từng bộ lọc được phân biệt khi chung một luồng; test mô-đun dùng đầu ra đã ghi lại của ffmpeg 6.1 và của bản ffmpeg trên máy owner. (CR-6)
- [ ] 5. Thời gian `video-review` trước và sau được đo bằng lệnh của EPIC-016A và ghi vào trang số đo; tờ ghép giữ cách lấy khung song song hiện nay trừ khi số đo trên một video dài từ 8 phút cho thấy cách khác nhanh hơn (đo khi có video dài; trước đó ghi Not done). (CR-4; C3)
- [ ] 6. Bốn tầng test và `check_docs.py` xanh; `modules/qa.md`, `modules/media.md` cập nhật; rà soát độc lập (D-070). (CR-2)

## 4. Approach
- **OPT-A (đề nghị):** hai lượt: một lượt hình (`blackdetect`, `freezedetect`, `signalstats` nối tiếp) và một lượt tiếng (`ebur128`, `silencedetect`); mỗi lượt chỉ giải mã một loại luồng.
- **OPT-B:** một lượt cho cả hình và tiếng. Ít tiến trình nhất, nhưng đầu ra trộn nhiều hơn và khó đọc đúng hơn.
- **OPT-C:** giữ năm lượt, chạy song song. Không giảm tổng công giải mã, tranh nhân với nhau.

Chọn giữa A và B bằng số đo; điều kiện là tiêu chí 3.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `qa/models/`, `qa/impl/meter_video_checks.py` | Lời gọi đo tất cả và kiểu kết quả |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py` | Gộp lượt, đọc đầu ra theo bộ lọc |
| `tools/vidkit/tests/fakes/`, `tests/module/media/`, `tests/integration/` | Đối tượng giả, đầu ra ghi lại, test tích hợp |
| `tools/vidkit/docs/modules/qa.md`, `modules/media.md`, trang số đo | Thiết kế và số đo |

## 6. Verification
So bảng hậu kiểm trước và sau trên hai video; đếm số lượt ffmpeg; đo thời gian bằng lệnh của EPIC-016A; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
Chưa làm.
