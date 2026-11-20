# D-152 — Luật của hệ thống phim tài liệu chia hai loại: bắt buộc (toàn vẹn) và mặc định (nghề); sáng tạo đến từ phương án và Owner chọn

**Scope:** `Docs/Documentary-System/common/workflows/` (tầng 3 đến 6), file cổng QG-3, QG-4, QG-5, QG-6, các kỹ năng tầng 3, 4, 6 ([EPIC-019](../../Tasks/epics/EPIC-019_documentary-layer-procedures/README.md))
**Date:** 2026-11-20
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-20: hỏi bộ luật có bóp cổ sáng tạo không, rồi *"approved. do it"* sau khi xem đề xuất sửa lại (dịch: duyệt, làm đi). Lý do owner nêu: dự án do AI thực hiện 100%, nên nhãn "được lệch nếu ghi lý do" không làm AI sáng tạo.
**Supersedes / superseded by (optional):** Sửa cách viết các luật nghề của [D-141](D-141_three-process-8-layer-documentary-system.md); không đổi các cổng cứng.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |

## 1. Context
- ✅ Kiểm 2026-11-20: các system prompt tầng 4 đến 6 viết số nghề (tỉ lệ phần trăm phân đoạn, giây của Short, độ dài beat 10 đến 45 s, câu tối đa 25 từ, shot tối đa 4 s không chuyển động, room tone −36 dB, ba lượt viết) như điều kiện đạt hoặc trượt, trong khi tầng 3 ghi "không bóp cổ đạo diễn". Một AI làm đúng luật sẽ cho phim cùng một khuôn.
- 🤖 Nhãn "mặc định, được lệch nếu ghi lý do" không giải quyết: AI tuân thủ mọi lần vì lệch tốn công hơn, hoặc lệch bừa rồi viết lý do nghe hợp lý.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ luật như cũ | Nhất quán, dễ kiểm | Phim đều, đoán trước được |
| B. Thêm nhãn mặc định, AI tự lệch ghi lý do | Ít việc | Nhãn không tạo sáng tạo; Owner phải đọc từng lý do |
| C. Luật bắt buộc chỉ gồm toàn vẹn và quy trình; số nghề thành "mặc định" ngoài điều kiện đạt; bắt buộc có phương án khác nhau thật sự và khác hai video gần nhất; Owner chọn ở cổng | Sáng tạo đến từ quy trình, không thêm việc cho Owner | AI vẫn có thể đưa hai phương án giống nhau; chỉ Owner nhìn ra |

## 3. Decision
🟢 Phương án C.
1. **Bắt buộc (MUST):** chỉ những điều kiểm được bằng có hoặc không: mã bằng chứng, không `Tier C`, không bịa, không lời ở tầng 1 đến 4, cổng HG-1 đến HG-3 do Owner, chuẩn âm lượng phát sóng, phân loại tính chân thực của hình.
2. **Mặc định (DEFAULTS):** các số và công thức nghề chuyển sang mục riêng trong từng workflow, không dùng làm điều kiện nghiệm thu.
3. **Phương án:** tầng 3 (ý tưởng, kế hoạch tiết lộ, ngữ pháp hình), tầng 4 (cấu trúc), tầng 5 (phần mở đầu) và tầng 6 (shot mở đầu và shot cao trào) phải đưa ít nhất hai phương án thật sự khác nhau, nêu đánh đổi, khuyến nghị một; Owner chọn ở cổng sẵn có.
4. **Khác biệt:** mỗi video phải nêu một lựa chọn khác với hai video gần nhất của kênh, trừ khi Owner nói giữ.
5. 🟡 Chưa kiểm được bằng máy việc hai phương án có thật sự khác nhau; Owner nhìn ra ở cổng.

## 4. Consequences
- Sửa WORKFLOW_03 đến 06, file cổng QG-3 đến QG-6 (thêm tiêu chí phương án, sửa ba dòng số cứng), và ba kỹ năng tầng 3, 4, 6.
- ✅ Đã sửa 2026-11-20 (Owner: *"fix luôn mâu thuẫn đi"*, dịch: sửa luôn các chỗ mâu thuẫn): ACCEPTANCE của workflow là nguồn duy nhất của tiêu chí cổng; file cổng chỉ trỏ tới nó; các mẫu hồ sơ chép lại đúng bảng đó; `init_video.py` lấy mọi mẫu từ `common/artifact-templates/` và các bản trùng trong `niche-template` đã xóa.
- 🟡 Một số mâu thuẫn số cũ còn lại: độ dài Short trong workflow (45 đến 60 s) khác luật Short đã duyệt (60 đến 75 s); nay chỉ là mặc định.
- Ảnh hưởng (mã): D-141, EPIC-019.
