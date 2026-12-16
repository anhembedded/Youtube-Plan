# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9 · Rev 2.5 — Narrator Craft, Meme & Sound Pass)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · Giọng kể cho khán giả trưởng thành — *người bạn mê truyện kể lại một tác phẩm, vừa kể vừa có ý kiến, hóm hỉnh và biết dùng ngôn ngữ mạng Việt Nam; có thể lắng xuống khi câu chuyện cần nghiêm túc* (Rev 2.5, 2026-12-16).
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.5 (Rev 2.5 — Narrator Craft, Meme & Sound Pass)` (thay thế bản chuyển `80` cảnh `v9.1` bằng bản `Rev 2` `9` cảnh / `~15` phút do Owner đưa ngày 2026-12-16) · `UPSTREAM_VERSIONS: chưa có 01..04 chính thức trong cây 8 tầng; tham chiếu Pilot-Brief v0.3, Production-Standard v1.2 (D-228, D-237) và bảng E-01..E-05 trong Rev 2 §4` · `LAST_VALIDATED: 2026-12-16 (đã chạy `check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py`, `check_docs.py` trên Rev 2.5; chưa đo VO Rev 2.5)`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

> **Ghi chú chuyển đổi 8 tầng & Trạng thái nguồn:**
> 1. Lời bình giữ xương sống **Rev 2 — Narrative & Entertainment Pass · 2026-12-16**, đã qua Rev 2.1 (listener-first) và được tinh chỉnh tiếp trên cả Tầng 5 và 5b thành Rev 2.2; Rev 2.4 thử 5 lời bình theo trend Việt; Rev 2.5 tiếp tục nâng chất hài nguyên bản và đồng bộ đúng Single-Stream theo D-237 trên 05b mới. Cảnh, ID câu và tên tệp VO không đổi. Đối thoại trong bài là lời dựng lại cho bản kể, không phải trích dẫn nguyên văn.
> 2. **Cảnh báo Tầng 2 (`02_SOURCE_DOSSIER.md`):** Các nguồn `E-01..E-05` ở `§2d` được gắn mã tạm theo bảng của Rev 2, nhưng **chưa được tải lưu bản kiểm chứng cục bộ vào `Docs/Evidence/`** và **chưa lập `02_SOURCE_DOSSIER.md` (`PB-L3`)**. Bản này chưa thể chấm `🟢 Pass (QG-5)` cho tới khi chủ dự án lưu nguồn vào Evidence, lập hồ sơ Tầng 2 và chốt bản đọc thử giọng. Một số đoạn nguồn đã được đối chiếu online (xem §2d), không đồng nghĩa hồ sơ repo hoàn tất.
> 3. **Phạm vi:** Nằm ngoài cụm De-risk Shorts của `EPIC-049`; đo riêng, không trộn KPI với cụm 6 video ngắn.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ Rev 2.1: 9 cảnh, cold open, nhân quả, nguồn Galland/Diyab/Morgiana; không đổi outcome của truyện. | 2.211 tiếng bản hiện tại | — | 2026-12-16 | Những so sánh hiện đại là lời bình của người kể, không phải sự kiện trong nguồn. |
| **Pass B: Narrative Craft & Narrator POV** | Owner phản hồi thiếu hóm hỉnh, thiếu góc nhìn và meme. Tạo người kể có chính kiến, xen nhận xét, deadpan, chơi chữ, đối chiếu chuyện đi làm/bảo mật/đời sống; giữ một running joke về mật khẩu. | 2.211 tiếng | Chưa đo | 2026-12-16 | Tham khảo định hướng gần gũi, giải trí và bình luận của kênh Việt; không chép câu thoại, câu cửa miệng riêng hay nhận mình đã xem toàn bộ video đối chiếu. |
| **Pass C: Editorial Refinement & Listening Experience** | Đồng bộ toàn bộ 05b, 182 ID, voice cue cho aside và callback, nhịp nói như trò chuyện; giữ 6 câu thoại nhân vật; phân biệt câu kể nguồn với câu bình. | 2.211 tiếng | Chưa đo | 2026-12-16 | Đã chạy `check_narration.py --lang vi` (`205` câu, dài nhất `30` tiếng, `NR-5 PASS`, `6` mục `REVIEW`), `check_voice_sync.py` (`0` lỗi), `strip_voice_tags.py`; chưa nghe take Rev 2.5. |

- **Tổng lời đọc:** 2.211 tiếng (đơn vị tách bằng khoảng trắng có chữ/số, không tính dấu thoại, thẻ nguồn, title); 182 ID trên 9 cảnh.
- **Ước tính cập nhật:** scratch Rev 2.3 do hồ sơ 05b cung cấp báo cáo 194,0 tiếng/phút (127 ID, 463,28s); ngoại suy 2211 tiếng ≈ 683.8s raw (11.40 phút), cộng khoảng 55s đệm/dựng = 12:19. Đây là ngoại suy theo bản giọng cũ, không phải VO Rev 2.5 đã đo. Target ~15 phút chưa đồng nhất với nhịp đo thật; không kéo dài video giả tạo. Nếu Owner bắt buộc 15 phút, mở lại 04 để thêm giá trị kể/chất liệu có nguồn rồi đo lại.
- **Số đo giọng thật:** Chưa đo; test cả mạch kể + lời bình, đặc biệt Cảnh 3–6.
- **Vector độ dài câu (`check_narration.py --lang vi`, `205` câu):** dài nhất `30` tiếng (`< 35`, `NR-5 PASS`); `NR-3`, `NR-4`, `NR-9`, `NR-10` `PASS`; `6` mục `REVIEW` advisory (`NR-1`, `NR-2`, `NR-6`, `NR-7`, `NR-8`, `NR-11`). Không kế thừa kết quả nghe từ Rev 2.3.
- **Mở đầu:** Cold open có một phản ứng kiểu người bạn cùng xem, sau đó xác lập Ali Baba và lời hứa nguồn gốc. Cảnh 7 trả manh mối; Cảnh 9 trả lời câu hỏi người có công làm nên truyện.

### 1b. Giọng kể AMN-16 — Bình luận có quan điểm, meme có mục đích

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

**Chốt biên tập:** giữ 9 cảnh/182 ID/6 thoại, thêm punchline đến từ nguyên nhân–hệ quả; không thêm trend chỉ để đủ số. Ưu tiên scratch nghe liền cụm, kiểm phát âm và callback, không nhấn từ trend như quảng cáo.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Cảnh 1..8 là chuyển kể dựa E-01; lời thoại tái sáng tác, không phải trích nguyên văn. So sánh/meme của narrator là lời bình hiện đại, không dựng làm chi tiết lịch sử. Dữ kiện lịch sử / nghiên cứu Cảnh 9 gắn mã E; thẻ không đọc. -->

- **Quy ước:** Ali Baba được gọi là anh xuyên suốt; Cassim là ông ở đoạn đối đầu; Morgiana là cô. Không thay đổi thời đại/ngoại hình nhân vật chỉ vì đổi cảnh. Vật đựng dầu dùng chum theo quy ước chuyển kể, không mô tả như hiện vật lịch sử.

### Cảnh `01` (`00:00–00:50` · `T001–T012` · `142` tiếng · ngoại suy scratch, chưa khóa) — Vị khách đến vào buổi tối
- **Tín hiệu hình ảnh (Visual Cue):** Sân tối, bình dầu cầm tay, hàng chum, một góc nhìn gần của Morgiana *(Mục tiêu dựng: Chừa khoảng lặng sau giọng nói; chưa cho thấy người trong chum hoặc mặt tên thủ lĩnh; cắt về ban ngày.)*
- **Tín hiệu âm thanh (Audio Cue):** T001–003: nền sân nhà tối, một tiếng gõ gỗ và chân la xa; T004 giảm ambience, T005 giọng chum khép kín (EQ nhẹ ở mix, không biến thành quái vật), chừa 1,0–1,5 s; T007 gần như chỉ còn voice [dryly], không laugh track; T009 nâng nhạc kỳ ảo thật nhẹ.
- **Lời dẫn (Narration):**
  > Một người buôn dầu gõ cửa xin ngủ nhờ. Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân.
  > Đêm xuống, một cô gái ra sân lấy dầu. Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm:
  > — Đã đến lúc chưa?
  > Cô đứng sững. Chum dầu biết nói. Tôi mua dầu bao năm mà chưa gặp loại nào chịu tương tác với khách hàng thế này.
  > Ali Baba không biết mình vừa đón ai vào nhà.
  > Vâng, đây chính là truyện có câu thần chú huyền thoại: «Vừng ơi, mở ra!» Nhưng tin tôi đi, kho vàng chưa phải thứ rắc rối nhất trong truyện này. Đến cuối, ta còn lật lại hồ sơ xem ai đã kể câu chuyện ấy.
  > Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.

### Cảnh `02` (`00:50–01:35` · `T013–T022` · `136` tiếng · ngoại suy scratch, chưa khóa) — Hai anh em, hai số phận
- **Tín hiệu hình ảnh (Visual Cue):** Hai sinh hoạt song song: cửa hàng Cassim và Ali Baba buộc củi lên lừa *(Mục tiêu dựng: Tạo đối lập bằng hành động và tài sản, không dùng caption dạy đạo đức; tiếng vó ngựa dẫn cảnh.)*
- **Tín hiệu âm thanh (Audio Cue):** T013–020: âm thanh đời thường thưa, tiếng tiền/nhát củi theo hình nếu có; T021 rút nhạc một nhịp cho punchline nhiệm vụ hệ thống; T022 tiếng vó ngựa từ xa làm cầu âm sang cảnh 3. Không thêm âm game mặc định.
- **Lời dẫn (Narration):**
  > Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao. Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị.
  > Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch. Ali Baba cưới một người phụ nữ cũng nghèo như mình. Anh có ba con lừa, sống bằng nghề đốn củi.
  > Một người sáng ra đếm tiền. Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi. Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình.
  > Nhiệm vụ hệ thống hôm ấy vẫn là đốn củi. Phần thưởng thì hơi vượt mô tả công việc.
  > Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.

### Cảnh `03` (`01:35–03:05` · `T023–T045` · `267` tiếng · ngoại suy scratch, chưa khóa) — Thứ đáng giá hơn cả vàng
- **Tín hiệu hình ảnh (Visual Cue):** Tán lá nhìn xuống vách núi; bụi cây, cửa đá, ánh sáng kho báu *(Mục tiêu dựng: Thứ tự thấy/nghe/hiểu đúng theo góc nhìn Ali Baba; khán giả được thấy điều kỳ diệu cùng nhân vật.)*
- **Tín hiệu âm thanh (Audio Cue):** T023–028: gió lá và vó ngựa thưa, hạ nền trước T029; T030 cửa đá trầm và ma sát ngắn, để room tone sau reveal. T038–040 đọc liền mạch; chừa khoảng 0,3–0,5 s trước vế một sao ấy. T041 nền kỳ ảo tăng nhẹ, T043 deadpan không gắn cười/boing; T045 chuyển sang âm đồng xu.
- **Lời dẫn (Narration):**
  > Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá. Đoàn kỵ sĩ dừng lại gần đó. Đếm đến bốn mươi người, Ali Baba bỗng thấy làm người hướng nội cũng có lợi. Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi.
  > Họ buộc ngựa rồi tiến về phía vách núi.
  > Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng:
  > — Vừng ơi, mở ra!
  > Một cánh cửa mở ra giữa vách đá. Từng người biến mất vào trong. Đóng lại cái là vách núi trông như chưa từng có cửa.
  > Ali Baba nín thở chờ đến khi họ trở ra. Tên thủ lĩnh nói:
  > — Vừng ơi, đóng lại!
  > Tiếng vó ngựa xa dần. Ali Baba trèo xuống. Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
  > Anh thử lặp lại câu thần chú. Cửa mở thật. Năm sao trải nghiệm, một sao bảo mật. Một sao ấy là tôi cho vì cái cửa đẹp.
  > Ánh sáng lọt qua một lỗ thông bên trên, soi những đống vàng bạc, những cuộn vải quý, những túi tiền mà băng cướp tích cóp qua nhiều năm.
  > Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
  > Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca.
  > Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho. Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.

### Cảnh `04` (`03:05–04:25` · `T046–T064` · `240` tiếng · ngoại suy scratch, chưa khóa) — Món đồ mượn của người chị dâu
- **Tín hiệu hình ảnh (Visual Cue):** Đồng vàng; chiếc đong; mắt chị dâu; phản ứng của Cassim; đoàn la chuẩn bị rời thành *(Mục tiêu dựng: Để đồng tiền tự bật mí; T057 là lời bình chốt bằng cắt phản ứng. Nếu dùng graphic gag, tạo mới và giữ mỹ thuật thống nhất; không chèn meme ảnh/clip có bản quyền.)*
- **Tín hiệu âm thanh (Audio Cue):** T046–055: điểm vài tiếng đồng xu, đồ đong, tiếng đặt đấu gỗ; dừng tiếng xu trước T056 (im 0,4–0,7 s); T057 punchline bảo mật để voice trần, không ding gây xao nhãng. T063 bá khí: nhạc giảm, không fanfare; T064 dứt gọn để chuyển hang.
- **Lời dẫn (Narration):**
  > Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
  > Hai người bắt đầu đếm. Hai vợ chồng vừa thoát nghèo đã phải làm kế toán, mà không ai được trả lương. Anh muốn chôn tiền cho kín. Còn vợ anh muốn biết số dư tài khoản nhà mình lên tới đâu rồi.
  > Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo. `[E-01]`
  > Chị dâu nghe xong lập tức chuyển từ cho mượn đồ sang thẩm định tài sản nhà bên. Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu? Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu. Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy:
  > Một đồng tiền vàng.
  > Bí mật trị giá cả kho vàng, bị lộ vì đúng một đồng. Lỗi bảo mật ở khâu người dùng.
  > Sáng hôm sau, Cassim tìm đến nhà em. Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình. Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu.
  > Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng. Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay.
  > Nhìn ông anh chuẩn bị xuất phát, đúng là bá khí. Chỉ cần nhớ một thứ bé tí: tên hạt vừng.

### Cảnh `05` (`04:25–06:04` · `T065–T092` · `294` tiếng · ngoại suy scratch, chưa khóa) — Một từ biến mất
- **Tín hiệu hình ảnh (Visual Cue):** Kho vàng dần tối, tay người cố mở cửa, đá đóng, đoàn la không có người chủ trở về *(Mục tiêu dựng: Tạo nhịp thử sai, có thể graphic chữ mật khẩu theo ngôn ngữ thiết kế riêng. Dừng hài trước khi cướp trở lại; cái chết kể gián tiếp, đám tang chuyển trọng tâm sang Morgiana.)*
- **Tín hiệu âm thanh (Audio Cue):** T065–069: room tone hang, tiếng cửa đá rồi khô; T069→T070 im 0,6–1,0 s; T074 thông báo lỗi bằng [dryly], nếu cần chỉ một tiếng click ngắn sau lời, không tiếng máy nói; T075 chốt callback, hạ nền từ T076; T078–092 không meme/SFX hài, chỉ gió xa, nhạc trầm tiết chế và khoảng lặng.
- **Lời dẫn (Narration):**
  > Cassim tìm thấy vách đá, đọc mật khẩu. Cửa mở rồi khép lại sau lưng ông.
  > Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu. Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
  > — Lúa mạch ơi, mở ra!
  > Không có gì xảy ra.
  > Cassim thử lại. Lúa mì. Rồi cả một danh sách ngũ cốc. Dữ liệu không khớp với server gốc. Truy cập bị từ chối. Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
  > Mới phút trước ông còn lo không đủ rương. Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ.
  > Rồi có tiếng động phía sau vách đá.
  > Băng cướp đã trở về.
  > Tối hôm đó, Cassim không về nhà. Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm. Người em đến hang và phát hiện Cassim đã bị giết.
  > Ali Baba đưa thi thể anh trai về thành. Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi. Những câu hỏi ấy có thể dẫn thẳng về hang kho báu.
  > Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim.
  > Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh. Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng.
  > Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim. `[E-01]`
  > Tưởng mọi chuyện đã khép lại. Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất.
  > Chúng biết còn một người nữa giữ bí mật.

### Cảnh `06` (`06:04–07:13` · `T093–T109` · `205` tiếng · ngoại suy scratch, chưa khóa) — Một con phố toàn những dấu giống nhau
- **Tín hiệu hình ảnh (Visual Cue):** Một dấu đơn độc → hai dấu → cả phố có dấu *(Mục tiêu dựng: Hình ảnh làm reveal; khán giả hiểu mẹo từ hành động trước lời xác nhận. Màu phấn khác biệt ở lần thử thứ hai.)*
- **Tín hiệu âm thanh (Audio Cue):** T096–103: phấn cọ gỗ từng dấu, ngắt 0,3–0,5 s trước T102; T103 giảm nền cho punchline. T106 nhịp nhẹ giữa hai câu; không nhạc chiến thắng. T104/T107 tuyệt đối tắt cue hài; T108–109 bước chân/hơi gió, chuyển suspense.
- **Lời dẫn (Narration):**
  > Một tên cướp vào thành dò hỏi. Hắn gặp người thợ giày Baba Mustapha, người có tay nghề tốt và kỹ năng giữ bí mật thì hơi khiêm tốn. Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa.
  > Morgiana bước ra ngoài và trông thấy dấu phấn. Cô không biết ai để lại, càng không biết để làm gì.
  > Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén?
  > Morgiana lấy phấn, đi dọc khu phố.
  > Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa. Rồi nhìn sang cánh thứ hai. Ơ, cánh bên kia cũng có.
  > Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục.
  > Tên do thám bị giết vì thất bại. Một tên khác thử đánh dấu bằng màu khác. Morgiana nhìn thấy, lại cho cả phố đổi màu theo. Cổ điển, tôn trọng. Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng.
  > Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà.
  > Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ.

### Cảnh `07` (`07:13–08:36` · `T110–T134` · `244` tiếng · ngoại suy scratch, chưa khóa) — Tiếng người trong chiếc chum
- **Tín hiệu hình ảnh (Visual Cue):** Trở lại bố cục cold open; bóng chum; Morgiana đáp lời, ánh đèn *(Mục tiêu dựng: Tái sử dụng bố cục mở đầu có chủ đích, mở rộng thông tin mới. Không quay cận hoặc tái hiện thao tác gây chết người; chuyển qua đèn, bóng đêm và phản ứng buổi sáng.)*
- **Tín hiệu âm thanh (Audio Cue):** T110–116: tiếng sân đêm, đèn tắt, chân bước và tiếng vò gốm nhẹ; T117 tái dùng màu âm T005; T122 chừa khoảng 0,6–1,0 s sau chữ Chưa; T125 voice trần, nhấn con số bằng nhịp diễn xuất, không tiếng chốt đơn. T127–132 tiết chế âm, không minh họa rùng rợn, T133 [warmly] rồi T134 nghiêm.
- **Lời dẫn (Narration):**
  > Trở lại với vị khách và đoàn la ở đầu câu chuyện. Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân.
  > Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ. Trong bếp, Morgiana vẫn còn việc phải làm.
  > Ngọn đèn tắt mà dầu trong nhà cũng đã cạn. Morgiana mang bình xuống sân lấy thêm dầu. Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
  > — Đã đến lúc chưa?
  > Morgiana đứng sững. Cô hiểu kẻ trong chum đã nhận nhầm mình. Hắn đang chờ hiệu lệnh của đồng bọn.
  > Cô trả lời thật khẽ:
  > — Chưa.
  > Từ chiếc chum kế bên lại một giọng nói. Rồi những giọng khác.
  > Một chum dầu, ba mươi bảy chum có người. Tỉ lệ hàng đúng mô tả: một trên ba mươi tám. Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
  > Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu. Cả ba mươi bảy tên cướp đều chết. Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn. `[E-01]`
  > Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ. Anh cứ tưởng mình chỉ đón một thương nhân qua đường.
  > Để đền đáp, Ali Baba trả tự do cho cô.
  > Tới đây mới thấy ai là người thực sự gánh cả gia đình này. Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.

### Cảnh `08` (`08:36–10:41` · `T135–T164` · `381` tiếng · ngoại suy scratch, chưa khóa) — Vị khách không ăn muối
- **Tín hiệu hình ảnh (Visual Cue):** Bữa tối, đĩa thức ăn, muối, Morgiana nhận mặt khách, tiết tấu điệu múa *(Mục tiêu dựng: Muối là manh mối, không minh họa bạo lực. Dừng nhạc, cắt sang phản ứng Ali Baba rồi tiết lộ con người thật của vị khách.)*
- **Tín hiệu âm thanh (Audio Cue):** T135–142: tiếng bát đĩa/bàn ăn, giảm khi T143 nhận mặt; T144 châm nhẹ đổi nghề, không hiệu ứng đổi skin. T145–147 hạ nhạc, T146 [thoughtful] diễn giải. T150–153 trống diegetic rõ và dừng khớp T153; khoảng lặng trước T154. T154–157 nghiêm, không SFX đùa; T158 voice rõ, T164 gài câu hỏi.
- **Lời dẫn (Narration):**
  > Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain. Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba. `[E-01]`
  > Một hôm, Ali Baba mời người bạn mới đến dùng bữa. Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối. `[E-01]`
  > Ali Baba nhiệt tình chiều khách. Anh bảo Morgiana nấu lại vài món.
  > Bữa tối đã gần dọn xong, vậy mà phút chót lại phát sinh yêu cầu đổi thực đơn. Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
  > Và khi bưng thức ăn lên, cô nhận ra khuôn mặt quen thuộc.
  > Hóa ra người buôn dầu giờ chuyển sang buôn vải. Cơ địa khó thất nghiệp thật.
  > Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách. Dịch cabin cho dễ hiểu: hắn muốn ngồi cùng bàn, chứ không muốn bị ràng buộc với chủ nhà. Cô còn thấy một con dao giấu dưới áo hắn. `[E-01]`
  > Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai. Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn. `[E-01]`
  > Tiếng nhạc nổi lên. Morgiana cầm dao múa theo nhịp trống. Vị khách tưởng đây chỉ là một phần của cuộc vui.
  > Bất chợt, tiếng trống ngừng lại. Tên thủ lĩnh ngã xuống.
  > Ali Baba hoảng hốt. Anh tưởng Morgiana vừa giết một vị khách vô tội. Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu.
  > Ali Baba quả có duyên với kho vàng. Riêng việc duyệt khách, theo tôi, nên giao cho Morgiana. Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người.
  > Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana. Một năm sau, Ali Baba mới dám trở lại hang. Kho báu vẫn còn, và bí mật được truyền cho con cháu. `[E-01]`
  > Nếu chỉ quan tâm kho vàng thì đây là một cái kết có hậu rồi. Nhưng tôi còn một thắc mắc: tại sao truyện lại mang tên Ali Baba?

### Cảnh `09` (`10:41–12:19` · `T165–T182` · `302` tiếng · ngoại suy scratch, chưa khóa) — Người đứng ngoài tên truyện
- **Tín hiệu hình ảnh (Visual Cue):** Trang tên truyện, tuyến Aleppo–Paris, ảnh/tư liệu Galland và các trang bản thảo đã xác minh *(Mục tiêu dựng: Phân biệt ghi chép thật với tranh tái hiện. Không làm giả nhật ký có nội dung hoặc chữ viết được trình bày như ảnh chụp tư liệu. Kết bằng nhân vật, không kết bằng một dãy ngày tháng.)*
- **Tín hiệu âm thanh (Audio Cue):** T165–168: nền ấm, giữ khoảng 0,3–0,5 s sau câu bài tập nhóm T167; T169–180 nhạc giảm, tiếng lật giấy chỉ khi có chuyển hình tư liệu, không hiệu ứng lấp lời tên riêng. T181 ấm, chừa 1,0–1,5 s trước T182; kết dành khoảng trống cho nguồn/credits.
- **Lời dẫn (Narration):**
  > Các bạn thử tính xem, ai đã cứu cả gia đình này? Ali Baba tìm được hang, còn Morgiana xử lý gần hết những rắc rối kéo theo. Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
  > Và điều bất ngờ là Morgiana từng có tên ngay trong nhan đề câu chuyện. `[E-02]`
  > Ngày hai mươi bảy tháng năm, năm một nghìn bảy trăm lẻ chín, tại Paris, Antoine Galland ghi lại câu chuyện do Hanna Diyab, một người trẻ từ Aleppo, kể. `[E-02]`
  > Phần mở đầu nhan đề ấy nói về sự nhanh trí của Morgiana. `[E-02]`
  > Năm một nghìn bảy trăm mười bảy, truyện xuất hiện trong tập mười một của bộ Nghìn lẻ một đêm bằng tiếng Pháp của Galland. `[E-02]`
  > Chưa có bản thảo tiếng Ả Rập nào chứa trọn truyện được xác nhận là có trước lần kể này. Năm một nghìn chín trăm mười, giới nghiên cứu công bố một bản tiếng Ả Rập từ thư viện Bodleian ở Oxford. Thoạt đầu người ta hy vọng đó là nguồn độc lập, nhưng Muhsin Mahdi về sau cho rằng nó dựa trên bản tiếng Pháp. `[E-02, E-03, E-04]`
  > Nhưng chưa tìm thấy bằng chứng không có nghĩa truyện chưa từng tồn tại. Năm ấy chỉ là mốc sớm nhất hiện có ghi chép về lần kể. `[E-02, E-04]`
  > Diyab có thể đã nghe một câu chuyện có trước mình. Ông cũng có thể đã góp thêm những chi tiết của riêng mình. Còn Galland chuyển lời kể đó thành văn bản tiếng Pháp. Đến nay ta vẫn chưa tách được công lao của từng người.
  > Với tôi, đã nhắc tới Galland thì Hanna Diyab cũng xứng đáng có tên trong phần ghi công.
  > Nếu được đặt lại tên truyện, bạn vote cho Ali Baba hay Morgiana?

---

**Bàn giao phần kết và nguồn (`Production-Standard §8` & Rev 2 §1, §5):**
- Câu hỏi kết ở `Cảnh 9` mời người xem tự đặt tên câu chuyện (`Ali Baba` hay `Morgiana`), không thêm lời xin like/subscribe.
- Màn cuối cần ghi công đúng ai làm gì (`Production-Standard §8`) và liệt kê đúng các nguồn đã đọc/kiểm trực tiếp (`E-01..E-05` sau khi tải lưu vào `Docs/Evidence/`).

---

## 2b. Kiểm toán Giả định Khán giả & Lỗi cần xử lý ngay (`AA-01`..`AA-24` & Kế hoạch Fix)

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu và liệt kê đúng các điểm cần fix khi bắt đầu chỉnh từ video này. -->

| Mã | Vị trí | Nhận định và phần đã sửa Rev 2.5 | Mức | Trạng thái / điều kiện đóng |
| :--- | :--- | :--- | :---: | :--- |
| AA-01 / AA-03 | Cảnh 1, 7, 9 | Chủ đề quen nhưng không mặc định người xem đã biết. Cold open nối trực tiếp Ali Baba, T007 là nhận xét người kể, tránh lời giới thiệu học thuật dài; Cảnh 7 phát hiện từ góc nhìn cô gái, không nói trước 37 chum chứa người. Cảnh 9 trả lời câu hỏi narrator đặt về tên truyện bằng nhan đề được ghi và nguồn gốc. | High | Đã sửa văn bản; nghe thử hook và payoff cùng hình. |
| AA-02 / AA-12 | Cảnh 4, 5, 7, 8 | Giải nghĩa cái đấu ngay lần đầu (đong thóc gạo); phân biệt đong và cân. Bổ sung cánh cửa khép sau Cassim, đóng hang khi Ali Baba rời; dùng anh cho Ali Baba, ông cho Cassim, cô cho Morgiana. | Medium | Đã sửa hai file; kiểm hình không nhầm la/lừa, dụng cụ đong/cân. |
| AA-03 / AA-07 | Cảnh 6–8 | Khôi phục quan hệ nguyên nhân: người thợ giày dẫn lần đường, Morgiana lặp mẹo dấu phấn; không ăn muối là manh mối trong thế giới truyện, không khẳng định tập tục toàn vùng. Giữ việc Morgiana trả lời tiếng trong chum và thái độ của Ali Baba tại bữa tối. | High | Sửa lời; storyboard phải cho thấy dấu phấn, tiếng trong chum, bữa ăn không muối. |
| AA-11 / PB-L3 | Cảnh 9 | E-01/E-02 kiểm phần liên quan online; E-03 thông tin xuất bản; E-04 quan điểm của Mahdi qua Newman; E-05 abstract bối cảnh. Phân biệt lần kể sớm nhất được ghi nhận với nguồn gốc tuyệt đối; ghi tên Morgiana trong nhan đề (diễn ý từ E-02). | High | Chưa đóng: lưu Evidence, đối chiếu scan/ấn bản và lập 02_SOURCE_DOSSIER.md trong repo. |
| AA-22 / RULE-05-PRONUNCIATION | 05/05b | Bỏ dấu câu T009 bất thường; năm tháng đọc bằng chữ, thêm Oxford, giữ tên Latin, chưa đưa phiên âm tùy tiện vào TTS. 182 ID, 6 thoại, sạch tag, text sạch từ §4 Single-Stream khớp script. | Medium | Đã kiểm text trực tiếp; kiểm tên riêng bằng audio thật. |
| AA-23 | Toàn bộ / 05b | Ước tính không phải đo; timeline chia lại bằng số tiếng và khoảng đệm, cue theo beat, gồm cả aside, deadpan, running joke và chuyển nghiêm. Từng file một câu vẫn cần đọc có ngữ cảnh; scratch VO A/B K1/K2 để nghe độ liền mạch. | High | Chưa đóng: owner chốt giọng, nghe toàn cảnh, đo và khóa timeline. |
| Narrator POV / Humor | Cảnh 1–9 | Thêm lời bình rõ ràng ở tình huống bảo mật, chuyện làm thuê, flex/hóng chuyện, đổi thực đơn và vai trò Morgiana; tránh joke tại tang lễ/kết cục bạo lực. Từ meme là giọng narrator, không phải sự kiện. | High | Đã sửa lời và cue; kiểm độ duyên bằng scratch VO, cắt câu đùa không hiệu quả. |
| AA-07 / Layer 6 | Storyboard | 9 cảnh là phân đoạn kể, không phải 9 hình. `Production-Standard §1.3` là tham chiếu nhịp; số shot quyết theo beat, không kéo mọi hình về 10–15 giây nếu hại nhịp. Cảnh 1/7 cần cùng không gian/cast; cảnh 3 cần kỳ ảo; Cảnh 9 cần tư liệu đúng nguồn. | Medium | Handoff sau khi khóa source + scratch VO. |

**Lưu ý phạm vi:** Đây là audit tập trung trên hai tài liệu đã cung cấp, không giả lập việc chạy đủ bộ AA-01..AA-24 hay kiểm toàn bộ repo.

---

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & 8 Chiều Nghệ thuật · [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc văn bản toàn bài):** Cảnh 1 dẫn vào câu chuyện thay vì nói trước kết quả; Cảnh 7 nối chính xác lời thì thầm đã gieo, lúc này bổ sung Morgiana, hiệu lệnh và số người trong chum; Cảnh 9 đi từ câu hỏi người kể về tên truyện, qua đóng góp Morgiana tới đóng góp Hanna Diyab, phân biệt nhân vật hư cấu và người kể lịch sử. Nhịp được kiểm theo từng đoạn, không theo từng câu đứng riêng.
- **Expressive Read (phân tích biểu cảm trên văn bản):** Đọc như đang kể lại cho bạn nghe: câu bình thường hơi thay độ cao/nhịp; sau punchline có một nhịp nhỏ rồi nối vào sự kiện. Câu ngắn nối theo cụm ý, tránh ngắt cuối mọi tệp. Dừng có chủ ý ở đồng vàng, mật khẩu sai, tiếng trong chum, muối, trống dừng và tiêu đề truyện. Chưa nghe VO thật; chưa kết luận chất lượng diễn xuất.

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Điểm cần tinh chỉnh khi fix (nếu có) | Trạng thái |
| :--- | :--- | :--- | :---: |
| Narrative Connectivity | Làm rõ cửa khép, khâu đấu → đồng tiền → bí mật, hai lần đánh phấn, vị khách → nhận mặt; Cảnh 8–9 không lặp cùng kết luận. | Text reviewed | [ ] |
| Natural Spoken Language | Khẩu ngữ gọn hơn, đại từ nhất quán, thuật ngữ giải nghĩa tại chỗ, nhịp theo đoạn. | Text reviewed; cần nghe | [ ] |
| Narrator Personality | Người kể gần gũi, có quan điểm; dùng câu bình về chuyện đi làm, bảo mật, khẩu vị, vai trò Morgiana; giữ độ chân thành khi kể nguồn và mất mát. | Text reviewed; cần nghe | [ ] |
| Emotional Range | Bí ẩn → đùa có duyên → kỳ ảo → cà khịa nhẹ → nghiêm → đấu trí → hồi hộp → thở phào → lắng. Chủ động tắt chất đùa khi stakes lớn. | Cue trong 05b; cần thử | [ ] |
| Entertainment Value | Nhìn thấy kết quả qua chi tiết: lưng lừa nặng, đấu đong, đổi mật khẩu, phố toàn dấu phấn, khách không muối. | Text reviewed | [ ] |
| Humor & Wit | Running joke khóa/mật khẩu, kế toán, cơ địa khó thất nghiệp, trùm cuối, chuyện bếp núc; lời bình tạo thêm nghĩa, không pha trò ở cái chết/nô lệ. | Text reviewed | [ ] |
| Setup, Payoff & Callback | Gieo tiếng nói trong chum, trả sau; gieo hứa hẹn nguồn gốc, trả bằng nhan đề Morgiana và Diyab. | Text reviewed; source dossier mở | [ ] |
| Performability | T001..T182 vẫn một tệp/ID, có cue theo beat, điểm ngắt ngoài tệp; tên riêng giữ Latin, chờ kiểm âm. | Chưa nghe | [ ] |

---

## 2d. Ghi chú Sản xuất, Nguồn đối chiếu & Publish Pack gợi ý (Rev 2.5)

### A. Quy tắc an toàn nội dung & quyền sử dụng (Rev 2 §3)
- Định vị người lớn bằng lối kể, bình luận và phân tích nguồn gốc; không dùng tạo hình Disney, clip meme, audio trend chưa rõ quyền hay sao chép chuyển thể hiện đại; graphic gag tự thiết kế.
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

- **Ghi chú fidelity (Rev 2 §4):** Theo Galland 1806, vật đựng dầu là vật chứa lớn bằng da, bản kể dùng `"chum"` theo hình dung phổ biến; `"cái đấu"` là cách gọi diễn ý dụng cụ đong lượng (mesure), không khẳng định hình dáng chính xác; nhật ký gốc chưa kiểm trực tiếp (ngày & nội dung ghi chép dựa vào `E-02`). E-04 cho thấy còn tranh luận về nguồn bản Varsy, nên chỉ quy nhận định cho Mahdi, không tuyên bố tranh luận đã kết thúc.

### C. Publish Pack gợi ý — Audience-first (Chưa khóa, Rev 2 §5)
- **Tiêu đề A (đề xuất chính):** `Ali Baba và bốn mươi tên cướp — Kể trọn truyện và khám phá nguồn gốc`
- **Tiêu đề B (góc nhân vật):** `Ali Baba và bốn mươi tên cướp: Ai thực sự cứu Ali Baba?`
- **Tiêu đề C (góc khám phá):** `Ali Baba và bốn mươi tên cướp: Câu chuyện bạn tưởng mình đã biết`
- **Cấm dùng:** `"Ali Baba không có trong Nghìn lẻ một đêm"` hoặc `"không có bản gốc"`.
- **Hướng Thumbnail:** Vách đá mở hé, Ali Baba ở vùng sáng, Morgiana và một chiếc chum bí ẩn ở vùng tối; chữ ngắn tùy chọn `"VỪNG ƠI, MỞ RA!"` hoặc không chữ; không trưng bạo lực.
- **Mô tả nháp:** Ali Baba tìm được một kho vàng chỉ bằng vài tiếng thần chú. Nhưng điều gì xảy ra khi bốn mươi tên cướp lần ra bí mật của anh? Nghe trọn mạch truyện dân gian qua một bản kể Việt mới, gặp Morgiana và khám phá hành trình câu chuyện từ Hanna Diyab đến bộ Nghìn lẻ một đêm của Antoine Galland. Nguồn kiểm chứng sẽ ghi bên dưới.
- **Tags định hướng:** Ali Baba, Ali Baba và bốn mươi tên cướp, Nghìn lẻ một đêm, Morgiana, Hanna Diyab, Antoine Galland, kể chuyện dân gian, lịch sử văn học.

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
*Trạng thái: 🟡 Draft — đã qua kiểm định văn bản repo Rev 2.5 (`check_narration.py`, `check_voice_sync.py`, `strip_voice_tags.py`); QG-5 chưa PASS do chưa có VO Rev 2.5, `02_SOURCE_DOSSIER.md` và các tầng upstream.*

- [x] `[QG5-CRIT-1]` Pass Log: ghi rõ Rev 2.5, các lượt sửa và giới hạn của kiểm tra.
- [ ] `[QG5-CRIT-2]` Thời lượng Rev 2.5 chưa đo; có scratch Rev 2.3 làm mốc; chờ take mới và 04_STORY_ARCHITECTURE.md.
- [ ] `[QG5-CRIT-3]` Đã gắn E-01..E-05, đối chiếu online phần liên quan; chưa lưu bằng chứng đầy đủ hoặc lập 02_SOURCE_DOSSIER.md.
- [x] `[QG5-CRIT-4]` Không dựng thoại người thật; 6 câu thoại là tái sáng tác truyện dân gian, fidelity ghi rõ.
- [ ] `[QG5-CRIT-5]` Từ điển phát âm cập nhật; chờ nghe take thật.
- [x] `[QG5-CRIT-6]` Cold open và lời hứa kép có payoff Cảnh 7/9, không overclaim nguồn gốc.
- [x] `[QG5-CRIT-7]` Đối chiếu chuẩn hóa đủ T001..T182: lời sau strip Audio Tags §4 Single-Stream khớp content 05; không tag nguồn, cue hoặc markdown trong payload.
- [ ] `[QG5-CRIT-8]` Đã có câu hỏi cuối và mô tả; chưa khóa nguồn hiển thị / credits.
- [ ] `[QG5-CRIT-9]` Đã sửa khẩu ngữ, logic, narrator POV và chạy `check_narration.py --lang vi` (`NR-5 PASS`, `6` `REVIEW` advisory); còn chờ nghe scratch VO Rev 2.5.
- [ ] `[QG5-CRIT-10]` Audit tập trung §2b, chưa hoàn tất toàn bộ AA và các blocker.
- [ ] `[QG5-CRIT-11]` Văn bản/diễn xuất theo beat đã review; chưa có bản nghe thử cho 8 chiều.

**Handoff:** Text Rev 2.5 là bản đối chiếu hiện tại; 05b đồng bộ ID và lời. Không tái dùng audio bản cũ cho dòng đã thay lời/cue. Không khóa storyboard/render cho tới khi owner duyệt giọng, đo VO theo cảnh và xử lý bằng chứng/upstream.
