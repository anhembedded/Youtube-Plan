# 06 — Đạo diễn trang truyện
<!-- LAYOUT: SECTIONS -->

## 1. Tập và đầu vào

- **Tập, sequence và tỷ lệ xuất:** [Mã tập, đoạn được giao, 16:9 hoặc 9:16 và vùng an toàn]
- **Kịch bản hiện hành:** [Đường dẫn và phiên bản hoặc mốc khóa]
- **Hình thức đã chọn:** [Quyết định, brief hoặc điều khoản kênh áp dụng cho đoạn này]
- **Mỹ thuật hiệu lực:** [Rule kênh, phần riêng của tập nếu có, mẫu đã duyệt và chi tiết cần học]
- **Nguồn cue:** [Mã take/Tnn đã có, bản đọc tạm hoặc lời/hành động neo khi chưa có tiếng]
- **Phụ thuộc còn mở:** [Tập tin hoặc quyết định thiếu, trang chịu ảnh hưởng, người hoặc bước xử lý. Ghi điều đã thống nhất riêng với điều cần xác nhận.]

## 2. Trang truyện

Lặp khối dưới cho mỗi trang. Dùng cùng mã trang, panel và hình ở cả phần bố cục, prompt và chuyển động.

### Trang [PG01] · [Tên nhịp] · [S01 nếu có]

- **Chuyển biến:** [Người xem hiểu hoặc cảm thấy gì ở đầu và cuối trang]
- **Nhịp kịch bản:** [Bnn, cụm lời hoặc hành động neo, khoảng thời gian đo hoặc tạm tính]
- **Bố cục và thứ tự đọc:** [Panel chính, các ô phụ, khoảng hở giữa ô, thứ tự xuất hiện, chi tiết phải chừa cho phụ đề hoặc chữ hậu kỳ]
- **Trạng thái đầu và cuối:** [Các ô/lớp đang thấy, vị trí và độ che. Dùng hộp quy theo khung x/y/w/h từ 0 đến 1 hoặc đa giác nếu cần dựng đúng hình học.]
- **Nối trang:** [Trạng thái hình và âm từ trang trước, điểm cắt sang trang tiếp]

#### Panel [PG01-A]

- **Vai trò:** [Thiết lập, đối lập, phản ứng, tiết lộ, hệ quả hoặc giữ nhịp]
- **Dàn cảnh:** [Nội dung nhìn thấy, cỡ cảnh, điểm nhìn, hướng nhìn, hành động/pose đầu và cuối]
- **Đọc và che:** [Vị trí, vùng cần giữ nguyên, chi tiết xuất hiện ngay hoặc để lộ sau]
- **Hình sử dụng:** [Mã hình bên dưới hoặc hình đã có. Ghi lớp nào độc lập.]

#### Hình [PG01-ART01]

- **Đích sản xuất:** [Tên tệp, panel đích và ảnh toàn trang / ảnh một ô / chỉnh pose / nền sạch / lớp hoặc mask rời]
- **Tham chiếu:** [Phiên bản của ảnh neo, nhân vật, địa điểm hoặc mẫu chất liệu. Chỉ rõ công dụng từng mẫu.]
- **Ràng buộc:** [Tỷ lệ và crop, continuity, khoảng mở rộng, alpha/mask, vùng chữ hậu kỳ, quy định minh họa nếu có]
- **Prompt dùng để tạo hình:** [Prompt hoàn chỉnh có thể đưa vào công cụ. Với hình đã có, ghi tệp và cách crop/tách cần thiết.]

#### Chuyển động [PG01-M01]

- **Đối tượng và tài sản:** [Mã panel, hình, lớp hoặc chữ. Ghi quan hệ chồng lớp.]
- **Cue và thời gian:** [Tnn/cụm neo hoặc hành động, offset, thời gian chuyển và thời gian giữ. Ghi rõ mốc đo hoặc tạm.]
- **Trạng thái đầu → cuối:** [Vị trí/crop/pose, hướng đi hoặc kiểu lộ, phần ở lại và phần bị che]
- **Ánh xạ khi dựng:** [Thao tác Vidkit đã đối chiếu, hoặc khoảng trống năng lực và cách thay thế giữ cùng dụng ý]
- **Kiểm khung:** [Đầu, giữa, cuối chuyển động, thứ tự nhìn, vùng chữ và chi tiết cần đọc]

## 3. Bàn giao

- **Cho người tạo hình:** [Mã và tệp cần tạo, phụ thuộc chưa có, prompt nào đã sẵn sàng]
- **Cho Vidkit:** [Trang, thứ tự panel, lớp cần nhập, các cue cần khoá lại khi có take]
- **Ráp thử và duyệt:** [Chưa ráp / link đoạn ráp thử và trạng thái kiểm. Khi có chỉ đạo hình xong, bước sau nhận trang, prompt và cue theo hồ sơ của tập.]
