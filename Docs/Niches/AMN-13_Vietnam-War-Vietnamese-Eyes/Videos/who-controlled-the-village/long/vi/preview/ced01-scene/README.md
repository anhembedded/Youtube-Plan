# CED-01 — Cảnh thử cổng gác 12 giây

**Status:** Technical preview, chưa nghiệm thu QG-6/QG-8 hoặc final video.

Master → nền sạch (inpaint) → tiền cảnh RGBA (extract) → native FX-02 cameras riêng + transparent composition. Không tạo engine mới. Tham chiếu NARA VA-24b chỉ cho chi tiết cổng/tre/nền đất thời kỳ; không gán bố cục thành ấp có thật ở Long An. T8 không làm bằng chứng cho F-04/SRC-444.

Dự án: `produce/VP-025_vi` trong video folder; output sample `build/who-controlled-the-village-vi.mp4`, 12 giây, 288 khung, 24 fps, video-build 57.24 giây. Nhạc BGM-19, không lời dẫn; file silence/SRT chỉ neo thời gian.

Native source 1672×941, output sample 1920×1080 được scale lên; không tuyên bố đạt chuẩn nguồn final. Master và hai lớp cần review composite/coverage/motion; alpha extrema không chứng minh sạch mọi mép. Chưa có review độc lập bản chuyển động.

`asset_manifest.json` ghi hash/size/alpha, 3 call generation thành công, chi phí chưa đo. Cấu hình dựng thực ở VP-025_vi; chưa phải thay đổi kịch bản VI đã được duyệt.

## Result

Sample MP4 có file thật: `CED01_gate_12s_sample.mp4`, 12.0 giây / 288 khung, 24 fps; ffprobe có video và audio. Render 57.24 giây, dùng FX-02/transparent với hai camera khác nhau, không thay core. Đã trích các khung 0/6/11.9 giây; kiểm một khung giữa thấy composite và disclosure. Chưa xem/đánh giá toàn chuyển động hoặc nghe mix bằng tai; không gọi QC Pass.

**Next:** Review liên tục MP4, kiểm registration/coverage/halo và sound, cải thiện native resolution trước final. Đây là mốc thử thực tế, không hoàn tất EPIC-032 hoặc TASK-019.

## Independent technical-preview review — 2026-11-29

Reviewer đã xem master/plates và các frame 0/6/11.9 giây, đối chiếu camera/config/probe. Cơ chế hai plane độc lập có bằng chứng; không thấy uncovered edge, foreground lặp hoặc halo lớn trong ba khung đó. Đây không phải review toàn motion/audio.

Finding cần sửa trước final: disclosure chưa hiện ở frame0 và mờ ở 11.9 giây do fade của source-tag; cần xác nhận thời lượng đọc rõ và xử lý entrance/exit. Native-resolution limit còn mở. Chưa đóng G hoặc nghiệm thu F chỉ từ ba frame.
