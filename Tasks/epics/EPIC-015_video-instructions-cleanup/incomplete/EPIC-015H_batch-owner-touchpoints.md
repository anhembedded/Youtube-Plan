# EPIC-015H — Đề xuất gom các lần chờ owner của một video từ khoảng 8 xuống 3, đo bằng KPI-7

**Status:** 🔵 Backlog
**Source:** owner, chat 2026-11-16 (lập epic sửa hướng dẫn); quan sát thời gian solo 14h/tuần ở buổi rà soát cùng ngày
**Risk:** 🟢 — Đề xuất tối ưu hóa quy trình làm việc, không ảnh hưởng trực tiếp đến chất lượng kỹ thuật
**Size:** S — phân tích luồng tương tác, xây dựng đề xuất và đo đạc
**Epic:** [EPIC-015](../README.md)
**Depends on:** EPIC-015F

---

## 1. Context and problem

### 1.1 Context
- Theo ràng buộc [Clarify C3](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), owner (`Nathan Tran`) chỉ có quỹ thời gian khoảng **14 giờ/tuần** để vận hành toàn bộ dự án đơn độc (solo).
- Hiện tại, một chu trình sản xuất video trải qua quá nhiều điểm dừng chờ owner (touchpoints / gates), ước tính khoảng 8 lần ngắt quãng:
  1. Duyệt đề tài / chọn hiện vật.
  2. Duyệt kịch bản 2 thứ tiếng.
  3. Đọc to kịch bản để bắt lỗi vấp.
  4. Duyệt Cổng Storyboard tĩnh (D-119).
  5. Thu âm giọng đọc.
  6. Nghe và chọn nhạc nền BGM / SFX.
  7. Nghiệm thu bản dựng trên điện thoại.
  8. Xuất bản và gửi số liệu KPI.
- Việc bị ngắt quãng liên tục làm phân mảnh thời gian làm việc của owner, kéo dài thời gian chờ (waiting time) và làm chậm chu kỳ hoàn thành một video.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Owner bị ngắt quãng quá nhiều lần trong một chu kỳ video | Quy trình thiết kế nhiều cổng duyệt phân tán | C3 (14h/tuần), KPI-7 |
| PRB-2 | Thời gian chờ giữa các khâu làm chậm tốc độ đưa video ra thị trường | Mỗi lần dừng chờ đòi hỏi chuyển đổi ngữ cảnh (context switching) | Chu kỳ sản xuất video |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Giảm số lần can thiệp của owner trong 1 video | Gom lại còn tối đa 3–4 lần tương tác chính | PRB-1 |
| CR-2 | Không làm suy giảm chất lượng kiểm duyệt và bảo toàn quyền quyết định | Các quyền quyết định cốt lõi của owner vẫn được giữ nguyên | Quy tắc cổng quyết định của owner |

## 3. Acceptance criteria
- [ ] 1. Lập sơ đồ gom các điểm chạm thành 3 cụm tương tác chính (CR-1):
  - **Cụm 1 (Định hướng & Kịch bản + Storyboard):** Duyệt trọn gói kịch bản (kèm đọc to) + xem nhanh tờ ảnh Storyboard sơ bộ.
  - **Cụm 2 (Âm thanh & Giọng đọc):** Owner thu âm giọng đọc và chọn gói âm thanh đã được chuẩn bị sẵn (presets).
  - **Cụm 3 (Nghiệm thu & Xuất bản):** Xem bản dựng cuối trên điện thoại và thực hiện thao tác đăng tải.
- [ ] 2. Xây dựng tài liệu đề xuất giải pháp tối ưu hóa luồng tương tác, phân tích rõ lợi ích tiết kiệm thời gian (đo đạc theo KPI-7) trình owner xem xét.
- [ ] 3. Nếu owner đồng ý, cập nhật tài liệu đề xuất vào `Video-Workflow.md` ở đợt cập nhật tiếp theo.

## 4. Approach
- Không hạ thấp tiêu chuẩn kiểm soát chất lượng (chỉ siết chặt tiêu chuẩn, không hạ rào).
- Tận dụng khả năng tự động hóa và chuẩn bị trước của trợ lý (Assistant pre-packaging) để khi owner xem là có thể quyết định một lần cho cả cụm công việc thay vì phải quay lại nhiều lần.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Tasks/epics/EPIC-015_video-instructions-cleanup/` | Bản đề xuất gom điểm chạm |
| `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` | Bổ sung hướng dẫn gom cụm làm việc (nếu được duyệt) |

## 6. Verification
Kiểm tra sơ đồ luồng làm việc mới so sánh với bảng thời gian thực tế ghi trong `Results.md` của video 06/cuộn Nam tuần. Chưa làm: Not done.

## Notes (written when done)
