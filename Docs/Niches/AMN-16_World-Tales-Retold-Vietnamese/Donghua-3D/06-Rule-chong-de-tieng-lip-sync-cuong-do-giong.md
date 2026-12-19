# Rule chống đè tiếng, giữ thoại gốc, lip-sync, cường độ giọng

Áp dụng cho mọi tập Donghua 3D AMN-16, đặc biệt khi chèn thoại/meme mới vào
bản đã có tiếng gốc. Bài học gốc: bản tạm Ali Baba V7 từng có meme “cạp đất”
hai lớp tiếng chồng nhau và thủ lĩnh hô “Vừng ơi mở ra” yếu như nói lén —
chủ kênh bắt lỗi, rule này ghi để không lặp lại.

## 1. Một lớp tiếng duy nhất, không mất thoại gốc

1. Thoại thêm vào chỉ đặt trên **clip im lặng riêng** hoặc **khoảng lặng thật**
   đã đo; thoại gốc phía sau **đẩy lùi nguyên vẹn**, không cắt mất câu nào,
   không chồng lên tiếng gốc.
2. Cấm lồng giọng mới đè lên đoạn còn giọng gốc/nhạc có giọng ẩn (bed tách
   từ đoạn có thoại dễ còn lớp giọng mờ bên dưới — phải dùng bed nhạc sạch
   và kiểm phổ/ASR đoạn insert).
3. Mỗi insert: chỉ giọng mới + nhạc nền sạch duck dưới giọng; clip hình chèn
   không mang audio gốc vào mix.
4. Điểm cắt phải nằm trong khoảng lặng đã đo (RMS/onset); cắt rơi giữa câu
   thì dời vào khoảng lặng gần nhất và ghi số đo chứng minh, tổng thời lượng
   thoại gốc không đổi.
5. Phụ đề karaoke của câu chèn khóa theo onset/offset giọng đo thật; không
   chồng chữ với sub gốc, một lớp chữ duy nhất trên hình.
6. Dựng sạch một lần từ base ổn định + clip mới; không vá chồng lên bản test
   đã chồng tiếng/chữ, không ghi đè source gốc.
7. Một lỗi đè tiếng ở một insert = rà **toàn bộ** insert/câu chèn cùng loại
   trong tập trước khi giao, không chờ chủ kênh chụp từng lỗi.

## 2. Lip-sync

1. Câu nói thành tiếng: nhân vật nói phải có mặt trong khung, miệng cử động
   khớp nhịp và onset từng cụm; đo miệng trên clip (khép/mở theo thời gian)
   trước khi đặt giọng, retime/slow-motion đoạn miệng nếu cần thêm cụm thoại
   (cách làm CHIEF-01 “Vào hang!” trong báo cáo v12).
2. Lời người dẫn: nhân vật diễn biểu cảm/hành động, không nhép miệng.
3. Suy nghĩ nội tâm: miệng khép, giọng vang vọng, sub nghiêng phân biệt rõ;
   cấm gắn nhãn suy nghĩ cho câu đáng lẽ nói thành tiếng để né lip-sync.
4. Clip nguồn cho thoại nhân vật: mặt trung/cận 3/4, miệng rõ, dư ít nhất
   ~1s ổn định đầu/cuối để cắt nối (yêu cầu ghi sẵn trong prompt file 04).

## 3. Cường độ giọng khớp hành động

1. Hô lệnh/quát/mở cửa thần chú: hô lớn, uy quyền, dứt khoát — đo LUFS/RMS
   so với đoạn kề, không để câu hô nhỏ/yếu hơn lời người dẫn xung quanh.
2. Hoảng loạn, thì thầm, đe dọa, van xin… mỗi trạng thái có cường độ riêng;
   ghi nhãn biểu cảm/cường độ/điểm ngắt cho từng dòng thoại trong hồ sơ giọng.
3. Một nhân vật một giọng cố định toàn tập (voice lock trong sổ liên tục);
   thay câu yếu bằng cùng giọng đó, giữ sub/timing gốc, crossfade ngắn,
   nhạc sạch duck dưới giọng.
4. Kiểm tra sample rate thật của file giọng trước mọi pitch-shift/resample;
   không pitch-shift khi không cần.
5. Chưa nghe kiểm bằng tai người/ASR thì ghi rõ “chưa kiểm” trong báo cáo,
   không tuyên bố đạt.

## 4. Âm lượng tổng

Loudness toàn file khoảng -14 LUFS, true peak ≤ -1 dBFS, đo trên file thật
sau render; insert không lệch rõ so với đoạn kề (báo cáo v12 ghi LUFS từng
insert và 10s trước/sau để đối chiếu).
