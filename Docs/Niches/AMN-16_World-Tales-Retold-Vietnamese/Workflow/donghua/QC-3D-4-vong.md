# QC 3D 4 vòng độc lập — Donghua 3D AMN-16

Chuẩn sửa lỗi cho nhánh 3D (chủ kênh nâng từ 2 vòng chuẩn AMN-16, rồi 3 vòng
tập 05, lên **4 vòng cho Ali Baba V7** sau khi lỗi lọt tới tay chủ kênh):
**4 QC độc lập, trong đó 2 QC hình ảnh riêng**, tất cả pass mới giao bản
được gọi là đạt. Builder tự dò không tính là QC độc lập và không được tuyên
bố “QC pass”.

## Bốn vòng

| Vòng | Phạm vi | Kiểm gì |
|---|---|---|
| QC-1 Kịch bản/logic | Toàn tập | Mạch truyện, trùng sự kiện, câu thoại vô nghĩa/lệch cảnh, meme đặt đúng đoạn, cao trào/hook, không giảng đạo |
| QC-2 Hình ảnh A | Từng cảnh/clip | STYLE LOCK 3D bán hiện thực (không trôi 2D/anime/2.5D), CHARACTER/WARDROBE LOCK, người biến mất/thêm người, méo mặt/tay chân |
| QC-3 Hình ảnh B | Điểm nối + liên tục | Frame hai phía mọi điểm nối/insert, sổ liên tục (đạo cụ/trang phục/vết thương/bối cảnh), sub một lớp, dấu tiếng Việt, karaoke khớp giọng, không chồng chữ |
| QC-4 Tiếng | Toàn tập | Một lớp tiếng mọi insert, không mất/đè thoại gốc, lip-sync onset khớp miệng, cường độ giọng khớp hành động, LUFS/TP đo thật, nhạc nền không lấn giọng |

## Quy tắc vận hành

1. QC độc lập với builder; QC kiểm chéo kết quả của nhau ở điểm nối và
   đoạn chèn — nơi lỗi trùng sự kiện, lệch bảng giọng, chồng chữ/tiếng,
   tụt âm lượng từng lọt qua.
2. Tự quét toàn tập để tìm lỗi; một lỗi chủ kênh chỉ ra phải rà luôn mọi đoạn
   cùng loại (mọi insert, mọi câu lệnh, mọi điểm nối), không bắt chủ kênh
   chụp/gửi timestamp từng lỗi.
3. Clip QC trượt phong cách/nhân vật thì không ghép vào bản dựng.
4. Bản tạm chỉ gửi khi chủ kênh xin xem trước, ghi rõ chưa qua đủ QC;
   không gọi bản tạm là bản chốt/final.
5. Trước khi gửi: trích frame đầu/giữa/cao trào/kết/credits, decode-scan toàn
   file, đo thông số từ file thật (thời lượng, độ phân giải, fps, bitrate,
   LUFS/TP, SHA-256), ghi phần chưa kiểm được (tai người, ASR…) thành thật.
6. Lỗi tìm thấy: ghi nguyên nhân gốc đo được + cách sửa vào hồ sơ tập;
   sửa xong dựng sạch lại từ base ổn định nếu bản cũ đã vá chồng.
7. Ngoại lệ chủ kênh đã chốt (vd giữ đoạn thủ lĩnh thương nhân/dự tiệc V7)
   ghi trong sổ liên tục; QC đối chiếu theo ngoại lệ đó, không báo lại
   thành lỗi mới và không nhân rộng ngoại lệ.
