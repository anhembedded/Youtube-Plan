# AMN-16 — Quy chuẩn sản xuất chung (Production Standard)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.2 (2026-12-16): đồng bộ với [`rules/00..03`](../rules/00_PROJECT_CONSTITUTION.md), [`Channel/`](../Channel/README.md) & [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md) — Narrator Personality Pass, Meme & Cultural Relevance Pass, Dual-Profile `CLEAN` + `EXPRESSIVE_TAGGED`, Voice Quality Gate & phân tách kiểm định tự động vs. Owner · (v1.1: §7 đối thoại, karaoke, nhạc; §8 ghi công màn cuối) |
| Áp dụng | Mọi video AMN-16 (World Tales Retold in Vietnamese), ngắn và dài — **không áp đặt sang các ngách khác** |
| Căn cứ | Video Ali Baba dựng 2026-12-16; [D-228](../../../Decisions/D-228_amn16-production-standard.md); [D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md); quy tắc tờ ghép `Docs/Resources/Images/README.md`; chuẩn 8 tầng ([Documentary-System](../../../Documentary-System/README.md)) |

## 1. Hình ảnh & Đạo diễn cảnh truyện (`Motion-Comic`, tham chiếu `Channel/Visual-Storytelling-Direction.md`)
1. Tạo hình theo **tờ ghép `2×4` = 8 cảnh** hoặc **`ACTING_SHEET` (`2×2` = 4 trạng thái cùng góc máy)** rồi cắt riêng từng ô sắc nét để dựng theo ngữ pháp *Motion-Comic* (`CH-8`, kế thừa grammar từ `AMN-15` `pilot01-weekend-plans`); **không** dựng slideshow đơn điệu kiểu mỗi khung đứng zoom nhẹ `10–15 s` thiếu diễn xuất.
2. **Đạo diễn cut quyết định số lượng artwork:** Kết hợp `HERO_PLATE` (cảnh thiết lập/hook), `ACTING_SHEET` (đổi biểu cảm/tay trên cùng góc máy cho nhịp hài *deadpan* hoặc thử sai), và `COMIC_PAGE` (`1→2→3` panel, `Split-Screen`, `Inset` nguyên nhân–hệ quả) tùy diễn tiến kịch bản; không tái sử dụng cẩu thả hay cắt góc mờ làm vỡ pixel.
3. Mỗi nhịp hình gắn chặt với hành động, phản ứng, điểm nhìn (`hold` ở câu đinh hoặc cắt nhanh khi cao trào); đổi không gian (`ENV`) đi qua `J/L-cut` âm thanh và điểm neo thị giác.
4. Tranh sơn dầu tài liệu, màu trầm, người lớn; không dấu hiệu thiếu nhi, không mặt người thật rõ, không chữ/logo trong hình, bạo lực chỉ kể không tả đồ họa (`D-226`).
5. Hình AI vẽ tái hiện: **cấm chữ overlay `"Minh họa do AI vẽ"` / `"AI illustration"` (mọi biến thể) trên khung hình** ở mọi bản dài, Shorts, test và final. Quy trình dựng **mặc định tắt overlay này** (`ai_caption_overlay = false` hoặc tham số tương đương trong vidkit/công cụ dựng), không bật lại trừ khi Owner yêu cầu rõ; QC trích khung đầu/giữa/cuối xác nhận không còn overlay trước khi giao. Khai AI trong **mô tả video + màn cuối (credits, §8)**, chọn `Altered content = Yes` khi đăng, Owner xác nhận điều khoản công cụ trước khi đăng công khai.

## 2. Kịch bản (`Pass A → Pass B → Pass C` theo Tầng 5)
1. **Narrator Personality Pass (`rules/01` §1):** Người kể là một người bạn có cá tính, quan điểm và khiếu hài hước — chủ động bình luận tình huống, *deadpan*, châm biếm nhẹ và liên tưởng bất ngờ; tham khảo tinh thần trò chuyện của *Vui Vẻ* và *Văn Vở*, tự phát triển bản sắc riêng, không sao chép. Dữ kiện nguồn tách khỏi lời bình hiện đại (`[F/I/H/U]`).
2. **Meme & Cultural Relevance Pass (`rules/02` §2):** Trước khi khóa `05_SCRIPT.md` và tạo giọng, bắt buộc khảo sát cộng đồng Facebook, meme groups, TikTok, Threads và văn hóa Gen Z Việt Nam đang thịnh hành (`templates/Meme-Cultural-Research-Log.md`), ghi đủ **nguồn, ngày nghiên cứu, ngữ cảnh, ý nghĩa, đánh giá phù hợp**; nếu nền tảng bị chặn phải báo cáo giới hạn và tìm nguồn mở thay thế (cấm bịa trend). **Không áp quota số lượng meme tối thiểu.**
3. **Mạch kể & Van điều tiết (`[NO-HUMOR ZONE]`):** **`AMN-16` là kênh kể chuyện có chiều sâu, không phải kênh kiến thức dùng truyện làm ví dụ.** Đặt khán giả vào khoảnh khắc truyện (thì hiện tại, nhịp căng–thả tự nhiên; khảo cứu văn bản đưa xuống Show Notes/mô tả hoặc chỉ nhắc thật ngắn nếu làm sâu *payoff* nhân vật, không biến phần kết thành bài giảng). Bỏ công thức cứng *"mỗi cảnh một câu chốt meme"* hay ép tỷ lệ cảnh đùa; ngắt hài đột ngột khi chạm tới cái chết, tang lễ hoặc thân phận nô lệ (`rules/00 §2`).
4. **Cấu trúc & Khớp hình:** Triển khai qua cấu trúc 8 tầng ([`rules/01 §2`](../rules/01_EDITORIAL_RULES.md#2-trách-nhiệm-từng-tầng-trong-hệ-thống-8-tầng-cho-amn-16)); mở đầu bằng tình huống/nghịch lý đắt nhất ngay trong câu chuyện và kết trả trọn *payoff* nhân vật (với Short (độ dài tùy video), dùng **Story Narrative Trailer** dừng ở *cliffhanger* dẫn về bản dài); độ dài cảnh cân bằng, khớp ô hình tờ ghép.

## 3. Kiểm định Tự động, QC Độc lập (`QG-7`) & Duyệt Nghệ thuật của Owner
Phân tách rạch ròi ba lớp kiểm tra (chi tiết tại [`rules/01 §3`](../rules/01_EDITORIAL_RULES.md#3-phân-biệt-kiểm-định-tự-động-vs-nghiệm-thu-nghệ-thuật-của-owner)):
1. **Kiểm định kỹ thuật tự động (trước khi gen audio hàng loạt & trước commit):**
   - `check_narration.py` (nhịp nghe & chiều dài câu);
   - `strip_voice_tags.py` & `check_voice_sync.py` (đồng bộ 1:1 `05_SCRIPT` ↔ `05b §4` sau khi bóc tag, `0` `BANNED_TAGS`, `0` SSML/thẻ cấm);
   - `check_docs.py` (liên kết, quy tắc tài liệu) & sàng STT (`scribe_v2`) trên mẫu audio thử để bắt lỗi đọc nhầm tag.
2. **Phản biện độc lập 5 vai (`QG-7` · khác phiên viết):** Đối chiếu chứng cứ, cá tính người kể, meme hợp thời điểm vs. nhồi slang, `[NO-HUMOR ZONE]`, *Setup–Reaction–Payoff*, chống *split-attention*, `10` tiêu chí Visual QA ảnh thật, khớp hình và bản quyền.
3. **Nghiệm thu Kỹ thuật & Nghệ thuật của Owner (`Voice Quality Gate`, `Animatic-QC`, `QG-8`):**
   - Nghe thử audio thật (`Voice Quality Gate` tại [`Channel/Voice-Acting-and-Sound-Direction.md §4`](../Channel/Voice-Acting-and-Sound-Direction.md#4-cổng-chất-lượng-giọng-đọc-voice-quality-gate--nghe-kiểm-thực-tế)) trước khi gen hàng loạt.
   - Chấm `10` tiêu chí Visual QA cho mọi ô ảnh AI (`Channel/Visual-Storytelling-Direction.md §6`).
   - Dựng animatic/MP4 bằng `vidkit` (`video-check`, `video-build --lint-only`, `video-frame --info`), soi contact sheet **`2 fps`** (`3 fps` vùng chuyển nhanh), chạy `video-sound` (`0` khoảng lặng ngoài ý đồ), đo **`-14.0 LUFS (±1.0) / ≤ -1.0 dBTP`**, khóa **SHA-256** bản xuất, và để **Owner kiểm `1×` trên điện thoại** trước khi ký xuất bản.

## 4. Hook mở đầu và chất kênh
1. **Không để 2–3 giây đầu im lặng.** Câu hook nói ngay giây đầu: tình tiết đắt nhất hoặc nghịch lý ngay trong câu chuyện (ví dụ Ali Baba Long: *"Một người buôn dầu gõ cửa xin ngủ nhờ..."* / Short Cassim Trailer: *"Cả kho vàng ngay trước mắt, nhưng ông anh này lại không thể ra ngoài."* — **không** dùng hook kiến thức kiểu *"không có bản gốc"*).
2. Âm thanh nhận diện cố định của kênh (một tiếng động ngắn lặp lại mọi video) và hình ảnh nhận diện cố định: tranh sơn dầu màu trầm, một font tiêu đề, một màu nhấn, phụ đề một kiểu.
3. Lời hứa trong 10 giây đầu phải được trả ở cuối video. Khoảng lặng chỉ đặt sau hook, không đặt trước.

## 5. Diễn xuất Giọng đọc, Hiệu ứng & Phụ đề
1. **Diễn xuất Giọng đọc (`Single Source` + Audio Tags):** Tuân thủ [`rules/03_STYLE_GUIDE.md`](../rules/03_STYLE_GUIDE.md) và [`Channel/Voice-Acting-and-Sound-Direction.md`](../Channel/Voice-Acting-and-Sound-Direction.md) — khai báo đủ 5 yếu tố diễn xuất cho từng cụm beat ở `§3a`, viết 1 luồng section/subsection tại `§4` kèm Audio Tags tương thích model (rút `CLEAN` tự động qua `strip_voice_tags.py`), loại bỏ `BANNED_TAGS`, không gắn tag máy móc, không tự ý đổi `Voice ID`/model/tham số đã Owner duyệt, và **bắt buộc vượt Voice Quality Gate trên audio thử thật** trước khi tạo trọn bộ. Tốc độ đọc giữ tự nhiên theo giọng được Owner duyệt (không ép giả định cứng).
2. **Dàn trang Motion-Comic và FX.** [CH-8 §2a](../Channel/Visual-Storytelling-Direction.md#2a-ngôn-ngữ-trang-truyện-và-thứ-tự-điểm-nhìn) quy định thiết kế điểm nhìn, diễn xuất, các trạng thái của trang và cue âm trước khi chọn tranh hoặc FX. Có thể dùng bộ FX AMN-15 trong vidkit để thực thi ý đồ đã ghi. Giữ xét duyệt ở cỡ điện thoại và khóa nhịp giữ trước khi dựng final.
3. **Hiệu ứng điểm nhấn theo nội dung** (ánh sáng cửa đá khi hô mật khẩu, lấp lánh kho báu, dấu vết phát sáng, vệt sáng vũ khí) dùng tiết chế, đúng chất truyện người lớn.
4. **Phụ đề:** không để dòng tiêu đề nằm sát/chồng phụ đề; tiêu đề chỉ ở đoạn hook mở đầu; chữ trơn hoặc viền dày đổ bóng (cấm hộp nền đen mờ gây sọc dọc).

## 6. Đăng và đo
1. Mỗi video viết lý do "not made for kids"; tránh từ khóa metadata hướng thiếu nhi.
2. Đăng Private kiểm tra nhãn trước khi Public; đo KPI theo Validation Strategy, không trộn KPI video dài với cụm Shorts De-risk.

## 7. Đối thoại, phụ đề karaoke, nhạc và khóa thời gian (bổ sung v1.1)
1. **Đối thoại dài:** nhân vật trao đổi qua lại nhiều lượt ở cảnh then chốt, mỗi cảnh đối thoại có hình riêng trong tờ ghép; người dẫn nối truyện, không đọc thay toàn bộ.
2. **Phụ đề theo nhân vật:** mỗi người nói một dòng phụ đề riêng, ghi tên, mỗi nhân vật một màu chữ; hiệu ứng karaoke tô màu từng từ theo giọng đọc, màu tô phải khác rõ màu chữ chưa đọc (người dẫn tô vàng kim). Không dùng hộp nền đen mờ sau chữ (gây sọc dọc khi render), dùng viền chữ dày và bóng đổ.
3. **Nhạc tự chế:** nhạc nền tự tạo, không lấy nhạc của bất kỳ ai; âm lượng khoảng 10–15% để thoại rõ, nâng cao hơn ở đoạn cao trào. Lập hồ sơ bằng chứng bản quyền với mã băm SHA-256 và ngày tạo; Content ID qua nhà phân phối nhạc nếu cần chống clone.
4. **Khóa thời gian theo giọng thật:** tạo giọng theo từng dòng thoại, đo đúng độ dài thật của từng dòng; hình, phụ đề và chữ karaoke đều theo mốc thật đó. Không chia thời gian theo số từ ước lượng (gây lệch hình–thoại–phụ đề).

## 8. Ghi công và nguồn ở màn cuối (mọi video AMN-16)
Áp cho mọi video làm từ nay; video đã dựng xong (ví dụ Aladdin) sửa khi dựng lại.
1. **Ghi đúng ai làm gì, không ghi phần AI làm là của owner.** Mẫu màn cuối (owner duyệt 2026-12-16), thay phần trong ngoặc theo video:
   - Sản xuất và chỉ đạo: [tên owner]
   - Giọng đọc: [tên owner] (nhân bản giọng bằng AI); nếu dùng giọng khác thì ghi đúng giọng đó
   - Kịch bản: biên soạn có AI hỗ trợ, theo nguồn liệt kê bên dưới
   - Hình minh họa: do AI vẽ ([tên công cụ]), chọn lọc và duyệt bởi [tên owner]; hình tư liệu thật ghi tên bảo tàng hoặc thư viện và giấy phép
   - Nguồn tư liệu: danh sách nguồn đã đọc của video (bảng nguồn của video)
2. **Ghi công & tư liệu trong lời kể:** chỉ nhắc ngắn gọn người kể/tác giả khi phục vụ *payoff* nhân vật (không kéo thành bài giảng); chi tiết khảo cứu học thuật đầy đủ đưa xuống **Show Notes / mô tả** và màn nguồn. Giả thuyết gắn tên người đề xuất.
3. **Màn cuối chỉ liệt kê nguồn đã đọc thật.** Nó không thay việc đối chiếu dữ kiện: mỗi video cần bảng nguồn riêng (`SRC-n`) trước khi duyệt kịch bản.
4. **Cùng danh sách dán vào mô tả video.** Khai nội dung AI (altered content) khi đăng vẫn bắt buộc, như §1.5.
5. Màn cuối được phép dùng hộp nền (D-121, ngoại lệ của chữ trơn); kiểm khung hình để chữ không chồng phụ đề.

## 9. Menu chọn kiểu video
Mỗi video chọn kiểu kể (lời dẫn trọn, lời dẫn + thoại nhân vật hư cấu, lời dẫn + thoại người thật), định dạng, giọng, hình, phụ đề và nhạc theo [Style-Menu](Style-Menu.md), rồi ghi lựa chọn vào `Pilot-Brief.md` của video trước khi tạo giọng và hình.

## 10. Bảng rule vắn tắt (QC đối chiếu từng dòng)

| Nhóm | Rule ràng buộc | Kiểm tra |
|---|---|---|
| **Kênh** | Hỏi kênh + ngôn ngữ + tên/URL trước khi viết kịch bản; không tự bịa tên kênh | Ghi trong hồ sơ tập |
| **Kể chuyện** | Video dài 56–72 cảnh, mỗi nhịp truyện một cảnh; kể trong khoảnh khắc, không tóm tắt giai đoạn đời | Đếm cảnh; QC chiều sâu |
| **Kiến thức** | Đóng khung đầu–cuối tối đa 2+1 cảnh; nhân vật trong truyện không giảng truyền bản; người thật không bịa thoại | Đếm dòng giảng = 0 giữa truyện |
| **Lời bình** | Người dẫn được bình, nêu chính kiến và rút ý cuối cảnh: đó là cá tính kênh ([D-244](../../../Decisions/D-244_amn16-consolidation-newest-rule-wins.md)); không gán lời cho người thật | Nghe: bình nảy ra từ tình tiết, không đọc như bài giảng |
| **Đối thoại** | Cảnh quan trọng tối thiểu 3 lượt trao đổi; duyên dáng, hài, trêu chọc trong từng câu, không 1 câu đùa/cảnh | Đếm lượt thoại |
| **Gay cấn** | Không báo trước kết cục/thân phận; hook có tiếng từ giây đầu, không thẻ tiêu đề câm | Nghe 10s đầu |
| **Hình ảnh** | Mỗi cảnh ảnh riêng khổ ngang ≥2560×1440, full khung, không bóp/méo/trụ mờ; nhân vật nhất quán, đúng ngữ cảnh, người nói có mặt; thần đèn khói xanh từ đèn, thần nhẫn khói bạc-vàng từ nhẫn, pháp sư người thật không khói | Trích khung đầu/giữa/cao trào/cuối, nét 100% |
| **Tầm nhìn hình động** | Chuẩn kênh theo video mẫu chủ kênh duyệt: hình động ghép khung truyện tranh, nhân vật diễn xuất trong khung, chữ nổi bật, nhịp nhanh cuốn hút; không chỉ tranh tĩnh phóng to/thu nhỏ. Mỗi cảnh quan trọng có chuyển động/bố cục khung rõ, điểm nhìn và phản ứng nhân vật đọc được ngay | Xem test tắt tiếng + có tiếng; trích khung đầu/giữa/cao trào; QC đối chiếu video mẫu |
| **Ngôn ngữ truyện tranh** | Viết ô chủ → tác nhân chen → phản ứng/hệ quả → reset, hoặc chỉ rõ vì sao giữ toàn khung. Chốt điểm nhìn, diễn xuất, bố cục và nhịp âm trước khi chọn ảnh, FX | Xem khung trước/trong/sau khi thêm ô, lượt tắt tiếng và lượt có tiếng 1× trên điện thoại |
| **Giọng** | Một nhân vật một giọng ghim xuyên tập/loạt, ghi bảng gán giọng + thẻ cá tính; tốc độ tham chiếu 1,5× | Bảng giọng trong hồ sơ 05b |
| **Diễn xuất** | Thẻ diễn xuất bắt buộc từng dòng: biểu cảm, cường độ 1–3, điểm ngắt, từ nhấn, khoảng lặng; không thẻ không tạo giọng | Hồ sơ giọng 05b từng tập |
| **Âm thanh** | Đo thời lượng thật từng dòng kể cả hook, khóa hình/phụ đề/karaoke theo giọng; không méo cao độ, không đọc quá nhanh, phát âm tên riêng đúng | QC nghe toàn bộ thoại, kiểm tra mù nhân vật/cảm xúc |
| **Phụ đề** | Chia dòng theo người nói, màu cố định theo nhân vật, karaoke khớp giọng, nền/ viền đọc rõ, đủ dấu tiếng Việt, không đè tiêu đề/watermark | Trích khung kiểm |
| **Nhạc** | Nhạc gốc tự soạn, ghi đúng "Nhạc gốc tự soạn", 10–15% đo trong bản trộn thật, cao trào nhích nhẹ, không đè thoại; độ lớn tổng −14 đến −15,5 LUFS, đỉnh ≤−1 | Đo loudness sau dựng |
| **Khai AI** | **Cấm chữ overlay "Minh họa do AI vẽ" / "AI illustration" (mọi biến thể) trên khung hình** ở mọi bản dài, Shorts, test và final; quy trình dựng **mặc định tắt overlay này** (`ai_caption_overlay = false` hoặc tương đương), không bật lại trừ khi chủ kênh yêu cầu rõ. Khai AI trong **mô tả video + màn cuối (credits)**, chọn `Altered content = Yes` khi đăng | Trích khung đầu/giữa/cuối không thấy overlay; kiểm cấu hình dựng mặc định tắt; mô tả + credits có khai AI |
| **Watermark** | Tên kênh trôi liên tục, không đứng im rồi nhảy, không che phụ đề | Trích khung nhiều mốc |
| **Chữ chạy** | Lời mời đăng ký "ướt át" theo truyện, chạy phải→trái ở đầu/giữa/cuối video dài, tốc độ vừa, không đè phụ đề | Trích khung 3 mốc |
| **Thumbnail** | Nhãn loạt nổi bật + tiêu đề lớn + câu móc; ngang 1280×720 và dọc 1080×1920 thiết kế riêng, không cắt từ nhau, nhân vật không bị cắt, đọc rõ khi thu nhỏ | Xem thu nhỏ |
| **Shorts** | Bắt buộc kèm video dài, làm **sau** khi bản dài duyệt; 2–3 clip dọc Story Narrative Trailer, độ dài tùy video, CTA về video dài + đăng ký, mô tả/ghim/related link | Đối chiếu bản dài đã duyệt |
| **Test trước** | Xuất bản test cấu hình thấp đầy đủ để chủ kênh duyệt mạch/giọng/phụ đề; duyệt mới dựng final Full HD 1920×1080, Shorts 1080×1920, vidkit final (tương đương ghi rõ nếu vidkit không có) | Duyệt test ghi hồ sơ |
| **QC** | Hai vòng độc lập: (1) kịch bản/logic/lặp/chiều sâu, (2) hình–thoại khớp từng cảnh + nhạc/loudness + nghe diễn xuất; không tự viết tự duyệt, không giao trước khi đạt | Báo cáo QC từng tập |
| **Đóng gói** | Zip VI+EN sau mỗi bộ xong, chỉ bản duyệt cuối; thư mục từng tập chia dài VI/EN, Shorts VI/EN, thumbnail, tài liệu, nhạc, ảnh gốc; mục lục độ dài/dung lượng/SHA-256 | Kiểm zip + mục lục |
| **Kho và giao** | Repo là kho chính: media của video (ảnh, clip, giọng, nhạc, bản cuối) nằm trong thư mục video của repo, mỗi tệp dưới 50 MiB (D-028), không lấy từ Drive; báo cáo/giao khoảng 08:00 qua Telegram | Tệp có trong repo + mục lục |
| **Source gốc** | Mỗi video commit **toàn bộ source gốc** vào thư mục video, không chỉ video final: gồm kịch bản VI/EN, prompt nguyên văn, thẻ nhân vật/bảng tham chiếu, ba sổ vật phẩm–trang phục–thương tích + mốc hồi tưởng, ảnh/clip cảnh gốc độ phân giải gốc, giọng từng câu, nhạc gốc, phụ đề, dữ liệu dựng/timing, thumbnail gốc, tài liệu đăng, QC, mục lục SHA-256; mục thiếu ghi rõ lý do, không bỏ qua im lặng. | Đối chiếu checklist source gốc + số file/dung lượng trong repo với mục lục SHA-256 |
| **Diagram liên kết** | Mỗi tập bắt buộc diagram liên kết nhân vật ↔ quan hệ/vật phẩm (cầm/đeo/cất/cho/mất/phá hủy/tìm lại)/trang phục phiên bản/thương tích-sẹo/địa điểm/nơi cất vật, sự kiện ↔ cảnh, mốc truyện ↔ hồi tưởng, nhân vật ↔ giọng/màu phụ đề, cảnh ↔ prompt/tham chiếu/STATE LOCK/QC/source Drive; mã ID NV-/VP-/TP-/TT-/DD-/SK-/C-/G- liên kết chéo các sổ, nhãn mũi tên ghi quan hệ + cảnh + mốc, nét đứt = đã kết thúc, chấm đỏ = cấm xuất hiện; cập nhật cùng các sổ, lưu cùng hồ sơ/source gốc. Mẫu: donghua/Diagram-mau.md | QC đối chiếu diagram + bảng tra trạng thái từng cảnh; diagram lệch sổ = chưa giao |
| **Timeline trực tiếp** | Thời gian test thực tế: mỗi hình/clip tạo, thêm, xử lý đều post lên box chat chính giống gửi video để chủ kênh quan sát gần thời gian thực, chia lô nhỏ xong cảnh nào post ngay; post chỉ để quan sát, Muse làm tiếp theo tiến trình không chờ duyệt từng hình, chủ kênh thấy sai thì can thiệp. Mỗi post ghi thời gian, tập/cảnh/mã tài sản, trạng thái tạo mới/thêm/xử lý/QC đạt/lệch/đang sửa/đã thay bản sửa, liên kết NV↔VP/TP/TT/DD/mốc truyện, file đính kèm; lưu timeline vào source gốc mục 06 | Timeline tập đủ post theo cảnh/tài sản, đối chiếu diagram/ba sổ; file timeline trong source Drive |
| **Bản quyền** | Nguồn đọc thật ghi credits, công cụ AI ghi rõ, giọng tổng hợp ghi đúng, không ghi công sai; nhạc khai trung thực nguồn gốc thuật toán khi đăng ký | Hồ sơ bản quyền từng tập |

## 11. Git

Theo [rules/01 §4](../rules/01_EDITORIAL_RULES.md), mục Git workflow (bản 2026-12-21).
