# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Định dạng:** Bản dài tài liệu (16:9)
- **Ngôn ngữ:** Tiếng Việt (Vietnamese)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Channel-vi/`)
- **Ngày lập:** 2026-12-02
- **Trạng thái:** 🟢 Pass (QG-5 — chờ Owner chọn giọng và thu thử)
- **Phiên bản kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`ARTIFACT_VERSION: 1.0`, `QG-5 PASS`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Chờ Owner quyết định theo `D-127`):
- [ ] Giọng đọc AI tiếng Việt (theo nhà cung cấp Owner phê duyệt cho `Channel-vi/`).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định `D-127`).

### Thông số Kỹ thuật Tham khảo (`Profile B: Long 16:9`):
| Thông số | Giá trị cấu hình đề xuất | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `[Chờ Owner chọn giọng chuẩn Channel-vi/]` | Giọng trung tính Bắc–Nam, ấm áp, chững chạc như một người bạn am hiểu cùng khám phá vấn đề |
| **Engine / Model và ngôn ngữ** | `[Chờ Owner chỉ định TTS / người thu]` | Chỉ áp dụng thẻ diễn xuất khi đã xác minh hỗ trợ trên đúng model; bản chép dưới đây dùng văn bản sạch |
| **Tốc độ đọc (Speed / Rate)** | Mục tiêu **`120–145 WPM`** (tính trên mốc **`135` tiếng/phút** `effective`) | Giữ độ thoáng để khán giả kịp suy ngẫm trước các khái niệm và dữ kiện đối chứng |
| **Sắc thái biểu cảm** | Điềm tĩnh, thông minh, tiết chế (*Restrained, Grounded & Dignified*); dí dỏm rất nhẹ ở `B13` | Không lên gân giảng đạo, không hài hước trên nỗi đau người dân |
| **Xử lý âm thanh thô** | Lọc ồn nền, De-ess, EQ cắt trầm `< 80 Hz`, xuất chuẩn `-14.0 LUFS (±1.0)`, `TP <= -1.0 dBFS` | Sạch tiếng trước khi trộn cùng nhạc nền (`12–26 dB` dưới giọng) và Room Tone `-36 dB` |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

*Ghi chú quy chuẩn:* Chỉ dẫn bên dưới là hướng dẫn đọc tiếng Việt dành cho người thu hoặc để Owner kiểm trên đoạn mẫu `20 s`. Chưa chèn ký hiệu IPA hay respelling ép buộc vào trong khối `text` của TTS cho tới khi Owner chốt nhà cung cấp giọng cụ thể và nghe thử thực tế.

| Từ ngữ gốc | Hướng dẫn đọc cho người / Lưu ý trọng âm | Cú pháp máy đã xác minh (nếu dùng) | Cơ sở và trạng thái nghe |
| :--- | :--- | :--- | :--- |
| **Ngô Đình Nhu / Ngô Đình Diệm** | Đọc chuẩn thanh điệu tiếng Việt, ngắt rõ `Ngô Đình Nhu` | Không dùng (đọc trực tiếp tiếng Việt) | Tên nhân vật lịch sử VN · `Chờ nghe mẫu` |
| **Dinh Gia Long / Gia Định** | Đọc rõ `Gia Long`, `Gia Định` (âm `d` nhẹ trung tính) | Không dùng | Địa danh lịch sử VN · `Chờ nghe mẫu` |
| **Vĩnh Long / Kiến Hòa / Long An / An Giang / Cà Mau** | Đọc chuẩn dấu hỏi/ngã; tách rõ hai âm tiết | Không dùng | Địa danh miền Nam · `Chờ nghe mẫu` |
| **Phú Yên / Tây Ninh / Củ Chi / Tân Thành / Bến Tượng** | Đọc rõ tên địa danh, không nuốt vần cuối `Tượng` | Không dùng | Địa danh thực địa · `Chờ nghe mẫu` |
| **Đỗ Mậu / Trần Văn Đôn** | Đọc rõ thanh nặng/huyền `Đỗ Mậu`, `Trần Văn Đôn` | Không dùng | Nhân chứng lịch sử VN · `Chờ nghe mẫu` |
| **Rufus Phillips** | Đọc gợi gần `/ru-phớt phi-líp/` (tránh đọc ngắt sai chữ `Ph`) | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS II/227`) · `Chờ test 20 s` |
| **Theodore Heavner** | Đọc gợi gần `/thê-ô-đo hép-nơ/` | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS II/116`) · `Chờ test 20 s` |
| **Earl Young** | Đọc gợi gần `/ơ-lơ giăng/` hoặc `/ơn giăng/` | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS IV/352`) · `Chờ test 20 s` |
| **Maxwell Taylor** | Đọc gợi gần `/mắc-oeo tây-lơ/` | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS II/319`) · `Chờ test 20 s` |
| **William Sullivan** | Đọc gợi gần `/uy-li-am xu-li-vân/` | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS IV/382`) · `Chờ test 20 s` |
| **Roger Hilsman** | Đọc gợi gần `/rô-giơ hin-xmân/` | Chưa cấu hình provider | Ngoại danh Mỹ (`FRUS 1964 I/90`) · `Chờ test 20 s` |
| **Thomas Hobbes** | Đọc gợi gần `/thô-mát hóp/` (âm cuối nhẹ, không đọc tách hai âm tiết) | Chưa cấu hình provider | Triết gia Anh · `Chờ test 20 s` |
| **James C. Scott** | Đọc gợi gần `/giêm xi x-cót/` | Chưa cấu hình provider | Học giả Mỹ (`1998`) · `Chờ test 20 s` |
| **Hannah Arendt** | Đọc gợi gần `/ha-na a-ren/` | Chưa cấu hình provider | Triết gia chính trị · `Chờ test 20 s` |
| **Santa Claus** | Đọc quen thuộc kiểu Việt `/xan-ta cờ-lo/` (hoặc tiếng Anh rõ nếu giọng đa ngữ) | Chưa cấu hình provider | Trích dẫn phát biểu Nhu (`FRUS II/323`) · `Chờ test 20 s` |
| **ki-lô-mét** | Đọc đủ 3 âm tiết `ki-lô-mét` | Không dùng | Quy tắc đơn vị mét (`vi-rules §5`) · `Chờ nghe mẫu` |
| **tính khả đọc** | Đọc rõ từng chữ `tính khả đọc` với nhịp nhấn nhẹ | Không dùng | Thuật ngữ *legibility* chuyển Việt · `Chờ nghe mẫu` |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi model đã cấu hình:** Toàn bộ các khối `text` dưới đây là **văn bản sạch 100%** (không chứa `[F-n]`, không chứa thẻ `[pause]`/`<break>` SSML). Đã rà soát sạch bằng `.github/scripts/strip_voice_tags.py --markdown --check --allow=`. Toàn bộ con số và mốc năm đã quy chuẩn thống nhất sang dạng chữ tiếng Việt (`một nghìn chín trăm...`).
  - Dấu phẩy `,`: Ngắt nhịp ngắn giữa các vế câu.
  - Dấu chấm `.`: Ngắt trọn câu trần thuật để người nghe tiêu hóa dữ kiện.
  - Dấu hai chấm `:` / dấu hỏi `?`: Tạo độ nhấn chuyển ý hoặc đặt câu hỏi khám phá.
- **Chuẩn Khoảng lặng chính xác cho Tầng 6–8 (`video-retime` & Silence Map):** Ghi thành chú thích dựng nằm **ngoài** khối `text`:
  - `[Ghi chú dựng — Mở đầu B01]: Giữ 1.5 s gió đồng nhẹ trước câu mở (0:00–0:01.5).`
  - `[Ghi chú dựng — Khoảng lặng 1 (cuối B02)]: Chèn/giữ 1.5 s Room Tone -36 dB sau Beat B02 (~0:28.5–0:30), giữ ảnh hồ sơ năm 1962.`
  - `[Ghi chú dựng — Khoảng lặng 2 (cuối B10)]: Chèn/giữ 1.5 s Room Tone -36 dB sau Beat B10 (~5:34.5–5:36), giữ sơ đồ cánh cổng ban đêm.`
  - `[Ghi chú dựng — Chuyển cảnh B15]: Giữ 2.0 s khoảng thở âm thanh lật trang hồ sơ quanh Beat B15 (8:24–8:46).`
  - `[Ghi chú dựng — Chuyển cảnh B20]: Giữ 2.0 s khoảng thở nhạc dừng + nốt trầm quanh Beat B20 (11:54–12:18).`
  - `[Ghi chú dựng — Khoảng lặng 3 (cuối B23)]: Chèn/giữ 2.5 s Room Tone -36 dB sau câu hỏi kết Beat B23 (~14:15.5–14:18), giữ nguyên hình ảnh tĩnh cánh cổng mở trước khi vào B24.`
  - `[Ghi chú dựng — Beat B24 (Không lời)]: Giữ 20.0 s không lời cuối video (10.0 s bảng Selected Sources + 10.0 s End Screen chuẩn Channel-vi/, không đọc CTA).`

---

## Bản chép Tạo giọng Từng Beat (`B01..B23` — `B24` không có lời)

### B01 · 0:00–0:16 · Tình huống hàng rào từ hai phía
- `[Ghi chú dựng]: Giữ 1.5 s gió đồng mở đầu trước lời B01.`

```text
Con người dựng hàng rào vì hai lý do: ngăn thứ gì đó đi vào, hoặc ngăn thứ gì đó đi ra. Nhìn từ xa, hai loại rào ấy chẳng khác mấy.
```

### B02 · 0:16–0:30 · Điều thứ ba của năm 1962

```text
Nhưng năm một nghìn chín trăm sáu mươi hai ở miền Nam Việt Nam, có người tin hàng rào còn dạy dân cách tự do.
```

- `[Ghi chú dựng — Khoảng lặng 1]: Giữ 1.5 s Room Tone -36 dB sau Beat B02 (~0:28.5–0:30).`

### B03 · 0:30–1:10 · Bài toán nông thôn tại Dinh Gia Long

```text
Người mang ý tưởng ấy là Cố vấn Ngô Đình Nhu, em trai Tổng thống Ngô Đình Diệm. Ngày một tháng mười hai năm một nghìn chín trăm sáu mươi hai, ông tiếp các thượng nghị sĩ Mỹ tại Dinh Gia Long. Biên bản ghi ông Nhu nêu tỷ lệ tám mươi bảy phần trăm dân sống ở nông thôn và ba vấn đề lớn. Đó là mặc cảm nhục nhã, tâm trí chia rẽ và chiến tranh lật đổ.
```

### B04 · 1:10–1:50 · Hai dòng điện và chủ nghĩa Nhân vị

```text
Ông Nhu cho rằng dân chủ hình thức áp từ trên xuống dễ dẫn tới đảo chính. Ông chê báo chí phương Tây non kinh nghiệm. Họ chỉ lo lấy cảm tình mà quên tổ chức dân. Ông ví chuyên quyền và dân chủ như hai dòng điện trái dấu dễ gây sấm sét. Nhưng nếu điều hòa qua Ấp Chiến lược theo thuyết Nhân vị kép, chúng tạo ra sức mạnh.
```

### B05 · 1:50–2:30 · Tự do tự giành lấy và khế ước xã hội

```text
Trong cuộc gặp đó, ông khẳng định tự do tự giành lấy quý hơn tự do ông già Noel ban phát. Ngày hai mươi hai tháng sáu năm một nghìn chín trăm sáu mươi hai, ông nói với cố vấn Mỹ Rufus Phillips chiến tranh phải đưa dân chủ về ấp. Ông đòi bầu kín trước khi trao hiến chương, cấm cán bộ chỉ định người dân bầu ai. Với ông, hiến chương ấy là một khế ước xã hội giữa tỉnh và ấp.
```

### B06 · 2:30–3:10 · Dòng ghi chú cuối biên bản tháng 6/1962

```text
Nhưng ngay cuối văn bản ngày hai mươi lăm tháng sáu năm một nghìn chín trăm sáu mươi hai, cố vấn Phillips ghi thêm một cảnh báo. Đi thực tế Phú Yên và Tây Ninh, ông thấy nhiều đội cán bộ ép bầu cử dù báo cáo ghi là bỏ phiếu kín. Theo Phillips, bộ máy địa phương dường như nặng về kiểm soát và trấn áp. Bản vẽ trong phòng họp bắt đầu bước ra đồng ruộng.
```

### B07 · 3:10–3:46 · Nơi hàng rào thực sự chặn được mối đe dọa

```text
Để công bằng, ta hãy nhìn vùng nông thôn thời chiến. Đầu năm một nghìn chín trăm sáu mươi hai, thư Theodore Heavner và khảo sát Mỹ ghi nhận đổi khác ở Vĩnh Long và Kiến Hòa. Nơi từng bất an ban đêm bỗng yên ổn hơn, người thân từ Sài Gòn về ăn Tết sau nhiều năm. Nhóm khảo sát Mỹ nhận xét nơi nào chặn được đe dọa trực tiếp thì dân thấy rõ lợi ích.
```

### B08 · 3:46–4:22 · Câu hỏi từ trang 13 sách Sài Gòn

```text
Mặt trái của lời đề nghị nằm ngay trong sách Sài Gòn in tháng hai năm một nghìn chín trăm sáu mươi ba. Trang mười ba viết ấp chiến lược dựng để bảo vệ, không phải giam cầm. Chính tác giả tự cảnh báo điều này. Nếu xây rào mà bất công vẫn còn, dân sẽ tin mình bị giam. Cánh cổng đứng yên ở đó, nhưng nó thực sự bảo vệ ai?
```

### B09 · 4:22–5:02 · Đêm ở Long An và lệnh cấm ứng cứu

```text
Hồ sơ Long An cuối năm một nghìn chín trăm sáu mươi ba cho thấy phép thử rơi vào ban đêm. Quan chức Mỹ Earl Young ghi nhiều ấp chỉ có mười đến mười hai nông dân cầm súng săn tự vệ. Khi du kích đánh ban đêm, quân chủ lực vắng mặt. Lý do không chỉ vì thiếu quân. Bức điện ngày bảy tháng mười hai năm một nghìn chín trăm sáu mươi ba xác nhận lệnh và chính sách cấm quân chủ lực di chuyển ban đêm.
```

### B10 · 5:02–5:36 · Hobbes và ranh giới khế ước bảo vệ

```text
Trước tình thế đó, triết gia Anh thế kỷ mười bảy Thomas Hobbes giúp gọi đúng tên vấn đề. Con người nhường bớt tự do cho nhà nước để đổi lấy an toàn. Nhưng ông đặt ra giới hạn rõ ràng. Nghĩa vụ phục tùng chấm dứt ngay khi sự bảo vệ không còn. Nơi nào tiếp viện chỉ tới lúc trời sáng, giao kèo đã đứt trong đêm.
```

- `[Ghi chú dựng — Khoảng lặng 2]: Giữ 1.5 s Room Tone -36 dB sau Beat B10 (~5:34.5–5:36).`

### B11 · 5:36–6:20 · Cây tre ba năm và vụ thuốc lá Củ Chi

```text
Nếu ban đêm hỏi về an toàn, ban ngày mở ra câu chuyện từ cây tre. Đầu năm một nghìn chín trăm sáu mươi hai, nhóm nghiên cứu Mỹ phỏng vấn nông dân vùng Chiến dịch Bình Minh quanh Sài Gòn. Dân gánh bốn mươi lăm đến chín mươi ngày công, đi xa tới một trăm ki-lô-mét. Họ nộp hết tre mất ba năm mọc lại để dựng rào mục sau một năm. Vụ thuốc lá rớt còn một phần mười, mức mà chính nông dân gọi là thất bại.
```

### B12 · 6:20–7:04 · Hai thế giới nhìn cùng một ngôi làng

```text
Trong mắt bộ máy quản lý, ngôi làng cần gọn và dễ đếm hơn. Văn kiện năm một nghìn chín trăm sáu mươi hai tại An Giang chốt chu vi ấp tối đa hai ki-lô-mét rưỡi. Cụm ấp Tân Thành ở Cà Mau khóa một cổng từ sáu giờ tối tới sáu giờ sáng. Mỗi nhà gắn biển số, treo ảnh nhân khẩu. Sử học Việt Nam cùng hồi ức tướng Đỗ Mậu chỉ ra kiểu đóng khung này ngược làng mở Nam Bộ. Nó cắt nông dân khỏi ruộng quen và mồ mả cha ông.
```

### B13 · 7:04–7:44 · Nhà trên giấy và bô lão trong làng

```text
Quản lý một ngôi làng trên giấy có lợi thế rất lớn. Những ngôi nhà bằng mực chẳng bao giờ cãi lại khi bạn dời chỗ chúng. Người sống bên trong thì có. Ngày ba mươi mốt tháng mười hai năm một nghìn chín trăm sáu mươi ba, quan chức Mỹ William Sullivan ghi chương trình ở Đồng bằng chạy theo lối càn quét nhanh. Dân xa ruộng, bô lão mất quyền trước cán bộ trẻ từ miền Trung. Nhiều nơi, cư dân tự tháo rào về đất cũ.
```

### B14 · 7:44–8:24 · James C. Scott và ba năm chờ đợi

```text
Cùng nhìn bụi tre, hai đôi mắt thấy hai thế giới khác nhau. Với viên chức lập dự toán, tre là vật liệu dựng rào, còn với nông dân đó là ba năm chờ đợi. Học giả James C. Scott viết cuốn sách năm một nghìn chín trăm chín mươi tám giải thích cái nhìn từ trên cao này. Ông gọi xu hướng giản lược xã hội phức tạp thành ô dễ đo đếm là tính khả đọc. Trong sách, Scott nêu Ấp Chiến lược làm ví dụ.
```

### B15 · 8:24–8:46 · Đếm hàng rào hay đếm lòng người
- `[Ghi chú dựng]: Giữ khoảng thở lật hồ sơ 2.0 s chuyển sang Chặng 5.`

```text
Hàng rào dựng xong rất dễ cộng dồn thành con số trên sổ sách. Nhưng lòng người lại đi lối khác.
```

### B16 · 8:46–9:40 · Từ đường cong 6.000 lên 8.500 tới phễu Long An

```text
Biểu đồ Lầu Năm Góc tháng năm năm một nghìn chín trăm sáu mươi ba vẽ một đường cong rất đẹp. Báo cáo ghi gần sáu nghìn ấp xong và dự phóng tám nghìn rưỡi. Từ ngày mười bảy tháng mười một năm một nghìn chín trăm sáu mươi hai, Tướng Maxwell Taylor lo các tỉnh đua theo số lượng. Ba nghìn ba trăm năm mươi ba ấp báo xong, song đạt chuẩn không quá sáu trăm. Tướng Trần Văn Đôn nói nhiều ấp dựng lên để lấy ngân sách. Tại Long An, hai trăm mười chín ấp báo tháng chín năm một nghìn chín trăm sáu mươi ba còn chừng bốn mươi lăm ấp đạt chuẩn hai tháng sau.
```

### B17 · 9:40–10:28 · Khảo sát 1.250 hộ Long An: 75% và khoảng im lặng 25%

```text
Nhìn vào thái độ người dân, bức tranh phức tạp hơn nhiều. Ngày mười bốn tháng ba năm một nghìn chín trăm sáu mươi tư, quan chức Mỹ Roger Hilsman dẫn khảo sát một nghìn hai trăm năm mươi hộ tại Long An. Ở làng rất an toàn có trường học hay giếng nước, dân ủng hộ chính phủ. Ở làng mất an ninh, Hilsman tóm tắt bảy mươi lăm phần trăm coi là tai họa cho cả hai phía. Hai mươi lăm phần trăm còn lại im lặng. Con số không trả lời ấy không cho phép ta đoán là sợ hãi, đồng thuận hay chống đối.
```

### B18 · 10:28–11:16 · Ba lực đẩy thực địa và mốc 1963 sang 1964

```text
Chương trình ấy cũng không tự rã trong chân không. Trước đảo chính, nó va đập liên tục với chiến sự và ba mũi giáp công của Mặt trận Dân tộc Giải phóng. Cán bộ và du kích giữ phương châm bám đất, bám dân. Cùng lúc, cư dân Đồng bằng tự đốt hoặc tháo rào về ruộng. Sang năm một nghìn chín trăm sáu mươi tư, sau khi chính quyền Diệm sụp đổ, phong trào dâng tại Bến Tượng. Từ tháng năm đến tháng chín, dân đòi đi sớm về tối, rồi kéo xe bò chở tôn gỗ về xóm cũ.
```

### B19 · 11:16–11:54 · Hannah Arendt và sự nhầm lẫn giữa phục tùng với chính danh

```text
Đặt con số cạnh hành động ấy, ta thấy ranh giới giữa phục tùng và chính danh. Triết gia chính trị Hannah Arendt phân biệt sức mạnh cưỡng chế với quyền lực đích thực. Cưỡng chế buộc người ta làm theo trong im lặng. Nhưng quyền lực chính danh cần sự đồng thuận. Chính quyền đếm được hàng nghìn hàng rào, song không bảng thống kê nào đếm nổi niềm tin bên trong.
```

### B20 · 11:54–12:18 · Chặn kết luận vội vàng về người thiết kế
- `[Ghi chú dựng]: Giữ 2.0 s khoảng thở chuyển cảnh quanh Beat B20.`

```text
Tới đây, thật dễ kết luận những người làm chính sách không hiểu nông dân Việt Nam. Nhưng hồ sơ vào tháng sáu năm một nghìn chín trăm sáu mươi hai lại làm câu chuyện rắc rối hơn hẳn.
```

### B21 · 12:18–13:06 · Đối chiếu lời cảnh báo 22/6/1962 và biên bản 16/11/1963

```text
Chính ngày hai mươi hai tháng sáu năm một nghìn chín trăm sáu mươi hai ấy, ông Nhu nói không hài lòng với việc dời dân. Ông bảo Phillips cách đó quá rắc rối và tốn kém. Ông đòi bầu kín trưởng ấp. Vậy mà điều ông ngại vẫn xảy ra rộng khắp. Ngày mười sáu tháng mười một năm một nghìn chín trăm sáu mươi ba, hội đồng quân nhân mới ở Sài Gòn họp tự kiểm. Biên bản tại Sài Gòn ghi thất bại do làm vội, cưỡng bức dồn dân và bắt đóng góp quá sức.
```

### B22 · 13:06–13:50 · Giữ mở ba khả năng giải thích

```text
Cuối cùng, lỗi nằm ở đâu khi quốc sách tan vỡ nhanh thế. Sử liệu Việt Nam coi thất bại là tất yếu trước chiến tranh nhân dân và lòng dân. Phía Lầu Năm Góc nhận xét chương trình khiếm khuyết ngay từ thiết kế vì làm xa lánh dân. Tuy vậy, học thuyết giữ làng vẫn chưa ngã ngũ. Có thể bản vẽ năm một nghìn chín trăm sáu mươi hai đã không được bộ máy làm đúng. Hoặc chính trong bản vẽ ấy đã chứa mâu thuẫn khó giải nổi.
```

### B23 · 13:50–14:18 · Câu hỏi mở trước cánh cổng

```text
Đi qua những con số và lý thuyết, câu hỏi đọng lại đã vượt khỏi một mùa chiến tranh. Hãy nghĩ về lúc một quyền lực đứng trước bạn và nói họ đang dạy bạn cách tự do. Liệu bạn có được tự do từ chối bài học ấy hay không?
```

- `[Ghi chú dựng — Khoảng lặng 3]: Giữ 2.5 s Room Tone -36 dB sau câu hỏi kết Beat B23 (~14:15.5–14:18), không nói thêm gì.`

### B24 · 14:18–14:38 · Bảng Nguồn chọn lọc & Màn hình kết
- `[Ghi chú dựng]: Beat B24 không có lời đọc (VO=N/A). Giữ 10.0 s bảng Selected Sources + 10.0 s End Screen chuẩn Channel-vi/ (không đọc CTA).`

---

## 4. Thời lượng & Trạng thái Nghe

| Hạng mục | Kết quả / Trạng thái | Minh chứng |
| :--- | :--- | :--- |
| **Thời lượng tính (`05` / `05b` `AA-23`)** | **`~13:31` (`811.2 s`)** đọc tính trên khung **`14:38` (`878 s`)** | `1.752` tiếng đọc thực (`05b`) @ `135` tiếng/phút (`effective`) = `778.7 s` + `12.5 s` `non_vo` (`B01..B23`) + `20.0 s` `B24`; `23/23` beat lọt `capacity` [`04_STORY_ARCHITECTURE.md v1.1`](../04_STORY_ARCHITECTURE.md). |
| **Giọng thử** | `Chưa đo` | Chờ Owner chọn giọng tiếng Việt (`D-127`). |
| **Giọng đúng cấu hình** | `Chưa đo` | Chờ Owner thu/sinh tệp âm thanh hoàn chỉnh vào `produce/` (`D-127`). |
| **Nghe kiểm tra** | `Chưa nghe (Pending)` | Chờ bước nghe thử phát âm danh từ riêng §2 và nhịp thực tế trước `HG-2`/`HG-3`. |

**Bàn giao phụ thuộc được phép:** Chuyển giao sang Tầng 6 (`write-storyboard`) và Tầng 7 (`review-preproduction`) với trạng thái **chờ chọn & thu giọng của Owner** theo `D-127`; Tầng 8 (`validate-production`) sẽ đối chiếu lại thời lượng từng cảnh trên waveform audio thật trước `HG-3`.
