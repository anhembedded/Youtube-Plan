# Visual References & Character Sheets (`AMN-15` — Zodiac Urban Pop `ZUP-01`)

> [Quy tắc biên tập AMN-15](../../rules/01_EDITORIAL_RULES.md) · Khi chọn panel và mẫu chuyển động, ưu tiên biểu cảm, thời trang, phản ứng và nhịp setup–payoff phục vụ đúng nhân vật.

- **Quy chuẩn:** Chứa bảng tạo hình nhân vật & mẫu phong cách thị giác cho ngách `AMN-15` theo [Zodiac-Universe_Character-Bible.md](../Zodiac-Universe_Character-Bible.md) (`v0.2 — Proposed Canon`), **Character Consistency Bible (`v1.1` — Proposed design standard)** ([Character-Consistency-Bible.md](Character-Consistency-Bible.md)) và tệp thông số chuẩn máy đọc [`AMN15_Character_Canon_v1.json`](AMN15_Character_Canon_v1.json) *(chưa tích hợp vào mã nguồn `vidkit`)*.
- **Ràng buộc sản xuất:** Mọi tệp dưới `50 MiB` (`D-028`); áp dụng pose swapping, layered compositing, parallax và camera motion (**không skeletal animation**); không sao chép logo thương hiệu thật (`C1` — lưu ý xóa/đổi chi tiết giống logo giày trên bản sprite trích xuất cuối của `Leo` sang họa tiết sư tử/mặt trời riêng).

| ID | Thành phần / Tài liệu | Trạng thái | Tệp mẫu (`samples/`) | Ghi chú sử dụng |
| :--- | :--- | :--- | :--- | :--- |
| `BP-01` | `CHR-01` **Gemma** (*Y2K Maximalist*) | `Proposed Canon v0.2` | [gemma_dossier_main.jpg](../characters/gemma/dossier/gemma_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit (*Everyday / Work / Going Out / Home*), phụ kiện & bảng màu |
| `BP-02` | `CHR-02` **Cap** (*Dark Academia*) | `Proposed Canon v0.2` | [cap_dossier_main.jpg](../characters/cap/dossier/cap_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit, kính/đồng hồ/cặp da & bảng màu |
| `BP-03` | `CHR-03` **Rio** (*Romantic Goth*) | `Proposed Canon v0.2` | [rio_dossier_main.jpg](../characters/rio/dossier/rio_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit, ren/nhung/máy ảnh/boots & bảng màu |
| `BP-04` | `CHR-04` **Leo** (*90s Hip-hop*) | `Proposed Canon v0.2` | [leo_dossier_main.jpg](../characters/leo/dossier/leo_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit; khi tách sprite giày high-top cần đổi dấu swoosh sang họa tiết nguyên bản |
| `BP-05` | `CHR-05` **Archer** (*Classic Western*) | `Proposed Canon v0.2` | [archer_dossier_main.jpg](../characters/archer/dossier/archer_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit, khóa thắt lưng/mũ/boots & bảng màu |
| `BP-06` | `CHR-06` **Libby** (*Acubi Minimalism*) | `Proposed Canon v0.2` | [libby_dossier_main.jpg](../characters/libby/dossier/libby_dossier_main.jpg) | Bảng full-body, `8` biểu cảm, `4` outfit, tai nghe/cardigan/washed denim & bảng màu |
| `BP-07` | Cảnh 4 khung phản ứng (*"Ta-da!"*) | `Reference` | [ref-01_cafe-cake-reaction.jpg](samples/ref-01_cafe-cake-reaction.jpg) | Bố cục 1 khung ngang trên + 3 khung phản ứng dưới (Cap, Rio, Libby) |
| `BP-08` | Cảnh nhóm ngoài trời (*"Nice catch!"*) | `Reference` | [ref-02_riverside-nice-catch.jpg](samples/ref-02_riverside-nice-catch.jpg) | Bố cục hành động động + comic SFX `WHOOSH` (đủ `6` nhân vật) |
| `BP-09` | Cảnh 3 khung chéo (*"I didn't mean to!"*) | `Reference` | [ref-03_cafe-papers-didnt-mean-to.jpg](samples/ref-03_cafe-papers-didnt-mean-to.jpg) | Minh họa trực tiếp `Intention → Consequence → Reaction` (Gemma & Cap) |
| `BP-10` | Split-screen trước *The Corner Café* | `Reference` | [ref-04_split-screen-which-door.jpg](samples/ref-04_split-screen-which-door.jpg) | Chia khung chéo tia chớp cho tình huống hiểu lầm song song (Gemma & Libby) |
| `BP-11` | Road-trip 3 khung (*"Worth the detour."*) | `Reference` | [ref-05_roadtrip-worth-the-detour.jpg](samples/ref-05_roadtrip-worth-the-detour.jpg) | Bố cục 2 khung trái + 1 khung toàn cảnh hoàng hôn (Archer, Gemma, Libby) |
| `BP-12` | Khung POV tương tác (*"Want to join us?"*) | `Reference` | [ref-06_pov-want-to-join-us.jpg](samples/ref-06_pov-want-to-join-us.jpg) | Khung nhìn thứ nhất + nhãn `"Your turn..."` cho *Participate* (Rio & Leo) |
| `BP-13` | Phố mưa dưới ô (*"Let's walk."*) | `Reference` | [ref-07_rainy-street-lets-walk.jpg](samples/ref-07_rainy-street-lets-walk.jpg) | Tông ánh sáng đêm mưa phản chiếu + đối lập trang phục Cap & Gemma |
| `BP-14` | Sân thượng đêm mưa (*"Want some company?"*) | `Reference` | [ref-08_rooftop-want-some-company.jpg](samples/ref-08_rooftop-want-some-company.jpg) | Benchmark chất liệu kế thừa. Đối chiếu nét mực, hạt in, vật liệu và nét mặt trưởng thành. Chọn master hoặc benchmark tương đương khi đủ thông tin. Màu và ánh sáng theo Scene Direction. |
| `BP-15` | Mặt tiền *The Corner Café* (*"Morning!"*) | `Reference` | [ref-09_corner-cafe-morning-open.jpg](samples/ref-09_corner-cafe-morning-open.jpg) | Establishing shot quán cà phê trung tâm (Gemma, Cap, Leo) |
| `BP-16` | Banner đêm sân thượng `AMN-15` | `Reference` | [ref-10_brand-rooftop-night-banner.jpg](samples/ref-10_brand-rooftop-night-banner.jpg) | Key visual `"Real English • Real People • Real Feelings"` (đủ `6` nhân vật) |
| `BP-17` | Hệ thống đồ họa kênh `AMN-15` | `Reference` | [ref-11_brand-graphic-system-board.jpg](samples/ref-11_brand-graphic-system-board.jpg) | Tham chiếu thumbnail, callout/badge, khung end-screen, bảng màu & icon set |
| `BP-18` | Poster *Leo's Café* (`Story-First Learning`) | `Reference` | [ref-12_brand-leos-cafe-poster.jpg](samples/ref-12_brand-leos-cafe-poster.jpg) | Bảng tên đầy đủ `6` nhân vật & tinh thần *Watch / Learn / Use / Enjoy!* |
| `BP-19` | Cảnh 4 khung đổ cà phê (*"No worries!"*) | `Reference` | [ref-13_cafe-spill-no-worries.jpg](samples/ref-13_cafe-spill-no-worries.jpg) | Chuỗi `4` khung sự cố đổ cà phê & hòa giải tập thể tại *The Corner Café* |
| `BP-20` | Biểu đồ chiều cao & tỷ lệ đầu `6` nhân vật + Bộ thông số hình thể (`v1.1`) | `Proposed design standard v1.1` | [cast_00_barefoot-height-head-scale.png](cast/cast_00_barefoot-height-head-scale.png) · [Bible](Character-Consistency-Bible.md) · [JSON](AMN15_Character_Canon_v1.json) | Chuẩn chiều cao chân trần (`160–187 cm`), `7.25–7.75` đầu, mặt–thân–chu vi, prompt nhận diện & ngưỡng kiểm duyệt mẫu trung tính (`AMN15-CHARACTER-CONSISTENCY-V1`) |
| `BP-21` | Bảng mặt trước–nghiêng & chi tiết mắt/mũi/miệng/tai `6` nhân vật | `Reference` | [cast_01_6char-face-features-profile-grid.jpg](cast/cast_01_6char-face-features-profile-grid.jpg) | `6` ô thẻ nhân vật: chân dung chính diện & nghiêng, cận mắt/mũi/miệng/tai, dáng đứng toàn thân, bàn tay/giày & bảng màu (`160–187 cm`) |
| `BP-22` | Lineup hình thể cơ bản & chiều cao `v1.1` (`Main Crew 6`) | `Reference (v1.1)` | [cast_02_v1-1-neutral-body-height-lineup.jpg](cast/cast_02_v1-1-neutral-body-height-lineup.jpg) | Lineup đồ lót trung tính trên thước `0–200 cm`, bảng mốc đầu (`7.25–7.75H`), số đo `B/W/H`, vai/eo/hông & bàn tay/bàn chân |
| `BP-23` | Bảng turnaround `3` góc & `5` biểu cảm `6` nhân vật | `Reference` | [cast_03_6char-turnaround-expressions-cards.jpg](cast/cast_03_6char-turnaround-expressions-cards.jpg) | `6` ô thẻ nhân vật: turnaround trang phục trước/nghiêng/sau, chân dung cận, `5` ô biểu cảm & cận chi tiết khuôn mặt |
| `BP-24` | Lineup trang phục chuẩn đi chân trần (`Main Cast 6`) | `Reference` | [cast_04_barefoot-outfit-height-lineup.jpg](cast/cast_04_barefoot-outfit-height-lineup.jpg) | Lineup toàn thân có trang phục đi chân trần trên thước `0–200 cm`, cận mặt `6` nhân vật & bảng đối chiếu chiều cao/màu sắc |
| `BP-25` | Bảng thiết kế chi tiết `6` cột (*Character Design Reference Board*) | `Reference` | [cast_05_character-design-reference-board.jpg](cast/cast_05_character-design-reference-board.jpg) | `6` cột nhân vật: đầu trước/nghiêng, turnaround `3` góc, tỷ lệ từng vùng mặt, mẫu chi tiết trang phục/phụ kiện & tay/giày *(lưu ý `C1` trên mẫu áo/giày của Leo trước khi dựng asset)* |
| `BP-26` | Bảng tổng hợp toàn diện `v1.1` (`Character Reference v1.1`) | `Reference (v1.1)` | [cast_06_v1-1-full-character-reference-master.jpg](cast/cast_06_v1-1-full-character-reference-master.jpg) | `6` cột kèm vai trò (*Role / Style*), `3` góc đầu, thước chia đầu trên turnaround toàn thân, lineup `Height & Scale`, bóng dáng & dấu hiệu nhận diện |
| `BP-27` | Lineup đồ thể thao bó đi chân trần (`Main Cast 6`) | `Reference` | [cast_07_fitted-athletic-barefoot-lineup.jpg](cast/cast_07_fitted-athletic-barefoot-lineup.jpg) | Lineup chân trần trong trang phục gọn giúp kiểm tra vai/hông/tay/chân trên thước `0–200 cm`, tỷ lệ đầu–mặt & bảng màu đại diện |
| `BP-28` | Lineup hình thể trung tính `v1.0` (`Main Cast 6`) | `Reference (v1.0)` | [cast_08_v1-0-neutral-swimwear-lineup.jpg](cast/cast_08_v1-0-neutral-swimwear-lineup.jpg) | Bản tham chiếu `v1.0` đồ bơi trung tính trên thước `0–200 cm`, bóng dáng nhân vật, tỷ lệ đầu/mặt/bàn tay/bàn chân & bảng số đo |
| `BP-29` | Bản đồ 9 màn hình trải nghiệm tập dài (`PRO-015`) | `Reference (Art Direction)` | [ui-01_episode-experience-9screens.jpg](samples/ui-01_episode-experience-9screens.jpg) | Tham chiếu nhịp thị giác 9 phần (*Identity, Opening, Story, Note, Listen Again, Comic Recall, Your Turn, Summary, Closure*); không dùng mã `AMN-15` làm tên công khai |
| `BP-30` | Thẻ ghi chú *The Corner Notebook* (`Note 02`, `TPL-02`) | `Reference (Art Direction)` | [ui-02_corner-notebook-note-card.jpg](samples/ui-02_corner-notebook-note-card.jpg) | Bố cục sổ lò xo, ảnh polaroid từ truyện, đối lập lịch `Friday 6 PM ✕ → Saturday 10 AM ✓` & hội thoại mẫu; chữ thật phải render bằng code từ JSON |
| `BP-31` | Màn hình *Listen Again* (`TPL-03`) | `Reference (Art Direction)` | [ui-03_listen-again-layout.jpg](samples/ui-03_listen-again-layout.jpg) | Định hướng chia vùng ảnh hội thoại + transcript/focus; khi dựng video tuyến tính **bỏ nút bấm/checkbox giả** (`PRO-015` §3.2) |
| `BP-32` | Màn hình *Comic Recall* (`TPL-04`) | `Reference (Art Direction)` | [ui-04_comic-recall-layout.jpg](samples/ui-04_comic-recall-layout.jpg) | Định hướng ghép khung truyện nhớ lại + prompt gợi nhớ; khi dựng phải **tách trạng thái Question / Hold / Answer Reveal** và giảm mật độ chữ cho màn hình điện thoại |
| `BP-33` | Màn hình tổng kết *5 Things to Remember* (`TPL-06`) | `Reference (Art Direction)` | [ui-05_summary-5-things-to-remember.jpg](samples/ui-05_summary-5-things-to-remember.jpg) | Phong cách sổ lò xo tóm tắt cụm câu + icon vẽ tay tối giản để người xem lưu/chụp màn hình; số lượng mục động theo từng tập |
| `BP-34` | Khung kết tại *The Corner Café* chừa vùng End Screen (`TPL-07`/`08`) | `Reference (Art Direction)` | [ui-06_closure-end-screen-cafe.jpg](samples/ui-06_closure-end-screen-cafe.jpg) | Chừa khoảng nền kem/halftone bên phải để đặt thẻ YouTube End Screen thật, không bake nút CTA giả vào hình |
| `BP-35` | Bìa sổ *The Corner Notebook — Episode 01* (`BK-01`) | `Reference (Art Direction)` | [booklet-01_cover-weekend-plans.jpg](samples/booklet-01_cover-weekend-plans.jpg) | Định hướng bìa dọc *Companion Learning Booklet* (`PRO-016`): chất giấy scrapbook, ảnh nhân vật tại café, tiêu đề & nhãn tập render bằng code lên nền sạch |
| `BP-36` | Trang truyện cô đọng *Story Start* (`BK-02`) | `Reference (Art Direction)` | [booklet-02_story-start-3panels.jpg](samples/booklet-02_story-start-3panels.jpg) | Bố cục 3 khung dọc tái hiện tình huống mở tập kèm bong bóng tin nhắn & checklist; lời thoại thật render bằng code |
| `BP-37` | Trang tổng hợp cụm khóa minh họa (`BK-03`) | `Reference (Art Direction)` | [booklet-03_key-phrases-5cards.jpg](samples/booklet-03_key-phrases-5cards.jpg) | Dạng thẻ minh họa theo ngữ cảnh cho `target expressions` & nghĩa tiếng Anh đơn giản |
| `BP-38` | Trang nhân vật *Gemma's Weekend Mood* (`BK-04`) | `Reference (Art Direction)` | [booklet-04_character-mood-grid.jpg](samples/booklet-04_character-mood-grid.jpg) | Lưới 4 khung biểu cảm quanh lịch cuối tuần ở giữa — định hướng cách thể hiện diễn biến cảm xúc bằng hình |
| `BP-39` | Trang điểm nhấn nhân vật *Cap's Plan B* (`BK-04`) | `Reference (Art Direction)` | [booklet-05_character-planb-focus.jpg](samples/booklet-05_character-planb-focus.jpg) | Chân dung lớn bên trái + 3 khung diễn biến bên phải & checklist ghim kẹp giấy |
| `BP-40` | Trang ý tưởng *Leo's Backup Weekend Ideas* (`BK-04`) | `Reference (Art Direction)` | [booklet-06_character-backup-ideas.jpg](samples/booklet-06_character-backup-ideas.jpg) | Định hướng dàn trang nhiều cột minh họa; **lưu ý `C1`**: ảnh mẫu AI có chữ `SUNS 24` & dấu gần swoosh trên giày — tuyệt đối không dùng ảnh mẫu này để xuất bản |
| `BP-41` | Trang bài tập *Your Turn — Practice & Play* (`BK-05`) | `Reference (Art Direction)` | [booklet-07_your-turn-exercises.jpg](samples/booklet-07_your-turn-exercises.jpg) | Bố cục bài tập điền khuyết, `One natural reply` (nhiều lựa chọn tự nhiên) & `Roleplay with a partner` |
| `BP-42` | Trang *Quick Review — Episode Recap Map* (`BK-06`) | `Reference (Art Direction)` | [booklet-08_quick-review-recap-map.jpg](samples/booklet-08_quick-review-recap-map.jpg) | Định hướng sơ đồ tóm tắt bằng icon + `Quick Check`; **bằng chứng lỗi text AI**: AI tự bịa cụm sai (`Got a better idea...`) — chứng minh bắt buộc render chữ bằng code |
| `BP-43` | Bìa sau & Theo dõi bộ sưu tập (*See You Next Time*, `BK-06`) | `Reference (Art Direction)` | [booklet-09_back-cover-see-you-next-time.jpg](samples/booklet-09_back-cover-see-you-next-time.jpg) | Định hướng bìa sau kết tập & dải polaroid sưu tầm qua từng tập (`Episode 01...`) |
| `BP-44` | Khung *Passive Listening* `Mode B Sprite Dialogue` (`PL-01`) | `Reference (Art Direction)` | [ui-07_passive-listening-sprite-dialogue.jpg](samples/ui-07_passive-listening-sprite-dialogue.jpg) | Nền *The Corner Café* sạch + sprite Cap & Gemma + bong bóng câu rõ nét (`02 / 05`); không giảm alpha sprite |
| `BP-45` | Hồ sơ phong cách *The Corner Notebook* — **Gemma** | `Reference (Art Direction)` | [gemma_dossier_style-profile.jpg](../characters/gemma/dossier/gemma_dossier_style-profile.jpg) | Giấy xé hồng phấn, sticker sao/bướm, băng cassette, ảnh polaroid dán washi tape |
| `BP-46` | Hồ sơ phong cách *The Corner Notebook* — **Cap** | `Reference (Art Direction)` | [cap_dossier_style-profile.jpg](../characters/cap/dossier/cap_dossier_style-profile.jpg) | Giấy kẻ ô vuông, băng dán xám/xanh rêu, thẻ *Cause → Effect*, kẹp giấy & ký họa phố |
| `BP-47` | Hồ sơ phong cách *The Corner Notebook* — **Rio** | `Reference (Art Direction)` | [rio_dossier_style-profile.jpg](../characters/rio/dossier/rio_dossier_style-profile.jpg) | Tông rượu vang/mận đêm, trăng khuyết/sao nhỏ, dải phim 35mm, hoa/lá ép khô |
| `BP-48` | Hồ sơ phong cách *The Corner Notebook* — **Leo** | `Reference (Art Direction)` | [leo_dossier_style-profile.jpg](../characters/leo/dossier/leo_dossier_style-profile.jpg) | Nền gạch, vệt vàng, vé nhạc/cassette, vương miện; **lưu ý `C1`**: không giữ chữ `24` hay dấu gần swoosh ở bản sản xuất |
| `BP-49` | Hồ sơ phong cách *The Corner Notebook* — **Archer** | `Reference (Art Direction)` | [archer_dossier_style-profile.jpg](../characters/archer/dossier/archer_dossier_style-profile.jpg) | Sổ tay hành trình, bản đồ tuyến nét đứt/nét liền, ký họa núi rừng, polaroid kẹp ghim |
| `BP-50` | Hồ sơ phong cách *The Corner Notebook* — **Libby** | `Reference (Art Direction)` | [libby_dossier_style-profile.jpg](../characters/libby/dossier/libby_dossier_style-profile.jpg) | Tối giản tinh tế, tím nhạt/than chì, giấy xé gọn, cành oải hương ép, đối chiếu lựa chọn |
| `BP-51` | Chia chéo 2 khung *Diagonal Split* (`PRO-014` `MF-01 → MF-01B`) | `Reference (Art Direction)` | [ui-08_diagonal-split-phone-reveal.jpg](samples/ui-08_diagonal-split-phone-reveal.jpg) | Minh họa bố cục `Diagonal Split` từ xem đồng hồ sang nhận tin nhắn |
| `BP-52` | Trang đôi mở *The Corner Notebook* (*Remember the moment*) | `Reference (Art Direction)` | [ui-09_corner-notebook-open-spread.jpg](samples/ui-09_corner-notebook-open-spread.jpg) | Sổ lò xo mở đôi: ảnh polaroid bên trái, tiêu đề & ký họa quán café bên phải |
| `BP-53` | Trang tổng kết *The Corner Notebook* phong cách scrapbook hữu cơ | `Primary UI Reference (Owner)` | [ui-ref-01_organic-scrapbook-summary.jpg](samples/ui-ref-01_organic-scrapbook-summary.jpg) | Chuẩn mỹ thuật UI scrapbook: giấy xé, washi tape, polaroid, icon nét mực tay, chữ truyện tranh tự nhiên (`Wave 1 Review`) |
| `BP-54` | Bảng đối chiếu 4 mẫu hữu cơ (`TPL-02`, `BK-03`, `PL-01`, `TPL-06`) | `Primary UI Reference (Owner)` | [ui-ref-02_4-template-organic-sheet.jpg](samples/ui-ref-02_4-template-organic-sheet.jpg) | Chuẩn chuyển đổi từ slide cứng sang trang graphic novel scrapbook cho cả `4` mẫu Wave 1 (`Wave 1 Review`) |

## Production Integration Spike — Review 2026-12-05

Owner đã duyệt art direction theo *Complete Artwork First — Selective Asset Separation*. Bài học áp dụng cho `BP-30/33/34/44`: giữ complete artwork, tăng cỡ phrase/meaning và bố cục hai dòng; nhóm nhãn với lời đáp; dùng bìa booklet thật làm CTA; tránh đuôi thoại gán sai người nói. [Preview kế tiếp](../../Videos/pilot01-weekend-plans/owner-review/epic042e/README.md) có timing từ audio gốc và kiểm ở `640 px`; phiên bản tinh chỉnh/timeline/audio vẫn chờ Human Gate, chưa thêm benchmark đã duyệt mới.

## Tham chiếu clip cho tập sau

Chọn theo việc clip cần làm. Dùng [opening đã duyệt](#mốc-đã-duyệt-cho-cảnh-truyện-motion-comic--pilot-01) cho nhịp mở panel, ping và phản ứng. Dùng [các đoạn review v2.14](#bài-học-kiểm-nhịp-từ-pilot-01-v214) để thử cách giữ hành động và soi điểm cắt. Khi có mốc mới được Owner chốt, ghi tập, phiên bản, link clip, đoạn thời gian, lý do dùng và trạng thái duyệt tại đây. [Quy tắc CH-7](../README.md#chuyển-cảnh-đối-thoại-và-kiểm-bản-dựng)

### Case study Pilot 01 v2.33 cho tập sau

| Dùng khi | Mốc bản duyệt | Điều cần kiểm |
|---|---|---|
| Tạo ví dụ Notebook có Gemma và Cap | [10 ô gốc](../../Videos/pilot01-weekend-plans/owner-review/notebook-v233/artwork-contact-sheet.jpg) | So nhận diện, tỷ lệ trưởng thành, outfit và cách diễn riêng từng người. Kiểm thêm hành động có đọc được khi ảnh nằm trong Polaroid. |
| Ráp thẻ cụm và cue chuyển Note | [Chương Notebook](../../Videos/pilot01-weekend-plans/owner-review/notebook-v233/notebook-v233-voiced-cues.mp4) | Câu trong truyện, hai bối cảnh, câu chốt. Kiểm reveal, vị trí chữ, âm đầu highlight và tiếng giấy giữa các Note. |
| Chuyển từ thoại qua điện thoại sang cảnh đến nơi | [Khung hai lượt](../../Videos/pilot01-weekend-plans/owner-review/notebook-v233/comic-replay-pairs.jpg) | Kiểm bubble đúng vai, bước tiếp cận đọc được và cùng bố cục giữa Comic với Replay. |
| Chuẩn bị xuất bản đích | [Bằng chứng bản duyệt](../../Videos/pilot01-weekend-plans/owner-review/notebook-v233/README.md) | Dùng như bằng chứng cho mốc dựng 960×540. So chất lượng đích và đọc, nghe 1× ở vòng nghiệm thu. |

## Mốc đã duyệt cho cảnh truyện motion comic · Pilot 01

- **Đầu ra đã duyệt:** Opening có viền, 45.502 s, SHA-256 rút gọn `32e8bd363310`. [QC và xác nhận Owner](../../Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/QC.md)
- **Chia panel theo diễn xuất:** Ưu tiên một khung đọc rõ biểu cảm, rồi chia hai khi hành động mới xuất hiện, mở đủ ba ô khi tới payoff. Cảnh thử đồ là mốc. Crop theo tỷ lệ tranh. Xem các ô ở cỡ điện thoại trước khi khóa.
- **Hiệu ứng gắn với nguyên nhân:** Tiếng ping đi cùng điểm nhìn sang điện thoại. Nước hoa có hai cú xịt riêng, ngắt nhạc để đọc phản ứng, rồi mới vào tiếng cười. Ở cận má Gemma, hình ngón tay chạm sao và tiếng tap đã dẫn mắt nên bản duyệt bỏ dấu lấp lánh nổi giữa mặt.
- **Viền giấy liên tục:** Nếu dùng viền cho đoạn truyện, đặt sau bước ghép cảnh để viền giữ đúng vị trí qua fade, wipe và split. Giữ đường chia ô ở bên trong. [Chỉ đạo theo shot và cách xuất](../../Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/motion-direction.md)

Áp dụng [CH-7 · Quy tắc đạo diễn cảnh truyện](../README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện) khi chuyển bài học từ opening sang tập sau.

## Bài học kiểm nhịp từ Pilot 01 v2.14

Các clip dưới đây là candidate dùng để review cue. Trạng thái nghiệm thu cả tập nằm trong storyboard và hồ sơ QC của Pilot. [Storyboard Pilot 01](../../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md)

- **TR-20 · Cap nhìn thấy chợ.** Kiểm mắt Cap còn rõ khi inset mở, người xem kịp thấy chợ rồi mới sang wide để nhận địa điểm. [Clip market hold](../../Videos/pilot01-weekend-plans/owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-market-hold.mp4)
- **TR-24 · Gemma cất điện thoại.** Kiểm đủ chuỗi điện thoại ở miệng túi, đi vào túi, rồi tay buông. Pilot dùng khoảng ba giây cho cả chuỗi. Tập sau chọn độ dài theo diễn xuất và mức độ dễ nhìn của từng hành động. [Clip pocket hold](../../Videos/pilot01-weekend-plans/owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-pocket-hold.mp4)
- **Nhịp chuyển và cắt khung.** Dùng chuỗi frame lấy cách nhau 0,5 giây để tìm đoạn chuyển vội hoặc che mặt, rồi nghe xem lại clip có ngữ cảnh để quyết định. Một inset chiếm vài frame có thể cần soi dày hơn quanh điểm chạm. [Mốc lấy frame và đối chiếu nhịp](../../Videos/pilot01-weekend-plans/owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/review-timing.json)

## Bài học Pilot 01 v2.17 · Hook và chuyển ngày

- **00:04–00:31 · Mốc cần sửa.** Bản v2.17 lệch nét mực và chất liệu giữa các cận phụ kiện, nước hoa và khung gương; nhịp panel nhanh làm chỗ nối dễ thấy hơn. Dùng BP-14 làm style reference, giữ Opening D làm mốc địa lý và nhịp. So với phương án v2.18 từ mục tiêu, sang lựa chọn, đến biến cố và phản ứng. [Storyboard và brief regenerate](../../Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#hook-mở-đầu-v218)
- **00:51,12–00:55,37 · Mốc Owner phản hồi tốt.** 4,25 s từ kính mưa qua bình minh đến phố ướt. Ánh động tách theo nguồn và vùng nhận, ambience đổi lúc tới wide rồi mới vào câu ở café. [Clip VP-030](../../Videos/pilot01-weekend-plans/owner-review/cinematic-lighting/pilot01-dawn-transition-1080p.mp4)

### Pilot 01 v2.35 · Rà thay artwork trong panel

Khi thay ảnh đã đăng ký theo canvas bằng một ảnh độc lập, kiểm lại vị trí đặt theo panel và focal của mặt hay đạo cụ. Kiểm frame đầu tại chỗ nối để phát hiện giấy trống lóe trước lớp inset. Ngoài phần kể chuyện, so sprite ở mốc đổi người nói để phát hiện nhảy cỡ đầu và pose giữ quá lâu. [Hồ sơ review v2.35](../../Videos/pilot01-weekend-plans/owner-review/art-style-v235/README.md).

## Color and Mood References

Ba ảnh PNG gốc Owner chọn ngày 2026-12-15 đã được đối chiếu với tệp đính kèm. Dùng cho palette, exposure, độ tách màu và năng lượng của cảnh ban ngày hoặc branding. Bố cục và chữ của banner thuộc thiết kế kênh. [Prompt Kit §2.0](../ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#20-primary-art-direction--vibrant-cinematic-urban-pop)

| Tệp nguồn | Vai trò |
| :--- | :--- |
| [Real English. Real chaos. Real fun.](../Art/owner-selection-2026-12-15/banner-real-english.png) | Màu chủ đạo: xanh trời, kem, hồng và vàng chọn lọc. |
| [Everyday English, but make it iconic.](../Art/owner-selection-2026-12-15/banner-everyday-english.png) | Ánh sáng café ban ngày, tách nhân vật khỏi môi trường. |
| [Everyday English · ven sông](../Art/owner-selection-2026-12-15/banner-everyday-english-riverside.png) | Ánh sáng ngoài trời, môi trường và năng lượng cảnh nhóm. |
