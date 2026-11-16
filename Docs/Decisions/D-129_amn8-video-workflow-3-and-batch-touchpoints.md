# D-129 — Phê duyệt Video-Workflow.md bản 3.0 cho AMN-8 và áp dụng gom 3 cụm tương tác cho quy trình làm video

**Scope:** Quy trình sản xuất video AMN-8 (`Video-Workflow.md`), quản lý thời gian làm việc của owner [Clarify C3](../Project-Management/Initiation-phase/Clarify/Clarify.md) và [KPI-7](../Project-Management/Initiation-phase/Clarify/Clarify.md) ([EPIC-015F](../../Tasks/epics/EPIC-015_video-instructions-cleanup/completed/EPIC-015F_video-workflow-3.md), [EPIC-015H](../../Tasks/epics/EPIC-015_video-instructions-cleanup/completed/EPIC-015H_batch-owner-touchpoints.md))
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: *"A"* (phê duyệt `Video-Workflow.md` bản 3.0 và Phương án A của bản đề xuất gom các điểm chờ owner từ 8 xuống 3 cụm tập trung)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có ghi nhận phản hồi |
| 🔵 Trợ lý soạn cách làm | chuyển lời owner thành quy tắc kiểm được |

## 1. Context
- `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` là quy trình chính thức của ngách AMN-8 do owner phê duyệt từ [D-026](D-026_amn8-video-workflow.md), dừng ở bản 2.2 (ngày 2026-11-11).
- Trong đợt triển khai video cuộn Nam tuần và phát triển công cụ `vidkit`, hàng loạt quyết định quan trọng đã ra đời (D-104 video dài 16:9, D-107 kịch bản nguồn tiếng Việt, D-114 chuẩn thời lượng, D-117 nhạc nền bắt buộc, D-118 giọng văn chương và ý tưởng triết học, D-119 Cổng Storyboard tĩnh, D-121 chữ trơn không hộp, D-127 thống nhất 5 quy tắc quy trình) nhưng chưa được phản ánh vào quy trình chính thức.
- Đồng thời, theo [Clarify C3](../Project-Management/Initiation-phase/Clarify/Clarify.md), owner vận hành solo với quỹ thời gian 14h/tuần. Một chu trình sản xuất video trước đây trải qua khoảng 8 lần dừng chờ owner phân tán, gây phân mảnh thời gian làm việc và kéo dài chu kỳ đưa video ra thị trường.
- EPIC-015 đã soạn thảo hoàn chỉnh dự thảo `Video-Workflow.md` bản 3.0 ([EPIC-015F](../../Tasks/epics/EPIC-015_video-instructions-cleanup/completed/EPIC-015F_video-workflow-3.md)) và bản đề xuất gom 3 cụm tương tác ([EPIC-015H](../../Tasks/epics/EPIC-015_video-instructions-cleanup/completed/EPIC-015H_batch-owner-touchpoints.md)).

## 2. Decision

🟢 **Owner đã phê duyệt:**

### 1. Phê duyệt `Video-Workflow.md` bản 3.0 cho AMN-8
- Chính thức nâng cấp tài liệu quy trình lên bản **3.0**.
- Cấu trúc lại toàn diện thành 7 giai đoạn tuần tự từ Brief đến Xuất bản:
  1. Chọn từ kho ứng viên & Mở sổ giờ (`Results.md`).
  2. Brief & Nghiên cứu dữ kiện có nguồn chính cấp 1.
  3. Kịch bản song ngữ & Rà soát độc lập (áp dụng Lưỡi dao biên tập `CH-7`, giọng văn chương `CH-16`, ý tưởng triết học `CH-17`).
  4. Tư liệu CC0/PD, Bản đồ địa lý chuẩn D-022/[D-128](D-128_map-generation-assistant-boundary.md) & Storyboard tĩnh [D-119](D-119_vidkit-storyboard-preview-gate-before-full-render.md).
  5. Giọng đọc, Phụ đề & Thiết kế âm thanh (nhạc nền bắt buộc [D-117](D-117_amn8-southern-tour-background-music-required.md), âm thanh kết thúc `SFX-07`).
  6. Dựng bằng bộ công cụ `vidkit` & Tự đo kiểm kỹ thuật (âm lượng −14 LUFS, vùng an toàn, C2PA).
  7. Lập `Publish-Pack.md` & Nghiệm thu trên điện thoại trước khi đăng.
- Ban hành khung mẫu `.agents/templates/workflow.md` để các ngách mới (như AMN-13) kế thừa quy trình chuẩn.

### 2. Áp dụng gom các điểm dừng chờ owner thành 3 cụm làm việc tập trung
Gom khoảng 8 lần ngắt quãng thành 3 cụm làm việc từ Video 02 trở đi:

| Cụm làm việc | Trợ lý chuẩn bị sẵn ở hậu trường | Owner tương tác 1 lần tập trung |
| :--- | :--- | :--- |
| **Cụm 1: Kịch bản & Khung hình sơ bộ** (~20–30 phút) | Nghiên cứu dữ kiện, soạn kịch bản song ngữ, chạy máy kiểm tra, chạy phiên rà soát độc lập, xuất bộ ảnh Storyboard tĩnh sơ bộ | Đọc to kịch bản + Duyệt kịch bản (**Gate 1**) + Xem nhanh Storyboard (**Gate 2 sơ bộ**) |
| **Cụm 2: Giọng đọc & Âm thanh** (~15–25 phút) | Lập khối văn bản chuẩn phát âm; đề xuất sẵn preset nhạc nền và hiệu ứng âm thanh | Thu âm/tạo giọng đọc + Xác nhận gói âm thanh |
| **Cụm 3: Nghiệm thu điện thoại & Xuất bản** (~15–20 phút) | Tự sinh phụ đề, dựng bản hoàn chỉnh bằng `vidkit`, đo kiểm âm lượng −14 LUFS, kiểm rubric, soạn sẵn `Publish-Pack.md` | Xem video trên điện thoại (**Gate 3**) + Đăng video + Nhắn số phút làm việc để ghi `Results.md` |

### 3. Bảo toàn nguyên tắc chất lượng và cổng quyết định
- Ba Human Gates bắt buộc của owner (**Gate 1: Duyệt kịch bản**, **Gate 2: Duyệt Storyboard**, **Gate 3: Nghiệm thu điện thoại**) được giữ nguyên vẹn, không bị bỏ qua hay hạ thấp tiêu chuẩn.
- Việc gom cụm dựa trên nguyên tắc **trợ lý đóng gói sẵn sàng tối đa ở hậu trường**, giúp owner đưa ra quyết định trọn gói thay vì phải ngắt quãng công việc nhiều lần.

## 3. Consequences
- `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` chuyển từ trạng thái dự thảo sang trạng thái chính thức: **Phiên bản 3.0 (Owner duyệt, D-129, 2026-11-16)**.
- Bổ sung bảng 3 cụm tương tác vào mục 1 của `Video-Workflow.md`.
- Hoàn thành toàn diện 2 task cuối cùng của [EPIC-015](../../Tasks/epics/EPIC-015_video-instructions-cleanup/README.md) là EPIC-015F và EPIC-015H.
