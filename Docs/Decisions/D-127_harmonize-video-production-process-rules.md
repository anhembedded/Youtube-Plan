# D-127 — Thống nhất 5 quy tắc quy trình sản xuất video: ngôn ngữ nguồn, định dạng dài/ngắn, rà soát độc lập, nhãn giọng AI, quy ước kịch bản

**Scope:** Toàn bộ quy trình sản xuất video (`produce-video`, `adapt-video-vietnamese`, `review-video`, `documentary-script-review`, `Video-Workflow.md`, `project.json`)
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: duyệt 5 phương án khuyến nghị của EPIC-015G (ngôn ngữ nguồn linh hoạt, chung quy trình ngắn/dài, bảng rà soát độc lập rõ ràng, nhãn giọng theo thực tế, khai kịch bản trong `project.json`)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có ghi nhận phương án |
| 🔵 Trợ lý soạn cách làm | chuyển lời owner thành quy tắc kiểm được |

## 1. Context
Quá trình rà soát tại EPIC-015 phát hiện 5 điểm vênh về quy trình giữa các quyết định và tài liệu hướng dẫn:
1. **Ngôn ngữ nguồn:** `produce-video` và `adapt-video-vietnamese` chỉ mô tả một chiều tiếng Anh trước rồi viết lại tiếng Việt ([D-053](D-053_amn8-script-stage-vi-review-facts-comment.md)), nhưng video Cuộn Nam tuần viết tiếng Việt trước theo lời owner ([D-107](D-107_amn8-southern-tour-owner-voice-text.md)).
2. **Video ngắn và dài:** Hướng dẫn chỉ nói về video dọc ngắn, trong khi [D-104](D-104_amn8-one-long-video-southern-tour-16x9.md) và [D-114](D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md) đã mở rộng sang video ngang dài 8–15 phút.
3. **Rà soát độc lập:** Quyết định [D-041](D-041_amn11-gate2-pass-to-derisk.md) mục 7 tạm dừng rà soát độc lập; [D-053](D-053_amn8-script-stage-vi-review-facts-comment.md) mở lại cho kịch bản; [D-070](D-070_vidkit-independent-review-cadence.md) bắt rà soát cho mã `vidkit`; `review-video` lại ghi là tự kiểm. Cần một bảng thống nhất toàn dự án.
4. **Nhãn giọng đọc:** Thẻ kết và mô tả cố định ghi "Narration: AI voice" ([D-033](D-033_trust-signals-and-c2pa.md), `CH-9`), nhưng khi owner tự thu giọng thì nhãn này không chính xác.
5. **Tên file kịch bản:** Các video đang đặt tên phân tán (`S2_facts-and-script.md`, `S3_short_script_vi.md`, v.v.), gây khó khăn khi tự động hóa.

## 2. Decision

🟢 **Owner đã phê duyệt 5 phương án thống nhất:**

### 1. Ngôn ngữ nguồn (Source Language)
- Mỗi dự án video khai báo thuộc tính ngôn ngữ nguồn trong cấu hình dự án (`source_lang: "en"` hoặc `"vi"`).
- Kịch bản viết bằng ngôn ngữ nguồn trước; ngôn ngữ còn lại được biên tập/chuyển thể viết lại theo bản nguồn (tuân thủ nguyên tắc viết lại không dịch từng chữ của [D-048](D-048_amn8-vietnamese-track-tiktok.md) và [D-053](D-053_amn8-script-stage-vi-review-facts-comment.md)). Mở rộng phạm vi cho phép video có nguồn tiếng Việt trước.

### 2. Định dạng video ngắn và dài (Video Aspect & Length)
- Dùng chung một quy trình sản xuất cốt lõi cho cả video ngắn (Shorts) và video dài (Long-form 16:9).
- Định dạng và tỷ lệ khung hình khai báo trong `project.json` (`aspect_ratio: "9:16"` hoặc `"16:9"`).
- Các tiêu chí kiểm tra vùng an toàn chữ, vị trí tiêu đề, và bố cục đồ họa được áp dụng tương ứng theo tỷ lệ khung hình đã khai báo (không ép luật video dọc lên video ngang).

### 3. Ma trận rà soát độc lập (Subagent Review Matrix)
Chuẩn hóa và thay thế phần quy định rà soát của D-041 mục 7, D-053, D-070 thành bảng phân định duy nhất:

| Hạng mục | Hình thức rà soát | Thực hiện |
| :--- | :--- | :--- |
| **Kịch bản** (Script cả 2 ngôn ngữ) | 🔴 **Bắt buộc rà soát độc lập** | Phiên trợ lý riêng biệt (không phải người viết) kiểm tra dữ kiện, chính sách, trải nghiệm người nghe ([D-053](D-053_amn8-script-stage-vi-review-facts-comment.md), `documentary-script-review`) |
| **Mã nguồn `vidkit`** | 🔴 **Bắt buộc rà soát độc lập** | Phiên trợ lý riêng biệt kiểm tra mã và test ([D-070](D-070_vidkit-independent-review-cadence.md)) |
| **Mẫu dựng & Bản cuối** | 🟢 **Tự kiểm tra có ghi nhận** | Trợ lý tự chạy công cụ đo kiểm (`review-video`, `ebur128`, kiểm vùng an toàn, contact sheet), ghi mã băm và kết quả vào `Results.md` |
| **Gói xuất bản** (`Publish-Pack`) | 🟢 **Tự kiểm tra có ghi nhận** | Trợ lý tự đối chiếu `prepublish.py`, kiểm đủ 5 dấu hiệu tin cậy và thẻ nhãn |

### 4. Nhãn công khai giọng đọc (Voice Attribution)
- Ghi nhãn theo người làm giọng thực tế của từng video:
  - Khi dùng giọng tổng hợp: Thẻ kết và phần đầu mô tả ghi `"Narration: AI voice"` (tiếng Anh) hoặc `"Giọng đọc: AI"` (tiếng Việt), theo [D-033](D-033_trust-signals-and-c2pa.md).
  - Khi owner tự đọc giọng: Không ghi nhãn AI (theo đúng tinh thần [D-048](D-048_amn8-vietnamese-track-tiktok.md) §4).

### 5. Quy ước tên file kịch bản (Script Filename Convention)
- Khai báo đường dẫn file kịch bản trực tiếp trong cấu hình `project.json`. Giữ nguyên tên file của các video đã sản xuất trước đây mà không cần đổi tên hàng loạt.
- Đối với các video mới từ mốc này trở đi, áp dụng quy ước chuẩn hóa: `script_en.md` cho tiếng Anh và `script_vi.md` cho tiếng Việt (kịch bản video ngắn phái sinh nếu có đặt tại `short/script_<lang>.md`).

## 3. Consequences
- Cập nhật các kỹ năng: `produce-video`, `adapt-video-vietnamese`, `review-video`, `documentary-script-review` để áp dụng 5 quy tắc trên.
- Đóng các điểm mâu thuẫn PRB-1 đến PRB-5 trong EPIC-015G.
- Ảnh hưởng: D-033, D-041, D-048, D-053, D-070, D-104, D-114, EPIC-015G, EPIC-015F.
