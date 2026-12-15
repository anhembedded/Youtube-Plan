# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.2` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.0, Short 03 v1.0 (HG-1 bản gốc), v1.1 (chờ tái duyệt), D-219, D-220` · `LAST_VALIDATED: 2026-12-03 (v1.0)`
- **Ngày sửa:** 2026-12-15
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 REVISE (`QG-4` mở lại) · Đề xuất cấu trúc mới chờ tái duyệt định hướng và phản biện.

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

**Plot twists. Punchlines. English.** Tình huống hụt kèo kéo người xem vào. Cách hai người xử lý hụt kèo giữ người xem lại. Hai cụm tiếng Anh giúp họ nhận ra và diễn đạt một tình huống quen thuộc.

**Câu hỏi của cảnh:** Gemma đã ăn diện tới bước cuối thì Cap xin dời kèo. Cô sẽ phản ứng thế nào? Thay vì chỉ đòi bánh, Gemma biến đôi giày thành đơn vị bồi thường: mỗi chiếc đã xỏ tương ứng một croissant. Cap nghiêm túc ghi nhận một chiếc; Gemma lập tức xỏ nốt chiếc còn lại để nâng mức bồi thường. Cap bắt được trò và cập nhật lịch. Cú lật đến từ việc cả hai tự nguyện tham gia một logic vô lý nhưng đáng yêu.

| Phương án | Cơ chế kể | Quyết định |
| :--- | :--- | :--- |
| Ba nhịp v1.0 | Chuẩn bị, gặp sự cố, dời lịch và nhẹ nhõm. | Hai cụm dễ hiểu. Kết thúc ngay khi lịch mới hiện ra nên người đã biết hai cụm có ít lý do chờ cú chốt. |
| `I Put on Real Pants for This` trong bản gửi | Hài từ công sức ăn diện. Gemma mặc cả thêm bánh, sau đó đổi đồ ngủ. | Giữ nỗi bực rất đời thường. Cú đổi đồ ngủ dễ đọc, nhưng Cap chỉ đồng ý và phần thưởng nằm ngoài hành động của hai người. |
| Bánh thành mục chính thức trong lịch (v1.1) | Gemma làm quá công sức đi chơi. Cap bắt đúng trò và biến nó thành việc nhỏ cần xác nhận. Cô chốt lịch ngay rồi bỏ bước chuẩn bị cuối. | Có duyên nhưng chưa đủ bất ngờ. Đồng hồ, giày và lịch cùng kể câu chuyện. Cú chốt thuộc về cả hai người và đọc được qua hình. |
| **Một croissant cho mỗi chiếc giày** | Quy tắc hài đơn giản → Cap ghi nhận một chiếc → Gemma xỏ thêm chiếc thứ hai dù không còn đi đâu → Cap cập nhật hai bánh. | **Chọn v1.2.** Có escalation, visual misdirection, payoff và một khoảnh khắc có thể đứng độc lập như reaction meme. |

- **Phạm vi:** một tình huống giữa hai người bạn, tối thứ Sáu trước giờ hẹn, dời sang thứ Bảy 10 giờ. Không chuyển cảnh sang ngày hôm sau. Giữ tiêu đề đã khóa của [Short 03](03_DIRECTOR_BLUEPRINT.md) làm lời hứa hiện hành để đối chiếu.
- **Upstream:** [01 Editorial Direction](../01_EDITORIAL_DIRECTION.md) giữ AX-6 và khả năng hiểu A2–B1 qua trải nghiệm. [02 Source Dossier](../02_SOURCE_DOSSIER.md) giữ chứng cứ ngôn ngữ. [Short 03](03_DIRECTOR_BLUEPRINT.md) đã duyệt bản mở 17:55, sự cố công việc, lịch thứ Bảy và kết nhẹ nhõm. Phương án này thay cách mở qua chi tiết đôi giày, điểm kết, cơ chế liên lạc (thông báo cuộc gọi video đến lúc 17:55) và lựa chọn plate. Phạm vi này đã được đưa vào Short 03 v1.1, chờ tái duyệt HG-1. Bản này là đề xuất, chưa mở việc viết hoặc dựng theo phương án mới.
- **Giọng nhân vật:** đọc [Gemma](../../../Channel/characters/gemma/profile.json), [Cap](../../../Channel/characters/cap/profile.json) và [Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md). Gemma phản ứng nhanh, dùng cử chỉ rộng và tự tìm cách biến thất vọng thành trò vui. Cap xử lý lịch trước, đáp bằng hành động cụ thể và giữ deadpan. Chất hài đến từ việc hai người bắt được ý nhau như bạn bè.
- **Cách học:** `CK-03` *Something came up* gắn với việc bất ngờ phát sinh ở chỗ làm. `CK-04` *Can we take a rain check?* gắn với một lời đề nghị hẹn lại thực sự. Natural English, Show Don't Explain, zero Vietnamese narration. Cảnh tự khép lại theo AX-6.

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :--- | :--- | :--- |
| `SEQ-S1` | `0:00 - 0:14 (14s)` | Gemma sắp bước ra cửa, Cap gặp sự cố công việc và đề nghị giờ hẹn mới. | Một chiếc giày đã xỏ, chiếc còn lại trên tay. Thông báo cuộc gọi video của Cap đến lúc 17:55. CK-03 đi cùng sự cố; CK-04 đi cùng lịch thứ Sáu → thứ Bảy. |
| `SEQ-S2` | `0:14 - 0:28 (14s)` | Gemma biến hụt kèo thành màn thương lượng theo số giày đã xỏ. Cap xác nhận một bánh, Gemma bất ngờ xỏ nốt chiếc còn lại; Cap cập nhật thành hai. | Cả hai nhìn thấy nhau qua cuộc gọi. Lịch giữ nguyên Sat 10AM; biểu tượng bánh từ một thành hai. Chốt bằng reaction đắc ý của Gemma và deadpan của Cap. |

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
| Beat # | Phân đoạn | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng & Fuel | Điểm neo Thị giác (`Visual Anchor`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`BS01`** | `SEQ-S1` | `0:00 - 0:03 (3s)` `VO=N/A` | Cold open ngay tại bước cuối: Gemma ăn diện, một chân đã xỏ giày, chiếc còn lại trên tay. Đồng hồ 17:55. Thông báo cuộc gọi video tới, cô khựng lại giữa tư thế tự tin. | Relatable hook: chuẩn bị gần xong thì có chuyện. Tạo một hình ảnh cụ thể thay cho lời giới thiệu. | MỞ — chuyện gì xảy ra đúng lúc sắp ra cửa? | Chi tiết hư cấu nội bộ. | Cửa, một giày đã xỏ, một giày trên tay, điện thoại. Master 9:16 mới. |
| **`BS02`** | `SEQ-S1` | `0:03 - 0:08 (5s)` `VO[en; non_vo=1s; available=4s; rate=125 wpm; basis=effective; capacity=8w; draft=7w]` | Việc gấp hiện trên màn hình công việc của Cap. Anh dừng chuẩn bị rời đi, báo sự cố qua CK-03 trong cuộc gọi video ngắn; Gemma và Cap có thể nhìn thấy nhau. Thái độ chân thành, vừa đủ để hiểu vì sao tối nay vỡ kèo. | Hiểu lý do qua hành động. Tương phản nhịp cuống nhẹ của Gemma với cách xử lý gọn của Cap. | ĐÓNG nguyên nhân. MỞ câu hỏi có hẹn lại không. | `F-03` cho nghĩa. Sự cố cụ thể là tình huống hư cấu. | Khung gọi video thiết lập giao tiếp hai chiều; Cap phải ở lại với việc đang dang dở. `VA-02` là ứng viên nếu giữ được cue trong 9:16. |
| **`BS03`** | `SEQ-S1` | `0:08 - 0:14 (6s)` `VO[en; non_vo=1s; available=5s; rate=125 wpm; basis=effective; capacity=10w; draft=9w]` | Cap dùng CK-04 và đưa thời điểm thay thế thứ Bảy 10 giờ. Cùng một lịch chuyển từ thứ Sáu sang thứ Bảy. Gemma hiểu đề nghị; giữ phản ứng hụt hẫng ngắn và chiếc giày trên tay, chưa vội đồng ý. | Người xem hiểu dời hẹn và chờ xem cô sẽ chấp nhận ra sao. | TIẾN TRIỂN — lịch mới được đề nghị, lời nhận còn mở. | `F-01`, `I-01` trong phạm vi bạn bè và hẹn lại thật, `SF-02`. | Hai mốc lịch trực quan. Graphic lịch dự kiến mới, chưa cấp VA-ID. |
| **`BS04`** | `SEQ-S2` | `0:14 - 0:21 (7s)` `VO[en; non_vo=2s; available=5s; rate=125 wpm; basis=effective; capacity=10w; draft=9w]` | Gemma lấy công sức ăn diện làm lý do thương lượng, đặt quy tắc một croissant cho mỗi chiếc giày đã xỏ. Cô cho Cap thấy chiếc đang mang bằng camera. Cap không tranh cãi, nghiêm túc thêm đúng một biểu tượng croissant vào lịch. | Relatable humor chuyển thành trò mặc cả phi lý; deadpan tạo tương phản. Thiết lập quy tắc đủ rõ trước cú lật. | MỞ — liệu Gemma có chịu chốt mức bồi thường này không? | Chi tiết hư cấu nội bộ. | Một giày đã xỏ, chiếc thứ hai vẫn chưa xỏ; lịch Sat 10AM + một croissant. Reaction plate mới. |
| **`BS05`** | `SEQ-S2` | `0:21 - 0:28 (7s)` `VO=N/A` | Gemma nhìn chiếc giày còn lại và nảy ra ý. Hard cut: cả hai chiếc đã được xỏ; cô cho Cap thấy bằng vẻ mặt đắc ý, dù kèo tối nay đã hủy. Cap giữ vẻ nghiêm túc, cập nhật lịch từ một thành hai croissant, không đổi giờ. Gemma chấp nhận lời mời; kết trên phản ứng chiến thắng nhỏ của cô. | Visual punchline: xỏ thêm giày chỉ để kiếm thêm bánh. Cap bắt trò bằng hành động; cả hai giữ thiện cảm. Reaction cuối có thể đứng độc lập như meme. | ĐÓNG — hẹn lại đã chốt, quy tắc giày được trả payoff, không nợ tập dài. | Chi tiết hư cấu nội bộ. | Hai giày đã xỏ → lịch Sat 10AM + hai croissant → reaction cuối. Dự trù 2s cho reveal, 2s cho cập nhật, 3s cho xác nhận và reaction. Plate mới. |

**Timing và VO.** `28s` ở `1080×1920 @ 24 fps` tương ứng 672 frame. `non_vo=14s`, `available=14s`. `125 wpm` kế thừa từ `Short 04 v1.0` trong Git, là tốc độ hiệu dụng dự toán. Sàn năng lực theo beat: 0/8/10/10/0 từ, tổng 28. Dự toán: 0/7/9/9/0, tổng 25. Tầng 5 kiểm câu tự nhiên và số từ; Tầng 5b kiểm take thực tế. Không tăng tốc giọng để nhét câu đùa. BS05 giữ 7 giây không thoại; nếu bản thử khó đọc, giảm số insert trước khi rút ngắn reaction. Không chèn CTA vào khoảng này.

**Ràng buộc chuyển giao.** Cinematic comic theo [ZUP-01](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md). Dùng static cuts, pose có chủ ý, reaction và sound timing. Sticker lịch có chức năng kể chuyện, tiếng rung và khoảng lặng làm rõ chuyển trạng thái. Đọc đồng hồ, trạng thái một/hai giày, góc nhìn camera cuộc gọi, mốc lịch, số bánh và lời xác nhận trong khung 9:16. Tạo master mới nếu plate cũ đòi hy sinh biểu cảm hoặc tỷ lệ. Giữ continuity phục trang và sao má của Gemma. Không dùng skeletal animation. `VA-04` còn phải khóa đúng tệp dùng cho Short trước HG-2 theo [báo cáo phản biện](07_REVIEW_REPORT.md). Dùng giữ hình trong animatic nếu âm thanh chưa được khóa. Không đổi voice block đã khóa; không dùng laugh track hoặc SFX meme mặc định để ép tiếng cười. Cho phép comic accent nhẹ nếu hỗ trợ nhịp. Không dùng caption giải thích punchline; ưu tiên hình kể.

**Meme & Channel Attraction.** Mục tiêu là khoảnh khắc Gemma tận dụng chính quy tắc của mình, với Cap nghiêm túc hợp tác: một reaction có thể hiểu và chia sẻ mà không cần biết bài học. Cho phép internet humor, cách nói đại chúng và comic timing nếu tự nhiên, dễ tiếp nhận với A2–B1; không bắt buộc nhắc meme đang thịnh hành. Không biến nhân vật thành giáo viên hoặc cặp tình nhân. Short phải tự kết thúc. Cầu nối sang kênh/tập dài thuộc Publish Pack: nếu có tập dài đã xuất bản phù hợp, dùng Related Video; không dùng cliffhanger giả, CTA chen vào cú chốt hoặc hứa điều chưa có. Kiểm chứng bằng phản ứng khán giả thử, không tuyên bố khả năng viral trước dữ liệu.

## 3. Kiểm tra tiến triển & cổng QG-4

| Tiêu chí | Kết quả ở lượt sửa này |
| :--- | :--- |
| `QG4-CRIT-1` · Mạch, lời hứa và payoff | Đã map câu chuyện từ cú hụt kèo đến nhận lời. Cú chốt mới chờ tái duyệt ở Short 03. |
| `QG4-CRIT-2` · Schema, timing và VO | Đủ 8 cột, 5 beat nối kín trong 28 giây. Số học là dự toán, chiều dài take chưa đo. |
| `QG4-CRIT-3` · Nguồn và điểm neo | Giữ `F-01`, `F-03`, `I-01`, `SF-02` theo v1.1; đã đối chiếu với 02 Source Dossier v1.0. Chi tiết giày, bánh và trò thương lượng là hư cấu nội bộ. Plate mới chưa nhận VA-ID hoặc chứng nhận sẵn sàng. |
| `QG4-CRIT-4` · Blueprint và ngữ cảnh | `BS02` có lý do lịch đổi. `BS03` và `BS05` cho thấy lời hẹn lại thật. Khác biệt về hook, cơ chế liên lạc, payoff và plate được chuyển về HG-1 đúng phạm vi Short. |
| `QG4-CRIT-5` · Phân tầng | Beat Sheet mô tả hành động, mục đích, thời lượng và cue. Lời thoại đầy đủ thuộc Tầng 5, shot list thuộc Tầng 6. |
| `QG4-CRIT-6` · Phương án và phụ thuộc | Đã so bốn hướng. Còn tái duyệt blueprint, phản biện kiến trúc và khóa tài sản âm thanh đúng tầng. |

### Entertainment & Character Gate trong QG-4

Đây là tiêu chí thực thi của QG-4 cho AMN-15 theo [rule biên tập](../../../rules/01_EDITORIAL_RULES.md). Dùng các mốc sau khi phản biện kiến trúc, rồi xác minh lại khi có script/animatic.

| Câu hỏi | Bằng chứng cần có | Khi cần REVISE |
| :--- | :--- | :--- |
| Có lý do dừng lại và xem hết dù biết hai cụm chưa? | 0–3 giây đọc được ý định ra ngoài và sự gián đoạn. Khi bỏ thông tin học, người xem vẫn có lý do chờ cách hai người chốt kèo. | Người xem chỉ chờ nghĩa từ hoặc tưởng tập kết thúc khi lịch mới hiện ra. |
| Hài có phát sinh từ đúng hai nhân vật không? | Gemma tự đặt quy tắc rồi tìm cách tận dụng nó; Cap bắt trò qua lịch, không cường điệu. Kiểm thử hoán đổi vai. | Câu đùa có thể gắn cho bất kỳ ai; Cap trở thành người gây khó chịu hoặc Gemma có vẻ đòi hỏi nghiêm túc. |
| Cú chốt có đọc được và khép mạch không? | Bản dọc không thoại ở BS05 phải đọc được một giày → hai giày, một bánh → hai bánh, lịch giữ nguyên và Gemma nhận lời. Lượt có tiếng cho A2–B1 hiểu hai chunk và quy tắc trò đùa. | Cần giải thích punchline; số bánh hoặc giờ khó đọc; câu chuyện cần tập dài mới hiểu. |
| Có khoảnh khắc đáng nhớ/chia sẻ không? | Người xem thử có thể kể lại trò một bánh mỗi giày và chọn được reaction frame đáng nhớ; kiểm tra họ hiểu đây là trò đùa giữa bạn bè. | Chỉ thấy dễ thương chung chung, không nhớ khoảnh khắc cụ thể, hoặc hiểu nhầm thành đòi bồi thường thật. |
| Có lý do muốn xem thêm The Corner Stories không? | Người xem thử nhận ra sự tương phản Gemma–Cap, muốn biết các nhân vật sẽ xử lý tình huống khác ra sao. Video có payoff đầy đủ và không cần CTA để hoàn thành mạch. | Chỉ nhớ hai cụm từ, không nhớ nhân vật; phải chèn CTA hoặc bỏ kết để buộc xem tiếp. |

**Kết luận:** 🟡 **REVISE (`QG-4`)**. Short 03 v1.1 đang trình lại trong phạm vi hook, cuộc gọi video, quy tắc hài, payoff và hướng tạo plate. Sau HG-1 đúng phạm vi, phản biện QG-4 bằng tiêu chí ở trên. Kết quả của v1.0 là hồ sơ lịch sử.

### Tài liệu cần đồng bộ sau duyệt

- [Short 03 Blueprint](03_DIRECTOR_BLUEPRINT.md), rồi [05 Script](en/05_SCRIPT.md) và [05b Voice Production](en/05b_VOICE_PRODUCTION.md). Chuyển năm beat, giữ hai cụm, thử lời thoại nói tự nhiên và cue deadpan.
- [06 Storyboard](06_VISUAL_STORYBOARD.md) và [06b Audio Design](06b_AUDIO_DESIGN.md). Kiểm crop dọc, continuity một/hai giày và góc nhìn cuộc gọi, một/hai croissant, độ đọc lịch, hold và nguồn SFX.
- [07 Review](07_REVIEW_REPORT.md), [08 Final QC](en/08_FINAL_QC.md) và [Publish Pack](en/publish/Publish-Pack.md). Duyệt đúng revision, giữ kết trọn vẹn. Cầu nối vào tập dài thuộc gói đăng, sau khi đã có tập đích. Kiểm thử nhận diện nhân vật và độ đọc punchline; xác minh Related Video có tập đích phù hợp trước khi cấu hình.
