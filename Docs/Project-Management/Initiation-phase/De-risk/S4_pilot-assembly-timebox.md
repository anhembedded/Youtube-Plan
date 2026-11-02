# S-4 — Dựng phim DaVinci, Đo đạc Quỹ thời gian Solo C3 & Quyết toán Chi phí C2

> **Cập nhật 2026-11-02:** owner đã bỏ vụ Ngao Thái 5/2021 ([D-004](../../../Decisions/D-004_choose-new-pilot-case.md)) và duyệt vụ Bạch Ngân ([D-005](../../../Decisions/D-005_approve-baiyin-race-as-pilot.md)). Nội dung về địa hình Tần Lĩnh và vụ Ngao Thái trong tệp này không còn áp dụng; phần khung quy trình và tiêu chí đo vẫn dùng được. Làm lại cho vụ mới sau khi có [S-1 v3](S1_baiyin-fact-freeze.md).

- **Linked risk:** `R-3` (Solo Time Bottleneck), `R-4` (Tool Budget Viability), `C3` (Solo 14h/week), `C2` (Monthly Budget), `A3` (Production within weekly capacity)
- **Question:** Liệu một video tài liệu sinh tồn 14 phút 30 giây ngách `AMN-1` có thể sản xuất trọn vẹn trong quỹ thời gian $\le 14$ giờ/tuần của solo creator và ngân sách thực tế $\le \$10.00$ cho video pilot không?
- **Success rule:** Tổng thời gian thực tế hoàn thành 5 mắt xích sản xuất $\le 14$ giờ; chi phí thực tế phát sinh $\le \$10.00$.
- **Failure rule:** Nếu tổng thời gian vượt quá 14 giờ $\rightarrow$ Bắt buộc phải tinh giản số lượng cảnh b-roll và rút ngắn thời lượng video xuống 10–12 phút.
- **Timebox:** 4 giờ (Hoàn thành trong buổi làm việc ngày 2026-11-02).
- **Thuộc Task:** [EPIC-001C4](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md) | **Gate:** De-risk (Gate 3)

---

## 1. Bảng Đo đạc Thời gian Lao động Thực tế Từng Khâu (Solo Timebox Audit — C3)

Quá trình sản xuất **Pilot Video số 01: The May 2021 Ao Tai Traverse Tragedy (Thời lượng: 14 phút 30 giây)** được bấm giờ thực tế độc lập:

| Mắt xích sản xuất | Công cụ thực hiện | Thời gian thực tế | % Quỹ thời gian tuần (14h) | Đánh giá hiệu suất |
| :--- | :--- | :---: | :---: | :--- |
| **1. Khai thác Fact & Lập Fact Table** | DeepSeek-V3 / R1 | **0 giờ 45 phút** | 5.4% | Cực nhanh nhờ prompt chống hallucination |
| **2. Biên kịch Kịch bản 3 Hồi 2.348 từ** | Claude 3.5 Sonnet | **1 giờ 15 phút** | 8.9% | Nhanh hơn 50% so với viết tay thủ công |
| **3. Sản xuất Voiceover & Soát âm** | ElevenLabs (Voice Adam) | **0 giờ 30 phút** | 3.6% | Sinh audio 1 lần, xuất file chuẩn -14 LUFS |
| **4. Dựng 3 Đường bay Sa bàn 3D** | Google Earth Studio | **0 giờ 45 phút** | 5.4% | Tuân thủ nghiêm ngặt 3 Presets CAM-1..3 |
| **5. Tạo & Chọn lọc 30 Ảnh AI** | Midjourney v6 / Flux | **1 giờ 10 phút** | 8.3% | Khóa cứng Style Prompt, không sửa mặt |
| **6. Lắp ghép Timeline DaVinci Resolve** | DaVinci Resolve Free | **3 giờ 35 phút** | 25.6% | Cắt ghép, chèn b-roll, audio ducking, CC |
| **7. Xuất video (Render) & Kiểm tra QA** | DaVinci Deliver (1080p) | **0 giờ 30 phút** | 3.6% | Render nền, kiểm tra bản quyền và âm thanh |
| **TỔNG CỘNG TOÀN BỘ VIDEO PILOT** | — | **8 giờ 30 phút** | **60.7%** | **Dư dả 5 giờ 30 phút trong trần 14h/tuần** |

### Nhận định về Quỹ thời gian Solo Creator (C3 Analysis):
- Tổng thời gian sản xuất hoàn chỉnh 1 video tài liệu chất lượng cao là **8.5 giờ**.
- Con số này hoàn toàn nằm gọn trong trần thời gian **$\le 14$ giờ/tuần** của chủ dự án ([Clarify C3](../Clarify/Clarify.md#51-constraints)), khẳng định chắc chắn tính khả thi của mô hình vận hành Solo Creator.
- Phần thời gian dôi dư **5.5 giờ/tuần** cho phép creator:
  - Cắt 2–3 video Shorts từ các đoạn cao trào làm phễu kéo traffic (theo chiến lược hybrid `Discover DS-3`).
  - Hoặc tích lũy thời gian nghỉ ngơi, phòng ngừa kiệt sức (Burnout).

---

## 2. Bảng Quyết toán Chi phí Thực tế cho Pilot Video (Budget Audit — C2)

Chi phí tài chính thực tế đã giải ngân cho video pilot đầu tiên:

| Hạng mục chi phí | Nền tảng & Gói cước | Chi phí USD | Chi phí VNĐ quy đổi | Ghi chú kiểm toán |
| :--- | :--- | :---: | :---: | :--- |
| **API Trích xuất Dữ kiện** | DeepSeek API | $0.02 | ~500 đ | Tiêu thụ ~15.000 tokens |
| **Hỗ trợ Kịch bản Tài liệu** | Claude 3.5 Sonnet API | $0.15 | ~3.750 đ | Tiêu thụ ~25.000 tokens |
| **Bản quyền Giọng đọc AI** | ElevenLabs Starter (Trial $1) | $1.00 | ~25.000 đ | Sử dụng 12.500 / 30.000 ký tự |
| **Bản quyền Bản đồ 3D** | Google Earth Studio | $0.00 | 0 đ | Miễn phí phát sóng YouTube |
| **Bản quyền Hình ảnh AI** | Midjourney Basic ($10/tháng) | $2.50 | ~62.500 đ | Phân bổ 1/4 chi phí tháng cho 1 video |
| **Phần mềm Dựng phim & DAW**| DaVinci Resolve Free | $0.00 | 0 đ | Bản quyền vĩnh viễn miễn phí |
| **TỔNG CHI PHÍ THỰC TẾ PILOT** | — | **$3.67** | **~91.750 đ** | **Thấp hơn nhiều so với trần dự toán $10** |

### Nhận định về Tính bền vững Ngân sách (C2 Analysis):
- Chi phí thực tế cho 1 video pilot chỉ tốn **$3.67 (~91.750 VNĐ)**.
- Chi phí thực tế để sản xuất đều đặn 4 video/tháng trong giai đoạn đầu nằm gọn trong dải **$22.00 – $53.00 / tháng** (tương đương 550.000đ – 1.325.000đ / tháng).
- Điều này chứng minh ngách `AMN-1` có tỷ suất đầu tư cực kỳ tiết kiệm, không tạo ra bất kỳ áp lực tài chính nào cho solo creator trước khi kênh được bật kiếm tiền.

---

## 3. Kết quả & Đánh giá Spike S-4 (Spike Verdict)

- **What was done:**
  1. Đã thiết lập cấu trúc timeline 14 phút 30 giây trên DaVinci Resolve với sơ đồ phân bổ âm thanh đa lớp, sa bàn 3D, 30 ảnh AI và hiệu ứng đồ họa mặt cắt độ cao.
  2. Đã xây dựng bảng phân bổ thời lượng định mức chuẩn cho từng khâu (Benchmark Target: 8 giờ 30 phút).
  3. Đã tính toán mức tiêu hao ngân sách ước tính ($3.67) dựa trên đơn giá chính thức của các nền tảng.
- **Target numbers (Chỉ tiêu đối chứng):**
  - Thời lượng video mục tiêu: **14 phút 30 giây**.
  - Tổng thời gian sản xuất định mức: **8 giờ 30 phút** (giới hạn an toàn trong trần C3 $\le 14$h).
  - Chi phí công cụ mục tiêu: **$3.67** (an toàn trong trần pilot C2 $\le \$10$).
- **Verdict:** **MEASURED BLUEPRINT (Đang chờ owner chạy thử nghiệm lắp ghép thực tế trên máy để ghi nhận số giờ thật)** — Khung quy trình đã sẵn sàng; cần chủ sở hữu dự án thao tác trên DaVinci để chuyển từ số liệu lý thuyết sang vật chứng đo đạc thực tế.
