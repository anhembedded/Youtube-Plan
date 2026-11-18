# Sổ tay Kiểm toán Bằng chứng & Truy vết Nguồn (Documentary Evidence Auditing Guide)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)).

---

## 1. Triết lý Kiểm toán Sự thật trong Phim Tài liệu (The Philosophy of Documentary Evidence)

Điện ảnh tài liệu là nghệ thuật tổ chức lại sự thật, chứ không phải nghệ thuật ngụy tạo sự thật. Khác với phim truyện hư cấu nơi đạo diễn có quyền tạo ra thế giới giả tưởng, sức mạnh và uy tín thiêng liêng nhất của phim tài liệu bắt nguồn từ một cam kết bất di bất dịch với người xem:
> **"Những gì chúng tôi tuyên bố là có thật, đã từng thực sự xảy ra và có thể kiểm chứng được."**

Khi một tác phẩm tài liệu đánh mất sự thật — dù chỉ là một chi tiết nhỏ bị thêu dệt, phóng đại hoặc quy kết vô căn cứ — toàn bộ hệ thống niềm tin của khán giả sẽ sụp đổ. Vì vậy, khâu kiểm toán bằng chứng (Evidence Auditing) tại Tầng 2 là bức tường thành bảo vệ sự liêm chính học thuật và đạo đức nghề nghiệp của người làm phim.

---

## 2. Bốn Tầng Nhận thức Luận (The Four Epistemic Tiers)

Để không bao giờ lẫn lộn giữa hiện thực khách quan và ý kiến chủ quan, người nghiên cứu và người viết kịch bản phải luôn soi chiếu mọi thông tin qua **Thang 4 tầng nhận thức luận (The Four-Tier Epistemic Ladder)**:

```mermaid
flowchart TD
    T1["Tầng 1: What the Object / Record Shows<br/>(Hiện vật / Văn bản trực tiếp hiển thị gì)"]
    T2["Tầng 2: What Historical Sources Establish<br/>(Tài liệu lịch sử xác lập điều gì)"]
    T3["Tầng 3: What Scholars Interpret<br/>(Giới học giả / Chuyên gia diễn giải điều gì)"]
    T4["Tầng 4: What the Filmmaker Infers<br/>(Đạo diễn / Người làm phim suy luận điều gì)"]

    T1 -->|Kiểm chứng vật lý| T2
    T2 -->|Phân tích bối cảnh| T3
    T3 -->|Cầu nối điện ảnh| T4

    classDef t1 fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef t2 fill:#e3f2fd,stroke:#1565c0,stroke-width:2px;
    classDef t3 fill:#fff8e1,stroke:#f57f17,stroke-width:2px;
    classDef t4 fill:#fbe9e7,stroke:#d84315,stroke-width:2px;

    class T1 t1;
    class T2 t2;
    class T3 t3;
    class T4 t4;
```

### Tầng 1: What the Object / Record Shows (Hiện vật & Bản ghi hiển thị gì)
- **Bản chất:** Là những dữ kiện quan sát vật lý trực tiếp, không thể chối cãi và không phụ thuộc vào suy luận.
- **Đặc điểm:** Chiều dài, trọng lượng, chất liệu, các dòng chữ khắc cụ thể, màu sắc nét mực, dấu niêm phong, tọa độ địa lý.
- *Ví dụ:* 
  - ✅ Đúng: "Cuộn tranh dài 15,3 mét, được vẽ bằng mực nho trên lụa tơ tằm, mang niên hiệu Càn Long năm thứ 35."
  - ❌ Sai (Lẫn lộn với suy luận): "Cuộn tranh thể hiện niềm kiêu hãnh tột cùng của hoàng đế về sự phồn thịnh của đất nước." (Đây là Tầng 3 hoặc 4, không phải Tầng 1).

### Tầng 2: What Historical Sources Establish (Tài liệu Lịch sử Xác lập điều gì)
- **Bản chất:** Những sự kiện, nhân vật, mệnh lệnh, nhật ký hay biên bản được văn bản hóa trong các tài liệu sơ cấp cùng thời hoặc hồ sơ giải mật chính thức.
- **Đặc điểm:** Ngày giờ diễn ra sự kiện, thành phần tham dự, các văn bản hành chính, bức điện tín, nhật ký chiến sự.
- *Ví dụ:*
  - ✅ Đúng: "Biên bản cuộc họp tác chiến ngày 2 tháng 8 năm 1964 của Hạm đội 7 ghi nhận tàu khu trục Maddox báo cáo bị tấn công bởi tàu phóng lôi."
  - ❌ Sai: "Tàu Maddox đã bị tấn công bởi một âm mưu được chuẩn bị trước từ nhiều tháng." (Đây là suy luận diễn giải).

### Tầng 3: What Scholars Interpret (Giới Học giả / Chuyên gia Diễn giải điều gì)
- **Bản chất:** Là các mô hình phân tích, lý thuyết kinh tế/xã hội học hoặc luận án lịch sử của các học giả chuyên ngành nhằm giải thích "tại sao" sự kiện lại diễn ra như vậy.
- **Đặc điểm:** Không phải là dữ kiện tuyệt đối; luôn có sự tranh luận giữa các trường phái học thuật khác nhau. Bắt buộc phải gắn kèm danh tính học giả.
- *Ví dụ:*
  - ✅ Đúng: "Theo giáo sư sử học John Hearn trong công trình nghiên cứu năm 2008, chuyến nam tuần thực chất là một chiến dịch biểu dương sức mạnh quân sự nhằm dập tắt mầm mống phản kháng ở phương Nam."
  - ❌ Sai: "Mục đích duy nhất của chuyến nam tuần là đàn áp phong trào phản kháng." (Biến nhận định của một học giả thành chân lý tuyệt đối).

### Tầng 4: What the Filmmaker Infers (Đạo diễn / Người làm phim Suy luận điều gì)
- **Bản chất:** Là sợi dây liên kết cảm xúc, giả thuyết dẫn chuyện hoặc câu hỏi triết lý mà người làm phim đặt ra để kết nối sự kiện quá khứ với tâm thức khán giả hiện đại.
- **Đặc điểm:** Được phép bay bổng và gợi mở, nhưng **tuyệt đối cấm trình bày dưới dạng sự thật lịch sử**. Phải dùng ngôn ngữ mang tính chất suy ngẫm, gợi mở hoặc nghi vấn.
- *Ví dụ:*
  - ✅ Đúng: "Nhìn vào vết mòn trên lưỡi gươm vô danh, người ta không khỏi tự hỏi: Liệu người lính đứng gác đêm ấy đã nghĩ gì về sự vô nghĩa của cuộc chiến?"
  - ❌ Sai: "Người lính đứng gác đêm ấy cảm thấy cuộc chiến này hoàn toàn vô nghĩa." (Thêu dệt tâm lý của nhân vật lịch sử mà không có nhật ký hay lời chứng thực).

---

## 3. Hệ thống Mã hóa 4 Cấp độ Bằng chứng (`F-n`, `I-n`, `H-n`, `U-n`)

Trong Sổ bằng chứng (`02_SOURCE_DOSSIER.md`), mọi thông tin bắt buộc phải được xếp vào đúng một trong bốn nhóm sau:

| Mã ID | Phân loại | Tên gọi tiếng Việt | Định nghĩa & Tiêu chuẩn | Ngữ khí bắt buộc khi sang Kịch bản |
| :---: | :---: | :--- | :--- | :--- |
| `F-n` | **Fact** | Sự thật xác thực | Dữ kiện vật chất hoặc lịch sử có ít nhất một nguồn sơ cấp uy tín hoặc sự đồng thuận tuyệt đối của các tài liệu lưu trữ chính thức. | **Khẳng định trực tiếp:** *"Ngày 4 tháng 3 năm 1968, trung đoàn 48 tiến vào căn cứ..."* |
| `I-n` | **Interpretation** | Nhận định chuyên gia | Phân tích, suy luận, đánh giá của các học giả, nhân chứng hoặc tổ chức nghiên cứu có chuyên môn. | **Dẫn rõ nguồn/chủ thể:** *"Theo phân tích của Viện Nghiên cứu X...", "Sử gia Y nhận định rằng..."* |
| `H-n` | **Hypothesis** | Giả thuyết tranh cãi | Các cách lý giải khoa học hoặc lịch sử chưa được chứng minh dứt khoát, còn nhiều trường phái bất đồng ý kiến. | **Nghi vấn, đối chiếu đa chiều:** *"Một giả thuyết cho rằng... tuy nhiên các nghiên cứu gần đây lại đặt dấu hỏi..."* |
| `U-n` | **Myth / Unverified** | Giai thoại / Truyền thuyết | Các câu chuyện truyền miệng dân gian, dã sử hoặc tin đồn đương thời không có văn bản lưu trữ chứng thực. | **Gán nhãn dã sử minh bạch:** *"Dân gian tương truyền rằng...", "Người đương thời đồn đoán..."* |

---

## 4. Quy tắc "Đóng băng Cấp độ" (The Level-Freezing Rule)

Nguy cơ lớn nhất trong quá trình làm phim tài liệu là **"Lạm phát Sự thật" (Epistemic Inflation)**: Hiện tượng một chi tiết khởi đầu là giả thuyết (`H-n`) hoặc suy đoán học thuật (`I-n`) ở khâu nghiên cứu, nhưng khi qua tay người biên kịch lại bị lược bỏ các từ hạn định để trở thành một lời khẳng định chắc nịch (`F-n`) nhằm tăng tính giật gân.

### Quy tắc Bất biến:
> **Cấp độ tin cậy được ấn định tại Tầng 2 là MỨC TRẦN TUYỆT ĐỐI. Trong suốt toàn bộ các tầng sau (Tầng 3 Đạo diễn, Tầng 4 Cấu trúc, Tầng 5 Kịch bản), cấp độ của một dữ kiện CHỈ CÓ THỂ GIỮ NGUYÊN HOẶC HẠ XUỐNG, TUYỆT ĐỐI KHÔNG ĐƯỢC PHÉP NÂNG LÊN.**

### Bảng Đối chiếu Ngữ khí (Script Tone Mapping Table):

| Mã bằng chứng ở Tầng 2 | Cách viết BỊ CẤM ở Kịch bản (Lạm phát sự thật) | Cách viết HỢP CHUẨN ở Kịch bản |
| :---: | :--- | :--- |
| `I-05` (Sử gia A nhận định tướng B do dự vì sợ thua) | *"Tướng B sợ hãi tột cùng và không dám tiến quân."* ❌ | *"Trong phân tích của sử gia A, sự chậm trễ của tướng B bắt nguồn từ nỗi lo ngại về hỏa lực đối phương."* ✅ |
| `H-02` (Giả thuyết tài liệu bị đánh tráo lúc nửa đêm) | *"Nửa đêm hôm đó, tài liệu đã bị đánh tráo một cách bí mật."* ❌ | *"Suốt nhiều thập kỷ, câu hỏi liệu tập tài liệu có bị đánh tráo trong đêm hay không vẫn là chủ đề gây tranh cãi gay gắt."* ✅ |
| `U-01` (Dân gian đồn rằng thanh kiếm phát sáng) | *"Thanh kiếm phát ra ánh sáng xanh kỳ ảo giữa đêm tối."* ❌ | *"Theo những giai thoại được người dân kể lại bên bếp lửa, thanh kiếm dường như phát ra ánh sáng kỳ ảo."* ✅ |

---

## 5. Tiêu chuẩn Đạo đức Trích dẫn (Citation Ethics)

1. **Trung thực về Ngữ cảnh (Contextual Honesty):**
   - Tuyệt đối cấm hành vi cắt xén câu chữ ra khỏi bối cảnh (Quote Mining) để bẻ cong ý nghĩa của tác giả gốc nhằm phục vụ cho ý đồ kịch tính hóa của người làm phim.
   - Khi trích dẫn một câu nói hay tài liệu, phải phản ánh đúng tinh thần của toàn bộ đoạn văn.
2. **Đối chiếu Chéo Độc lập (Triangulation):**
   - Đối với các sự kiện có tranh chấp gay gắt (đặc biệt trong phim tài liệu chiến tranh hoặc điều tra), không bao giờ dựa vào lời khai của một bên duy nhất.
   - Phải tìm kiếm ít nhất hai nguồn độc lập từ hai góc nhìn khác nhau để xác nhận trước khi gán mã `F-n`.
3. **Minh bạch về những điều Chưa biết (Intellectual Humility):**
   - Nếu một chi tiết lịch sử chưa có lời giải đáp rõ ràng, hãy dũng cảm thừa nhận với khán giả rằng lịch sử đã để lại một khoảng trống, thay vì tự bịa ra một kết luận khiên cưỡng. Khán giả trân trọng sự trung thực trí tuệ hơn là một sự thật giả tạo tròn trịa.

---

## 6. Tiêu chuẩn Bản quyền Tư liệu Hình ảnh & Video (Copyright & Provenance)

Mọi tài liệu nghe nhìn (hình ảnh, bản đồ, video lưu trữ) đưa vào sản xuất phải tuân thủ nghiêm ngặt quy trình kiểm soát bản quyền 3 mức:

1. **Nhóm 1: Phạm vi Công cộng (Public Domain / CC0) — 🟢 `Tier B` (Được dùng tự do):**
   - Tư liệu do chính phủ hoặc các cơ quan công vụ sản xuất (ví dụ: kho lưu trữ NARA của Mỹ, ảnh tư liệu quân đội chính phủ).
   - Tác phẩm văn hóa/nghệ thuật mà tác giả đã mất trên 70 năm (theo luật định hầu hết các quốc gia) hoặc tổ chức lưu giữ đã tuyên bố mở quyền tự do (Metropolitan Museum of Art CC0, Rijksmuseum, Wikimedia Commons Public Domain).
   - *Yêu cầu:* Tải ảnh độ phân giải gốc, ghi nhận rõ đơn vị lưu giữ và mã số hiện vật trong hồ sơ nguồn.
2. **Nhóm 2: Giấy phép Ghi công (Creative Commons BY / BY-SA) — 🟢 `Tier B` (Được dùng kèm điều kiện):**
   - Được phép sử dụng nhưng **bắt buộc** phải ghi chú tên tác giả và giấy phép trên thanh ghi công (Credit / Source Tag) của video theo đúng quy định.
3. **Nhóm 3: Giữ toàn quyền (All Rights Reserved) & Ảnh Báo chí Hiện đại — 🔴 `Tier C` (DỪNG LẠI - CẢNH BÁO OWNER):**
   - Ảnh chụp của các phóng viên hiện đại, ảnh của các hãng thông tấn (AP, Reuters, Getty Images, AFP...), tác phẩm của nhiếp ảnh gia còn sống hoặc các đơn vị giữ bản quyền thương mại.
   - *Nguyên tắc:* Tuyệt đối không được tự ý tải về đưa vào bản dựng chính thức. Bắt buộc gắn cờ cảnh báo đỏ `🔴 Tier C`. Khâu nghiên cứu phải ưu tiên tìm phương án thay thế bằng hiện vật/tài liệu công cộng. Nếu bắt buộc phải dùng cho một trích đoạn bình luận tư liệu đặc biệt (Fair Use), phải lập hồ sơ trình bày rõ lý do pháp lý và chờ Owner phê duyệt trước khi hành động.
