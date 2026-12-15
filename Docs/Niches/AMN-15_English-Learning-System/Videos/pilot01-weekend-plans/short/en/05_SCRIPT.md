# 05 — Kịch bản Hoàn chỉnh (Short 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16`
- **Ngôn ngữ:** Tiếng Anh (English)
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language)
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-15
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.2` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, Short 03 v1.2 (HG-1 đã duyệt), Short 04 v1.3 (QG-4 PASS)` · `LAST_VALIDATED: 2026-12-15 (rà chữ, nguồn, parity và dự toán; đã đo take; chờ nghe duyệt)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) · Voice v1.2 đã được Owner nghe duyệt.

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ nguyên hai learning chunks, lý do công việc và đề nghị giờ mới. | 24 | — | 2026-12-15 | Bản v1.1 là baseline: đủ nghĩa, nhưng quy tắc croissant/giày được dựng để phục vụ punchline dễ đoán. |
| **Pass B: Narrative Craft & Niche Voice** | Thử ba hướng: mặc cả bồi thường, tự trào về việc ăn diện, đối đáp bắt bẻ chi tiết. | 27 | — | 2026-12-15 | Chọn đối đáp bắt bẻ chi tiết: Gemma nói quá, Cap hỏi đúng một chi tiết, Gemma đáp tỉnh. Cả hai đều chủ động tạo tiếng cười. |
| **Pass C: Editorial Refinement & Listening Experience** | Tối giản lời, gieo chi tiết hình từ đầu, trì hoãn reveal và giữ nhịp đối đáp. | 27 | 125 | 2026-12-15 | Giữ nguyên ba câu học; chốt bằng *Both feet?* và *Let's not get technical.*. Không thêm CTA hoặc lời giải thích sau punchline. Số học đã rà; nghe take và validator còn chờ. |

- **Concept:** *Let's Not Get Technical* — Gemma phóng đại mức độ mình đã sẵn sàng; Cap bắt được một chi tiết rất nhỏ; Gemma biết mình bị bắt bài nhưng vẫn giữ thể diện với vẻ tinh nghịch. Hai người là bạn, không có tín hiệu lãng mạn.
- **Tổng đơn vị lời:** 27 từ tiếng Anh, vector `6 6 3 6 2 4` ở `R01..R06`. Đếm contraction là một từ. Không có narration hoặc tiếng Việt trong video.
- **Thời lượng tính:** 12,96 giây lời ở 125 wpm hiệu dụng. Đề xuất 17 giây VO khả dụng và 11 giây không lời trong 28 giây. Capacity làm tròn xuống theo beat: `0/8/10/8/8 = 34` từ. Đây là dự toán mới, chưa phải ngân sách đã duyệt của Short 04 v1.2.
- **Sàng lọc lời nói:** `check_narration.py` xác nhận vector `6 6 3 6 2 4`, 9 PASS và 2 REVIEW. NR-2 báo hai câu đáp ngắn R05–R06. NR-7 báo ba câu hỏi của Cap ở R02, R03 và R05. Giữ ba chức năng hỏi dời lịch, hỏi giờ và bắt bẻ. Nghe take để rà nhịp và độ lên giọng.
- **Mở đầu:** BS01 dùng tương phản giữa vẻ ngoài chuẩn bị rất kỹ và một chi tiết đời thường còn dang dở. Hình cần thú vị ngay khi tắt tiếng; không cần tiếng cười thu sẵn, meme ngoại lai hoặc giải thích bằng caption.
- **Canon:** [Gemma](../../../../Channel/characters/gemma/profile.json), [Cap](../../../../Channel/characters/cap/profile.json), [Character Bible](../../../../Channel/Zodiac-Universe_Character-Bible.md). Đối chiếu lại trước khi khóa diễn xuất.
- **Phạm vi tái duyệt:** bỏ croissant và quy tắc mỗi giày một bánh; giữ bối cảnh thứ Sáu 17:55, cuộc gọi, sự cố công việc, hẹn thứ Bảy 10 giờ, chi tiết một giày và tổng thời lượng 28 giây. Đổi payoff, cue camera và VO BS05; cập nhật Short 03/04, tái duyệt HG-1/QG-4 đúng phạm vi trước khi khóa 05/05b.

## 2. Kịch bản Chi tiết

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
### SEQ-S1 · Hụt kèo và đề nghị hẹn lại

#### Beat `BS01` (`0:00 - 0:03`)
- **Cue hình:** 17:55. Gemma ở cửa, outfit được chăm chút kỹ, tạo dáng tự tin như sắp bước vào một tối tuyệt vời. Khung hình cho thấy một chiếc giày đã mang và chiếc còn lại trong tay, không nhấn mạnh bằng mũi tên hay chữ. Điện thoại rung, biểu cảm chuyển từ tự tin sang ngờ vực. Cắt gọn vào cuộc gọi của Cap.
- **Lời:** Không thoại.
- **Nhịp:** `non_vo=3s; available=0s; capacity=0w; draft=0w`.

#### Beat `BS02` (`0:03 - 0:08`)
- **Cue hình:** Qua video call, Cap vẫn ở bàn làm việc; màn hình và hành động của anh đủ cho thấy có việc phát sinh. Cap xin lỗi thật lòng, không diễn như một người cố tình bùng kèo. Gemma nghe với vẻ thất vọng nhẹ.
- **`R01` · Cap:** Sorry, something came up at work. `[F-03]`
- **Nhịp:** `non_vo=1s; available=4s; rate=125wpm; capacity=8w; draft=6w`.

#### Beat `BS03` (`0:08 - 0:14`)
- **Cue hình:** Cap đề nghị hẹn lại. Lịch chuyển từ Friday sang Saturday 10 AM; giờ mới là đề nghị, chưa có dấu xác nhận. Gemma đã dịch người tới ngưỡng cửa nhưng chưa đi; chiếc giày thứ hai vẫn trong tay. Cô nhìn bộ đồ rồi nhìn Cap, như sắp nói điều gì đó.
- **`R02` · Cap:** Can we take a rain check? `[F-01, I-01]`
- **`R03` · Cap:** Tomorrow at ten? `[SF-02]`
- **Nhịp:** `non_vo=1s; available=5s; rate=125wpm; capacity=10w; draft=9w`.

### SEQ-S2 · Một lời nói quá, một câu bắt bài

#### Beat `BS04` (`0:14 - 0:21`)
- **Cue hình:** Gemma làm bộ rất bất bình vì đã mất công ăn diện. Medium close-up ưu tiên mặt và vai; cô cố làm cho sự hy sinh của mình nghe lớn hơn thực tế. Trong lúc nói, Gemma hạ góc điện thoại để khoe outfit/chiếc giày; Cap có thể nhìn thấy chân cô qua video call. Chưa cắt sang toàn cảnh ngưỡng cửa. Cap liếc xuống màn hình, nhận ra chi tiết mâu thuẫn. Dừng một nhịp trước khi đáp.
- **`R04` · Gemma:** I was already out the door!
- **Nhịp:** `non_vo=3s; available=4s; rate=125wpm; capacity=8w; draft=6w`.
- **Delivery:** Bất bình giả vờ, hơi cường điệu nhưng vẫn như nói chuyện với bạn. Không la hét hoặc kéo chữ để ép tiếng cười.

#### Beat `BS05` (`0:21 - 0:28`)
- **Cue hình:** Cap hỏi ngắn, bình thản. Hard cut sang wide reveal: một chân Gemma đã đặt qua ngưỡng cửa, chân còn lại ở trong nhà, chưa mang giày. Giữ continuity chân và chiếc giày ở tay. Gemma liếc xuống, nhận ra mình bị bắt bài, rồi ngẩng lên với vẻ mặt tỉnh như không. Cô đáp, rút chân vào nhà bằng một static cut; cười nhẹ và chạm xác nhận lời hẹn Saturday 10 AM. Kết bằng biểu cảm tự tin giả của Gemma, không thêm một câu giải thích hoặc màn học từ vựng.
- **`R05` · Cap:** Both feet?
- **`R06` · Gemma:** Let's not get technical.
- **Nhịp:** `non_vo=3s; available=4s; rate=125wpm; capacity=8w; draft=6w`. Dự kiến phân bổ phần không lời cho reveal, reaction và xác nhận lịch; khóa thời điểm chính xác sau voice take.
- **Delivery:** Cap hỏi như đang kiểm tra một chi tiết thực tế, không chế giễu; Gemma đáp nhanh, tỉnh, với ý thức rõ mình vừa bị bắt bài. Không laugh track. Không nhấn nhạc quá mức trước punchline.

**Ghi chú triển khai:** Đây là bản chữ và cue kể chuyện, không phải shot list. Được phép dùng static cuts, reaction punch-in, split-screen cuộc gọi, sticker lịch, khoảng lặng và hard cut; không dùng skeletal animation. Không thay đổi cấu hình voice Jessica/Mark đã duyệt. Tạo plate mới nếu hình cũ không đáp ứng acting, camera logic hoặc crop 9:16. Không hy sinh chất lượng để tận dụng asset. Tầng 6 xác minh camera của Cap thực sự thấy chân Gemma, còn khán giả chưa nhìn rõ chi tiết qua ngưỡng cửa cho tới reveal. Nếu không thể dàn cảnh rõ, revise cue trước khi sản xuất.

## 2b. Kiểm toán Giả định Khán giả

| Mã | Beat hoặc cue | Kết quả và việc chuyển giao |
| :--- | :--- | :--- |
| AA-01, AA-02, AA-03, AA-04 | BS01–03 | Cửa, outfit, 17:55, cuộc gọi, việc gấp và lịch mới tạo ngữ cảnh độc lập. Không cần biết nhân vật trước. Kiểm mobile/animatic tắt tiếng. |
| AA-05, AA-06, AA-07, AA-08 | BS02–05 | Công việc dẫn tới dời hẹn; lịch giải nghĩa CK-04. Hành động ở ngưỡng cửa giúp hiểu trò bắt bẻ và câu R06. Không yêu cầu người học thuộc slang hoặc meme có trước. |
| AA-09, AA-10, AA-11, AA-12 | BS01–05 | Cùng cuộc gọi; giày và cửa là visual callback. Cap xin lỗi chân thành; Gemma phản ứng vui, không gây hấn. Lịch thứ Bảy làm rõ *tomorrow*. Dấu xác nhận cuối thể hiện hai bên đồng ý. |
| AA-13, AA-14, AA-15, AA-16, AA-17, AA-18, AA-19, AA-20 | Toàn tập | N/A với tình huống hư cấu, không có hiện vật, dữ liệu lịch sử, số đo, phát biểu phủ định theo khảo sát hoặc hướng địa lý. |
| AA-21 | R01–R06 | Hội thoại trực tiếp, câu ngắn và có lượt phản hồi rõ. R06 là cụm đùa bổ trợ, có thể khó hơn hai chunk mục tiêu; cần kiểm khả năng hiểu qua hình, không thêm lời giảng. |
| AA-22, AA-23 | R01–R06 | Đã so khớp nguyên văn sáu câu với 05b v1.2. Chuyển vector `6 6 3 6 2 4`, cửa sổ VO mới và ý định diễn; đo take thực tế trước PASS. |
| AA-24 | BS05 | Không có catalog ID hay End Screen 16:9. Giữ punchline sạch CTA. Dẫn sang tập dài bằng gói đăng nếu có đích hợp lệ; Short tự khép lại theo AX-6. |

## 2c. Đọc trơn, đọc diễn và tám chiều nghệ thuật

Rà ở cấp văn bản. Chưa nghe take Jessica/Mark, chưa xem animatic; không tuyên bố hiệu quả retention, khả năng gây cười hoặc nghe hiểu đã được xác nhận.

| Chiều | Quan sát |
| :--- | :--- |
| Narrative Connectivity | Hụt kèo → xin dời hẹn → Gemma nói quá → Cap phát hiện mâu thuẫn → Gemma tự trào và xác nhận lịch. |
| Natural Spoken Language | R01–03 là tiếng Anh giao tiếp tự nhiên. R04 là cách nói quen thuộc; R05 rút gọn hợp ngữ cảnh; R06 là lời né tránh hóm hỉnh có hình hỗ trợ. |
| Narrator Personality | Không có người dẫn. Gemma giàu năng lượng, thích nói quá để đùa; Cap điềm tĩnh, tinh ý và biết bắt bài. Không biến Cap thành người chỉ đồng ý với Gemma. |
| Emotional Range | Hào hứng → hụt hẫng → bất bình giả vờ → bị bắt bài → tự trào vui vẻ. Giữ thiện chí và tình bạn. |
| Entertainment Value | Quan sát đời thường: bị hủy kèo khi đã chuẩn bị. Sự hài hước hình ảnh xuất hiện từ đầu; đối đáp cuối làm mới tình huống. Khán giả biết hai chunk vẫn có lý do theo dõi. Đây là giả thuyết biên tập cần thử. |
| Humor & Wit Opportunities | Relatable humor, hyper-specific detail, dry wit, playful banter, visual irony, reaction meme. Không ép meme thịnh hành; cho phép caption/meme đại chúng ở các tập khác khi đúng ngữ cảnh và không phá độ hiểu. |
| Setup / Payoff / Callback | Chiếc giày thiếu ở BS01 trở thành vật chứng ở BS05. Cap biến câu nói quá thành câu hỏi theo nghĩa đen, Gemma né bằng một câu deadpan. Lịch mới được xác nhận. |
| Performability | Draft `6/9/6/6` từ ở bốn beat có thoại. Dự toán từng beat đều trong capacity. Tầng 5b kiểm giao lượt R04–R06 và khoảng lặng trước câu chốt; không đọc như bài học hoặc nhấn trọng âm nhân tạo. |

### Entertainment & Character Check — Creative Revision

| Kiểm tra | Bằng chứng ở bản chữ | Cần xác minh |
| :--- | :--- | :--- |
| Hook / stopping power | Outfit chỉn chu đối lập một chiếc giày; cuộc gọi cắt ngang. | Trong 0–3s, hình có đủ rõ và thú vị trên mobile không? Nếu chỉ là thông báo cuộc gọi, revise visual hook. |
| Wit / character agency | Gemma khởi xướng lời nói quá; Cap tự phát hiện chi tiết; Gemma đối đáp. | Diễn xuất có tinh nghịch, không lạnh lùng khó chịu hoặc quá lố? |
| Surprise / payoff | Wide reveal xác nhận điều Cap vừa hỏi; câu đáp chuyển thua lý thành trò vui. | Reveal có bị lộ quá sớm? Người xem hiểu Cap thấy chi tiết qua camera? |
| Meme / sharing | R06 và biểu cảm Gemma có thể đứng độc lập như reaction trước khi bị bắt bẻ. | Thử clip ngắn/reaction frame không giải thích; không xem tiềm năng meme là số liệu đã đo. |
| Channel pull | Tương tác riêng của cặp bạn bè tạo lý do gặp lại họ. | Hỏi người xem thử có muốn xem câu chuyện khác của nhân vật không, tách khỏi câu hỏi học từ. |
| Learning | CK-03 và CK-04 nguyên văn, có cue công việc và lịch. | Người học A2–B1 hiểu việc phát sinh, hẹn lại thật và ý đùa cơ bản không cần tiếng Việt. |

**Nguyên tắc:** *Plot twists. Punchlines. English.* Giải trí thu hút, nhân vật giữ chân, tiếng Anh tạo giá trị dài hạn. Không cần gượng ép câu catchphrase hoặc meme ở mọi tập; cho phép hài quan sát, lời nói đại chúng, running gag, reaction và đối đáp dí dỏm phát triển tự nhiên qua series. Không chèn CTA vào ngay sau punchline.

## 3. QG-5

| Tiêu chí | Trạng thái |
| :--- | :--- |
| QG5-CRIT-1, QG5-CRIT-3, QG5-CRIT-4, QG5-CRIT-6, QG5-CRIT-8 | Đã rà chữ; đã đối chiếu hai cụm và mã nguồn với dossier. Payoff và cue mới đã được đối chiếu với Short 03 v1.2 và Short 04 v1.3. |
| QG5-CRIT-2, QG5-CRIT-5, QG5-CRIT-7 | Đã tính số từ và thời lượng dự toán; đã chạy sàng lọc lời và so 05b, đã đo sáu take, tổng 9,28 giây, vừa cửa sổ từng beat. |
| QG5-CRIT-9, QG5-CRIT-10, QG5-CRIT-11 | Đã rà chữ và tám chiều; Owner đã nghe duyệt. Tầng 6/7 kiểm chất hài và nghe hiểu khi ghép hình. |

**Kết luận:** QG-5 🟢 PASS ngày 2026-12-15. Owner xác nhận “OK ngon ruif do” sau bản nghe thử 28 giây. Sáu take đã chốt cho Tầng 6. Camera, reveal và khả năng đọc khi ghép hình được kiểm ở QG-6/7.

**Chuyển giao:** Short 03 v1.2, Short 04 v1.3 và 05b đã đồng bộ đề xuất. Theo phạm vi đã duyệt, cập nhật 06 Visual Storyboard, 06b Audio Design, 07 Review, 08 Final QC và Publish Pack theo revision đã duyệt. Không tự động đổi Human Gate hoặc cấu hình giọng. Không coi bản croissant đã duyệt trước đây là sai canon; đây là đề xuất creative replacement.
