# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9 · Rev 2.6 — Entertainment-first Storytelling)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · Giọng kể cho khán giả trưởng thành — *người bạn mê truyện kể lại một tác phẩm, vừa kể vừa có ý kiến, hóm hỉnh và biết dùng ngôn ngữ mạng Việt Nam; có thể lắng xuống khi câu chuyện cần nghiêm túc* (Rev 2.6, 2026-12-16).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.6 (Rev 2.6 — Entertainment-first Storytelling)` (thay thế bản chuyển `80` cảnh `v9.1` bằng bản `Rev 2` `9` cảnh / `~15` phút do Owner đưa ngày 2026-12-16) · `UPSTREAM_VERSIONS: chưa có 01..04 chính thức trong cây 8 tầng; tham chiếu Pilot-Brief v0.3, Production-Standard v1.2 (D-228, D-237) và bảng E-01..E-05 trong Rev 2 §4` · `LAST_VALIDATED: 2026-12-16 (đã chạy `check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py`, `check_docs.py` trên Rev 2.6; chưa đo VO Rev 2.6)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi 8 tầng & Trạng thái nguồn:**
> 1. Lời bình giữ xương sống **Rev 2 — Narrative & Entertainment Pass · 2026-12-16**, đã qua Rev 2.1 (listener-first) và được tinh chỉnh tiếp trên cả Tầng 5 và 5b thành Rev 2.2; Rev 2.4 thử 5 lời bình theo trend Việt; Rev 2.5 tiếp tục nâng chất hài nguyên bản và đồng bộ đúng Single-Stream theo D-237 trên 05b mới. Rev 2.6 sửa lời hứa mở đầu, tăng góc nhìn nhập vai, rút nghiên cứu ở cuối thành payoff nhân vật; giữ 9 cảnh, T001..T173; T174..T182 nghỉ dùng (tư liệu đưa §2d). Đối thoại trong bài là lời dựng lại cho bản kể, không phải trích dẫn nguyên văn.
> 2. **Cảnh báo Tầng 2 (`02_SOURCE_DOSSIER.md`):** Các nguồn `E-01..E-05` ở `§2d` được gắn mã tạm theo bảng của Rev 2, nhưng **chưa được tải lưu bản kiểm chứng cục bộ vào `Docs/Evidence/`** và **chưa lập `02_SOURCE_DOSSIER.md` (`PB-L3`)**. Bản này chưa thể chấm `🟢 Pass (QG-5)` cho tới khi chủ dự án lưu nguồn vào Evidence, lập hồ sơ Tầng 2 và chốt bản đọc thử giọng. Một số đoạn nguồn đã được đối chiếu online (xem §2d), không đồng nghĩa hồ sơ repo hoàn tất.
> 3. **Phạm vi:** Nằm ngoài cụm De-risk Shorts của `EPIC-049`; đo riêng, không trộn KPI với cụm 6 video ngắn.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ Rev 2.1: 9 cảnh, cold open, nhân quả, payoff Morgiana; tư liệu Galland/Diyab chuyển ghi chú, không đổi kết cục. | 2.133 tiếng bản hiện tại | — | 2026-12-16 | Những so sánh hiện đại là lời bình của người kể, không phải sự kiện trong nguồn. |
| **Pass B: Narrative Craft & Narrator POV** | Owner phản hồi thiếu hóm hỉnh, thiếu góc nhìn và meme. Tạo người kể có chính kiến, xen nhận xét, deadpan, chơi chữ, đối chiếu chuyện đi làm/bảo mật/đời sống; giữ một running joke về mật khẩu. | 2.133 tiếng | Chưa đo | 2026-12-16 | Tham khảo định hướng gần gũi, giải trí và bình luận của kênh Việt; không chép câu thoại, câu cửa miệng riêng hay nhận mình đã xem toàn bộ video đối chiếu. |
| **Pass C: Editorial Refinement & Listening Experience** | Đồng bộ toàn bộ 05b, 173 ID, voice cue cho aside và callback, nhịp nói như trò chuyện; giữ 6 câu thoại nhân vật; phân biệt câu kể nguồn với câu bình. | 2.133 tiếng | Chưa đo | 2026-12-16 | Đã chạy `check_narration.py --lang vi` (`201` câu, dài nhất `25` tiếng, `NR-5 PASS`, `6` mục `REVIEW`), `check_voice_sync.py` (`0` lỗi), `strip_voice_tags.py`; chưa nghe take Rev 2.6. |

- **Tổng lời đọc:** 2.133 tiếng (đơn vị tách bằng khoảng trắng có chữ/số, không tính dấu thoại, thẻ nguồn, title); 173 ID trên 9 cảnh.
- **Thời lượng ngoại suy:** 2133 tiếng / 194 tiếng/phút ≈ 659.7s raw, +55s đệm/dựng ≈ **11:55**. Mốc tốc độ đo của scratch Rev 2.3 (463,28s / 1.498 tiếng); chưa đo Rev 2.6. Không cố kéo tới 15 phút nếu làm loãng truyện.
- **Số đo giọng thật:** Chưa đo; test cả mạch kể + lời bình, đặc biệt Cảnh 3–6.
- **Vector độ dài câu (`check_narration.py --lang vi`, `201` câu):** dài nhất `25` tiếng (`< 35`, `NR-5 PASS`); `NR-3`, `NR-4`, `NR-9`, `NR-10` `PASS`; `6` mục `REVIEW` advisory (`NR-1`, `NR-2`, `NR-6`, `NR-7`, `NR-8`, `NR-11`). Không kế thừa kết quả nghe từ Rev 2.3.
- **Mở đầu:** Cold open vị khách và tiếng trong chum; lời hứa là truyện đi từ kho vàng đến nguy hiểm trong nhà. Cảnh 7 giải đáp tiếng nói; Cảnh 9 trả payoff Morgiana, chỉ ghi công ngắn, không dạy lịch sử văn bản.

### 1b. Giọng kể AMN-16 — Bình luận có quan điểm, meme có mục đích

**Owner direction 16/12/2026: Story-led / Entertainment-first.** Long là câu chuyện trọn vẹn: hook bằng tình tiết, nhập vai qua hành động, căng–thả, narrator có duyên; tri thức chỉ xuất hiện khi làm rõ tình tiết/payoff. Không có chương khảo cứu riêng. Short 60–90s là đoạn trailer Cassim mắc kẹt (trích chọn từ Cảnh 4–5), dừng trước kết cục, gắn related video Long; không tóm tắt cả truyện. Phiên bản trailer riêng được tạo lại, không dùng profile thông tin Aladdin cũ.


**Owner override 2026-12-16:** bỏ giới hạn "không meme hiện đại" của bản cũ. Giữ logic kể chuyện, nhưng tăng sự hóm hỉnh và góc nhìn của người kể. Đây không phải giọng thuyết minh tư liệu AMN-13 hoặc UI học tiếng Anh AMN-15.

- **Vai người kể:** một người bạn đọc truyện cùng khán giả, biết ngạc nhiên, bênh hoặc chê hành vi, liên hệ chuyện đời thường, không chỉ tường thuật. Có thể xưng “tôi”, gọi “các bạn”; dùng “theo tôi”, “nói thật”, “tin tôi đi” khi đưa nhận định thực sự.
- **Cách đưa meme:** hành động → nhận xét/so sánh bất ngờ → quay lại hệ quả. Không phá logic, không bắt nhân vật cổ đại nói slang; ngôn ngữ hiện đại chỉ thuộc người kể. Mật khẩu, bảo mật, đăng xuất, quên mật khẩu tạo chuỗi callback; còn “flex”, “rén”, “tất tay”, “bay màu”, “tự hủy”, “trùm cuối”, “vote” gợi chất trò chuyện của khán giả Việt.
- **Góc nhìn:** không mặc định Ali Baba thiện tuyệt đối; có vận may, nhưng thiếu cảnh giác. Cassim đã tham còn lo tối đa vận chuyển, quên cái đơn giản nhất. Morgiana quan sát và hành động, khiến người kể đặt lại câu hỏi ai mới thực sự là nhân vật chính.
- **Van điều tiết:** không đặt meme tại đoạn thi thể, tang lễ, cái chết hoặc giải phóng nô lệ; khi chuyển tới mất mát, đột ngột dừng sự khôi hài. Không tâng bốc bạo lực. Nguồn lịch sử rõ ràng, ghi công đúng; có thể nhận xét nhưng không biến giả thuyết thành dữ kiện.
- **Không áp quota meme theo phút:** ưu tiên punchline có nguyên nhân từ cảnh; nếu câu hài không tạo góc nhìn mới, cắt. Đọc thử nguyên đoạn để kiểm câu đùa đến đúng thời điểm, không nhấn “từ meme” như từ khóa.

**Tham khảo định hướng sáng tạo (không phải nguồn lịch sử E):**
- Văn Vở, trang kênh chính thức: https://www.youtube.com/@xinchaotoilavanvo — tự định vị bình luận, đánh giá, nhận xét văn học, sử thi, thần thoại. Tham khảo nguyên tắc có tiếng nói người kể, không sao chép kịch bản.
- Phỏng vấn Nguyễn Văn Linh/Vui Vẻ, Dân trí, 09/08/2025: https://dantri.com.vn/cong-nghe/bi-quyet-don-gian-cua-genz-xay-10-kenh-youtube-dat-chong-nut-bac-20250805222242346.htm — định hướng nội dung nhẹ nhàng, giải trí, dễ hiểu như bạn bè trò chuyện. Chỉ đối chiếu mô tả kênh và bài phỏng vấn công khai; chưa xem/transcribe đủ video mẫu để kết luận từng thủ pháp của họ. Các lời bình, running joke và cấu trúc câu trong script này do AMN-16 xây riêng.


**Meme & Cultural Relevance Pass (MF-01..MF-06) — nghiên cứu ngày 16/12/2026, ngoài hệ nguồn lịch sử E**

Phạm vi: truy vấn nhóm Facebook công khai, TikTok và Threads bằng web search; Facebook/TikTok trả robots.txt, Threads không trả bài nhóm đủ xác minh. Không có mẫu bài đăng group được đọc trực tiếp, không khẳng định tần suất trong cộng đồng cụ thể. Dùng nguồn tổng hợp có ngày cập nhật rõ và kiểm ngữ cảnh, bổ sung lời đùa nguyên bản; không lấy footage/âm thanh meme có bản quyền.

| Mã & ID | Cụm chọn | Ngữ cảnh và quyết định |
| :--- | :--- | :--- |
| MF-01 / T021 | nhiệm vụ hệ thống | Công việc đốn củi bình thường đối lập phần thưởng bất ngờ; đặt như setup, chưa tiết lộ kho. |
| MF-02 / T063 | bá khí | Ca ngợi mỉa sự tự tin quá mức của Cassim trước lỗi quên một từ. |
| MF-03 / T074 | dữ liệu không khớp với server gốc | Biến tấu thành thông báo mật khẩu sai, không gán nghĩa nói dối cho nhân vật. |
| MF-04 / T106 | cổ điển, tôn trọng | Khen mẹo đơn giản làm mất giá trị dấu phấn; không đặt ở câu chết. |
| MF-05 / T144 | cơ địa khó thất nghiệp | Châm biếm sự đổi nghề giả danh, không tán dương hành vi nguy hiểm. |
| MF-06 / T146 | dịch cabin | Giải thích ý ngầm trong đề nghị không ăn muối; hạ tông, không cười. |

Nguồn cập nhật:
- Tuổi Trẻ, 14/12/2026, tổng hợp slang năm 2026 (MF-01..06): https://tuoitre.vn/nam-2026-co-gi-hot-diem-danh-nhung-cau-noi-trend-trieu-view-phu-song-mang-xa-hoi-100261213201422655.htm
- Kênh14, 10/12/2026, Young Slang 2026 (MF-02,04,05,06): https://kenh14.vn/ba-khi-dich-cabin-ferrari-cu-van-la-ferrari-duong-dua-young-slang-2026-nong-len-dau-la-cum-tu-viral-nhat-215261210204412187.chn
- Thời báo Văn học Nghệ thuật, 16/12/2026, tổng hợp trend cuối tháng 11–đầu tháng 12, ghi nhận hài deadpan và chơi chữ vô tri: https://giaitri.thoibaovhnt.com.vn/10-trao-luu-cang-du-cang-cuon-tren-mxh-2026-khi-gen-z-bien-moi-khoanh-khac-thanh-san-choi-sang-tao-1436067.html — tham khảo thủ pháp, không sao chép câu đùa hay diễn viên.
- Loại các trend HDPE, ảnh chế, câu thoại trích từ clip, vì không giúp tình tiết. Các joke review dịch vụ (T007/040), kế toán/thẩm định (T048/052), lỗi bảo mật (T057), đơn hàng (T125) và cân nhắc người duyệt khách (T158) là lời bình mới, không phải meme được xác nhận viral. T133 ghi nhận Morgiana chân thành, giảm tiếng lóng tại ranh giới trả tự do.

**Chốt biên tập:** giữ 9 cảnh/173 ID/6 thoại, thêm punchline đến từ nguyên nhân–hệ quả; không thêm trend chỉ để đủ số. Ưu tiên scratch nghe liền cụm, kiểm phát âm và callback, không nhấn từ trend như quảng cáo.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Cảnh 1..8 là chuyển kể dựa E-01; lời thoại tái sáng tác, không phải trích nguyên văn. So sánh/meme của narrator là lời bình hiện đại, không dựng làm chi tiết lịch sử. Dữ kiện lịch sử / nghiên cứu Cảnh 9 gắn mã E; thẻ không đọc. -->

- **Quy ước:** Ali Baba được gọi là anh xuyên suốt; Cassim là ông ở đoạn đối đầu; Morgiana là cô. Không thay đổi thời đại/ngoại hình nhân vật chỉ vì đổi cảnh. Vật đựng dầu dùng chum theo quy ước chuyển kể, không mô tả như hiện vật lịch sử.

### Cảnh `01` (`00:00–00:48` · `T001–T012` · `135` tiếng · ngoại suy scratch, chưa khóa) — Vị khách đến vào buổi tối
- **Tín hiệu hình ảnh (Visual Cue):** Sân tối, bình dầu cầm tay, hàng chum, một góc nhìn gần của Morgiana *(Mục tiêu dựng: Chừa khoảng lặng sau giọng nói; chưa cho thấy người trong chum hoặc mặt tên thủ lĩnh; cắt về ban ngày.)*
- **Tín hiệu âm thanh (Audio Cue):** T001–003: nền sân tối, tiếng gõ cửa và chân la xa; T004 giảm nền, T005 giọng gần và khép kín, im 1,0 s. T007 deadpan rất ngắn. T009–011 nhấn nghịch lý và câu hỏi về vị khách, không lời hứa khảo cứu; T012 cắt âm ban ngày.
- **Lời dẫn (Narration):**
  > Một người buôn dầu gõ cửa xin ngủ nhờ. Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân.
  > Đêm xuống, một cô gái ra sân lấy dầu. Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm:
  > — Đã đến lúc chưa?
  > Cô đứng sững. Chum dầu biết nói. Tôi chưa gặp mặt hàng nào chăm tương tác với khách thế này.
  > Ali Baba không biết mình vừa đón ai vào nhà.
  > Đúng rồi, đây là Ali Baba và bốn mươi tên cướp. Một câu thần chú mở được cửa kho vàng, nhưng chưa chắc đóng được mọi rắc rối. Làm sao một người đốn củi lại rước vị khách kỳ quặc này vào nhà?
  > Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.

### Cảnh `02` (`00:48–01:33` · `T013–T022` · `136` tiếng · ngoại suy scratch, chưa khóa) — Hai anh em, hai số phận
- **Tín hiệu hình ảnh (Visual Cue):** Hai sinh hoạt song song: cửa hàng Cassim và Ali Baba buộc củi lên lừa *(Mục tiêu dựng: Tạo đối lập bằng hành động và tài sản, không dùng caption dạy đạo đức; tiếng vó ngựa dẫn cảnh.)*
- **Tín hiệu âm thanh (Audio Cue):** T013–020: âm thanh đời thường thưa, tiếng tiền/nhát củi theo hình nếu có; T021 rút nhạc một nhịp cho punchline nhiệm vụ hệ thống; T022 tiếng vó ngựa từ xa làm cầu âm sang cảnh 3. Không thêm âm game mặc định.
- **Lời dẫn (Narration):**
  > Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao. Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị.
  > Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch. Ali Baba cưới một người phụ nữ cũng nghèo như mình. Anh có ba con lừa, sống bằng nghề đốn củi.
  > Một người sáng ra đếm tiền. Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi. Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình.
  > Nhiệm vụ hệ thống hôm ấy vẫn là đốn củi. Phần thưởng thì hơi vượt mô tả công việc.
  > Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.

### Cảnh `03` (`01:33–03:09` · `T023–T045` · `289` tiếng · ngoại suy scratch, chưa khóa) — Thứ đáng giá hơn cả vàng
- **Tín hiệu hình ảnh (Visual Cue):** Tán lá nhìn xuống vách núi; bụi cây, cửa đá, ánh sáng kho báu *(Mục tiêu dựng: Thứ tự thấy/nghe/hiểu đúng theo góc nhìn Ali Baba; khán giả được thấy điều kỳ diệu cùng nhân vật.)*
- **Tín hiệu âm thanh (Audio Cue):** T023–028: gió lá, vó ngựa xa, hạ nền trước T029; T030 ma sát cửa đá; T033–037 giữ room tone và góc nhìn, không chen meme. T038–040 một câu bình bảo mật, giảm nền sau T040 để T041 vàng hiện ra; T043 deadpan rồi dẫn đồng tiền T045.
- **Lời dẫn (Narration):**
  > Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá. Đoàn kỵ sĩ dừng lại gần đó. Đếm đến bốn mươi người, Ali Baba bỗng thấy làm người hướng nội cũng có lợi. Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi.
  > Họ buộc ngựa rồi tiến về phía vách núi.
  > Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng:
  > — Vừng ơi, mở ra!
  > Một cánh cửa mở ra giữa vách đá. Từng người biến mất vào trong. Đóng lại cái là vách núi trông như chưa từng có cửa.
  > Ali Baba vẫn nép trên tán cây. Một lúc sau, cánh cửa mở lần nữa, từng người lần lượt trở ra. Trước khi rời đi, tên thủ lĩnh quay lại phía vách đá và nói:
  > — Vừng ơi, đóng lại!
  > Tiếng vó ngựa xa dần. Ali Baba trèo xuống, bước đến sát vách đá. Nhìn từ bên ngoài, chẳng có gì giống một lối vào. Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
  > Anh thử lặp lại câu thần chú. Cửa mở thật. Năm sao trải nghiệm, một sao bảo mật.
  > Ánh sáng từ trên cao rọi xuống. Trước mắt anh là những đống vàng bạc, cuộn vải quý và túi tiền chất đầy hang.
  > Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
  > Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca.
  > Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho. Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.

### Cảnh `04` (`03:09–04:30` · `T046–T064` · `241` tiếng · ngoại suy scratch, chưa khóa) — Món đồ mượn của người chị dâu
- **Tín hiệu hình ảnh (Visual Cue):** Đồng vàng; chiếc đong; mắt chị dâu; phản ứng của Cassim; đoàn la chuẩn bị rời thành *(Mục tiêu dựng: Để đồng tiền tự bật mí; T057 là lời bình chốt bằng cắt phản ứng. Nếu dùng graphic gag, tạo mới và giữ mỹ thuật thống nhất; không chèn meme ảnh/clip có bản quyền.)*
- **Tín hiệu âm thanh (Audio Cue):** T046–055: tiếng xu và đấu gỗ nhỏ; T048 một câu kế toán, T049–051 nối nhu cầu đong vàng. Im trước T056, T057 chốt ngắn ở voice trần; T063 bá khí không fanfare; T064 chuyển tò mò sang hang.
- **Lời dẫn (Narration):**
  > Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
  > Hai người bắt đầu đếm. Hai vợ chồng vừa thoát nghèo đã phải làm kế toán, mà không ai được trả lương. Anh muốn chôn tiền cho kín. Vợ anh muốn đếm cho hết, nhưng số vàng nhiều đến mức đếm tay chẳng xuể.
  > Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo. `[E-01]`
  > Chị dâu nghe xong lập tức chuyển từ cho mượn đồ sang thẩm định tài sản nhà bên. Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu? Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu. Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy:
  > Một đồng tiền vàng.
  > Bí mật trị giá cả kho vàng, bị lộ vì đúng một đồng. Lỗi bảo mật ở khâu người dùng.
  > Sáng hôm sau, Cassim tìm đến nhà em. Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình. Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu.
  > Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng. Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay.
  > Nhìn ông anh chuẩn bị xuất phát, đúng là bá khí. Chỉ cần nhớ một thứ bé tí: tên hạt vừng.

### Cảnh `05` (`04:30–06:12` · `T065–T092` · `303` tiếng · ngoại suy scratch, chưa khóa) — Một từ biến mất
- **Tín hiệu hình ảnh (Visual Cue):** Kho vàng dần tối, tay người cố mở cửa, đá đóng, đoàn la không có người chủ trở về *(Mục tiêu dựng: Tạo nhịp thử sai, có thể graphic chữ mật khẩu theo ngôn ngữ thiết kế riêng. Dừng hài trước khi cướp trở lại; cái chết kể gián tiếp, đám tang chuyển trọng tâm sang Morgiana.)*
- **Tín hiệu âm thanh (Audio Cue):** T065–069: room tone hang, tiếng đá rồi khô; T069→070 im 0,6–1,0 s; T074–075 chốt running joke, tắt chất hài từ T076. T078 tiếng vó ngựa vọng xa, T079 nghiêm; T080–092 tránh mọi cue hài, không đặc tả cái chết.
- **Lời dẫn (Narration):**
  > Cassim tìm thấy vách đá, đọc mật khẩu. Cửa mở rồi khép lại sau lưng ông.
  > Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu. Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
  > — Lúa mạch ơi, mở ra!
  > Không có gì xảy ra.
  > Cassim thử lại. Lúa mì. Rồi cả một danh sách ngũ cốc. Dữ liệu không khớp với server gốc. Truy cập bị từ chối. Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
  > Mới phút trước ông còn lo không đủ rương. Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ.
  > Rồi bên kia vách đá vọng lại tiếng vó ngựa.
  > Băng cướp đã trở về. Cassim vẫn chưa tìm được đường ra.
  > Tối hôm đó, Cassim không về nhà. Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm. Người em đến hang và phát hiện Cassim đã bị giết.
  > Ali Baba đưa thi thể anh trai về thành. Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi. Những câu hỏi ấy có thể dẫn thẳng về hang kho báu.
  > Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim.
  > Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh. Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng.
  > Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim. `[E-01]`
  > Tưởng mọi chuyện đã khép lại. Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất.
  > Chúng biết còn một người nữa giữ bí mật.

### Cảnh `06` (`06:12–07:23` · `T093–T109` · `211` tiếng · ngoại suy scratch, chưa khóa) — Một con phố toàn những dấu giống nhau
- **Tín hiệu hình ảnh (Visual Cue):** Một dấu đơn độc → hai dấu → cả phố có dấu *(Mục tiêu dựng: Hình ảnh làm reveal; khán giả hiểu mẹo từ hành động trước lời xác nhận. Màu phấn khác biệt ở lần thử thứ hai.)*
- **Tín hiệu âm thanh (Audio Cue):** T096–103: phấn cọ gỗ từng dấu, ngắt 0,3–0,5 s trước T102; T103 giảm nền cho punchline. T106 nhịp nhẹ giữa hai câu; không nhạc chiến thắng. T104/T107 tuyệt đối tắt cue hài; T108–109 bước chân/hơi gió, chuyển suspense.
- **Lời dẫn (Narration):**
  > Một tên cướp vào thành dò hỏi. Hắn gặp người thợ giày Baba Mustapha, người có tay nghề tốt và kỹ năng giữ bí mật thì hơi khiêm tốn. Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa.
  > Morgiana bước ra ngoài và trông thấy dấu phấn. Cô không biết ai để lại, càng không biết để làm gì.
  > Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén?
  > Morgiana cầm một viên phấn rồi bước sang những căn nhà bên cạnh.
  > Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa. Rồi nhìn sang cánh thứ hai. Ơ, cánh bên kia cũng có.
  > Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục.
  > Tên do thám bị giết vì thất bại. Một tên khác thử đánh dấu bằng màu khác. Morgiana nhìn thấy, lại cho cả phố đổi màu theo. Cổ điển, tôn trọng. Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng.
  > Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà.
  > Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ.

### Cảnh `07` (`07:23–08:54` · `T110–T134` · `269` tiếng · ngoại suy scratch, chưa khóa) — Tiếng người trong chiếc chum
- **Tín hiệu hình ảnh (Visual Cue):** Trở lại bố cục cold open; bóng chum; Morgiana đáp lời, ánh đèn *(Mục tiêu dựng: Tái sử dụng bố cục mở đầu có chủ đích, mở rộng thông tin mới. Không quay cận hoặc tái hiện thao tác gây chết người; chuyển qua đèn, bóng đêm và phản ứng buổi sáng.)*
- **Tín hiệu âm thanh (Audio Cue):** T110–116: sân đêm yên, đèn tắt, tiếng chân và bình gốm nhẹ; T117 cùng âm sắc T005, T119–122 nén giọng, im sau Chưa. T123–124 kéo tiếng từ xa, T125 voice trần, không SFX chốt đơn. T127–132 tắt chất hài, T133 chân thành, T134 chuyển mối nguy.
- **Lời dẫn (Narration):**
  > Trở lại với vị khách và đoàn la ở đầu câu chuyện. Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân.
  > Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ. Trong bếp, Morgiana vẫn còn việc phải làm.
  > Ngọn đèn tắt mà dầu trong nhà cũng đã cạn. Tay cầm bình, Morgiana đi dọc hàng chum trong bóng tối. Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
  > — Đã đến lúc chưa?
  > Morgiana đứng sững. Cô hiểu kẻ trong chum đã nhận nhầm mình. Hắn đang chờ hiệu lệnh. Nếu trả lời sai, cô sẽ để lộ mình đã phát hiện ra bí mật.
  > Cô trả lời thật khẽ:
  > — Chưa.
  > Cô đi tiếp. Từ chiếc chum bên cạnh lại có tiếng hỏi. Rồi tiếng hỏi vang lên từ những chiếc chum khác nữa.
  > Một chum dầu, ba mươi bảy chum có người. Tỉ lệ hàng đúng mô tả: một trên ba mươi tám. Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
  > Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu. Cả ba mươi bảy tên cướp đều chết. Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn. `[E-01]`
  > Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ. Anh cứ tưởng mình chỉ đón một thương nhân qua đường.
  > Để đền đáp, Ali Baba trả tự do cho cô.
  > Tới đây mới thấy ai là người thực sự gánh cả gia đình này. Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.

### Cảnh `08` (`08:54–11:02` · `T135–T164` · `391` tiếng · ngoại suy scratch, chưa khóa) — Vị khách không ăn muối
- **Tín hiệu hình ảnh (Visual Cue):** Bữa tối, đĩa thức ăn, muối, Morgiana nhận mặt khách, tiết tấu điệu múa *(Mục tiêu dựng: Muối là manh mối, không minh họa bạo lực. Dừng nhạc, cắt sang phản ứng Ali Baba rồi tiết lộ con người thật của vị khách.)*
- **Tín hiệu âm thanh (Audio Cue):** T135–140 tiếng bàn ăn; T141–142 chỉ một lời bình bếp núc; T143 nhận diện vị khách, T144 joke ngắn rồi T145–147 hạ tông. T150–153 trống diegetic, tăng căng và ngừng khớp T153; im trước T154. T154–157 nghiêm, T158 bình luận sau reveal; T163–164 lắng để chuyển payoff.
- **Lời dẫn (Narration):**
  > Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain. Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba. `[E-01]`
  > Một hôm, Ali Baba mời người bạn mới đến dùng bữa. Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối. `[E-01]`
  > Ali Baba nhiệt tình chiều khách. Anh bảo Morgiana nấu lại vài món.
  > Morgiana phải quay lại bếp, trong khi hai cha con vẫn trò chuyện với khách. Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
  > Vừa bưng món ăn lên, cô nhận ra người đã đến nhà với ba mươi tám chiếc chum.
  > Hóa ra người buôn dầu giờ chuyển sang buôn vải. Cơ địa khó thất nghiệp thật.
  > Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách. Dịch cabin cho dễ hiểu: hắn muốn ngồi cùng bàn, chứ không muốn bị ràng buộc với chủ nhà. Cô còn thấy một con dao giấu dưới áo hắn. `[E-01]`
  > Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai. Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn. `[E-01]`
  > Tiếng nhạc nổi lên. Morgiana cầm dao múa theo nhịp trống. Vị khách vẫn ngồi đó, tưởng mình chỉ đang thưởng thức một màn mua vui.
  > Bất chợt, tiếng trống ngừng lại. Tên thủ lĩnh ngã xuống.
  > Ali Baba hoảng hốt. Anh tưởng Morgiana vừa giết một vị khách vô tội. Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu.
  > Ali Baba quả có duyên với kho vàng. Riêng việc duyệt khách, theo tôi, nên giao cho Morgiana. Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người.
  > Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana. Một năm sau, Ali Baba mới dám trở lại hang. Kho báu vẫn còn, và bí mật được truyền cho con cháu. `[E-01]`
  > Vàng còn nguyên. Nhưng thứ giúp cả gia đình ấy bình yên lại chẳng nằm trong hang. Nhìn lại từ đầu, có một người mà tôi nghĩ chúng ta đã suýt bỏ quên.

### Cảnh `09` (`11:02–11:55` · `T165–T173` · `158` tiếng · ngoại suy scratch, chưa khóa) — Người đứng ngoài tên truyện
- **Tín hiệu hình ảnh (Visual Cue):** Callback 3–4 hình hành động Morgiana (dấu phấn, chum, bữa tối) và kho vàng của Ali Baba. Chỉ một insert chữ ngắn ghi công Diyab/Galland khi T168–169; giữ mạch truyện. Màn nguồn độc lập, tài liệu khảo cứu chuyển xuống §2d / phần mô tả, không đọc.
- **Tín hiệu âm thanh (Audio Cue):** T165–167: hình callback đồng vàng, dấu phấn, chum; giọng ấm, chừa 0,3–0,5 s sau bài tập nhóm. T168–169: thông tin ghi công ngắn, không đổi tông thành tài liệu; có thể hiện chữ tên người kể. T170–172 trở lại hình Morgiana, T172 deadpan nhẹ. T173 hỏi tự nhiên; màn nguồn/ghi công không đọc tràn tiếng, chừa khoảng cuối.
- **Lời dẫn (Narration):**
  > Các bạn thử tính xem, ai đã cứu cả gia đình này?
  > Ali Baba có mật khẩu của kho vàng. Morgiana thì nhìn ra những thứ anh bỏ sót.
  > Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
  > Điều thú vị là ngay trong một ghi chép sớm về truyện, tài trí Morgiana đã nằm trong nhan đề. `[E-02]`
  > Hanna Diyab kể câu chuyện ấy cho Antoine Galland ở Paris năm một nghìn bảy trăm lẻ chín. `[E-02]`
  > Họ xứng đáng được ghi công. Nhưng chi tiết khiến tôi nhớ nhất vẫn là cô gái ấy.
  > Chỉ vì đi lấy dầu vào một đêm, cô phát hiện bí mật mà cả nhà không ai hay biết.
  > Nếu hôm ấy người ra lấy dầu là Ali Baba, tôi không chắc anh còn dịp mở kho vàng lần nữa.
  > Nếu được đặt lại tên truyện, bạn sẽ chọn Ali Baba hay Morgiana?

---

## 2b. Kiểm toán Giả định Khán giả & Lỗi cần xử lý ngay (`AA-01`..`AA-24` & Kế hoạch Fix)

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu và liệt kê đúng các điểm cần fix khi bắt đầu chỉnh từ video này. -->

| Mã | Vị trí | Nhận định và phần đã sửa Rev 2.6 | Mức | Trạng thái / điều kiện đóng |
| :--- | :--- | :--- | :---: | :--- |
| AA-01 / AA-03 | Cảnh 1, 7, 9 | Chủ đề quen nhưng không mặc định người xem đã biết. Cold open nối trực tiếp Ali Baba, T007 là nhận xét người kể, tránh lời giới thiệu học thuật dài; Cảnh 7 phát hiện từ góc nhìn cô gái, không nói trước 37 chum chứa người. Cảnh 9 trả payoff Morgiana và ghi công ngắn, không đổi thể loại. | High | Đã sửa văn bản; nghe thử hook và payoff cùng hình. |
| AA-02 / AA-12 | Cảnh 4, 5, 7, 8 | Giải nghĩa cái đấu ngay lần đầu (đong thóc gạo); phân biệt đong và cân. Bổ sung cánh cửa khép sau Cassim, đóng hang khi Ali Baba rời; dùng anh cho Ali Baba, ông cho Cassim, cô cho Morgiana. | Medium | Đã sửa hai file; kiểm hình không nhầm la/lừa, dụng cụ đong/cân. |
| AA-03 / AA-07 | Cảnh 6–8 | Khôi phục quan hệ nguyên nhân: người thợ giày dẫn lần đường, Morgiana lặp mẹo dấu phấn; không ăn muối là manh mối trong thế giới truyện, không khẳng định tập tục toàn vùng. Giữ việc Morgiana trả lời tiếng trong chum và thái độ của Ali Baba tại bữa tối. | High | Sửa lời; storyboard phải cho thấy dấu phấn, tiếng trong chum, bữa ăn không muối. |
| AA-11 / PB-L3 | Cảnh 9 | E-01/E-02 kiểm phần liên quan online; E-03 thông tin xuất bản; E-04 quan điểm của Mahdi qua Newman; E-05 abstract bối cảnh. Phân biệt lần kể sớm nhất được ghi nhận với nguồn gốc tuyệt đối; ghi tên Morgiana trong nhan đề (diễn ý từ E-02). | High | Chưa đóng: lưu Evidence, đối chiếu scan/ấn bản và lập 02_SOURCE_DOSSIER.md trong repo. |
| AA-22 / RULE-05-PRONUNCIATION | 05/05b | Hook T009 đã thay thành tên truyện; năm tháng đọc bằng chữ, bỏ tên học thuật không còn thoại, giữ tên Latin, chưa đưa phiên âm tùy tiện vào TTS. 173 ID, 6 thoại, sạch tag, text sạch từ §4 Single-Stream khớp script. | Medium | Đã kiểm text trực tiếp; kiểm tên riêng bằng audio thật. |
| AA-23 | Toàn bộ / 05b | Ước tính không phải đo; timeline chia lại bằng số tiếng và khoảng đệm, cue theo beat, gồm cả aside, deadpan, running joke và chuyển nghiêm. Từng file một câu vẫn cần đọc có ngữ cảnh; scratch VO A/B K1/K2 để nghe độ liền mạch. | High | Chưa đóng: owner chốt giọng, nghe toàn cảnh, đo và khóa timeline. |
| Narrator POV / Humor | Cảnh 1–9 | Thêm lời bình rõ ràng ở tình huống bảo mật, chuyện làm thuê, flex/hóng chuyện, đổi thực đơn và vai trò Morgiana; tránh joke tại tang lễ/kết cục bạo lực. Từ meme là giọng narrator, không phải sự kiện. | High | Đã sửa lời và cue; kiểm độ duyên bằng scratch VO, cắt câu đùa không hiệu quả. |
| AA-07 / Layer 6 | Storyboard | 9 cảnh là phân đoạn kể, không phải 9 hình. `Production-Standard §1.3` là tham chiếu nhịp; số shot quyết theo beat, không kéo mọi hình về 10–15 giây nếu hại nhịp. Cảnh 1/7 cần cùng không gian/cast; cảnh 3 cần kỳ ảo; Cảnh 9 ưu tiên callback hình truyện, màn nguồn riêng. | Medium | Handoff sau khi khóa source + scratch VO. |

**Lưu ý phạm vi:** Đây là audit tập trung trên hai tài liệu đã cung cấp, không giả lập việc chạy đủ bộ AA-01..AA-24 hay kiểm toàn bộ repo.

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & 8 Chiều Nghệ thuật · [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc văn bản toàn bài):** Cảnh 1 dẫn vào câu chuyện thay vì nói trước kết quả; Cảnh 7 nối chính xác lời thì thầm đã gieo, lúc này bổ sung Morgiana, hiệu lệnh và số người trong chum; Cảnh 9 đi từ câu hỏi người kể về tên truyện, chốt đóng góp Morgiana, ghi công ngắn rồi quay về chính nhân vật. Nhịp được kiểm theo từng đoạn, không theo từng câu đứng riêng.
- **Expressive Read (phân tích biểu cảm trên văn bản):** Đọc như đang kể lại cho bạn nghe: câu bình thường hơi thay độ cao/nhịp; sau punchline có một nhịp nhỏ rồi nối vào sự kiện. Câu ngắn nối theo cụm ý, tránh ngắt cuối mọi tệp. Dừng có chủ ý ở đồng vàng, mật khẩu sai, tiếng trong chum, muối, trống dừng và tiêu đề truyện. Chưa nghe VO thật; chưa kết luận chất lượng diễn xuất.

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Điểm cần tinh chỉnh khi fix (nếu có) | Trạng thái |
| :--- | :--- | :--- | :---: |
| Narrative Connectivity | Làm rõ cửa khép, khâu đấu → đồng tiền → bí mật, hai lần đánh phấn, vị khách → nhận mặt; Cảnh 8–9 không lặp cùng kết luận. | Text reviewed | [ ] |
| Natural Spoken Language | Khẩu ngữ gọn hơn, đại từ nhất quán, thuật ngữ giải nghĩa tại chỗ, nhịp theo đoạn. | Text reviewed; cần nghe | [ ] |
| Narrator Personality | Người kể gần gũi, có quan điểm; dùng câu bình về chuyện đi làm, bảo mật, khẩu vị, vai trò Morgiana; giữ độ chân thành khi kể nguồn và mất mát. | Text reviewed; cần nghe | [ ] |
| Emotional Range | Bí ẩn → đùa có duyên → kỳ ảo → cà khịa nhẹ → nghiêm → đấu trí → hồi hộp → thở phào → lắng. Chủ động tắt chất đùa khi stakes lớn. | Cue trong 05b; cần thử | [ ] |
| Entertainment Value | Nhìn thấy kết quả qua chi tiết: lưng lừa nặng, đấu đong, đổi mật khẩu, phố toàn dấu phấn, khách không muối. | Text reviewed | [ ] |
| Humor & Wit | Running joke khóa/mật khẩu, kế toán, cơ địa khó thất nghiệp, trùm cuối, chuyện bếp núc; lời bình tạo thêm nghĩa, không pha trò ở cái chết/nô lệ. | Text reviewed | [ ] |
| Setup, Payoff & Callback | Gieo tiếng nói trong chum, trả sau; trả callback cửa hang và chiếc chum; nhan đề Morgiana chỉ làm sâu payoff. | Text reviewed; source dossier mở | [ ] |
| Performability | T001..T173 vẫn một tệp/ID, có cue theo beat, điểm ngắt ngoài tệp; tên riêng giữ Latin, chờ kiểm âm. | Chưa nghe | [ ] |

---

## 2d. Ghi chú Sản xuất, Nguồn đối chiếu & Publish Pack gợi ý (Rev 2.6)

### A. Quy tắc an toàn nội dung & quyền sử dụng (Rev 2 §3)
- Định vị người lớn bằng trải nghiệm kể chuyện và bình luận có chiều sâu; không dùng tạo hình Disney, clip meme, audio trend chưa rõ quyền hay sao chép chuyển thể hiện đại; graphic gag tự thiết kế.
- Bạo lực diễn đạt gián tiếp, không đặc tả thi thể, dầu sôi, vết thương; không pha trò ở khoảnh khắc có người chết.
- Thân phận Morgiana là nô lệ trong văn bản cổ, không mặc nhiên là chuẩn đạo đức hiện đại.
- Tư liệu thật phải kiểm quyền từng ảnh/trang số hóa; AI tái hiện phải phân biệt rõ với tư liệu lịch sử; rà yêu cầu Altered Content khi đăng. Xác định nhãn đối tượng dựa trên toàn bộ nội dung/cách trình bày, lập bản ghi lý do riêng (`R-48`), không coi giọng trưởng thành là điều kiện đủ.

### B. Bảng nguồn đối chiếu tạm (`E-01..E-05` — Chưa lưu cục bộ trong `Docs/Evidence/`)
| ID | Nguồn trong Rev 2 §4 | Công dụng / giới hạn | Trạng thái kiểm chứng |
| :--- | :--- | :--- | :--- |
| `E-01` | Antoine Galland, *Les Mille et Une Nuits*, «Histoire d'Ali Baba et de quarante voleurs exterminés par une esclave», bản Le Normant 1806, tập 6, tr. 342–432 ([bản văn số](https://fr.wikisource.org/wiki/Les_Mille_et_Une_Nuits/Histoire_d%E2%80%99Ali_Baba)) | Xương sống cốt truyện, 10 con la, Baba Mustapha, dấu phấn, thương nhân dầu, trả tự do, không ăn muối, con trai kết hôn, trở lại hang sau 1 năm. Không gắn nhãn ảnh bản 1806 là bản in 1717. | Đã đối chiếu các đoạn liên quan trên bản số; chưa lưu Evidence |
| `E-02` | Ulrich Marzolph, «The Man Who Made the Nights Immortal: The Tales of the Syrian Maronite Storyteller Ḥannā Diyāb», *Marvels & Tales* 32(1), 2018 ([PDF](https://wwwuser.gwdguser.de/~umarzol/files/115Marzolph_Diyab_Immortal.pdf)) | Ngày `27/5/1709`, tập `11.1`, tên ghi chép nhấn mạnh tài trí Murjāna, chưa có truyền bản Ả Rập sớm hơn được xác nhận. | Đã đối chiếu bảng/mục 12 (tr. 123); chưa đọc nhật ký gốc/lưu Evidence |
| `E-03` | Duncan B. Macdonald, «Ali Baba and the Forty Thieves in Arabic from a Bodleian MS», *JRAS* 42(2), 1910 ([DOI](https://doi.org/10.1017/S0035869X00039575), [Cambridge](https://www.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/abs/ix-ali-baba-and-the-forty-thieves-in-arabic-from-a-bodleian-ms/E643039A9A2BBA4A6C3F1E64BE6CB4DA)) | Xác nhận công bố văn bản Ả Rập năm 1910; không coi là bằng chứng nguồn độc lập tiền Galland. | Đã kiểm thông tin xuất bản và extract Cambridge; chưa đọc toàn văn/lưu Evidence |
| `E-04` | Daniel L. Newman, «Wandering Nights: Shahrazad’s Mutations» ([kho Durham](https://durham-repository.worktribe.com/OutputFile/1666290), [bản đọc thay thế](https://www.academia.edu/113788584/Wandering_Nights_Shahraz%C4%81d_s_Mutations)) | Đối chiếu tranh luận Jean Varsy và Muhsin Mahdi (không khẳng định mọi tranh luận đã ngã ngũ). | Đã kiểm đoạn về Varsy/Mahdi qua bản tìm được; chưa đọc toàn bộ/lưu Evidence |
| `E-05` | Ruth B. Bottigheimer, «East Meets West: Hannā Diyāb and 'The Thousand and One Nights'», *Marvels & Tales* 28(2), 2014 ([trang tạp chí](https://digitalcommons.wayne.edu/marvels/vol28/iss2/5/)) | Bối cảnh giao thoa truyền thống kể chuyện. | Đã kiểm abstract; nguồn bối cảnh, không dùng làm chứng cứ chi tiết; chưa đọc toàn văn/lưu Evidence |

**Chuyển phần khảo cứu từ VO sang Show Notes (không đọc):** Galland ghi truyện Diyab ngày 27/5/1709; in năm 1717; chưa xác nhận bản chép Ả Rập tiền Galland; Macdonald công bố văn bản Bodleian năm 1910, Mahdi cho rằng dựa trên bản Pháp (còn tranh luận). Không đồng nhất thiếu bằng chứng với truyện chưa từng tồn tại. Xem E-02..E-04. Đưa ghi công đầy đủ vào mô tả/màn nguồn, tránh kéo hậu truyện thành bài giảng.

- **Ghi chú fidelity (Rev 2 §4):** Theo Galland 1806, vật đựng dầu là vật chứa lớn bằng da, bản kể dùng `"chum"` theo hình dung phổ biến; `"cái đấu"` là cách gọi diễn ý dụng cụ đong lượng (mesure), không khẳng định hình dáng chính xác; nhật ký gốc chưa kiểm trực tiếp (ngày & nội dung ghi chép dựa vào `E-02`). E-04 cho thấy còn tranh luận về nguồn bản Varsy, nên chỉ quy nhận định cho Mahdi, không tuyên bố tranh luận đã kết thúc.

### C. Publish Pack gợi ý — Audience-first (Chưa khóa, Rev 2 §5)
- **Tiêu đề A (đề xuất chính):** `Ali Baba và bốn mươi tên cướp — Kho vàng và những vị khách không mời`
- **Tiêu đề B (góc nhân vật):** `Ali Baba và bốn mươi tên cướp: Ai thực sự cứu Ali Baba?`
- **Tiêu đề C (góc khám phá):** `Ali Baba và bốn mươi tên cướp: Câu chuyện bạn tưởng mình đã biết`
- **Cấm dùng:** `"Ali Baba không có trong Nghìn lẻ một đêm"` hoặc `"không có bản gốc"`.
- **Hướng Thumbnail:** Vách đá mở hé, Ali Baba ở vùng sáng, Morgiana và một chiếc chum bí ẩn ở vùng tối; chữ ngắn tùy chọn `"VỪNG ƠI, MỞ RA!"` hoặc không chữ; không trưng bạo lực.
- **Mô tả nháp:** Ali Baba tìm được một kho vàng chỉ bằng vài tiếng thần chú. Nhưng điều gì xảy ra khi bốn mươi tên cướp lần ra bí mật của anh? Nghe trọn mạch truyện dân gian qua một bản kể Việt mới, gặp Morgiana qua những cú lật bất ngờ, sự nhanh trí và lời bình hóm hỉnh. Ghi công Hanna Diyab và Antoine Galland cùng nguồn ở phần mô tả.
- **Tags định hướng:** Ali Baba, Ali Baba và bốn mươi tên cướp, Nghìn lẻ một đêm, Morgiana, kể chuyện dân gian, kể chuyện giải trí.

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái: 🟡 Draft — đã chạy `check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py` trên Rev 2.6; QG-5 chưa PASS do chưa có VO Rev 2.6, `02_SOURCE_DOSSIER.md` và các tầng upstream.*

- [x] `[QG5-CRIT-1]` Pass Log: ghi rõ Rev 2.6, các lượt sửa và giới hạn của kiểm tra.
- [ ] `[QG5-CRIT-2]` Thời lượng Rev 2.6 chưa đo; có scratch Rev 2.3 làm mốc; chờ take mới và 04_STORY_ARCHITECTURE.md.
- [ ] `[QG5-CRIT-3]` Đã gắn E-01..E-05, đối chiếu online phần liên quan; chưa lưu bằng chứng đầy đủ hoặc lập 02_SOURCE_DOSSIER.md.
- [x] `[QG5-CRIT-4]` Không dựng thoại người thật; 6 câu thoại là tái sáng tác truyện dân gian, fidelity ghi rõ.
- [ ] `[QG5-CRIT-5]` Từ điển phát âm cập nhật; chờ nghe take thật.
- [x] `[QG5-CRIT-6]` Cold open và lời hứa kể chuyện có payoff Cảnh 7/9; không chuyển sang bài giảng.
- [x] `[QG5-CRIT-7]` Đối chiếu chuẩn hóa đủ T001..T173: lời sau strip Audio Tags §4 Single-Stream khớp content 05; không tag nguồn, cue hoặc markdown trong payload.
- [ ] `[QG5-CRIT-8]` Đã có câu hỏi cuối và mô tả; chưa khóa nguồn hiển thị / credits.
- [ ] `[QG5-CRIT-9]` Đã sửa khẩu ngữ, logic, narrator POV và chạy `check_narration.py --lang vi` (`NR-5 PASS`, max `25` tiếng, `6` `REVIEW` advisory); còn chờ nghe scratch VO Rev 2.6.
- [ ] `[QG5-CRIT-10]` Audit tập trung §2b, chưa hoàn tất toàn bộ AA và các blocker.
- [ ] `[QG5-CRIT-11]` Văn bản/diễn xuất theo beat đã review; chưa có bản nghe thử cho 8 chiều.

**Handoff:** Text Rev 2.6 là bản đối chiếu hiện tại; 05b đồng bộ ID và lời. Không tái dùng audio bản cũ cho dòng đã thay lời/cue. Không khóa storyboard/render cho tới khi owner duyệt giọng, đo VO theo cảnh và xử lý bằng chứng/upstream.
