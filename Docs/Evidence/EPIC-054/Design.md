# EPIC-054B — Hợp đồng Vidkit cho cảnh thử

| Mảng | Hợp đồng triển khai | Phép thử và giới hạn |
| :--- | :--- | :--- |
| Camera | `linear` chạy theo số frame của slot. Layer còn hiệu lực suốt overlap và giữ crop cuối trong dissolve. `camera.continuity` chỉ định nhóm clip kề nhau dùng một master, nối bằng `transition: cut`. Crop, chiều, tốc độ và offset plate được lấy từ driver. | Fixture kiểm pan, đảo chiều, dissolve và đường CLI. Ngưỡng 0,001 cho zoom/focal, 0,005 mỗi giây cho tốc độ. Plot và nhận dạng nhóm tự động còn mở. |
| Depth | `depth_stack` nhận các plate đồng tọa độ với master. Khóa `depth` hiện có giữ kiểu số. Nền kín, tỷ lệ crop chung, alpha giữ qua affine. Offset dựa trên crop để hai clip cùng crop giữ cùng vị trí plate. Dịch nền bị giới hạn bởi vùng ảnh đã có. | Fixture kiểm alpha, blur, lớp chồng, cực trị và vùng lộ. Key dùng chung cho các ngách. Bộ xử lý cấp nền mở rộng độc lập qua `video-cutout`. |
| Hạt và đèn | Tùy chọn theo shot, seed xác định, lặp tuần hoàn và dịch dưới pixel. `particle_between` chọn chèn trước tiền cảnh. Glow lọc vùng đạt ngưỡng sáng. | So ảnh sau encode 480p và 720p. Giữ các hiệu ứng mặc định của timeline legacy. |
| Âm | Mọi cue giọng đưa vào một sidechain có độ dài bằng bản mix. `video-sound --stems` xuất BGM sau duck, thoại và hiệu ứng trước gain master. Báo cáo đo thoại và BGM trong cùng cửa sổ có tiếng. | Fixture FFmpeg kiểm hai cue và phần đuôi sau release. True peak file mux đo độc lập bằng ebur128. Các bus chi tiết và nghiệm thu trên loa điện thoại còn mở. |
| Cache | Nền và plate giữ tọa độ nguồn. Blur thực hiện trước render. Windows rehash file để bắt thay byte cùng kích thước khi mtime được khôi phục. | Kiểm cold/warm, sửa ảnh một shot, sửa stem và so hash luồng hình. |

Ba profile tổng hợp dùng 854×480@10, 1280×720@15 và 1920×1080@24. Báo cáo giờ thực và hash từ tệp xuất. Phạm vi mẫu tượng trưng theo chỉ đạo owner, ghi chênh lệch so với spec gốc trong kết luận kiểm.
