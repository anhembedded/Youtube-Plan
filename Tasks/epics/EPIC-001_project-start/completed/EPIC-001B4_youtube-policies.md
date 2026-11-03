# EPIC-001B4 — Discover: Chính sách YouTube, Bản quyền & Quy tắc Khai báo Nhãn AI cho Ngách AMN-1

**Status:** ✅ Done (2026-11-02)
**Risk:** 🟢 — Đã thiết lập hoàn chỉnh Quy chuẩn chuyển hóa 4 lớp, Kỷ luật 3 nguồn tài nguyên sạch, Ma trận nhãn AI và Sổ tay từ khóa an toàn bảo vệ Đô la Xanh
**Size:** M — Nghiên cứu chính sách nền tảng, thiết lập bộ quy chuẩn biên tập chuyển hóa, kiểm toán bản quyền và quy tắc khai báo AI cho AMN-1
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover (Gate 2)
**Depends on:** [EPIC-001B3](EPIC-001B3_ai-tools.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)

### 1.1 Bối cảnh thực tế (Context)
Dự án đã lựa chọn ngách **AMN-1: Extreme Survival & Uncharted Disasters** ([D-002](../../../../Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md)) và định hình bộ công cụ sản xuất tối ưu ([AI-Tools-Benchmark.md](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/AI-Tools-Benchmark.md)). 

Tuy nhiên, đặc thù của ngách `AMN-1` là:
1. Nguồn cốt truyện xuất phát từ các vụ tai nạn có thật tại Trung Quốc được đăng tải trên mạng xã hội (`8264.com`, `Zhihu`, diễn đàn dã ngoại).
2. Hình ảnh trực quan không có sẵn video hiện trường, phải tái hiện bằng AI tạo sinh (Midjourney/Flux) kết hợp ảnh vệ tinh 3D (Google Earth Studio).
3. Thuyết minh sử dụng giọng đọc AI cao cấp (ElevenLabs).
4. Chủ đề đề cập đến ranh giới sinh tử, tai nạn thảm khốc, hạ thân nhiệt, ảo giác và cái chết.

Đây là giao điểm của 4 vùng kiểm soát nghiêm ngặt nhất của YouTube trong giai đoạn 2024–2026: Reused Content, Copyright Strike, Altered/Synthetic Media Disclosure và Advertiser-Friendly Guidelines. Nếu không xây dựng hành lang chính sách rõ ràng trước khi sản xuất Pilot Video (Gate 3), dự án đối mặt với nguy cơ bị từ chối YPP hoặc chết kênh ngay từ đầu.

### 1.2 Bóc tách 4 vấn đề cốt lõi cần giải quyết (The 4 Core Problems — PRB-6 đến PRB-9)
Toàn bộ rào cản chính sách và pháp lý được định danh từ `PRB-6` đến `PRB-9` (tiếp nối `PRB-1` đến `PRB-5` của benchmark công cụ):
1. **PRB-6 (Nguy cơ bị từ chối YPP do Reused & Inauthentic Content):** Thuật toán YouTube quét transcript và audio. Các kênh tóm tắt vụ án hoặc đọc lại tài liệu bằng giọng máy thường bị gắn cờ *"Reused Content"* (nội dung tái sử dụng không có giá trị gia tăng đáng kể) hoặc *"Inauthentic Content"* (SRC-5, R-1). Cần thiết lập ranh giới chuyển hóa sáng tạo (Significant Transformative Value) rõ ràng.
2. **PRB-7 (Bẫy Gậy Bản quyền Hình ảnh Báo chí & Tư liệu Thực địa — Zero Copyright Strike):** Các vụ tai nạn dã ngoại thường có phóng sự ảnh của cơ quan báo chí Trung Quốc hoặc bài đăng của đội cứu hộ. Nếu chủ dự án tải ảnh thực tế chèn vào video, bot bản quyền hoặc agency giữ bản quyền sẽ khiếu nại Copyright Strike (SRC-8, R-2). Kênh bắt buộc phải hoạt động theo nguyên tắc **Zero External Images** (C1).
3. **PRB-8 (Tranh chấp Quy tắc Khai báo Nhãn AI — Synthetic Content Disclosure):** Theo chính sách của YouTube từ tháng 3/2024 (SRC-6), nhà sáng tạo bắt buộc phải khai báo nếu nội dung sử dụng AI tạo sinh có tính chất thực tế (realistic-looking). Nếu không khai báo, kênh có thể bị phạt hoặc đình chỉ; nếu khai báo bừa bãi, video có nguy cơ bị thuật toán dán nhãn cảnh báo gây giảm CTR và AVD. Cần một ma trận quyết định chính xác: khâu nào bắt buộc khai báo, khâu nào không.
4. **PRB-9 (Bẫy Đô la Vàng do Yếu tố Sinh tử & Tử vong — Advertiser-Friendly Guidelines):** Phim tài liệu sinh tồn bắt buộc phải kể về cái chết, sự lạnh cóng, triệu chứng hạ thân nhiệt (*Paradoxical Undressing* - cởi quần áo do ảo giác nhiệt), và sự hoảng loạn. Nếu dùng từ ngữ quá trần trụi hoặc hình ảnh phản cảm, video sẽ bị dán nhãn **Limited Ads (Đô la vàng)** hoặc giới hạn độ tuổi 18+ (SRC-21), phá vỡ mục tiêu doanh thu (O1).

---

## 2. Tiêu chí Đánh giá Lựa chọn Giải pháp (The 4 Evaluation Criteria — CR-6 đến CR-9)
Mọi quy chuẩn biên tập và vận hành phải đáp ứng 4 tiêu chí định danh `CR-6` đến `CR-9`:
1. **CR-6 (Chuẩn mực Chuyển hóa & Tính Nguyên bản — Transformative Rigor):** Kịch bản tiếng Anh viết mới 100%, cấu trúc phân tích 4 lớp (TRF-1 đến TRF-4), tỷ lệ trùng lặp văn bản/transcript với nguồn thô < 5%, đủ điều kiện vượt qua vòng duyệt YPP người thật và máy quét tự động.
2. **CR-7 (Miễn nhiễm Bản quyền Tuyệt đối — Zero Copyright Claims):** 100% tài nguyên xuất hiện trên timeline (AST-1 đến AST-3, loại trừ BLK-1 đến BLK-3) đều có giấy phép thương mại hợp lệ và tuân thủ attribution; số lượng Copyright Strike = 0.
3. **CR-8 (Chuẩn hóa Nhãn AI Hợp lệ — Synthetic Media Compliance):** Tuân thủ 100% quy định khai báo altered/synthetic content của YouTube (SRC-6) theo ma trận AID-1 đến AID-5 mà không làm suy giảm hiệu suất phân phối thuật toán.
4. **CR-9 (Bảo toàn Trạng thái Đô la Xanh — Green Dollar Preservation):** Toàn bộ video trong kênh đạt 100% trạng thái monetized xanh nhờ cẩm nang từ vựng LEX-1 đến LEX-5 và bộ lọc hình ảnh VCR-1/VCR-2, không dính giới hạn 18+ và không bị hạn chế nhà quảng cáo.

---

## 3. Acceptance criteria (Tiêu chí nghiệm thu task)
- [x] **Tiêu chí 1 (Khảo sát đối chiếu chính sách nền tảng):** Khảo sát đầy đủ các văn bản chính sách YouTube chính thức: Reused Content (SRC-5), Copyright (SRC-8), Altered/Synthetic Content (SRC-6) và Advertiser-Friendly Guidelines (SRC-21).
- [x] **Tiêu chí 2 (Bộ Quy chuẩn Biên tập Chuyển hóa 4 Lớp — Transformative Protocol):** Xây dựng quy trình 4 lớp giá trị gia tăng (Tái cấu trúc cốt truyện, Mô phỏng không gian địa lý, Phân tích khoa học sinh tồn, Thiết kế âm thanh tài liệu) chứng minh tính nguyên bản tuyệt đối.
- [x] **Tiêu chí 3 (Quy chế Quản lý Bản quyền Tài nguyên — Asset Compliance Checklist):** Thiết lập quy định ghi nguồn bản đồ Google Earth Studio chuẩn xác, bản quyền hình ảnh Midjourney/Flux thương mại và kho âm thanh bản quyền sạch.
- [x] **Tiêu chí 4 (Ma trận Quyết định Khai báo Nhãn AI — Synthetic Content Matrix):** Xây dựng cây quyết định hướng dẫn chủ dự án khi upload video lên YouTube Studio (tích chọn mục nào, trường hợp nào dán nhãn, trường hợp nào miễn trừ).
- [x] **Tiêu chí 5 (Sổ tay Từ vựng An toàn & Tránh Đô la Vàng — Safe Narrative Lexicon):** Lập bảng chuyển đổi từ khóa nhạy cảm (tử vong, tai nạn, thi thể, ảo giác) sang thuật ngữ khoa học tài liệu được YouTube chấp thuận.
- [x] **Tiêu chí 6 (Tài liệu hóa & Đồng bộ dự án):** Ban hành tài liệu `Docs/Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md`, cập nhật `Discover.md §8`, cập nhật Assumption log và bảo đảm `python .github/scripts/check_docs.py` đạt 0 lỗi.

---

## 4. Approach (Cách tiếp cận triển khai)
1. **Nghiên cứu văn bản chính sách và thực tiễn thực thi (Enforcement Practice):** Không chỉ đọc chữ trên giấy, mà phân tích cơ chế quét thực tế của YouTube (Content ID, Audio Fingerprint, NLP Transcript Analyzer, Computer Vision Video Frame Classifier).
2. **Thiết kế rào chắn tuân thủ (Compliance by Design):** Tích hợp việc tuân thủ chính sách vào ngay quy trình làm kịch bản và dựng phim, chứ không để dựng xong mới lo sửa lỗi.
3. **Phân tích cây quyết định dán nhãn AI:** Bóc tách rõ văn bản hướng dẫn ngày 18/03/2024 của YouTube về Altered or Synthetic Content để xác định ranh giới: Tái hiện cảnh thiên nhiên bão tuyết bằng AI có cần bật nhãn không? Giọng đọc ElevenLabs kể chuyện tài liệu có cần bật nhãn không?

---

## 5. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Tasks/epics/EPIC-001_project-start/completed/EPIC-001B4_youtube-policies.md` | Hồ sơ task theo dõi tiến độ khảo sát chính sách YouTube (Đã hoàn thành) |
| `Docs/Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md` | Tài liệu nghiên cứu chi tiết: quy chuẩn chuyển hóa 4 lớp, checklist bản quyền, ma trận nhãn AI và sổ tay từ khóa an toàn |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Cập nhật §8 phản ánh kết quả khảo sát chính sách YouTube |
| `Docs/README.md` | Cập nhật Document map và trạng thái tiến độ |
| `Tasks/epics/EPIC-001_project-start/TRACKING.md` | Cập nhật trạng thái Gantt và bảng ma trận task |

---

## 6. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Dự kiến |
| :--- | :--- | :--- |
| 1 | Khảo sát đủ 4 chính sách YouTube chính thức | Đạt chuẩn trong YouTube-Policies-Compliance.md §1 & §4 |
| 2 | Quy chuẩn chuyển hóa 4 lớp ngăn chặn triệt để Reused Content | Đạt chuẩn trong YouTube-Policies-Compliance.md §2 |
| 3 | Checklist bản quyền tài nguyên (Google Earth, AI visual, BGM) | Đạt chuẩn trong YouTube-Policies-Compliance.md §3 |
| 4 | Ma trận cây quyết định khai báo nhãn AI Studio | Đạt chuẩn trong YouTube-Policies-Compliance.md §4 |
| 5 | Sổ tay từ khóa an toàn bảo vệ Đô la Xanh | Đạt chuẩn trong YouTube-Policies-Compliance.md §5 |
| 6 | `python .github/scripts/check_docs.py` đạt 0 lỗi | Đạt chuẩn 82/82 file Markdown |

---

## Notes (Ghi chú triển khai)
- Ghi nhận ngày 2026-11-02: Hoàn thành task EPIC-001B4. Đã thiết lập hoàn chỉnh 4 lá chắn pháp lý & chính sách cho ngách AMN-1: Quy chuẩn chuyển hóa 4 lớp, Kỷ luật 3 nguồn tài nguyên sạch (Zero External Images), Ma trận khai báo nhãn AI Studio minh bạch, và Sổ tay từ vựng an toàn bảo vệ Đô la Xanh. Khép lại toàn bộ các bài toán chính sách cho Gate 2 (Discover Phase).
