# D-185 — MKV cho đầu ra video; phụ đề rời cho Long, burn-in cho Short

**Date:** 2026-11-29
**Status:** Accepted
**Scope:** Toàn dự án, output video và subtitle QC; công cụ cần TASK-020 để thực thi.
**Decided by:** Owner trong chat: “mọi video đều nên định dang MKV. à add sub vào. video dài thì ko cần print sub, video ngắn thì có”.

## At a glance

Chọn MKV cho đầu ra chuẩn của mọi video, có track phụ đề riêng khi có lời thoại. Long không burn-in; Short có burn-in. Định nghĩa thực thi và phép kiểm nằm ở [WORKFLOW08](../Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md#delivery-container-and-subtitle-policy). Công cụ chưa được xác nhận hỗ trợ cho tới phần Execution được TASK-020 thiết kế triển khai và kiểm chứng xong.

## 1. Context and alternatives

Burn-in làm phụ đề trở thành pixel, sửa chữ phải dựng lại hình; track riêng cho phép thay phụ đề độc lập. Owner chọn MKV và cách hiển thị theo format thay cho master MP4/burn-in mặc định. Giữ codec hình/tiếng đã được duyệt; container không thay yêu cầu chất lượng, evidence hoặc human gate.

## 2. Decision and trace

Áp dụng đầu ra chuẩn MKV cho các lần dựng mới, bao gồm preview/sample với nhãn chất lượng tương ứng. Long không burn-in và có track subtitle riêng (`default=true`); Short burn-in lên hình và xuất tệp rời `<name><suffix>_CC_youtube.srt` bên cạnh, **không nhúng track phụ đề vào trong `.mkv`** (tu chỉnh 2026-12-17 sau ảnh chụp thật của Owner trên Windows Media Player cho thấy trình phát tự hiển thị track SubRip duy nhất dù `default=0`, gây lỗi double-subtitle; ghi nhận từ review `VP-046_vi`). Video không có lời thoại ghi `N/A` thay vì tạo phụ đề giả. Chữ dữ liệu, nguồn và disclosure là thành phần hình, không phải subtitle lời thoại.

Kiểm âm thanh thực tế với script độc lập việc burn-in. Không lấy nội dung SRT làm bằng chứng giọng đọc đúng. Giữ bản subtitle có thể sửa và kiểm Unicode tiếng Việt, ngôn ngữ, thời gian, trạng thái default/forced bằng probe và player.

Không viết lại D cũ hoặc gọi các video MP4 đã nghiệm thu là không đạt chỉ vì thay container. Khi cần bản giao nền tảng khác container, xác minh yêu cầu và tạo bản dẫn xuất có ghi rõ, giữ master MKV; không giả định MKV tự động hiển thị đúng sub ở mọi nơi.

O2/AC3: thay phụ đề ít phải render hình lại, lợi ích thực tế cần đo. C2/C3: không chi mới, đo effort/chi phí trong task triển khai. C5/R-8/R-33: tiếp tục kiểm lời và nhãn trung thực. Không đóng rủi ro hoặc giả định bằng phê duyệt này. Các mục tiêu kiếm tiền, ngách và human gates giữ nguyên.

**Next:** TASK-020 thiết kế mux/subtitle policy và soạn contract Execution; phần Execution kế tiếp triển khai và kiểm chứng trong vidkit; workflow/template chỉ ghi yêu cầu, không chứng nhận implementation đã chạy.
