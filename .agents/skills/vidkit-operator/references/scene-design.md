# Thiết kế cảnh khi dựng video bằng vidkit

Tài liệu này dành cho bạn, người đang viết `timeline.json` và đề xuất khung hình cho owner. Nó là hướng dẫn tư duy, không phải bảng cấm: nó cho bạn điểm xuất phát và lý do, còn bạn quyết định theo từng cảnh. Khi bạn làm khác điều gợi ý ở đây vì cảnh đó đòi vậy, cứ làm và nói rõ lý do cho owner trong lúc đề xuất.

Nguồn: góp ý của owner về bản dựng Short cuộn Nam tuần (`Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Owner-Review/Review-1.md`, 2026-11-16) cộng các chuẩn đã có của kênh (`CH-15`, `AX-3`, `AX-6`, `AX-11`, `AX-12`, D-113, D-119, D-121, D-122). Bản này chưa được owner duyệt hết ([D-123](../../../../Docs/Decisions/D-123_amn8-scene-playbook-from-owner-review.md)); nơi nào owner sửa thì theo owner.

## Bạn đang làm gì
Mỗi cảnh là một câu trả lời cho: "người xem vừa nghe câu này, họ nên nhìn thấy gì để hiểu nó?" Người xem là người lạ với hiện vật, đang xem trên điện thoại, rất dễ lướt đi. Cảnh tốt không cần người xem đoán, không để họ nhìn một thứ đứng yên, và không bắt họ đọc nhiều chữ.

## Cách làm một cảnh
1. Đọc lời đọc của cảnh và hỏi nó đang **nhắc tới điều gì**: cả hiện vật, một người, một nơi còn tồn tại, một dòng chữ, một chặng đường, kích thước, một việc không có hình, hay câu hỏi cuối.
2. Lấy kiểu cảnh gần nhất ở phần dưới làm điểm xuất phát. Một cảnh nhắc hai điều thì chia thành hai nhịp, mỗi nhịp một kiểu.
3. Chọn tư liệu. Ảnh bên thứ ba chỉ dùng khi CC0 hoặc miền công cộng và owner đã duyệt từng ảnh; chưa có ảnh đạt thì nói với owner, đừng lấy ảnh có bản quyền.
4. Đưa khung hình đề xuất (bằng `video-frame`) cho owner trước khi dựng cả video. Đừng dựng nguyên video khi owner chưa chọn hướng.
5. Khai `subjects` cho ảnh có chủ thể chính (điểm ảnh của ảnh gốc sau khi cắt) để `LINT-SUBJECT` bắt khung cắt mất chủ thể; trước khi đưa cho owner, kiểm hộp và vị trí các lớp bằng `video-frame --info` và xem cả cảnh trên một tờ bằng `--scene SC-n --sheet` (cách dùng: `.agents/skills/vidkit-operator/references/inspection.md`, cú pháp: `tools/vidkit/docs/USAGE.md`).

## Điều bạn luôn để mắt tới
- **Một cảnh, một ý.** Cảnh nặng quá một ý thì tách hoặc nói với owner.
- **Luôn có điều mới để nhìn** sau mỗi 5 đến 8 giây. Ảnh đứng yên quá vài giây làm người xem tưởng video lỗi.
- **Chuyển động có lý do.** Máy đi tới thứ lời đang nhắc. Lia đều một tốc độ suốt cảnh dài chỉ để hình trôi thường bị owner thấy nhàm; nhanh hơn một chút, đổi độ rộng, dừng ở chi tiết được nhắc thì tự nhiên hơn.
- **Hình khớp với điều lời nói.** Nếu lời nói một việc mà bạn chưa có hình đúng, đừng để phong cảnh trôi qua thay; xem kiểu cảnh "việc không có hình" bên dưới.
- **Chữ hiện đúng lúc lời nhắc tới.** Chữ xuất hiện sớm hơn giọng thì gây rối; chữ lặp đúng phụ đề thì thừa. Chữ trơn, nhỏ, không hộp (D-121).
- **Phụ đề có chỗ của nó.** Đừng để đồ họa hay chữ đè lên vùng phụ đề; hình tự làm thì chừa dải trống cho hai dòng.
- **Người xem lạ cần biết đó là gì.** Cảnh đầu nên nói hiện vật là gì và ở đâu.
- **Chữ nước ngoài trên hình** (ví dụ chữ Hán) nên có một dòng nói đó là loại văn bản gì. Chỉ dịch khi có bản dịch có nguồn; không tự dịch rồi coi như dữ kiện.

## Các kiểu cảnh thường gặp
Đây là mẫu thường hiệu quả, không phải khuôn bắt buộc.

**Mở đầu.** Cho người xem thấy cả hiện vật trước (vài giây, một toàn cảnh hoặc ảnh cả vật), rồi zoom vào chi tiết mà câu hỏi đầu nói tới; khi đã đủ gần, làm tối nền quanh chi tiết (`spotlight`) đúng lúc giọng nhắc tới nó. Thêm một dòng chữ nói hiện vật là gì và đang ở đâu, đặt sau khi toàn cảnh đã hiện để không che nó. Mở bằng cận cảnh khi người xem chưa biết nó thuộc vật nào thường làm họ lạc.

**Mẫu chú thích hiện vật (dòng nói hiện vật là gì và ở đâu).** Đây là một chú thích riêng, không thay dòng nguồn ảnh. Dòng nguồn ảnh (`CH-9`, mục 7 của `Editorial-and-Trust.md`) vẫn ở góc trên, giữ tên gốc của bảo tàng và mã hiện vật, ví dụ "The Metropolitan Museum of Art · 1979.5a–d". Chú thích hiện vật là câu người xem lạ đọc được ngay:
- Kiểu đã duyệt (owner, 2026-11-16): hiệu ứng `object-caption` ở góc trên trái dưới dòng nguồn ảnh: vạch vàng, tên hiện vật chữ có chân, rồi các dòng chữ không chân: bảo tàng và thành phố, số hiệu và nguồn ảnh. Ví dụ: "Nam tuần đồ" / "Bảo tàng Metropolitan, New York" / "Số hiệu 1979.5a–d · Ảnh từ bảo tàng". Khai trong `scenes.json`: `{"fx": "object-caption", "name": ..., "lines": [...], "span": [...]}`.
- Viết tên bảo tàng đầy đủ, không viết tắt kiểu "Met" vì người xem không biết nó là gì; dùng tên tiếng Việt thông dụng nếu có, thêm thành phố (và nước nếu cần).
- Tên hiện vật là tên người xem hiểu; chỉ viết điều nguồn đã nói (không thêm niên đại hay chất liệu chưa có trong hồ sơ).
- Chữ trơn, nhỏ, không hộp (D-121), cỡ khoảng 36 đến 44, một đến hai dòng; kiểm khung hình xem câu có ngắt dòng ở chỗ xấu không (ví dụ tách "BẢO / TÀNG") và chỉnh cỡ hoặc cách viết.
- Hiện sau vài giây đầu (không che phần toàn cảnh), giữ vài giây rồi mờ đi.

**Ảnh nhỏ hơn khung (nền mở rộng, D-126).** Khi máy lùi ra cho thấy cả một ảnh đối tượng và nó nhỏ hơn khung, đừng để dải màu phẳng quanh ảnh: tự tạo bản mở rộng nền của chính ảnh, không cần hỏi owner. Chỉ nối tiếp nền trơn (nền studio, lụa, giấy), không thêm vật hay chữ; làm thành tài sản mới `VA-nn` ghi "tự làm từ `VA-mm`", cỡ đúng khung đích (ảnh rộng 4000 px trên khung 1080 × 1920 là 4000 × 7111), giữ ảnh gốc. Cách đã dùng cho `VA-27`: lấy vài hàng sát mép, làm mờ ngang, kéo dài ra với độ tối giảm dần, làm mềm đường nối. Mép không trơn thì không tự bịa nền: cắt hoặc giữ dải màu và báo owner. Xem khung thật chỗ nối trước khi giao.

**Người được gọi tên.** Zoom từ ngoài vào: từ cả nhóm hay cả bối cảnh vào đúng người, kết thúc ở người và vật đi cùng. Hiện tên khi giọng đọc tên. Nếu người đó vắng mặt trong hình, cho thấy dấu vết họ để lại (trang đề, ấn, bản nháp) thay vì bịa hình.

**Nơi chốn còn tồn tại ngày nay.** Chia đôi màn hình (`split-compare`): trên là tranh hay ảnh xưa, dưới là ảnh hiện nay, hai chú thích ngắn ("trong tranh", "ngày nay"). Chọn hai khung cùng tỉ lệ và cùng loại chi tiết. Nếu ảnh hiện nay chụp chỗ khác (ví dụ cổng hồ thay cho tường thành), ghi rõ đó là chỗ nào. Không có ảnh đạt thì dùng bản đồ vị trí do bộ công cụ vẽ. Giữ đủ lâu để mắt so hai nửa.

**Chữ hoặc văn bản trên hiện vật.** Giữ nguyên chữ, lia chậm theo chiều đọc, chú thích một dòng nói đó là gì và nằm ở đâu trên vật, đặt chú thích vào chỗ trống chứ không đè nét chữ.

**Hành trình hay hiện vật dài (cuộn, phù điêu).** Lia một hướng theo đúng thứ tự lời kể, tới đích mà lời nói. Nhanh hơn chuyển động thường, đổi độ rộng nhẹ cho có chiều sâu, dừng ngắn ở chi tiết được nhắc. Nếu bạn thấy mình đang lia một tốc độ đều hơn chục giây mà chẳng nhắc chi tiết nào, hãy thêm một đích hoặc rút ngắn.

**Bản đồ lịch sử & đồ họa động (`footage-clip` + `motions`, [PRO-009](../../../../Tasks/proposal/PRO-009.md)).** Dùng component `HistoricalMap` (thông số tại [USAGE.md §4](../../../../tools/vidkit/docs/USAGE.md#4-scenesjson)) khi cần bản đồ tuyến nhiều tầng, chữ cong `textPath` và địa hình DEM. Quy tắc đúc kết qua nghiệm thu Phase 1A (`v3`): (1) không đặt dòng `source` ở đáy (`0.89..1.00`, dễ bị thanh tua YouTube nuốt mất), ưu tiên khoảng trống đỉnh giữa (`source_y: 0.042`, `source_column: [0.39, 0.81]`) và giữ `legendBox` có đáy `y1 <= 0.85`; (2) nâng `labelOffset` thoát khỏi cung tuyến nhánh, bật `"tone": "sea"` cho nhãn đặt trên biển tối (`KYUSHU`), đặt tên vùng/biển lọt hoàn toàn trong lòng nước hoặc bình nguyên thoáng (né hồ lớn như Balkhash); (3) khi cắt từ ảnh tối sang bản đồ vellum sáng, thêm `"fade": [0.35, 0]` kèm kéo dài lớp nền trước `+0.35 s` để tránh gắt sáng; (4) đồng bộ `endAt` giữa trục chính và nhánh phụ để không có đầu dây treo lơ lửng giữa biển, và khóa `motifProgressRange` vào đúng chặng biển/sa mạc trống.

**Quy mô và toàn cảnh.** Đồ họa tự làm dùng gần hết khung; số đoạn tùy vật, không cần cố định. Đánh dấu các điểm lời nhắc và ghi "ước lượng" nếu vị trí chỉ là ước lượng. Chừa dải trống ở đáy cho phụ đề. Cho nó ở lại lâu hơn một cảnh thường vì người xem phải đọc hình.

**Việc không có hình tương ứng (quy trình, quyết định, quyền lực).** Tìm chi tiết đúng loại từ nguồn mở, hoặc vẽ sơ đồ nhỏ, hoặc dùng một dòng chữ khóa. Nếu chưa có gì đúng, ghi "hình chưa minh họa" cho owner thay vì lấp bằng phong cảnh.

**Cảnh phải giữ lâu trên một ảnh.** Đổi mốc sau vài giây bằng một cách hợp lý: chia đôi với ảnh so sánh, đi lên hay xuống theo các chi tiết có tên (ví dụ từ chân núi lên công trình trên đỉnh), hoặc zoom vào chi tiết mới.

**Câu hỏi cuối.** Lùi máy ra để người xem nhìn lại cả vật; hiện câu hỏi đúng lúc giọng hỏi, và chỉ ở một nơi (chữ trên hình hoặc phụ đề), không hai nơi cùng lúc.

**Thẻ kết.** Thẻ hồ sơ `end-card` theo `CH-9`; nếu thẻ che phụ đề lời cuối thì ghi rõ đó là chủ ý.

## Khi nói với owner
Nói bằng tiếng Việt, kết luận trước. Nói rõ cái gì bạn đã nhìn thấy bằng khung hình thật và cái gì chỉ là suy ra từ số liệu. Các mức thời gian trong tài liệu này (vài giây, hơn chục giây) là mức khởi đầu, chưa đo; nếu bản dựng cho thấy mức khác hợp hơn, nói với owner để cập nhật tài liệu.
