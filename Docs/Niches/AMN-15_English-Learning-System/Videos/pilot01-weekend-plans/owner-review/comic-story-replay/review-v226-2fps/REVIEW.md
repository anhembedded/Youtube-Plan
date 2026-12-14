# Review Pilot 01 v2.26 · 2 khung mỗi giây

**Kết luận: sửa rồi duyệt lại.** Có 2 lỗi chặn, 11 lỗi cao và 3 lỗi nhẹ. Ưu tiên xử lý bubble sai neo, true peak, các insert dưới nửa giây và khả năng đọc chữ.

- **Bản đã kiểm:** [v2.26 hai lượt](../pilot01-v226-two-viewings.mp4), SHA-256 `316ef241cd66`, 11:39, 854×480, 10 fps.
- **Phạm vi:** 1.398 khung cách nhau 0,5 s, mở đủ 14 bảng. Quét 6.990 frame nguồn để chọn những chỗ đổi hình mạnh; 146 điểm là ứng viên, gồm cả cut, dissolve và bubble, nên không gọi tất cả là cut. Soi lại các đoạn gấp ở 0,1 s, đối chiếu timeline bubble và dùng nhận dạng lời cục bộ để kiểm một số mốc. Mốc Replay tương ứng bằng mốc truyện lượt đầu cộng 06:58,1.
- **Bằng chứng nhanh:** [Cắt và nhịp chuyển](cut-detail.jpg) · [Bubble và người nói](bubble-detail.jpg) · [Dữ liệu mẫu và điểm đổi hình](frame-index.json).
- **Đã xác nhận:** cả hai lượt có insert bước chân ở căn hộ và gallery; biển CLOSED lộ sau arrival sạch. Lượt đầu có bubble đúng phông Kalam Bold, lượt Replay tắt bubble. Chữ trên biển và checklist thuộc cảnh. Chưa kiểm trải nghiệm trên điện thoại ở chất lượng bản cuối, độ dễ nghe qua loa điện thoại hay retention. Không có `segments.py` riêng cho bản ráp này.

## Lỗi theo mức độ

| Mức | Mốc và bằng chứng | Nhận xét và việc sửa |
|---|---|---|
| Chặn · IM-5 | **00:39,5–00:39,9**, B007. Bubble “Can we take a rain check on” đè lên tóc/trán Cap trước khi chuyển sang split. [Khung](bubble-detail.jpg) | Timeline. Đổi neo trong khung Cap một mình và neo lại khi sang split. Chừa lề cho mắt, tóc và laptop ở mọi frame pop. |
| Chặn · AU-2 | **00:57,3** đạt **+0,9 dBTP**; **07:29,8** khoảng **+0,5 dBTP**. Cả file **−14,8 LUFS**. | Audio mix. Kiểm đỉnh trước/sau cắt trang và các accent ở Opening, giảm cue gây vượt và chặn true peak ở bus xuất. Đo lại ≤ −1 dBTP. Số đo chưa xác nhận méo nghe được. |
| Cao · MO-3 | **02:41,9–02:42,0** và **09:40,0–09:40,1**. Gemma nhìn điện thoại → wide chợ đúng một frame → Cap. [4 frame](cut-detail.jpg) | Timeline master. Bỏ frame chợ lọt vào giữa hai reaction; dùng lần reveal chợ đang có đủ thời gian. Sửa master một lần cho cả hai lượt. |
| Cao · MO-3/RE-6 | **01:56,4–01:56,9** và **08:54,5–08:55,0**. Checklist → cận Cap nhìn xuống 0,5 s → Cap cùng trục mở khung. Thêm chuỗi cận → split → cận ở **02:01,5–02:03,5**. [4 frame](cut-detail.jpg) | Storyboard/timeline. Giữ ánh mắt Cap trong một bố cục; dùng chuyển panel có chủ ý hoặc cắt một lần khi Cap ngước. Gom hai câu đùa ngắn vào cùng trang. |
| Cao · RE-1/IM-1 | **00:32,3–00:44,0**. Hình đổi từ điện thoại, ô phản ứng, laptop Cap tới split. “Huh? A text?” có hình ping, nhưng không thấy trạng thái nhận/kết nối cuộc gọi. | Storyboard. Giữ ping và ô mặt, thêm một cue kết nối đơn giản trước lời “Hey Gemma”, rồi giữ split hai đầu. Phân biệt thẻ tin nhắn với bubble giọng qua điện thoại. |
| Cao · TX/RE-1 | **00:06,3, 00:50,4, 01:10,5**. “Okay, weekend”, “There goes my Friday night” và “You know what?” khi Gemma ở một mình dùng cùng ngôn ngữ bubble thoại đối đáp. [Khung](bubble-detail.jpg) | Timeline + quy tắc FX. Gắn `speaker_id` và `delivery`. Dùng kiểu tự nói có tiết chế cho câu được nói thành tiếng. Chỉ dùng mây suy nghĩ khi kịch bản thực sự là suy nghĩ. |
| Cao · IM-1/TX | **01:24,7, 02:23,8**. Cap nói “Your usual” / “Looks like it”, chỉ thấy rõ Gemma. Đuôi ở giữa hình trỏ xuống vùng trống. **02:47,8 → 02:52,3**, Gemma hỏi và đáp “Exactly” trên cận Cap; đuôi oval trái hướng về Cap, còn “Six” của chính Cap nằm cùng phía giấy. [Khung](bubble-detail.jpg) | Timeline. Neo Cap ngoài khung ở mép phải café; dùng đuôi ngoài khung cho Gemma hoặc cắt sang reaction của cô ở quầy gốm. Chọn asset đuôi theo chỗ đứng của người nói, kể cả khi người nói nằm ngoài hình. |
| Cao · TX/IM-1 | **01:18,8**. “Morning, Gemma! Cap’s already inside.” thuộc Leo. Bubble nằm dưới cửa sổ, đuôi hướng về chân Leo. | Timeline. Dời bubble lên vùng tường/cửa trống gần tầm mặt hoặc dùng đuôi chéo hướng rõ về Leo, tránh che chữ OPEN và mặt Gemma. |
| Cao · TX/CO-3 | **00:39,6; 01:35,3; 02:47,8**. Font khớp Kalam Bold, nhưng trần 0,038 × 480 ≈ **18 px**, tương đương tối đa **7,7 px theo cỡ phông** nếu cả video hiển thị rộng 360 px. Câu dài nhìn nhỏ giữa lòng giấy. | FX + timeline. Chốt cỡ tối thiểu theo kích thước xem, trả cảnh báo khi auto-fit xuống quá thấp. Chia mệnh đề hoặc nới ô trước khi tăng giới hạn. Dùng nét/độ đậm bên cạnh màu để cụm học nổi hơn, vẫn giữ spacing. |
| Cao · TX/RE-6 | **00:37,990–00:42,582**. Đối chiếu từ trên audio cục bộ: “something” khoảng **00:38,56**, “Can we” khoảng **00:39,96**. Hai bubble vào trước khoảng **0,57–0,58 s**; “on” bị rơi xuống một dòng riêng còn “tonight?” sang ô khác. | Timeline thoại. Tách lời xin lỗi, lý do và câu hỏi ở điểm ngắt thật. Giữ cả “take a rain check on tonight?” trong một đơn vị đọc, hoặc bỏ cụm nối khỏi điểm xuống dòng. Canh highlight từ âm đầu và giữ qua cuối bubble. |
| Cao · RE-1 | **01:20,8–01:23,5** và **08:18,9–08:21,6**. Leo ở cửa → hai người đã ngồi → cận tách → Gemma. Không có beat vượt ngưỡng cửa. | Master. Dùng cue mở/che bằng khung cửa rồi mới tới bàn. Giữ cận tách theo mắt Gemma; kiểm lại vị trí bubble sau khi sửa. |
| Cao · RE-1 | **02:44–02:45,5** và **09:42–09:43,6**. “Okay, let’s go” còn ở bên này đường, rồi qua wide/khung chia bên trong chợ ngay. | Master. Tách nhìn thấy chợ, quyết định và bước vào. Dùng đoạn băng qua/tiến gần hoặc một insert chân có hướng, rồi mới reveal ở trong. |
| Cao · TX/RE-6 | **04:01,5 → 04:02,0**, cùng “Something came up.” nhưng chữ đổi tỷ lệ và ngắt dòng từ một thành hai. Ở **04:12–04:17**, dòng ví dụ xuất hiện, mất rồi hiện lại trên cùng note. | UI timeline. Dùng chung vùng chữ, line break và cỡ giữa các state. Reveal ví dụ một lần và giữ qua nhịp đọc. Kiểm Note 01–05 cùng lưới để tránh lỗi lặp. |
| Thấp · MO/RE | **00:32,3–00:32,7**. Trang chuyển, điện thoại vào, góc phải dưới rỗng khoảng 0,4 s rồi ô mặt xuất hiện. [4 frame](cut-detail.jpg) | Timeline. Giữ góc phải dưới như gutter có chủ ý, hoặc hoãn mở vùng đó tới lúc mặt vào. Chừa nhịp nhận ping trước khi đổi điểm nhìn. |
| Thấp · MO/RE | **01:02,5–01:13,0**. Từ cận Gemma sang wide sofa, wide giữ cùng pose qua câu nhận ra buổi tối dễ chịu. | Storyboard. Giữ khoảng lặng nhưng cho thay đổi biểu cảm lúc nói “This isn’t so bad”, hoặc dẫn ánh mắt sang cửa kính. |
| Thấp · MO/RE | **11:26,9–11:27,4**. Gemma và Cap biến mất ở 11:27,0, còn nền café trống một frame trước hòa sang End Screen. [4 frame](cut-detail.jpg) | Outro timeline. Giữ sprite qua đầu dissolve hoặc cắt trực tiếp từ lời chào vào End Screen. |

## Quy ước bubble cần đưa vào lần sửa

| Loại | Nhìn và đọc |
|---|---|
| **Đối thoại tại chỗ** | Bubble giấy có đuôi chỉ người đang nói. Gemma dáng hữu cơ, Cap gọn và ít pop, Leo dùng neo riêng. Giữ Kalam Bold chung. |
| **Tự nói thành tiếng** | Oval nhỏ, pop nhẹ hoặc fade. Neo về người tự nói, dùng khoảng riêng trong bố cục để phân biệt với đối đáp. |
| **Suy nghĩ** | Mây và chấm dẫn về người nghĩ. Chỉ dùng khi kịch bản xác nhận nội tâm. |
| **Giọng qua điện thoại / ngoài khung** | Giữ tên người nói trong dữ liệu, thêm trường kênh phát hoặc trạng thái ngoài hình. Giọng điện thoại neo vào thiết bị hoặc panel đầu bên kia. Người ngoài khung neo ra đúng mép. Dùng nhãn tên ngắn nếu chỉ dùng hình vẫn dễ nhầm. |
| **Tin nhắn** | Thẻ chat có tên người gửi, nằm trên UI điện thoại hoặc inset. Không dùng đuôi thoại hội thoại cho tin nhắn. |

Chặn lỗi ngay lúc dựng: `speaker_id`, `delivery`, neo người đang nói và vùng cấm che đặt theo shot. Kiểm cả lúc bubble xuất hiện, lúc có highlight và frame đổi góc. Rerender các đoạn sai trên master trước, rồi so hai lượt ở cùng timestamp.

## Bảng ảnh toàn tập · 2 khung mỗi giây

- [00:00.0 đến 00:49.5](01_000-049.jpg)
- [00:50.0 đến 01:39.5](02_050-099.jpg)
- [01:40.0 đến 02:29.5](03_100-149.jpg)
- [02:30.0 đến 03:19.5](04_150-199.jpg)
- [03:20.0 đến 04:09.5](05_200-249.jpg)
- [04:10.0 đến 04:59.5](06_250-299.jpg)
- [05:00.0 đến 05:49.5](07_300-349.jpg)
- [05:50.0 đến 06:39.5](08_350-399.jpg)
- [06:40.0 đến 07:29.5](09_400-449.jpg)
- [07:30.0 đến 08:19.5](10_450-499.jpg)
- [08:20.0 đến 09:09.5](11_500-549.jpg)
- [09:10.0 đến 09:59.5](12_550-599.jpg)
- [10:00.0 đến 10:49.5](13_600-649.jpg)
- [10:50.0 đến 11:38.5](14_650-698.jpg)
