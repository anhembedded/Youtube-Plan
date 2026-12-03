# Khung xem trước bản dài tiếng Anh (`long/en/preview`)

Mỗi tệp `Sxx_preview.jpg` là một khung hình của shot `Sxx` trong [`06_VISUAL_STORYBOARD.md`](../06_VISUAL_STORYBOARD.md); trang xem duyệt [`06_VISUAL_STORYBOARD_review.html`](../06_VISUAL_STORYBOARD_review.html) hiện chúng cạnh dòng shot. Có 78 tệp: 77 shot và hai khung cho S01 (`S01a`, `S01b`, xem mục 3).

## 1. Cách làm (không phải bản dựng cuối)

- Dựng bằng `python3 -m vidkit video-frame` (đường OpenCV, `--accel fast`) trên một dự án nháp đặt ngoài repo (`VP-900_long_preview`, thư mục tạm của máy làm việc), mỗi shot một cảnh, khung 1920×1080, ảnh và clip lấy thẳng từ `images/` và `clips/` của video này.
- **Thời gian là ước tính.** Chưa có giọng đọc: phụ đề nháp ghép từ lời `05_SCRIPT.md` với tốc độ 140 từ/phút từ đầu mỗi beat, cắt theo cửa sổ shot của storyboard; giọng giả là nhiễu nhỏ và không được lưu vào repo. Chữ phụ đề trên khung là chỗ giữ chỗ, không phải phụ đề thật. Shot không có lời bắt đầu trong cửa sổ của nó thì tắt phụ đề.
- Mỗi khung lấy ở một thời điểm đại diện trong cửa sổ shot (thường 60 đến 75% độ dài, để các dòng thẻ hiện lần lượt đã hiện đủ). Chuyển động máy, hiện dần và chuyển cảnh không thấy được trên ảnh tĩnh.
- Không thêm `scenes.json` hay dự án nào vào `produce/`. Khi dựng thật phải viết lại `scenes.json` trong dự án chính thức theo giọng thật.
- Các quyết định của Owner được giữ: S01 không nhãn trận và không giờ Mỹ; S48 phương án A (hai lần zoom vào trang); không chân dung AI hay ảnh dựng; thẻ chữ thay chân dung chưa có giấy phép; mọi ảnh giữ dòng nguồn; bản đồ ghi `Schematic`.

## 2. Shot cần hiệu ứng mới (không có hiệu ứng nào làm đúng; khung là bản gần nhất, trung thực)

| Shot | Còn thiếu | Khung đang hiện |
| :--- | :--- | :--- |
| S01 | Theme sa bàn kính chỉ là tập lệnh `war_room_glass.py`, chưa là hiệu ứng của bộ công cụ; `zoom_from` của `map-journey` chạy từ khung chặt ra khung rộng (ngược hướng "hạ từ Đông Nam Á xuống vịnh") | `S01a` bản đồ tối `map-journey` có `zoom_from`; `S01b` cùng bản đồ không `zoom_from` |
| S04, S51, S73 | `split-compare` chia khung trên và dưới, storyboard ghi trái và phải | Hai nửa trên dưới |
| S25, S63, S72 | Thẻ hai cột cạnh nhau | Hai thẻ xếp dọc |
| S26 | Chữ số mờ không khung giấy | Thẻ `info-card` độ mờ 35%, hiện thành hai hộp xám |
| S29 | Chỉnh màu đêm (hạ sáng, giảm màu) cho ảnh | Ảnh gốc, chưa hạ sáng |
| S34 | Vòng sonar lan rộng (`moving-tracks` chỉ chạy trên ảnh có camera) | Chỉ thẻ chữ |
| S53 | Lưới 59 ô, sáu ô sáng (`detail-grid` chỉ có hai ảnh xếp dọc) | Thẻ số `59` và dòng chữ |

Còn thiếu một phần: S33 (clip radar không có chấm lạ, nên không có gì để khoanh bằng `document-highlight`, đã bỏ vòng nhấn); S35 và S36 (`artillery-flash` là quầng sáng toàn khung, không có chớp ở chân trời); S39 (kính lúp `loupe-inset` cần một ảnh, thẻ gõ máy không có); S20 (thẻ không có viền đỏ); S42 (không có con trỏ chạy dọc); S45 và S58 (`map-journey` chỉ vẽ một tuyến, storyboard có hai cung và nhiều vệt máy bay); S51 (không nhấn chữ trên hai trang nửa khung); S74 (không có hai vùng sáng, chỉ có hai điểm và một tuyến).

## 3. Tư liệu thiếu hoặc lệch với storyboard

| Shot | Tệp | Vấn đề |
| :--- | :--- | :--- |
| S46 | `VA-05c_radio-timeline.jpg` | Chữ trong ảnh là tiếng Việt (`Ngày 2/8: liên lạc vô tuyến dày` và dòng chú thích), video tiếng Anh cần bản chữ Anh |
| S77 | `VA-57_cua-lo-beach.jpg` | Ảnh ban đêm có vòng điêu khắc và bãi cỏ, không có sóng hay đường chân trời như storyboard mô tả |
| S28, S75, S76, S61 | `VA-59`, `VA-50`, `VA-55`, `VA-58` | Màu và khí quyển lệch với cột ánh sáng: S28 nắng gắt, không có mây giông; S75 xám mờ, không phải hoàng hôn; S76 có tàu du lịch, không phải mặt nước vắng; S61 trời xanh rực |
| S16, S19 | `VA-14`, `VA-32` | Ảnh gốc nhỏ (679 và 1170 điểm ảnh), phóng lên toàn khung bị mờ, S19 mờ rõ |
| S38, S73 | `VA-13` | Sổ tư liệu không ghi người nào trong ảnh là Herrick; khung dùng người bên trái (mũ có chữ khác người bên phải mang chữ `CO`); cần đối chiếu chú thích gốc của NHHC trước khi dựng |
| S12, S14, S23, S30 | `VA-20b`, `VA-27` | Hải đồ in nền trắng, rất sáng trong khung nền than; nhãn in của hải đồ (ví dụ `Lt Tu Killed`, `Shell Hits MADDOX`, giờ Mỹ) vẫn thấy ở S23 |

## 4. Lỗi thật tìm thấy khi xem từng khung (F-1 đến F-4)

- S02, S21, S59 (F-2, F-3): `object-caption` hiện chữ nhỏ ở sát mép trái, ngoài vùng an toàn, xa vật thể được ghi nhãn; không đọc được ở cỡ điện thoại.
- Mọi bản đồ `map-journey` (S01b, S08, S17, S31, S45, S58, S74) (F-2): tên địa danh và nhãn tuyến nhỏ dưới ngưỡng đọc trên điện thoại.
- Cùng các bản đồ (F-3): thước tỉ lệ và nhãn trục nằm dưới vùng phụ đề; ở S01a bản đồ chỉ chiếm khoảng 30% chiều ngang khung.
- S01a (F-1, F-4): bản đồ nhỏ giữa khung đen, không giống cú hạ độ cao toàn khung; `S01b` lấp đầy khung nhưng mất địa hình và zoom.
- S48, S49, S50, S51, S64 (F-3): dòng nguồn đè lên dòng chữ đầu của trang, và phụ đề chạy qua các dòng chữ của trang tài liệu.
- S04, S51, S73 (F-3): nhãn đo của `split-compare` vẽ lên ảnh hoặc chữ trang (S51 đã bỏ nhãn để tránh).
- S13 (F-3): thẻ nguồn dài hai dòng sát ba thẻ `Warning shot`; đã dời thẻ xuống, vẫn đông phần trên khung.
- S19 (F-1): ảnh VOV phóng lớn thành mảng đen trắng mờ, mắt không tìm được tàu.
- S26 (F-1, F-4): hai hộp xám thay cho hai chữ số mờ trên nền đen.
- S29 (F-4): ảnh sáng ban ngày trong khi dòng định vị ghi `NIGHT`.
- Thẻ nguồn `source-tag` (mọi shot có thẻ): nhãn mặc định bằng tiếng Việt (`ẢNH`, `LỜI KỂ`, `HỒ SƠ`); khung này đã đặt `badge` tiếng Anh, `scenes.json` thật phải làm tương tự.

Các khung còn lại không có lỗi bố cục hay chữ đáng ghi thêm ở bốn câu hỏi, ngoài các điểm ở mục 2 và 3.

## 5. Cập nhật khung ngày 2026-11-21

Đã thay các khung S01a, S01b, S02, S04, S21, S25, S26, S28, S29, S34, S35, S36, S38, S39, S42, S45, S46, S51, S53, S58, S59, S63, S72, S73, S74 và S77. S45 dùng hai cung sơ đồ; S58 dùng nhiều vệt minh họa, không phải tọa độ hành trình lịch sử. S46 là thẻ tiếng Anh; S28 và S77 dùng VA-52. Chú thích NHHC xác nhận Herrick ở bên trái VA-13 ([SRC-396](../../../../../Evidence/SRC-396.txt)).

Các khung khác vẫn là bản xem trước cũ, không mặc định đã sửa theo các hiệu ứng mới. Chuyển động, phụ đề, vùng an toàn và nguồn phải kiểm lại trên video có giọng thật. Thời điểm và phụ đề ở đây là ước tính.

## 6. Xử lý các shot còn mở ngày 2026-11-21

- S12, S14, S23, S30: giảm sáng hải đồ trước khi vẽ tuyến minh họa. S23 dùng bản sao VA-20c đã che nhãn và giờ; giữ VA-20b gốc, có thẻ phân biệt lời kể Bột với hải đồ Mỹ. Đã xem sáu thời điểm từ 215,1 đến 224,8 giây của bản nháp.
- S20: thêm viền đỏ trầm quanh thẻ. S33: khoanh chấm sáng có trong clip minh họa ở đầu shot; không coi là hình radar lịch sử.
- S51: nới vùng hai trang, tô nhấn hai cụm và đặt hai dòng nguồn ngoài phần chữ chính; đã xem khung 1920 × 1080. Cần kiểm mức đọc được và giao thoa phụ đề sau khi có giọng thật.

## 7. Hoàng Sa và Trường Sa

S01a mở bằng bản đồ rộng có nhãn Hoàng Sa (Paracel) và Trường Sa (Spratly), sau đó hạ xuống vịnh Bắc Bộ ở S01b. S45 cũng bao gồm hai quần đảo. Vị trí nhãn là điểm đại diện sơ đồ, không phải hình dạng đầy đủ từng đảo; các bản đồ cận vịnh không mở rộng ra ngoài khung. Kiểm lại chuyển động và phụ đề khi dựng với giọng thật.
