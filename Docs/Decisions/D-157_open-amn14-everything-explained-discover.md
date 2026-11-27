# D-157 — Mở ngách ứng viên AMN-14 (Everything Explained / Kỹ sư chơi ghita) vào Discover mỏng

**Scope:** Project (danh mục ngách, [Strategy §1](../Project-Management/Strategy.md)), [EPIC-022](../../Tasks/epics/EPIC-022_discover-everything-explained/README.md), [AMN-14](../Niches/AMN-14_Everything-Explained/Niche.md)
**Date:** 2026-11-26
**Status:** Accepted cho bước dựng khung và Discover mỏng; giữ ở Discover, chưa vào De-risk
**Decided by:** The owner: *"1C, 2B, 3b, 4B. ten kenh la, Ky su choi ghita, ban thay sao, tui la embedded engir va cung biet choi guitar, tui muon lay tui la trung tam, va co khi kenh nay tui se show my face"* (chat, 2026-11-26, [SRC-478](../README.md#7-source-register)). Dịch: chọn 1C (nới tạm trần 2 ngách chỉ để chạy Discover mỏng), 2B (tiếng Việt), 3B (video dài 16:9 làm trục chính + Shorts phễu), 4B (khóa 1–2 trụ cột khi khởi động); đề xuất tên kênh "Kỹ sư chơi ghita", lấy bản thân (kỹ sư phần mềm nhúng, biết chơi guitar) làm trung tâm và có thể lộ mặt.
**Answers:** G1, G2, G3, Q-035 (một phần)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã kiểm tra từ nguồn có tên và ngày |
| 🟢 Owner decision | owner quyết; có câu trích |
| ❓ Open | chặn bước tương ứng cho tới khi có câu trả lời |

## 1. Context
Danh mục ngách quy định tối đa hai ngách cùng ở Discover hoặc De-risk ([D-015](D-015_operating-system-thin-discover-independent-review.md)). Hiện `AMN-8` ([EPIC-006](../../Tasks/epics/EPIC-006_derisk-museum-object-stories/README.md)) và `AMN-13` ([EPIC-012](../../Tasks/epics/EPIC-012_derisk-vietnam-war-vietnamese-eyes/README.md)) đang chiếm đủ hai suất ở De-risk (`AMN-11` tạm dừng theo [D-085](D-085_pause-amn11-for-amn12.md); `AMN-12` giữ ở Discover theo [D-087](D-087_hold-amn12-open-amn13.md)). Owner đề xuất ngách giải thích cơ chế (*Everything Explained* / hướng nhân vật *"Kỹ sư chơi ghita"*), kết hợp nền tảng kỹ sư nhúng ([Q-018](../README.md#5-open-question-register)) và guitar, lấy chính owner làm trung tâm và cân nhắc lộ mặt.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **1A.** Chỉ dựng khung chờ; chưa mở Discover | Giữ kỷ luật 14 giờ/tuần (`C3`) cho `AMN-13` | Chậm kiểm chứng ý tưởng mới | [Clarify §5.1](../Project-Management/Initiation-phase/Clarify/Clarify.md) |
| **1B.** Tạm dừng `AMN-8` hoặc `AMN-13` để mở `AMN-14` | Giữ đúng trần 2 ngách | Cắt đà `AMN-13` đang sát giờ đăng Tập 1 | [D-085](D-085_pause-amn11-for-amn12.md) |
| **1C (Đã chọn).** Nới tạm lên 3 ngách chỉ cho bước Discover mỏng; không vào De-risk nếu chưa dừng 1 ngách | Kiểm chứng nhanh `DA-1..DA-10` mà không phá De-risk hiện tại | Tốn thêm 1 buổi rà soát | Owner, 2026-11-26 ([SRC-478](../README.md#7-source-register)) |

## 3. Decision
🟢 Mở ngách ứng viên `AMN-14` với các chốt phạm vi cho bước Discover:
1. **Ngoại lệ WIP tạm thời (`1C`):** Cho phép mở [EPIC-022](../../Tasks/epics/EPIC-022_discover-everything-explained/README.md) chạy Discover mỏng song song với `AMN-8` và `AMN-13`. **Điều kiện cứng:** `AMN-14` không được mở De-risk, không lập kênh, không thu/quay video thử nếu chưa có quyết định tạm dừng một ngách khác để quay về trần hai ngách (`C3`).
2. **Ngôn ngữ & thị trường (`2B`):** Tiếng Việt (`Domestic-VN`).
3. **Định dạng trục chính (`3B`):** Video dài `16:9` (ban đầu dự kiến 8–12 phút; **từ 2026-11-27 theo [D-163](D-163_remove-long-form-duration-cap-natural-runtime.md) dùng thời lượng tự nhiên theo chiều sâu cơ chế & bằng chứng, không áp khung phút cứng**) làm trục chính cho đường 8.000 giờ xem ([D-088](D-088_amn13-start-shorts-long-form-main.md), `Q-024`), kèm Shorts `9:16` (1–3 phút) cắt làm phễu; không ép cắt hay độn thời lượng.
4. **Khoanh hẹp khởi động (`4B`):** Loạt thử đầu chỉ khóa **1–2 trụ cột mũi nhọn** trong 5 trụ cột, thay vì dàn trải cả 5 trụ cột ngay từ 0 người theo dõi.
5. **Thương hiệu & chủ thể trung tâm:** Thư mục giữ tên làm việc `AMN-14_Everything-Explained` và kiểm chứng song song hai định vị trong Discover (`DA-1`, `DA-7`): tên cá nhân hóa *"Kỹ sư chơi ghita"* so với thương hiệu ô dù *"Everything Explained"* (hoặc cách ghép tên + khẩu hiệu). Khả năng owner tự dẫn và lộ mặt được đánh giá trong `DA-6`, `DA-8`, `DA-9` như ngoại lệ của [Q-009](../README.md#5-open-question-register) (chỉ áp dụng cho `AMN-14` nếu owner chốt tại Gate 2).

## 4. Consequences
- Khởi tạo thư mục [AMN-14](../Niches/AMN-14_Everything-Explained/Niche.md) theo chuẩn Tầng 0 (`rules/00..03`) và [EPIC-022](../../Tasks/epics/EPIC-022_discover-everything-explained/README.md).
- Mở [Q-035](../README.md#5-open-question-register) để owner chốt: (a) chọn 1–2 trụ cột mũi nhọn nào (`4B`), (b) tên kênh (*"Kỹ sư chơi ghita"* vs *"Everything Explained"*), và (c) mức độ lộ mặt (`show face` toàn phần / bán phần / bàn tay + mô hình) trước khi chạy khảo sát `EPIC-022A`.
- Rà soát lại mối liên hệ với `AMN-11` (tạm dừng ở [D-085](D-085_pause-amn11-for-amn12.md)): kinh nghiệm phần mềm nhúng ([Q-018](../README.md#5-open-question-register)) và tự thu giọng ([D-045](D-045_amn11-owner-records-own-voice.md)) có thể kế thừa hoặc hợp nhất góc ở `DA-1`.

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-035 | Chốt 1–2 trụ cột mũi nhọn (`4B`), hướng tên kênh (*Kỹ sư chơi ghita* vs *Everything Explained*), và mức độ lộ mặt (`Q-009`) cho Discover `AMN-14` | `EPIC-022A` & Gate 2 `AMN-14` | 2026-11-26 |
