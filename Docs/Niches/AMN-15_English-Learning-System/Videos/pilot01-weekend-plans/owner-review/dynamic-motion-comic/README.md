# The Ping · Thử dàn trang motion comic

[Video A/B nối tiếp có tiếng](the-ping-ab.mp4) · [Bản B riêng, có track phụ đề](the-ping-b.mp4) · [Timeline Vidkit](timeline.json)

A lấy đúng đoạn 26,47–36,73 s từ opening Owner đã chốt, hash nguồn `32e8bd363310`. B thử cách dàn trang mới ở cùng đoạn. Video A/B dài 20,57 s, B dài 13,27 s. Cả hai xuất 960×540, 30 fps và dùng thoại gốc. Đây là bản thử riêng của Pilot 01; duyệt hướng tại đây trước khi áp dụng qua các cảnh khác.

[Bản mở rộng từ lúc Gemma chuẩn bị đến cú ping](preparation/README.md)

## Đạo diễn bốn trạng thái

- **Ready · 0,00 s.** Giữ hình và không gian Gemma chuẩn bị đi, nhìn cổ tay. Nhạc có đà, đồng hồ hiện trong khoảng 0,74–1,76 s.
- **Ping · 2,85 s.** Thu Ready về trái. Inset điện thoại xiên chen từ phải và đè lên một góc panel chính. Nhạc dứt ở sự kiện ping. Chữ tượng thanh hiện trong 0,38 s.
- **Reaction · 3,21 s.** Panel cận mặt chen ở dưới phải, giữ Ready và điện thoại để thấy trước, tác nhân và hậu quả trong cùng trang. Gemma vào thoại khoảng 3,35 s. Khoảng nửa giây từ tiếng ping đến thoại dành cho điểm nhìn chuyển qua mặt.
- **Reset · 5,49 s.** Bàn phím dẫn sớm 0,20 s. Cắt sang Cap và laptop lỗi, bỏ toàn bộ panel cũ. Giữ khung mới trước khi Cap lên tiếng ở 6,34 s.

## Đối chiếu đã thấy trên đầu ra

A chuyển từ khung xem giờ sang toàn khung Gemma cầm máy; dấu ping và khuôn mặt dùng chung một hình kéo dài qua phản ứng. Ở B, panel điện thoại giành điểm nhìn trước, panel mặt đến sau, rồi trang cũ mất hẳn khi sang Cap. Kiểm khung trước, trên và sau ping, lúc ba panel cùng hiện, và hai phía của cut sang Cap. Video-timeline giải 14 clip, không báo lỗi. Hai bản MP4 giải mã trọn hình và tiếng. Hash B `7b9e41327b55`, A/B `9f3307c77b46`. Phản ứng cảm xúc và điểm rơi tiếng vẫn cần Owner xem/nghe liền mạch.

## Vidkit và khoảng trống kỹ thuật

- **Dựng trực tiếp được.** `ComicPanelFactory` dùng polygon cho panel giữ lại, inset cho panel chen vào và span cho thời điểm xuất hiện/rời trang. `comic-sfx` đặt chữ đúng transient. Track thoại, nhạc và Foley cùng timeline. Page reset là một video cut, không cần renderer mới. [Factory hiện hành](../../../../../../../tools/vidkit/vidkit/project/impl/comic_factories.py)
- **Cấu hình riêng cho shot.** Ba ảnh layout lấy từ artwork Pilot 01, căn sẵn vào canvas để `PolygonPanelLayout` cắt theo biên. Inset biết dịch đường biên; code hiện vẽ ảnh ở hệ tọa độ canvas. Bản thử dùng nhịp vào ngắn với vùng ảnh có dư. Nếu shot sau cần cả panel lẫn nội dung di chuyển và phóng cùng nhau, cần thử group/motion trước rồi mới đặc tả điều khiển đồng bộ biên và ảnh. [Cách vẽ polygon](../../../../../../../tools/vidkit/vidkit/comic/impl/polygon_panel.py) · [Cách inset vào khung](../../../../../../../tools/vidkit/vidkit/comic/impl/inset_panel.py)
- **Ứng viên cho cảnh khác.** Panel expansion, ghosted expression, border break, chuyển động prop và hiệu ứng môi trường là lựa chọn khi có lý do diễn xuất. Không kích hoạt các kỹ thuật này trong bản thử để giữ khoảng im sau ping và thấy rõ sự khác biệt của bố cục.

## Artwork cần trước khi thay vào opening

- **Insert điện thoại.** Bản thử crop tay cầm máy từ `MF-01B`, nên thấy lưng máy. Hình đề xuất nhìn chếch qua vai, đọc được mặt màn hình và tay đang cầm đúng chiếc máy. Tách phần chữ thông báo để đặt theo cue nếu Owner dùng nhánh sửa logic tin nhắn → cuộc gọi.
- **Reaction Gemma.** Bản thử crop `MF-03A`, sắc thái còn dịu. Hình đề xuất cận ngang mắt lúc Gemma vừa nghe ping, mắt tìm về màn hình, mày nâng nhẹ, nụ cười dừng giữa chừng. Chưa hụt hẫng vì cô chưa nghe lời dời hẹn. Cùng phòng, outfit, tóc, dấu sao đúng bên và nguồn sáng của `MF-01/MF-01B`.
- Khi Owner đặt tranh, dùng canonical Gemma, master điện ảnh đã duyệt và ZUP-01 cho hai góc riêng. Dùng các ảnh dưới để tham khảo cơ chế bố cục. [Prompt Kit ZUP-01](../../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md)

## Hình tham chiếu Owner gửi

1. [Ready](references/01.png)
2. [Ping](references/02.png)
3. [Reaction](references/03.png)
4. [Reset sang Cap](references/04.png)
5. [Tích lũy panel theo nguyên nhân và hệ quả](references/05.png)
6. [Đổi trang theo hành động và cảm xúc](references/06.png)
