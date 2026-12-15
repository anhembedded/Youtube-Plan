# Cấu hình Kênh & Hồ sơ Thương hiệu (`AMN-15` — English Learning System)

**Tầng 0:** [Hiến chương The Corner Stories](../rules/00_PROJECT_CONSTITUTION.md) · [Quy tắc biên tập và cổng kiểm](../rules/01_EDITORIAL_RULES.md). CH-1 đến CH-10 và AX-1 đến AX-7 thực thi định vị giải trí dẫn dắt của [D-219](../../../Decisions/D-219_amn15-entertainment-first-brand-vision.md).

[Nhận diện và hình ảnh The Corner Stories](Identity-and-Profile.md) · [Cài đặt YouTube Studio](Platform-Settings.md) · Hồ sơ theo D-219, chờ áp dụng trên Studio.

> **Trạng thái kích hoạt:** Đang cập nhật theo [D-214](../../../Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md) (`EPIC-042` nâng cấp trọn vẹn `Pilot 01` theo triết lý *Meaning Through Experience & No Vietnamese Narration*), chưa đặt tên kênh công khai và chưa tạo tài khoản/repo công khai cho tới khi hoàn tất các cổng duyệt.

| Mã | Quy chuẩn thiết kế (`SL-04 v0.3`) | Nguồn xuất xứ (`Research/` & Quyết định) |
| :--- | :--- | :--- |
| `CH-1` | **The Corner Stories:** sitcom truyện tranh giải trí dẫn dắt, nhân vật làm trung tâm. Người học A2–B1 tiếp thu tiếng Anh tự nhiên bằng `Meaning Through Experience`. Bối cảnh và biểu cảm giúp người xem suy nghĩa khi lời thoại giàu sắc thái hơn. | [Hiến chương](../rules/00_PROJECT_CONSTITUTION.md), [D-219](../../../Decisions/D-219_amn15-entertainment-first-brand-vision.md), [nền tảng SL-04](../Research/Series-28-Day-Evaluation.md) |
| `CH-2` | **No Vietnamese Narration:** Video học chính hoàn toàn bằng tiếng Anh tự nhiên (*Comprehensible Input*); phụ đề tiếng Việt/bản địa hóa là lớp `CC` tùy chọn và video phải hiểu được độc lập không cần bật phụ đề; trục chính Long-form + `Shorts` bổ trợ, đặt kênh `Not made for kids` ([SRC-86](../../../README.md#7-source-register)). | [Series-28-Day-Evaluation v0.3 §1](../Research/Series-28-Day-Evaluation.md#1-thay-đổi-mô-hình-giáo-dục-meaning-through-experience), [Discover §4 DA-4/DA-8](../Research/Discover.md#da-4-hành-vi-trên-nền-tảng) |
| `CH-3` | Triết lý **`Meaning Through Experience`**: áp dụng `Show, Don't Explain`, `Context First`, `Contextual Variation`, `Discovery Before Answer`, `Meaningful Recall`, `Natural Speech`, `Spaced Repetition`; `5` chức năng giáo dục (*Experience, Discover, Reinforce, Participate, Transfer*) linh hoạt trên `4` format (*Situation, Nuance, Stories, Memory Challenge*), không khóa cấu trúc/thời lượng, bỏ hook *"Đừng nói X"*. | [Series-28-Day-Evaluation v0.3 §1a–§2](../Research/Series-28-Day-Evaluation.md), [Discover §1a](../Research/Discover.md#1a-phân-cấp-giá-trị--triết-lý-giáo-dục-meaning-through-experience) |
| `CH-4` | Giọng đọc AI tiếng Anh (**không lời dẫn tiếng Việt**) kèm quy trình *linguistic QA* & *Show, Don't Explain QA* (`R-44`): chốt cặp giọng **`Jessica - Playful, Bright, Warm`** + **`Mark - Natural Conversations`** (owner kiểm nghe đạt 2026-12-02); xuất script theo format *ElevenLabs Text-to-Dialogue* (tên giọng để ngoài khung, trong ngoặc vuông `[...]` chỉ ghi `[tag cảm xúc]`, không ghi `Speaker A/B`); khai báo `"Narration: AI voice"` trong mô tả (`C5 d`, [D-018](../../../Decisions/D-018_pilot01-script-font-and-q009.md)). | [S1_voice-and-linguistic-qa](../Research/S1_voice-and-linguistic-qa.md), [Discover §4 DA-8/DA-9](../Research/Discover.md#da-8-chính-sách-và-rủi-ro) |
| `CH-5` | Toàn bộ tình huống, hội thoại, biểu cảm và hình ảnh tự viết/tự dựng `100%` bằng `vidkit` (`C1`, [SRC-54](../../../README.md#7-source-register)); cấm dùng clip `BBC`, `VOA`, `British Council` hay tư liệu SGK `Global Success` (`R-47`); chống *Inauthentic Content* ([SRC-228](../../../README.md#7-source-register)) bằng bối cảnh điện ảnh riêng ở từng tập. | [Discover §4 DA-6/DA-8](../Research/Discover.md#da-6-nguồn-và-quyền), [D-204](../../../Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) |
| `CH-6` | **Sitcom Voice Acting & Sound Direction:** Chỉ đạo diễn xuất giọng nói như phim hoạt hình sitcom (`9` nguyên tắc viết tag theo chuyển biến tâm lý, đặt tag ngay trước cụm từ chịu tác động, hài bằng tương phản/deadpan/im lặng); điều khiển khoảng lặng trên timeline dựng video và đo thời lượng voice thực tế sau khi xuất âm thanh. | [Voice-Acting-and-Sound-Direction.md](Voice-Acting-and-Sound-Direction.md), [S2_cvls-coffee-spill-spike.md](../Research/S2_cvls-coffee-spill-spike.md) |
| `CH-7` | **Kiến trúc Sản xuất & Trình bày (`v0.2` — `2` Visual Modes + `8` Phần + Shared Presentation System):** (1) Hai Visual Production Modes chính thức: **Mode A — Cinematic Comic** (trang comic nhiều panel, shot lẻ hoặc master + controlled edit, camera `2.5D`) và **Mode B — Sprite Dialogue** (*Background + Character Sprite-based Production*, dùng `Environment Pack`, `Expression Pack`, `Pose Pack`), kèm **Hybrid** theo lựa chọn của Owner cho từng video, sequence hoặc beat (**0 skeletal animation** ở cả hai mode); (2) Kiến trúc tập dài hoàn chỉnh **`8` phần linh hoạt** (*Cold Open → Episode Opening → Story Experience & Contextual Discovery → Learning Notes [kèm Learning Transition từ truyện sang sổ] → Listen Again [nếu dùng nhánh luyện nghe hai pass] → Comic Recall [Question / Hold / Answer Reveal] → Your Turn POV [Free Response] → Episode Summary + Closure & End Screen*), không khóa cứng thời lượng hay số cụm. Nhánh hai lượt dùng Story Replay sạch sau Your Turn theo quy tắc bên dưới; (3) **Shared Presentation System** (*The Corner Notebook* & `TPL-01..TPL-08`) là lớp trình bày dùng chung trên cả hai mode theo [Shared-Presentation-Design-System.md](Shared-Presentation-Design-System.md), không phải mode thứ ba, không dùng mã `AMN-15` làm tên công khai. Xem [quy tắc đạo diễn cảnh truyện](#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện). | [D-214](../../../Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [PRO-015 v2.0](../../../../Tasks/proposal/PRO-015.md) |
| `CH-8` | **Hệ sinh thái `3` Sản phẩm mỗi Bài học (`episode-learning.json`):** Một bài học xuất phát từ cùng một nguồn dữ liệu học tập đã kiểm định (`episode-learning.json`, dùng chung dữ liệu học tập, dựng hình theo mục tiêu từng sản phẩm và thứ tự quyết định ở CH-7, `100%` chữ học tập render bằng code lên nền ảnh sạch chữ) ra `3` sản phẩm bổ trợ: **(1) Main Animated Video** ([PRO-015](../../../../Tasks/proposal/PRO-015.md) + [PRO-014](../../../../Tasks/proposal/PRO-014.md)), **(2) Companion Learning Booklet** (`PNG` + `PDF` + GitHub Pages miễn phí không rào đăng nhập tại repo công khai tách biệt, `BK-01..06`, [PRO-016](../../../../Tasks/proposal/PRO-016.md)), và **(3) Passive Listening Companion** (`~2–3` phút nghe lặp mắt-tự-do bằng `Mode B Sprite Dialogue` trên `1` template `PL-01`, [PRO-017](../../../../Tasks/proposal/PRO-017.md)). | [D-214](../../../Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md), [PRO-016](../../../../Tasks/proposal/PRO-016.md), [PRO-017](../../../../Tasks/proposal/PRO-017.md) |
| `CH-9` | **Official Character Bible (`Zodiac Fashion Universe`):** Toàn bộ tính cách, xung đột nội tâm, giọng điệu, sở thích, nghề nghiệp và mối quan hệ của `6` nhân vật chính (`CHR-01..CHR-06`: Gemma, Cap, Rio, Leo, Archer, Libby) được chuẩn hóa chính thức tại [Zodiac-Universe_Character-Bible.md](Zodiac-Universe_Character-Bible.md) làm gốc cho kịch bản (`CH-6`), *Character Authorship* trong *The Corner Notebook* ([Shared-Presentation-Design-System.md](Shared-Presentation-Design-System.md) §3) và bộ hồ sơ `Channel/characters/`. | Owner (`2026-12-05`, nâng từ `Research/`), [BP-01..BP-06](visual-references/README.md) |
| `CH-10` | **ZUP-01 · Vibrant Urban Pop — Tactile Ink & Print.** Giữ nét mực, chất in, da matte và phân biệt vật liệu. [Prompt Kit 6 lớp](ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md) tách vai trò material, identity, color/mood và continuity. BP-14 là benchmark chất liệu kế thừa. Master phù hợp có thể cung cấp đủ chất liệu. Màu và ánh sáng theo Scene Direction. v2.0 chờ Owner nghiệm thu ảnh thử trước khi áp dụng production. | [Visual References](visual-references/README.md), [D-220](../../../Decisions/D-220_amn15-zup01-v2-art-direction-trial.md) |

## CH-7 · Quy tắc đạo diễn hình ảnh cho cảnh truyện

**Đạo diễn trước khi tạo ảnh.** Theo [ED-PRIN-05](../rules/01_EDITORIAL_RULES.md), đặt setup, reaction và payoff ở những panel có thể đọc được trên điện thoại. Dùng biểu cảm, ánh mắt và thời lượng giữ hình để khán giả bắt được hàm ý và nhịp hài. Visual Direction quyết định khán giả thấy gì, theo thứ tự nào, trong bao lâu và cần cảm thấy gì. Art Direction theo CH-10 định hình nét mực, ánh sáng, chất liệu và cách thể hiện nhân vật trong những khung hình đó.

Áp dụng cho các cảnh truyện Cinematic Comic và phần kể chuyện của Hybrid. Dùng [thiết kế trình bày của AMN-15](Shared-Presentation-Design-System.md) cho Learning Notebook và Passive Listening, với nhịp phù hợp từng sản phẩm. Giữ mỹ thuật ZUP-01, character canon, cấu hình giọng và mục tiêu giáo dục. Vidkit là công cụ dựng chính. Không dùng skeletal animation. [Owner review ngày 2026-12-07 và mốc Pilot 01](visual-references/README.md#mốc-đã-duyệt-cho-cảnh-truyện-motion-comic--pilot-01) · [Nghiên cứu CVLS](../Research/Creative-Vision-and-Animation-Direction.md)

### Từ kịch bản đến bản dựng

**Quality First. Directorial Intent First. No Creative Compromise.** Storyboard quyết định artwork. Áp dụng thứ tự sau từ Owner Correction.

1. Xác định điều tốt nhất người xem cần trải nghiệm, nhận ra và cảm thấy.
2. Đạo diễn câu chuyện, biến chuyển cảm xúc, ý định, hành động và phản ứng của nhân vật.
3. Chọn clip cũ có cùng mục đích kể chuyện hoặc học tập làm mốc. Thiết kế góc máy, bố cục, nhịp cắt, comic và âm thanh. Viết mỗi cut thành đầu mục trong `06_VISUAL_STORYBOARD.md`, nối cue theo mã cut sang `06b_AUDIO_DESIGN.md` và thử nhịp bằng animatic có tiếng. [Cách chọn và ghi clip tham chiếu](#chuyển-cảnh-đối-thoại-và-kiểm-bản-dựng)
4. Ghi đủ pose, biểu cảm, đạo cụ, background, layer và năng lực kỹ thuật theo ý đồ vừa thiết kế. Số lượng artwork do các cut quyết định. Ghi capability gap cùng bằng chứng và cách triển khai nếu kỹ thuật cần thiết chưa có.
5. Sau đó mới đối chiếu từng asset sẵn với diễn xuất, staging, điểm nhìn, continuity và chất lượng ở cỡ xem thật. Artwork từng được duyệt vẫn phải qua phép đối chiếu theo cut.
6. Dùng lại, chỉnh, bổ sung hoặc thay thế theo mức đáp ứng. Crop, zoom, overlay và thoại chỉ triển khai ý đồ đã thiết kế. Khi thiếu diễn xuất hoặc hành động, đề xuất artwork thể hiện trực tiếp. Prompt ghi đủ refs, canon, tính cách, diễn xuất cụ thể, đạo cụ và ZUP-01 theo CH-9/CH-10.

Tối ưu sản xuất giữ nguyên hiệu quả kể chuyện với ít công sức hơn. Dự toán khối lượng sau khi chốt ý đồ để bố trí nguồn lực. Review MP4 có tiếng liền mạch, sau đó kiểm điện thoại và ghi đúng phiên bản, timecode, lỗi và cách sửa. [QC bản opening làm mốc](../Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md)

### Ba phương thức tạo artwork cho Cinematic Comic

Chọn theo cut và có thể phối hợp trong cùng một cảnh. Dùng master đã duyệt để khóa bối cảnh, bố cục, nguồn sáng và continuity. Gán từng reference theo [ZUP-01 §2.0](ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#20-primary-art-direction--vibrant-cinematic-urban-pop).

**Nhất quán nét vẽ từ source.** Dùng material benchmark hoặc master phù hợp để nối chất liệu giữa wide, insert và matched sheet. Giữ nhận diện và phục trang theo character refs. Rà nét mực, da, chất liệu và hướng bóng ở cùng cỡ xuất rồi kiểm trên điện thoại trước khi grade hoặc ghép panel.

- **Comic Page Generation.** Một trang nhiều panel là nguồn chính thức cho montage, chuỗi hành động, comedy và phản ứng cần continuity. Định trước số panel, nhiệm vụ từng ô, tỷ lệ và vùng an toàn ở kích thước hiển thị lớn nhất. Trang nguồn có thể có viền và gutter sạch, đủ rõ để crop từng panel. Giữ file trang gốc, ghi thứ tự và hộp crop, rồi đưa các panel vào Vidkit để reveal, chèn, đổi bố cục hoặc reset theo cue. Chữ thoại, checklist và nội dung học cần đổi theo thời gian được ghép khi dựng.
- **Individual Shot Generation.** Tạo riêng hero shot, cảnh toàn rộng và khoảnh khắc diễn xuất cần nhiều pixel. Chọn tỷ lệ theo cách khung xuất hiện. Dùng 16:9 nếu shot phải lấp khung video 16:9, hoặc tỷ lệ của panel nếu khung đó chỉ hiện ở một vùng nhỏ.
- **Master Frame + Controlled Edit.** Dùng cùng bố cục nguồn khi chỉ đổi ánh mắt, nét mặt, tay hoặc trạng thái đạo cụ. Khóa lens, vị trí đầu, phối cảnh và ánh sáng. Chỉ tách lớp ảnh khi cần điều khiển độc lập.

**Matched Acting Sheet** là một dạng đầu ra cho chuỗi biểu cảm hoặc pose cùng góc máy. Giữ vị trí camera, cỡ đầu, phối cảnh, trang phục, ánh sáng và đạo cụ qua từng ô. Chỉ đổi vùng cơ thể kể được hành động. Khi dựng, chuyển pose theo điểm rơi của diễn xuất và giữ khoảng im nếu phản ứng cần thời gian. Mỗi trạng thái phải có đủ pixel theo crop đích.

Đo pixel từng panel sau crop và bỏ gutter. So với kích thước dùng lớn nhất trong timeline, rồi xem nét mắt, tay, đạo cụ và chữ trên điện thoại. Nếu panel trọng tâm bị mềm hoặc bố cục vỡ ở kích thước cần dùng, đặt lại panel lớn hơn hoặc tạo riêng khung đó. [Prompt và cách ráp mẫu S06](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#prompt-art-06-page--trang-5-panel-s06)

### Mỗi cut cần có gì

- **Ý đồ và diễn xuất.** Nhân vật muốn gì, hành động nào đổi tình huống, ai biết điều gì trước và cảm xúc chuyển thế nào. Ghi phản ứng của người nghe và hướng nhìn nếu chúng mang nghĩa.
- **Diễn xuất bằng chuyển động giới hạn.** Chỉ đạo liền mạch từ ý định, chuẩn bị, hành động, phản ứng, điểm rơi đến dư âm. Tận dụng mắt, vai, tay và đạo cụ khi chúng cho thấy nhân vật đang nghĩ hay đổi ý. Cap có thể gây cười bằng ánh mắt và một nhịp im. Gemma có thể hưởng ứng trò đùa bằng cách đổi ánh nhìn hoặc giả vờ thao tác. Giữ khoảng im có mục đích. Tránh khẩu hình lặp máy móc và zoom lặp thay cho chuyển biến diễn xuất.
- **Bố cục và điểm nhìn.** Cỡ cảnh, vị trí nhân vật và đạo cụ, vùng cần nhìn trước, bố cục panel và chuyển động máy nếu cần. Một động tác nhỏ phải đọc được ở cỡ xem thực tế.
- **Nhịp hình và âm.** Ghi cue theo mốc hành động hoặc thoại, phần khung đang mở, phần giữ ổn định, phản ứng và lý do cắt. Tách thời gian chạy chuyển cảnh khỏi thời gian khán giả thực sự nhìn rõ thông tin. Với insert có hành động nhỏ, ghi các trạng thái nhìn thấy được từ chuẩn bị qua điểm tiếp xúc đến lúc động tác hoàn tất.
- **Yêu cầu hiện thực hóa.** Ghi đầy đủ hình, pose, vùng crop, layer và kỹ thuật để thực hiện cut, rồi mới đối chiếu kho. Dùng hiệu ứng tại điểm nó làm rõ hành động hoặc cảm xúc. Có thể giữ khung tĩnh nếu khán giả cần thời gian quan sát.

### Mười phương diện chỉ đạo

Khi thiết kế cut hoặc chuyển phần, cân nhắc artwork/diễn xuất, camera/bố cục, chuyển động môi trường, ánh sáng điện ảnh, comic FX, sound design, nhạc và khoảng im, chuyển cảnh/dựng, nhịp bố cục panel và typography biên tập. Chọn theo nhu cầu kể chuyện. Mỗi hiệu ứng được chọn ghi mục đích, nguồn, vùng tác động, lúc vào và lúc ra. Khi giữ hình tĩnh, ghi điều khán giả cần có thời gian để đọc. [Owner review storyboard v2.6](../Videos/pilot01-weekend-plans/owner-review/storyboard-v2.6/README.md)

### Nhịp và khoảng thở trong toàn tập

Thiết kế khoảng nghỉ như một phần của diễn xuất và trải nghiệm học. Cho người xem thời gian nhận thông tin, cảm nhận phản ứng, tự thử, rồi đối chiếu. Khi đặt nhịp, cân nhắc ngắt ý trong câu, khoảng đáp giữa hai người, nhịp cảm xúc, khoảng ngắm hình, thời gian xử lý kiến thức, định hướng lại khi sang chương, thời gian tự đáp và khoảng đọc lại sau đáp án. Một khoảng nghỉ có thể giữ room tone, ambience, môi trường chuyển động nhẹ hoặc đuôi nhạc.

Mỗi chương đi từ điểm hoàn tất của phần trước, qua tín hiệu chuyển và thời gian ổn định, rồi mới vào hoạt động. Đo từ lời nghe được và tính phần im đã có trong take. Kiểm các trang chữ và thời gian tự đáp trên điện thoại. Độ dài tập do nhịp diễn và tốc độ đọc quyết định.

Đánh giá AMN-15 theo sáu phương diện gồm art direction, character performance, motion comic direction, sound direction, learning experience và pacing. Trình bản có tiếng để Owner đánh giá nhịp toàn tập. [Nhịp và khoảng thở Pilot 01](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#56-nhịp-và-khoảng-thở-toàn-tập)


Tại QG-6, kiểm riêng nhịp diễn giọng, thời gian xử lý thông tin, cách hoàn tất và định hướng lại giữa chương, và trải nghiệm xem liền. Thực hiện lượt nghe riêng, lượt xem có tiếng và lượt thực hành như người học. Owner duyệt trên bản nghe xem được. [Tiêu chí và bằng chứng Pilot 01](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#7-qg-6--review--acceptance-checklist)

### Từ Pilot 01 sang tập tiếp theo

- Với tập có hai lượt xem, dùng **Comic Experience → The Corner Notebook → Comic Recall → Your Turn → Story Replay → Your Takeaways → Signature Outro / End Screen**. Cold Open và Episode Opening nằm ở đầu lượt truyện. Dùng cùng một story master cho hai lượt, chuẩn bị lời dẫn Replay và chapter riêng để người xem chủ động chọn. Story Replay là lựa chọn thay cho `TPL-03 Listen Again` hai pass trong tập đó. Passive Listening vẫn dùng thiết kế riêng của sản phẩm. [Quy tắc lớp bubble và Replay](Shared-Presentation-Design-System.md#51-comic-experience-và-story-replay)
- **Đổi nơi có nhịp đi và đến.** Quan sát thứ tự từ nơi xuất phát qua bước chân hoặc thao tác ở ngưỡng cửa tới khung định vị nơi mới. Cho người xem thấy mặt tiền, hành lang hoặc đường tiếp cận trước khi vào cận cảnh trong phòng. Chỉ giữ các bước cần để hiểu đường đi. Ưu tiên mở panel theo thứ tự nhận thông tin, gắn Foley vào bước hoặc tay chạm và giữ khung đến đủ lâu để nhận ra nơi chốn. [Khung gọi điện, vào café và vào chợ của Pilot](../Videos/pilot01-weekend-plans/owner-review/notebook-v233/comic-replay-pairs.jpg)
- **Mỗi khung có chỉ đạo chuyển động.** Mặc định nếu hình đã kể đủ, dùng pan, push, pull hoặc chuyển động môi trường nhẹ theo một điểm nhìn. Khi cut có ý đồ riêng, theo điểm rơi của hành động, ánh sáng, pose và nhịp panel đã ghi. Với câu đùa, đáp án hoặc khoảnh khắc cần quan sát, ghi lý do giữ hình và bảo vệ thời gian đọc. Hai lớp trên cùng khung cần chung điểm nhìn. [Camera pass và mốc đối chiếu](../Videos/pilot01-weekend-plans/owner-review/camera-v230/README.md)
- **Cảnh phản ứng phải đủ dấu hiệu để tự hiểu.** Khi tư thế và gương mặt chưa truyền tải rõ, ưu tiên một cue có mục đích như tiếng cười của nhân vật, tiếng đạo cụ, đổi ánh mắt hoặc một câu tự nói ngắn đúng giọng. Cho cue rơi vào thay đổi trong hình và giữ một nhịp để khán giả bắt được cảm xúc. [S04 từ bật cười đến thả lỏng](../Videos/pilot01-weekend-plans/owner-review/s04-v228/README.md)
- **Khóa nguồn trước khi ráp.** Ghi phiên bản timeline, mốc chapter, đường dẫn shot, take, cue và các lớp FX để dựng lại được ở độ phân giải và fps đích. Đối chiếu danh sách nguồn với file thật, rà lại các shot từng thất lạc và thay hình giữ chỗ trước khi build bản đầy đủ. Bản duyệt nhẹ cần ghi đúng thông số. Với bản đích, kiểm giải mã, đồng bộ, cue học, lề chữ và khung chuyển ở tốc độ nguồn. Soi 2 frame/giây để khoanh chỗ nghi ngờ, rồi soi từng frame quanh lỗi. QG-6 dựa trên bản đích và lượt duyệt hình, tiếng 1× trên điện thoại. [Ví dụ QC có số đo và bằng chứng](../Videos/pilot01-weekend-plans/owner-review/notebook-v233/README.md)

### Hook, điểm nhìn và thời gian đọc hình

- **Cho thấy tình huống trước montage.** Trong beat mở, khán giả cần hiểu nhân vật muốn gì, ai liên quan và điều gì có thể đổi kế hoạch. Nếu hình chưa chuyển tải động cơ, thêm một lượt thoại tự nhiên và dành khoảng nghỉ để đọc phản ứng.
- **Giữ một điểm chú ý dẫn đường trong mỗi nhịp.** Cho khung ổn định để nhận người, vật hoặc hành động trước khi reveal thêm. Chỉ chèn inset khi nó cho thấy nguyên nhân, thông tin hoặc phản ứng mới. Gom thao tác cùng mục đích vào một bố cục. Đo thời gian hình từ lúc điểm chú ý rõ, và thời gian nghe từ cuối take thực tế.
- **Chuyển động có vùng tác động và khoảng thở.** Khóa nguồn và vùng nhận sáng. Mưa có thể trượt trên kính, quầng nắng mở ở chân trời, ánh lướt trên đường. Giữ khuôn mặt và cue thoại là ưu tiên khi nhân vật đang diễn. Đổi ngày cần nhịp rời cảnh, chuyển thời gian và đến nơi. Dùng đoạn 4,25 giây của Pilot làm mốc để đối chiếu theo nhịp từng tập.
- **Kiểm hook 1× trên điện thoại.** Xem liền qua biến cố và phản ứng. Người xem lần đầu cần nói lại được mục tiêu, biến cố và phản ứng. Nếu còn phải ghép các hình để đoán, chỉnh thoại, thứ tự, số lần đổi trọng tâm và khoảng giữ trước khi khóa source. [Mốc Pilot 01](visual-references/README.md#bài-học-pilot-01-v217--hook-và-chuyển-ngày)



### Chuyển cảnh, đối thoại và kiểm bản dựng

- **Clip mới có clip cũ làm mốc.** Khi sửa một đoạn, dùng bản trước của chính đoạn đó. Khi làm cảnh hoặc tập mới, mở kho visual references và chọn clip đã duyệt gần nhất về mục đích, chẳng hạn phản ứng hài, chuyển ngày hoặc mở đáp án. Nếu chưa có ví dụ tương đương, lấy clip gần nhất và ghi điểm cần thử cho cảnh mới. Ngay trong đầu mục của đoạn ở storyboard, ghi link, phiên bản, đoạn thời gian và một dòng về điều cần học hoặc cải thiện. Một tham chiếu có thể dùng chung cho các cut phục vụ cùng một nhịp. [Kho clip AMN-15](visual-references/README.md#tham-chiếu-clip-cho-tập-sau)
- **Đổi thời gian, nơi chốn hoặc chế độ học.** Viết ba nhịp ngay trong storyboard gồm dư âm cảnh trước, tín hiệu đổi cảnh và khung ổn định để người xem bắt kịp. Với đêm sang sáng, chỉ rõ dấu hiệu của ngày mới trong hình và âm trước khi vào thoại. Chọn tín hiệu theo câu chuyện, chẳng hạn ánh sáng đổi cùng ambience hoặc tiếng cửa dẫn vào không gian mới. [Cue sheet Pilot 01](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md)
- **Bàn đọc trước khi khóa take.** Mỗi lượt thoại cần tác động đến câu chuyện, quan hệ nhân vật hoặc tình huống học. Nếu hình đã diễn đạt điều đó, thử bỏ câu tự thuật trong animatic. Nếu một nhân vật hiện diện với vai trò rõ ràng, chỉ đạo lượt thoại hoặc phản ứng có chủ đích cho họ. Ghi pickup thiếu bằng mã cue, nhân vật và ý diễn để người dựng biết đâu là nguồn còn chờ. [Storyboard và cảnh Leo đón Gemma](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) · [Audio design Pilot 01](../Videos/pilot01-weekend-plans/long/06b_AUDIO_DESIGN.md)
- **Bố cục trong suốt chuyển động.** Xác định vùng an toàn cho mắt, miệng, đạo cụ và transcript. Kiểm inset, viền giấy, gutter, chữ và FX lúc vào, giữa đường đi và lúc đứng yên. Với Cinematic Comic, giữ viền ngoài liên tục qua các kiểu bố cục trong cùng đoạn truyện. [Mốc opening đã duyệt](visual-references/README.md#mốc-đã-duyệt-cho-cảnh-truyện-motion-comic--pilot-01)
- **So với đúng clip tham chiếu lúc review.** Xem A/B có tiếng với ngữ cảnh trước và sau cue. Xem ở tốc độ phát thật trên điện thoại, nghe thoại và điểm đồng bộ. Với lỗi khung hoặc chuyển động nhanh, trích hai frame mỗi giây để khoanh lỗi, rồi soi đúng frame tại điểm che khuất hoặc đổi trạng thái nếu cần. Ghi phiên bản, cue, timecode, frame và quyết định giữ/sửa vào hồ sơ QC. Khi Owner chốt một cách dựng có thể dùng lại, thêm clip và timecode vào kho tham chiếu để tập sau tìm được. [Ví dụ kiểm nhịp từ Pilot 01](visual-references/README.md#bài-học-kiểm-nhịp-từ-pilot-01-v214)

### Từ vựng để chọn khi đạo diễn

- **Góc máy và bố cục.** Khung thiết lập không gian, two-shot, close-up, POV, insert, over-the-shoulder.
- **Diễn xuất và hài.** Ý định, chuẩn bị động tác, hành động, do dự, phản ứng. Có thể dựng setup, đánh lạc hướng, khoảng lặng, deadpan và payoff.
- **Dựng hình.** Hard cut, match cut, cắt sang phản ứng, giữ hình, mở thông tin mới, split hoặc inset panel.
- **Biểu đạt và âm thanh.** Speed lines, bóng kịch tính, impact frame, ánh sáng nhấn, mở panel theo nhịp, âm thanh vào trước hình, nối âm qua cảnh, ngắt âm hoặc giữ im. Chọn theo cảm xúc cần kể như mong đợi, căng thẳng, bất ngờ, bối rối hoặc nhẹ nhõm.

### Ví dụ luyện dựng · Gemma làm đổ cà phê của Cap

Các mốc dưới đây dùng để thử animatic. Đối chiếu bản opening thật để xem cách thực hiện với master frame và audio có sẵn. [Director’s Beat Sheet của Pilot 01](../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#5-directors-beat-sheet--motion-comic)

- **Cut 01 · Thiết lập · 2,5 giây.** Medium wide đặt Gemma, Cap và cốc cùng trong không gian. Cốc nằm ở chỗ khán giả có thể nhận ra khi cần.
- **Cut 02 · Báo trước · 1,5 giây.** Insert tay Gemma với đồ, khuỷu tay tiến gần cốc. Khán giả kịp nhận ra nguy cơ trước Gemma.
- **Cut 03 · Va chạm · 1 giây.** Cận sát cốc đổ. Tiếng va chạm trùng hành động và ngắt nhạc tại đó.
- **Cut 04 · Phản ứng · 2,5 giây.** Cận Gemma sững một nhịp rồi bật ra “I didn't mean to!”
- **Cut 05 · Khoảng lặng · 1 giây.** Giữ cận tĩnh Cap nhìn xuống. Để ánh mắt và khoảng im tạo nhịp.
- **Cut 06 · Hé lộ · 2 giây.** Insert Cap bình thản rút laptop dự phòng. Để hành động xuất hiện trước lời giải thích.
- **Cut 07 · Payoff · 3 giây.** Two-shot khi Cap nói “That's why I brought a spare.” Nán lại để đọc vẻ ngơ ngác của Gemma.

## CH-8 · Kiểm nhịp theo cách dùng từng sản phẩm

- **Main Animated Video.** Để cảnh truyện kết thúc trước khi chuyển sang hoạt động học. Ghi riêng thời điểm trang ổn định, lúc bắt đầu nghe/đọc, khoảng tự trả lời và lúc mở đáp án. Thử trọn một lượt như người học trên điện thoại. Giữ cửa sổ phát âm `CK-*` thông thoáng theo quy tắc split attention và giữ phần hình cũng như âm đáp án đến đúng cue. [Shared Presentation §4.3 và §7](Shared-Presentation-Design-System.md)
- **Companion Learning Booklet và Passive Listening.** Dùng cùng nội dung học đã kiểm của tập. Với booklet, kiểm thứ tự đọc và độ rõ trên màn hình điện thoại. Với Passive Listening, nghe liên tục khi không nhìn màn hình để kiểm phân biệt người nói, khoảng lặp và lời đáp. Ghi kết quả riêng theo sản phẩm trong hồ sơ của tập. [Shared Presentation §6–8](Shared-Presentation-Design-System.md)

## AX
Trải nghiệm người xem kế thừa từ [Discover §4.2a](../Research/Discover.md#42a-trải-nghiệm-người-xem-ax-1ax-7). Dùng lại `AX-1..AX-7` cho mọi thiết kế thử nghiệm `AMN-15`.

| ID | Trải nghiệm cần thiết kế |
| :--- | :--- |
| `AX-1` | Ngay những giây đầu bước vào một tình huống giao tiếp sống có hành động, cảm xúc hoặc hiểu lầm gợi tò mò (`Experience`), không mở bằng giải thích hay định nghĩa. |
| `AX-2` | Hiểu nghĩa trực tiếp qua ngữ cảnh, biểu cảm, hệ quả hội thoại và nhiều bối cảnh lặp biến thiên (*Contextual Variation* & *Discovery Before Answer*) mà **không cần lời dẫn hay dịch tiếng Việt**. |
| `AX-3` | Cảm nhận rõ sự khác biệt sắc thái, mức độ cảm xúc, chân thành hay mỉa mai qua ngữ điệu và hoàn cảnh điện ảnh (ví dụ cùng câu *"That's great!"*), không dạy máy móc kiểu *"Đừng nói X"*. |
| `AX-4` | Tham gia trực tiếp vào hội thoại / gợi nhớ qua tình huống (*Meaningful Recall*, chừa nhịp `2–15s` phù hợp để tự bật ra câu đáp trước khi xem phản ứng tiếp theo), không phụ thuộc dịch Việt–Anh. |
| `AX-5` | Nghe được ngữ điệu, nối âm và sắc thái cảm xúc tự nhiên (`Jessica` + `Mark`), vượt kiểm duyệt bản địa và tiêu chí **"người học `A2→B1` hiểu được không cần bản dịch"**. |
| `AX-6` | Xem trọn một tập độc lập `100%` (*Discovery Order*) và rời video với cảm giác *"Ủa, mình hiểu được người ta đang nói gì rồi!"*, đồng thời người xem cũ vẫn gặp lại cụm quen trong ngữ cảnh mới (*Reinforce*). |
| `AX-7` | Tự vận dụng được cụm câu vào một tình huống mới chưa từng gặp (*Transfer*) ở cuối tình huống tương tác (`O4`, `AC5`). |
