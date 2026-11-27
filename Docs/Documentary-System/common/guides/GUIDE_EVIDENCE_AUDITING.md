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

### Quy tắc Bất biến (Tầng 3–8) & Chỉnh hạng có Kiểm soát (tại Tầng 2):
> **Cấp độ tin cậy được ấn định khi đóng `QG-2` là MỨC TRẦN TUYỆT ĐỐI cho Tầng 3–8: từ Đạo diễn (Tầng 3), Cấu trúc (Tầng 4), Kịch bản (Tầng 5) đến Kiểm định (Tầng 7–8), cấp độ CHỈ CÓ THỂ GIỮ NGUYÊN HOẶC HẠ XUỐNG, TUYỆT ĐỐI KHÔNG ĐƯỢC NÂNG LÊN.**
> **Chỉnh hạng có kiểm soát trong phạm vi Tầng 2 (`Controlled Revision`):** Trước khi đóng `QG-2` (hoặc khi kích hoạt `Backtrack` mở lại `QG-2` do phát hiện bằng chứng gốc mới), Chuyên viên Nghiên cứu được phép nâng/hạ/tách mệnh đề trong `02_SOURCE_DOSSIER.md` với điều kiện ghi rõ mã mệnh đề và căn cứ nguồn mới vào `LEVEL_REVISION_LOG`.

### Bảng Đối chiếu Ngữ khí (Script Tone Mapping Table):

| Mã bằng chứng ở Tầng 2 | Cách viết BỊ CẤM ở Kịch bản (Lạm phát sự thật) | Cách viết HỢP CHUẨN ở Kịch bản |
| :---: | :--- | :--- |
| `I-05` (Sử gia A nhận định tướng B do dự vì sợ thua) | *"Tướng B sợ hãi tột cùng và không dám tiến quân."* ❌ | *"Trong phân tích của sử gia A, sự chậm trễ của tướng B bắt nguồn từ nỗi lo ngại về hỏa lực đối phương."* ✅ |
| `H-02` (Giả thuyết tài liệu bị đánh tráo lúc nửa đêm) | *"Nửa đêm hôm đó, tài liệu đã bị đánh tráo một cách bí mật."* ❌ | *"Suốt nhiều thập kỷ, câu hỏi liệu tập tài liệu có bị đánh tráo trong đêm hay không vẫn là chủ đề gây tranh cãi gay gắt."* ✅ |
| `U-01` (Dân gian đồn rằng thanh kiếm phát sáng) | *"Thanh kiếm phát ra ánh sáng xanh kỳ ảo giữa đêm tối."* ❌ | *"Theo những giai thoại được người dân kể lại bên bếp lửa, thanh kiếm dường như phát ra ánh sáng kỳ ảo."* ✅ |

> **Lưu ý về độ dài gắn nguồn văn nói (`Spoken Alias`):** Tầng 2 gợi ý nhãn ngắn khoảng `<= 5 từ` để lời thoại Tầng 5 gọn tự nhiên, nhưng **tính chính xác về chủ thể, thời điểm và ranh giới phạm vi luôn đứng trên độ dài ký tự** (mở rộng 6–8 từ hoặc gắn nguồn theo nhóm câu khi rút ngắn làm sai lệch chủ thể).

---

## 5. Tiêu chuẩn Chứng minh Hợp lệ, Độc lập Nguồn & Toàn vẹn Thống kê (Entailment & Citation Ethics)

1. **Chứng minh hợp lệ & Ranh giới phạm vi (`Source Entailment` & `Scope Boundary`):**
   - Có mã `SRC-nn` là điều kiện cần, chưa phải điều kiện đủ: nguồn được dẫn phải **chứng minh trực tiếp** đúng phạm vi mệnh đề (`Physical/Catalog Fact`, `Statistical Metric`, `Interpretation`...), tách rõ dữ kiện cấp nhóm/tuyến đường với dữ kiện của từng hiện vật cụ thể, và ghi rõ **Giới hạn nguồn (`Evidence Limitation`)**.
   - **Kỷ luật về sự vắng mặt của bằng chứng (`Absence of Evidence`):** Phải phân biệt 3 trạng thái: *(a)* hồ sơ bác bỏ/chứng minh không có (`DISCONFIRMED`), *(b)* khoảng trống chưa có tư liệu (`GAP / U-n`), và *(c)* chưa thấy trong mẫu khảo sát (`Not Established`). Cấm biến *"không thấy nêu trong các nguồn đã tra"* thành khẳng định *"chưa từng tồn tại trên thực tế"*.
2. **Trung thực về Ngữ cảnh & Phê bình Nguồn Sơ cấp (`Primary Critique`):**
   - Tuyệt đối cấm cắt xén câu chữ ra khỏi bối cảnh (`Quote Mining`). Khi dùng trích dẫn nhân chứng (tùy chọn, không bắt buộc nếu chủ đề không có), phải giữ rõ **ai nói, hoàn cảnh nào và lập trường nào**.
   - **Nguồn sơ cấp không tự động là khách quan:** điện ngoại giao, hồi ký, thông cáo báo chí, hồ sơ bảo tàng hay thống kê chiến tranh đều có động cơ báo cáo, góc nhìn thiên lệch hoặc độ trễ hồi cố — phải ghi nhận bối cảnh lập văn bản ngay trong Bảng nguồn (`Table 1`) và cột `[RED-01]`.
3. **Độc lập Nguồn (`Source Independence` & Tỷ lệ theo Bản chất Dữ kiện):**
   - Hai bài báo/sách cùng dẫn lại từ một công văn hoặc sao chép từ một chuyên khảo gốc **chỉ tính là `1` dòng truyền thừa phụ thuộc**, không phải `2` nguồn xác nhận độc lập.
   - Phân biệt **dữ kiện mục lục đơn giản không tranh chấp** (kích thước hiện vật trên hồ sơ bảo tàng chính thức, ngày ban hành một văn bản luật — đủ căn cứ bằng 1 nguồn sơ cấp chuẩn xác) với **mệnh đề nhân quả, thống kê hoặc có tranh chấp** (yêu cầu đối chiếu `>= 2` luồng nguồn độc lập hoặc giữ nguyên nhãn `I-n`/`H-n` kèm giới hạn đơn nguồn).
4. **Toàn vẹn Thống kê & Định lượng (`Statistical Integrity`):**
   - Mọi số đếm, phần trăm, tỷ trọng ngân sách, tỷ lệ tổn thất hay mốc thời gian đều phải ghi đủ: `Tử số · Mẫu số/Đơn vị · Gross hay Net (nếu là tài chính) · Mốc thời gian cắt số liệu · Bản chất (ước tính / khảo sát / báo cáo tự khai vs kiểm đếm kiểm toán)`. Cấm so sánh hai con số có mẫu số hoặc định nghĩa khác nhau nếu không hiệu chuẩn tường minh.

---

## 6. Tiêu chuẩn Bản quyền Tư liệu Hình ảnh & Video (Copyright & Provenance — 5 Trạng thái)

Tách bạch tuyệt đối **quyền đọc tham khảo để nghiên cứu (`Research Access` trong Bảng 1)** với **quyền xuất bản vào sản phẩm (`Publication Clearance` trong Bảng 3)**: tư liệu dính watermark, paywall hoặc bản quyền chưa rõ không bao giờ tự động đi qua thành tài sản dựng phim. Mọi tư liệu nghe nhìn tuân thủ 5 trạng thái gắn kèm cờ `🟢`/`🔴`:

1. **`🟢 CLEARED` — Phạm vi Công cộng (`Public Domain` / `CC0`) — `Tier B`:**
   - Tư liệu công vụ (`PD-USGov`, NARA), tác phẩm hết hạn bảo hộ, hoặc kho mở bảo tàng (`CMA CC0`, `Met Open Access`, `Rijksmuseum`, Wikimedia PD/CC0). Lưu độ phân giải gốc, đơn vị lưu giữ và mã hiện vật.
2. **`🟢 CLEARED WITH CONDITIONS` — Giấy phép mở có điều kiện (`CC BY` / `CC BY-SA` / Cho phép tái xuất bản kèm ghi công) — `Tier B`:**
   - Được phép sử dụng khi đáp ứng đúng điều kiện giấy phép (ghi công tác giả/giấy phép ở Credit / chú thích cảnh; giữ chú thích *bối cảnh/hiện đại* với `T2`/`T6`). Ghi nguyên văn điều kiện vào Bảng 3.
3. **`🔴 UNVERIFIED` — Chưa xác minh được tình trạng pháp lý (`Use Restriction: Undetermined`):**
   - Chỉ được dùng làm đầu mối nghiên cứu (`SRC`), **cấm** đưa vào bản dựng chính thức khi chưa xác minh rõ hoặc chưa thay bằng tư liệu `🟢`.
4. **`🔴 PERMISSION REQUIRED` — Giữ toàn quyền (`All Rights Reserved`, `CC BY-NC/ND`, ảnh báo chí hiện đại `AP/Reuters/Getty`) — `Tier C` (Cảnh báo Owner):**
   - Cấm tự ý đưa vào cut chính thức. Trình Owner phương án thay thế bằng tư liệu mở / đồ họa `T4`/`T5` hoặc hồ sơ xin phép / đánh giá ngoại lệ pháp lý trước `HG-1`.
5. **`🔴 BLOCKED` — Bị từ chối quyền, dính watermark cổ phiếu hoặc bị nền tảng cấm dùng:**
   - Loại khỏi phương án dựng hình ngay tại Tầng 2.
