# S-1 — Danh sách 20 hiện vật châu Á cho một loạt thử (AMN-8)

| Field | Value |
| :--- | :--- |
| Version | 1.1 (2026-11-07): thêm tiêu chí lọc góc nhìn biên tập (D-036) · 1.0 (2026-11-04) |
| Status | Done: danh sách lập từ dữ liệu thật của bảo tàng (SRC-149) |
| Kiểm | A11 ([Discover AMN-8 §8b](Discover.md), §8b); R-15 ([Approach §7](../../../Project-Management/Initiation-phase/Approach.md#7-risk-register)) |
| Task | [EPIC-006A](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006A_s1-object-shortlist.md) |
| Mở rộng | [S-1b](S1b_vietnam-war-objects.md): hiện vật chiến tranh liên quan tới Việt Nam ở các bảo tàng khác (2026-11-10) · [Kho ứng viên tổng hợp `Object-Pool/`](Object-Pool/README.md) (theo dõi trạng thái đã dùng/chưa dùng & các món mới kiểm) |
| Next step | Đọc tại [Object-Pool/README.md](Object-Pool/README.md) để chọn hiện vật chưa dùng, rồi mở video thử tiếp theo |

## At a glance
| | |
| :--- | :--- |
| Kết quả | **A11 Holds**: 20 hiện vật của Cleveland Museum of Art, cả 20 ghi giấy phép CC0 trong dữ liệu của bảo tàng, ảnh tải được, nguồn gốc có ghi chép trước 17/11/1970, 10 loại vật, 5 vùng |
| Điểm yếu | Mạch Việt Nam mỏng: chỉ 2 trên 20 là hiện vật Việt Nam. phần lớn hiện vật Việt Nam của Cleveland không đạt quy tắc nguồn gốc (AMN-8 DS-10) |
| Không làm | Chưa đọc nguồn thứ hai cho từng hiện vật: việc của từng kịch bản (S-2, R-14). Chưa kiểm bảo tàng khác |
| Owner | Dùng ảnh bảo tàng là tư liệu bên thứ ba; owner đã cho phép ảnh CC0 ([D-014](../../../Decisions/D-014_allow-cc0-museum-images.md)). Danh sách này không cần owner duyệt thêm |

## 1. Cách lập
- **Nguồn dữ liệu:** API Open Access của Cleveland, lọc `cc0=1` và `has_image=1`, tìm theo tên sáu nước, mỗi lần 25 bản ghi; 413 hiện vật khác nhau (Fact, SRC-149). Cleveland ghi ảnh và dữ liệu là CC0 (Fact, SRC-127). Giấy phép đọc ở **từng bản ghi** (trường `share_license_status`), không suy từ chính sách chung.
- **Quy tắc nguồn gốc:** hiện vật được chọn khi bảo tàng có nó trước 17/11/1970, hoặc bản ghi nêu người sở hữu ở ngoài nước gốc trước ngày đó. Đây là mốc Công ước UNESCO 1970 mà các bảo tàng Mỹ dùng khi mua cổ vật (Fact, SRC-148, Allen Memorial Art Museum). Dự án áp quy tắc này cho **mọi** hiện vật, kể cả tranh và đồ dùng, chặt hơn mức bảo tàng áp cho đồ khảo cổ.
- **Loại ra:**
  - 4 bản ghi có tên người buôn bị nêu trong các vụ trả cổ vật (Latchford, Kapoor, Art of the Past, Nancy Wiener, SRC-135).
  - Mọi tượng Phật: đây là tượng thờ của một tôn giáo còn đang được thờ, nên rủi ro xúc phạm khán giả cao hơn lợi ích. Toàn bộ hiện vật Thái Lan đạt quy tắc nguồn gốc đều là tượng Phật, nên Thái Lan không có mặt trong danh sách.
  - Hài cốt người.
  - Một chén bạc hình bè (1977.7): bản ghi cho thấy nó từ bộ sưu tập của vua Càn Long sang tay một tướng Anh năm 1860 hoặc 1861 (SRC-149). Chưa kiểm hoàn cảnh chuyển giao, nên tạm không dùng (R-15).
- **Đa dạng:** chọn để không có hai video cùng dạng chuyện liên tiếp (R-16).
- **Tiêu chí biên tập khi chọn vật làm video ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)):** một hiện vật trong danh sách chỉ được chọn làm video khi có một câu hỏi, chi tiết trực quan hoặc góc nhìn bị bỏ qua giúp người xem nhận ra một lớp ý nghĩa mới về con người và văn hóa (*"A new way of seeing"*), kèm đủ bằng chứng từ ít nhất hai nguồn để kể có trách nhiệm; không chọn vật chỉ để đọc lại thông tin danh mục.

## 2. Danh sách
Cả 20 bản ghi: giấy phép CC0, ảnh tải được (HTTP 200, 2026-11-04). Bản ghi đầy đủ, gồm đường nguồn gốc, ở SRC-149. Cột "Góc kể" là gợi ý của trợ lý từ dữ kiện của bảo tàng, chưa phải kịch bản.

| # | Hiện vật | Vùng, niên đại, loại | Nguồn gốc trước 1970 | Góc kể |
| :-: | :--- | :--- | :--- | :--- |
| 1 | [Thần tinh tú ngự trên ngai (1935.147)](https://clevelandart.org/art/1935.147) | Champa, Đồng Dương (Quảng Nam), 850–875; tượng đá | Paul Mallon, Paris, bán cho bảo tàng 1935 | Bia chữ Phạn ghi Phật viện Đồng Dương lập năm 875 |
| 2 | [Hũ có nắp (1998.285)](https://clevelandart.org/art/1998.285) | Việt Nam, 1500–1600; gốm | Mua ở chợ trời Bangkok năm 1950 | Hũ gốm Việt trôi sang chợ Bangkok |
| 3 | [Phù điêu vũ nữ Apsara (1938.433)](https://clevelandart.org/art/1938.433) | Campuchia, đền Bayon, cuối thế kỷ 12; đá | Robert Ochsé (Pháp), rồi Mallon; bảo tàng mua 1938 | Vũ nữ trời trên tường đền của vua Jayavarman VII |
| 4 | [Lanh tô có thần chim Garuda (1967.37)](https://clevelandart.org/art/1967.37) | Campuchia, 875–925; đá kiến trúc | Robert Rousset bán cho bảo tàng 1967 | Hai hình nữ nhỏ giấu trong tán lá dưới Garuda |
| 5 | [Quỷ Rakshasa (1967.146)](https://clevelandart.org/art/1967.146) | Campuchia, 925–950; tượng đá | Rousset bán cho bảo tàng 1967 | Quỷ mắt lồi, tóc bay: không chỉ là tượng gác cửa |
| 6 | [Đàn ta'khe (1918.365)](https://clevelandart.org/art/1918.365) | Campuchia, thế kỷ 19; nhạc cụ | Ralph King tặng 1918 | Cây đàn có thân hình cá sấu |
| 7 | [Áo cưới hwarot (1918.552)](https://clevelandart.org/art/1918.552) | Hàn Quốc, Joseon, cuối thế kỷ 19; y phục | Worcester Warner bán cho bảo tàng 1918 | Áo thêu lụa dày, nhưng cổ và tay áo bọc giấy |
| 8 | [Bình mai khảm sen và lau (1918.472)](https://clevelandart.org/art/1918.472) | Hàn Quốc, Goryeo, thế kỷ 14; gốm | Langdon Warner mua ở Hàn Quốc; tặng bảo tàng 1918 | Bình "cắm hoa mai" có thể đã đựng dầu mè |
| 9 | [Đôi đũa (1918.529)](https://clevelandart.org/art/1918.529) | Hàn Quốc, Goryeo, 918–1392; kim loại | Langdon Warner mua ở Hàn Quốc; số nhập 1918 | Vì sao người Hàn vẫn dùng đũa kim loại |
| 10 | [Thác Cửu Long (1915.215)](https://clevelandart.org/art/1915.215) | Hàn Quốc, Joseon, cuối thế kỷ 19; tranh | Số nhập 1915 | Thác thật cao khoảng 74 m |
| 11 | [Người "man di phương Nam" đến (1960.193)](https://clevelandart.org/art/1960.193) | Nhật Bản, khoảng 1600; bình phong | Nagami Takutaro (Nagasaki), rồi Mayuyama; bảo tàng mua 1960 | Người Nhật thấy người châu Âu lần đầu |
| 12 | [Mặt nạ Gigaku cậu bé Ba Tư (1949.158)](https://clevelandart.org/art/1949.158) | Nhật Bản, Nara, 710–794; mặt nạ | Hollis & Company bán cho bảo tàng 1949 | Một cậu bé Ba Tư trong kịch múa Nhật thế kỷ 8 |
| 13 | [Gió Nam, trời quang (Phú Sĩ đỏ) (1930.189)](https://clevelandart.org/art/1930.189) | Nhật Bản, Hokusai, đầu thập niên 1830; tranh khắc gỗ | Yamanaka, rồi Edward Whittemore; di tặng 1930 | Vân gỗ anh đào của bản khắc in lên giấy |
| 14 | [Đàn koto (1918.359)](https://clevelandart.org/art/1918.359) | Nhật Bản, Edo, thế kỷ 19; nhạc cụ | Ralph King tặng 1918 | Họ hàng của đàn tranh Việt: cùng gốc đàn guzheng |
| 15 | [Rồng và hổ, Sesson (1959.136)](https://clevelandart.org/art/1959.136) | Nhật Bản, khoảng 1546–1556; bình phong | H. Mitsui, C. Satomi, rồi Hollis; bảo tàng mua 1959 | Kiệt tác của một nhà sư vẽ |
| 16 | [Chặn chiếu hình con gấu (1994.203)](https://clevelandart.org/art/1994.203) | Trung Quốc, Tây Hán; đồng | Adolphe Stoclet, Brussels, từ năm 1929; bảo tàng mua 1994 | Vật nặng giữ góc chiếu, và gấu là biểu tượng sức mạnh |
| 17 | [Nữ nhạc công đàn hạc (1931.450)](https://clevelandart.org/art/1931.450) | Trung Quốc, Đường, giữa thế kỷ 8; tượng gốm | Rousset bán cho bảo tàng 1931 | Đàn hạc góc trong dàn nhạc cung đình nhà Đường |
| 18 | [Ngựa tam thái (1955.295)](https://clevelandart.org/art/1955.295) | Trung Quốc, Đường; tượng gốm | M. Hosokawa (Tokyo), rồi Hollis; tặng bảo tàng 1955 | Ba màu men nói lên địa vị của chủ mộ |
| 19 | [Bùa ngọc người ngồi đầu bò (1953.628)](https://clevelandart.org/art/1953.628) | Trung Quốc, văn hóa Hồng Sơn, 4700–2920 TCN; ngọc | John Severance, rồi Severance Millikin; tặng 1953 | Bảo tàng mua mà không biết nó là gì |
| 20 | [Giá đỡ nỏ (1947.3)](https://clevelandart.org/art/1947.3) | Trung Quốc, Chiến Quốc; đồng khảm bạc | Heeramaneck Galleries bán cho bảo tàng 1947 | Bộ phận vũ khí có hình đầu chim |

Phân bổ: Việt Nam 2, Campuchia 4, Hàn Quốc 4, Nhật Bản 5, Trung Quốc 5. Loại vật: tượng đá 4, tượng gốm 2, gốm 2, đồ kim loại 3, nhạc cụ 2, tranh và bình phong 3, tranh khắc gỗ 1, y phục 1, mặt nạ 1, ngọc 1.

Các hiện vật số 1, 3, 4, 5 là tượng thần thoại hoặc trang trí đền, không phải tượng đang được thờ; kịch bản kể với giọng tôn trọng, không đùa.

## 3. Phát hiện
- **Cleveland có ít hiện vật Việt Nam đạt quy tắc nguồn gốc.** Trong 14 bản ghi có chữ "Vietnam" và ảnh CC0 (vài bản ghi là nắp hay thân của cùng một hũ), chỉ 3 hiện vật đạt, và một trong số đó là tượng Phật nên bị loại. Tượng Champa (sư tử, voi, giá đỡ vũ nữ) vào bảo tàng từ 1982 đến 1990 mà không ghi người sở hữu trước 1970. Gốm thời Lê (bình rồng, hũ đôi vịt) chỉ ghi "từ năm 1971". (Fact, SRC-149.) → AMN-8 DS-10.
- **Ảnh hưởng:** mạch Việt Nam của góc SL-02 phải lấy thêm hiện vật ở bảo tàng khác, e.g. The Met, nơi có khoảng 200 hiện vật Việt Nam có ảnh (SRC-130). Mỗi hiện vật vẫn phải qua cùng quy tắc nguồn gốc. Việc này chỉ cần khi Plan chốt độ lớn loạt thử, nên ghi là `TODO → Plan phase`. Video thử đầu tiên dùng được hiện vật số 1 hoặc số 2.

## 4. Lan ngược
| Mã | Thay đổi |
| :--- | :--- |
| A11 | Open → Holds (S-1, SRC-149); mạch Việt Nam mỏng ghi ở DS-10 |
| R-15 | Cách xử lý đã thành quy tắc: lọc tên người buôn và mốc 17/11/1970 cho từng hiện vật; trạng thái vẫn Open đến khi chạy loạt thử |
| R-16 | Danh sách có 10 loại vật và 5 vùng, đủ để đổi dạng chuyện giữa các video |
| CR-31, CR-33 | Giữ 🟡: DS-10 xác nhận chỗ trống Việt Nam có thật nhưng nguồn hiện vật có nguồn gốc sạch còn ít |

## Sources
SRC-127, SRC-130, SRC-135, SRC-148, SRC-149 ([Docs/README.md §7](../../../README.md#7-source-register)).
