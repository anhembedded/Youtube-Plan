# Cài đặt Kỹ thuật, Mặc định Tải lên & Giọng đọc Kênh Tiếng Việt (`CH-4`, `CH-5`, `CH-8`) — Đọc Cổ Vật

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.1 — Đề xuất hiệu chỉnh kỹ thuật và bản địa hóa thị trường Việt Nam (2026-11-28) |
| Trạng thái | Định hướng theo [D-172](../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md); các thay đổi phiên bản 1.1 chờ Owner phê duyệt |
| Chỉ mục kênh VI | [`Channel-vi/README.md`](README.md) (`CH-4`, `CH-5`, `CH-8`) |
| Thị trường mục tiêu | Khán giả tiếng Việt, ưu tiên Việt Nam |
| Tham chiếu gốc | [YouTube-Channel-Settings.md](../Research/YouTube-Channel-Settings.md), [YouTube-Upload-Fields.md](../Research/YouTube-Upload-Fields.md), [Trust-Signals.md](../Research/Trust-Signals.md), `D-031`, `D-033`, `D-127`, `D-156`, `D-172` |

---

## 1. `CH-4` — Cài đặt kỹ thuật YouTube Studio

### 1.1. Channel Settings

Đường dẫn: `YouTube Studio > Settings > Channel`.

| Thẻ | Mục cài đặt | Giá trị đề xuất | Quy tắc áp dụng |
| :--- | :--- | :--- | :--- |
| Basic info | Country of residence | **Vietnam** | Phản ánh đúng quốc gia cư trú thực tế của Owner |
| Basic info | Keywords | Sử dụng danh sách tại §1.2 | Đồng bộ định vị thương hiệu |
| Advanced settings | Audience | **No, set this channel as not made for kids** | Kênh dành cho khán giả phổ thông, không được thiết kế chủ đích cho trẻ em |
| Advanced settings | Automatic dubbing | **Off** | Kiểm soát bản địa hóa và duy trì thử nghiệm EN/VI độc lập |
| Advanced settings | Automatic captions | Bật Don't show potentially inappropriate words | Phương án dự phòng, không thay thế phụ đề chính thức |
| Advanced settings | Disable interest-based ads | Không chọn | Duy trì khả năng quảng cáo cá nhân hóa khi đủ điều kiện |
| Advanced settings | Allow viewers to clip my content | **On** | Cho phép khán giả chia sẻ đoạn video |
| Advanced settings | Third-party AI training | **Off** | Không chủ động cấp quyền sử dụng nội dung cho bên thứ ba huấn luyện AI |
| Advanced settings | Google Ads account linking | Chưa liên kết | Chỉ thiết lập khi có chiến dịch quảng cáo được duyệt |
| Advanced settings | Channel insights sharing | Giữ tắt trong giai đoạn đầu, nếu khả dụng | Đánh giá lại khi phát triển hợp tác thương mại |
| Feature eligibility | Standard features | Enabled | Kiểm tra sau khi tạo kênh |
| Feature eligibility | Intermediate features | Enabled | Xác minh điện thoại để mở khóa các tính năng tương ứng |
| Feature eligibility | Advanced features | Enabled khi đủ điều kiện | Cần cho bình luận ghim, liên kết ngoài và một số tính năng nâng cao |

Việc xác định Audience phải dựa trên đối tượng mà nội dung thực sự hướng tới, không dựa trên mục tiêu doanh thu hoặc khả năng bật bình luận. Nếu có video dành riêng cho trẻ em, phải phân loại phù hợp ở cấp video.

Country of residence không phải công cụ ép thuật toán phân phối video cho người Việt.

### 1.2. Channel Keywords

Danh sách đề xuất để nhập vào YouTube Studio:

```text
Đọc Cổ Vật, Doc Co Vat, cổ vật, cổ vật châu Á, cổ vật Việt Nam, lịch sử châu Á, lịch sử Việt Nam, nghệ thuật cổ, lịch sử nghệ thuật, văn hóa châu Á, hiện vật bảo tàng, di sản văn hóa, khảo cổ học, gốm cổ, đồ đồng cổ, điêu khắc cổ, câu chuyện cổ vật, phim tài liệu lịch sử, khám phá lịch sử, bảo tàng
```

Từ khóa phản ánh định vị nội dung, không được sử dụng để nhồi từ khóa hoặc thu hút các truy vấn không liên quan.

Không sử dụng mặc định các từ khóa như định giá cổ vật, mua bán cổ vật, săn kho báu hoặc đồ cổ phong thủy vì không phù hợp với định vị biên tập.

### 1.3. Xác minh và bảo mật

- Bật xác thực hai bước cho tài khoản quản trị.
- Thiết lập email và phương thức khôi phục an toàn.
- Không công khai email đăng nhập Google.
- Không lưu mật khẩu, số điện thoại, mã khôi phục hoặc API token trong repository.
- Sử dụng Channel Permissions khi cần cấp quyền cộng tác.
- Không chia sẻ tài khoản đăng nhập gốc cho công cụ sản xuất hoặc tác nhân AI.

Tài khoản phải hoàn thành xác minh tính năng trước khi các chức năng tương ứng được đưa vào quy trình xuất bản tự động.

---

## 2. `CH-5` — Upload Defaults và cấu hình xuất bản

### 2.1. Upload Defaults

Đường dẫn: `YouTube Studio > Settings > Upload defaults`.

| Thẻ | Mục | Giá trị mặc định |
| :--- | :--- | :--- |
| Basic info | Title | Để trống |
| Basic info | Description | Footer thương hiệu tĩnh tại §2.2.A |
| Basic info | Visibility | **Private** |
| Basic info | Tags | `Đọc Cổ Vật, cổ vật châu Á, hiện vật bảo tàng, lịch sử nghệ thuật, Doc Co Vat` |
| Advanced settings | License | **Standard YouTube License** |
| Advanced settings | Category | **Education** |
| Advanced settings | Video language | **Vietnamese** |
| Advanced settings | Title & description language | **Vietnamese**, nếu trường khả dụng |
| Advanced settings | Comments | On |
| Advanced settings | Comment moderation | Basic hoặc mức giữ bình luận có khả năng không phù hợp để duyệt |
| Advanced settings | Show likes | On, nếu khả dụng |

Không sử dụng tiêu đề, chapter, nguồn tham khảo, tên hiện vật hoặc nhãn AI động làm mặc định chung cho toàn bộ video.

Upload defaults chỉ là lớp bảo vệ khi upload qua trình duyệt. Mọi phương thức upload khác phải thiết lập metadata độc lập.

### 2.2. Mô tả video (Video Description)

#### A. Footer tĩnh dùng cho Upload Defaults

```text
ĐỌC CỔ VẬT
Mỗi cổ vật, một điều ít ai thấy.

Khám phá lịch sử, nghệ thuật và văn hóa châu Á qua những hiện vật có thật.

Đọc Cổ Vật là dự án nội dung độc lập, không đại diện cho bất kỳ bảo tàng hay tổ chức nào.

#DocCoVat
```

Đây là phần duy nhất nên cài sẵn trong Upload Defaults. Nội dung riêng của từng tập phải được lấy từ `Publish-Pack.md`.

Nếu công cụ xuất bản tự tạo mô tả hoàn chỉnh, mô tả đó phải thay thế trường mặc định, không nối lặp footer.

#### B. Mẫu mô tả hoàn chỉnh — YouTube Long-form

```text
[1–2 câu mở đầu nêu câu hỏi hoặc chi tiết đáng khám phá của hiện vật.]

[1 đoạn ngắn giới thiệu những gì người xem sẽ khám phá trong tập phim.]

NỘI DUNG
00:00 [Chủ đề mở đầu]
[Timestamp] [Chủ đề phân đoạn]
[Chỉ thêm chapters khi có timeline chính xác.]

HIỆN VẬT TRONG VIDEO
• Tên hiện vật: [Tên tiếng Việt]
• Niên đại: [Niên đại]
• Nơi lưu giữ: [Tên bảo tàng]
• Mã hiện vật: [Accession Number]
• Hồ sơ hiện vật: [URL]

NGUỒN THAM KHẢO
1. [Tên nguồn bảo tàng] — [URL]
2. [Tác giả, tên công trình, năm] — [URL/DOI]
3. [Nguồn bổ sung] — [URL/DOI]

HÌNH ẢNH & SẢN XUẤT
Ảnh hiện vật: [Nguồn và giấy phép sử dụng thực tế].
Bản đồ, đồ họa và biên tập: Đọc Cổ Vật.
Dữ liệu bản đồ: [Nguồn, nếu có].
Giọng thuyết minh: AI tiếng Việt [nếu sử dụng].
Hình ảnh phục dựng: [Ghi rõ nếu có].

Nếu phát hiện chi tiết cần bổ sung hoặc đính chính,
bạn có thể để lại bình luận bên dưới.

ĐỌC CỔ VẬT
Mỗi cổ vật, một điều ít ai thấy.

Dự án nội dung độc lập, không đại diện cho bất kỳ bảo tàng hay tổ chức nào.

#DocCoVat #[HashtagChuDe] #[HashtagVanHoa]
```

#### C. Mẫu mô tả — YouTube Shorts

```text
[Câu hỏi hoặc chi tiết bất ngờ về hiện vật.]

[Thông tin ngắn giúp người xem hiểu vì sao chi tiết đó đáng chú ý.]

Hiện vật: [Tên hiện vật]
Niên đại: [Niên đại]
Nguồn ảnh và tư liệu: [Bảo tàng, mã hiện vật, giấy phép, URL]
Giọng thuyết minh: AI tiếng Việt [nếu sử dụng].

#DocCoVat #[HashtagChuDe] #[HashtagVanHoa]
```

Không sử dụng nguyên mô tả Long-form cho Shorts.

Nếu có video dài liên quan, sử dụng tính năng Related Video khi kênh đủ điều kiện. Không phụ thuộc vào URL đặt trong bình luận hoặc mô tả Shorts để điều hướng người xem.

#### D. Mẫu caption — TikTok

```text
[Chi tiết thú vị hoặc câu hỏi khiến người xem tò mò.]

Hiện vật: [Tên hiện vật, niên đại]
Nguồn: [Bảo tàng, mã hiện vật và giấy phép]
Giọng thuyết minh: AI [nếu sử dụng].

#DocCoVat #[HashtagChuDe] #[HashtagLienQuan]
```

Caption phải ngắn gọn, tự nhiên và gắn trực tiếp với câu chuyện. Không sử dụng hàng loạt hashtag thịnh hành không liên quan.

#### E. Mẫu caption — Facebook Reels

```text
[Câu mở đầu gây tò mò về hiện vật.]

[2–3 câu kể chuyện, giải thích chi tiết hoặc cung cấp bối cảnh lịch sử.]

Hiện vật: [Tên hiện vật, niên đại]
Nguồn ảnh và tư liệu: [Bảo tàng, mã hiện vật, URL, giấy phép]
Giọng thuyết minh: AI tiếng Việt [nếu sử dụng].

[Câu hỏi mở dành cho cộng đồng.]

Đọc Cổ Vật — Mỗi cổ vật, một điều ít ai thấy.

#DocCoVat #[HashtagChuDe]
```

### 2.3. Quy tắc ngôn ngữ và metadata

- Dùng tiếng Việt tự nhiên, ưu tiên cách gọi phổ biến đối với người Việt.
- Tên hiện vật có thể kèm tên gốc trong phần hồ sơ và nguồn tham khảo.
- Sử dụng chữ số thông thường cho kích thước, niên đại và năm tháng theo `PM-17`.
- Không công khai mã nội bộ `[SRC-nn]`, `[F-nn]`, `[I-nn]`, `BEAT-ID`, `ASSET-ID` hoặc thông tin debug.
- Không để placeholder chưa được thay thế trong nội dung xuất bản.
- Không tạo chapter khi chưa có timestamp chính xác.
- Chỉ ghi Natural Earth hoặc các nguồn dữ liệu khác khi video thực sự sử dụng.
- Không tuyên bố toàn bộ hình ảnh thuộc CC0 nếu có tài sản sử dụng giấy phép khác.
- Không tự nhận có đội ngũ chuyên gia hoặc tổ chức nghiên cứu nếu thực tế không có.
- Các nguồn công khai phải đủ thông tin để người xem truy tìm và kiểm chứng.

Tags chỉ có vai trò bổ trợ, không phải yếu tố SEO trọng tâm. Tiêu đề, thumbnail, nội dung và phản ứng của khán giả được ưu tiên trong quy trình tối ưu hóa.

### 2.4. AI Disclosure Policy

Không áp dụng một giá trị AI disclosure cố định cho mọi video hoặc mọi nền tảng.

Quyết định khai báo phải dựa trên các tài sản thực tế xuất hiện trong bản dựng cuối cùng và chính sách đang có hiệu lực.

| Trường hợp | YouTube | TikTok | Facebook Reels |
| :--- | :--- | :--- | :--- |
| Ảnh thật, lời đọc do Owner thu âm, không có yếu tố AI cần khai báo | No | Off | Off |
| AI hỗ trợ nghiên cứu, kịch bản hoặc phụ đề, không tạo nội dung chân thực cần khai báo | Thông thường không cần | Không bắt buộc chỉ vì hỗ trợ sản xuất | Không bắt buộc chỉ vì hỗ trợ sản xuất |
| Giọng thuyết minh AI tự nhiên, không giả mạo nhân vật | Đánh giá theo chính sách hiện hành; khai báo Yes nếu thuộc trường hợp yêu cầu hoặc còn chưa rõ | **On** theo chuẩn bảo thủ của kênh đối với âm thanh AI chân thực | **On** |
| Clone giọng người khác có quyền sử dụng | **Yes** theo chuẩn bảo thủ; kiểm tra chính sách và quyền sử dụng | **On** | **On** |
| Hình ảnh hoặc video phục dựng AI trông như tư liệu thật | **Yes** | **On** | **On** |
| Đồ họa cách điệu rõ ràng, không gây hiểu nhầm là tư liệu thật | Kiểm tra theo ngữ cảnh | Kiểm tra theo ngữ cảnh | Kiểm tra theo ngữ cảnh |
| Nhạc được tạo bằng AI | Đánh giá theo quy định GenAI hiện hành | Đánh giá theo chính sách âm thanh AI | Đánh giá theo chính sách âm thanh AI |

Quy định nội bộ:

1. Luôn ghi rõ giọng thuyết minh AI trong mô tả nếu sử dụng.
2. Không giả mạo giọng của chuyên gia, nhân vật lịch sử hoặc đại diện bảo tàng.
3. Phân biệt hình ảnh hiện vật thật với hình ảnh minh họa hoặc phục dựng.
4. Không sử dụng việc chỉnh sửa metadata nhằm né tránh hệ thống nhận diện AI.
5. Kiểm tra lại chính sách khi nền tảng thay đổi điều khoản hoặc giao diện khai báo.
6. Nếu chưa xác định được yêu cầu khai báo, chuyển Owner kiểm tra trước khi xuất bản.

### 2.5. Pinned Comment và Community Interaction

Bình luận ghim gồm hai thành phần:

- Câu hỏi gắn trực tiếp với chi tiết, câu chuyện hoặc cách diễn giải hiện vật.
- Thông tin nguồn bổ sung hoặc lời mời góp ý, đính chính.

**Mẫu tiêu chuẩn:**

```text
Nếu chưa biết công dụng của hiện vật này, bạn sẽ đoán nó được tạo ra để làm gì?

Hồ sơ hiện vật và các nguồn tham khảo được ghi trong phần mô tả. Nếu bạn có thêm tư liệu hoặc nhận thấy chi tiết cần đính chính, hãy chia sẻ cùng Đọc Cổ Vật nhé.
```

**Mẫu dành cho video có cách diễn giải chưa thống nhất:**

```text
Bạn nghiêng về cách giải thích nào cho chi tiết này? Vì sao?

Đây là một trong những vấn đề vẫn còn được thảo luận. Các nguồn được sử dụng trong video đã được ghi tại phần mô tả.
```

Không lặp nguyên danh sách nguồn dài từ description vào bình luận ghim, trừ khi có lý do biên tập cụ thể.

Nếu tính năng ghim không khả dụng trên tài khoản hoặc nền tảng, đăng bình luận thông thường khi phù hợp.

Không tạo bình luận giả, tương tác giả hoặc hệ thống bình luận tự động mang tính spam.

### 2.6. Originality và YPP Readiness

Giữ `Q-036` ở trạng thái cần theo dõi cho đến khi có đủ căn cứ đánh giá mô hình hai kênh EN/VI.

Các nguyên tắc:

- Có quyền sử dụng ảnh hiện vật không đồng nghĩa với việc đủ điều kiện kiếm tiền.
- Không sản xuất hàng loạt video chỉ thay tên hiện vật trên một kịch bản cố định.
- Mỗi tập phải có câu hỏi nghiên cứu, lập luận và giá trị biên tập riêng.
- Bản tiếng Việt phải được bản địa hóa thực chất, không mặc định chỉ thay audio tiếng Anh.
- Cho phép sử dụng chung ảnh gốc, dữ liệu nghiên cứu, bản đồ và công nghệ sản xuất giữa hai kênh.
- Lưu hồ sơ nghiên cứu, kịch bản, timeline, thông tin quyền sử dụng và lịch sử biên tập.
- Không xem việc qua Copyright Checks là bằng chứng đã đáp ứng toàn bộ chính sách YPP.

---

## 3. `CH-8` — Giọng đọc và hệ thống âm thanh tiếng Việt

### 3.1. Voice Identity

**Vai trò giọng đọc:** Người dẫn chuyện am hiểu, điềm tĩnh, gần gũi, dẫn dắt người xem khám phá hiện vật.

**Giọng baseline:** `Trung - Soft, Smooth and Narrative`.

| Thành phần | Giá trị đề xuất |
| :--- | :--- |
| Provider | ElevenLabs |
| Voice display name | Trung - Soft, Smooth and Narrative |
| Voice ID | Chờ trích xuất từ tài khoản |
| Model ID | `eleven_v4`, nếu tương thích giọng và pipeline |
| Language | `vi` |
| Accent | Chờ đánh giá mẫu thực tế |
| Voice profile status | **Candidate — chưa khóa chính thức** |
| Commercial usage | Bắt buộc xác minh quyền sử dụng |
| Fallback voice | Chưa lựa chọn |

Không xem tên hiển thị giọng là định danh kỹ thuật duy nhất. Sau khi phê duyệt, lưu `voice_id` và cấu hình model thực tế để tái tạo kết quả ổn định.

Không tự động chuyển model hoặc giọng đọc khi API xảy ra lỗi mà không có phương án fallback đã được duyệt.

### 3.2. Chất giọng thương hiệu

Giọng đọc cần đạt các tiêu chí:

- Tiếng Việt tự nhiên, rõ thanh điệu và phụ âm cuối.
- Điềm tĩnh nhưng không đều đều.
- Có khả năng tạo tò mò mà không cường điệu.
- Biết nhấn vào chi tiết hiện vật và bước chuyển trong lập luận.
- Không tạo cảm giác đọc bản tin hoặc quảng cáo.
- Hạn chế cảm xúc quá mức, đặc biệt đối với chủ đề tín ngưỡng, nghi lễ và di sản.
- Không gồng giọng trầm hoặc kéo chậm nhân tạo để tạo cảm giác lịch sử.

Phong cách: **Curious Museum Documentary — Phim tài liệu khám phá hiện vật.**

### 3.3. Narrative Delivery Profiles

Các profile dưới đây là thông số thử nghiệm, cần hiệu chỉnh bằng audio thực tế.

| Profile | Tốc độ tham chiếu | Phạm vi sử dụng |
| :--- | :--- | :--- |
| `VI-HOOK` | 220–260 âm tiết/phút | Mở đầu, chi tiết gây tò mò |
| `VI-OBSERVE` | 180–210 âm tiết/phút | Quan sát hình dáng, hoa văn, chất liệu |
| `VI-EXPLAIN` | 190–225 âm tiết/phút | Giải thích lịch sử và bối cảnh |
| `VI-REVEAL` | 170–200 âm tiết/phút | Phát hiện quan trọng, chuyển góc nhìn |
| `VI-REFLECT` | 170–195 âm tiết/phút | Kết luận và suy ngẫm |
| `VI-SHORT` | 220–260 âm tiết/phút | Video ngắn có nhịp khám phá nhanh |

Các profile mô tả kết quả giọng đọc mong muốn, không mặc định tương ứng với tham số API có sẵn.

Không ép giọng TTS phải đạt một tốc độ cố định bằng cách tăng tốc hoặc giảm tốc toàn bộ audio. Ưu tiên điều chỉnh kịch bản, dấu câu, ngắt đoạn và cách tạo giọng.

### 3.4. Sentence Length & Pause Rules

| Thông số | Short 9:16 | Long 16:9 |
| :--- | :--- | :--- |
| Tốc độ baseline thử nghiệm | 220–260 âm tiết/phút | 190–225 âm tiết/phút |
| Độ dài câu ưu tiên | 8–20 âm tiết | 12–28 âm tiết |
| Cảnh báo câu dài | Trên 25 âm tiết | Trên 35 âm tiết |
| Nghỉ tự nhiên giữa ý | 0,15–0,45 giây | 0,25–0,65 giây |
| Nghỉ nhấn mạnh | 0,5–1,0 giây | 0,7–1,5 giây |
| Khoảng thở tại chuyển phân đoạn | Theo nhịp hình ảnh | 1,0–3,0 giây khi cần |

Không sử dụng trần câu như điều kiện cắt máy móc. Ý nghĩa, độ tự nhiên và khả năng hiểu của người nghe được ưu tiên.

Khoảng nghỉ phải gắn với chức năng kể chuyện, không chèn tự động một khoảng nghỉ giống nhau ở mọi beat.

### 3.5. Quy chuẩn phát âm tiếng Việt

Duy trì hai lớp văn bản:

**Display Text**

- Sử dụng cách viết chính thức của tên riêng, niên đại, thuật ngữ và mã hiện vật.
- Dùng cho phụ đề, hồ sơ, đồ họa và nội dung công khai.

**Spoken Text**

- Sử dụng cách đọc phù hợp cho TTS.
- Chuẩn hóa số, đơn vị đo, năm tháng và chữ viết tắt.
- Điều chỉnh phiên âm đối với những từ model đọc sai.
- Không thay đổi ý nghĩa hoặc thông tin nghiên cứu.

Ví dụ:

| Display Text | Spoken Text |
| :--- | :--- |
| 19,1 cm | Mười chín phẩy một xăng-ti-mét |
| Thế kỷ III TCN | Thế kỷ thứ ba trước Công nguyên |
| 221–206 TCN | Từ năm hai trăm hai mươi mốt đến năm hai trăm linh sáu trước Công nguyên |
| CC0 | Không bắt buộc đọc nếu chỉ xuất hiện trong credit |
| 1994.203 | Không bắt buộc đọc nếu chỉ xuất hiện trên thẻ hồ sơ |

Tên riêng khó phải được kiểm tra bằng mẫu audio trước khi sản xuất toàn bộ phân đoạn.

Không sử dụng phiên âm do AI tự suy đoán nếu không có căn cứ. Ưu tiên cách gọi đã được sử dụng phổ biến trong tài liệu tiếng Việt và nguồn có thẩm quyền.

### 3.6. Voice Benchmark trước khi khóa giọng

Thực hiện thử nghiệm giọng Trung với ít nhất ba mẫu:

| Sample | Nội dung | Thời lượng mục tiêu |
| :--- | :--- | :--- |
| `VOICE-BENCH-01` | Hook và câu hỏi khám phá | 20–30 giây |
| `VOICE-BENCH-02` | Giải thích kỹ thuật, lịch sử, tên riêng | 45–60 giây |
| `VOICE-BENCH-03` | Kết luận và suy ngẫm | 20–30 giây |

Đánh giá trên loa điện thoại, tai nghe và hệ thống loa thông thường.

Tiêu chí: độ tự nhiên, phát âm, nhịp kể, độ nhất quán giữa các đoạn, khả năng thể hiện cảm xúc và sự phù hợp với thương hiệu.

Owner phê duyệt tại `HG-3` hoặc gate phù hợp trước khi chuyển voice profile sang `APPROVED`.

### 3.7. Audio Mixing & Loudness

| Thành phần | Quy chuẩn đề xuất |
| :--- | :--- |
| Narration stem | −14 LUFS-I ±1 LU theo baseline hiện tại |
| Narration true peak | ≤ −1 dBTP |
| Final master loudness | −14 LUFS-I ±1 LU, đo và điều chỉnh sau khi trộn |
| Final master true peak | ≤ −1 dBTP |
| BGM khi có lời | Thử nghiệm thấp hơn lời dẫn khoảng 16–22 dB, cùng phương pháp đo |
| BGM khi không lời | Có thể tăng phù hợp với nhịp cảm xúc |
| SFX | Không che lời dẫn hoặc gây giật mình thiếu chủ đích |
| Archival audio | Giữ bản chất tư liệu và ghi nguồn |
| Audio master | WAV PCM, 48 kHz, ưu tiên 24-bit |
| Delivery audio | Theo cấu hình xuất video đã duyệt |

Các mức loudness trên là tiêu chuẩn sản xuất nội bộ, không phải điều kiện bắt buộc do YouTube đặt ra.

Thông số hiện tại `bed_default_db: 6.0` phải được đối chiếu với implementation của Vidkit trước khi thay đổi. Không suy đoán rằng giá trị 6.0 là gain dương, mức giảm gain hoặc chênh lệch loudness.

BGM ducking cần được điều chỉnh theo từng phân đoạn, thay vì sử dụng một mức gain cố định cho toàn bộ video.

Đo lại loudness và true peak trên bản dựng cuối cùng, không chỉ trên narration stem.

### 3.8. Provenance & C2PA

C2PA và metadata nguồn gốc tài sản được xử lý theo khả năng của công cụ sản xuất và quy chuẩn minh bạch của AMN-8.

Không loại bỏ metadata có chủ đích nhằm tránh nhãn AI.

Nếu tham số `c2pa = 0` là yêu cầu kỹ thuật của một định dạng hoặc công cụ cụ thể, phải ghi rõ:

- Công cụ và tham số áp dụng.
- Lý do kỹ thuật.
- Tài sản nào chịu ảnh hưởng.
- Cơ chế lưu thông tin nguồn gốc thay thế.
- Trách nhiệm khai báo AI khi xuất bản.

Mọi tài sản AI phải có thông tin nguồn gốc nội bộ ngay cả khi định dạng xuất không hỗ trợ Content Credentials.

### 3.9. Silent End Card — `FX-21`

Áp dụng theo `D-156`.

Trong 3–4 giây cuối của thẻ hồ sơ hiện vật:

- Không có narration.
- Không có hiệu ứng âm thanh nhấn hoặc âm thanh nhận diện thương hiệu.
- BGM có thể tiếp tục ở mức thấp và kết thúc tự nhiên.
- Room tone `SFX-25` được phép nếu phù hợp.
- Không sử dụng `OUTRO-01` cũ có lời nhắc đến `Objects of Asia`.
- Không đọc lại tên kênh hoặc kêu gọi đăng ký trên thẻ hồ sơ.

Silent End Card có nghĩa là không lời và không hiệu ứng âm thanh nổi bật, không đồng nghĩa với mức âm thanh bằng không.

Thời lượng này phải được cộng vào timeline ngoài thời lượng narration.

---

## 4. Publish Automation Contract

Đối với mọi video được xuất bản bằng pipeline tự động, `Publish-Pack.md` và metadata có cấu trúc của từng tập là nguồn dữ liệu chính thức.

Các trường tối thiểu phải có:

```yaml
channel: doccovat
locale: vi-VN
content_language: vi
platform: youtube
format: long
title: null
description: null
tags: []
category: education
privacy_status: private
made_for_kids: false
license: standard
thumbnail_path: null
subtitle_path: null

ai_disclosure:
  synthetic_narration: null
  synthetic_visuals: null
  realistic_reconstruction: null
  synthetic_music: null
  platform_label: null
  reviewed: false

sources: []
rights_verified: false

approval:
  owner_reviewed: false
  mobile_qa_passed: false
  publish_approved: false
```

Đây là schema logic đề xuất, chưa phải schema API hoặc cấu hình Vidkit đã được xác nhận.

Adapter của từng nền tảng chịu trách nhiệm chuyển các giá trị logic thành trường API hoặc thao tác UI tương ứng.

Không xuất bản nếu còn trường bắt buộc chưa điền, quyền sử dụng chưa xác minh hoặc chưa có phê duyệt của Owner.

---

## 5. Human Gate — Kiểm tra trước xuất bản

- [ ] Tiêu đề và thumbnail phù hợp với khán giả Việt.
- [ ] Mô tả không chứa placeholder hoặc mã nội bộ.
- [ ] Tên hiện vật và thông tin bảo tàng chính xác.
- [ ] Nguồn tham khảo đầy đủ.
- [ ] Giấy phép sử dụng hình ảnh đã được kiểm tra.
- [ ] Phụ đề tiếng Việt đúng chính tả và dấu thanh.
- [ ] Giọng đọc tự nhiên, không sai tên riêng hoặc thuật ngữ.
- [ ] Final master đạt yêu cầu âm thanh.
- [ ] Kiểm tra nhãn AI theo từng nền tảng.
- [ ] Kiểm tra bản dựng trên điện thoại.
- [ ] Kiểm tra tình trạng Copyright Checks và hạn chế phân phối nếu có.
- [ ] Xác nhận `end-card` đúng quy chuẩn.
- [ ] Owner phê duyệt chuyển Private sang Public hoặc Schedule.

---

## 6. Nguồn chính sách kỹ thuật cần bổ sung vào Research

- YouTube Channel Settings: https://support.google.com/youtube/answer/2976814
- YouTube Upload Defaults: https://support.google.com/youtube/answer/2660027
- YouTube Feature Eligibility: https://support.google.com/youtube/answer/9891124
- YouTube GenAI Disclosure: https://support.google.com/youtube/answer/14328491
- YouTube Monetization Policies: https://support.google.com/youtube/answer/1311392
- YouTube Sharing Links: https://support.google.com/youtube/answer/13748639
- YouTube Video Tags: https://support.google.com/youtube/answer/146402
- TikTok AI-generated Content: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- Meta AI Labeling: https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/
- ElevenLabs Models: https://elevenlabs.io/docs/overview/models

Các chính sách nền tảng phải được đối chiếu định kỳ và tại thời điểm xuất bản nếu có thay đổi liên quan.
