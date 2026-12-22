# 03 — Bản Thiết kế Đạo diễn (Director Blueprint) · Làm Đĩ · Bản dài 16:9
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
- **Video:** Làm Đĩ — Vũ Trọng Phụng (`lam-di-vu-trong-phung`)
- **Định dạng:** Bản dài 16:9
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9`
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese` (series văn học Việt riêng trong kênh *Thế Giới Truyện Cổ Tích* `@truyencotichTGioi`, owner chốt `2026-12-21`)
- **Ngày lập:** `2026-12-22`
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** `🟡 Chờ Owner duyệt (HG-1)`

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Một người bạn mê truyện (bạn của Quý, không tự đặt tên) mở lại cuốn vở tự truyện của Huyền — kể trọn bốn chặng từ *Nàng Thơ áo dài trắng* đến cánh cửa đèn đỏ Hà Nội `1930` bằng **châm biếm khô nhắm vào sự giả đạo đức và Âu hóa nửa mùa**, nhưng **giữ nguyên sức nặng bi kịch** ở mọi vết gãy cuộc đời Huyền và Lưu, kết bằng câu hỏi mở để người xem tự phán xét thay vì giảng đạo.
- **Điều kiện đầu vào:** Dựa trên [01_EDITORIAL_DIRECTION.md](../01_EDITORIAL_DIRECTION.md) (`nháp 2026-12-21`), [02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md) (Vũ Trọng Phụng mất `1939`, đăng dài kỳ `1936`, in sách `1939`; hết thời hạn bảo hộ thông thường tại Việt Nam, không dùng ấn bản/bản dịch hiện đại), [Khung-64-canh.md](Khung-64-canh.md), [04_STORY_ARCHITECTURE.md](04_STORY_ARCHITECTURE.md), [Chot-test-v11.md](../owner-review/Chot-test-v11.md), và [Chot-hinh-doc-sach.md](../owner-review/Chot-hinh-doc-sach.md). *Lưu ý trình tự:* `05`/`05b` bản dài đã soạn nháp trước khi có `03` này — `03` khóa lại ý đồ đạo diễn làm chuẩn đối chiếu chính thức cho `HG-1`, `direct-voice-acting`, và Layer 6 (`06`/`06b`).
- **Ràng buộc định dạng & ngách:** `1920×1080`, `30 fps`, H.264 High/`yuv420p`, dựng final trên **`vidkit`** (`D-186`: bản ngang không in cứng phụ đề karaoke, chỉ mang track phụ đề; *lưu ý đối chiếu với `Khoa-giong.md` cũ từng ghi sub karaoke màu*). An toàn theo [01_EDITORIAL_RULES.md §6](../../../rules/01_EDITORIAL_RULES.md) (`EDSA`, [`SRC-21`/`SRC-73`](../../../../README.md)): `Not Made for Kids`, `Altered content = Yes`, không ghi chữ *"Minh họa do AI vẽ"* lên khung hình, kể chuyện người lớn bằng ám chỉ văn học, không hình gợi dục/trần trụi. **Đo thật spike `SC-01..07` (`2026-12-22`, `Minh Khôi` `228,3` tiếng/phút):** `4,32` phút (`240,56 s` VO + `18,35 s` nghỉ) → dự phóng full `232` câu **`~20,8` phút**.
- **Phụ thuộc trọng yếu:** (1) Đã chốt `4/12` `Voice ID` cho spike `SC-01..07` ([voices.json](vi/voices.json): `Minh Khoi – Natural Storyteller`, `Ngọc Huyền`, `Hoàng Sơn`, `Ms Quin`), còn `8` vai `K2` chờ Owner chốt sau spike; (2) Đã lập **bộ ba Tầng 6** cho spike `SC-01..07` (`14` ảnh `16:9` `spike-16x9/`: [06_VISUAL_STORYBOARD.md](vi/06_VISUAL_STORYBOARD.md), [06_COMIC_PAGE_DIRECTION.md](vi/06_COMIC_PAGE_DIRECTION.md), [06b_AUDIO_DESIGN.md](vi/06b_AUDIO_DESIGN.md)); còn `SC-08..64` lập sau khi duyệt spike; (3) Sửa `2` lỗi hình tồn đọng đã ghi ở `Chot-hinh-doc-sach.md` cho full tập (cảnh `56` Huyền còn cầm vở sau khi đã trao ở cảnh `54`; riêng cảnh `04` đã được xử lý trên `PG04_master_16x9.webp` của spike); (4) Xác nhận miễn trừ nghiên cứu meme `MF-nn` nếu tập này không dùng trend mới; (5) **Chốt `D-07`:** dùng soft `.srt` theo `D-186` cho bản dài YouTube `16:9` hay áp `Rule 07` burn-in phía trên.

## 2. Trục Nội dung & Điểm tựa

### Trục nhân vật trung tâm & người chứng (`AMN-16` kể chuyện người lớn)
- **Điểm tựa cụ thể:** **Huyền** (trung tâm), **cuốn vở học trò sờn gáy** (vật chứng xuyên khung), **Quý** (khung gặp lại / người chứng), **người kể "tôi"** (bạn của Quý, kể lại từ cuốn vở).
- **Quan hệ với câu chuyện và mã bằng chứng:** Bám cấu trúc gốc `4` chặng của tiểu thuyết *Làm Đĩ* ([02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md): Tuổi dậy thì → Ra đời → Lấy chồng → Trụy lạc); lời thoại và lời kể viết mới hoàn toàn, không đọc nguyên chương.

### Phần còn lại của mục
- **`[HUM-SCHEMA]`:** **Huyền** — nhân vật văn học trung tâm (tuổi trong bản kể lại: tròn `20` tuổi từ cảnh `10`, theo [05_SCRIPT.md](vi/05_SCRIPT.md) Rev 3 `Owner chốt 2026-12-22`, *khác nguyên tác mô tả tuổi dậy thì trực diện hơn*). Chặng `1`: hỏi chuyện gia đình hai vợ và bị gạt đi. Chặng `2`: yêu Lưu (anh họ xa), định trốn, bị ép gả cho Kim; Lưu nghe tin đính hôn trước nên tuyệt vọng tự kết liễu, thư Huyền đến muộn chưa bóc. Chặng `3`: bị Kim dùng làm mồi giao thiệp với Tân (lược bỏ chi tiết bệnh xã hội của Kim trong nguyên tác vì `EDSA`), phát hiện vụng trộm, bị giáng xuống con sen; Tân sắp sang Pháp, thoái thác bằng hai nhẫn kim cương. Chặng `4`: bán nữ trang vào **Sài Gòn** tìm Tân thì bị kéo rèm từ chối, hết đường lui, sa vào sổ nợ bà chủ; nửa năm sau bị sang tay chuyển ngược ra **Hà Nội** (`SC-47`), viết lại đời mình trong cuốn vở trao lại người kể.

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo của video:** Theo [00_PROJECT_CONSTITUTION.md](../../../rules/00_PROJECT_CONSTITUTION.md), [01_EDITORIAL_RULES.md](../../../rules/01_EDITORIAL_RULES.md) (`[ED-PRIN-01..08]`), và [03_STYLE_GUIDE.md](../../../rules/03_STYLE_GUIDE.md). Thế giới quan: không phán xét đạo đức một chiều, không giảng đạo, không tô hồng bi kịch. Giọng kể: *deadpan* châm biếm khô, thân thiện như một người bạn kể lại chuyện thật, nhưng **ngắt hẳn chất đùa** ở `[NO-HUMOR ZONE]` (cái chết của Lưu, tang tóc lặng, đêm đầu tiên, khoảnh khắc Quý lặng người). Hình thức: tranh tĩnh mỹ thuật comic-panel Hà Nội `1930`, tông giấy cũ và mực nâu theo neo đã duyệt (`VP-098`).
- **Trình tự khám phá:** Mở tại điểm **hiện tại** (đêm gặp lại ở cánh cửa đèn đỏ) để đặt câu hỏi *"Ai đã đẩy Nàng Thơ đến đây?"*, rồi **mới hồi tưởng** tuyến tính `4` chặng từ cuốn vở, và khép lại đúng phòng nhỏ đêm mở khung — chưa lộ nguyên nhân hay kết cục trong `30` giây đầu.
- **Narrative Engine & câu hỏi trung tâm:** *“Huyền không tự nhiên sa ngã: từng câu hỏi bị gạt đi và từng giao dịch nhân danh lễ giáo/văn minh đã đẩy cô đi một bước.”* Câu hỏi treo: **Ai đã đẩy Huyền đến đây — và nếu chỉ một người làm khác đi thì là ai, khi nào?**
- **Hai engine & payoff thưởng thức:** *Knowledge Engine* đóng khung ngắn gọn (bối cảnh Hà Nội `1930`, tác phẩm `1936/1939`, xã hội Âu hóa nửa mùa — không biến thành bài giảng lịch sử). *Entertainment Engine*: châm biếm khô nhắm vào sự giả đạo đức (ông phán có vợ bé giảng lễ giáo, hội đồng bạn học *"không đứa nào biết thật"*, Kim khoe vợ như khoe xe, khách *"giảng luân lý về sau cùng"*) đan xen kịch tính đối chất `≥ 3` lượt thoại ở các cảnh nút (`SC-05, 14, 18, 19, 28, 32, 36, 43, 44, 55, 56`).
- **Kết quả nhận thức (`Supported Payoff / Final Understanding`):** Người xem tự nhận ra vòng đẩy gồm nhiều mắt xích (giáo dục giấu giếm, hôn nhân tiền bạc, phản bội, sổ nợ, xã hội hai mặt) và giữ lại sự tỉnh táo trước câu hỏi mở cuối tập — không có đáp án đạo lý đóng sẵn.
- **Hướng đề xuất & đánh đổi:** Chọn **`K2` (nhiều giọng cố định theo vai) + deadpan châm biếm có van điều tiết bi kịch**, thay vì `K1` (1 giọng kể trọn) hoặc hài meme ồn ào. *Đánh đổi:* `K2` tốn công chọn/khóa `12` Voice ID và kiểm đồng nhất âm lượng nhiều vai hơn, nhưng tạo sức nặng đối chất rõ rệt ở `SC-19, 32, 36, 43, 55, 56` và tách hẳn giọng Huyền khỏi người dẫn. *Đánh đổi hài:* giữ chất châm biếm khô hợp tiểu thuyết Vũ Trọng Phụng, không nhồi slang GenZ gượng vào bi kịch.
- **Dấu ấn & biến thể:** Kế thừa cách trình bày panel/inset/thẻ tiến độ của `AMN-15` nhưng trên tông giấy cũ mực nâu Hà Nội `1930` của `AMN-16`. Motif thị giác lặp: *cuốn vở*, *áo dài trắng*, *đèn đỏ*, *mũ rơi*, *chiếc lồng*, *hóa đơn / nhẫn kim cương*.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging và cửa mở (`Audience-First` — `D-233`):** `PACKAGING-EVIDENCE-COMPATIBLE` *(chưa `PACKAGING-LOCKED`, chờ Owner ký `HG-1`)*. Tránh từ khóa gây sốc/tình dục trực diện ở **tiêu đề, thumbnail và `30` giây đầu** (`01 §6`). Hướng cặp `Title + Thumbnail` đề xuất: tên tác phẩm + tên tác giả + câu hỏi xã hội (vd: *“Làm Đĩ — Vũ Trọng Phụng | Ai Đã Đẩy Nàng Thơ Xuống Dốc?”*, thumbnail chân dung Huyền đối lập hai nửa ánh sáng trắng/đèn đỏ, không hình gợi dục, không chữ *"AI vẽ"*). Cửa mở `30` giây đầu (`SC-01`, `~80` tiếng): định vị ngay Hà Nội `1930`, `Quý` và `"tôi"`, cánh cửa đèn đỏ, mũ rơi, Huyền xuất hiện; `SC-02` giới thiệu tên tác phẩm và tác giả Vũ Trọng Phụng (`1936/1939`) cùng cuốn vở sờn gáy — *cấm* dùng thẻ tiêu đề câm và *không* tiết lộ kết cục ở `SC-03`.
- **Nhịp & cầu nối độc lập:** `64` cảnh xoay vòng bố cục mỗi `4–8` giây ở đoạn thoại/hành động (full khung → comic `2` panel phản ứng → `3` panel hành động → insert vật phẩm → thẻ chặng/câu hỏi); chừa vùng sub sạch; tách rõ `4` mốc tiến độ *Chặng 1/4 → 4/4*. Người xem không cần đọc trước nguyên tác vẫn hiểu mạch nhờ lời dẫn tuyến tính và sơ đồ gia đình (hiện tuần tự theo onset giọng, giữ thêm `2,5 s` sau khi hoàn chỉnh như chốt `v11`).
- **Kết & hành động sau câu chuyện:** Trở lại khung mở (`SC-54..57`) → khép hình tại đêm mưa/bình minh (`SC-58..60`) → thẻ đúc kết không kết tội (`SC-61`) → câu hỏi bình luận mở (`SC-62`) → tease tác phẩm văn học Việt tiếp theo trên kênh *Thế Giới Truyện Cổ Tích* (`SC-63`) → thẻ credits ghi rõ nguồn truyện `1936/1939` và giọng/hình tổng hợp (`SC-64`).

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

#### Khung mở (`SC-01..02`)
- **Người xem học gì và vì sao quan trọng:** Gặp lại Nàng Thơ cũ sau cánh cửa đèn đỏ Hà Nội `1930`; biết rõ `"tôi"`, `Quý`, tác phẩm *Làm Đĩ* — Vũ Trọng Phụng (`1936/1939`), và cuốn vở học trò là nguồn của toàn bộ câu chuyện.
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** Sững sờ, tò mò muốn biết *vì sao*, không bị tiết lộ kết cục hay thủ phạm.
- **Bằng chứng và cấp thông tin:** [02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md) — thiết yếu.

#### Chặng 1 — Tuổi dậy thì (`SC-03..09`)
- **Người xem học gì và vì sao quan trọng:** Nhà ông phán giàu nhưng hai mặt (vợ cả lễ giáo, vợ bé được cưng); câu hỏi của Huyền bị gạt *"lấy chồng khắc rõ"*; bạn bè đồn đoán; làn sóng tân thời ập tới không kèm *"hướng dẫn sử dụng"*.
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** Hoài niệm ấm pha châm biếm khô (bữa cơm, hội đồng bạn học) rồi lắng ở `SC-07..08` khi niềm tin vào lời dạy dỗ sụp đổ.
- **Bằng chứng và cấp thông tin:** [04_STORY_ARCHITECTURE.md](04_STORY_ARCHITECTURE.md) — thiết yếu (chặng `1` giữ `0` hàm ý tính dục).

#### Chặng 2 — Ra đời (`SC-10..21`)
- **Người xem học gì và vì sao quan trọng:** Huyền tròn `20` tuổi, bước ra phố; yêu Lưu, vượt ranh giới (kể tiết chế), bàn trốn; bị cha ép gả Kim; Lưu tuyệt vọng tự kết liễu; Huyền khóc trong lúc thợ đo áo cưới.
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** Tươi sáng → ấm chân thành (`SC-14, 18`) → **ngắt đùa hẳn từ `SC-19`**, rơi vào `[NO-HUMOR ZONE]` ở `SC-20..21`.
- **Bằng chứng và cấp thông tin:** [04_STORY_ARCHITECTURE.md](04_STORY_ARCHITECTURE.md) & `Owner chốt tuổi 2026-12-22` — thiết yếu.

#### Chặng 3 — Lấy chồng (`SC-22..41`)
- **Người xem học gì và vì sao quan trọng:** Kim sùng Âu hóa nhưng coi vợ như trang sức/mồi câu doanh nhân Tân (do Kim kẹt vốn); vụng trộm bắt đầu; Kim dặn gia nhân đưa thư lạ cho ông trước → đối chất giáng Huyền xuống xó bếp (*con sen*); cha mẹ đóng cửa không cho về; Tân sắp sang Pháp, thừa nhận có dăm bảy nhân tình, thoái thác bằng hai nhẫn kim cương; Huyền bán đồ hồi môn vào **Sài Gòn** tìm Tân nhưng bị kéo rèm từ chối.
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** Châm biếm cay đắng với Kim/Tân → cao trào đối chất (`SC-32`) → lạnh lẽo, tủi nhục (`SC-33..41`).
- **Bằng chứng và cấp thông tin:** [04_STORY_ARCHITECTURE.md](04_STORY_ARCHITECTURE.md) — thiết yếu.

#### Chặng 4 — Trụy lạc & Khép vở (`SC-42..64`)
- **Người xem học gì và vì sao quan trọng:** Bơ vơ ở Sài Gòn, bà chủ dụ bằng cơm áo rồi ghi sổ nợ; đêm đầu ghi một dòng thô mặt sau vở cũ; nửa năm sau bị sang tay chuyển ngược ra Hà Nội (`SC-47`), gặp lại bạn cũ (`SC-50`), đổ bệnh; lật trang trắng đầu cuốn vở viết lại trọn đời mình `17` đêm; trao vở cho người kể; Quý lặng người; thẻ đúc kết & câu hỏi mở.
- **Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp:** `[NO-HUMOR ZONE]` tại `SC-42, 45, 56`; châm biếm duy nhất nhắm vào khách đạo đức giả ở `SC-46`; kết chậm, ráo mắt, tỉnh táo.
- **Bằng chứng và cấp thông tin:** [02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md) & [04_STORY_ARCHITECTURE.md](04_STORY_ARCHITECTURE.md) — thiết yếu.

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Ngôn ngữ thị giác:** Kế thừa `VP-098` và [Chot-test-v11.md](../owner-review/Chot-test-v11.md) — tranh tĩnh comic-panel Hà Nội `1930`, tông giấy cũ + mực nâu + vàng đất + điểm nhấn đỏ đèn lồng ở chặng `4`. Master hình **không có chữ đọc được**; chữ/thẻ chương/cây gia đình/nhãn tiến độ là lớp **`vidkit`**. Quy tắc inset: chỉ vẽ khi bổ sung thông tin hình chính chưa có (sơ đồ phả hệ cha trung tâm — vợ bé **không** nối xuống con vợ cả; vật chứng hai nhẫn, cuốn vở, đôi vòng hồi môn).
- **Điểm nhìn thấy được:**

#### Kho tư liệu nền (`assets/images/` — `99` ảnh)
- **Hình cần thấy, loại thể hiện và mã claim/asset:** `neo` (`12`), `neo-my-thuat` (`12`), `neo-boi-canh` (`22`), `inset-detail` (`52`) đã có trong repo (`assets/SHA256SUMS.tsv`). Phục dựng mỹ thuật Hà Nội `1930` (không dùng minh họa/bìa ấn bản hiện đại).
- **Sẵn sàng / quyền / nhãn công khai:** In-house AI artwork (`Altered content = Yes` khi đăng, không in nhãn AI lên hình). **Lưu ý tồn đọng từ `Chot-hinh-doc-sach.md`:** rà lại cảnh `04` (tuổi Huyền) và cảnh `56` (vở đã trao ở `54`).
- **Tầng phụ trách, năng lực và phương án dự phòng:** Layer 6 (`06_VISUAL_STORYBOARD.md` bản ngang `16:9` chưa lập) + `vidkit` (`1920×1080`). Chuyển động bằng `pan/zoom` nhẹ + `split/inset` panel, không dùng clip 3D.

#### Sơ đồ gia đình & đối lập không gian (`SC-04, 08, 15, 51, 54`)
- **Hình cần thấy, loại thể hiện và mã claim/asset:** Đồ họa lớp `vidkit` (cây gia đình hướng `2` đã chốt ở `v11`), hồi tưởng áo dài trắng đối lập phòng đèn đỏ (`SC-51`), khung khép lại đúng bố cục `SC-01` (`SC-54`).
- **Sẵn sàng / quyền / nhãn công khai:** Đã kiểm chứng một phần trong `VP-098` (test `35 s`).
- **Tầng phụ trách, năng lực và phương án dự phòng:** Layer 6 khóa thời gian giữ `2,5 s` sau onset giọng ở `SC-04`; kiểm lại bằng `video-frame` `1080p` tránh lệch text.

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe:** Chuẩn `K2` (`12` vai riêng biệt, màu giọng theo [Khoa-giong.md](vi/Khoa-giong.md) + `2` vai phụ `KHÁCH`, `NGƯỜI HẦU`), `eleven_v4` (`language_code="vi"`), mỗi câu một tệp (`D-212`). Gen full batch bằng **`gen_elevenlabs_tts.py`** (Python REST API + Request Stitching `scope=speaker`), không dùng IPA nội tuyến `"/.../"`, mọi từ ngoại ngữ dùng phiên âm Việt (`CV`→`xi-vi`, `Paris`→`Pa-ri`, `vest`→`vét`). Nhạc nền gốc/đã đăng ký (`BGM-02` piano & cello hoặc track mới trong `Docs/Resources/Audio/BGM/`), nhỏ hơn giọng và **dừng/rút hẳn** ở điểm bi kịch; đích `-14,0 LUFS`, true peak `≤ -1,0 dBTP`. Không *laugh track*, không tiếng cười giả.
- **Silence Map:** Nghỉ mặc định `0,45 s` giữa câu và `0,85 s` cuối cảnh; mở rộng khoảng lắng tại **`T002` (`0,6 s`, treo trước tiếng gọi `"Huyền?"`)**, **`T010` (`0,6 s`, trước phá tường thứ 4 `T011`)**, **`T011` (`0,85 s`, sau phá tường thứ 4)**, **`T094` (`1,4 s`, sau tin dữ về Lưu)**, **`T096` (`1,6 s`, khép `SC-20`)**, **`T142` (`1,2 s`, cú bật của Huyền ở `SC-32`)**, **`T184` (`1,6 s`, sau câu *"hôm nay tôi không soi gương"*)**, và **`T217` (`1,5 s`, sau *"chẳng buồn nhặt chiếc mũ"*)**.

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & nguyên liệu:** Kể như người bạn có chính kiến nhưng tôn trọng nhân vật; không giảng đạo; `0` meme hài trong `[NO-HUMOR ZONE]` (`SC-20, 21, 42, 45, 56`); ghi công tác giả `Vũ Trọng Phụng` (`1936/1939`) ở phần mở/credits và mô tả (`02_SOURCE_DOSSIER.md`). *Chưa có lượt nghiên cứu meme `MF-nn`:* cần Owner xác nhận miễn trừ trend mới cho tập này.
- **Audience Contract:** Khán giả trưởng thành Việt Nam (`Not Made for Kids`), không đòi hỏi đọc trước tiểu thuyết. Giữ rõ thuật ngữ thời `1930` (*ông phán*, *con sen*, *của hồi môn*, *làng chơi*) qua ngữ cảnh hình/lời; tách bạch rõ tuổi Huyền (`20` tuổi từ `SC-10`); mọi thông tin hình phải đọc được trên điện thoại.

## 4. QG-3 & 🔴 HG-1

- **`[QG3-CRIT-1]` (Nguồn & quyền):** 🟡 PASS có điều kiện — `02_SOURCE_DOSSIER.md` xác nhận tác phẩm `1936/1939` hết bảo hộ thông thường tại VN, không dùng ấn bản/bản dịch hiện đại; cần kiểm tra lại lưu ý nền tảng trước khi đăng.
- **`[QG3-CRIT-2]` (Khớp Audience Contract & `EDSA`):** ✅ PASS — `check_script_safety.py` đạt `OK (0 fail, 0 warn)` trên `long/vi` Rev 3 (`INFO SS-04` trên `T008/T094/T182/T232`); `30` giây đầu (`SC-01`) sạch từ nhạy cảm.
- **`[QG3-CRIT-3]` (Tuyên ngôn đạo diễn & `6` module):** ✅ PASS — đủ `6` module, không nhúng lời dẫn chi tiết hay danh sách shot.
- **`[QG3-CRIT-4]` (Hướng `K2` & đánh đổi):** ✅ PASS — nêu rõ đánh đổi `K2` vs `K1` và deadpan satire vs meme ồn ào.
- **`[QG3-CRIT-5]` (Tính khả thi hình ảnh):** 🟡 PASS có điều kiện — đã có bộ ba Tầng 6 + `14` ảnh `16:9` sạch cho spike `SC-01..07` (còn sửa `PG03` Quý mặc vét trước bản phát hành chính thức); `SC-08..64` còn chờ sau spike.
- **`[QG3-CRIT-6]` (Trải nghiệm nghe & Silence Map):** 🟡 PASS có điều kiện — đã khóa Silence Map, `voices.json` (`4/12` vai cho spike `SC-01..07`) & kênh `gen_elevenlabs_tts.py`; còn `8` vai `K2` chờ chốt sau spike.
- **`[QG3-CRIT-7]` (Phạm vi Packaging & CTA):** ✅ PASS — `PACKAGING-EVIDENCE-COMPATIBLE`, không hứa lố, CTA/tease tách riêng cuối tập.
- **`[QG3-CRIT-8]`:** ⚪ Pending — chờ quyết định của Owner (`HG-1`).

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `[Chờ Owner]`
- **Hướng được duyệt, phiên bản và điều kiện:** `[Chờ Owner: xác nhận K2 + danh sách Voice ID 12 vai, miễn trừ meme MF-nn nếu không dùng trend mới, tuổi Huyền 20 từ SC-10, và có dùng track phụ đề rời D-186 cho bản ngang 16:9 hay không]`
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** `[Chờ Owner khóa cặp Title + Thumbnail sạch từ nhạy cảm; sau khi ký mới chuyển Packaging sang PACKAGING-LOCKED]`
