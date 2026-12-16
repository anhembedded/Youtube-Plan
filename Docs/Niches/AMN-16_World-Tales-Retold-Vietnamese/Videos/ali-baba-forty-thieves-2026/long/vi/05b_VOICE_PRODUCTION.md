# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Bản dài 16:9)

- **Video:** Ali Baba và bốn mươi tên cướp: truyện không có bản gốc (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 (`Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft (chuyển từ [Script-80-canh-doi-thoai.md](../../Script-80-canh-doi-thoai.md) `v9.1` sang chuẩn Tầng 5; chờ review script & dựng `v16`)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v1.0 Draft`, đồng bộ `1:1` với `108` dòng thoại `T001..T108`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [x] Giọng đọc AI nhiều vai (kiểu kể **K2** / `G3` đã duyệt ở [Pilot-Brief §1c](../../Pilot-Brief.md#1c-lựa-chọn-kiểu-video): `7` vai còn hiệu lực ở `v9.1` gồm `Narrator`, `Chief`, `Ali`, `Wife`, `Cassim`, `Morgiana`, `Son` — đã loại vai `Galland` và `Diyab`). Bản `v15` dùng giọng tổng hợp thư viện Muse (`PB-L9`: điều khoản thương mại của giọng thư viện Muse **chưa đọc**, cần kiểm tại `H-3` hoặc chuyển sang giọng đã duyệt trước khi đăng).
- [ ] Giọng đọc người thật / Owner tự thu hoặc giọng nhân bản cục bộ (`D-225`).

### Thông số Kỹ thuật (Theo `Production-Standard v1.1` & `Pilot-Brief`):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | Bản cũ `v15`: giọng tổng hợp thư viện Muse (`7` vai còn lại sau khi bỏ `Galland`, `Diyab`) · Hoặc đổi sang bộ giọng do owner chốt sau `H-3` | Phân tách rạch ròi người dẫn truyện với từng nhân vật trong truyện cổ; tránh giọng thiếu nhi (`PB-1`). |
| **Engine / Model & Ngôn ngữ** | Thư viện giọng Muse (`v15`–`v16`, chữ sạch `0` tag theo `D-212`) hoặc `Eleven v4` nếu chuyển công cụ | Mỗi dòng thoại là một tệp riêng (`T001..T108`) để khóa thời gian theo độ dài giọng thật (`Production-Standard §7.4`). |
| **Tốc độ đọc (Speed / WPM)** | Mốc tham khảo từ Ali Baba: `1,5×` so với bản chậm đầu (`2×` là quá nhanh, `Production-Standard §5.1`) | Đủ nhịp kể giải trí, vẫn nghe rõ tên riêng Pháp/Ả Rập ở khung đầu và kết. |
| **Stability / Similarity / Style** | Theo cấu hình từng vai trên công cụ được chọn (chưa khóa thông số cụ thể trong repo) | Giữ nhất quán màu giọng từng nhân vật xuyên suốt `80` cảnh. |
| **Sắc thái biểu cảm & Phụ đề màu** | Người dẫn: điềm tĩnh, duyên dáng (phụ đề màu **vàng kim**, `Production-Standard §7.2` / `H-1`); từng nhân vật thoại một dòng riêng, mỗi nhân vật một màu, karaoke tô từng từ, **không hộp nền đen mờ** (dùng viền dày + bóng đổ). | Người xem phân biệt ngay người dẫn với nhân vật; khắc phục lỗi sọc dọc khi render hộp nền. |
| **Âm nhạc & Xử lý âm thanh** | Nhạc nền tự chế thuật toán (`Ali-Baba-nhac-nen-goc.mp3`, `707 s`, SHA-256 `9450f4b1...`), âm lượng `~10–15%` cảm nhận thực tế dưới giọng đọc, nâng nhẹ ở cao trào (`Production-Standard §7.3`, `Production-Notes.md`); đo `volumedetect`/`loudnorm` | Không tự động hạ âm lượng làm chìm nhạc (`-15 dB` như bản lỗi cũ). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Kể chuyện cho khán giả người lớn Việt Nam như một người dẫn chuyện đêm khuya có duyên: rõ ràng, tiết chế, thỉnh thoảng pha nét hóm hỉnh nhẹ ở các tình huống đời thường, nhưng tuyệt đối nghiêm túc khi nhắc đến mất mát hoặc bạo lực. Phân biệt rõ chất giọng người dẫn (vững, trung tính, dẫn mạch lịch sử–văn học) với thoại ngắn của nhân vật trong truyện (`Ali`, `Cassim`, `Morgiana`, `Chief`, `Wife`, `Son`). Nhạc nền tự chế giữ ở mức nền rõ vừa phải (`10–15%` cảm nhận thực tế), nâng nhẹ ở cảnh hang đá, chum dầu và điệu múa dao găm.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

*(Văn bản TTS giữ tên riêng Latin gốc để đối chiếu với phụ đề karaoke; số liệu trong kịch bản đã viết thành chữ tiếng Việt. Cần nghe kiểm từng dòng chứa tên riêng khi tạo lại giọng bản `v16`.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` cho người | Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `Cảnh 3, 4, 8, 79`: tránh đọc lệch giữa các cảnh. |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `Cảnh 2, 3, 7, 8, 79`. |
| Maronite | `Maronite` | `ma-rô-nít` (`/ˈmærənaɪt/`) | `Cảnh 2` (`T002`): kiểm giọng AI không đọc nuốt âm. |
| Aleppo | `Aleppo` | `a-lép-pô` (`/əˈlɛpoʊ/`) | `Cảnh 2, 8`. |
| Paul Lucas | `Paul Lucas` | `pôn lu-ca` (`/pɔl ly.ka/`) | `Cảnh 2`. |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | Xuyên suốt: thống nhất ngữ điệu giữa các vai đọc. |
| Cassim | `Cassim` | `ca-xim` (`/ˈkæsɪm/`) | `Cảnh 10, 11, 28, 31, 33, 35, 36, 39, 43, 45`. |
| Morgiana | `Morgiana` | `mo-gi-a-na` (`/mɔːrˈdʒɑːnə/`) | `Cảnh 42, 44–58, 62–64, 69, 72, 74–75`: tên xuất hiện nhiều nhất nửa sau, phải đồng nhất cách đọc giữa `Narrator` và `Ali`. |
| Mustapha | `Mustapha` | `mút-ta-pha` (`/ˈmʊstəfə/`) | `Cảnh 43, 47`. |
| Duncan Macdonald | `Duncan Macdonald` | `đăn-cân mắc-đo-nần` | `Cảnh 78` (`T106`). |
| Oxford | `Oxford` | `óc-phớt` (`/ˈɒksfərd/`) | `Cảnh 78` (`T106`). |
| Muhsin Mahdi | `Muhsin Mahdi` | `mút-xin ma-đi` | `Cảnh 79` (`T107`). |
| Jean Varsy | `Jean Varsy` | `giăng vác-xi` (`/ʒɑ̃ vaʁ.si/`) | `Cảnh 79` (`T107`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`Production-Standard §7.4`)

- **Chuẩn gửi model & Tag Allowlist:** `100%` chữ sạch `0` thẻ `[...]` trong cả `§3b` và `§4` (`--allow=""`). Không nhúng `<break>` SSML hay thẻ tạm dừng vào văn bản TTS.
- **Khóa thời gian theo giọng thật (`Production-Standard §7.4`):**
  1. Tạo từng tệp âm thanh riêng cho từng dòng `T001..T108` (`D-212`).
  2. Đo chính xác độ dài thật (ms/s) của từng dòng sau khi sinh giọng; **tuyệt đối không chia thời gian theo số từ ước lượng**.
  3. Khớp mốc bắt đầu/kết thúc của khung hình (`picture`), phụ đề đổi màu theo vai, chữ chạy karaoke và chuyển cảnh theo thời lượng thật đó.
- **Nhạc nền & Điểm rơi cao trào:**
  - `Cảnh 1`: Không chừa `2–3 s` im lặng ở đầu; câu `T001` vào ngay giây đầu tiên.
  - `Cảnh 3, 7, 8`: Các dòng `T003–T005`, `T009–T012` là phần mới sửa ở `v9.1` (`H-1` tạo lại giọng cho riêng các dòng này nếu dựng nối tiếp `v15` → `v16`, xóa hoàn toàn giọng `Galland` và `Diyab`).
  - `Cảnh 80`: Sau `T108`, chừa cửa sổ kết để hiển thị màn cuối ghi công & nguồn theo `Production-Standard §8`.

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T001..T108`)

| Mã | Cảnh | Người nói | Lời | Tệp dự kiến | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |

| `T001` | `SC-01` | Narrator | Paris, đêm 27 tháng 5 năm 1709. Một học giả ngoài sáu mươi đang ghi nhật ký bên ánh nến. Ông chưa biết trang giấy này sắp gắn với một trong những truyện nổi tiếng nhất thế giới. | `voice/T001_narrator_sc01.wav` | Mở ngay giây đầu, trầm ổn, gợi tò mò |
| `T002` | `SC-02` | Narrator | Người kể hôm ấy là Hanna Diyab, thanh niên Maronite từ Aleppo theo chân Paul Lucas sang Pháp. Khi ấy anh chưa có tên tuổi, chỉ có tài kể chuyện rất có duyên. | `voice/T002_narrator_sc02.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T003` | `SC-03` | Narrator | Tám năm sau, câu chuyện được in trong tập mười một bộ Nghìn lẻ một đêm bản tiếng Pháp. | `voice/T003_narrator_sc03.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T004` | `SC-03` | Narrator | Câu chuyện đi vào sách, còn người kể chỉ còn được nhắc trong nhật ký của Galland. | `voice/T004_narrator_sc03.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T005` | `SC-03` | Narrator | Galland đã mất hai năm trước khi sách in. Khâu quảng bá, đành nhờ hậu thế. | `voice/T005_narrator_sc03.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T006` | `SC-04` | Narrator | Nhưng có một chi tiết rất lạ: không bản thảo Ả Rập nào của Nghìn lẻ một đêm có trước thế kỷ mười tám chứa Ali Baba. Bản in cổ nhất của nó lại bằng tiếng Pháp. | `voice/T006_narrator_sc04.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T007` | `SC-05` | Narrator | Những truyện như Aladdin và Ali Baba được gọi là truyện mồ côi: nổi tiếng khắp thế giới, mà không rõ cha mẹ là ai. Nghe hơi buồn, nhưng drama thì đầy đủ. | `voice/T007_narrator_sc05.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T008` | `SC-06` | Narrator | Hai cuốn sách cũ nằm cạnh nhau trong im lặng, không cuốn nào chịu nhận mình là bản gốc. Ai là tác giả, lát nữa ta quay lại xử vụ này. | `voice/T008_narrator_sc06.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T009` | `SC-07` | Narrator | Trước hết cứ nghe truyện đã. Diyab kể, Galland ghi. | `voice/T009_narrator_sc07.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T010` | `SC-07` | Narrator | Và truyện bắt đầu thế này: có một người đốn củi nghèo tên là Ali Baba. | `voice/T010_narrator_sc07.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T011` | `SC-07` | Narrator | Một người tung hứng, một người bắt bóng, khán giả ba trăm năm sau vẫn đang ngồi xem. | `voice/T011_narrator_sc07.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T012` | `SC-08` | Narrator | Chuyện này mang từ Aleppo sang, hay do chính Diyab dựng nên? Không ai còn hỏi được anh nữa. | `voice/T012_narrator_sc08.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T013` | `SC-08` | Narrator | Điều chắc chắn chỉ là: Galland đã ghi tên người kể vào nhật ký của mình. | `voice/T013_narrator_sc08.wav` | Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1) |
| `T014` | `SC-09` | Narrator | Chiếc bút lông nằm trên trang giấy trắng. Câu hỏi để cuối video: rốt cuộc ai mới là người kể đầu tiên? | `voice/T014_narrator_sc09.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T015` | `SC-10` | Narrator | Ở Ba Tư xưa, hai anh em hai số phận. Cassim nhà giàu cửa rộng, Ali Baba nhà nhỏ xíu. Cùng một gia đình, hai cuộc đời chẳng giống nhau chút nào. | `voice/T015_narrator_sc10.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T016` | `SC-11` | Narrator | Cassim cưới vợ giàu, giữ cửa hiệu, đếm tiền mỗi ngày. Cuộc sống của anh ta nhìn chung là ổn, chỉ có tính tham là chưa bao giờ được chữa. | `voice/T016_narrator_sc11.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T017` | `SC-12` | Narrator | Ali Baba thì nghèo, tài sản gồm ba con lừa và một tinh thần lao động rất bền. Mỗi sáng anh dắt lừa vào rừng đốn củi. | `voice/T017_narrator_sc12.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T018` | `SC-13` | Narrator | Trong rừng sâu, anh đốn củi như mọi ngày. Một ngày bình thường, cho đến khi nó không còn bình thường nữa. | `voice/T018_narrator_sc13.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T019` | `SC-14` | Narrator | Con đường rừng dẫn tới vách đá xa xa. Không khí bắt đầu có gì đó khác thường, như thể sắp có chuyện lớn xảy ra. | `voice/T019_narrator_sc14.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T020` | `SC-15` | Narrator | Nghe tiếng vó ngựa, Ali Baba leo tót lên cây nấp. Từ trên cao, anh sắp thấy điều không ai nên thấy. | `voice/T020_narrator_sc15.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T021` | `SC-16` | Narrator | Bốn mươi kỵ sĩ tràn vào khoảng trống. Bốn mươi người, không phải bốn, không phải mười bốn. Đếm kỹ nhé, lát nữa còn điểm danh. | `voice/T021_narrator_sc16.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T022` | `SC-17` | Narrator | Tên cầm đầu đứng trước vách đá, hô một câu: | `voice/T022_narrator_sc17.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T023` | `SC-17` | Chief | Vừng ơi, mở ra! | `voice/T023_chief_sc17.wav` | Dứt khoát, vang nhẹ (mật khẩu hang đá) |
| `T024` | `SC-17` | Narrator | Đá tách ra như một cánh cửa. Mật khẩu thời xưa đơn giản mà hiệu quả. | `voice/T024_narrator_sc17.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T025` | `SC-18` | Narrator | Cánh cửa đá mở, ánh vàng hắt ra từ trong hang. Đây không phải hang động bình thường, đây là két sắt của bốn mươi tên cướp. | `voice/T025_narrator_sc18.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T026` | `SC-19` | Narrator | Bên trong là vàng, bạc, lụa là chất cao như núi. Nhìn thôi đã thấy mùi tiền, và cả mùi nguy hiểm đi kèm. | `voice/T026_narrator_sc19.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T027` | `SC-20` | Narrator | Bọn cướp khuân bao tải vào hang, từng bao một. Làm ăn phi pháp nhưng quy trình thì rất bài bản. | `voice/T027_narrator_sc20.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T028` | `SC-21` | Narrator | Bọn cướp ra khỏi hang, thủ lĩnh đếm đủ bốn mươi người, hô: | `voice/T028_narrator_sc21.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T029` | `SC-21` | Chief | Vừng ơi, đóng lại! | `voice/T029_chief_sc21.wav` | Dứt khoát, vang nhẹ (mật khẩu hang đá) |
| `T030` | `SC-21` | Narrator | Cửa đá khép lại, rừng yên như chưa có gì xảy ra. | `voice/T030_narrator_sc21.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T031` | `SC-22` | Narrator | Ali Baba leo xuống, tiến lại gần vách đá. Tim đập thình thịch, nhưng cơ hội kiểu này không đến hai lần. | `voice/T031_narrator_sc22.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T032` | `SC-23` | Narrator | Anh nhắc lại mật khẩu, giọng run run: | `voice/T032_narrator_sc23.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T033` | `SC-23` | Ali | Vừng ơi, mở ra. | `voice/T033_ali_sc23.wav` | Hơi run nhưng rõ chữ (lần đầu thử mật khẩu) |
| `T034` | `SC-23` | Narrator | Cửa mở. Khoảnh khắc này mà có nhạc nền thì chắc chắn là nhạc căng thẳng. | `voice/T034_narrator_sc23.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T035` | `SC-24` | Narrator | Trong hang, Ali Baba chỉ lấy vài bao tiền vàng, vừa đủ cho ba con lừa. Biết đủ là một kỹ năng sinh tồn rất quan trọng. | `voice/T035_narrator_sc24.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T036` | `SC-25` | Narrator | Chiều xuống, ba con lừa chở vàng về nhà. Ali Baba đi bên cạnh, cố tỏ ra bình thường như người vừa trúng số độc đắc. | `voice/T036_narrator_sc25.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T037` | `SC-26` | Wife | Vàng này ở đâu ra vậy? Anh vừa làm chuyện gì nguy hiểm phải không? | `voice/T037_wife_sc26.wav` | Lo lắng rồi dứt khoát giữ bí mật |
| `T038` | `SC-26` | Ali | Anh chỉ lấy vài bao thôi. Hang của bốn mươi tên cướp, nhưng anh không tham. | `voice/T038_ali_sc26.wav` | Chân chất, điềm tĩnh |
| `T039` | `SC-26` | Wife | Không tham là tốt. Nhưng bí mật này, hai ta phải giữ cho thật kín. | `voice/T039_wife_sc26.wav` | Lo lắng rồi dứt khoát giữ bí mật |
| `T040` | `SC-27` | Narrator | Đêm đó, vợ chồng Ali Baba đổ vàng ra sàn đếm dưới đèn dầu. Nhà nghèo bỗng có một buổi tối rất khác mọi buổi tối. | `voice/T040_narrator_sc27.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T041` | `SC-28` | Narrator | Vợ Ali Baba sang nhà Cassim mượn cân. Vợ Cassim tò mò đến mức tự mình mở cuộc điều tra: nàng bôi mỡ dưới đĩa cân. | `voice/T041_narrator_sc28.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T042` | `SC-29` | Narrator | Chiếc cân trả về, một đồng tiền vàng dính lại dưới đĩa. Một đồng thôi, nhưng đủ làm lộ cả kho báu. Đúng là họa từ chi tiết nhỏ. | `voice/T042_narrator_sc29.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T043` | `SC-30` | Narrator | Vợ Cassim nhìn đồng tiền, sững sờ. Nhà nghèo kia cân cái gì mà ra vàng? Câu hỏi này sắp gây ra rất nhiều chuyện. | `voice/T043_narrator_sc30.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T044` | `SC-31` | Cassim | Nói thật đi. Số vàng ấy ở đâu ra? Không nói, ta báo quan. | `voice/T044_cassim_sc31.wav` | Tham lam, gắt gỏng, tự phụ |
| `T045` | `SC-31` | Narrator | Cassim đến nhà em trai, mặt lạnh như đá. Anh em ruột, mà mở miệng ra là mùi tống tiền. | `voice/T045_narrator_sc31.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T046` | `SC-32` | Narrator | Ali Baba kể hết và đề nghị chia nửa kho báu. Anh hào phóng thật, hoặc chỉ muốn chuyện này kết thúc trong yên ổn. | `voice/T046_narrator_sc32.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T047` | `SC-33` | Narrator | Cassim lắc đầu, chỉ tay về phía rừng. Một nửa không đủ. Tham thì thâm, câu này ông bà nói cấm có sai. | `voice/T047_narrator_sc33.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T048` | `SC-34` | Cassim | Chia nửa? Em đùa à? Kho báu ấy phải là của anh. | `voice/T048_cassim_sc34.wav` | Tham lam, gắt gỏng, tự phụ |
| `T049` | `SC-34` | Ali | Anh trai, vàng nhiều đến đâu cũng không bằng mạng sống. Nghe em, lấy một nửa thôi. | `voice/T049_ali_sc34.wav` | Chân chất, điềm tĩnh |
| `T050` | `SC-34` | Cassim | Không. Sáng mai anh tự đi. Mật khẩu là gì, nói lại xem. | `voice/T050_cassim_sc34.wav` | Tham lam, gắt gỏng, tự phụ |
| `T051` | `SC-35` | Narrator | Hôm sau Cassim dắt mười con la vào rừng. Mười con la, một tham vọng rất lớn, và một trí nhớ sắp phản chủ. | `voice/T051_narrator_sc35.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T052` | `SC-36` | Narrator | Cassim đứng trước vách đá, hô mật khẩu, cửa mở. Mọi thứ suôn sẻ đến mức anh ta quên mất mình đang bước vào hang của bốn mươi tên cướp. | `voice/T052_narrator_sc36.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T053` | `SC-37` | Narrator | Trong hang, anh ta chất vàng đầy bao, bao này nối bao khác. Nhìn vàng nhiều quá, não bắt đầu quên những thứ quan trọng. | `voice/T053_narrator_sc37.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T054` | `SC-38` | Cassim | Lúa mì ơi, mở ra! Lúa mạch ơi, mở ra! | `voice/T054_cassim_sc38.wav` | Hoảng loạn tăng dần khi quên mật khẩu |
| `T055` | `SC-38` | Narrator | Gọi đủ thứ ngũ cốc, trừ đúng câu Vừng ơi. Quên mật khẩu ngay trong két sắt. | `voice/T055_narrator_sc38.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T056` | `SC-39` | Narrator | Anh ta hét vào vách đá đóng kín. Ngoài kia tiếng vó ngựa đến gần. Khán giả biết điều Cassim chưa biết: thời gian của anh ta đã hết. | `voice/T056_narrator_sc39.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T057` | `SC-40` | Narrator | Bốn mươi tên cướp trở về hang, thủ lĩnh đứng trước cửa đá. Đêm nay, trong hang có một vị khách không được mời. | `voice/T057_narrator_sc40.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T058` | `SC-41` | Narrator | Hôm sau Ali Baba đến hang và thấy điều mình sợ nhất. Anh mang anh trai về nhà trong im lặng, phủ củi che kín trên lưng lừa. | `voice/T058_narrator_sc41.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T059` | `SC-42` | Narrator | Morgiana, người hầu gái nhà Cassim, phao tin chủ nhà ốm nặng rồi qua đời. Nàng xử lý khủng hoảng nhanh hơn cả người trong nhà. | `voice/T059_narrator_sc42.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T060` | `SC-43` | Narrator | Ali Baba bịt mắt ông thợ giày già Mustapha, dẫn đi trong đêm để khâu lại thi thể Cassim cho nguyên vẹn. Bí mật được giữ, không ai trong phố biết. | `voice/T060_narrator_sc43.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T061` | `SC-44` | Morgiana | Ông thợ giày, ông chỉ cần khâu lại cho nguyên vẹn. Việc còn lại, đừng hỏi. | `voice/T061_morgiana_sc44.wav` | Bình tĩnh, thông minh, sắc sảo |
| `T062` | `SC-44` | Ali | Morgiana nói đúng. Xong việc, tôi đưa ông về tận nhà, mắt vẫn bịt như lúc đến. | `voice/T062_ali_sc44.wav` | Chân chất, điềm tĩnh |
| `T063` | `SC-45` | Narrator | Bọn cướp vào hang và sững lại: thi thể Cassim đã biến mất. Có kẻ thứ hai biết mật khẩu, và kẻ đó rất cẩn thận. | `voice/T063_narrator_sc45.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T064` | `SC-46` | Narrator | Một tên cướp xuống phố hỏi thăm ông thợ giày. Hắn điều tra khá bài bản. Chỉ tiếc đối thủ phía bên kia là Morgiana. | `voice/T064_narrator_sc46.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T065` | `SC-47` | Narrator | Mustapha bị bịt mắt, lần lại con đường trong đêm ấy và dừng đúng trước một cánh cửa. Tên cướp nấp trong bóng tối, ghi nhớ ngôi nhà. | `voice/T065_narrator_sc47.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T066` | `SC-48` | Chief | Đánh dấu cửa nhà nó. Đêm mai, cả bọn sẽ đến. | `voice/T066_chief_sc48.wav` | Lạnh, uy quyền, trầm gọn |
| `T067` | `SC-48` | Narrator | Một dấu phấn nhỏ lên cánh cửa, một kế hoạch lớn. Tên cướp quay về báo tin. | `voice/T067_narrator_sc48.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T068` | `SC-49` | Narrator | Đêm đó Morgiana cúi xuống nhìn dấu phấn trên cửa, rồi ngẩng lên. Nàng hiểu ngay. Người tính không bằng Morgiana tính. | `voice/T068_narrator_sc49.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T069` | `SC-50` | Narrator | Nàng không xóa dấu. Nàng đánh dấu giống hệt lên mọi cánh cửa trong phố. Chơi vậy ai chơi lại, cả phố bỗng thành một bài toán đố. | `voice/T069_narrator_sc50.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T070` | `SC-51` | Narrator | Bọn cướp trở lại, đứng giữa phố đầy cửa giống nhau, ngơ ngác. Lần thứ hai chúng đánh dấu kín hơn, Morgiana vẫn nhân bản khắp phố. | `voice/T070_narrator_sc51.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T071` | `SC-52` | Narrator | Hai tên trinh sát lần lượt mất mạng vì thất bại. Cuối cùng tên cầm đầu tự đến, đứng trong bóng tối ghi nhớ từng chi tiết của ngôi nhà. | `voice/T071_narrator_sc52.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T072` | `SC-53` | Chief | Hai lần đánh dấu, hai lần thất bại. Trong nhà đó có một cái đầu rất thông minh. | `voice/T072_chief_sc53.wav` | Lạnh, uy quyền, trầm gọn |
| `T073` | `SC-53` | Chief | Lần này ta tự đi. Không dấu phấn nữa, ta ghi nhớ bằng chính mắt mình. | `voice/T073_chief_sc53.wav` | Lạnh, uy quyền, trầm gọn |
| `T074` | `SC-54` | Narrator | Vài ngày sau, một thương nhân dầu gõ cửa xin ngủ nhờ, theo sau là đoàn lừa chở ba mươi tám chum dầu. Khách này nhìn đâu cũng thấy dấu hiệu đáng ngờ. | `voice/T074_narrator_sc54.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T075` | `SC-55` | Narrator | Ali Baba hiếu khách, mở cổng đón vào, xếp chum dầu ngay ngắn trong sân. Anh không biết mình vừa mời cả một đội quân vào nhà. | `voice/T075_narrator_sc55.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T076` | `SC-56` | Narrator | Đêm xuống, ba mươi tám chum dầu xếp hàng trong sân dưới trăng. Nhìn thì yên bình, nhưng bên trong ba mươi bảy chum có người đang nín thở. | `voice/T076_narrator_sc56.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T077` | `SC-57` | Narrator | Đêm khuya, đèn của Morgiana cạn dầu. Nàng ra sân lấy dầu, và nghe tiếng thì thầm từ một chum: | `voice/T077_narrator_sc57.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T078` | `SC-57` | Chief | Đã đến lúc chưa? | `voice/T078_chief_sc57.wav` | Lạnh, uy quyền, trầm gọn |
| `T079` | `SC-58` | Morgiana | Chưa. Chờ thêm chút nữa. | `voice/T079_morgiana_sc58.wav` | Hạ giọng trầm giả giọng thủ lĩnh |
| `T080` | `SC-58` | Narrator | Nàng giả giọng tên cầm đầu, trả lời từng chum một. Ba mươi bảy chum, ba mươi bảy tiếng đáp. | `voice/T080_narrator_sc58.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T081` | `SC-59` | Narrator | Nàng vào bếp, đun sôi dầu lấy từ chum dầu thật duy nhất. Không hoảng, không gọi ai. Morgiana xử lý việc nhà theo cách rất riêng. | `voice/T081_narrator_sc59.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T082` | `SC-60` | Narrator | Trong bóng tối, nàng rót dầu sôi vào từng chum một. Sân nhà yên tĩnh trở lại, như chưa từng có đội quân nào ẩn nấp ở đây. | `voice/T082_narrator_sc60.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T083` | `SC-61` | Narrator | Nửa đêm, tên cầm đầu ra sân làm hiệu, không một tiếng đáp. Hắn hiểu ra, và trèo tường trốn mất trong đêm. | `voice/T083_narrator_sc61.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T084` | `SC-62` | Narrator | Sáng hôm sau, Ali Baba ra sân, Morgiana kể lại mọi chuyện. Ba mươi bảy tên cướp đã chết ngay trong những chiếc chum chúng dùng để ẩn nấp. | `voice/T084_narrator_sc62.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T085` | `SC-63` | Ali | Morgiana, nàng cứu cả nhà này. Từ hôm nay nàng là người tự do. | `voice/T085_ali_sc63.wav` | Chân chất, điềm tĩnh |
| `T086` | `SC-63` | Morgiana | Chủ nhà đừng cảm ơn tôi. Chỉ cần nhớ: tên cầm đầu vẫn còn sống ngoài kia. | `voice/T086_morgiana_sc63.wav` | Bình tĩnh, thông minh, sắc sảo |
| `T087` | `SC-64` | Narrator | Ali Baba trả tự do cho Morgiana ngay hôm ấy. Nhưng tên cầm đầu còn sống, và hắn cải trang thành thương nhân vải, mở cửa hiệu trong chợ. | `voice/T087_narrator_sc64.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T088` | `SC-65` | Narrator | Hắn kết bạn với con trai Ali Baba, tặng quà, mời ăn. Từ kẻ thù thành bạn thân, hắn diễn còn thật hơn cả người thật. | `voice/T088_narrator_sc65.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T089` | `SC-66` | Narrator | Cuối cùng hắn được mời về nhà Ali Baba ăn tối. Hắn bước qua cổng, mỉm cười. Hắn đã chờ ngày này rất lâu rồi. | `voice/T089_narrator_sc66.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T090` | `SC-67` | Son | Thương nhân, vải của ông đẹp thật. Cha tôi mà thấy chắc sẽ thích. | `voice/T090_son_sc67.wav` | Thân thiện, tự nhiên, tin người |
| `T091` | `SC-67` | Chief | Vậy mời ta về nhà cậu ăn tối đi. Ta cũng muốn gặp người cha hào phóng ấy. | `voice/T091_chief_sc67.wav` | Lạnh, uy quyền, trầm gọn |
| `T092` | `SC-68` | Narrator | Bữa tối diễn ra dưới ánh nến, khách quý ngồi giữa nhà. Không khí ấm cúng, trừ một người đang tính chuyện trả thù. | `voice/T092_narrator_sc68.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T093` | `SC-69` | Narrator | Morgiana nhìn vị khách từ cửa, nhận ra ngay, và thấy con dao găm giấu trong áo hắn. | `voice/T093_narrator_sc69.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T094` | `SC-69` | Morgiana | Thưa chủ nhà, cho tôi múa một điệu mua vui cho khách. | `voice/T094_morgiana_sc69.wav` | Bình tĩnh, thông minh, sắc sảo |
| `T095` | `SC-69` | Narrator | Im lặng của Morgiana thường báo hiệu sắp có biến lớn. | `voice/T095_narrator_sc69.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T096` | `SC-70` | Narrator | Nàng xin múa một điệu múa dao găm mua vui cho khách. Điệu múa đẹp, dao sáng loáng, và càng lúc càng gần vị khách. | `voice/T096_narrator_sc70.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T097` | `SC-71` | Narrator | Điệu múa lên đến cao trào, vị khách giật mình lùi lại. Tiếng vỗ tay chưa dứt thì câu chuyện bốn mươi tên cướp đã kết thúc tại bàn ăn. | `voice/T097_narrator_sc71.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T098` | `SC-72` | Narrator | Cả nhà sững sờ, Ali Baba giận dữ vì tưởng nàng giết khách vô tội. Morgiana mở áo kẻ chết, chỉ con dao giấu trong đó. Mọi chuyện sáng tỏ. | `voice/T098_narrator_sc72.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T099` | `SC-73` | Narrator | Từ đó gia đình sống yên ổn. Người cứu cả nhà hết lần này đến lần khác cuối cùng cũng được sống cuộc đời của chính mình. | `voice/T099_narrator_sc73.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T100` | `SC-74` | Ali | Morgiana, sao nàng ra tay với khách của ta? | `voice/T100_ali_sc74.wav` | Sửng sốt rồi nhận ra chân tướng |
| `T101` | `SC-74` | Morgiana | Nhìn con dao giấu trong áo hắn đi, rồi hãy trách tôi. | `voice/T101_morgiana_sc74.wav` | Bình tĩnh, thông minh, sắc sảo |
| `T102` | `SC-74` | Ali | Trời ơi. Nàng lại cứu cả nhà này một lần nữa. | `voice/T102_ali_sc74.wav` | Sửng sốt rồi nhận ra chân tướng |
| `T103` | `SC-75` | Narrator | Morgiana được gả cho con trai Ali Baba, tiệc cưới ấm cúng trong sân nhà. Từ người hầu thành người nhà, cái kết rất có hậu. | `voice/T103_narrator_sc75.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T104` | `SC-76` | Narrator | Bí mật hang đá được giữ kín trong gia đình. Cánh cửa đá vẫn nằm im trong rừng, chờ một mật khẩu không ai còn dùng nữa. | `voice/T104_narrator_sc76.wav` | Kể chuyện người lớn tự nhiên, rõ nhịp câu |
| `T105` | `SC-77` | Narrator | Quay lại Paris và câu hỏi tác giả. Trong thư viện cổ, bản thảo Pháp và Ả Rập nằm cạnh nhau, vẫn chưa ai chịu nhường ai. | `voice/T105_narrator_sc77.wav` | Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc |
| `T106` | `SC-78` | Narrator | Năm 1910, Duncan Macdonald công bố một bản thảo tiếng Ả Rập ở Oxford. Tưởng như bản gốc cuối cùng đã xuất hiện sau hai trăm năm chờ đợi. | `voice/T106_narrator_sc78.wav` | Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc |
| `T107` | `SC-79` | Narrator | Nhưng Muhsin Mahdi chứng minh đó là bản Jean Varsy dịch ngược từ tiếng Pháp của Galland ở thế kỷ mười chín. Vậy ai là tác giả: Galland, Diyab, hay những người kể vô danh trước đó? | `voice/T107_narrator_sc79.wav` | Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc |
| `T108` | `SC-80` | Narrator | Chiếc ghế người kể chuyện trống không bên ngọn đèn, trời vừa sáng. Có bao nhiêu truyện nổi tiếng đang mang tên người ghi chép, thay vì người kể đầu tiên? | `voice/T108_narrator_sc80.wav` | Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc |

---

## 4. Khối TTS Từng Câu theo Cảnh (`D-212` · `T001..T108` · `0` tag)

### Cảnh `01` (`38` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Vào lời ngay giây đầu (Production-Standard §4.1: không để 2–3 s đầu im lặng) trên nền nhạc tự chế (`Ali-Baba-nhac-nen-goc.mp3`, ~10–15% cảm nhận thực tế).

**`T001`** (Narrator) -> `voice/T001_narrator_sc01.wav` *(`Mở ngay giây đầu, trầm ổn, gợi tò mò`)*
```text
Paris, đêm 27 tháng 5 năm 1709. Một học giả ngoài sáu mươi đang ghi nhật ký bên ánh nến. Ông chưa biết trang giấy này sắp gắn với một trong những truyện nổi tiếng nhất thế giới.
```

### Cảnh `02` (`33` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T002`** (Narrator) -> `voice/T002_narrator_sc02.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Người kể hôm ấy là Hanna Diyab, thanh niên Maronite từ Aleppo theo chân Paul Lucas sang Pháp. Khi ấy anh chưa có tên tuổi, chỉ có tài kể chuyện rất có duyên.
```

### Cảnh `03` (`52` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đổi sang lời dẫn trọn (v9.1 K2 — cần tạo lại giọng mới cho v16).
- **Âm thanh nền đi kèm:** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).

**`T003`** (Narrator) -> `voice/T003_narrator_sc03.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Tám năm sau, câu chuyện được in trong tập mười một bộ Nghìn lẻ một đêm bản tiếng Pháp.
```

**`T004`** (Narrator) -> `voice/T004_narrator_sc03.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Câu chuyện đi vào sách, còn người kể chỉ còn được nhắc trong nhật ký của Galland.
```

**`T005`** (Narrator) -> `voice/T005_narrator_sc03.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Galland đã mất hai năm trước khi sách in. Khâu quảng bá, đành nhờ hậu thế.
```

### Cảnh `04` (`37` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T006`** (Narrator) -> `voice/T006_narrator_sc04.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nhưng có một chi tiết rất lạ: không bản thảo Ả Rập nào của Nghìn lẻ một đêm có trước thế kỷ mười tám chứa Ali Baba. Bản in cổ nhất của nó lại bằng tiếng Pháp.
```

### Cảnh `05` (`33` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T007`** (Narrator) -> `voice/T007_narrator_sc05.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Những truyện như Aladdin và Ali Baba được gọi là truyện mồ côi: nổi tiếng khắp thế giới, mà không rõ cha mẹ là ai. Nghe hơi buồn, nhưng drama thì đầy đủ.
```

### Cảnh `06` (`31` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T008`** (Narrator) -> `voice/T008_narrator_sc06.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Hai cuốn sách cũ nằm cạnh nhau trong im lặng, không cuốn nào chịu nhận mình là bản gốc. Ai là tác giả, lát nữa ta quay lại xử vụ này.
```

### Cảnh `07` (`44` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đổi sang lời dẫn trọn (v9.1 K2 — cần tạo lại giọng mới cho v16).
- **Âm thanh nền đi kèm:** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).

**`T009`** (Narrator) -> `voice/T009_narrator_sc07.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Trước hết cứ nghe truyện đã. Diyab kể, Galland ghi.
```

**`T010`** (Narrator) -> `voice/T010_narrator_sc07.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Và truyện bắt đầu thế này: có một người đốn củi nghèo tên là Ali Baba.
```

**`T011`** (Narrator) -> `voice/T011_narrator_sc07.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Một người tung hứng, một người bắt bóng, khán giả ba trăm năm sau vẫn đang ngồi xem.
```

### Cảnh `08` (`35` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đổi sang lời dẫn trọn (v9.1 K2 — cần tạo lại giọng mới cho v16).
- **Âm thanh nền đi kèm:** Nhạc nền giữ đều dưới giọng người dẫn (`K2` v9.1 đã bỏ thoại Galland/Diyab; tạo lại giọng mới thay cho bản `v15`).

**`T012`** (Narrator) -> `voice/T012_narrator_sc08.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Chuyện này mang từ Aleppo sang, hay do chính Diyab dựng nên? Không ai còn hỏi được anh nữa.
```

**`T013`** (Narrator) -> `voice/T013_narrator_sc08.wav` *(`Dẫn mạch bình tĩnh (đổi từ thoại cũ sang lời dẫn ở v9.1)`)*
```text
Điều chắc chắn chỉ là: Galland đã ghi tên người kể vào nhật ký của mình.
```

### Cảnh `09` (`22` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T014`** (Narrator) -> `voice/T014_narrator_sc09.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Chiếc bút lông nằm trên trang giấy trắng. Câu hỏi để cuối video: rốt cuộc ai mới là người kể đầu tiên?
```

### Cảnh `10` (`32` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T015`** (Narrator) -> `voice/T015_narrator_sc10.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ở Ba Tư xưa, hai anh em hai số phận. Cassim nhà giàu cửa rộng, Ali Baba nhà nhỏ xíu. Cùng một gia đình, hai cuộc đời chẳng giống nhau chút nào.
```

### Cảnh `11` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T016`** (Narrator) -> `voice/T016_narrator_sc11.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cassim cưới vợ giàu, giữ cửa hiệu, đếm tiền mỗi ngày. Cuộc sống của anh ta nhìn chung là ổn, chỉ có tính tham là chưa bao giờ được chữa.
```

### Cảnh `12` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T017`** (Narrator) -> `voice/T017_narrator_sc12.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba thì nghèo, tài sản gồm ba con lừa và một tinh thần lao động rất bền. Mỗi sáng anh dắt lừa vào rừng đốn củi.
```

### Cảnh `13` (`22` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T018`** (Narrator) -> `voice/T018_narrator_sc13.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Trong rừng sâu, anh đốn củi như mọi ngày. Một ngày bình thường, cho đến khi nó không còn bình thường nữa.
```

### Cảnh `14` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T019`** (Narrator) -> `voice/T019_narrator_sc14.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Con đường rừng dẫn tới vách đá xa xa. Không khí bắt đầu có gì đó khác thường, như thể sắp có chuyện lớn xảy ra.
```

### Cảnh `15` (`22` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T020`** (Narrator) -> `voice/T020_narrator_sc15.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nghe tiếng vó ngựa, Ali Baba leo tót lên cây nấp. Từ trên cao, anh sắp thấy điều không ai nên thấy.
```

### Cảnh `16` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T021`** (Narrator) -> `voice/T021_narrator_sc16.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bốn mươi kỵ sĩ tràn vào khoảng trống. Bốn mươi người, không phải bốn, không phải mười bốn. Đếm kỹ nhé, lát nữa còn điểm danh.
```

### Cảnh `17` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T022`** (Narrator) -> `voice/T022_narrator_sc17.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Tên cầm đầu đứng trước vách đá, hô một câu:
```

**`T023`** (Chief) -> `voice/T023_chief_sc17.wav` *(`Dứt khoát, vang nhẹ (mật khẩu hang đá)`)*
```text
Vừng ơi, mở ra!
```

**`T024`** (Narrator) -> `voice/T024_narrator_sc17.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Đá tách ra như một cánh cửa. Mật khẩu thời xưa đơn giản mà hiệu quả.
```

### Cảnh `18` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T025`** (Narrator) -> `voice/T025_narrator_sc18.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cánh cửa đá mở, ánh vàng hắt ra từ trong hang. Đây không phải hang động bình thường, đây là két sắt của bốn mươi tên cướp.
```

### Cảnh `19` (`24` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T026`** (Narrator) -> `voice/T026_narrator_sc19.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bên trong là vàng, bạc, lụa là chất cao như núi. Nhìn thôi đã thấy mùi tiền, và cả mùi nguy hiểm đi kèm.
```

### Cảnh `20` (`21` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T027`** (Narrator) -> `voice/T027_narrator_sc20.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bọn cướp khuân bao tải vào hang, từng bao một. Làm ăn phi pháp nhưng quy trình thì rất bài bản.
```

### Cảnh `21` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T028`** (Narrator) -> `voice/T028_narrator_sc21.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bọn cướp ra khỏi hang, thủ lĩnh đếm đủ bốn mươi người, hô:
```

**`T029`** (Chief) -> `voice/T029_chief_sc21.wav` *(`Dứt khoát, vang nhẹ (mật khẩu hang đá)`)*
```text
Vừng ơi, đóng lại!
```

**`T030`** (Narrator) -> `voice/T030_narrator_sc21.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cửa đá khép lại, rừng yên như chưa có gì xảy ra.
```

### Cảnh `22` (`22` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T031`** (Narrator) -> `voice/T031_narrator_sc22.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba leo xuống, tiến lại gần vách đá. Tim đập thình thịch, nhưng cơ hội kiểu này không đến hai lần.
```

### Cảnh `23` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T032`** (Narrator) -> `voice/T032_narrator_sc23.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Anh nhắc lại mật khẩu, giọng run run:
```

**`T033`** (Ali) -> `voice/T033_ali_sc23.wav` *(`Hơi run nhưng rõ chữ (lần đầu thử mật khẩu)`)*
```text
Vừng ơi, mở ra.
```

**`T034`** (Narrator) -> `voice/T034_narrator_sc23.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cửa mở. Khoảnh khắc này mà có nhạc nền thì chắc chắn là nhạc căng thẳng.
```

### Cảnh `24` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T035`** (Narrator) -> `voice/T035_narrator_sc24.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Trong hang, Ali Baba chỉ lấy vài bao tiền vàng, vừa đủ cho ba con lừa. Biết đủ là một kỹ năng sinh tồn rất quan trọng.
```

### Cảnh `25` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T036`** (Narrator) -> `voice/T036_narrator_sc25.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Chiều xuống, ba con lừa chở vàng về nhà. Ali Baba đi bên cạnh, cố tỏ ra bình thường như người vừa trúng số độc đắc.
```

### Cảnh `26` (`46` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T037`** (Wife) -> `voice/T037_wife_sc26.wav` *(`Lo lắng rồi dứt khoát giữ bí mật`)*
```text
Vàng này ở đâu ra vậy? Anh vừa làm chuyện gì nguy hiểm phải không?
```

**`T038`** (Ali) -> `voice/T038_ali_sc26.wav` *(`Chân chất, điềm tĩnh`)*
```text
Anh chỉ lấy vài bao thôi. Hang của bốn mươi tên cướp, nhưng anh không tham.
```

**`T039`** (Wife) -> `voice/T039_wife_sc26.wav` *(`Lo lắng rồi dứt khoát giữ bí mật`)*
```text
Không tham là tốt. Nhưng bí mật này, hai ta phải giữ cho thật kín.
```

### Cảnh `27` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T040`** (Narrator) -> `voice/T040_narrator_sc27.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Đêm đó, vợ chồng Ali Baba đổ vàng ra sàn đếm dưới đèn dầu. Nhà nghèo bỗng có một buổi tối rất khác mọi buổi tối.
```

### Cảnh `28` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T041`** (Narrator) -> `voice/T041_narrator_sc28.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Vợ Ali Baba sang nhà Cassim mượn cân. Vợ Cassim tò mò đến mức tự mình mở cuộc điều tra: nàng bôi mỡ dưới đĩa cân.
```

### Cảnh `29` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T042`** (Narrator) -> `voice/T042_narrator_sc29.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Chiếc cân trả về, một đồng tiền vàng dính lại dưới đĩa. Một đồng thôi, nhưng đủ làm lộ cả kho báu. Đúng là họa từ chi tiết nhỏ.
```

### Cảnh `30` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T043`** (Narrator) -> `voice/T043_narrator_sc30.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Vợ Cassim nhìn đồng tiền, sững sờ. Nhà nghèo kia cân cái gì mà ra vàng? Câu hỏi này sắp gây ra rất nhiều chuyện.
```

### Cảnh `31` (`34` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T044`** (Cassim) -> `voice/T044_cassim_sc31.wav` *(`Tham lam, gắt gỏng, tự phụ`)*
```text
Nói thật đi. Số vàng ấy ở đâu ra? Không nói, ta báo quan.
```

**`T045`** (Narrator) -> `voice/T045_narrator_sc31.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cassim đến nhà em trai, mặt lạnh như đá. Anh em ruột, mà mở miệng ra là mùi tống tiền.
```

### Cảnh `32` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T046`** (Narrator) -> `voice/T046_narrator_sc32.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba kể hết và đề nghị chia nửa kho báu. Anh hào phóng thật, hoặc chỉ muốn chuyện này kết thúc trong yên ổn.
```

### Cảnh `33` (`23` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T047`** (Narrator) -> `voice/T047_narrator_sc33.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cassim lắc đầu, chỉ tay về phía rừng. Một nửa không đủ. Tham thì thâm, câu này ông bà nói cấm có sai.
```

### Cảnh `34` (`42` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T048`** (Cassim) -> `voice/T048_cassim_sc34.wav` *(`Tham lam, gắt gỏng, tự phụ`)*
```text
Chia nửa? Em đùa à? Kho báu ấy phải là của anh.
```

**`T049`** (Ali) -> `voice/T049_ali_sc34.wav` *(`Chân chất, điềm tĩnh`)*
```text
Anh trai, vàng nhiều đến đâu cũng không bằng mạng sống. Nghe em, lấy một nửa thôi.
```

**`T050`** (Cassim) -> `voice/T050_cassim_sc34.wav` *(`Tham lam, gắt gỏng, tự phụ`)*
```text
Không. Sáng mai anh tự đi. Mật khẩu là gì, nói lại xem.
```

### Cảnh `35` (`24` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T051`** (Narrator) -> `voice/T051_narrator_sc35.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Hôm sau Cassim dắt mười con la vào rừng. Mười con la, một tham vọng rất lớn, và một trí nhớ sắp phản chủ.
```

### Cảnh `36` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T052`** (Narrator) -> `voice/T052_narrator_sc36.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cassim đứng trước vách đá, hô mật khẩu, cửa mở. Mọi thứ suôn sẻ đến mức anh ta quên mất mình đang bước vào hang của bốn mươi tên cướp.
```

### Cảnh `37` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T053`** (Narrator) -> `voice/T053_narrator_sc37.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Trong hang, anh ta chất vàng đầy bao, bao này nối bao khác. Nhìn vàng nhiều quá, não bắt đầu quên những thứ quan trọng.
```

### Cảnh `38` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T054`** (Cassim) -> `voice/T054_cassim_sc38.wav` *(`Hoảng loạn tăng dần khi quên mật khẩu`)*
```text
Lúa mì ơi, mở ra! Lúa mạch ơi, mở ra!
```

**`T055`** (Narrator) -> `voice/T055_narrator_sc38.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Gọi đủ thứ ngũ cốc, trừ đúng câu Vừng ơi. Quên mật khẩu ngay trong két sắt.
```

### Cảnh `39` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.

**`T056`** (Narrator) -> `voice/T056_narrator_sc39.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Anh ta hét vào vách đá đóng kín. Ngoài kia tiếng vó ngựa đến gần. Khán giả biết điều Cassim chưa biết: thời gian của anh ta đã hết.
```

### Cảnh `40` (`24` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.

**`T057`** (Narrator) -> `voice/T057_narrator_sc40.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bốn mươi tên cướp trở về hang, thủ lĩnh đứng trước cửa đá. Đêm nay, trong hang có một vị khách không được mời.
```

### Cảnh `41` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T058`** (Narrator) -> `voice/T058_narrator_sc41.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Hôm sau Ali Baba đến hang và thấy điều mình sợ nhất. Anh mang anh trai về nhà trong im lặng, phủ củi che kín trên lưng lừa.
```

### Cảnh `42` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T059`** (Narrator) -> `voice/T059_narrator_sc42.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Morgiana, người hầu gái nhà Cassim, phao tin chủ nhà ốm nặng rồi qua đời. Nàng xử lý khủng hoảng nhanh hơn cả người trong nhà.
```

### Cảnh `43` (`31` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T060`** (Narrator) -> `voice/T060_narrator_sc43.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba bịt mắt ông thợ giày già Mustapha, dẫn đi trong đêm để khâu lại thi thể Cassim cho nguyên vẹn. Bí mật được giữ, không ai trong phố biết.
```

### Cảnh `44` (`33` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T061`** (Morgiana) -> `voice/T061_morgiana_sc44.wav` *(`Bình tĩnh, thông minh, sắc sảo`)*
```text
Ông thợ giày, ông chỉ cần khâu lại cho nguyên vẹn. Việc còn lại, đừng hỏi.
```

**`T062`** (Ali) -> `voice/T062_ali_sc44.wav` *(`Chân chất, điềm tĩnh`)*
```text
Morgiana nói đúng. Xong việc, tôi đưa ông về tận nhà, mắt vẫn bịt như lúc đến.
```

### Cảnh `45` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T063`** (Narrator) -> `voice/T063_narrator_sc45.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bọn cướp vào hang và sững lại: thi thể Cassim đã biến mất. Có kẻ thứ hai biết mật khẩu, và kẻ đó rất cẩn thận.
```

### Cảnh `46` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T064`** (Narrator) -> `voice/T064_narrator_sc46.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Một tên cướp xuống phố hỏi thăm ông thợ giày. Hắn điều tra khá bài bản. Chỉ tiếc đối thủ phía bên kia là Morgiana.
```

### Cảnh `47` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T065`** (Narrator) -> `voice/T065_narrator_sc47.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Mustapha bị bịt mắt, lần lại con đường trong đêm ấy và dừng đúng trước một cánh cửa. Tên cướp nấp trong bóng tối, ghi nhớ ngôi nhà.
```

### Cảnh `48` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T066`** (Chief) -> `voice/T066_chief_sc48.wav` *(`Lạnh, uy quyền, trầm gọn`)*
```text
Đánh dấu cửa nhà nó. Đêm mai, cả bọn sẽ đến.
```

**`T067`** (Narrator) -> `voice/T067_narrator_sc48.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Một dấu phấn nhỏ lên cánh cửa, một kế hoạch lớn. Tên cướp quay về báo tin.
```

### Cảnh `49` (`22` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T068`** (Narrator) -> `voice/T068_narrator_sc49.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Đêm đó Morgiana cúi xuống nhìn dấu phấn trên cửa, rồi ngẩng lên. Nàng hiểu ngay. Người tính không bằng Morgiana tính.
```

### Cảnh `50` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T069`** (Narrator) -> `voice/T069_narrator_sc50.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nàng không xóa dấu. Nàng đánh dấu giống hệt lên mọi cánh cửa trong phố. Chơi vậy ai chơi lại, cả phố bỗng thành một bài toán đố.
```

### Cảnh `51` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T070`** (Narrator) -> `voice/T070_narrator_sc51.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bọn cướp trở lại, đứng giữa phố đầy cửa giống nhau, ngơ ngác. Lần thứ hai chúng đánh dấu kín hơn, Morgiana vẫn nhân bản khắp phố.
```

### Cảnh `52` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T071`** (Narrator) -> `voice/T071_narrator_sc52.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Hai tên trinh sát lần lượt mất mạng vì thất bại. Cuối cùng tên cầm đầu tự đến, đứng trong bóng tối ghi nhớ từng chi tiết của ngôi nhà.
```

### Cảnh `53` (`34` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T072`** (Chief) -> `voice/T072_chief_sc53.wav` *(`Lạnh, uy quyền, trầm gọn`)*
```text
Hai lần đánh dấu, hai lần thất bại. Trong nhà đó có một cái đầu rất thông minh.
```

**`T073`** (Chief) -> `voice/T073_chief_sc53.wav` *(`Lạnh, uy quyền, trầm gọn`)*
```text
Lần này ta tự đi. Không dấu phấn nữa, ta ghi nhớ bằng chính mắt mình.
```

### Cảnh `54` (`33` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T074`** (Narrator) -> `voice/T074_narrator_sc54.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Vài ngày sau, một thương nhân dầu gõ cửa xin ngủ nhờ, theo sau là đoàn lừa chở ba mươi tám chum dầu. Khách này nhìn đâu cũng thấy dấu hiệu đáng ngờ.
```

### Cảnh `55` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T075`** (Narrator) -> `voice/T075_narrator_sc55.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba hiếu khách, mở cổng đón vào, xếp chum dầu ngay ngắn trong sân. Anh không biết mình vừa mời cả một đội quân vào nhà.
```

### Cảnh `56` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T076`** (Narrator) -> `voice/T076_narrator_sc56.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Đêm xuống, ba mươi tám chum dầu xếp hàng trong sân dưới trăng. Nhìn thì yên bình, nhưng bên trong ba mươi bảy chum có người đang nín thở.
```

### Cảnh `57` (`24` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T077`** (Narrator) -> `voice/T077_narrator_sc57.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Đêm khuya, đèn của Morgiana cạn dầu. Nàng ra sân lấy dầu, và nghe tiếng thì thầm từ một chum:
```

**`T078`** (Chief) -> `voice/T078_chief_sc57.wav` *(`Lạnh, uy quyền, trầm gọn`)*
```text
Đã đến lúc chưa?
```

### Cảnh `58` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T079`** (Morgiana) -> `voice/T079_morgiana_sc58.wav` *(`Hạ giọng trầm giả giọng thủ lĩnh`)*
```text
Chưa. Chờ thêm chút nữa.
```

**`T080`** (Narrator) -> `voice/T080_narrator_sc58.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nàng giả giọng tên cầm đầu, trả lời từng chum một. Ba mươi bảy chum, ba mươi bảy tiếng đáp.
```

### Cảnh `59` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T081`** (Narrator) -> `voice/T081_narrator_sc59.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nàng vào bếp, đun sôi dầu lấy từ chum dầu thật duy nhất. Không hoảng, không gọi ai. Morgiana xử lý việc nhà theo cách rất riêng.
```

### Cảnh `60` (`28` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.

**`T082`** (Narrator) -> `voice/T082_narrator_sc60.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Trong bóng tối, nàng rót dầu sôi vào từng chum một. Sân nhà yên tĩnh trở lại, như chưa từng có đội quân nào ẩn nấp ở đây.
```

### Cảnh `61` (`23` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T083`** (Narrator) -> `voice/T083_narrator_sc61.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nửa đêm, tên cầm đầu ra sân làm hiệu, không một tiếng đáp. Hắn hiểu ra, và trèo tường trốn mất trong đêm.
```

### Cảnh `62` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T084`** (Narrator) -> `voice/T084_narrator_sc62.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Sáng hôm sau, Ali Baba ra sân, Morgiana kể lại mọi chuyện. Ba mươi bảy tên cướp đã chết ngay trong những chiếc chum chúng dùng để ẩn nấp.
```

### Cảnh `63` (`31` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T085`** (Ali) -> `voice/T085_ali_sc63.wav` *(`Chân chất, điềm tĩnh`)*
```text
Morgiana, nàng cứu cả nhà này. Từ hôm nay nàng là người tự do.
```

**`T086`** (Morgiana) -> `voice/T086_morgiana_sc63.wav` *(`Bình tĩnh, thông minh, sắc sảo`)*
```text
Chủ nhà đừng cảm ơn tôi. Chỉ cần nhớ: tên cầm đầu vẫn còn sống ngoài kia.
```

### Cảnh `64` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T087`** (Narrator) -> `voice/T087_narrator_sc64.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Ali Baba trả tự do cho Morgiana ngay hôm ấy. Nhưng tên cầm đầu còn sống, và hắn cải trang thành thương nhân vải, mở cửa hiệu trong chợ.
```

### Cảnh `65` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T088`** (Narrator) -> `voice/T088_narrator_sc65.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Hắn kết bạn với con trai Ali Baba, tặng quà, mời ăn. Từ kẻ thù thành bạn thân, hắn diễn còn thật hơn cả người thật.
```

### Cảnh `66` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T089`** (Narrator) -> `voice/T089_narrator_sc66.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cuối cùng hắn được mời về nhà Ali Baba ăn tối. Hắn bước qua cổng, mỉm cười. Hắn đã chờ ngày này rất lâu rồi.
```

### Cảnh `67` (`32` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T090`** (Son) -> `voice/T090_son_sc67.wav` *(`Thân thiện, tự nhiên, tin người`)*
```text
Thương nhân, vải của ông đẹp thật. Cha tôi mà thấy chắc sẽ thích.
```

**`T091`** (Chief) -> `voice/T091_chief_sc67.wav` *(`Lạnh, uy quyền, trầm gọn`)*
```text
Vậy mời ta về nhà cậu ăn tối đi. Ta cũng muốn gặp người cha hào phóng ấy.
```

### Cảnh `68` (`24` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T092`** (Narrator) -> `voice/T092_narrator_sc68.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bữa tối diễn ra dưới ánh nến, khách quý ngồi giữa nhà. Không khí ấm cúng, trừ một người đang tính chuyện trả thù.
```

### Cảnh `69` (`41` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T093`** (Narrator) -> `voice/T093_narrator_sc69.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Morgiana nhìn vị khách từ cửa, nhận ra ngay, và thấy con dao găm giấu trong áo hắn.
```

**`T094`** (Morgiana) -> `voice/T094_morgiana_sc69.wav` *(`Bình tĩnh, thông minh, sắc sảo`)*
```text
Thưa chủ nhà, cho tôi múa một điệu mua vui cho khách.
```

**`T095`** (Narrator) -> `voice/T095_narrator_sc69.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Im lặng của Morgiana thường báo hiệu sắp có biến lớn.
```

### Cảnh `70` (`25` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.

**`T096`** (Narrator) -> `voice/T096_narrator_sc70.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Nàng xin múa một điệu múa dao găm mua vui cho khách. Điệu múa đẹp, dao sáng loáng, và càng lúc càng gần vị khách.
```

### Cảnh `71` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Đoạn cao trào: nâng nhạc nền tự chế rõ hơn nhẹ nhàng dưới thoại (`Production-Standard §7.3`), giữ không gian căng thẳng kín đáo.

**`T097`** (Narrator) -> `voice/T097_narrator_sc71.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Điệu múa lên đến cao trào, vị khách giật mình lùi lại. Tiếng vỗ tay chưa dứt thì câu chuyện bốn mươi tên cướp đã kết thúc tại bàn ăn.
```

### Cảnh `72` (`30` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T098`** (Narrator) -> `voice/T098_narrator_sc72.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Cả nhà sững sờ, Ali Baba giận dữ vì tưởng nàng giết khách vô tội. Morgiana mở áo kẻ chết, chỉ con dao giấu trong đó. Mọi chuyện sáng tỏ.
```

### Cảnh `73` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T099`** (Narrator) -> `voice/T099_narrator_sc73.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Từ đó gia đình sống yên ổn. Người cứu cả nhà hết lần này đến lần khác cuối cùng cũng được sống cuộc đời của chính mình.
```

### Cảnh `74` (`32` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Giọng nhân vật tách riêng theo từng dòng (`K2`), phụ đề đổi màu theo nhân vật + karaoke (`Production-Standard §7.2`); nhạc nền hạ gọn dưới thoại.

**`T100`** (Ali) -> `voice/T100_ali_sc74.wav` *(`Sửng sốt rồi nhận ra chân tướng`)*
```text
Morgiana, sao nàng ra tay với khách của ta?
```

**`T101`** (Morgiana) -> `voice/T101_morgiana_sc74.wav` *(`Bình tĩnh, thông minh, sắc sảo`)*
```text
Nhìn con dao giấu trong áo hắn đi, rồi hãy trách tôi.
```

**`T102`** (Ali) -> `voice/T102_ali_sc74.wav` *(`Sửng sốt rồi nhận ra chân tướng`)*
```text
Trời ơi. Nàng lại cứu cả nhà này một lần nữa.
```

### Cảnh `75` (`26` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T103`** (Narrator) -> `voice/T103_narrator_sc75.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Morgiana được gả cho con trai Ali Baba, tiệc cưới ấm cúng trong sân nhà. Từ người hầu thành người nhà, cái kết rất có hậu.
```

### Cảnh `76` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T104`** (Narrator) -> `voice/T104_narrator_sc76.wav` *(`Kể chuyện người lớn tự nhiên, rõ nhịp câu`)*
```text
Bí mật hang đá được giữ kín trong gia đình. Cánh cửa đá vẫn nằm im trong rừng, chờ một mật khẩu không ai còn dùng nữa.
```

### Cảnh `77` (`27` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T105`** (Narrator) -> `voice/T105_narrator_sc77.wav` *(`Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc`)*
```text
Quay lại Paris và câu hỏi tác giả. Trong thư viện cổ, bản thảo Pháp và Ả Rập nằm cạnh nhau, vẫn chưa ai chịu nhường ai.
```

### Cảnh `78` (`29` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T106`** (Narrator) -> `voice/T106_narrator_sc78.wav` *(`Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc`)*
```text
Năm 1910, Duncan Macdonald công bố một bản thảo tiếng Ả Rập ở Oxford. Tưởng như bản gốc cuối cùng đã xuất hiện sau hai trăm năm chờ đợi.
```

### Cảnh `79` (`37` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Nhạc nền tự chế giữ dưới giọng đọc (~10–15% cảm nhận thực tế), zoom chậm một chiều 30fps.

**`T107`** (Narrator) -> `voice/T107_narrator_sc79.wav` *(`Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc`)*
```text
Nhưng Muhsin Mahdi chứng minh đó là bản Jean Varsy dịch ngược từ tiếng Pháp của Galland ở thế kỷ mười chín. Vậy ai là tác giả: Galland, Diyab, hay những người kể vô danh trước đó?
```

### Cảnh `80` (`31` tiếng · thời lượng chờ đo giọng thật)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ đúng vai nói, ngắt nghỉ tự nhiên theo dấu câu.
- **Âm thanh nền đi kèm:** Hạ nhạc kết và chuyển sang màn cuối ghi công & nguồn theo `Production-Standard §8` (bản `v15` chưa có màn cuối này).

**`T108`** (Narrator) -> `voice/T108_narrator_sc80.wav` *(`Lắng nhịp, đặt trọng tâm vào câu hỏi nguồn gốc`)*
```text
Chiếc ghế người kể chuyện trống không bên ngọn đèn, trời vừa sáng. Có bao nhiêu truyện nổi tiếng đang mang tên người ghi chép, thay vì người kể đầu tiên?
```

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | Chưa đo cho `v9.1` (`2.319` tiếng; ước tính ở `140–150` tiếng/phút là `~15,5–16,5` phút, ở `1,5×` thực tế `~12` phút) | [Script-80-canh-doi-thoai.md](../../Script-80-canh-doi-thoai.md) (`v9.1`), [Script-15min.md](../../Script-15min.md) |
| Giọng thử (`v15`) | Bản cũ `Ali-Baba-v15-nhac-ro.mp4` dài `739 s` (`12:19`, `1280×720`, `30 fps`, SHA-256 `9f1f66b9...`) — dùng bản trước `v9.1`, còn giọng Galland/Diyab | [Ho-so-ban-quyen.md](../../Ho-so-ban-quyen.md) |
| Giọng đúng cấu hình (`v9.1` / `v16`) | **Chưa tạo / chưa đo** (`0` tệp giọng `v9.1` trong repo; chờ `H-1` hoặc lượt sửa script sau review) | [Muse-Handoff.md](../../../../Workflow/Muse-Handoff.md) |
| Nghe kiểm tra | Chưa nghe bản `v9.1` / `v16`; bản cũ `v15` đã được owner nghe lấy mẫu nhạc rõ | [Production-Notes.md](../../Production-Notes.md), [Ho-so-ban-quyen.md](../../Ho-so-ban-quyen.md) |

**Bàn giao phụ thuộc được phép:**
- Các dòng thay đổi của `v9.1` nằm ở `Cảnh 3` (`T003–T005`), `Cảnh 7` (`T009–T010`), `Cảnh 8` (`T011–T012`).
- Nếu owner chỉnh sửa câu chữ trong lượt review từ Tầng 5 này (đặc biệt xử lý 4 cặp trùng thoại–kể ở `Cảnh 63–75` và chốt hook `Cảnh 1` + nguồn `PB-L3`), cập nhật `05_SCRIPT.md` trước rồi đồng bộ lại `05b_VOICE_PRODUCTION.md` trước khi sinh lại giọng (`H-1` / `v16`).
