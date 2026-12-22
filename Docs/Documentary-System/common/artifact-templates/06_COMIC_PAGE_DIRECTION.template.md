# 06 — Đạo diễn trang truyện
<!-- LAYOUT: SECTIONS -->

## 1. Tập và đầu vào

- **Tập, sequence và tỷ lệ xuất:** [Mã tập, đoạn được giao, 16:9 hoặc 9:16 và vùng an toàn]
- **Kịch bản hiện hành:** [Đường dẫn và phiên bản hoặc mốc khóa]
- **Hình thức đã chọn:** [Quyết định, brief hoặc điều khoản kênh áp dụng cho đoạn này]
- **Mỹ thuật hiệu lực:** [Rule kênh, phần riêng của tập nếu có, mẫu đã duyệt và chi tiết cần học]
- **Nguồn cue:** [Mã take/Tnn đã có, bản đọc tạm hoặc lời/hành động neo khi chưa có tiếng]
- **Phụ thuộc còn mở:** [Tập tin hoặc quyết định thiếu, trang chịu ảnh hưởng, người hoặc bước xử lý. Ghi điều đã thống nhất riêng với điều cần xác nhận.]

### Phân tích cảnh (bắt buộc trước mọi bố cục)

- **Câu hỏi kịch tính:** [Điều thật sự được đặt cược dưới chủ đề thoại]
- **Muốn và giấu:** [Mỗi nhân vật muốn gì, giấu hoặc không nói được điều gì]
- **Dịch chuyển nhận thức:** [Khán giả biết/cảm gì trước cảnh, phải thay đổi gì sau cảnh]
- **Điểm chuyển cảm xúc:** [Chuyển ở chữ hoặc khoảng lặng nào]
- **Cấm lặp thoại:** [Điều thoại đã nói đủ, hình và tiếng không được minh họa lại]
- **Chiến lược hình/tiếng:** [Bổ sung, phản biện, hay giấu thông tin; chỗ show don't tell; bài test tắt tiếng]

### Hành trình qua các trang

[Dùng cho đoạn có nhiều trang. Ghi chặng và dải trang, câu hỏi hoặc cảm xúc lúc vào, chuyển biến chính và điều người xem mang sang chặng tiếp.]

## 2. Trang truyện

Lặp khối dưới cho mỗi trang. Mỗi chuyển cảnh mở bằng một slide toàn cảnh establishing, mỗi trang có một master hoàn chỉnh và một tệp crop từ master cho mỗi panel. Số trang theo chuyển cảm xúc, số grid theo nhiệm vụ kịch tính; không một câu thoại một ô.

### Trang [PG01] · [Tên nhịp] · [S01 nếu có]

- **Slide toàn cảnh establishing:** [Không gian và nhiệt màu mở cảnh, giữ 2–4 giây, lia/zoom chậm, âm không gian; tái sử dụng bối cảnh đã duyệt nếu hợp]
- **Chuyển biến:** [Người xem hiểu hoặc cảm thấy gì ở đầu và cuối trang]
- **Nhiệm vụ từng grid:** [Thiết lập, chuyển, phản ứng, vật chứng, giấu, hoặc giữ lặng; grid không nhiệm vụ thì cắt]
- **Nhịp kịch bản:** [Bnn, cụm lời hoặc hành động neo, khoảng thời gian đo hoặc tạm tính]
- **Chọn bố cục vì:** [Ý kể cụ thể cần làm rõ và vì sao ưu tiên toàn cảnh + ô chen, cặp ô xiên, hai mảng đối chiếu có ô nối, lưới đều hoặc toàn trang. Nếu đổi bố cục, người xem hiểu khác ở đâu?]
- **Bố cục và thứ tự đọc:** [Điểm nhìn đầu tiên, panel chính/phụ, vai trò của mép xiên hoặc ô chồng, khoảng hở, thứ tự mắt đọc và cue tương ứng, vùng chừa chữ hậu kỳ]
- **Các trạng thái lộ ô:** [Ô/lớp đang thấy lúc vào trang, ô được thêm hoặc mất theo từng cue, lúc cần thấy trang hoàn chỉnh hoặc phóng riêng một ô. Ghi hộp hay đa giác bố cục dự kiến nếu cần.]
- **Nối trang:** [Trạng thái hình và âm từ trang trước, điểm cắt sang trang tiếp, cue nhạc/ambience tiếp tục, đổi hoặc lặng nếu có]
- **Cue âm thanh:** [Mã cùng điểm neo trong `06b_AUDIO_DESIGN.md` · âm dẫn, trùng hay theo sau lúc lộ ô · âm nào giữ qua trang]

#### Panel [PG01-A]

- **Vai trò:** [Thiết lập, đối lập, phản ứng, tiết lộ, hệ quả hoặc giữ nhịp]
- **Dàn cảnh:** [Hình tĩnh của ô, cỡ cảnh, điểm nhìn, ánh mắt, tư thế và chi tiết kể chuyện]
- **Đọc và che:** [Vị trí, vùng cần giữ nguyên, chi tiết xuất hiện ngay hoặc để lộ sau]
- **Crop từ master:** [Mã và phiên bản master, rect hoặc các đỉnh đa giác đo trên ảnh đã nhận, tên tệp crop và alpha mask nếu cần. Ghi Chưa đo khi mới có bố cục dự kiến.]
- **Chồng lớp và vùng khuất:** [Ô nằm trên/dưới theo z-order, phần bị che trong master, không gian trước khi lộ ô trên và trạng thái nào phải giữ mask. Nếu mép xiên/ô chồng mở ra vùng không có pixel nguồn, ghi cách đổi chuyển động hoặc dùng cut.]

#### Master [PG01-MASTER]

- **Đích sản xuất:** [Tên tệp PNG của trang đầy đủ, tỷ lệ và kích thước cần để crop còn rõ ở cỡ dựng.]
- **Tham chiếu:** [Ảnh neo, nhân vật, địa điểm hoặc mẫu chất liệu và vai trò từng mẫu.]
- **Prompt dùng để tạo hình *(tùy chọn khi công cụ đọc trực tiếp đặc tả đạo diễn)*:** [Một prompt hoàn chỉnh cho toàn trang (nếu công cụ cần), hoặc ghi theo `Panel`/`Bố cục` + `Tham chiếu` bên trên để tránh lặp văn.]
- **Phiên bản và kiểm crop:** [Master đã chọn và số ô đủ, bảng crop đo lại, panel cần sửa hoặc phóng toàn màn.]

#### Chuyển động [PG01-M01]

- **Đối tượng:** [Crop panel từ master, trang hoàn chỉnh, hoặc lớp thoại/caption. Với thoại, ghi nguyên văn nội dung hiển thị và panel/điểm neo.]
- **Cue và thời gian:** [Tnn/cụm neo hoặc hành động, offset, thời gian chuyển và thời gian giữ. Ghi rõ mốc đo hoặc tạm.]
- **Trạng thái đầu → cuối:** [Cách ô lộ, đổi cỡ, đứng hoặc chuyển tiêu điểm. Với thoại, ghi cách hiện, giữ và tắt theo cue.]
- **Ánh xạ khi dựng:** [Thao tác Vidkit đã đối chiếu, hoặc khoảng trống năng lực và cách thay thế giữ cùng dụng ý]
- **Kiểm khung:** [Trước, giữa và sau cue, mép xiên, vùng chồng, điểm chạm giữa hai ô, chữ và chi tiết cần đọc. Đối chiếu trạng thái ghép cuối với master.]

## 3. Phản biện đạo diễn

- **Lượt xem:** [Đọc storyboard hoặc xem animatic · trang và hai đầu nối đã kiểm · tỷ lệ đích]
- **Phát hiện:** [Mã trang/panel/cue · người xem dễ hiểu hoặc bỏ lỡ điều gì · bằng chứng từ bố cục hay khung hình]
- **Phương án và quyết định:** [Ô/cue nào giữ, bỏ hoặc sửa · phương án còn lại ở trang trọng điểm nếu có · vì sao cách chọn phục vụ đúng hiệu ứng]
- **Điểm kiểm lại khi ráp:** [Điều bắt buộc thấy trước, ở giữa và sau cue · trang hoặc lớp còn phụ thuộc · ghi rõ nếu mới rà trên storyboard]

## 4. Bàn giao

- **Cho người tạo hình:** [Mỗi trang một tên tệp master và một prompt, kèm ảnh tham chiếu.]
- **Cho Vidkit:** [Master, các crop xuất từ master, thứ tự lộ ô, lớp chữ thoại và các cue cần khoá lại khi có take.]
- **Ráp thử và duyệt:** [Chưa ráp / link đoạn ráp thử và trạng thái kiểm. Nếu đoạn trọng điểm đi qua hai trang, xem hai trang liền nhau để kiểm nghĩa và nhịp ở điểm nối.]
