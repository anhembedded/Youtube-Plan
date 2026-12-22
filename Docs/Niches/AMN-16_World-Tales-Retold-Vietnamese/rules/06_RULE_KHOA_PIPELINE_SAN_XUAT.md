# Rule khóa pipeline sản xuất — AMN-16 (chốt 2026-12-21)

Chủ kênh duyệt khóa pipeline ngày 2026-12-21. Mục đích: mỗi cổng đạt mới đi tiếp,
tránh sửa vòng vòng, tránh nhân lỗi của đoạn test ra toàn tập. Áp dụng mọi tập,
mọi ngôn ngữ (ưu tiên tiếng Việt → tiếng Nhật → tiếng Anh; bản Nhật luôn kèm bản
Việt song song cho chủ kênh duyệt). Video ảnh tĩnh mỹ thuật/comic-panel, không 3D,
trừ khi chủ kênh ra lệnh riêng.

## Sơ đồ pipeline (7 cổng)

```
Cổng 0 Khóa brief → Cổng 1 Script → Cổng 2 Neo + bối cảnh + inset
→ Cổng 3 Mẫu giọng → Cổng 4 Test 30s ngang + dọc → Cổng 5 QC độc lập
→ Cổng 6 Nhân toàn tập → Final vidkit → Đóng gói/đăng (chủ kênh duyệt)
```

Không bỏ cổng. Cổng sau không được dùng để sửa lỗi đáng lẽ phải bắt ở cổng trước.
Lỗi phát hiện ở cổng nào thì quay về đúng cổng đó sửa, sửa đúng đoạn lỗi rồi ghép
lại, không dựng lại nguyên tập nếu không cần.

## Cổng 0 — Khóa brief

- Xác nhận kênh, ngôn ngữ, tên kênh chính xác trước khi render; không tự đặt tên
  kênh, tên người sáng tác hay ngày tháng chưa có nguồn.
- Khóa khung kể trước khi viết: nhân vật trung tâm là ai, người dẫn là ai, nhân
  vật khung/người chứng là ai. Ví dụ Làm Đĩ: Huyền trung tâm, Quý là khung gặp
  lại/người chứng, người dẫn "tôi" là bạn của Quý kể lại từ cuốn vở của Huyền,
  không tự đặt tên cho người dẫn khi truyện không nêu tên.
- Đọc rule/dossier/meme CSV mới nhất trong repo trước khi viết; ghi revision đã kiểm.
- Làm xong tập đang dở trước khi nhảy tập mới, trừ khi chủ kênh nói rõ làm song song.

## Cổng 1 — Script

- Truyện là chủ đề, kiến thức chỉ đóng khung, kỹ thuật phục vụ truyện. Video dài
  56–72 cảnh; không nén cảnh để kịp số lượng.
- Người dẫn là trục tuyến tính: nói rõ ai, ở đâu, chuyện gì, vì sao; thoại nhân
  vật dồn ở điểm nút, cảnh khóa tối thiểu 3 lượt thoại, thoại mượt đủ ý.
- Hài duyên dáng/châm biếm + bi kịch cuốn hút theo chất riêng từng tập; meme đại
  chúng chọn lọc chủ yếu ở lời người dẫn, không phá cao trào/bi kịch, không giảng đạo.
- Hook quảng cáo cường điệu mà đúng truyện ngay giây đầu, chữ lớn, cắt nhanh, câu
  hỏi treo gây tò mò, chưa lộ nguyên nhân/kết cục. Tên tác giả (nếu có) ở intro
  và credits.
- Mỗi dòng thoại có thẻ biểu cảm/cường độ/điểm ngắt và phân loại [THOẠI] /
  [SUY NGHĨ] / [DẪN] trước khi lồng tiếng.
- Script phải qua kiểm tra nghe một lần kể lại được; chủ kênh duyệt script/khung
  trước khi làm neo và giọng hàng loạt.

## Cổng 2 — Neo nhân vật + bối cảnh + inset (duyệt hình trước khi ghép)

- Mỗi nhân vật, kể cả vai phụ và người dẫn, phải có hình neo thiết kế sạch nhiều
  góc (toàn thân trước/nghiêng/3/4/sau, cận mặt, tư thế hành động) kèm vật dụng
  của nhân vật. Thiếu neo nhân vật nào thì không sản xuất cảnh có nhân vật đó.
- Neo lấy dữ liệu mặt/dáng/trang phục thật từ nguồn/clip rồi thiết kế lại, không
  bịa nhân vật khác. Không gửi sheet cắt khung phim hay ảnh chụp màn hình làm neo.
- Neo bối cảnh/hình nền đầy đủ mọi cảnh xuất hiện trong kịch bản, có bảng đối
  chiếu cảnh → bối cảnh (ví dụ 64/64 cảnh).
- Inset chi tiết vẽ riêng theo đúng timeline/kịch bản/script, theo cách thể hiện
  AMN-15 (panel comic, notebook/sticky note, banner giấy ấm, thẻ tiến độ/câu hỏi,
  màu ấm) nhưng nội dung theo AMN-16. Inset chỉ khi bổ sung thông tin hình chính
  chưa có (quan hệ/phả hệ, vật chứng, chi tiết khó thấy, mốc tiến độ, câu hỏi
  treo); hình chính đã thể hiện rõ thì không thêm inset thừa.
- Inset quan hệ/gia phả: nhân vật được nói tới đặt trung tâm (đoạn bố có hai vợ
  thì ông bố trung tâm, hai vợ hai bên, con là nhánh dưới), mặt đúng neo từng
  người, đường line nối đúng quan hệ (vợ bé không nối trực tiếp xuống con của vợ
  cả). Line sai = fail dù hình đẹp.
- Hình cảnh/inset phải được duyệt mẫu trước khi ghép vào video; không dán sheet
  neo vào phim, không crop hình chính gọi là inset, không chữ trên sheet trong phim.
- Mặt/trang phục/vật dụng trong mọi cảnh khóa đúng neo; hình trôi khỏi neo là lỗi
  phải sửa trước khi qua cổng.

## Cổng 3 — Mẫu giọng (duyệt ngắn trước, nhân sau)

- Một giọng khóa cố định cho mỗi nhân vật, một bảng khóa giọng duy nhất cho cả tập.
- Chuẩn giọng: diễn cảm xúc và luyến láy thật (ngân/nhấn từ khóa, cao độ lên
  xuống), không phẳng/gây ngủ, không kéo chậm cả câu để giả cảm xúc. Thẻ biểu
  cảm phải thực sự đi vào lúc sinh giọng, không một tốc độ/cao độ/âm lượng cố
  định cho cả tập.
- Chuẩn hóa âm lượng từng dòng: thì thầm vẫn nghe rõ trên mức trung bình, hô
  không vỡ; điểm nối khử sạch tiếng tách tạch (adeclick/fade/crossfade).
- Quy trình duyệt: mẫu ngắn một vai → chủ kênh duyệt → mẫu tất cả vai → duyệt mới
  thay/nhân toàn tập. Sửa đúng lỗi chủ kênh nêu, giữ nguyên phần đã được khen.
- Đo thời lượng thật từng dòng kể cả hook; timeline hình/sub/karaoke khóa theo
  thời lượng giọng thật. Hình/inset hiện đúng onset giọng, không đi nhanh hơn giọng.

## Cổng 4 — Test 30 giây ngang + dọc

- Ghép đoạn test khoảng 30 giây đầy đủ (intro + một đoạn nút thắt) có giọng, sub
  karaoke một lớp màu cố định theo vai, nhạc gốc, panel/inset đúng chuẩn, trước
  khi nhân toàn tập. Test 720p, nói rõ độ phân giải và công cụ dựng trong tin giao.
- Xuất hai loại: ngang cho YouTube, dọc cho TikTok/Shorts. Bản dọc thiết kế lại
  bố cục từ ảnh gốc, không crop từ bản ngang; thumbnail ngang/dọc cũng thiết kế
  riêng, JPG/PNG.
- Intro gây tò mò: câu hỏi treo, cắt nhanh, chữ lớn, chưa lộ kết; trục nhân vật
  trung tâm rõ ngay trong intro.
- Chủ kênh duyệt test về dễ hiểu, hook, hài/bi kịch, nhịp, giọng, hình. Chưa duyệt
  thì không nhân toàn tập, không render final.

## Cổng 5 — QC độc lập

- Tối thiểu 2 vòng QC độc lập trước đóng gói; sửa lỗi theo lệnh chủ kênh dùng 6 QC
  độc lập theo sát: (1) script/logic, (2) hình/nhân vật đúng neo, (3) bối
  cảnh/inset/line quan hệ, (4) sub/karaoke, (5) giọng/nhạc, (6) kỹ thuật file.
- Cả các QC phải đạt trên cùng một file (cùng SHA-256) mới giao; QC tự quét toàn
  tập, không để chủ kênh chụp từng lỗi. Một lỗi được chỉ ra phải rà luôn đoạn cùng loại.
- Kiểm: một lớp sub duy nhất không chồng chữ, đủ dấu tiếng Việt, karaoke không
  chạy trước giọng, loudness khoảng −14 LUFS đo từ file thật, nhạc gốc 10–15%
  trong mix thật, decode toàn file không lỗi, H.264 High/yuv420p cho Windows,
  khung đầu/giữa/cao trào/kết/credits.
- Nói thẳng phần chưa kiểm được, ví dụ chưa QC nghe bằng tai người, test dựng
  ffmpeg tương đương chưa chạy vidkit.

## Cổng 6 — Nhân toàn tập và final

- Chỉ nhân toàn tập sau khi test 30s được duyệt. Giữ nguyên script/giọng/hình đã
  duyệt; đoạn mới theo đúng chuẩn đã khóa ở test.
- Final 1920×1080 (dọc 1080×1920) dựng trên vidkit; ffmpeg tương đương chỉ khi
  vidkit không chạy được và phải ghi rõ trong báo cáo. Render final một lần từ
  source gốc nét nhất, không phóng từ bản test thấp.
- Sửa lỗi sau final: sửa đúng đoạn lỗi rồi ghép lại, QC lại đoạn sửa và hai điểm
  nối; không vá chồng lên bản đã chồng chéo, không ghi đè source gốc.
- Funnel Shorts/TikTok sau khi long được duyệt: 2–3 Short dọc mỗi long, link video
  dài ở mô tả/bình luận/related khi nền tảng cho phép.
- Chủ kênh duyệt bản final trước khi đăng. Mặc định không dành cho trẻ em, khai
  báo AI = Yes; không ghi chữ "Minh họa do AI vẽ" lên khung hình.

## Đóng gói và lưu trữ

- Giao video + thumbnail + thông tin đăng cùng một gói; file lớn chia sẵn phần MP4
  đánh số kèm gói ghép một chạm trên Windows.
- Drive là kho chính: gói đầy đủ source gốc (script, prompt nguyên văn, neo nhân
  vật/bối cảnh/inset, ledger liên tục, hình/clip gốc, giọng, nhạc, sub, dữ liệu
  build/QC, chỉ mục SHA-256; thiếu mục nào ghi rõ). GitHub giữ text/script/rule,
  không giữ media lớn; dữ liệu để mở xem phải giao trực tiếp/Drive.
- Chống nội dung sử dụng lại 3 ngôn ngữ: mỗi ngôn ngữ bản địa hóa thật (script,
  giọng, nhịp, chữ trên hình, thumbnail, tiêu đề/mô tả riêng), đổi 20–30%
  hình/inset/góc, đăng lệch ngày, không cùng tập khác kênh trong cùng tuần.
- Git workflow: push branch lên fork VoTaTuan/Youtube-Plan trước, mở PR, chủ kênh
  merge, rồi đồng bộ upstream anhembedded/Youtube-Plan. Không push thẳng main ở
  bất kỳ repo nào, không force/Discard.

## Cấm

- Bỏ cổng duyệt để kịp tiến độ; nhân toàn tập khi test chưa duyệt.
- Bịa nhân vật/mặt mới khi đã có neo; dùng nhân vật sai làm placeholder.
- Inset thừa lặp lại điều hình chính đã rõ; inset crop từ hình chính; dán sheet
  neo vào phim.
- Giọng phẳng một tốc độ/cao độ cho cả tập; thẻ biểu cảm không vào TTS.
- Crop bản ngang thành bản dọc; crop thumbnail ngang thành dọc.
- Gọi bản test là final; nói "xong/đạt chuẩn" trước khi QC độc lập đạt.
