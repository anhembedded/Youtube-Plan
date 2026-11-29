# D-182 — Duyệt EPIC-032 theo OPT-B: phương pháp CED-01, tích hợp và pilot

**Scope:** [PRO-012](../../Tasks/proposal/PRO-012.md), [EPIC-032](../../Tasks/epics/EPIC-032_ced01-layered-production-method/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** The owner: *“OK duêt”* — duyệt phạm vi đề xuất ở câu trả lời ngay trước, chat 2026-11-29.
**Answers:** Q-039
**Extends:** [D-181](D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), giữ nguyên chính sách và ranh giới kênh đã chốt.

## At a glance

Chấp thuận OPT-B của PRO-012: làm phương pháp đủ sâu để thực hiện, tích hợp chọn lọc, kiểm định một cảnh 10–15 giây rồi đoạn phim 60–90 giây. Không bao gồm sản xuất toàn tập hoặc rollout. Tiếp theo: audit EPIC-032A, sau đó thiết kế B–D trước khi mở thực thi phụ thuộc.

## 1. Context

Owner đã nhận bản đề xuất PRO-012 và epic 10 task Draft, hỏi lại mục tiêu chính, rồi duyệt phạm vi được đề xuất. Mục tiêu là cách sản xuất có thể lặp lại từ shot tới MP4, không nghiệm thu chỉ bằng tài liệu. Căn cứ yêu cầu ban đầu: SRC-523.

## 2. Options

| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| OPT-A — chỉ A–D | Có thiết kế với phạm vi nhỏ | Chưa chứng minh bằng phim thật | PRO-012 §3 |
| OPT-B — A–J | Phương pháp, tích hợp và kiểm định thực tế | Chưa có baseline effort/chi phí trước audit | PRO-012 §2–4; chosen |
| OPT-C — toàn tập ngay | Có thể kiểm định cả phim | Mở rộng trước khi cách tạo asset được kiểm | PRO-012 §3 |

## 3. Decision

Duyệt **OPT-B**, nghiệm thu theo EPIC-032 AC1 đến EPIC-032 AC8 trong PRO-012 §2.2. Chỉ mở child đủ đầu vào; Research/Design làm trước Execution. Không cần xin lại quyền làm các việc thuộc phạm vi này.

Phê duyệt không ký trước HG-1/HG-2/HG-3, không duyệt T8 khi chưa có định nghĩa cụ thể, không tự giải quyết xung đột fps bằng hạ tiêu chí, không cho phép công cụ/khoản chi mới. CED-MOTION-001 và ranh giới AMN-13 EN thuần tư liệu vẫn bắt buộc. Bàn giao pipeline D-181 phải có bằng chứng trước E/F.

## 4. Consequences and project trace

| Item | Re-evaluation | Action |
| :--- | :--- | :--- |
| O2, O3, AC3, AC4; G4 | Phương pháp phải có kiểm định và số đo, chưa chứng minh end-to-end toàn phim | AC3 dự án còn mở; audit/cảnh/pilot chỉ là bằng chứng từng phần |
| O1, O4, O5; G1–G3, G5–G9; AC1, AC2, AC5, AC6 | Không đổi mục tiêu kiếm tiền, nội dung/bài học, ngách, ngôn ngữ hay gate | Giữ Clarify hiện hành, không đổi ngưỡng/kết luận về kênh |
| C2, C3 | Chưa có deadline hoặc ngân sách tổng cho epic; C3 35 giờ/tuần là tổng các kênh | Không cam kết effort; đo theo từng khâu, không mặc định chiếm toàn công suất |
| C1, C5 | Ranh giới chứng cứ và quyền sử dụng không giảm | T8 và thay đổi acceptance phải được thiết kế cụ thể trước khi áp dụng |
| R-4, R-6, R-8, R-17, R-18, R-33, R-35 | Vẫn mở; việc duyệt kế hoạch không giảm xác suất hay đóng rủi ro | Dùng nhật ký và mẫu thật trước khi kết luận |
| Assumption log | Không có giả định nào được chứng minh chỉ từ phê duyệt | Không đổi trạng thái Holds/False; chưa phát sinh số đo mới |

PRO-012 chuyển Accepted; Q-039 đóng; cập nhật board, epic và chỉ mục. Giữ mọi task downstream Draft cho tới khi contract đủ điều kiện. Không chỉnh hồi tố D-181.

**Next:** Audit A và review độc lập; thiết kế B–D trong phạm vi được duyệt, trình các thay đổi quy định cụ thể còn thuộc quyền Owner trước khi áp dụng.
