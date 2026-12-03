# 04 — Cấu trúc Chuyện kể (Story Architecture)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile B: Long 16:9`
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày lập / revise:** 2026-12-03
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0 + Addendum 2026-12-03 (HG-1 PASS)` · `LAST_VALIDATED: 2026-12-03`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟢 PASS (`QG-4` — Owner duyệt `2026-12-03`: *"duyet"* cho `3` điểm mở của `v1.1`)

> **Phạm vi revise:** Giữ chủ đề, hai nhân vật, hai giọng đã duyệt, năm learning targets, định hướng A2→B1, năm chức năng học tập và yêu cầu Foley SFX CC0. Thay đổi triển khai câu chuyện, thời lượng dự kiến và phương án hình ảnh. Không tự xác nhận rằng các thay đổi này đã được HG-1 duyệt. Các mã bằng chứng, asset và tiêu chí nội bộ được kế thừa từ v1.0; chưa đối chiếu trực tiếp với hồ sơ nguồn 01–03, SL-04, SRC-554, BP, DS, CH hoặc bộ tiêu chí QG-4 đầy đủ.

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

### 1.1. Ý đồ biên tập (Editorial Intent)

- **Premise:** Gemma chuẩn bị cho một tối thứ Sáu đáng nhớ. Cap bất ngờ phải dời hẹn vì công việc. Một tối tưởng như bị lãng phí lại trở thành trải nghiệm dễ chịu; ngày hôm sau, một kế hoạch khác tiếp tục gặp trục trặc, nhưng lần này hai người chủ động tìm điều thú vị trong những gì đang có.
- **Story question:** Khi cả hai kế hoạch cuối tuần lần lượt không thành, Gemma và Cap sẽ cứu vãn cuối tuần bằng cách nào?
- **Human Conflict:** Khoảng cách giữa kỳ vọng và thực tế; giữa mong muốn kiểm soát một trải nghiệm với khả năng tận hưởng những gì chưa dự tính. Không biến sự cố công việc thành lỗi đạo đức của Cap, không đẩy tình bạn thành xung đột tình cảm thiếu căn cứ.
- **Transformation:** Gemma đi từ thất vọng vì mất buổi tối đã tưởng tượng đến chủ động chấp nhận một kế hoạch mở; Cap đi từ giải quyết sự cố và mặc định mọi thứ cần được sắp xếp đến tự nguyện tham gia một trải nghiệm ngoài lịch trình. Sự thay đổi nhỏ, thể hiện qua lựa chọn cuối truyện, không qua lời giảng.
- **Character chemistry:** Gemma giàu năng lượng, có thể lên kế hoạch rất chi tiết vì quá hào hứng với trải nghiệm sáng tạo. Cap là người thích chuẩn bị nhưng có khả năng ứng biến thực tế. Đảo vai nhẹ trong tình huống cụ thể, không đảo ngược tính cách canon.
- **Tone:** Urban slice-of-life sitcom; dí dỏm, ấm áp, tự nhiên. Hài đến từ sự tương phản hình ảnh, chi tiết đời thường, khoảng lặng và phản ứng của nhân vật. Không cần cường điệu mọi beat.
- **North Star:** Come for the story. Stay for the characters. Leave with better English.

### 1.2. So sánh phương án

| Phương án | Lợi thế | Hạn chế | Quyết định đề xuất |
|---|---|---|---|
| A — Tuyến tính giải quyết lịch hẹn (v1.0) | Ngữ cảnh dễ hiểu; dễ đưa năm cụm vào hội thoại | 75s đầu dành cho một lần dời hẹn; transformation mờ; dễ lặp cụm máy móc | Không chọn làm cấu trúc chính |
| B — Kỳ vọng → vỡ kế hoạch → trải nghiệm ngoài dự tính → callback | Có hai bước ngoặt, visual comedy, lựa chọn và kết thúc nhân vật; giữ đủ learning targets | Cần thêm một số bối cảnh/phân cảnh ngoài quán; phải kiểm soát tải từ vựng và asset | **Chọn đề xuất cho v1.1** |
| C — Mở bằng kết quả rồi hồi tưởng toàn bộ | Có thể tạo tò mò mạnh | Dễ làm rối quan hệ thời gian và nguyên nhân–kết quả ở pilot A2→B1 | Để dành cho tập khác |

### 1.3. Sequence Map

- **Cấu trúc đề xuất:** Ba hồi tuyến tính và một callback kết truyện, sau đó là pha tương tác riêng. Tối thứ Sáu 17:55 → đêm thứ Sáu → sáng thứ Bảy 10:00 → chiều thứ Bảy. Không phải toàn bộ thời gian diễn ra trong thời gian thực.
- **Thời lượng mục tiêu:** `~220s` (`3m40s`), gồm `185s` truyện và `35s` tương tác. Là ngân sách dựng thử, không phải thời lượng tối thiểu hay giới hạn cứng.
- **Dấu ấn:** Expectation vs. Reality, visual gag, role reversal nhẹ, discovery montage, comedy callback; tách nhịp nghe–nhìn (`DS-5` theo v1.0); không dùng lời dẫn Việt giải thích.
- **Silence Map đề xuất:** `0.6s` sau thông báo dời hẹn; `1.0s` deadpan khi Cap nhìn lịch trình quá chi tiết; `6–8s` cửa sổ trả lời ở POV Transfer (baseline dựng thử `7s`). Các khoảng lặng điều khiển bằng timeline, không phó mặc voice tags.

| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
|---|---|---|---|
| `SEQ-01` — The Perfect Friday | `0:00–0:35 (35s)` | Gemma đã chuẩn bị đi chơi; sự cố công việc khiến Cap phải dời hẹn. Trải nghiệm và hiểu `CK-03`, `CK-04` qua sự cố và lịch mới. | Mở bằng tương phản kỳ vọng/sự cố; tin nhắn đến sớm; lịch Fri 6PM → Sat 10AM. Không có mưa trong lúc thiết lập nghĩa rain check. |
| `SEQ-02` — An Unexpectedly Good Night | `0:35–1:20 (45s)` | Một tối bị hủy kế hoạch vẫn có thể dễ chịu. Gắn `CK-01`, `CK-02` với kết quả ngoài dự tính và cảm giác thư thái. | Match cut diện đồ đi chơi → đồ ngủ, vẫn giữ kiểu tóc cầu kỳ; chuyển sang cuộc gặp sáng thứ Bảy tại The Corner Café, có hình ảnh tối hôm trước hỗ trợ lời kể. |
| `SEQ-03` — Another Perfect Plan? | `1:20–2:45 (85s)` | Một kế hoạch mới cũng gặp trục trặc. Hiểu `CK-05` qua việc quyết định linh hoạt dựa trên hoàn cảnh, không phải bỏ mặc mọi kế hoạch. | Lịch trình dài → Cap deadpan → triển lãm đóng cửa → phát hiện chợ nghệ thuật đường phố → cùng khám phá. |
| `SEQ-04` — The Callback | `2:45–3:05 (20s)` | Gemma chủ động dùng lại `CK-05` khi gặp lựa chọn mới; Cap hưởng ứng. Kết thúc có payoff bằng hành động và biểu cảm. | Đối chiếu motif lịch trình đầu hồi ba; kết bằng khung phố ấm áp, không narration rút bài học. |
| `PHASE-05` — Participate / Transfer | `3:05–3:40 (35s)` | Người xem thử dời một lời mời trong tình huống khác; mục tiêu chính `CK-04`, `CK-03` có thể là phần lý do tự nhiên. | Tách khỏi phần truyện bằng nhịp chuyển ngắn; Gemma giao tiếp POV bằng giọng Jessica; bàn làm việc bận rộn; chờ 7s, sau đó đáp mẫu. |

### 1.4. Learning Coverage & ràng buộc ngôn ngữ

| ID | Cụm đã duyệt | Neo nghĩa trong câu chuyện | Reinforcement / Transfer đề xuất |
|---|---|---|---|
| `CK-01` | *I ended up...* | Dự định ra ngoài nhưng thực tế ở nhà xem phim, ăn mì. Phải thể hiện rõ kết quả ngoài dự tính. | Có thể nhắc lại khi kể chuyện tình cờ đến chợ nghệ thuật, nếu thoại tự nhiên. |
| `CK-02` | *It was pretty chill.* | Trạng thái thư thái sau khi xem phim: tư thế, nét mặt, không khí, hành động. | Có thể tái xuất ở tập khác; không ép lặp tại B06. |
| `CK-03` | *Something came up.* | Sự cố laptop/công việc bất ngờ, trái với lịch đã hẹn. | POV cho phép dùng làm lời giải thích ngắn; không bắt buộc người xem phải tái hiện đúng cả hai cụm. |
| `CK-04` | *Can we take a rain check?* | Lời mời đang có → không thể tham gia lúc này → thiện chí dời dịp khác, lịch mới làm bằng chứng. | Mục tiêu Transfer chính. Tránh liên kết nghĩa với mưa theo nghĩa đen; không hàm ý cụm từ luôn yêu cầu chốt giờ cụ thể. |
| `CK-05` | *Let's play it by ear.* | Chưa khóa lịch trình, quan sát tình hình rồi quyết định; hành động tiếp theo minh chứng. | Callback cuối truyện: Gemma chủ động sử dụng trong một lựa chọn mới. |

**Năm chức năng học tập:** `Experience` (B01–B02), `Discover` (B02–B05), `Reinforce` (B06–B07, chọn lọc), `Participate` và `Transfer` (B08). Cùng một beat có thể phục vụ nhiều chức năng. Không tách thành năm bài giảng; không khẳng định mọi target đã được luyện chuyển giao hoặc ghi nhớ dài hạn. Nếu SL-04 quy định số lần lặp bắt buộc trong mỗi video, đưa khác biệt này về Owner/HG-1 xử lý trước khi khóa v1.1.

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

> Không viết full dialogue ở Layer 4. Các cụm `CK` chỉ là neo learning target, không phải kịch bản thoại. `VO` là ngân sách lời nói tiếng Anh, gồm lời nhân vật/voice-over tin nhắn nếu được duyệt; không mặc định dùng narrator. Các mốc `capacity` là số từ tối đa lý thuyết, làm tròn xuống, không phải quota cần lấp đầy.

| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp | Mã Bằng chứng & Fuel | Điểm neo Thị giác (`Visual Anchor`) |
|---|---|---|---|---|---|---|---|
| **`B01`** | `SEQ-01` | `0:00–0:12 (12s)` · `VO[en; non_vo=6s; available=6s; rate=125 wpm; basis=effective; capacity=12w; draft=6w]` | Gemma đã diện đồ, kiểm tra túi và đồng hồ 17:55; có thể thoáng thấy kỳ vọng về buổi tối. Tin nhắn đến ngay khi cô chuẩn bị ra cửa. Cắt đối lập sang Cap gặp lỗi công việc trên laptop. (`Experience`) | Hook bằng kỳ vọng đối lập thực tế; tạo tò mò về phản ứng của Gemma. | `N/A` | `F-03`, `SF-01` (kế thừa B01) | `VA-02` (`T5`, căn hộ & góc laptop); `VA-04` (chuông tin nhắn). Comic page hoặc cặp khung; cảnh tưởng tượng chỉ thêm nếu hữu ích. |
| **`B02`** | `SEQ-01` | `0:12–0:35 (23s)` · `VO[en; non_vo=5s; available=18s; rate=125 wpm; basis=effective; capacity=37w; draft=30w]` | Cap liên lạc, đưa ra lý do bất ngờ (`CK-03`) và đề nghị dời hẹn (`CK-04`). Gemma hụt hẫng nhưng hiểu thiện chí; cả hai xác nhận lịch Sat 10AM. Không kéo dài giải thích nguyên nhân kỹ thuật. (`Experience / Discover`) | Giảm hiểu nhầm giữa dời hẹn và từ chối; đồng cảm với hai người. | `N/A` | `F-01`, `F-03`, `I-01`, `SF-02` (kế thừa B02–B03) | `VA-02` (cận điện thoại/phản ứng, calendar overlay); `VA-04`. Dừng BGM 0.6s đúng điểm tin dời lịch xuất hiện, sau đó giữ nền nghe rõ. |
| **`B03`** | `SEQ-02` | `0:35–0:55 (20s)` · `VO[en; non_vo=12s; available=8s; rate=125 wpm; basis=effective; capacity=16w; draft=8w]` | Match cut Gemma diện đồ đi chơi → Gemma trong đồ ngủ, vẫn giữ búi tóc cầu kỳ và có thể còn một phụ kiện. Cô ăn mì, xem phim trong căn hộ khi trời mưa. Thất vọng ban đầu chuyển thành tiếng cười và thư giãn thực sự. | Visual punchline; tạo bằng chứng cảm xúc, mở đường cho lời kể ngày hôm sau. | `N/A` | `F-04`, `F-05`, `SF-01` (kế thừa B04) | `VA-02` (comic page expectation/reality hoặc 2–3 panel); `VA-04` (mưa, âm thanh đời thường). Không gắn mưa với cụm rain check. |
| **`B04`** | `SEQ-02` | `0:55–1:20 (25s)` · `VO[en; non_vo=5s; available=20s; rate=125 wpm; basis=effective; capacity=41w; draft=34w]` | Sáng Sat 10AM, Gemma và Cap gặp nhau tại The Corner Café. Cap quan tâm hỏi về tối qua; Gemma kể kết quả ngoài dự tính (`CK-01`) và cảm giác dễ chịu (`CK-02`), với một khung hồi tưởng ngắn nếu cần. Cap nhận ra cô không hề có một buổi tối tệ như anh tưởng. (`Discover`) | Hiểu sắc thái qua đối lập kế hoạch/kết quả và cảm xúc thật; tăng chemistry. | `N/A` | `F-04`, `F-05`, `SF-01` (kế thừa B04–B05; rà mapping) | `VA-02` (café two-shot, reaction, tái dùng panel B03); `VA-04` (café ambience). Không dùng hồi tưởng dày đặc khi đọc cụm mục tiêu. |
| **`B05`** | `SEQ-03` | `1:20–1:55 (35s)` · `VO[en; non_vo=7s; available=28s; rate=125 wpm; basis=effective; capacity=58w; draft=45w]` | Gemma háo hức cho Cap xem lịch trình đi chơi mới với nhiều hoạt động nối nhau, nổi bật là triển lãm nghệ thuật cô muốn đến. Cap nhìn danh sách, giữ 1.0s deadpan rồi đề xuất đừng quyết định hết mọi thứ từ đầu (`CK-05`). Gemma đồng ý thử, vẫn còn háo hức với triển lãm. (`Discover`) | Role reversal nhẹ; tò mò liệu kế hoạch lần này có thành; thiết lập nghĩa qua lời nói và lựa chọn cụ thể. | `N/A` | `F-02`, `F-06`, `SF-01` (kế thừa B05; rà mapping) | `VA-02` (lịch trình, reaction Cap, có thể dùng phóng đại đồ họa); `VA-04`. Không cần animate tay/điện thoại nếu insert đủ rõ. |
| **`B06`** | `SEQ-03` | `1:55–2:45 (50s)` · `VO[en; non_vo=20s; available=30s; rate=125 wpm; basis=effective; capacity=62w; draft=35w]` | Hai người tới nơi nhưng triển lãm đóng cửa. Gemma khựng lại, nhìn lịch trình; Cap không giảng giải. Họ nhận thấy một khu chợ nghệ thuật gần đó, tự quyết định ghé. Gemma thích thú với poster/đồ thủ công, Cap tham gia một trải nghiệm nhỏ ngoài dự tính. Có thể dùng lại `CK-01` nếu tự nhiên; không bắt buộc nhắc tất cả năm cụm. (`Reinforce`) | Bước ngoặt thứ hai; khám phá cùng nhân vật; chứng minh sự linh hoạt mang lại kết quả thực tế. | `N/A` | `F-01..F-05` là tập mã kế thừa B06, **chưa xác nhận từng mã hỗ trợ tình tiết mới** | `VA-02` (biển đóng cửa, wide shot chợ, montage, reaction); `VA-04` (phố/không khí chợ). Comic-first, không bắt buộc tách nền–nhân vật. |
| **`B07`** | `SEQ-04` | `2:45–3:05 (20s)` · `VO[en; non_vo=8s; available=12s; rate=125 wpm; basis=effective; capacity=25w; draft=15w]` | Khi đi ra khỏi chợ, Cap hỏi về hoạt động tiếp theo. Gemma nhìn lịch trình trên điện thoại rồi cất máy và chủ động dùng lại `CK-05`. Cap đồng ý, cả hai đi tiếp; một phản ứng nhỏ cho thấy Cap nhận ra sự thay đổi. Không lời kết luận đạo đức. (`Reinforce / Payoff`) | Callback, kết thúc thỏa mãn; sự thay đổi được thể hiện bằng hành động và lựa chọn. | `N/A` | `F-02`, `F-06`, `SF-01` là mapping ứng viên kế thừa; **cần xác minh** | `VA-02` (motif điện thoại, reaction nhẹ, full bleed phố); `VA-04`. Kết truyện hoàn chỉnh trước pha tương tác. |
| **`B08`** | `PHASE-05` | `3:05–3:40 (35s)` · `VO[en; non_vo=14s; available=21s; rate=120 wpm; basis=effective; capacity=42w; draft=30w]` | POV trong một không gian làm việc riêng biệt: Gemma rủ người xem ăn trưa, nhưng công việc bất ngờ trên bàn cần xử lý. Làm rõ người xem muốn đi vào dịp khác, không phải từ chối vì ghét lời mời. Không hiện câu mục tiêu trước khi người xem thử trả lời. Chờ baseline 7s rồi phát câu đáp mẫu bằng giọng Cap/Mark trong vai người trả lời minh họa; phân biệt rõ với lời mời của Gemma. Chấp nhận câu đáp tương đương về ý định giao tiếp. (`Participate / Transfer`) | Gợi nhớ chủ động và chuyển sang tình huống mới; tạo cảm giác tham gia câu chuyện. | `N/A` | `F-01..F-03`, `U-01` (kế thừa B07; rà mapping và phạm vi đo lường) | `VA-02` (POV, bàn bận việc, cue thời gian nhẹ); `VA-04` nếu cần. Không tạo nhân vật/giọng thứ ba; không giải nghĩa tiếng Việt. |

### 2.1. Word Budget & Timing Audit

| Phân đoạn | Tổng thời lượng | Non-VO | Cửa sổ lời nói | Capacity (floor) | Draft target |
|---|---:|---:|---:|---:|---:|
| `SEQ-01` | 35s | 11s | 24s | 49w | 36w |
| `SEQ-02` | 45s | 17s | 28s | 57w | 42w |
| `SEQ-03` | 85s | 27s | 58s | 120w | 80w |
| `SEQ-04` | 20s | 8s | 12s | 25w | 15w |
| `PHASE-05` | 35s | 14s | 21s | 42w | 30w |
| **Tổng** | **220s** | **77s** | **143s** | **293w** | **203w** |

- **Tốc độ tham chiếu:** 120–125 WPM trong các cửa sổ thoại, giữ giả định của v1.0; `SRC-554` cần được xác minh. Kiểm thử với giọng Jessica/Mark, từ vựng nền, độ rõ và khả năng hiểu thực tế A2→B1. Tốc độ nói không tự xác nhận trình độ CEFR.
- Với draft 203 từ theo tốc độ từng beat, ước tính khoảng 98s lời nói; còn khoảng 45s trong các cửa sổ thoại để bố trí ngắt nghỉ, diễn xuất, nghe phản hồi hoặc rút dựng. Không dùng khoảng dư để nhồi thêm target hoặc kéo dài vô cớ. `non_vo` là khoảng đã dành riêng cho hành động/không thoại, còn `available` là trần cửa sổ thoại, không phải thời lượng phát âm bắt buộc.
- Baseline 7s active recall đã nằm trong non-VO của B08. Đo bằng render và voice thực tế ở Layer 5–6; có thể điều chỉnh toàn bộ mốc nếu câu chuyện cần.

### 2.2. Silence Map & tách nhịp nghe–nhìn

| Mốc | Khoảng lặng đề xuất | Chức năng |
|---|---:|---|
| B02 — tin dời hẹn xuất hiện | 0.6s | Bất ngờ, phản ứng Gemma; không cắt chữ hoặc thoại đang diễn ra. |
| B05 — Cap nhìn lịch trình | 1.0s | Deadpan comedy; giữ ánh mắt và bố cục ổn định. |
| B08 — sau lời mời và cue công việc | 7.0s baseline | Tạo cơ hội tự nói; không hiện đáp án trước, không có countdown gây áp lực hoặc âm thanh lấn giọng. |

Các khoảng lặng không nhất thiết tắt toàn bộ ambience. BGM và Foley phải hỗ trợ tình huống; khi target được nói, giảm mật độ chuyển cảnh, hiệu ứng, typography và âm thanh cạnh tranh. Không biến DS-5 thành lệnh cấm hình ảnh chuyển động trong mọi lời thoại.

---

## 3. Định hướng bàn giao hình ảnh (Comic-first Production)

### 3.1. Visual Intent Map — không phải storyboard hoặc prompt cuối

| Beat | Hình ảnh bắt buộc truyền tải | Phương án gen ưu tiên | Chỉ tách asset khi cần |
|---|---|---|---|
| B01 | Kỳ vọng, đồng hồ và lỗi công việc | Comic page 2–3 panel hoặc frame riêng khi cần cận lỗi | UI đồng hồ/tin nhắn bằng code |
| B02 | Dời hẹn, thiện chí và lịch mới | Reaction frame + insert điện thoại, có thể tái dùng B01 | Text và lịch do code điều khiển |
| B03 | Đồ đi chơi vs đồ ngủ; thất vọng → tận hưởng | Comic page 2–3 panel, match cut | Không mặc định |
| B04 | Hai người tại café; kết quả tối qua | Two-shot + reaction khi có giá trị; dùng lại panel B03 | Không mặc định |
| B05 | Lịch trình quá chi tiết; Cap deadpan | Frame café kế thừa + insert lịch + reaction nếu cần | Nội dung lịch để code xử lý hoặc minh họa không chữ |
| B06 | Cửa đóng → thấy chợ → trải nghiệm | Comic page hành trình hoặc frame riêng cho reveal chợ; ưu tiên rõ quan hệ không gian | Chỉ lớp chuyển động nếu góp phần làm rõ khám phá |
| B07 | Gemma đổi lựa chọn; hai người đi tiếp | Medium shot và/hoặc full-bleed ending | Không mặc định |
| B08 | Lời mời, lý do bận, cơ hội phản hồi | POV frame, có thể có insert công việc | Cue phản hồi và đáp án do code/voice điều khiển |

- **Generation Output** là một lần tạo ảnh đầu ra; **Narrative Frame** là một khung có chức năng kể chuyện; **Screen State** là trạng thái trình bày trên timeline (crop, reveal, hold, split, overlay). Không đồng nhất ba đơn vị.
- Không khóa `<=12 Master Frames` trước khi Layer 6 xác định nhu cầu. Có thể dùng nguyên frame, comic page, insert, reaction hoặc asset rời tùy shot. Không sử dụng skeletal animation. Chỉ phân lớp khi chuyển động độc lập mang lại giá trị mà cắt nhịp hoặc hiệu ứng toàn khung không giải quyết tốt.
- Kiểm thử trước việc cắt panel từ comic page: độ phân giải sau crop, tỷ lệ 16:9, viền chéo, safe area, khả năng đọc mặt và đạo cụ. Không coi mọi trang truyện nhiều panel là source sẵn sàng full-screen. Frame quan trọng có thể cần gen riêng.
- Giữ chuẩn nhân vật (`BP-20` theo v1.0): Gemma 23 tuổi, 164 cm, 7.25 đầu, Y2K Maximalist; Cap 26 tuổi, 182 cm, 7.75 đầu, Dark Academia. Không làm Gemma thấp hơn một cách phi vật lý khi đang đứng cạnh Cap ngồi; đánh giá tỷ lệ theo tư thế/phối cảnh. Trang phục có thể đổi từ tối thứ Sáu sang đồ ngủ và sáng thứ Bảy, nhưng phải nhất quán trong từng không gian/thời điểm.
- Bối cảnh dự kiến cần kiểm kê: căn hộ Gemma (hai trạng thái thời gian), góc làm việc Cap, The Corner Café, mặt tiền triển lãm đóng cửa, khu chợ/phố nghệ thuật và POV nơi làm việc. Đây là các thiết lập kể chuyện, không đồng nghĩa sáu background phải gen độc lập; Layer 6 cần xác nhận khả năng reuse, số góc máy, số ảnh nguồn và chi phí thử lại.
- Thư viện hiệu ứng CVLS là lựa chọn đạo diễn, không phải quota. Có thể dùng match cut, split, color drop, inset, visual exaggeration, full bleed; có thể bake hiệu ứng mỹ thuật cố định nếu không cần timing riêng. Các cụm học, text tin nhắn, lịch và cue tương tác ưu tiên điều khiển độc lập trong dựng.
- Không dùng mã `VA-02`/`VA-04` như bằng chứng rằng asset đã tồn tại hoặc đã đạt QA. Kiểm tra C3 theo số lần gen dự kiến (kể cả retry), chỉnh sửa, crop, dựng, thoại và QA; nếu vượt ngân sách, đề xuất giảm mức phức tạp hình ảnh trước khi bỏ bước ngoặt cần thiết của câu chuyện.

## 4. Kiểm tra tiến triển & cổng QG-4

### 4.1. Tự kiểm bản revise (editorial self-check, không phải nghiệm thu chính thức)

| Hạng mục | Kết quả sơ bộ | Điều kiện / việc còn lại |
|---|---|---|
| Sequence Map & Beat Sheet 8 cột | Có | Kiểm lại schema chính thức nếu có yêu cầu thêm. |
| Story question, conflict, transformation, payoff | Đã thể hiện trong cấu trúc | Owner duyệt các tình tiết mới (triển lãm đóng cửa, chợ nghệ thuật, callback). |
| Năm learning targets / năm chức năng | Giữ đủ | Đối chiếu SL-04; kiểm tra yêu cầu repetition, mức coverage và evidence mapping. |
| Meaning Through Experience | Đã thiết kế neo nghĩa | Kiểm tra script và storyboard, đặc biệt rain check và play it by ear. |
| Nhân vật & voice | Giữ Gemma/Jessica, Cap/Mark | Xác minh cách phân vai tin nhắn và câu đáp mẫu POV; không thêm giọng thứ ba. |
| DS-5 & Silence Map | Có đề xuất cụ thể | Kiểm tra khi sync voice và dựng. |
| Timing / word budget | Tổng 220s, dự toán 203w, capacity 293w | Đo thoại thực tế, xử lý khoảng dư, tránh padding. |
| Comic-first feasibility / C3 | Có định hướng, chưa xác nhận đạt | Layer 6 lập Visual Generation Plan, kiểm crop/consistency, ước tính giờ. |
| Participate / Transfer | Đo hành vi dời hẹn trong một tình huống mới | Không tuyên bố đã đo đủ năm cụm hoặc retention; kiểm thử người học. |
| Upstream & mã bằng chứng | Kế thừa có đánh dấu | Chưa xác minh 01–03, SL-04, BP, DS, CH, SRC, F/I/SF/U, C3, QG-4. Không tạo mã bằng chứng mới. |
| Foley SFX `CC0` (`VA-04`) | Chưa khóa nguồn | Giữ điều kiện v1.0: chốt trước HG-2. |

### 4.2. Bàn giao có điều kiện

- **Owner / HG-1:** Xác nhận thay đổi story và thời lượng đề xuất; kiểm tra Selective Reinforcement có phù hợp với SL-04 hay cần amend upstream. Không tự ghi lại trạng thái HG-1 PASS cho revision nếu phạm vi thay đổi yêu cầu duyệt lại.
- **Layer 5 (`write-script`):** Sau khi QG-4 được nghiệm thu, viết thoại English-first tự nhiên cho Jessica + Mark theo `CH-6` và quy chuẩn v1.0; đặt tag diễn xuất ngay trước phần bị tác động, không đặt tên nhân vật trong tag; không lời dẫn tiếng Việt. Giữ năm CK, bảo đảm scene tự đứng vững như sitcom, kiểm tra tải từ vựng và giữ quyền điều chỉnh nhịp. Không ép lời thoại lặp đủ quota nếu không có ngữ cảnh; đối chiếu quy định upstream trước.
- **Layer 6 (`write-storyboard`):** Lập Visual Generation Plan từ script đã duyệt: chọn frame/panel/insert/asset rời theo chức năng kể chuyện, khai thác comic visual grammar, kiểm continuity và safe crop, dự toán C3; không khóa số lượng ảnh tùy tiện. Chốt nguồn Foley SFX CC0 (`VA-04`) trước HG-2 theo điều kiện kế thừa.
- **Validation:** Xem animatic với tiếng Anh gốc; kiểm tra nguyên nhân–kết quả, sắc thái, comedic timing, khả năng hiểu không dịch và khả năng tự trả lời POV. Chỉ kết luận hiệu quả học sau kiểm thử phù hợp.

### 4.3. Kết luận

**🟢 PASS (`QG-4`, `v1.1` — `2026-12-03`).** Owner đã duyệt `3` điểm mở của `v1.1` (*"duyet"*, `2026-12-03`): mở rộng bối cảnh triển lãm đóng cửa + chợ nghệ thuật với *Visual Generation Plan* tối ưu ở Layer 6, `Selective Reinforcement` ở `B06`, và `7.0s` baseline Transfer đọc mẫu bằng giọng `Cap/Mark`. Mở khóa chuyển tiếp sang Layer 5 (`write-script`) và Layer 6 (`write-storyboard`).

**Creative decision đề xuất:** Kể một cuối tuần đáng nhớ cùng Gemma và Cap, thay vì kéo dài một bài học về kế hoạch cuối tuần. Giữ việc học trong trải nghiệm của nhân vật; lựa chọn hình tĩnh, comic panel hay animation dựa trên điều câu chuyện cần.
