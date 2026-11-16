# Quy trình làm một video của AMN-8

| Field | Value |
| :--- | :--- |
| Version | 2.3 (2026-11-16): Thống nhất ranh giới bản đồ theo [D-126](../../../Decisions/D-126_map-generation-assistant-boundary.md); chữ trơn nhỏ không hộp theo [D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md) · 2.2 (2026-11-11): Lời kể viết cho tai: nhịp câu đa dạng, câu chuyển ý được phép, bước biên tập lời kể, owner đọc to trước khi duyệt (D-055) · 2.1 (2026-11-11): Quy trình chung tìm tư liệu/ảnh đối chứng `CC0`/`PD` sau khi duyệt kịch bản (D-047), cộng thêm `SFX-06` (`'ceramic'`) và chuẩn bản đồ/đệm studio/thẻ kết từ Video 03 · 2.0 (2026-11-07): Định vị "A new way of seeing" và Lưỡi dao biên tập (D-036) · 1.9 (2026-11-07): góc nhìn người xem, Insight và ba tầng, khóa phiên bản, hai lăng kính kiểm (D-035) · 1.8 (2026-11-07): văn phong (D-034) · 1.7 (2026-11-07): bước 0 ghi giờ; năm dấu hiệu tin cậy (D-033) · 1.6 (2026-11-06): brief có truy vết mục tiêu (owner đồng ý, SRC-201) · 1.5 (2026-11-06): máy kiểm chữ đè mặt tượng trên mọi khung (CS-007) · 1.4 (2026-11-06): phụ đề thấp hơn, điểm tập trung cao hơn (D-029) · 1.3 (2026-11-06): sửa theo đánh giá độc lập công cụ dựng (âm lượng hai lượt, hệ màu BT.709, PB-21 chống làm theo khuôn) · 1.2 (2026-11-06): trợ lý dựng bản cuối, trợ lý làm phụ đề từ file giọng, lưu video trong repo (D-028) · 1.1 (2026-11-06): sửa theo kiểm độc lập lần 6 · 1.0 (2026-11-06) |
| Status | **Owner duyệt** ([D-026](../../../Decisions/D-026_amn8-video-workflow.md)): mọi video sau của ngách làm theo quy trình này; thông số chính thức của kênh ở [`../Channel/README.md`](../Channel/README.md) (`CH-1`..`CH-10`) |
| Làm từ | Video thử 01 ([dong-duong-planetary-deity-2026](../Videos/dong-duong-planetary-deity-2026/Pilot-Brief.md)) |
| Next step | Video 02 bắt đầu từ bước 1; số giờ thật của từng bước ghi ở `Results.md` của video 01 (KPI-7), rồi chép vào bảng §3 |

## At a glance
| | |
| :--- | :--- |
| Mục tiêu | Mỗi video đi cùng một đường: brief → dữ kiện → kịch bản → tài nguyên → mẫu dựng → gói giao việc → giọng → người dựng → nghiệm thu → ghi số đo |
| Owner làm | Duyệt kịch bản và tài nguyên mới, tạo file giọng, xem và duyệt bản cuối, đăng |
| Trợ lý làm | Brief, dữ kiện có nguồn, kịch bản, tài nguyên, bản đồ, mẫu dựng từng cảnh, gói giao việc (cho người dựng dự phòng), phụ đề, bản cuối |
| Không làm ở đây | Đăng và đọc KPI (bước đăng của ngách); chọn ngách, công cụ, nguồn tư liệu mới (owner quyết) |

## 1. Các bước
| # | Bước | Ai | Ra cái gì | Kiểm |
| :-: | :--- | :--- | :--- | :--- |
| 0 | Chọn từ kho & bắt đầu ghi giờ | Trợ lý kiểm kho; owner chọn; trợ lý tạo bảng giờ | Đọc trước [kho ứng viên `Object-Pool/`](../Research/Object-Pool/README.md) để chọn vật chưa dùng (tránh tìm lại từ đầu; mọi món mới tìm thêm hoặc bị loại đều ghi bổ sung vào kho và đánh dấu `Đã dùng`); `Results.md` có bảng giờ của owner trước mọi bước (D-032) | Đủ điều kiện `CC0`/PD, nguồn gốc, đa dạng `R-16`; không ghi ước tính thành số đo |
| 1 | Brief | Trợ lý | `Pilot-Brief.md`: yêu cầu PB-n, mỗi yêu cầu ghi rủi ro hay giới hạn nó trả lời; §2a truy vết mọi mục tiêu O và tiêu chí AC của dự án | Đủ mọi rủi ro R và phát hiện DS còn mở của ngách; máy kiểm đủ mọi O, AC |
| 2 | Dữ kiện | Trợ lý | Bảng dữ kiện F-n (tiếng Anh), mỗi dữ kiện một nguồn, bản lưu ở `Docs/Evidence/` | Không có câu nào không nguồn trong lời đọc |
| 2a | Diễn giải biên tập ([D-063](../../../Decisions/D-063_amn8-editorial-interpretation-layer-and-manifesto.md)) | Trợ lý | Mục 1b của kịch bản: EI-1 đến EI-6 (phát hiện cốt lõi, insight, căng thẳng có thật hoặc "không có", ranh giới bằng chứng, câu mời người xem, kết nối Tuyên ngôn `CH-13`) | Không bịa hai phe đối lập; EI-4 khớp bảng dữ kiện và mục "Không dùng"; PB-32 |
| 3 | Kịch bản hai ngôn ngữ và kiểm độc lập ([D-053](../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md)) | Trợ lý viết bản tiếng Anh, rồi bản tiếng Việt `vi/S2_script_vi.md` (cùng SC, F-n, VA, viết theo ý của cảnh chứ không dịch từng câu); máy rà lời kể của cả hai bản rồi trợ lý biên tập lời theo tai (D-055); một phiên làm việc riêng, không phải người viết, kiểm cả hai bản (dữ kiện và chính sách; người xem và biên tập), tối đa hai vòng; rồi owner đọc to cả hai bản, đánh dấu câu vấp hay nghe gượng, trợ lý sửa và truy lại F-n, owner duyệt (D-055) | `S2_*.md`: cảnh SC-n (lời và hình), sổ tài nguyên VA-nn, khối văn bản dán vào ElevenLabs; `vi/S2_script_vi.md` và bảng tên riêng | Người kiểm không còn lỗi chặn; owner nhận đúng bản đã kiểm của cả hai ngôn ngữ và duyệt; đổi chữ sau kiểm thì làm lại và kiểm lại phần đổi |
| 4 | Tài nguyên & tư liệu bổ sung (`D-047`, `D-126`) | Trợ lý; owner duyệt nếu có nguồn ngoài `CC0`/`PD` | Rà từng cảnh đã duyệt để tìm thêm ảnh bảo tàng/lưu trữ `CC0` hoặc `Public domain` đối chứng khớp từng câu thoại (so sánh, hiện vật cùng thời, bối cảnh địa lý); tải vào `images/`, đặt tên `VA-nn_…`, lập bản đồ bằng công cụ nội bộ (`maps.py`, vidkit `MapPlate`) theo quy chuẩn `D-022` và `D-126` (owner duyệt trên Storyboard `D-119`), lưu chứng từ nguồn về `Docs/Evidence/SRC-nnn.txt` và cập nhật `S-n` §7 | Máy kiểm mã, giấy phép `CC0`/`PD` và tên file; bản đồ không đường biên (hoặc nét đứt tùy chính sách), không tới Hoàng Sa, Trường Sa (`D-022`, `D-126`); ghi chú rõ ảnh đối chứng/bối cảnh để không nhầm với hiện vật chính |
| 5 | Mẫu dựng & Cổng duyệt Storyboard ([D-119](../../../Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md)) | Trợ lý soạn `scenes.json`, xuất bộ Storyboard tĩnh (`video-frame`) cho owner duyệt góc máy, bố cục, HUD trước khi thu giọng; sau khi duyệt mới chạy dựng mẫu | Tờ ảnh Storyboard tĩnh 1080×1920 cho từng cảnh; máy kiểm vùng an toàn chữ; owner duyệt góc máy |
| 6 | Gói giao việc | Trợ lý | `Editor-Brief.md`: file giao, bảng cảnh, kiểu chữ, màu và hiệu ứng (§4a), từng cảnh (§4b), nghiệm thu | Máy kiểm bảng cảnh khớp kịch bản và mã VA khớp sổ tài nguyên |
| 7 | Giọng và phụ đề | Owner tạo giọng; trợ lý làm phụ đề | File giọng toàn bài (giọng Nichalia Schwartz, Eleven v4, D-025); file phụ đề SRT: chữ là lời đọc của kịch bản, thời điểm lấy từ khoảng lặng của file giọng (D-028) | Trợ lý nghe tên riêng, độ dài, giọng ở cảnh trầm; câu nào lệch nhiều so với dự kiến thì nghe lại |
| 8 | Dựng bản cuối & gói đăng (từ video 06 dựng cục bộ bằng một lệnh, §6, D-056) | Trợ lý (người dựng thuê ngoài là dự phòng, D-021) | Bản cuối có giọng, độ dài cảnh và phụ đề theo SRT, âm lượng khoảng −14 LUFS, lưu ở `final/` (D-028); tạo luôn **`Publish-Pack.md`** (bản copy-paste tiêu đề, mô tả, tags, bình luận ghim cho các nền tảng của chiến lược; đoạn 2 của bình luận ghim là **bình luận nguồn**: dữ kiện F-n đã nói trong lời đọc, kèm điều chưa biết, D-053) | Trợ lý xem từng khung trước khi gửi; máy kiểm khi có `final/*.mp4` bắt buộc có `Publish-Pack.md` |
| 9 | Nghiệm thu | Owner, trợ lý | Owner xem trên điện thoại (YouTube Shorts, Facebook Reels cho bản tiếng Anh; TikTok cho bản tiếng Việt, [D-046](../../../Decisions/D-046_drop-tiktok-from-validation.md), [D-048](../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md)); kiểm theo danh sách nghiệm thu của gói giao việc §8 | Đạt hết mới đăng; nếu dùng người dựng, đạt hết mới trả tiền |
| 10 | Ghi số đo | Owner, trợ lý | `Results.md`: giờ từng bước, chi phí, thời gian chờ, số lần sửa | Số đo thật, không ghi ước tính thành số đo |

## 2. Kiểu dựng của kênh
Font, cỡ, màu, vị trí chữ, hiệu ứng và khung cận nằm ở một chỗ: §4a của gói giao việc (mẫu chung `.agents/templates/editor-brief.md`; bản của video 01: [Editor-Brief §4a](../Videos/dong-duong-planetary-deity-2026/Editor-Brief.md#4a-kiểu-chữ-màu-và-hiệu-ứng)). Công cụ dựng mẫu dùng cùng các số đó. Đổi kiểu dựng là quyết định của owner, áp cho cả loạt thử để kiểu dựng không thành biến (Validation-Strategy §3).

## 2c. Định vị và Lưỡi dao biên tập (D-035, D-036)
> *"Don't just show people what an object is. Show them something they didn't notice before."* (owner, SRC-235)

- **Định vị kênh (*A new way of seeing*):** Hiện vật không phải những vật thể câm lặng, mà là dấu vết của đời sống, niềm tin, sự giao lưu và cách con người nhìn thế giới. Kênh giúp người xem **học cách đọc hiện vật** qua những lớp ý nghĩa bị bỏ qua (D-036). Kiến trúc nội dung dài hạn của kênh (các trụ cột chủ đề, danh mục mở rộng) để `TODO → Plan phase`.
- **Ba tầng và một Insight:** Mỗi video có **một Insight** nói được trong một câu, ghi ở brief. Ba tầng: Surface (vật là gì, khi nào), Context (bối cảnh), Insight (cách nhìn mới). Đoạn kết quay về Insight.
- **Lưỡi dao biên tập (*Insight before information volume*, D-036):** Một phát hiện sâu sắc hơn mười dữ kiện rời rạc. Chi tiết `Surface` hay `Context` nào (dù đúng và thú vị) làm cảnh vượt quá 1 ý chính / khoảng 40 từ hoặc cạnh tranh với `Insight` trung tâm thì **thẳng tay cắt bỏ**, không giữ lại rồi viết câu nối gượng ép. Lưỡi dao cắt dữ kiện, không cắt câu chuyển ý: một câu dẫn người nghe sang ý sau mà không thêm dữ kiện thì được phép (D-055). Không bóp méo sự thật để lấy kịch tính; không giả vờ biết điều nguồn chưa rõ; điều lời kể hứa thì hình cho thấy; không có câu nghe như kết thúc trước khoảng 80% thời lượng.
- **Kiểm kịch bản (D-053):** một phiên làm việc riêng, không phải người viết, kiểm cả bản tiếng Anh và bản tiếng Việt. Hai người, hai lăng kính (dữ kiện và chính sách; người xem không biết gì kiêm biên tập phim tài liệu, theo các nguyên tắc AX ở [Discover §4.7a](../Research/Discover.md) và hồ sơ chính thức [Biên tập & Tin cậy (`CH-6`..`CH-10`)](../Channel/Editorial-and-Trust.md)). Tối đa hai vòng; owner nhận đúng bản đã kiểm.

## 2b. Văn phong (D-034)
- **Câu mời bình luận tinh tế (D-054, `CH-12`):** mọi video có một câu hỏi mở trong cảnh cuối, rút từ Insight, không mệnh lệnh, không chữ "comment" hay "like"; bình luận ghim nói lại ý đó ([Editorial-and-Trust §7](../Channel/Editorial-and-Trust.md#7-ch-12--câu-mời-bình-luận-tinh-tế-mọi-video)).
Kể chuyện trò chuyện ấm áp, viết cho tai (*"Nghiên cứu nghiêm túc, lời kể nhẹ nhàng"*, D-055): nói với người xem; nhịp câu đa dạng (câu ngắn để nhấn, câu vừa để kể, câu dài hơn khi cần giải thích), mỗi câu nghe hiểu ngay lần đầu, rõ ai làm gì; câu chuyển ý được phép; mở bằng một khoảng trống tò mò, kiểu câu mở đổi giữa các video; có một điều đáng kinh ngạc và một câu áp dụng được; chỉ đùa nhẹ về chính hiện vật, không về văn hóa hay tôn giáo; câu đùa không bao giờ làm sai dữ kiện (bản chính thức `CH-8`: [Biên tập & Tin cậy](../Channel/Editorial-and-Trust.md); nghiên cứu gốc: [Văn phong của kênh](../Research/Tone-Discover.md)).

## 2a. Dấu hiệu tin cậy (mọi video từ video 02, D-033)
- 2 đến 3 giây đầu, góc trên bên phải: "Real museum photograph · [bảo tàng]".
- 3–4 giây cuối: thẻ hiện vật tách hai lớp bằng đường kẻ — trên là hồ sơ bảo tàng (tên, loại hình & chất liệu, kích thước `cao × rộng`, niên đại, bảo tàng, số hiệu), dưới là trách nhiệm độc lập (`"Research & editorial: Objects of Asia"` / `"Nghiên cứu & biên tập: Objects of Asia"`) và giọng đọc (`"Narration: AI voice"` / `"Giọng đọc: AI"`, tránh từ `"tổng hợp"`).
- Mô tả mở đầu bằng khối minh bạch: ảnh thật và số hiệu; `"Research & editorial: Objects of Asia"`; `"Narration: AI voice"` / `"Giọng đọc: AI"`; dòng độc lập không liên kết hay được bảo trợ bởi bảo tàng; nguồn đánh số.
- Owner ghim một bình luận có nguồn và đường báo lỗi; trang giới thiệu kênh có mục "How we make these videos".
- Bản cuối không mang C2PA của file giọng (kiểm: `grep -c -a c2pa` trên bản cuối ra 0); kênh tự khai báo bằng chữ.
- Không viết "no AI", không huy hiệu "Verified", không logo hay chữ "official" của bảo tàng (bản chính thức `CH-9`: [Biên tập & Tin cậy](../Channel/Editorial-and-Trust.md); nghiên cứu gốc: [Dấu hiệu tin cậy](../Research/Trust-Signals.md)).

## 3. Thời gian
| Bước | Video 01 |
| :--- | :--- |
| Giờ owner từng bước | `TODO → De-risk phase`: đo ở video 01 (`Results.md`, KPI-7) |

## 4. Bài học từ video 01 đã thành quy tắc
- Video dọc ghi rõ "rộng 1080, cao 1920" (người dựng dễ đọc ngược thành ngang).
- Bản đồ làm sẵn từ dữ liệu miền công cộng, không để người dựng tự tìm (R-19, D-022).
- Mỗi tài nguyên một mã VA, tên file bắt đầu bằng mã, kịch bản gọi tài nguyên bằng mã (máy kiểm).
- Font Be Vietnam Pro không có ký tự "→": vẽ bằng hình.
- Dòng ghi nguồn ảnh đặt góc trên, vì góc dưới bị giao diện TikTok và Reels che.
- Không đặt ảnh cũ (khi di tích còn nguyên) dưới câu nói về hiện nay.
- Ghi người chụp chỉ khi nguồn ghi người chụp; nếu không, ghi nguồn và năm in ("Source: H. Parmentier, 1918", D-027).
- Khi cận mặt tượng, mắt, mũi, miệng vẫn nằm trong vùng an toàn; không đặt chữ hay hình trang trí lên mặt tượng thờ.
- Mẫu dựng chỉ để tham khảo; người dựng làm lại từ ảnh gốc theo khung cận ghi trong gói.
- Chi tiết chính của khung cận đặt ở y 860, không ở giữa khung; phụ đề nhỏ hơn và thấp hơn (48 px, đáy y 1460), để phụ đề không che chi tiết (D-029). Khi đăng TikTok, Reels: mô tả một dòng, xem bản nháp trên điện thoại trước.
- Không chữ nào đè lên mặt tượng thờ, ở bất kỳ khung nào: máy kiểm trên mọi khung hình, theo vùng mặt khai cho từng ảnh. Sau mọi thay đổi chung, kiểm lại cả video, không chọn cảnh ([CS-007](../../../Case-Studies/CS-007_visual-rule-checked-only-by-eye.md)).
- Không để một khung hay tấm nhãn trống chờ chữ quá 1 giây: thứ gì hiện trên màn hình phải gắn với câu đang đọc (owner góp ý SC-8 của video 01).
- Phụ đề làm từ chữ của kịch bản và khoảng lặng của file giọng; không dùng phụ đề do phần mềm nghe giọng tự gõ, vì chữ có thể sai tên riêng hay số.
- YouTube không kiếm tiền cho "image slideshows, templated storylines … with minimal or no narrative" (SRC-189): mỗi video cần lập luận riêng, và các video không lặp cùng một khuôn (PB-21).
- **Bài học từ Video 03 (`vietnam-covered-jar-2026`):**
  - Sau khi owner duyệt kịch bản, luôn chủ động tìm thêm ảnh đối chứng `CC0`/`Public domain` khớp từng ý thoại (như sứ Minh `1917.13`, gốm Chu Đậu, tàu đắm Cù Lao Chàm, tư liệu 1948) thay vì chỉ xoay 1 hiện vật (`D-047`).
  - Đệm dọc nền studio đủ rộng (`PB_WIDE`) khi dựng khung toàn cảnh + thước đo để `rect_of()` không ép hiện vật chạm phụ đề (`y = 1335..1460`).
  - Trên bản đồ tối màu, giữ độ tương phản đất/biển rõ ràng (`#303942` / `#0e1218`) và lấy dải bờ biển nhận diện được ngay thay vì zoom quá hẹp dễ gây nhầm đất với biển; tách bạch bản đồ phân bố khảo cổ khỏi dòng thời gian Provenance sở hữu.
  - Trên thẻ kết `4s` cuối (`CH-9`), tách rõ 3 lớp thông tin (dữ kiện bảo tàng & khảo cổ, ảnh thật `CC0`/`PD`, giọng AI đọc kịch bản người nghiên cứu) mà không dùng chữ `"no AI"` hay huy hiệu `"Verified"`.
  - Dùng đủ bộ tiếng động `SFX-01`..`SFX-07` (`CH-11`, kể cả `'ceramic'`); đặc biệt ở `4 giây` cuối mọi video của ngách dùng chung **`SFX-07` (`'linger'`)** mang sắc thái mong lung, hồi tưởng, tiếc nuối quá khứ và dang dở, ở mức nghe rõ trên loa điện thoại mà vẫn nằm dưới giọng dẫn chuyện.

## 5. Hai bản ngôn ngữ: tiếng Anh và tiếng Việt (D-048)
Mỗi video có một brief, một bảng cảnh SC và một sổ tài nguyên VA; ngôn ngữ chỉ đổi lời, chữ và giọng. Bản tiếng Anh là bản gốc; bản tiếng Việt nằm trong thư mục con `vi/` của thư mục video.

| Dùng chung (một bản) | Riêng từng ngôn ngữ |
| :--- | :--- |
| `Pilot-Brief.md`, dữ kiện F-n và nguồn, bảng cảnh SC (mã cảnh, thứ tự, hình từng cảnh), sổ VA, hình và bản đồ, kế hoạch máy quay và tiếng động | Lời đọc (`vi/S2_script_vi.md`), chữ trên hình và ghi nguồn, bảng tên riêng và phiên âm, giọng và file giọng, phụ đề SRT, bản dựng cuối (`vi/final/`), bộ chữ đăng (`vi/Publish-Pack_vi.md`), số đo (`vi/Results.md`) |

- **Viết lại, không dịch từng chữ:** giọng trò chuyện của kênh (D-034), một ý mỗi cảnh (CH-7), mọi dữ kiện truy về F-n. Một dữ kiện chỉ có trong bản tiếng Việt thì phải có F-n và nguồn như dữ kiện khác.
- **Tên riêng:** mỗi video có bảng tên riêng cho tiếng Việt (tên bảo tàng, hiện vật, địa danh; tên Đông Á ghi theo âm Hán Việt hay tên gốc thì ghi rõ lựa chọn). Bản đồ vẫn theo D-022 (không đường biên, không Hoàng Sa, Trường Sa).
- **Chữ trên hình:** bản tiếng Việt thay chữ tiêu đề, ghi nguồn ảnh, thẻ hiện vật cuối bằng tiếng Việt; font Be Vietnam Pro có đủ dấu. Dòng khai báo giọng AI chỉ có khi lời đọc là giọng AI (D-018).
- **Làm sớm (D-053):** bản tiếng Việt của kịch bản làm ngay ở bước 3, cùng lúc với kiểm độc lập, để owner duyệt cả hai bản một lần; giọng và đăng bản Việt vẫn theo D-048.
- **Số đo tách riêng:** giờ owner và giờ máy của bản tiếng Việt ghi ở `vi/Results.md`, tách khỏi bản tiếng Anh, để biết giờ biên của một ngôn ngữ nữa (KPI-7). Số TikTok không gộp với số YouTube và Reels.
- **Nền tảng:** tiếng Anh đăng YouTube Shorts và Facebook Reels; tiếng Việt đăng TikTok (D-046, D-048).

## 6. Dựng bản cuối cục bộ (D-056, từ video 06)
Video từ 06 trở đi không đưa file `.mp4` vào Git. Bản cuối dựng trên máy bằng một lệnh cho mỗi ngôn ngữ; bản dựng nằm ở `build/` trong thư mục video (Git bỏ qua); một file tóm tắt (manifest) được commit để khóa phiên bản đã kiểm. Video 01 đến 05 giữ file như cũ.

```bash
python3 .agents/skills/produce-video/scripts/build.py <thư mục video> --lang en --segments <segments.py của video>
python3 .agents/skills/produce-video/scripts/build.py <thư mục video> --lang vi --segments <segments.py của video>
```

| Giai đoạn của lệnh | Làm gì | Dừng khi |
| :--- | :--- | :--- |
| 1. Kiểm đầu vào | Có ffmpeg, Pillow, font Be Vietnam Pro, đủ 7 file tiếng động, một file kịch bản, file giọng, `segments.py` | thiếu bất cứ thứ nào (nói rõ thiếu gì) |
| 2. Phụ đề | Làm phụ đề từ file giọng nếu chưa có hoặc file giọng mới hơn (D-028) | câu bị đánh dấu: nghe lại rồi chạy lại với `--accept-srt` |
| 3. Kiểm khung hình | Chạy `check` của `segments.py` trên mọi khung | chữ đè vùng bảo vệ hoặc cắt thẳng vào cận cảnh |
| 4. Dựng | Dựng bản cuối: giọng chuẩn hóa khoảng −14 LUFS, tiếng động, thẻ cuối | lỗi dựng |
| 5. Đo và kiểm | Đo độ dài, độ to, đỉnh, C2PA; chạy bộ kiểm bản dựng, lưu báo cáo ở `build/` | không (chỉ báo FLAG, REVIEW) |
| 6. Manifest | Ghi `build-manifest.json` (tiếng Anh) hoặc `vi/build-manifest_vi.json` (tiếng Việt) | không |

- **Cái nào vào Git, cái nào không:** vào Git: kịch bản, ảnh, file giọng, phụ đề, `segments.py` và manifest. Không vào Git: file `.mp4` và báo cáo trong `build/`.
- **Gửi owner:** trợ lý gửi file qua chat để owner xem trên điện thoại (owner chốt 2026-11-11); owner cũng dựng lại được bằng cùng lệnh sau khi kéo repo về.
- **Khóa phiên bản:** `Results.md` vẫn ghi mã băm bản đã kiểm. Mã băm video có thể khác giữa các máy (ffmpeg khác phiên bản), nên manifest khóa theo văn bản lời đọc, file giọng, phụ đề và số đo; guard báo lỗi khi các thứ đó đổi sau khi dựng, và phải dựng, kiểm lại.
- **Publish-Pack:** ghi đường dẫn bản dựng bằng chữ, không bằng liên kết (file không có trong repo).

## Next
Owner bắt đầu video 02 bằng cách chọn hiện vật trong [danh sách S-1](../Research/S1_object-shortlist.md); trợ lý làm từ bước 1.
