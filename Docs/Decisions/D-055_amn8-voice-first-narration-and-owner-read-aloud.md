# D-055 — AMN-8: lời kể viết cho tai (nhịp câu đa dạng, câu chuyển ý được phép) và owner đọc to kịch bản trước khi duyệt

**Scope:** AMN-8, mọi kịch bản chưa được owner duyệt, từ video 05 (bản 0.7 và bản Việt 0.4 đang chờ duyệt)
**Date:** 2026-11-11
**Status:** Accepted; thay cụm "câu ngắn" của [D-034](D-034_channel-tone-warm-conversational.md) và làm rõ phạm vi của [D-036](D-036_editorial-razor-and-positioning-c.md)
**Decided by:** The owner: *"làm luôn 4 việc […], A duyệt, B chọn 1"* (bốn việc là thay đổi cách làm của trợ lý) (chat, 2026-11-11), trả lời đánh giá bộ quy trình kịch bản do trợ lý nêu, trong đó A là sửa văn phong và lưỡi dao, B là cách nghe thử kịch bản (phương án 1: owner tự đọc to). Cùng ngày owner thêm: *"tui nghĩ là phải có vòng review máy cho 2 script á"* (chat, 2026-11-11).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Owner gửi một bài review ngoài (chat, 2026-11-11): kịch bản đúng dữ kiện, chặt cấu trúc nhưng nghe cứng. Trợ lý đối chiếu với quy trình và bản Việt 0.4 của video 05 và thấy năm cơ chế làm lời kể bị nén:
1. Văn phong chính thức ghi "câu ngắn" (D-034, `CH-8`, `AX-5`), nên người viết nén câu cho ngắn.
2. Lưỡi dao biên tập (D-036) cắt dữ kiện thừa, nhưng câu chữ "không viết câu nối" bị hiểu là cấm cả câu chuyển ý không mang dữ kiện.
3. Bản Việt viết lại từ bản Anh theo từng cảnh, có giới hạn thời lượng bằng 1,3 lần bản Anh, nên trật tự câu giống bản dịch.
4. Sửa một chữ phải kiểm lại dữ kiện như thêm dữ kiện mới (CS-008), nên người viết ngại sửa câu cho hay.
5. Cả kịch bản được nghe lần đầu ở bước làm giọng, sau khi owner đã duyệt; khi đó lỗi văn phong không còn được thu lại giọng.

Ví dụ trong bản Việt 0.4 của video 05: ba câu song song "Một bức ảnh… Một chú thích… Một tờ báo…"; câu thiếu động từ "Mấy người lính trên con đường đất."; một câu mang ba mốc năm và hai chủ ngữ.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Sửa văn phong: nhịp câu đa dạng thay "câu ngắn"; câu chuyển ý được phép; thêm nguyên tắc "nghiên cứu nghiêm túc, lời kể nhẹ nhàng" | Gỡ cơ chế 1 và 2 ở gốc | Người viết có thể viết dài dòng; giữ ngân sách một ý, khoảng 40 từ mỗi cảnh để chặn |
| B1. Owner tự đọc to cả hai bản trước khi duyệt | Không tốn tiền; người nghe là người Việt bản xứ | Thêm phút của owner (C3, KPI-7) |
| B2. Tạo giọng nháp bằng ElevenLabs trước khi duyệt | Nghe đúng giọng sẽ dùng | Tốn credit (C2) |
| B3. Không nghe thử, chỉ dựa vào máy kiểm | Không tốn gì | Lỗi về tai vẫn lọt tới bước làm giọng |

## 3. Decision
🟢 Phương án A và B1.
- **Văn phong (`CH-8`, `AX-5`):** trò chuyện ấm áp, nói với người xem; **nhịp câu đa dạng**: câu ngắn để nhấn, câu vừa để kể, câu dài hơn khi một ý cần giải thích; mỗi câu nghe hiểu được ngay lần đầu. Nguyên tắc chung: *"Nghiên cứu nghiêm túc, lời kể nhẹ nhàng"* (*The research should be rigorous. The storytelling should feel effortless.*). Ngân sách một ý chính, khoảng 40 từ mỗi cảnh giữ nguyên: đó là giới hạn ý của một cảnh, không phải giới hạn độ dài câu.
- **Lưỡi dao biên tập (`CH-7`, D-036):** vẫn cắt mọi dữ kiện thừa thay vì giữ lại rồi nối ép. Một câu chuyển ý **không mang dữ kiện mới**, chỉ dẫn người nghe từ ý trước sang ý sau, là được phép và cần có.
- **Vòng máy rà lời kể (owner thêm):** trước vòng kiểm độc lập, máy rà lời đọc của cả hai bản theo các mẫu lỗi nghe được (ba câu song song, câu cụt liền nhau, nhiều mốc năm trong một câu, câu quá dài, câu chuyển ý công thức, quá nhiều câu hỏi, cùng một kiểu mở câu, câu bị động kiểu dịch); mỗi dòng máy đánh dấu được người kiểm trả lời. Máy chỉ báo mẫu câu, không thay tai người nghe.
- **Đọc to (B1):** trước khi duyệt kịch bản, owner đọc to cả hai bản (Anh và Việt), đánh dấu câu vấp hoặc nghe gượng; trợ lý sửa các câu đó, truy lại F-n, rồi owner duyệt bản cuối. Số phút đọc ghi vào hàng "Đọc và duyệt kịch bản" của `Results.md` (KPI-7).

## 4. Consequences
- Quy tắc chính thức: [Editorial-and-Trust](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md) `CH-7` §2.2, `CH-8` §3; chỉ mục [Channel/README](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md) `CH-7`, `CH-8`, `AX-5`; `AX-5` ở [Research/Discover](../Niches/AMN-8_Museum-Object-Stories/Research/Discover.md); [Video-Workflow](../Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md) §2b, §2c và bảng các bước.
- Cách làm của trợ lý thay đổi theo: thêm bước biên tập lời kể trước khi kiểm độc lập; bản Việt viết theo ý của cảnh, không theo câu tiếng Anh; vòng kiểm người nghe có ba tầng (chữ viết, lời nói, giọng kể).
- Video 05: chưa duyệt, nên trước khi duyệt owner đọc to bản 0.7 và bản Việt 0.4.
- Đo: số câu owner đánh dấu khi đọc to và số phút đọc, từng video; xem số câu có giảm qua các video không (ví dụ), `TODO → De-risk phase`.
- Ảnh hưởng (mã): O2, O5, C3, KPI-2, KPI-7, AX-5, AX-10, R-17, D-034, D-035, D-036, D-053.
