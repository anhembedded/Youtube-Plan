# Chỉ mục Khung, Tiêu chí & Nguyên tắc Chính thức cấp Dự án (`Discover/Frameworks/`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-07): Tách bạch chỉ mục chính thức `Frameworks/` khỏi thư mục khảo sát chưa chính thức `Research/` |
| Trạng thái | **Chính thức (Official)** — dùng chung cho mọi ngách trong toàn dự án |
| Cổng (Gate) | [Discover](../Discover.md) (Gate 2) → áp dụng xuyên suốt De-risk, Plan, Implement, Validate |
| Thư mục khảo sát gốc | [`../Research/`](../Research/Data-Quality-Review-2026-11-04.md) (lưu dữ liệu khảo sát thô, đối thủ, các ứng viên và phương án chưa chính thức) |
| Cấp ngách tương ứng | Hồ sơ chính thức của từng ngách nằm tại `Docs/Niches/<niche>/Channel/` (ví dụ: [`AMN-8 Channel/README.md`](../../../../Niches/AMN-8_Museum-Object-Stories/Channel/README.md)) |

## At a glance
| | |
| :--- | :--- |
| Nguyên tắc phân tách toàn dự án | Mọi thư mục `Research/` (dù ở cấp dự án `Discover/Research/` hay cấp ngách `Niches/<niche>/Research/`) chỉ chứa thông tin khảo sát, phân rã vấn đề (`PRB-n`), dữ liệu đo thô và các phương án ứng viên chưa chính thức (`SL-n`, `OPT-x`). Những gì được rút ra thành khung đánh giá, tiêu chí, quy tắc hoặc nguyên tắc chính thức đều phải tách sang thư mục chính thức riêng (`Discover/Frameworks/` ở cấp dự án, hoặc `Niches/<niche>/Channel/` ở cấp ngách), có sổ chỉ mục `README.md`, mang mã định danh cố định (`ID`) và nối ngược về tài liệu `Research/` cùng quyết định `D-nnn` |
| Phạm vi thư mục này | Chứa 7 bộ khung và nguyên tắc chính thức áp dụng cho **mọi ngách** của dự án (tiêu chí chọn ngách, nhu cầu khán giả, chiến lược kiểm chứng bằng video ngắn, tư duy hệ thống, bẫy thất bại, tuân thủ chính sách YouTube, và đề bài đo chi phí hình ảnh) |
| Tiếp theo | Khi một nghiên cứu trong [`../Research/`](../Research/Candidate-Comparison-2026-11.md) sinh ra tiêu chí hoặc nguyên tắc mới dùng chung cho dự án, trợ lý cập nhật vào tệp tương ứng trong `Frameworks/` và đăng ký mã vào bảng §1, §2 dưới đây |

---

## 1. Danh mục Tài liệu Chính thức trong `Discover/Frameworks/`

| Tài liệu chính thức | Mã ID quản lý | Tóm tắt nội dung chính thức | Nguồn `Research/` & Quyết định gốc |
| :--- | :--- | :--- | :--- |
| **[Niche-Criteria.md](Niche-Criteria.md)** | `DA-1`..`DA-10`, `CR-22`..`CR-24`, `CR-30`..`CR-44` | Bộ tiêu chí chọn ngách duy nhất của dự án: 10 mảng bằng chứng bắt buộc (`DA-1`..`DA-10`), 4 lớp sàng lọc (Lớp 0 Cổng, Lớp 1 Phân biệt, Lớp 2 Bền vững, Lớp 3 Phản chứng) và bảng đối chiếu Clarify | [Research/Market-and-Genres](../Research/Market-and-Genres-2026-11-02.md), [Research/Niche-Red-Team](../Research/Niche-Red-Team.md), [Research/Niche-Screening](../Research/Niche-Screening-2026-11.md); [D-011](../../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md), [D-012](../../../../Decisions/D-012_validate-niche-with-short-video-first.md), [D-015](../../../../Decisions/D-015_operating-system-thin-discover-independent-review.md) |
| **[Validation-Strategy.md](Validation-Strategy.md)** | `KPI-1`..`KPI-8` | Chiến lược kiểm chứng ngách bằng loạt video ngắn đăng chéo (YouTube Shorts, TikTok, Facebook Reels) trước khi làm video dài; định nghĩa 8 chỉ số `KPI-1`..`KPI-8` | [Research/Platforms-and-Monetization](../Research/Platforms-and-Monetization-2026-11.md), [Research/Data-Quality-Review](../Research/Data-Quality-Review-2026-11-04.md); [D-012](../../../../Decisions/D-012_validate-niche-with-short-video-first.md) |
| **[Demand-Criteria.md](Demand-Criteria.md)** | `ND-1`..`ND-6` | Sáu nhu cầu tâm lý và xã hội có nguồn kiểm chứng (`ND-1` đến `ND-6`) và phương pháp đo khoảng trống cung trên YouTube (`youtube_search.py`) | [Research/Niche-Screening §2.9](../Research/Niche-Screening-2026-11.md), [Research/Data-Quality-Review](../Research/Data-Quality-Review-2026-11-04.md) (`SRC-105`..`SRC-109`) |
| **[System-Thinking.md](System-Thinking.md)** | `MV-1`..`MV-4`, `PSY-1`..`PSY-6`, `L-1`..`L-5` | Mô hình hệ thống kênh: động cơ các bên liên quan (`MV-1`..`MV-4`), cơ chế tâm lý khán giả đã rà soát lại bằng chứng (`PSY-1`..`PSY-6`), và 5 tiêu chuẩn bài học mang về (`L-1`..`L-5` cho `O4`/`AC5`) | [Research/Competitors-and-Cold-Start](../Research/Competitors-and-Cold-Start.md), [Research/Growth-Signals](../Research/Growth-Signals.md), [Research/Data-Quality-Review](../Research/Data-Quality-Review-2026-11-04.md); [D-011](../../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md) |
| **[YouTube-Policies-Compliance.md](YouTube-Policies-Compliance.md)** | `CR-6`..`CR-9`, `TRF-1`..`TRF-4`, `AST-1`..`AST-4`, `AID-1`..`AID-3`, `LEX-1`..`LEX-6` | Khung tuân thủ chính sách YouTube: chống Reused/Inauthentic Content (`TRF`), chuẩn bản quyền tài nguyên (`AST`), quy tắc khai báo nhãn AI (`AID`) và từ vựng an toàn quảng cáo (`LEX`) | [Research/Strategy-Original-vs-Churn-and-Burn](../Research/Strategy-Original-vs-Churn-and-Burn.md) (`SRC-5`, `SRC-6`, `SRC-8`, `SRC-21`, `SRC-73`); [D-011](../../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md) |
| **[Failure-Traps.md](Failure-Traps.md)** | `TR-1`..`TR-5` | Ba bẫy hệ thống thượng nguồn (cạn nguồn, nhờn cảm xúc, mất lợi thế thông tin) và năm bẫy chết người (`TR-1`..`TR-5`) dùng cho Lớp 3 Phản chứng khi đánh giá ngách | [Research/Competitors-and-Cold-Start](../Research/Competitors-and-Cold-Start.md), [Research/Strategy-Original-vs-Churn-and-Burn](../Research/Strategy-Original-vs-Churn-and-Burn.md) (`SRC-15`) |
| **[CR-22_Visual-Cost-Test.md](CR-22_Visual-Cost-Test.md)** | `CR-22`, `T-B` | Giao thức bài thử dựng 2 phút để đo số giờ và chi phí hình ảnh thật theo loại ngách trước khi cam kết sản xuất | [Research/AI-Tools-Benchmark](../Research/AI-Tools-Benchmark.md), [Research/Niche-Red-Team](../Research/Niche-Red-Team.md); [D-010](../../../../Decisions/D-010_reopen-niche-choice-on-visual-cost.md), [D-011](../../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md) |

---

## 2. Sổ Chỉ mục các Họ Mã ID Chính thức rút ra từ Research (`Discover/Research/` → `Discover/Frameworks/`)

| Họ mã ID | Ý nghĩa chính thức | Định nghĩa tại (`Frameworks/`) | Rút ra từ khảo sát (`Research/`) | Nơi sử dụng hạ nguồn |
| :--- | :--- | :--- | :--- | :--- |
| **`DA-1`..`DA-10`** | 10 mảng bằng chứng bắt buộc của Discover một ngách | [Niche-Criteria §4](Niche-Criteria.md) | [Research/Niche-Screening](../Research/Niche-Screening-2026-11.md), [Research/Candidate-Comparison](../Research/Candidate-Comparison-2026-11.md) | `Docs/Niches/<niche>/Research/Discover.md` của mọi ngách |
| **`CR-22`..`CR-44`** | Tiêu chí chấm và sàng lọc ngách qua 4 lớp | [Niche-Criteria §1](Niche-Criteria.md#1-bốn-lớp) | [Research/Market-and-Genres](../Research/Market-and-Genres-2026-11-02.md), [Research/Niche-Red-Team](../Research/Niche-Red-Team.md) | Gate 2 của mọi ngách, [Candidate-Comparison](../Research/Candidate-Comparison-2026-11.md) |
| **`ND-1`..`ND-6`** | Nhu cầu tâm lý & xã hội có nguồn của người xem | [Demand-Criteria §1](Demand-Criteria.md#1-nhu-cầu-có-nguồn) | [Research/Niche-Screening §2.9](../Research/Niche-Screening-2026-11.md) (`SRC-105`..`SRC-109`) | Chấm `CR-30`, thiết kế chủ đề `TP-n` |
| **`KPI-1`..`KPI-8`** | Chỉ số đo lường thực nghiệm chứng minh ngách đạt | [Validation-Strategy §4](Validation-Strategy.md) | [Research/Platforms-and-Monetization](../Research/Platforms-and-Monetization-2026-11.md), [Research/Growth-Signals](../Research/Growth-Signals.md) | `Results.md` của từng video, Gate 3, Gate 4 (`Plan`), `AC6` |
| **`MV-1`..`MV-4`** | Động cơ và tiêu chí thành công của các bên liên quan | [System-Thinking §2.2](System-Thinking.md) | [Research/Platforms-and-Monetization](../Research/Platforms-and-Monetization-2026-11.md) | Clarify (`P4`, `O4`, `AC5`), nguyên tắc `AX-n` cấp ngách |
| **`PSY-1`..`PSY-6`** | Cơ chế tâm lý khán giả (kèm mức độ bằng chứng đã kiểm) | [System-Thinking §3.4](System-Thinking.md) | [Research/Data-Quality-Review](../Research/Data-Quality-Review-2026-11-04.md) | `DA-2` của từng ngách, nguyên tắc `AX-n` và kịch bản `S-2` |
| **`TR-1`..`TR-5`** | 5 bẫy thất bại của kênh AI kể chuyện | [Failure-Traps §4](Failure-Traps.md) | [Research/Competitors-and-Cold-Start](../Research/Competitors-and-Cold-Start.md), [Research/Strategy-Original-vs-Churn-and-Burn](../Research/Strategy-Original-vs-Churn-and-Burn.md) | Lớp 3 Phản chứng của từng ngách, sổ rủi ro `R-n` |
| **`CR-6`..`CR-9`, `TRF`, `AST`, `AID`, `LEX`** | Tiêu chí và quy chuẩn tuân thủ chính sách nền tảng | [YouTube-Policies-Compliance §2–§6](YouTube-Policies-Compliance.md#2-tiêu-chí-đánh-giá-tuân-thủ-chính-sách-cr-6-đến-cr-9) | [Research/Strategy-Original-vs-Churn-and-Burn](../Research/Strategy-Original-vs-Churn-and-Burn.md) | `Pilot-Brief.md` (`PB-n`), kịch bản `S-2`, kiểm độc lập chính sách |
