# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 30 fps` · `vidkit.timeline` + `vidkit.comic` + `Presentation CLI` (`TPL-01..08`, `PL-01`, `BK-01..06`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-08`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.13` · `UPSTREAM_VERSIONS: 04 v1.3, 05 v2.2, Channel CH-7/CH-8 (D-214), episode-learning.json`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Revision thiết kế production v2.13: phân nhóm gen ảnh, diễn xuất theo trạng thái và mapping dựng. Final Pacing v2.12 (07:31.57) là baseline đã được báo cáo, chưa render revision này. Opening D giữ nguyên. QG-6 mở. [Final Pacing Pass](#8-bản-dựng-final-pacing-và-qc)
- **Phạm vi:** Director’s Beat Sheet `S00–S09` và Dialogue & Character Performance Pass cho `S04–S09`. Thời lượng do table read và nhịp diễn quyết định.

> **Revision v2.13 (đề xuất để Owner duyệt).** Giữ nguyên thoại Final Pacing, năm CK, mỹ thuật ZUP-01, cấu hình ElevenLabs và Opening D. Thay chỉ đạo tạo ảnh và dựng S04–S09; không đánh dấu asset mới, capability hay QC là hoàn thành. Các link repo, hash và số đo §8 là bằng chứng lịch sử do bản v2.12 cung cấp.

> **Creative principle:** Make the comic feel alive, even when nothing is moving. Chọn trang comic, shot lẻ hoặc master + controlled edit theo mục đích của cut. BP-14 khóa mỹ thuật ZUP-01. Master đã duyệt giữ bố cục, ánh sáng và continuity từng cảnh.

---

## 1. Quy ước Comic-first & chống Split-Attention (`BP-20`, `D-207`)

### 1.1. Đơn vị sản xuất

| Đơn vị | Định nghĩa | Ví dụ |
|---|---|---|
| `Generation Output` | Một ảnh nguồn cần tạo bằng ImageGen. | `MF-04` là một trang truyện. |
| `Narrative Frame` | Một hình hoặc panel có nhiệm vụ kể chuyện. | Hai panel trong `MF-04` có thể là hai narrative frame. |
| `Screen State` | Trạng thái thực tế trên timeline: ảnh, crop, split, hold, overlay hoặc tổ hợp các thành phần. | `SS-03C` hiển thị lịch dời hẹn trên split-screen. |
| `Selective Asset` | Thành phần cần điều khiển độc lập, chỉ tạo khi có mục đích cụ thể. | Biển thông báo đóng cửa, lịch, bong bóng thoại. |

**Thứ tự thiết kế:** Đạo diễn cut và ghi đủ artwork, pose và năng lực kỹ thuật theo CH-7 trước khi đối chiếu kho. Dự toán sản xuất sau khi chốt ý đồ.

Timeline 1920×1080 là chuẩn **đầu ra video**, không phải cam kết rằng công cụ tạo ảnh có thể xuất đúng độ phân giải này. Gen ở độ phân giải thực tế cao nhất phù hợp, kiểm tra crop và resample trước khi nhập timeline.

### 1.2. Phương thức tạo hình

| Dạng kể chuyện | Output | Khi sử dụng |
|---|---|---|
| `Khung truyện tĩnh` | `NEUTRAL` — nguyên cảnh kể chuyện, không bake thoại/UI/FX cần timing. | Đối thoại, phản ứng, thiết lập, kết thúc. |
| `Panel tuần tự` | `COMIC_PAGE` — nhiều panel cố định có thứ tự đọc rõ. | Đối lập kỳ vọng/thực tế, montage, khám phá. |
| `Motion comic biểu cảm` | Frame hoặc page + hiệu ứng dựng có chọn lọc. | Cú sốc, khoảng lặng hài, thay đổi tâm trạng. |
| `Chuyển động lớp chọn lọc` | Asset rời khi cần điều khiển độc lập. | Chỉ khi một vật thể, pose hoặc lớp che khuất cần chuyển động thực sự. |

**Quyết định production:** `COMIC_PAGE` là trang truyện có nhiều góc máy; `ACTING_SHEET` là lưới các trạng thái cùng máy quay (không phải trang truyện); `HERO_PLATE` là hình đơn ở kích thước sử dụng lớn; `CONTROLLED_EDIT` là chỉnh cục bộ từ anchor đã duyệt. Một tên PNG trong manifest là output logic, không mặc định một lượt gen. Chọn nhóm cụ thể ở §6.2c, tách panel rồi QC ở đúng kích thước xuất. Không bắt buộc tái sử dụng hoặc gom ảnh nếu làm giảm chất lượng.

Các tên trên mô tả cách kể trên màn hình. Approach A/B/C ở §6.2 mô tả cấu tạo artwork. Chọn cả hai theo nhiệm vụ của cut, không dùng skeletal animation. Không đánh đồng chất lượng với số lượng effect hoặc layer.

### 1.3. Phân biệt hình được gen và hiệu ứng được dựng

- `NEUTRAL`: không gen cứng speech bubble, subtitle, timer, clock, calendar, target phrase, chữ SFX, panel border hoặc effect cần xuất hiện đúng thời điểm.
- `COMIC_PAGE`: cho phép viền panel, bố cục chéo, halftone và màu cảm xúc cố định nếu là một phần của dụng ý nghệ thuật. Không áp lại cùng loại chia ô lên trang đã chia ô. Không bake thoại, UI thời gian, learning target hay timer.
- Chữ thuộc đạo cụ có ảnh hưởng trực tiếp đến việc hiểu chuyện (ví dụ biển gallery đóng cửa) ưu tiên dựng vector đúng phối cảnh. Không phụ thuộc vào chữ AI tự sinh để truyền tải thông tin quan trọng.
- `MasterFrameMotionLayer` chỉ dùng motion/crop của toàn ảnh khi phù hợp; không coi đó là chuyển động giải phẫu, lip-sync hoặc diễn xuất cơ thể thực sự.
- Dùng API và preset hiện có của `vidkit.comic`. Nếu thiếu kỹ thuật cần cho một cut, ghi bằng chứng và phương án thực hiện để giữ được hành động và phản ứng.

### 1.4. Chống Split-Attention

Giữ `LINT-COMIC-SPLIT-ATTENTION`: mọi `ImpactFrameLayer`, `SpeedLinesLayer`, `ComicSfxTextLayer` phải kết thúc trước hoặc nằm ngoài khoảng phát âm các cụm `CK-01..CK-05`.

- `CK-01`: I ended up...
- `CK-02`: It was pretty chill.
- `CK-03`: Something came up.
- `CK-04`: Can we take a rain check?
- `CK-05`: Let's play it by ear.

Hình và âm vẫn có thể bổ trợ nhau: một biểu cảm tĩnh, trạng thái đạo cụ hoặc lịch hẹn đơn giản được giữ trong lúc nghe nếu có tác dụng làm rõ nghĩa. Tránh đồng thời thay bố cục, phát SFX mạnh, hiện nhiều dòng chữ và phát âm cụm mục tiêu. Không cấm mọi chuyển động nhẹ hoặc hình ảnh có ý nghĩa trong lúc thoại.

**Nguồn timing.** Dùng take và timeline Final Pacing để rà thoại S04–S09. Các mốc đo ghi ở §8. Trước khi đổi cut hoặc FX, kiểm lại khoảng phát âm từng cụm học trên take thực tế.

---

## 2. Reference Pack & Continuity Lock (`BP-20`)

### 2.1. Reference đầu vào

| Ref / ID | Vai trò | Trạng thái sử dụng |
|---|---|---|
| `chr-01_gemma-dossier.jpg` | Khuôn mặt, tóc, tỷ lệ, fashion DNA của Gemma. | Dùng cùng dossier và outfit đính theo prompt. |
| `chr-02_cap-dossier.jpg` | Khuôn mặt, kính, tỷ lệ, fashion DNA của Cap. | Như trên. |
| `ref-09_corner-cafe-morning-open.jpg` | Canon quán café, vật liệu, màu, ánh sáng. | Kiểm tra góc nhìn. Nếu là ngoại cảnh, chỉ dùng cho nhận diện địa điểm; cần ảnh nội thất đã duyệt để khóa bố cục bàn. |
| `ENV-FRI-GEMMA` | Hành lang/căn hộ Gemma tối thứ Sáu. | Ref nội bộ đề xuất: lấy `MF-01` sau duyệt; sofa cùng căn hộ có thể là góc phòng khác. |
| `ENV-FRI-CAP` | Góc làm việc Cap tối thứ Sáu. | Ref nội bộ đề xuất: lấy `MF-02` sau duyệt. |
| `ENV-SAT-CAFE` | Bàn café, vị trí ngồi, cửa sổ, đạo cụ. | Lấy `MF-05` sau duyệt, dùng lại cho `MF-06`. |
| `ENV-SAT-MARKET` | Không gian, quầy hàng và palette chợ nghệ thuật. | Lấy `MF-08` sau duyệt cho `MF-09`. |

Các ID `ENV-*` là tên logic trong kế hoạch, không khẳng định file đã tồn tại. Đính kèm đúng ảnh canonical theo `.agents/rules/image-generation.md` trước từng lượt gen. Không gửi tất cả dossier một cách máy móc; ưu tiên ảnh nhận diện rõ người cần xuất hiện, model sheet đã được duyệt nếu có, sau đó ref continuity của shot liên quan.

### 2.2. Character canon & costume continuity

| Nhân vật | Canon cố định | Continuity theo thời điểm |
|---|---|---|
| Gemma | 23 tuổi, 164 cm, 7.25 đầu, mặt tim, mắt hạnh nhân, tóc tối có lọn hồng đặc trưng, Y2K Maximalist. | `FRI-OUT`: áo khoác tím, khuyên sao, túi holographic; chốt chi tiết từ MF-01. `FRI-HOME`: đồ ngủ tím, giữ kiểu tóc tiệc cầu kỳ để tạo visual gag. `SAT-OUT`: một bộ Y2K riêng cho thứ Bảy, chốt tại MF-05 và giữ qua MF-06..09. |
| Cap | 26 tuổi, 182 cm, 7.75 đầu, dáng cao thanh, tóc tối chải lệch, kính chữ nhật, Dark Academia. | `FRI-WORK`: áo tweed nâu, áo cổ lọ tối, chốt tại MF-02. `SAT-OUT`: outfit Dark Academia chốt tại MF-05; giữ nguyên qua MF-06..09. |

`SAT-OUT` là thiết kế cần Owner duyệt từ frame đầu của thứ Bảy; không tự coi một outfit mới là canon đã khóa. Không đổi khuôn mặt theo outfit. Chênh lệch 18 cm chỉ đối chiếu ở cùng mặt sàn/cùng độ sâu và tư thế phù hợp; không ép hình đứng và hình ngồi có độ cao pixel chênh đúng 18 cm.

### 2.3. Continuity manifest theo chuỗi

| Chuỗi | Khóa sau khi duyệt frame đầu | Trạng thái được phép thay đổi |
|---|---|---|
| `MF-01 → MF-03A` | Hallway, cửa, nguồn đèn, tóc, outfit, túi Gemma. | Điện thoại xuất hiện, nét mặt chuyển từ háo hức sang hụt hẫng rồi chấp nhận. |
| `MF-02 → MF-03B` | Desk, laptop, outfit, kính Cap, thời điểm chạng vạng. | Tư thế và biểu cảm mệt/áy náy. |
| `MF-01 → MF-04` | Nhận diện Gemma, kiểu tóc cầu kỳ. | Outfit chuyển sang đồ ngủ; thời gian chuyển từ chiều tối khô ráo sang đêm mưa; sofa là không gian khác trong căn hộ. |
| `MF-05 → MF-06` | Vị trí hai người, bàn ghế, hướng cửa sổ, cốc, bánh, outfit thứ Bảy. | Gemma xoay điện thoại mở checklist thứ Bảy về phía Cap. Cùng giao diện, thứ tự mục và vỏ máy qua quán, gallery và chợ. |
| `MF-05/06 → MF-07 → MF-08 → MF-09` | Outfit, tóc, kính, túi và đặc điểm khuôn mặt. | Đi từ café tới gallery rồi chợ; ánh sáng tiến triển hợp lý từ sáng sang trưa/chiều. Art print mua tại chợ xuất hiện dạng cuộn ở đoạn cuối; đạo cụ đã dùng có thể rời khỏi cảnh hợp lý. |
| `MF-10` | Gemma giữ nhận diện canonical. | Bối cảnh tình huống luyện tập mới, độc lập với timeline truyện; không bắt buộc giữ outfit thứ Bảy. |

Mỗi ảnh approved ghi lại ref IDs, tên output, revision, outfit ID, điểm continuity và phần crop có thể dùng. Dùng canonical ref làm nguồn nhận diện; không lấy liên tiếp ảnh mới gen làm chuẩn duy nhất gây drift.

---

## 3. Bản dựng và việc tiếp theo

- **Cả tập.** [Final Pacing Animatic 07:31.57](../owner-review/pacing-pass/pilot01-final-pacing-animatic.mp4) · [Timeline](en/timeline.final-pacing.json) · [Mốc QC](#83-bản-ráp-và-bằng-chứng). Opening D đã chốt, thoại S04–S09 và phần học đã ráp. QG-6 còn mở để kiểm trọn tập trên điện thoại.
- **Cảnh S06.** [MP4 thử trang 5 panel](../owner-review/pacing-pass/pilot01-s06-comic-page.mp4) · [Ảnh nguồn và chỉ đạo ráp](#kết-quả-tách-trang-owner-gửi). Đã có sheet Gemma và hai khung S06d, gồm [khung neo](../assets/images/final-pacing/art-06-02-exhibit-two-shot.png) và [Cap đáp “Deal.” đã duyệt hình](../assets/images/final-pacing/art-06-02-deal-two-shot.png). Kiểm nối hai khung trên timeline của cảnh. Cap ngước mắt lấy từ trang comic cho bản thử.
- **Cảnh S07.** [Trang comic 4 ô](../assets/images/final-pacing/art-07-01-page.png), 1148 × 1370. Đã có [ô bước tới](../assets/images/final-pacing/art-07-01-gallery-arrival.png), [pose khựng bước](../assets/images/final-pacing/art-07-01-gallery-halt.png), [Gemma nhìn lại lịch](../assets/images/final-pacing/art-07-01-gemma-checks-phone.png) và [Cap đổi hướng nhìn sang phải](../assets/images/final-pacing/art-07-01-cap-across-street.png). Ghép chữ biển khi dựng để khán giả đọc trước khi Gemma nhìn lại điện thoại.
- **Cảnh S08a.** [Khung mở chợ từ bên kia đường đã duyệt](../assets/images/final-pacing/art-08-01-market-across-street.png). Lấy khung này làm ref cho hướng qua đường, vị trí dãy quầy và ánh sáng.
- **Montage S08.** [Trang 3 ô đã ghép](../assets/images/final-pacing/art-08-01-page.png) theo thứ tự cờ và đồ thủ công → [Gemma sáng mắt, mặt dây sao vàng](../assets/images/final-pacing/art-08-01-gemma-eyes-light-up.png) → [Cap tập trung vào quai cốc men xanh, pose đã duyệt](../assets/images/final-pacing/art-08-01-cap-notices-pottery.png). Dùng chiếc cốc có quai tròn và họa tiết lá ở đây làm ref cho cảnh thử quai.
- **S08b — Thử quai cốc.** Owner đã duyệt [ô cận tay Cap giữ quai cốc](../assets/images/final-pacing/art-08-02-mug-handle-insert.png), [khung đặt cốc](../assets/images/final-pacing/art-08-02-mug-set-down.png) và [phản ứng Cap](../assets/images/final-pacing/art-08-02-cap-mug-reaction.png). Giữ tỉ lệ ngang cho inset tay và kiểm tra độ nét của nguồn 385 × 191 px ở kích thước dựng. Canh Foley lúc cốc chạm gỗ, giữ câu trêu của Gemma rồi mới chuyển sang phản ứng Cap.
- **S08c — Quầy poster.** Owner đã duyệt [trang hai ô](../assets/images/final-pacing/art-08-02-print-page.png) từ Gemma chỉ tấm in đến cận tranh thành phố bên kênh, cùng [khung sau khi mua](../assets/images/final-pacing/art-08-02-print-acquired.png) dùng làm mốc nối cuộn giấy nâu sang S09.
- **S09 — Cất điện thoại và trở lại cuộc trò chuyện.** Ba ảnh chờ duyệt gồm [two-shot đi bộ](../owner-review/pacing-pass/art-09-01-walking-checklist.png), [sheet cất máy ba ô](../owner-review/pacing-pass/art-09-01-pocket-action-sheet.png) và [two-shot sau khi cất máy](../owner-review/pacing-pass/art-09-02-callback-anchor.png). Cuộn poster giữ bên tay trái, điện thoại cất vào túi quần phải. Ô đầu của sheet bắt đầu ngay ở miệng túi, dùng two-shot trước đó để thiết lập động tác. Canh tiếng vải qua ô giữa, giữ ô tay đã buông rồi mới trở về ánh mắt hai người.
- **S09 — Miếng hài cuối và khung kết.** Ba ảnh chờ duyệt gồm [cặp ô Gemma nảy ý đi ăn kem và Cap bắt bẻ](../owner-review/pacing-pass/art-09-02-ice-cream-and-brow.png), [cặp ô Gemma đáp và Cap nhượng bộ](../owner-review/pacing-pass/art-09-02-idea-and-payoff.png) và [khung rộng nhìn từ sau](../owner-review/pacing-pass/art-09-02-rear-wide.png). Hai sheet cung cấp bốn trạng thái góc máy chung. Giữ bố cục đúng tỉ lệ khi tách ô, kiểm tra độ rõ của nét mặt ở kích thước sử dụng. Mở ra khung rộng sau câu cuối và giữ đủ lâu cho dư âm trước khi chuyển sang Notebook.
- **Đồng bộ mỹ thuật với BP-14.** [Gemma hạ điện thoại ở cửa](../owner-review/pacing-pass/art-04-01-door-phone-down.png), [khung sofa tiếp nối](../owner-review/pacing-pass/art-04-01-sofa-bun-match.png) và [Gemma xoay điện thoại ở quán](../owner-review/pacing-pass/art-06-01-phone-turn.png) đã được đưa vào [timeline Final Pacing](en/timeline.final-pacing.json) sau lượt duyệt video thử. S04 chuyển từ hụt hẫng sang tận hưởng. S06 nối khung xoay điện thoại với trang comic và checklist đã có.
- **Bản thử có tiếng.** [S04 — match cut, 5,47 giây](../owner-review/pacing-pass/pilot01-s04-match-cut-test.mp4) đặt FP01 sau cú cắt và dẫn mưa vào cùng cảnh sofa. [S06 — checklist và deadpan, 22,43 giây](../owner-review/pacing-pass/pilot01-s06-checklist-timing-test.mp4) dùng FP15–21, ambience quán, khung mở và cận Cap mới cùng inset checklist của bản thử trước.
- **Bản ráp nối cảnh.** [S04 đến đầu S07, bản đối chiếu](../owner-review/pacing-pass/pilot01-s04-s07-integration.mp4) đặt hai đoạn thử trong ngữ cảnh và nối qua khung bước tới gallery. [Bản sửa S04–S05, 34,13 giây](../owner-review/pacing-pass/pilot01-s04-s05-night-to-morning.mp4) dùng timeline Final Pacing đã gọn thoại, có khoảng lặng khi mưa tắt rồi mới mở mặt tiền sáng thứ Bảy. Kiểm hình và tiếng ở 720p30. Leo giữ vị trí ở cửa, [câu chào chờ thu](en/05b_VOICE_PRODUCTION.md#s05a--pickup-leo-ở-cửa-quán).
- **Phần truyện còn lại.** Tạo artwork và Foley theo [prompt sản xuất](#62c-prompt-sản-xuất--artwork-và-foley-final-pacing), sau đó ráp lại truyện và đối chiếu thoại với Notebook, Listen Again và Recall.
- **Nguồn dùng khi dựng.** [Asset register](en/produce/VP-026_en/asset-register.md) · [Audio Design](06b_AUDIO_DESIGN.md) · [Voice Production](en/05b_VOICE_PRODUCTION.md) · [Dữ liệu học dùng chung](../episode-learning.json).

## 4. Các phần học và kết tập

- **Episode Opening · TPL-01.** Giữ nhận diện The Corner Stories và thẻ tập. Đặt ở điểm ngắt tự nhiên, tránh chen vào cú ping hoặc nhịp phản ứng.
- **Notebook · TPL-02.** Giữ nền scrapbook và Polaroid. Hiện ngữ cảnh, cụm, nghĩa và ví dụ theo thứ tự. Giữ chữ lớn và đủ vùng để đọc, nghĩa của *rain check* dùng “Can we do this another time?”.
- **Listen Again · TPL-03.** Nghe sạch đủ năm mục trước lượt có transcript. Transcript khớp đúng take trong truyện và nhấn cụm có ích.
- **Comic Recall · TPL-04.** Câu hỏi → thời gian tự nhớ → reveal. Hình gợi ngữ cảnh, tránh lộ đáp án trước cue.
- **Your Turn · TPL-05.** Giữ POV Gemma, giấy co theo label và đáp mẫu. Nhãn và lời đáp nằm một cụm, không gán lời đáp cho Gemma. Giữ hai dòng “I'd love to, but something came up.” / “Can I take a rain check?”.
- **Summary · TPL-06.** Giữ trang tổng kết ổn định, đủ năm cụm và nghĩa, chữ đọc được trên điện thoại.
- **Closure và End Screen · TPL-07/08.** Chào rồi mới đưa CTA booklet bằng bìa thật. Giữ khu vực phải cho YouTube End Screen và kiểm vị trí trong Studio khi chuẩn bị phát hành.
- **Booklet và Passive Listening.** Cùng dùng nguồn dữ liệu bài học. Passive Listening giữ cảnh café ổn định, chọn sprite theo vai nghe/nói, đúng eyeline và biểu cảm.

## 5. Director’s Beat Sheet — Motion Comic

### 5.0. General — Định hướng chung

Phần này triển khai [CH-7 · Quy tắc đạo diễn cảnh truyện](../../../Channel/README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện). Khi bổ sung cut truyện, ghi theo đầu mục tại đây, nối cue theo mã cut sang [Audio Design](06b_AUDIO_DESIGN.md) và thử bằng animatic có tiếng trước khi chốt tranh mới. Opening đã duyệt là mốc đối chiếu trên [MP4 và QC](../owner-review/opening-directors-cut/QC.md).

- **Trải nghiệm người xem** — Kể một chuyện nhỏ về hai người học cách xoay xở khi kế hoạch thay đổi. Tối thứ Sáu, Gemma đang háo hức thì hụt hẫng vì lỡ hẹn. Cap áy náy và chủ động đề nghị giờ khác. Sáng thứ Bảy, lúc gallery đóng cửa, cả hai đã sẵn sàng thử một điều ngoài dự tính.
- **Diễn xuất và điểm nhìn** — Chọn khung theo điều nhân vật vừa biết hoặc đang chờ người kia trả lời. Gemma biểu lộ cảm xúc nhanh, Cap điềm hơn và thường phản ứng bằng ánh mắt hoặc giọng. Giữ mắt và đạo cụ trong khung khi chúng giải thích phản ứng. Trong cuộc gọi, hướng nhìn của cả hai về điện thoại đủ để nối hai không gian.
- **Ngôn ngữ comic** — Dùng khung rộng khi cần thiết lập quan hệ hoặc không gian. Cắt gần vào tay, mắt hay vật thể khi chi tiết đó đổi cách người xem hiểu cảnh. Inset dùng khi sự chú ý bị kéo sang một chi tiết mới. Split dùng khi cần đọc hai phản ứng cùng lúc. Giữ khung sau khi bố cục đã làm rõ điều người xem cần thấy.
- **Nhịp và âm thanh** — Lấy thoại thật làm mốc, rồi chừa chỗ để nghe tiếng động, đọc phản ứng và hiểu chuyển cảnh. Bước chân, ping và tiếng gõ dừng giúp kể chuyện ngay cả trước khi nhân vật lên tiếng. Để thoại nổi ở lời xin lỗi, câu dời hẹn và câu đáp. Thử khoảng lặng trên bản ráp có tiếng. Độ dài opening theo nhịp diễn.
- **Mức độ trình bày theo phần** — Trong Story Experience, hình và tiếng phối hợp để dẫn điểm nhìn. Learning Notebook cho người xem đủ thời gian đọc cụm và nghĩa. Passive Listening giữ bố cục ổn định và dùng diễn xuất để phân biệt người nói với người nghe. Xem §5.3 khi ráp ba phần.
- **Ảnh nguồn và cổng duyệt** — Chốt góc máy, diễn xuất và artwork cần thiết trước khi so kho. Kiểm crop và panel trên màn hình điện thoại, nơi nét mắt và chi tiết như máy hoặc biển dễ mất nhất. Opening đã được Owner chốt. Phần `S04–S09` theo CH-7 ở §5.2 là bản thiết kế để đưa vào animatic có tiếng.

[Chỉ đạo chuyển động và audit Vidkit theo shot](../owner-review/opening-directors-cut/motion-direction.md) áp dụng cho bản thử 45.385 s. Mục “Nâng cấp bản sản xuất sau B” ghi các lớp hạt, ánh sáng cục bộ, comic FX, camera và SFX đã đưa vào timeline. Các mốc kể dưới đây giữ làm tài liệu dựng gốc.

### 5.1. Opening Director’s Cut — `S00–S03`

Bản opening đi từ Gemma chuẩn bị cho buổi tối đến khi cô dịu lại và đồng ý hẹn sáng hôm sau. Các mốc trong yêu cầu theo shot là mốc tham chiếu từ brief. Xem [QC bản đã chốt](../owner-review/opening-directors-cut/QC.md), [chỉ đạo và triển khai theo shot](../owner-review/opening-directors-cut/motion-direction.md) và [cue âm thanh](06b_AUDIO_DESIGN.md) để đối chiếu bản xuất thực tế.

#### Gemma’s Friday Evening

Chiều thứ Sáu → thử đồ → phụ kiện → xịt nước hoa → gương → đồng hồ → ping. Mỗi cut bám sự thay đổi của Gemma từ háo hức đến bất ngờ. Giữ viền giấy, nét mực ZUP-01, cùng căn hộ và dấu sao ở má phải giải phẫu. Thoại, nhạc và Foley theo Opening D. [Ảnh tham chiếu bố cục](../owner-review/opening-directors-cut/references/) · [Prompt và ảnh nguồn opening](../owner-review/opening-directors-cut/image-prompts.md)

#### Gemma chuẩn bị · Opening bản D

Các mốc tính từ đầu MP4. Bản D dài 45,42 s, 960×540, 30 fps, mã băm rút gọn `82c7e028a68a`.  [Xem opening bản D](../owner-review/dynamic-motion-comic/preparation/opening-preparation-d.mp4) · [Timeline đã dựng](../owner-review/dynamic-motion-comic/preparation/timeline.json)

##### Thử đồ · 04,50–10,47 s

- **04,50 s.** Khung lớn giữ tay cầm món đồ và mặt đang phân vân của Gemma.
- **06,15 s.** Ô quăng áo chen vào từ phải. Đường viền xiên đi phía trên đầu Gemma. Ở ô còn lại, panel mới chỉ chồng lên vùng áo và nền.
- **07,80 s.** Hai lựa chọn trước thu về trái. Mắt và miệng vẫn đọc được trong cả hai ô. Áo tím chiếm ô lớn bên phải cùng nét vui của Gemma.

##### Phụ kiện · 10,47–16,27 s

- **10,47 s.** Cận kính cho thấy tay và gọng kính. Đáy khung dừng trên mắt để người xem đọc đây là insert đạo cụ.
- **11,77 s.** Ô má sao chen từ phải vào vùng đạo cụ. Giữ mắt, ngôi sao và miệng trong cùng ô.
- **13,17 s.** Son mở ô dưới trái. Má sao giữ ô cao độc lập ở phải.
- **14,37 s.** Má sao chuyển về ô trên phải, dây túi mở bên dưới. Giữ khe giấy giữa hai ô, kể cả lúc ô dây túi đang trượt vào.

##### Nước hoa và gương · 16,27–26,47 s

- **16,27–17,97 s.** Khung xịt đầu dẫn sang hai ô trước và sau lần xịt thứ hai. Ô bất ngờ lớn hơn, giữ mắt, miệng và chai nước hoa trong vùng đọc rõ.
- **17,97–19,27 s.** Giữ hai ô đứng yên qua khoảng im để đọc phản ứng.
- **19,27–22,97 s.** Reset sang cận tiếng cười. Hạ vùng crop để giữ hàm và cằm.
- **22,97–26,47 s.** Mở khung rộng trước gương, dành chỗ cho tay và hình phản chiếu.

##### Đồng hồ, ping và sang Cap · 26,47–36,73 s

- **26,47–29,32 s.** Giữ nguyên khung xem đồng hồ đến cuối câu, với mặt Gemma và cổ tay cùng trong khung.
- **29,32 s.** Giữ Ready bên trái. Ô điện thoại chen qua vùng đạo cụ phía phải, bên ngoài mặt Gemma. Chữ “PING!” hiện ngắn trong ô điện thoại.
- **29,68 s.** Thêm ô mặt dưới phải, chừa khoảng cho mắt và cằm. Thoại “Huh? A text?” vào khoảng 29,82 s. Ô này còn dùng biểu cảm tạm, chờ pose tò mò đúng khoảnh khắc.
- **31,96 s.** Tiếng bàn phím dẫn sang khung Cap và laptop. Cắt sạch trang Gemma, nền giấy chỉ còn ở viền ngoài.

**Cách kiểm khi dựng lại.** Xem panel ở frame bắt đầu, giữa và sau khi vào. Viền và ô chen đi qua nền, vùng áo hoặc đạo cụ. Khung cần đọc diễn xuất giữ trọn vùng mắt đến cằm. Insert dành cho kính hoặc bàn tay crop dứt khoát vào vật thể.

#### Cap dời hẹn và Gemma phản ứng

Hai đầu mục đồng hồ và ping dưới đây lưu ghi chú nhịp gốc cho phần đồng hồ và ping. Khi ráp, `S00B` và `S01` ở trên đảm nhận hai nhịp này, mỗi take chỉ dùng một lần. Tiếp tục từ `S02` đến hết `S03`.

##### `S01a` · `B01` · Gemma sẵn sàng

- **Ý đồ** — Thiết lập điều cô mong chờ
- **Diễn xuất** — Tay nâng cổ tay, vai và nụ cười mở. Giữ năng lượng nhanh nhẹn của Gemma.
- **Hình nguồn** — `MF-01`, khung hoàn chỉnh
- **Bố cục và điểm nhìn** — Khung rộng đủ tay, mặt và túi. Cổ tay dẫn mắt lên mặt.
- **Dựng và hiệu ứng** — Vào thẳng khung đã bố cục, giữ tĩnh lúc đọc giờ.
- **Thoại và điểm đồng bộ** — `T01a` “Five fifty-five! Ready to go—”
- **Âm thanh** — Bước chân `SFX-01` ngắn ở đầu, nhạc ấm `BGM-01` ra trước ping.
- **Khoảng giữ hình hoặc khoảng lặng** — Để chữ “go” dứt hoặc ngắt tự nhiên theo take.
- **Lý do chuyển cảnh** — Âm điện thoại cắt ngang đà của Gemma.

##### `S01b` · ping → Gemma nhìn máy

- **Ý đồ** — Chuyển sự chú ý từ kế hoạch sang tin nhắn
- **Diễn xuất** — `MF-01B` còn cười, dùng cho tò mò lúc vừa nhận tin.
- **Hình nguồn** — `MF-01` → `MF-01B`, thử inset điện thoại
- **Bố cục và điểm nhìn** — Reveal inset ở vùng phải, giữ tay cầm máy **và** mắt Gemma. Khung cũ đứng yên làm nền.
- **Dựng và hiệu ứng** — `comic-panel: inset`; vào trên transient ping. Chốt vị trí trước thoại. Nếu inset làm nhỏ mặt hoặc che cử chỉ, cắt thẳng sang medium `MF-01B`.
- **Thoại và điểm đồng bộ** — `T01b` “Huh? A text?” sau xung ping chính.
- **Âm thanh** — `SFX-02` chỉ một lần, hạ đuôi trước giọng. Nhạc đã rút.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử chừa khoảng nghe **0.2–0.4 s** nếu take cho phép.
- **Lý do chuyển cảnh** — Chuyển từ thứ Gemma nhìn thấy sang nguyên nhân khán giả sắp biết.

##### `S02` · Cap và lỗi laptop

- **Ý đồ** — Cho thấy lỗi công việc trước khi Cap giải thích
- **Diễn xuất** — Vai co, tay lên trán, mắt ở laptop. Cap đang mắc việc, không lạnh nhạt.
- **Hình nguồn** — `MF-02`, hai cỡ khung theo điểm nhìn
- **Bố cục và điểm nhìn** — Crop vừa giữ laptop đỏ và tay đang dở việc. Mở sang khung rộng thấy cả tư thế Cap nếu insert đủ nét.
- **Dựng và hiệu ứng** — Hai panel/cỡ cảnh kế tiếp, không push-in xuyên thoại. Màu đỏ đã có trong hình là điểm nhấn.
- **Thoại và điểm đồng bộ** — Để thấy lỗi trước khi vào “Hey Gemma…” (`T02`, Cap). Giữ laptop trong câu “something came up at work”.
- **Âm thanh** — Gõ phím `SFX-03` dẫn vào shot; rút khi lộ lỗi, trước CK-03.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.3–0.6 s** nhìn lỗi sau nhịp gõ cuối.
- **Lý do chuyển cảnh** — Từ rắc rối công việc sang việc Cap chủ động xin dời hẹn.

##### `S03a` · Cap đề nghị đổi lịch

- **Ý đồ** — Hiểu rằng Cap vẫn muốn gặp Gemma
- **Diễn xuất** — Cap mệt và áy náy; nét dịu đến từ giọng khi đưa ra giờ mới.
- **Hình nguồn** — `MF-03B`, khung hoàn chỉnh
- **Bố cục và điểm nhìn** — Medium vừa đủ mắt, kính và điện thoại.
- **Dựng và hiệu ứng** — Cắt từ laptop sang điện thoại ở khoảng ngắt sau “at work”. Sau đó giữ khung.
- **Thoại và điểm đồng bộ** — Nửa sau `T02` “Can we take a rain check on tonight? Tomorrow at ten?”
- **Âm thanh** — Thoại nổi trên nền phòng rất mỏng. Không thêm chime vào lời đề nghị.
- **Khoảng giữ hình hoặc khoảng lặng** — Để câu hỏi lên giọng rồi rơi trọn trước phản ứng.
- **Lý do chuyển cảnh** — Chuyển quyền chú ý từ người đề nghị sang người vừa nhận tin.

##### `S03b` · Gemma “Oh…” → “works.”

- **Ý đồ** — Cảm được hụt hẫng rồi chấp nhận
- **Diễn xuất** — Mắt Gemma hạ xuống máy; không gán nụ cười ở `MF-01B` cho câu trả lời này. Khung `MF-03A` không có động tác gật, chuyển sắc thái bằng take.
- **Hình nguồn** — `MF-03A` và `MF-03B`, khung riêng hoặc split ở khoảng nghỉ
- **Bố cục và điểm nhìn** — Thử split chéo tĩnh ngắn ở khoảng nghỉ sau “ten?”. Gemma vào ô trái, Cap giữ nhỏ ở phải; giữ mặt và máy ở cả hai. Đưa Gemma lên khung riêng trước “Oh”. Nếu split mất biểu cảm, dùng một cú cắt sang Gemma sớm hơn thoại.
- **Dựng và hiệu ứng** — `comic-panel: diagonal_split` rồi cut; giữ hình qua khoảng ngập ngừng sẵn trong `T03`. Lịch chỉ hiện sau “works” nếu người xem thử vẫn bỏ lỡ mốc hẹn mới.
- **Thoại và điểm đồng bộ** — `T03` Gemma “Oh... okay. Tomorrow at ten works.” Cap nghe, không cắt lại như thể anh đang nói.
- **Âm thanh** — Room tone rất thấp, hoặc giữ trống. Không BGM ở khoảng phản ứng.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.4–0.8 s** trước “Oh” và giữ thêm sau “works” đến khi câu trả lời lắng xuống. Nghe cả khoảng nghỉ trong take để tránh kéo dài hai lần.
- **Lý do chuyển cảnh** — Kết bản thử trong khung Gemma. Khi dựng phần sau, cùng mái tóc dẫn sang cú reveal bộ đồ ngủ.

#### Ghi chú revision thoại cho opening

Bản opening đã duyệt là baseline. Lời tự nói ở `S00` là lựa chọn thử riêng khi Owner mở revision; giữ khoảng lặng của gag nước hoa. Nếu thử lại `S02–S03`, thiết lập một trình tự đọc rõ: Cap nhắn xin gọi → Gemma thấy tin và bấm gọi → nghe âm kết nối hoặc thấy UI cuộc gọi → hai người đáp trực tiếp. Thử để Gemma hỏi “Everything okay?” khi nét cười vừa tắt, Cap nói rõ sự cố (`CK-03`), xin dời hẹn (`CK-04`), rồi chủ động chốt The Corner Café lúc mười giờ. Giữ khoảng ngập ngừng trước câu đáp của Gemma. Đây là hướng cho revision, chờ Owner duyệt trước khi thay bản opening.

### 5.2. Storyboard đạo diễn — phần truyện `S04–S09`

**General.** Lỡ hẹn lần đầu khiến Gemma chủ động tìm niềm vui một mình. Lần hai, Cap nhận ra một lựa chọn khác và Gemma chọn thử cùng anh. Đến cuối, Gemma vẫn nảy ra ý tưởng liên tục, nhưng cô cất checklist và tự chọn đi theo hứng. Giữ nguyên mạch diễn xuất, ánh sáng có nguồn và cue chuyển phần đã chọn. Dàn lại trang theo state dưới từng cut. Thoại Final Pacing đã thu cho các cut bên dưới. [Ghi chú nhịp đọc](#ghi-chú-bàn-đọc-s04s09). [Audio Design hiện hành](06b_AUDIO_DESIGN.md)

- **Gemma.** Tò mò, biểu cảm, hào hứng, biết ứng biến và quan tâm. Nói theo dòng suy nghĩ, tự trêu mình, phản ứng nhanh với Cap. Chừa nhịp khi sự háo hức rơi xuống hoặc nảy trở lại.
- **Cap.** Quan sát trước khi đáp, nói gọn, quan tâm qua hành động và giữ vẻ nghiêm túc khi đùa. Cho anh tự chọn dừng ở quầy gốm. Hai người là bạn trưởng thành, cùng có sáng kiến và biết hưởng ứng nhau. [Gemma và Cap trong Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md)
- **Continuity.** Gemma dùng cùng checklist trên điện thoại từ bàn café đến gallery và lúc rời chợ. Nhận diện qua vỏ máy, màu giao diện và ô triển lãm đứng đầu; không dùng bảng lịch giấy ở các cut mới. Vị trí cuộn poster và tay cầm máy phải ăn khớp trước và sau cú cất.
- **Quy ước bố cục.** Tỷ lệ vùng ghi theo canvas 16:9, từ trái hoặc trên. Giữ viền ngoài theo opening D. Cạnh ô và đường trượt chỉ đi qua nền, áo hoặc đạo cụ. Kiểm mắt, miệng và cằm ở đầu, giữa và cuối reveal. Mốc theo cue là điểm thử, khóa theo take sau khi bàn đọc. [Đường cong âm thanh và cue](#55-đường-cong-âm-thanh)
- **Năm cụm học.** Opening tiếp tục mang `CK-03` “something came up” và `CK-04` “take a rain check”. `CK-01` “ended up” và `CK-02` “pretty chill” xuất hiện khi kể tối thứ Sáu. `CK-05` “play it by ear” là lời đề nghị của Cap rồi trở thành callback của Gemma. Giữ tiếng Anh tự nhiên A2–B1.

#### `S04a` · `B03` · Căn hộ sau cuộc gọi
- **Trạng thái panel.** Giữ toàn khung cạnh cửa từ sau “works” đến khi Gemma nhìn lên vì nghĩ tới mì. Sau lượt tự nói, cửa sổ tối hơn mở thành inset ở trái trên, rộng khoảng một phần tư trang; tiếng mưa chỉ vào cùng khung kính đêm. Giữ mặt Gemma ở phải, rồi reset vào match cut.
- **Diễn xuất và góc máy.** Wide tĩnh, cửa sổ trái. Gemma hạ điện thoại, nhìn bộ đồ đi chơi, vai chùng xuống. Khi mắt bắt gặp sofa, cô ngẩng nhẹ như vừa nghĩ ra cách cứu buổi tối.
- **Nhịp hình–âm.** Để “works” lắng. Gemma hạ máy, liếc bộ đồ rồi nhìn sofa. Để hình tự kể, giữ room tone. Đêm xuống và đèn phố lên ở inset cửa kính trước khi nghe mưa.
- **Artwork.** Khung đứng cạnh cửa có điện thoại đã hạ; hai trạng thái vai/mắt trước và sau khi nghĩ tới mì.
- **Chỉ đạo chuyển động và ánh sáng.** Wide tĩnh, giữ khoảng trống ở cửa. Khi cửa sổ tối hơn và đèn phố đã lên, inset kính mới có mưa và phản chiếu lạnh. Đây là dấu hiệu thời gian sau khi cuộc gọi đã kết thúc.

#### `S04b` · `B03` · Đổi tối thứ Sáu bằng một cut
- **Trạng thái panel.** Match búi tóc từ khung đứng sang trang sofa rộng khoảng hai phần ba bên phải. Ô mưa ở trái giữ một nhịp; ô bát mì thấp bên trái chen vào khi đặt bát. Hai ô chỉ chồng nền/trang giấy. Khi Gemma yên vị, bỏ hai ô nhỏ và mở sofa ra toàn khung và cho hình kể gag trước lời duy nhất ở S04c.
- **Diễn xuất và góc máy.** Match cut từ Gemma đứng khép vai sang Gemma cuộn chân trên sofa trong đồ ngủ, vẫn giữ búi tóc. Giữ đầu và búi tóc gần cùng điểm trên màn hình để mắt nhận ra thay đổi trang phục và trạng thái.
- **Nhịp hình–âm.** Giữ búi tóc, góc đầu và vị trí mắt qua match cut. Đổi đồ đi chơi sang đồ ngủ và bát mì sát ngực. Chừa một nhịp cho người xem tự bắt được miếng hài; tiếng đặt bát và mưa đủ dẫn mắt.
- **Artwork.** Hai cỡ hình tương ứng với cặp pose trước/sau. Khung sofa cần có bát mì, túi đồ đi chơi đã đặt xuống và ánh TV có nguồn rõ.
- **Chỉ đạo chuyển động và ánh sáng.** Tiếp mưa ở kính sau sofa. Hơi bốc từ miệng bát, ánh TV dịu hướng từ màn hình. Dùng match cut ở tóc; giữ hình khi người xem nhận ra bộ đồ ngủ.

#### `S04c` · `B03` · Gemma thật sự thấy vui
- **Trạng thái panel.** Từ sofa mở sang cận vừa bên TV lúc Gemma cười. Giữ một tranh hoàn chỉnh qua lúc thả vai và câu tự nhận xét. Reset sang mặt tiền sáng hôm sau sau một nhịp nghe mưa lùi.
- **Diễn xuất và góc máy.** Cận vừa từ phía TV. Mắt Gemma còn dõi màn hình, cô bật cười nhẹ, rồi thả vai dựa sâu vào ghế.
- **Thoại Final Pacing.**

  - **Gemma** — You know what? This isn't so bad.

- **Nhịp hình–âm.** Giữ nhịp xem phim và tiếng cười trước câu tự nhận xét. Để Gemma thả vai hoặc ăn thêm một miếng rồi mới cắt sang sáng.
- **Artwork.** Pose bật cười và pose đã thả lỏng theo cùng trục, giữ ánh phản chiếu TV trên mặt.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh TV lạnh nhẹ trên mặt phía màn hình qua nhịp cười; hơi nóng chỉ trong vùng trên bát nếu còn lọt khung. Reaction hold tĩnh sau câu Gemma, không cần dấu truyện.

#### `S05a` · `B04` · Hẹn lại là hẹn thật
- **Trạng thái panel.** Giữ sofa sau câu cuối. Mưa lùi rồi để một khoảng lặng trước khi cắt thẳng sang mặt tiền sáng thứ Bảy. Giữ wide để thấy nắng, Gemma vẫy tay và Leo xoay biển OPEN. Chuông cửa dẫn vào khung trong quán.
- **Diễn xuất và góc máy.** Leo nhận ra Gemma rồi chào qua cửa. Gemma đáp bằng cái vẫy tay. Cap ở trong quán, hiện qua kính, nên lời về cà phê đợi đến khi cắt vào trong.
- **Thoại Leo · `FP-LEO01`.** “Morning, Gemma! Cap’s already inside.” Chờ take Leo. Bản thử để khoảng 0,70–2,65 s kể từ lúc vào wide cho lời chào.
- **Artwork.** Wide mặt tiền và two-shot ở bàn cho động tác đưa tách cùng ánh mắt Gemma sáng lên.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh sáng buổi sáng và bụi thưa ở rìa mảng sáng, kéo đến cut vào quán. Nối ambience trước cut; giữ mặt tiền đủ thời gian đọc.

#### `S05b` · `B04` · Cap nhận trách nhiệm
- **Trạng thái panel.** Giữ two-shot sau khi ô tách rút, giảm mật độ để nghe xin lỗi. Chuyển điểm nhìn qua tay Cap thả đĩa và mắt Gemma đón câu hỏi. Cắt sang khung kể của Gemma khi cô bắt đầu kể, không dùng wipe.
- **Diễn xuất và góc máy.** Two-shot qua bàn. Gemma nhận ra Cap đã gọi cà phê cho cô. Cap đáp gọn rồi hạ giọng xin lỗi, giữ tay cạnh đĩa. Gemma đón mắt anh rồi mỉm cười như sắp kể chuyện.
- **Thoại Final Pacing.**

  - **Gemma** — Morning! Wait—you got me coffee?
  - **Cap** — Your usual.
  - **Cap** — Sorry again about last night. So, what did you end up doing?

- **Nhịp hình–âm.** Cho tiếng tách dứt trước lời xin lỗi. Để câu hỏi và một lượt đáp ngắn nối nhau rồi mới vào câu chuyện tối qua.
- **Artwork.** Two-shot diễn xuất riêng cho lời xin lỗi, trục mắt và vị trí tách xác định để nối các cut sau.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh cửa sổ cố định; hơi cà phê chỉ phía trên tách trong nhịp đầu nếu miệng tách rõ. Giữ trục và khung ổn qua câu hỏi.

#### `S05c` · `B04` · Câu trả lời làm Cap bất ngờ
- **Trạng thái panel.** Giữ cận Gemma xuyên suốt hai câu mục tiêu. Bữa tối đã xuất hiện ở S04, nên lượt đáp chỉ cần một nét cười khi cô nhớ lại.
- **Diễn xuất và góc máy.** Cận vừa Gemma từ vai Cap. Nét cười nảy lên ở “pajamas”, rồi dịu xuống ở “pretty chill”.
- **Thoại Final Pacing.**

  - **Gemma** — I ended up eating noodles and watching movies in my pajamas.
  - **Gemma** — Honestly, it was pretty chill.

- **Nhịp hình–âm.** Giữ hình ổn định ở cả hai cụm học, với ambience quán mỏng và một khoảng ngắn trước khi Gemma đổi đề tài.
- **Artwork.** Reverse Gemma với pose vui và dịu; reverse Cap nhướng mày. Nếu dùng inset, bám tóc tối qua để chi tiết nối được với S04.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh sáng và khung ở cụm mục tiêu. Nếu cần hồi tưởng, mở/thu inset trong khoảng ngắt ở vùng rời mặt, không nhấn nhạc.

#### `S05d` · `B04` · Gemma mở kế hoạch
- **Trạng thái panel.** Trở lại two-shot khi Gemma đổi đề tài. Điện thoại vào vùng giữa bàn và góc máy tiếp tục qua đầu S06.
- **Diễn xuất và góc máy.** Gemma lấy đà để trình bày kế hoạch. Cap nghe và chuyển mắt sang điện thoại.
- **Thoại Final Pacing.**

  - **Gemma** — And now... I've got a plan for today!

- **Nhịp hình–âm.** Chừa khoảng im sau “pretty chill”. Giọng Gemma bật sáng thành cầu sang S06a, với room tone quán nối qua hai nhịp.
- **Artwork.** Dùng two-shot xoay điện thoại để nối sang S06 và giữ vị trí hai tách đã thiết lập.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ khung ổn định khi Gemma đổi đề tài. Để âm quán nối qua ranh giới beat.

#### `S06a` · `B05` · Gemma trình bày như đã sắp xếp xong
- **Trạng thái panel.** Setup với panel 01. Two-shot toàn trang, Gemma ở trái, Cap ở phải, điện thoại ở vùng giữa thấp hơn hai mặt. Tiếng tách xuống là neo cho Cap dời mắt từ Gemma sang máy. Duy trì khung khi nghe giờ lẻ.
- **Diễn xuất và góc máy.** Two-shot lệch về Gemma. Cô mở checklist trên điện thoại, xoay màn hình về Cap. Cap đặt tách xuống, nhìn lịch rồi hỏi lại khi nghe mốc giờ lẻ.
- **Thoại Final Pacing.**

  - **Gemma** — First, the art exhibit. Then lunch at twelve thirty, the bookshop at one fifteen, and—
  - **Cap** — Wait. One fifteen?
  - **Gemma** — Yep! I checked how long it takes to get there.
  - **Cap** — Of course you did.

- **Nhịp hình–âm.** Đặt tiếng tách xuống giữa các lượt thoại. Giữ đối đáp để người xem nhận ra cô đã thật sự tính đường đi trước khi cắt vào checklist.
- **Artwork.** Pose tay xoay điện thoại qua bàn, thấy tay Cap đặt tách; thiết kế checklist dùng tiếp trong S07 và S09.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh quán ổn định, để mắt đi từ tách đặt xuống đến điện thoại xoay về Cap.

#### `S06b` · `B05` · Lịch dày đến mức thành miếng hài
- **Trạng thái panel.** Inset rồi Scroll. Thu panel 01 vào khung trái khoảng 58–60%, giữ cả Gemma và Cap; panel 02 xiên nhẹ ở phải, tránh cả hai mặt. Hiện thêm dòng khi ngón tay cuộn tới tiệm bánh. Đặt tap theo ngón, đẩy nhịp nhẹ. Dừng các dòng rồi reset ngay qua Cap.
- **Diễn xuất và góc máy.** Insert từ phía Cap. Gemma cuộn checklist từ triển lãm, ăn trưa, hiệu sách tới tiệm bánh. Cho thấy còn nhiều mục dưới mép màn hình.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! And there's a little bakery nearby. We can go there at two!

- **Nhịp hình–âm.** Cuộn đúng lúc Gemma thêm tiệm bánh; dừng ngón tay và rút nhạc trước khi chuyển sang mắt Cap.
- **Artwork.** Điện thoại theo phối cảnh bàn, hai hoặc ba vị trí ngón tay khi cuộn; checklist đủ dấu nhận diện để gặp lại ở gallery.
- **Chỉ đạo chuyển động và ánh sáng.** Insert theo điểm nhìn Cap. Hai hoặc ba trạng thái cuộn theo mục; directional lines chỉ thử trên nhịp tay nhanh ngoài thoại mục tiêu, rút trước deadpan.

#### `S06c` · `B05` · Deadpan
- **Trạng thái panel.** Deadpan rồi Payoff. Reset trang sang panel 03 Cap nhìn xuống, chuyển sang panel 04 khi anh ngước lên, thử chừa một nhịp im trước câu hỏi. Sau câu, giữ panel 04 ở trái và reveal Gemma ở phải: nhìn xuống máy → giả vờ tìm ô → nói → nụ cười tinh nghịch đến muộn. Cap vẫn đọc được ở ô trái; giữ phản ứng của cả hai trước khi anh nói tiếp. Đây là state sequence, không phải bắt buộc đổi hình ở mọi lượt thoại.
- **Diễn xuất và góc máy.** Cận ngang mắt Cap. Anh đọc checklist rồi ngước lên, mặt vẫn nghiêm túc. Cắt sang Gemma giả vờ tìm chỗ thêm mục, rồi trả về mặt Cap để anh bắt được trò đùa.
- **Thoại Final Pacing.**

  - **Cap** — When do we breathe?
  - **Gemma** — Wait. I can fit that in.
  - **Cap** — Gemma.
  - **Gemma** — What?
  - **Cap** — We don't have to plan every minute. Let's play it by ear.

- **Nhịp hình–âm.** Cho một nhịp im trước “When do we breathe?”. Khi Gemma đáp “I can fit that in”, ngón tay giả vờ tìm ô trống rồi dừng. Giữ mặt Cap để khán giả kịp nhận ra Gemma hiểu câu đùa và cố tình hùa theo. Cho nụ cười tinh nghịch của cô tới muộn một nhịp. Giữ room tone và khung ổn ở `CK-05`.
- **Artwork.** Anchor cận Cap đủ nét full-frame, matched states nhìn xuống/ngước lên/giữ phản ứng/dịu lại; reverse Gemma tìm ô/đáp/nụ cười muộn/ngước lên. Thêm insert mắt hoặc tay nếu crop không đọc được. Xem mapping §6.2d.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop từ insert sang cận. Giữ máy và ánh sáng đứng yên, room tone thấp; cú chuyển mắt là chuyển động duy nhất trước tiếng Cap.

#### `S06d` · `B05` · Gemma vẫn muốn đi xem triển lãm
- **Trạng thái panel.** Trả sang two-shot mở, giữ ngón Gemma chạm mục đầu và gật nhẹ của Cap ở cùng khung. Không để overlay rơi lên “Deal”. Hard cut theo điểm chạm và câu chốt sang cửa gallery.
- **Diễn xuất và góc máy.** Gemma cười nhượng bộ và chạm lại ô triển lãm ở đầu checklist. Cap gật nhẹ và đồng ý một điểm đến; Gemma hài lòng.
- **Thoại Final Pacing.**

  - **Gemma** — Okay, okay. But the art exhibit first?
  - **Cap** — Deal.

- **Nhịp hình–âm.** Giữ phản ứng theo lượt, để “Deal” rơi rồi hard cut sang cảnh cô dẫn đường tới gallery.
- **Artwork.** Two-shot cùng trục bàn, Gemma chạm mục đầu và Cap gật nhẹ. Một anchor chung và một trạng thái kết thúc nếu động tác cần thay pose; không thay toàn cảnh bằng hai singles chỉ vì có hai lượt thoại.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ổn định đọc vẻ nhượng bộ. Match điểm chạm lịch sang biển/gallery ở cuối câu, không thêm âm báo để giành điểm rơi.

#### `S07a` · `B06` · Đà đi dừng trước cửa
- **Trạng thái panel.** Wide gọn hai người đi về cửa, chợ ngoài vùng nhìn. Bước chân dừng khi Gemma khựng; để khoảng trống phía cửa làm chỗ cho ô biển ở state sau, không pre-reveal.
- **Diễn xuất và góc máy.** Wide ba phần tư từ vỉa hè. Gemma đi nhanh trước Cap, vừa đắc ý vì đến đúng giờ thì dừng nửa bước. Giữ bên kia đường ngoài khung kể chuyện cho đến reveal.
- **Thoại Final Pacing.**

  - **Gemma** — Here we are! See? Right on time.

- **Nhịp hình–âm.** “Right on time” rơi ngay trước bước chân ngừng. Cắt sang biển theo ánh mắt Gemma.
- **Artwork.** Wide chung nhất quán, pose đến/dừng, sơ đồ vị trí cửa và chợ dùng xuyên `S07–S08`.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop theo bước Gemma. Lá thưa chỉ thử ở mép đường, nguồn sáng phố cố định. Cắt vào biển khi bước dừng.

#### `S07b` · `B06` · Người xem hiểu trước lời thoại
- **Trạng thái panel.** Giữ bố cục cửa làm nền. Inset biển ở trên trái ngay khi bước chân dừng; thêm ô Gemma dưới phải khi cô cúi vào máy. Hai ô không giao vùng mắt và chữ. Giữ cạnh nhau qua “my whole list”, để màu trang dịu xuống tự nhiên.
- **Diễn xuất và góc máy.** Insert theo điểm nhìn Gemma thấy biển “CLOSED FOR MAINTENANCE” trên cửa. Cắt nhanh về cận Gemma rơi ánh mắt từ biển xuống điện thoại mở lịch; trán nhíu, vai xệ.
- **Thoại Final Pacing.**

  - **Gemma** — Wait... it's closed? Seriously?
  - **Cap** — Looks like it.
  - **Gemma** — But I checked yesterday! Ugh... my whole list.

- **Nhịp hình–âm.** Cho đọc biển trước phản ứng của Gemma. Cap đáp ngắn. Cô nhìn điện thoại qua “I checked yesterday”, rồi giữ một nhịp ở cuối “my whole list.” Nhạc để ngoài nhịp hụt hẫng.
- **Artwork.** Insert biển rõ, cận Gemma hụt hẫng với điện thoại và trục mắt đi xuống. Chữ biển là lớp phối cảnh có kiểm soát.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ biển sáng rõ và để mặt Gemma lộ hụt hẫng. Nếu thử gloom lines, dùng ở lề trong khoảng im sau khi thấy biển, rút trước khi chuyển eyeline.

#### `S07c` · `B06` · Cap nhìn sang một khả năng khác
- **Trạng thái panel.** Thu ô biển, mở Cap ở phía phải bằng cú cắt theo mắt. Giữ phần Gemma vừa đủ trong rìa trái để thấy anh quan tâm. Ambience chợ vào nhẹ lúc Cap liếc qua đường. Reset khi điểm nhìn rời hai người.
- **Diễn xuất và góc máy.** Medium Cap từ cạnh Gemma. Anh nhìn cô trước, nghe cô dứt, rồi mắt dịch qua bên kia đường. Vẻ tò mò tăng lên trước khi giọng tươi lại.
- **Thoại Final Pacing.**

  - **Cap** — Hey. Look across the street.
  - **Gemma** — What?

- **Nhịp hình–âm.** Giữ Cap nghe sau câu cuối của Gemma. Một chút ambience chợ kéo mắt anh sang phố. Giữ âm đó đủ mỏng để lời gọi kéo được Gemma và người xem cùng nhìn.
- **Artwork.** Hai pose nghe và phát hiện của Cap, cùng mốc đầu và hướng nhìn ăn với khung rộng phố.
- **Chỉ đạo chuyển động và ánh sáng.** Khung Cap giữ ổn để đọc mắt từ Gemma sang phố. Chi tiết tiếng chợ bắt đầu khi mắt đổi hướng và mở cùng cut sau.

#### `S08a` · `B06` · Reveal chợ theo eyeline
- **Trạng thái panel.** Reset từ bố cục gallery chật, trầm sang wide qua vai nhìn qua đường. Sau câu đồng ý ở bên kia, mở khung chợ toàn trang. Giữ một nhịp không thoại để đọc màu và khoảng rộng trước khi vào montage.
- **Diễn xuất và góc máy.** Reverse wide qua vai từ phía gallery. Mép vai/cửa ở tiền cảnh, vỉa hè và đường ở giữa, chợ sáng hơn ở phía đối diện, mảng poster đọc được từ xa.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! Is that an art market?
  - **Cap** — Want to take a look?
  - **Gemma** — ...It's not on the list.
  - **Cap** — I noticed.
  - **Gemma** — Okay, let's go!

- **Nhịp hình–âm.** Cắt sang trục qua đường sau “What?”. Sau khi mắt đọc được chợ, để lời mời, câu nhắc checklist và câu đáp deadpan mở đường cho Gemma bật cười. Giữ tiếng chợ thấp dưới thoại.
- **Artwork.** Góc nhìn qua đường riêng, các lớp tiền/trung/hậu cảnh chỉ tách nếu thử chuyển điểm nhìn cần parallax.
- **Chỉ đạo chuyển động và ánh sáng.** Reveal theo eyeline qua đường. Ánh xuyên lá ở vùng sạp xa; chuyển động cờ hoặc lá giới hạn ở hậu cảnh nếu nguồn hình cho phép. Mở nền chợ trong cú cắt.

#### `S08b` · `B06` · Bước vào chợ và đổi vai
- **Trạng thái panel.** Mở bằng montage không thoại: wide dưới cờ vải, insert sản phẩm, mắt Gemma sáng lên, rồi Cap bị quầy gốm kéo mắt. Đặt Cap ở nửa trái, quai cốc ở ô dưới phải đúng tiếng chạm gốm; giữ mắt hai người khỏi mép inset. Sau đối đáp về quai, hướng mắt Gemma dẫn sang poster.
- **Diễn xuất và góc máy.** Medium giữa sạp. Cap tự dừng ở quầy gốm, cầm cốc và thử vòng tay qua quai như đang đánh giá rất nghiêm túc. Gemma trêu anh rồi chuyển mắt sang quầy poster.
- **Thoại Final Pacing.**

  - **Gemma** — Another coffee mug? How many do you have now?
  - **Cap** — Six.
  - **Gemma** — Exactly.
  - **Cap** — This one has a better handle.
  - **Gemma** — Incredible. Life-changing.
  - **Cap** — I thought so.

- **Nhịp hình–âm.** Cho hai người một nhịp khám phá khi vào chợ. Tiếng gốm đặt đúng xung tay nâng hoặc đặt cốc, tránh phủ câu về quai. Giữ cận quai thêm một nhịp để vẻ nghiêm túc của Cap thực hiện miếng hài.
- **Artwork.** Medium Cap chọn cốc, insert ngón tay và quai, reverse Gemma hưởng ứng rồi đổi eyeline sang poster.
- **Chỉ đạo chuyển động và ánh sáng.** Panel cận tay Cap và panel Gemma chỉ tranh vào theo động tác; cờ/rìa sạp chuyển động nhẹ giữa các nhịp. Dừng đổi panel khi tới câu Gemma.

#### `S08c` · `B06` · Từ tình cờ thấy đến muốn mang về
- **Trạng thái panel.** Thay inset quai bằng ô poster bên phải sau lời gọi. Sau nhịp cô quyết định mua, reset sang two-shot rời sạp với cùng bản in. Giữ khung yên qua “ended up” và để nụ cười Cap kết lượt.
- **Diễn xuất và góc máy.** Theo eyeline Gemma tới poster. Cap nhận ra màu poster hợp phòng cô; cô quyết định mua. Sau một cut lược thời gian, two-shot cho thấy cô đã cầm bản in đi ra.
- **Thoại Final Pacing.**

  - **Gemma** — Oh! Cap, look at those posters!
  - **Cap** — That colorful one?
  - **Gemma** — Yes! It would look amazing in my room.
  - **Cap** — It definitely matches your room.
  - **Gemma** — Right?! I'm getting it.
  - **Gemma** — We ended up finding something even better.
  - **Cap** — Not a bad morning.

- **Nhịp hình–âm.** Cho khán giả xem poster sau nhịp khám phá chợ. Giữ hai người và bản in khi Gemma đổi ý về buổi sáng. Ổn định hình ở “ended up”; cho âm chợ trở lại ở khoảng nghỉ thay vì cắt dồn dưới thoại.
- **Artwork.** Insert poster, hai người trước quầy và sau khi mua. Giữ cùng poster và trạng thái bao gói/cuộn khi ra phố.
- **Chỉ đạo chuyển động và ánh sáng.** Insert poster trả về two-shot trước cụm mục tiêu. Ánh nắng có hướng cố định, chuyển động lùi về nền; nán ở nét mặt Cap.

#### `S09a` · `B07` · Câu hỏi gọi lại checklist
- **Trạng thái panel.** Two-shot rộng vừa lúc đi, giữ cuộn poster và cùng hướng bước. Sau câu hỏi về schedule, mở inset điện thoại phía dưới ở vùng tay; giữ cả hai mặt trong khung trên.
- **Diễn xuất và góc máy.** Two-shot dọc vỉa hè rời sạp. Gemma giữ cuộn poster ở một tay, tay kia còn điện thoại. Cap liếc sang với nét nửa đùa.
- **Thoại Final Pacing.**

  - **Cap** — So... what's next on the schedule?
  - **Gemma** — Let's see...

- **Nhịp hình–âm.** Giữ nhịp hai người bước. Cap liếc sang khi hỏi; Gemma mở máy như thể sẽ đọc mốc tiếp theo rồi khung chuyển xuống tay.
- **Artwork.** Khung đi phố có cuộn poster, điện thoại, mắt Cap hướng Gemma và khoảng bước tự nhiên.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ hai người trong một hướng bước và dùng ambience loãng dần. Ánh chiều ấm, chỉ cần chuyển điểm nhìn vào tay sau câu hỏi.

#### `S09b` · `B07` · Gemma tự cất lịch
- **Trạng thái panel.** Nới inset tới bàn tay và miệng túi để đọc máy đi từ tay vào túi. Giữ cuộn poster ở tay kia làm mốc. Khép inset theo tiếng vải rồi mới nghe Gemma bỏ lịch, để hai mặt lấy lại trọng tâm.
- **Diễn xuất và góc máy.** Insert từ khuỷu tới túi. Gemma liếc lịch, khóa màn hình và cất điện thoại. Poster vẫn nằm ở tay kia. Hai trạng thái phải thấy rõ điện thoại đi từ tay vào túi.
- **Thoại Final Pacing.**

  - **Gemma** — Actually... forget the schedule.

- **Nhịp hình–âm.** Giữ một nhịp nhận ra đây là checklist cũ, nghe tiếng vải khi máy vào túi. Để hành động dứt rồi mới nói câu bỏ lịch.
- **Artwork.** Pose điện thoại còn trong tay và pose qua miệng túi, lớp che tay/túi nếu chuyển tiếp cần thấy vật đi vào.
- **Chỉ đạo chuyển động và ánh sáng.** Khung giữ tĩnh để nhận ra máy vào túi; tiếng vải tại điểm chạm. Chỉ lớp prop/che túi chuyển nếu compositing đọc rõ.

#### `S09c` · `B07` · Gemma nói lại câu của Cap
- **Trạng thái panel.** Giữ một khung ngang mắt và cùng trục. Đổi pose theo bốn nhịp: Gemma đề nghị ăn kem → Cap nhướng mày → Gemma cười tinh nghịch → Cap cười nhẹ. Dùng cut theo pose, giữ ổn góc máy, hình bóng và nền.
- **Diễn xuất và góc máy.** Two-shot ngang mắt. Gemma nhìn Cap với tay đã rời túi. Cap hơi nhướng mày, rồi cười khi nghe cô nhắc lại câu của anh. Hai người đi tiếp vài bước trước khi Gemma nảy ý tưởng ăn kem.
- **Thoại Final Pacing.**

  - **Cap** — Really?
  - **Gemma** — Yeah! Let's play it by ear.
  - **Cap** — Now we're talking.
  - **Gemma** — But can we get ice cream?
  - **Cap** — That's not a plan?
  - **Gemma** — It's an idea!
  - **Cap** — Fair enough.

- **Nhịp hình–âm.** Giữ khung ở `CK-05`, để một nhịp hưởng ứng sau “Now we're talking.” Đoạn ăn kem là nhịp hài nhỏ; để tiếng cười và âm phố kết lượt trước wide.
- **Artwork.** Cặp two-shot dùng cùng góc và nền: Gemma đề nghị rồi nhếch cười; Cap nhướng mày rồi mỉm cười. Giữ tay cô đã rời túi và cùng cuộn poster.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ hai-shot ổn định qua callback. Để mặt Cap và đuôi tiếng cười thực hiện nhịp phản ứng, tránh text/FX chồng lên cụm.

#### `S09d` · `B07` · Kết câu chuyện rồi mới mở sổ
- **Trạng thái panel.** Xóa bố cục gần, mở wide từ sau lưng, để đường phía trước thoáng. Sau tiếng cười mới đưa motif trở lại. Giữ wide đến tiếng mở sổ để Story và Notebook có ranh giới rõ.
- **Diễn xuất và góc máy.** Wide từ sau lưng hai người đi tiếp, khoảng phố phía trước rộng. Họ cùng hướng đi, Gemma vẫn ôm cuộn poster.
- **Nhịp hình–âm.** Cắt sau “Fair enough” và sau khi tiếng cười dịu. Giữ một nhịp phố và motif trở lại rồi mới mở Notebook. Giữ wide khoảng 2,5–3,5 s sau thoại làm điểm thử; đo riêng dư âm tiếng cười, tiếng mở sổ và thời gian trang ổn định. Không lấy mốc 0,7–1,0 s cũ làm giới hạn.
- **Artwork.** Wide kết có silhouette, continuity trang phục và cuộn poster, giữ chiều đi.
- **Chỉ đạo chuyển động và ánh sáng.** Wide kéo ra nhẹ về cuối hoặc cắt sang wide tĩnh; bụi ở mép nắng nếu đủ kín đáo. Giữ dư âm rồi mới mở trang sổ.

#### Ghi chú bàn đọc S04–S09

Đọc nguyên opening D trước khi vào các lượt thoại đề xuất dưới từng cut. Kịch bản sản xuất và take đang có theo [05_SCRIPT.md](en/05_SCRIPT.md).

- **S05.** Leo chào ở cửa sau nhịp mở sáng thứ Bảy. “Your usual” đặt trong quán, đi với tách cà phê. Để một nhịp trước lời xin lỗi rồi sang hai câu của Gemma mang cụm học.
- **S06.** Thử Gemma cố tình hưởng ứng. Cho Cap một nhịp trước câu hỏi và giữ mặt sau “I can fit that in”. Hai câu cần khoảng thở riêng.
- **S08.** Cốc gốm tạo mục tiêu nhỏ của Cap. Hành động xem quai nên đọc xong trước “Life-changing”. Thử giữ nụ cười trước khi lấy poster làm điểm nhìn mới.
- **S09.** Để thao tác cất máy xong trước “forget the schedule”. Câu đùa về kem là lượt đối đáp cuối, sau đó để wide và motif giữ dư âm.
- **Năm cụm.** Giữ hai cụm dời hẹn trong opening; “ended up” và “pretty chill” ở café; “play it by ear” đi từ đề nghị của Cap tới callback của Gemma. Không thêm mục học mới.

Bản ráp bằng giọng mới nằm ở [Final Pacing Pass](#8-bản-dựng-final-pacing-và-qc). Listen Again và Comic Recall trên Long đã nối sang đoạn thoại mới tương ứng. Passive Listening và Booklet còn chờ đợt đồng bộ sản phẩm.

### 5.3. Nhịp riêng của từng phần

- **Story Experience (`S01–S09`)** đổi bố cục khi đổi điểm nhìn, phát hiện hay tâm trạng. Mỗi lần nhìn sang ô mới có tác nhân trong hình, thoại hoặc tiếng động.
- **Learning Notebook (`TPL-02`)** giữ trang scrapbook ổn định. Cho người xem đọc cụm và nghĩa trước khi bổ sung ngữ cảnh hoặc ghi chú. Khi kiểm timeline, dành thời gian đọc theo độ dài thẻ và câu mẫu thực tế.
- **Passive Listening (`PL-01`)** giữ bố cục café ổn định. Sprite theo người nói, người nghe và eye-line. Chia câu theo audio, làm nổi cụm khi giúp hiểu nghĩa. Giữ mặt người nghe đủ sáng để đọc phản ứng.
- **Your Turn (`S10 / TPL-05`)** lấy mốc câu hỏi dứt → 7.0 s để tự đáp → hiện đáp mẫu hai dòng đồng thời với voice. Đo khoảng tự nói từ âm cuối câu hỏi, rồi kiểm riêng khoảng giữ chữ.

---

### 5.4. Cue chuyển phần toàn tập

- **Story → Notebook.** Sau hold của `S09d`, ambience phố rút. Tiếng mở sổ nối tới plate giấy/Polaroid rồi motif vào dưới lời. Chừa 2,80 s từ khi trang ổn định tới lời đầu.
- **Notebook → Listen Again.** Kết đủ năm thẻ rồi sang bố cục nghe quen thuộc, chime nhẹ và ngắt motif tại ranh giới. Lượt sạch đi hết trước lượt transcript. Cue vào lượt hai bằng thay đổi bố cục, giữ nền mỏng.
- **Listen Again → Recall.** Khoảng trống sau transcript cuối, click báo thử thách, rồi câu hỏi rõ và khoảng im. Dùng cửa sổ trả lời đo theo take ở §8.3.
- **Recall → Your Turn.** Từ hồi tưởng sang eyeline trực tiếp, thay bố cục thành POV và để room tone đỡ khung. Giữ 7 s sau âm câu hỏi trước lời đáp mẫu.
- **Your Turn → Summary.** Trở về motif chính. Giữ trang Summary 22 s trong bản Final Pacing để kiểm đọc đủ năm cụm và nghĩa.
- **Summary → Closure → End Screen.** Đi từ trang chữ về café và lời chào, sau đó sang booklet và vùng trống cho native end screen. Dùng đuôi motif/giọng chào, giữ 12 s cho end screen trong animatic. Kiểm vùng native trong Studio ở bản chuẩn bị phát hành.

### 5.5. Đường cong âm thanh

Năng lượng đề xuất đi từ háo hức → ping ngắt → hụt hẫng → sofa ấm → dồn nhịp checklist → khoảng im deadpan → hụt ở cửa đóng → mở không gian chợ → kết thư thái → trang sổ. Cue đồng bộ theo thoại Final Pacing và động tác thực tế của từng cut. Giữ ưu tiên thoại. Ambience/Foley làm rõ không gian và vật liệu. Comic accent chỉ nhấn sự kiện khi âm thực chưa đủ dẫn mắt.

- **Opening → S04a.** Giữ montage Foley và BGM gốc của opening D, nhạc gãy ở ping. Qua hết cuộc gọi và nhịp đứng cạnh cửa chỉ giữ room tone. Chuyển thời gian bằng cửa sổ tối, mưa `SFX-04` bắt đầu đúng inset kính đêm. Cue có sẵn, mô tả thời điểm mới.
- **S04b–c.** Mưa nối match cut. Tiếng đặt bát đồng bộ ô mì; TV xa không có lời phân biệt được. Chừa khoảng xem miếng hài trước câu tự nói duy nhất. Thử nền ấm rất nhẹ sau tiếng cười nếu cần. Note nguồn thiếu: Foley bát/mì và TV xa cần audition hoặc gen.
- **S05a–d.** Chime cửa dẫn vào ambience `SFX-05`. Tiếng tách trượt hoặc chạm đĩa vào inset dưới giữa, để dứt trước xin lỗi. Giữ nền quán mỏng và khoảng im cho nét cười nhẹ của Cap. Note nguồn thiếu: take tách riêng nếu ambience hiện có không đủ.
- **S06a–d.** Tách xuống mở setup, cue tap theo lúc phone inset vào. Khi checklist dài hơn, nhấn theo tay bằng tiếng tap ngắn hoặc nhạc tăng rất nhẹ. Reset Cap cắt nhạc/FX, thử im 0,8–1,2 s trước “When do we breathe?” tính từ âm cuối thực. Để thêm một nhịp sau “I can fit that in.” Note nguồn thiếu: scroll/tap điện thoại và motif nếu nhạc stock không khớp.
- **S07a–c.** Bước chân dừng chính lúc inset biển hiện. Không dùng âm báo hài vào chữ CLOSED. Hạ nhạc cho lời Gemma; ambience chợ lọt vào khi Cap đổi hướng mắt. Note nguồn thiếu: bước ngoài phố đúng bề mặt nếu stock chưa đạt.
- **S08a–c.** Mở `SFX-06` ngay wide qua đường. Để cờ, gốm, ánh mắt và âm người tạo montage không thoại trước đối đáp. Nhạc đường phố chỉ dùng nếu có nguồn đã kiểm, rồi hạ nền dưới lời. Foley quai/cốc chỉ nghe ở lúc tay nhấc hoặc đặt, để nhịp trống trước “Life-changing.” Giữ thoại rõ ở “ended up” và ổn định nền qua phản ứng Cap. Note nguồn thiếu: tiếng gốm chạm đúng thao tác.
- **S09a–d → Notebook.** Âm chợ lùi thành phố nhẹ. Foley vải/túi tại lúc máy đi qua miệng túi. Nhạc opening chỉ gợi lại ở wide kết sau lượt đùa về kem; chừa dư âm rồi dùng âm mở sổ và chuyển motif. Note nguồn thiếu: xác nhận tiếng túi và mở sổ; gen/thu sau nếu take có sẵn sai chất liệu.
- **Các phần học.** Mở đủ 5 thẻ Notebook → Listen Again lượt sạch → lượt transcript → Recall → Your Turn → Summary → Closure/End Screen. Rà độ dài từng câu nhớ và thời gian đọc Summary; dùng các mốc đo hiện hành ở §8 rồi kiểm lại trên điện thoại.

### 5.6. Nhịp và khoảng thở toàn tập

Mốc đo dùng bản Final Pacing ở §8. Kiểm lại khoảng thở khi thay pose hoặc cue. [Quy tắc nhịp AMN-15](../../../Channel/README.md#nhịp-và-khoảng-thở-trong-toàn-tập) · [Timeline Final Pacing](en/timeline.final-pacing.json)

- **Story Experience.** Giữ opening D. Sau cuộc gọi giữ dư âm trước khi sang kính đêm. Ở café, thử nhịp mắt và tách giữa các lượt. Giữ Cap trước deadpan, nán lâu hơn ở reveal chợ để khán giả nhìn xong rồi mới nghe câu mới. Wide kết giữ khoảng 2,5 s sau thoại trước khi mở Notebook. Với thoại mới, bàn đọc dấu ngắt ý và phản ứng theo cut, khởi đầu 0,2–0,6 s trong câu và 0,4–1,2 s giữa các lượt nếu hợp diễn xuất.
- **The Corner Notebook.** Mỗi thẻ hiện ngữ cảnh trước. Cụm vào cùng voice, giữ thêm khoảng 1 s, rồi mới lộ nghĩa khoảng 2,8–3,2 s. Ví dụ kế tiếp hiện 4–4,6 s, sau đó thu ví dụ để người học đọc lại cụm và nghĩa 2,8–3,1 s. Các state giữ cùng trang giấy và ảnh ngữ cảnh. Đầu chương có 2,80 s từ khi trang ổn định đến lượt đọc đầu.
- **Listen Again.** Chime, khung nghe đã vào rồi mới phát câu đầu. Giữ toàn bộ lượt sạch trước lượt có transcript. Thử 1,95–2,26 s từ hết file phát đến file kế, cộng/trừ phần im đã có khi kiểm bằng tai. Khoảng đổi lượt hơn 3 s, có bố cục phân biệt. Giữ ổn khung và chữ, không dùng zoom theo từng câu. Passive Listening dùng khoảng theo nguồn tập, giữ bố cục nghe ổn định.
- **Comic Recall.** Đầu chương ổn định khoảng 2,48 s trước prompt đầu. Phân thời gian tự nhớ 4,6 / 5,4 / 6,0 / 4,5 / 6,0 s theo câu. Giữ đáp án để đối chiếu thêm 2,1–2,8 s sau take, rồi mới chuyển câu kế.
- **Your Turn.** Giữ POV và tình huống khoảng 2,4 s trước câu hỏi. Chừa 7 s để tự nói tính theo âm lời, sau đó hiện đáp mẫu và giữ 3,45 s sau take để đọc hoặc tự nói lại.
- **Summary → Closure → End Screen.** Tổng kết giữ 22 s, năm cụm và nghĩa trên cùng trang. CTA xuất hiện ở End Screen, sau khi đã có lời chào và nhịp kết của câu chuyện. Kiểm đọc Summary và CTA trên điện thoại trước khi khóa.
- **Khoảng giữa các chương.** Hoàn tất hoạt động cũ → âm/chuyển trang → nhận ra bố cục mới → để mắt ổn định → mới nghe giọng. Không lấp khoảng đó bằng lời dẫn.

## 6. Đối chiếu artwork và năng lực dựng

### 6.1. Kiểm điểm nhìn và khả năng đọc

Ở phần truyện, kiểm khán giả hiểu hành động và phản ứng trước khi lời thoại giải thích. Ở phần học, kiểm đúng người nói và đúng take, câu hỏi chưa lộ đáp án, và đủ thời gian đọc hoặc tự nói. Ở phần kết, kiểm bìa booklet cùng khoảng trống của YouTube End Screen trên đúng bản xuất.

### 6.2. Quyết định artwork sau khi đạo diễn

`A` dùng artwork hoàn chỉnh; `B` dùng artwork hoàn chỉnh với overlay theo cue; `C` tách các thành phần phải điều khiển độc lập. Các mã cut ở §5.2 định nghĩa bộ hình và pose phải có. Kết luận dưới đây đối chiếu hình hiện có theo từng nhiệm vụ kể chuyện. Đây là yêu cầu artwork, chưa phải file được sản xuất hoặc xác nhận.

- **S04 · A/B.** `MF-04/04B` cho thấy mưa, sofa và Gemma đã cười, dùng làm tham chiếu không gian và đồ ngủ. Đặt mới khung sau cuộc gọi, cặp bố cục match cut và cặp trạng thái cận cười/thả lỏng. Nếu tách ánh TV, nó là overlay B trên tranh hoàn chỉnh.
- **S05 · A, C nếu có inset hồi tưởng.** `MF-05A` đáp ứng nhiệm vụ mặt tiền; kiểm hướng bước khi ráp. `MF-05` giữ trục bàn và vật dụng dùng làm ref. Đặt mới two-shot Cap xin lỗi, reverse Gemma chuyển từ vui sang thư thái và reverse Cap nhẹ nhõm. Cần tay Cap đẩy tách và tay Gemma với điện thoại cho cầu sang S06.
- **S06 · Trang comic + overlay B.** Trang Owner đã giao đủ setup, điện thoại, Cap nhìn xuống, Cap ngước mắt và Gemma payoff. Ghép checklist trong Vidkit. Cận Cap cần bản đủ nét cho master. Các pose sau payoff theo §5.2.
- **S07 · A/B.** `MF-07` cho vị trí và vật liệu mặt tiền. Với thiết kế mới, cần wide tới/dừng, insert biển, Gemma chuyển mắt xuống điện thoại và Cap chuyển từ nghe sang nhìn chợ. Chữ biển dựng B để đúng chính tả và đọc được.
- **S08 · A, C nếu parallax qua đường được chọn.** `MF-08A/B` có tư thế chỉ poster và kép chia sẻ niềm vui, giữ nếu khớp eyeline/print với shot liền kề. Đặt mới reverse qua đường, Cap thử cốc gốm, insert quai cốc và reverse Gemma hưởng ứng, insert poster nếu kích thước nguồn hiện tại không đọc được. Khi thay khung print, giữ cùng thiết kế và bao bì từ quầy sang phố.
- **S09 · A, C nếu dùng che khuất động.** `MF-09` dùng làm ref đường phố và trang phục. Đặt mới two-shot với điện thoại và cuộn poster, hai trạng thái tay/túi, two-shot sau khi cất máy và wide kết từ sau. Tách lớp tay, điện thoại và miệng túi khi cảnh thử cần chuyển động xuyên lớp che.

### 6.2a. Source còn thiếu · gen hoặc thu sau

- **S04a–c · Artwork.** Khung hạ máy với vai chùng, kính đêm cùng phối cảnh, cặp pose match búi tóc, bát mì đặt thấp, Gemma cười rồi thả lỏng. `MF-04/04B` dùng làm ref. Hơi bát và ánh TV cần mask đúng vùng nếu chuyển động độc lập.
- **S05a–d · Artwork.** Two-shot Cap đẩy tách; insert tách qua mặt bàn; reverse Gemma kể với biểu cảm thay đổi; Cap cười nhẹ và pose với tay lấy máy. Dùng khung tóc tối thứ Sáu đã có để thử inset, kiểm phần tóc còn đọc được.
- **S06a–d · Artwork.** Trang 5 panel đã nhận và dựng thử. Ba nguồn chờ duyệt gồm [cận Cap ngước mắt](../owner-review/pacing-pass/art-06-02-cap-looks-up.png) (nguồn 1672 × 941 px, kiểm độ nét khi dựng 1080p), [sheet bốn trạng thái của Cap](../owner-review/pacing-pass/art-06-02-cap-acting-sheet.png) và [sheet ba trạng thái cuộn checklist](../owner-review/pacing-pass/art-06-01-phone-action-sheet.png). Giữ checklist trên lớp riêng để khớp nhịp tay. Trước khi dựng, đối footage thử và các ảnh hiện có với beat ở §6.2c–d, kiểm registration giữa cận và sheet, rồi chốt những insert còn cần.
- **S07a–c · Artwork.** Hai trạng thái bước/dừng, insert biển đóng cùng góc cửa, Gemma hụt hẫng nhìn điện thoại, Cap nghe rồi nhìn sang phố. Biển cần để lớp chữ riêng nếu bảng gốc không rõ.
- **S08a–c · Artwork.** Reveal qua đường, Cap ở quầy gốm, cận tay và quai, reverse Gemma trêu, insert poster và hai trạng thái trước/sau khi mua. `MF-08A/B` là ref bố cục và bản in.
- **S09a–d · Artwork.** Cặp pose tay + điện thoại trước/sau khi cất, miệng túi và lớp che nếu cần; two-shot có cuộn bản in, wide lưng hai người. `MF-09` là nguồn tham chiếu quần áo và phố.
- **Opening nếu Owner mở revision.** Mặt màn hình/khoảnh khắc chuyển từ tin nhắn sang cuộc gọi, pose Gemma hơi bất ngờ. Giữ opening D làm mốc; chờ duyệt revision trước khi thay.
- **Voice và Foley.** Đã tạo take cho các lượt mới S04–S09 bằng Jessica và Mark. [Danh mục take](en/05b_VOICE_PRODUCTION.md#4-final-pacing--take-mới-s04s09-và-phần-học). Cần audition stock cho tiếng đặt tách, tap/scroll, tiếp xúc quai gốm, bát mì, bước ngoài phố và mở sổ; cue nào không có take đúng thì gen/thu sau. [Danh mục theo cue](#55-đường-cong-âm-thanh)

Khi đặt tranh, lấy nguyên art profile ZUP-01, approved master, canon/diễn xuất của đúng cut và continuity từ các khung liền kề. Wireframe Owner đính kèm là mẫu bố cục. [Prompt Kit và nguồn chuẩn](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md)

### 6.2b. Nhận và kiểm artwork

Dùng master ZUP-01 và ảnh canon làm ref. Khi nhận hình, kiểm giải phẫu tay, hướng sáng, phối cảnh, eyeline, trang phục và kích thước crop. Giao trang nguồn cùng các ô chính nếu có. Các overlay cần thay nội dung theo thoại hoặc thời gian phải còn chỉnh được. Đăng ký nguồn và quyền sử dụng trong asset register trước khi nhập bản sản xuất.

### 6.2c. Prompt sản xuất · Artwork và Foley Final Pacing

- **Cách gen ảnh.** Luôn đính kèm BP-14 làm chuẩn mỹ thuật, cùng master cảnh, dossier và outfit theo từng khối. Với trang comic, giao một file trang nguồn có các ô dễ crop. Với shot lẻ hoặc controlled edit, chọn một filename nếu mỗi lượt chỉ trả một ảnh. Dùng ảnh vừa chốt làm ref cho pose nối tiếp. Giao vào `assets/images/final-pacing/` tính từ thư mục Pilot 01.
- **Thứ tự giao.** ART-06-PAGE đã nhận (bản thử 1182 × 1330). Dùng làm reference, không bắt buộc gen lại. Ưu tiên anchor Cap ngước mắt đủ nét, sau đó các matched sheets, action inserts và two-shot kết S06; tiếp tục S04, S05, S07–S08 và S09 theo manifest. Khi một lượt gen chỉ nhận một ảnh, chạy đúng một nhóm OUTPUT JOB hoặc một edit, không gửi danh sách tất cả nhóm để công cụ tự ghép. Giữ phần PRIMARY ART DIRECTION và character canon tương ứng trong mỗi lượt.
- **Tên nguồn và output.** Mỗi prompt có OUTPUT JOBS cụ thể. Tên sheet/page mới là file nguồn; tên plate cũ giữ nguyên làm interface với timeline. Mọi output bổ sung đều là đề xuất chưa gen. Ghi source, crop box pixel, kích thước thật và kích thước tối đa trên canvas vào asset register; không ghi kích thước mong muốn như kích thước đã nhận.
- **Âm thanh.** Prompt bên dưới dành cho ElevenLabs Sound Effects. Một file cho mỗi thao tác. Các duration là độ dài nguồn để thử, canh điểm sync sau khi nhận hình. Opening D, voice Final Pacing và các bed mưa, quán, chợ đã có.

#### Prompt ART-06-PAGE · Trang 5 panel S06

- **File nguồn.** `assets/images/final-pacing/art-06-page-overplanned-saturday.png`. Đây là trang artwork dùng để tách ô. Bố cục video thay đổi theo state sau khi tách.
- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06 · master cảnh](../assets/images/MF-06_cafe-overplanned.jpg) · [MF-05 · trục bàn](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg)
- **Wireframe Owner · ref bố cục video.** [Setup](../owner-review/pacing-pass/s06-comic-page-references/01-setup.png) · [Inset](../owner-review/pacing-pass/s06-comic-page-references/02-inset.png) · [Scroll](../owner-review/pacing-pass/s06-comic-page-references/03-scroll.png) · [Deadpan](../owner-review/pacing-pass/s06-comic-page-references/04-deadpan.png) · [Payoff](../owner-review/pacing-pass/s06-comic-page-references/05-payoff.png). Dùng ref này cho thứ tự reveal và thứ bậc khung. Dùng BP-14 cho nét vẽ và cách dựng gương mặt. Dùng MF-06 cho ánh sáng và không gian café.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — THE OVERPLANNED SATURDAY
Create one coherent five-panel comic page in Gemma and Cap's morning café. Gemma eagerly shows how carefully she planned the day. The growing checklist gets absurd. Cap takes one silent beat before looking up, then Gemma earnestly pretends to schedule time to breathe. Use continuity of the table, two cups, window, hand positions, clothes, motivated morning light and the very same matte muted-plum phone case. Gemma is screen-left and Cap screen-right in the establishing two-shot. Preserve their reciprocal eye-lines in singles. Keep Cap's near-frontal close-up and tiny eye movement readable in isolation. Match panel 03 and panel 04 camera, head scale, shoulders and background so the eye-line is the main change.

OUTPUT — ONE COMIC SOURCE PAGE
Deliver one landscape or portrait RGB PNG at the highest useful native resolution, targeting about 4096 × 4608 if available. Use three rows. One broad panel 01 in the top row. panel 02 and panel 03 separate in the middle row. panel 04 broad enough for full-frame use and panel 05 narrower beside it in the bottom row. Give panel 01 and panel 04 an inner 16:9-safe crop with eyes, mouths and hands intact. Design panel 05 to crop into the right side of a two-panel payoff. Show all four corners of the smartphone screen in panel 02 and keep the thumb clear of the center. Use thin dark ink contours and even pale gutters. Leave a clean picture area inside every panel. Keep all action, hair and hands within their own cells, with extra room near edges for crop. Do not merge cells or repeat panels. Use no printed panel numbers, dialogue, title, embedded checklist, fake icons, watermarks or third-party logos. Phone screens are editorial surfaces with no baked interface. The attached wireframes guide staging and sequence. BP-14 controls ink, material rendering and printed texture.

panel 01 — SETUP. Eye-level café medium two-shot. Gemma proudly rotates the phone toward Cap with an eager smile, phone low between both clearly visible faces. Cap puts his own cup on its saucer with a small controlled gesture and drops his gaze to the phone. Keep enough calm context around them for the two-shot to fill the first video state and later be placed on the left.

panel 02 — ESCALATION. From Cap's side of the table, an insert on the same phone, with Gemma's thumb just at a side edge and the full screen free. Use the neutral screen as a plane for a checklist that the editor will lengthen later. The phone reads at small size and no screen glare hides the editing surface.

panel 03 — ANTICIPATION. Near-frontal medium close-up of Cap from the established table axis. Cap examines the phone below frame, eyes down behind the rectangular glasses, mouth relaxed and closed. The dry beat is small. Match panel 04 closely.

panel 04 — DEADPAN. Same framing, lens, shoulders and light as panel 03. Cap raises his eyes and chin just enough to look toward Gemma, mouth at rest before the question. Quiet, plain, kind; no comic grimace. Leave a safe area around hair, glasses, eyes and chin for both a wide single and a split crop.

panel 05 — PAYOFF. Matching café reverse on Gemma. She looks down at the same phone, thumb hovering as if she is sincerely looking for a slot for breathing. Preserve the small knowing smile, clear eyes and the whole lower hand gesture for “Wait. I can fit that in.” Leave clean space around her face and keep the phone in the lower half for the reveal.
```

##### Tách panel và ráp theo cue

- **Nhập source.** Giữ PNG gốc. Đánh dấu hộp crop pixel sau gutter rồi xuất `art-06-page-p01-setup.png`, `art-06-page-p02-phone.png`, `art-06-page-p03-cap-down.png`, `art-06-page-p04-cap-up.png` và `art-06-page-p05-gemma-payoff.png`. Crop xác định bằng Pillow hoặc công cụ ảnh sẵn có, rồi khai từng ảnh đã tách trong Vidkit. Kiểm pixel thực ở kích thước sử dụng lớn nhất, ưu tiên panel 01/panel 04 với crop full-frame 1920 × 1080. Nếu crop mềm hoặc mất mặt/tay thì đặt lại panel với nhiều diện tích hơn hoặc dùng prompt shot lẻ tương ứng.
- **Setup · S06a.** panel 01 phủ khung. Nghe tiếng tách khi Cap dời mắt. Gemma, Cap và máy cùng đọc được.
- **Inset · chuyển sang S06b.** Đặt panel 01 bên trái và reveal panel 02 hơi xiên ở phải bằng `comic-panel` kiểu `inset`. Dùng viền sáng của trang video và đặt cạnh insert ngoài hai mặt. Checklist mở bằng triển lãm, 12:30 Lunch và 1:15 Bookshop.
- **Scroll · FP19.** Giữ panel 01/panel 02. Dời nội dung trong mặt kính, mở thêm 2:00 Bakery và các dòng phía dưới theo câu Gemma. Tiếng chạm nhỏ bám ngón tay, dùng cùng crop điện thoại. Chỉ cần edit ngón nếu cần thấy chuyển động tay thực sự.
- **Deadpan · trước FP20.** Dừng dòng, rút nhạc, reset sang panel 03, chuyển đúng trục sang panel 04 khi Cap ngước nhìn. Giữ room tone và khoảng đọc mắt trước “When do we breathe?”. Nếu miệng cần một state rõ, dùng controlled edit trên panel 04.
- **Payoff · FP21.** Giữ panel 04 bên trái, reveal panel 05 bên phải theo “Wait. I can fit that in.” Giữ phản ứng Cap sau câu. Nhịp trấn an và “Deal” vẫn đi theo §5.2, thêm pose theo ART-06-02 khi cần.

##### Kết quả tách trang Owner gửi

- **Source đã nhận.** [Trang 5 panel](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) kích thước 1182 × 1330. Sau khi bỏ gutter và viền in, các ô lần lượt là Setup 1144 × 446, Phone 524 × 370, Cap nhìn xuống 601 × 370, Cap ngước lên 595 × 431 và Gemma payoff 528 × 431 pixel.
- **Bản dựng thử.** [MP4 S06 · 22,43 s](../owner-review/pacing-pass/pilot01-s06-comic-page.mp4) · [Timeline](en/timeline.s06-comic-page.json). Shot setup chiếm đầu cảnh. Lịch mở lúc 00:06.24, thêm dòng lúc 00:15.63, reset sang Cap lúc 00:17.21 và chuyển sang payoff lúc 00:19.74. Dùng thoại FP15–FP21 và nền quán. Đây là đoạn thử từ setup đến câu đáp của Gemma.
- **Cận Cap.** Dùng [panel 04](../assets/images/final-pacing/art-06-page-p04-cap-up.png) cho bản thử. Khi soát master 1080p, kiểm lại độ nét của crop 595 × 431 ở khung lớn và quyết định có cần tạo bản riêng.
- **Sheet Gemma đã nhận.** [Ảnh gốc 1672 × 941](../assets/images/final-pacing/art-06-02-gemma-acting-sheet.png). Dùng [ô dưới trái](../assets/images/final-pacing/art-06-02-gemma-sheet-search.png) cho nhịp giả vờ cân lịch và thử [ô dưới phải](../assets/images/final-pacing/art-06-02-gemma-sheet-smile.png) sau câu đáp. Dùng panel payoff từ trang gốc khi cô nói “Wait. I can fit that in.”. Các ô đổi vị trí tay rõ rệt, nên kiểm bằng cut và reaction hold. Ô cười lớn dành cho nhịp hào hứng.
- **Khung neo S06d đã nhận.** [D1 · Gemma chỉ vào điện thoại](../assets/images/final-pacing/art-06-02-exhibit-two-shot.png), RGB 1672 × 941. Cả hai ở đúng bàn café, eyeline đọc được, màn hình trống và hai tách vẫn hiện. Dùng ảnh này làm ảnh neo cho edit D2 để giữ trục máy, đạo cụ và hướng sáng. Kiểm độ nét ở kích thước phát hành sau khi ráp.

#### Prompt ART-06-02 · S06c–d · Deadpan và câu đáp của Gemma

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) (master cảnh) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính kèm [trang ART-06-PAGE](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) và [panel Cap ngước mắt](../assets/images/final-pacing/art-06-page-p04-cap-up.png). Khóa trục bàn và vỏ máy bằng `art-06-01-phone-turn.png` khi đã chốt.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — CHARACTER-DRIVEN LIMITED ANIMATION
The joke is a shared game: Cap asks a dry question; Gemma understands and deliberately plays along, then the smile gives her away. Cap waits, then gently reassures her. Do not make him condescending or her genuinely confused. This pickup covers S06c–d only: scrolling has just stopped. Keep the established café axis, Gemma screen-left and Cap screen-right in the shared shot. In matched states keep camera, glasses, head scale, shoulders, phone, cups and background fixed except for purposeful acting. Use subtle eyes and brow for Cap, more expressive shoulder and hand energy for Gemma. The editor will hold the quiet beat, reveal the reaction panel, then return to a shared two-shot; do not bake timing, lettering or effects into the source.

OUTPUT JOBS — SPECIFIC PRODUCTION GROUPS
A1 — HERO_PLATE: art-06-02-cap-looks-up.png. Generate a borderless 16:9 close-up using the received panel 04 as acting reference, not as a low-resolution texture to enlarge. This is the full-frame deadpan anchor. Leave room for a left-side split crop.
A2 — ACTING_SHEET: art-06-02-cap-acting-sheet.png. 2 columns x 2 rows, equal cells in reading order: cap-reads, cap-breathe, cap-hold, cap-reassures. Attach A1 as the locked anchor. Extract the four filenames below. For any full-frame state that fails crop/registration, make a dedicated controlled edit from A1 rather than stretching or morphing. The question may be voiced over A1 itself; a speaking-mouth variant is optional, not a lip-sync requirement.
B — ACTING_SHEET: art-06-02-gemma-acting-sheet.png. 2 columns x 2 rows: gemma-search, gemma-fit-it-in, gemma-delayed-smile, gemma-exhibit-first. Use panel 05 as the reverse-angle anchor. All four cells retain complete hands/phone and match the eye-line; clear space for split. Extract four named states. Replace any weak cell individually.
C — COMIC_PAGE: art-06-02-detail-page.png. Two separate cells, cap-eyes-detail and gemma-search-thumb. These are optional pickups only if existing ART-06-PAGE or ART-06-01 cannot supply a legible and correctly timed insert; not obligatory screen cuts.
D1 — HERO_PLATE: art-06-02-exhibit-two-shot.png. Set this shot entirely inside the same morning café shown in the two-shot reference. Both characters remain seated at the same table; the next destination exists only as a future item on Gemma's phone. Use the café setup panel as the primary composition reference. Deliver D1 by itself on the first run.
D2 — CONTROLLED_EDIT: art-06-02-deal-two-shot.png. Use the approved D1 as the locked anchor for Cap's small nod and Gemma's delayed smile. The cap-deal single is a conditional pickup for an alternate cut.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-06-02-cap-reads.png
Cap medium close-up near eye level. Chin neutral, eyes lowered behind his rectangular glasses toward Gemma's phone. Mouth relaxed closed. Keep the unobtrusive café window and seat as stable spatial anchors.

art-06-02-cap-looks-up.png
Match cap-reads exactly for camera and shoulders. Cap has lifted just his eye-line toward Gemma and slightly raised his chin. A still, open-eyed, straight-faced read for the silent beat before the question. Mouth closed. No eye roll.

art-06-02-cap-breathe.png
Match cap-looks-up with a small, natural speaking-mouth change for “When do we breathe?”. Keep his quiet eye contact, shoulders and rectangular glasses fixed. Do not telegraph the joke.

art-06-02-gemma-fit-it-in.png
Reverse medium close-up for “Wait. I can fit that in.” Gemma leans a fraction toward the phone, eyes down as if finding a free slot, thumb hovering over the blank screen, mouth in the middle of the line. Playfully sincere, with the hint of a smile arriving late. Keep the whole face present and the phone down in the lower third.

art-06-02-cap-hold.png
Match cap-looks-up. Cap's eyes hold on Gemma after her answer, mouth closed, one brow shifts a fraction. Leave the joke the room it needs. This frame is also the silent lead into his gentle “Gemma.”

art-06-02-cap-reassures.png
Same Cap close-up. Jaw eases, gaze stays on Gemma. Restrained conversational mouth as he says “We don't have to plan every minute” and then “Let's play it by ear.” No winner's smile and no lecturing finger gesture.

art-06-02-gemma-exhibit-first.png
Match Gemma reverse. She looks back up at Cap with a small reluctant smile and a slightly raised eyebrow. One thumb approaches the first slot at the top of the same phone. Her shoulders loosen before she asks whether the art exhibit can still come first.

art-06-02-cap-deal.png
Same eye-level Cap setup. A tiny nod just beginning, softening around the eyes and a small conversational mouth for “Deal.” Keep the close-up useful on the right side of a split.

ADDITIONAL DERIVED PLATES
art-06-02-gemma-search.png
Same reverse as fit-it-in, eyes down, thumb suspended above the screen as if searching for a gap. Mouth closed; she is consciously playing along.

art-06-02-gemma-delayed-smile.png
Same reverse, thumb settles, eyes lift slightly and a restrained mischievous smile arrives after the line. No large jump in posture or hair.

art-06-02-cap-eyes-detail.png
Extreme close-up of Cap's eyes through the same glasses, pupils lowered toward the screen, quiet brows. Keep lens reflections consistent; use only if a crop of A1/A2 is inadequate.

art-06-02-gemma-search-thumb.png
Close insert of the same phone and hovering thumb just before the pretend search ends. Match existing screen plane and case.

art-06-02-exhibit-two-shot.png
Match the café setup two-shot: Gemma seated on the left, Cap seated on the right, eye-level framing, morning window light, the same wooden café table and both ceramic cups on their saucers in view. Gemma holds the muted-plum smartphone low over the table, touches the first slot on its blank editable screen, then looks at Cap with a small hopeful smile. Cap looks back, quietly listening. Eyes, hands, both cups and phone remain legible. The subjects are deciding where to go later. No museum interior, display cases, artifacts, sculptures, pedestals, gallery walls or pointing at a physical exhibit.

art-06-02-deal-two-shot.png
Match exhibit-two-shot exactly for camera, lighting and table. Cap gives a tiny nod and Gemma settles into a pleased smile. The phone remains visible and both hands are physically plausible.
```

#### Prompt ART-06-01 · S06a–b · Điện thoại và checklist

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) (master cảnh) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính kèm [trang ART-06-PAGE](../assets/images/final-pacing/art-06-page-overplanned-saturday.png) và [panel điện thoại](../assets/images/final-pacing/art-06-page-p02-phone.png). Dùng `art-06-01-phone-turn.png` làm ref vỏ máy cho các insert và S07/S09.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION — SETUP AND ESCALATION
Gemma proudly presents her plan; Cap sets his coffee down and tracks the expanding checklist. Gemma screen-left, Cap screen-right. The plan is on the same muted plum smartphone used in S07 and S09. Keep all four screen corners trackable, no baked UI or glare across the usable plane. Capture distinct ready/action/settled poses, not repeated talking portraits. The edit will reveal the phone insert, scroll rows and stop movement before the deadpan.

OUTPUT JOBS — SETUP AND ACTION
A — HERO_PLATE: art-06-01-phone-turn.png, matched to panel 01, full-width two-shot. Retain a safe left-side crop with both faces and the phone; generate fresh if the received setup crop lacks resolution or clear action.
B — ACTING_SHEET: art-06-01-phone-action-sheet.png, 3 equal cells in one row, same table-level phone angle: checklist-top (thumb ready), checklist-scroll (thumb travelling), checklist-stop (thumb settled). Use panel 02 as framing anchor. If the crop fails screen geometry or detail, generate checklist-top alone then controlled-edit the two later states with the exact phone corners. The phone UI scrolls independently in editing.
C — COMIC_PAGE: art-06-01-cup-action-page.png, 2 cells: cup-before-contact and cup-contact. Only omit a pickup if the approved setup or existing insert visibly communicates the same action. Preserve Cap's cup and hand orientation.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-06-01-phone-turn.png
Eye-level medium two-shot. Gemma proudly rotates the phone toward Cap to show her careful schedule, screen low over the shared tabletop. Cap quietly sets his own cup down, then looks toward the screen. Keep her other hand clear and the two cups in their established positions.

art-06-01-checklist-top.png
Table-level three-quarter insert from Cap's side of the table. Gemma holds the same phone in her supporting hand. Show all four screen corners, the case and a waiting thumb to one side. Establish this angle for checklist-top and checklist-scroll.

art-06-01-checklist-scroll.png
Match checklist-top in framing, angle and grip. Move only the free thumb upward along the edge of the glass and a small natural wrist response. Leave the central screen clear for editorial rows and keep the same material reflections and table.

ADDITIONAL DERIVED PLATES
art-06-01-checklist-stop.png
Same phone, grip and table as checklist-scroll; thumb has stopped at the edge, screen remains clean.

art-06-01-cup-before-contact.png
Low tabletop detail: Cap's fingers support the cup a little above its own saucer, not Gemma's cup.

art-06-01-cup-contact.png
Matched detail: cup base meets saucer, fingers still touching handle, no spill. Preserve all props.
```

#### Prompt ART-04-01 · S04a–b · Cú match cut tối thứ Sáu

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) (master cảnh) · [MF-01](../assets/images/MF-01_gemma-ready.jpg) · [MF-04](../assets/images/MF-04_gemma-pajamas-rain.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma FRI-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-out.jpg) · [Gemma FRI-HOME](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-home.jpg).

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Gemma wears the approved FRI-OUT outfit at the door and the FRI-HOME pajamas on the sofa. Remove going-out gear after the cut. Match the same elaborate bun, head position and face across the two plates.

SCENE DIRECTION
Treat the elaborate black-and-raspberry bun as the match point, with the hair silhouette, eye line and head center at the same coordinates and scale in the two 16:9 plates. The change in place, costume and mood reads on the cut. Keep the apartment's established décor, motivated lamps and window direction consistent. Preserve the right cheek star if that side of the face is visible on either side of the cut.

OUTPUT JOBS — MATCH CUT
A — HERO_PLATE: art-04-01-door-phone-down.png, full-frame 16:9. B — HERO_PLATE: art-04-01-sofa-bun-match.png, full-frame 16:9, generated with approved A attached. Match screen-space head and bun placement, not physical camera location. The locations and time change. C — CONTROLLED_EDIT: art-04-01-door-idea.png, same doorway frame as A, slight eye/shoulder lift before the cut. Use if the change of intention cannot be communicated by A and the next image.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-04-01-door-phone-down.png
Medium-wide oblique interior near the doorway. Gemma still wears her Friday going-out outfit. The call is over and the hand holding the phone has dropped, shoulders softly sag. She glances toward the sofa as a new idea begins, mouth relaxed. Keep the wet-window motif out of the focal area until the next beat.

art-04-01-sofa-bun-match.png
Medium-wide from the TV side. Place Gemma's head, tilt and bun precisely on the match point from door-phone-down. She now wears her Friday home clothes and holds warm instant noodles on the sofa. Eyes pick up the screen with a small, surprised smile. Keep her elaborate hair from the going-out scene and leave the lower-left region free for inserts.

ADDITIONAL DERIVED PLATE
art-04-01-door-idea.png
Match door-phone-down; Gemma's gaze shifts toward the sofa, shoulders lift slightly, the phone remains lowered. No sudden change in makeup, hair or room.
```

#### Prompt ART-04-02 · S04b–c · Mưa, mì và thư thái

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) (master cảnh) · [MF-04](../assets/images/MF-04_gemma-pajamas-rain.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma FRI-HOME](../../../Channel/characters/gemma/outfits/gemma_outfit_fri-home.jpg).
- **Reference nối cảnh.** Đính `art-04-01-sofa-bun-match.png` để nối vị trí đầu, bát và sofa.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Gemma wears the approved FRI-HOME pajamas. Keep the earlier elaborate bun for the visual gag and use the sofa reference for the accessories still visible.

SCENE DIRECTION
Follow the approved Friday night sofa art for couch, bowl, window and lighting. Warm lamp light from the room and restrained cool TV bounce can coexist on fabrics and skin. Keep the source bowl and its motif consistent. Reserve any lit window or steam as local details, crossing neither Gemma's eyes nor mouth.

OUTPUT JOBS — DETAIL PAGE AND ACTING
A — COMIC_PAGE: art-04-02-page.png, two cells: window-rain and bowl-settle. Keep window and bowl inserts large and unobstructed.
B — HERO_PLATE: art-04-02-gemma-laugh.png at intended full-screen crop.
C — CONTROLLED_EDIT: art-04-02-gemma-relaxes.png from B, locked camera, shoulder drop and softer smile. For independent steam or TV bounce, keep the base art clean enough to mask; do not duplicate baked steam with a moving overlay.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-04-02-window-rain.png
Tight detail insert of the same apartment window at night, cool city beyond with amber reflections. Small drops and a few narrow wet trails confined to the outside face of the glass. Match the sofa master window divisions, viewing axis and exposure. No person in this insert.

art-04-02-bowl-settle.png
Low detail of pajama cuffs, hands and the established ceramic noodle bowl as it comes to rest on Gemma's lap or supported cushion, with one gentle steam curl. The bowl has real weight. Keep its entire rim and the support visible, with no character face in the shot.

art-04-02-gemma-laugh.png
TV-side medium close-up. Gemma suppresses a little laugh, eyes beginning to close and corners of the mouth lifting, shoulders still slightly up after a quiet chuckle. Her face is clear. Set a fixed camera for gemma-laugh and gemma-relaxes.

art-04-02-gemma-relaxes.png
Match gemma-laugh lens, eye level, sofa, bun and bowl. Shoulders drop, eyes return to the TV and a smaller, warm smile remains for “You know what? This isn't so bad.” Keep her chest and hands relaxed and the moment private.
```

#### Prompt ART-05-01 · S05a–d · Tách cà phê, xin lỗi và phản ứng

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-05](../assets/images/MF-05_cafe-reunion.jpg) (master cảnh) · [MF-05A](../assets/images/MF-05A_cafe-exterior-open.jpg) · [MF-04B](../assets/images/MF-04B_gemma-sofa-fullbleed.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Maintain the morning café from the attached master, with Gemma on the left and Cap on the right in the established shared setup, reciprocal screen direction in reverses and both cups in trackable positions. Cap expresses care through the cup he remembers, then apologizes plainly. Gemma's bright reaction softens into an easy account of last night.

OUTPUT JOBS — COFFEE HANDOFF AND CONVERSATION
A — COMIC_PAGE: art-05-01-page.png, 3 cells in reading order: cup-two-shot (large), cup-slide-insert (detail), cap-apology (reverse). Crop QC the two-shot at its largest use; replace separately if needed.
B — ACTING_SHEET: art-05-01-gemma-acting-sheet.png, 3 equal cells: gemma-brightens, gemma-story-amused, gemma-cozy-story. Lock reverse camera and cup. Choose a dedicated plate if the reverse needs full-screen sharpness.
C — CONTROLLED_EDIT: art-05-01-cap-relief-phone-bridge.png, match cap-apology anchor. D — CONTROLLED_EDIT: art-05-01-cup-arrived.png, match cup-slide-insert to establish contact and release. E — CONTROLLED_EDIT: art-05-01-cap-amused.png, match cap-apology with a subtle amused smile for the hair/noodles gag. Use listener reactions when they carry the scene, not one image per spoken line.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-05-01-cup-two-shot.png
Medium two-shot at their table. Cap slides Gemma's usual cup toward her with one economical motion, leaving his own cup in place. She notices the cup and lifts her eyes to him, surprised and pleased. Both faces and the sliding hand read distinctly.

art-05-01-cup-slide-insert.png
Matched low tabletop insert, Cap's hand at the saucer, cup moving into Gemma's reach, her fingertips just arriving in the near edge. Same cup, table grain, light angle and screen direction as cup-two-shot. Keep the move short and the cups upright.

art-05-01-cap-apology.png
Eye-level reverse on Cap. He meets Gemma's eye line with a sincere, small, concerned expression. One hand releases the saucer and settles. Quiet mouth for the apology, then a gentle questioning brow. Keep his posture compact and her out-of-focus shoulder at the edge only.

art-05-01-gemma-brightens.png
Reverse on Gemma, eyes lively from “You remembered!” and mouth opening in a short, unguarded laugh. She can lean slightly forward. Match lens and background to gemma-cozy-story.

art-05-01-gemma-cozy-story.png
Locked reverse on Gemma from gemma-brightens. Her shoulders ease and her smile becomes softer as she recalls noodles, movies and pajamas. Let her glance back at Cap for “Honestly, it was pretty chill.” Keep cup and hands consistent.

art-05-01-cap-relief-phone-bridge.png
Match Cap's reverse. Brow and shoulders release, a mild closed-mouth smile forms. Near the end of the shot Gemma's nearer hand reaches into the lower edge for her plum phone. Keep the hand below his chin and preserve both cup positions.

ADDITIONAL DERIVED PLATES
art-05-01-gemma-story-amused.png
Same Gemma reverse, playful self-mockery and one small open hand gesture when she remembers the fancy hair and instant noodles.

art-05-01-cup-arrived.png
Match cup-slide-insert, saucer now at its destination, Cap releases his hand as Gemma's fingertips arrive. No cup jump or duplicated fingers.

art-05-01-cap-amused.png
Same Cap reverse, a subtle smile prompted by the contrast of fancy hair and instant noodles. No exaggerated grin.
```

#### Prompt ART-07-01 · S07a–c · Gallery đóng cửa, Cap nhìn sang chợ

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-07](../assets/images/MF-07_closed-gallery.jpg) (master cảnh) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-06-01-phone-turn.png` để giữ vỏ máy.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Establish the shaded gallery wall, glass double door, doorway threshold and curb consistently. Gemma walks slightly ahead and Cap is half a step behind. They arrive from the same direction and stop facing the same door. Choose one visible crossing direction toward the sunlit opposite sidewalk and preserve it in the S08 reverse. Reserve the market until that reveal. Keep Gemma's plum phone from S06.

OUTPUT JOBS — ARRIVAL AND CHANGE OF ATTENTION
A — COMIC_PAGE: art-07-01-page.png, 4 cells: gallery-arrival (large wide), blank-sign-insert, gemma-reads-sign, cap-considers. Keep the market hidden. B — CONTROLLED_EDIT: gallery-halt from approved arrival crop or dedicated wide anchor; keep the feet and stopped weight shift. C — CONTROLLED_EDIT: cap-across-street from cap-considers. D — CONTROLLED_EDIT: art-07-01-gemma-checks-phone.png from gemma-reads-sign, now eyes down, phone raised. Allow the sign, reaction and phone check to accumulate before clearing the page.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-07-01-gallery-arrival.png
Street-level wide tracking-side composition, Gemma stepping ahead with light purpose and Cap following calmly. Door and sidewalk geometry are clearly introduced. Neither character has registered the closure.

art-07-01-gallery-halt.png
Matched wide, same view. Gemma abruptly checks her step at the sign, weight still slightly forward. Cap stops naturally behind her. Keep the sign body in the same location and the eye-lines unambiguous.

art-07-01-blank-sign-insert.png
Gemma's close point of view of the door plaque, with blank matte dark-red sign face, visible mounting and readable perspective. Leave the face clean for the editor to add CLOSED FOR MAINTENANCE. Match door mullions and reflections from gallery-halt.

art-07-01-gemma-reads-sign.png
Eye-level close-up, focus on Gemma's eyes still on the sign, with her plum phone low in frame. Brows knit, shoulders fall and her breath gathers before “my whole list.” Keep the expression disappointed rather than furious. The same screen can be tracked.

art-07-01-cap-considers.png
Cap reverse with the door behind him. Holds Gemma's eye-line with mild sympathy, mouth closed, before he catches movement across the road.

art-07-01-cap-across-street.png
Same reverse as cap-considers. Only head and eyes turn toward the crossing direction fixed in gallery-arrival. Small curious lift at “Hey.”, hand low if he gestures. Keep both his eyes and the future direction of the cut clear.

ADDITIONAL DERIVED PLATE
art-07-01-gemma-checks-phone.png
Match Gemma's reverse. Now the eyes have moved down to the same plum phone, shoulders softened in disappointment. Keep enough screen surface for the editable checklist.
```

#### Prompt ART-08-01 · S08a–b · Chợ mở ra và montage khám phá

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) (master cảnh) · [MF-07](../assets/images/MF-07_closed-gallery.jpg) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-07-01-gallery-halt.png` và `art-07-01-cap-across-street.png` để giữ hướng nhìn và vị trí qua đường.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
This reveal is the visual climax after the compressed shaded gallery. Open from shade into depth, wider air and controlled warm light. Keep street alignment, time of day and costume from S07. Position stalls and foreground occluders consistently. Use background adults at low contrast with no readable signage or commercial marks. Treat wind in flags as scene detail rather than making the figures move.

OUTPUT JOBS — VISUAL CLIMAX AND DISCOVERY
A — HERO_PLATE: art-08-01-market-across-street.png, wide 16:9. B — HERO_PLATE: art-08-01-market-interior-wide.png, matching street orientation. Preserve uncluttered foreground and readable spatial depth.
C — COMIC_PAGE: art-08-01-page.png, 3 cells: flags-and-crafts, gemma-eyes-light-up, cap-notices-pottery. Let the wide reveal breathe before the montage; the editor reveals details in the order of discovery.
D — CONDITIONAL SELECTIVE ASSET: art-08-01-flag-clean.png and art-08-01-flag-layer.png (RGBA for the layer) from approved flags-and-crafts; same coordinates, wind direction and light. Use only if independent flag movement is required and visible; if so, provide clean occluded background and inspect motion boundaries. Do not generate a random moving crowd.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-08-01-market-across-street.png
Over-the-shoulder wide from the gallery-side curb across the street. Lead the eye along a clear crossing toward the sunny art market, flags and layered stalls. Gemma and Cap's near shoulders frame the view quietly. Full-width reveal plate with the market as the single focus.

art-08-01-market-interior-wide.png
Wide view from inside the same market under the flags with both friends newly entering together. Keep a pottery stall in the direction that will catch Cap's eye. Layer cloth, ceramics, forward walkway and distant stalls using plausible sun direction.

art-08-01-flags-and-crafts.png
Close environmental cutaway with one cloth pennant lifted by a light breeze over handmade goods. Preserve the market fabric palette, reflected sunlight and location. Complete artwork. For motion, request a clean plate and flag-only overlay only if the point of movement needs independent control.

art-08-01-gemma-eyes-light-up.png
Short medium close-up. Gemma's eyes open and brighten at a discovery across the aisle, lips part warmly before she remembers the checklist. Keep her eye-line connected to the market, not the camera.

art-08-01-cap-notices-pottery.png
Medium reverse as Cap's eyes turn toward the nearby pottery stall. Slight shift of shoulders, attention on a small glazed mug with a distinctive handle. The amused Gemma can be a quiet foreground edge. Motivate the next cut with his eye-line.
```

#### Prompt ART-08-02 · S08b–c · Quai cốc và bản in

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-08A](../assets/images/MF-08A_market-discovery.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-08-01-market-interior-wide.png` để giữ layout sạp.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Carry the market map, directional light and clothes from the reveal. Cap cares about how the ceramic handle feels. Gemma's teasing is affectionate and understated. Use the original approved print from MF-08B as the prop authority. If only part is visible, continue its design with original abstract art and preserve the exact design on all later plates. The wrapped poster becomes the same roll carried through S09.

OUTPUT JOBS — TWO SMALL DISCOVERIES
A — COMIC_PAGE: art-08-02-pottery-page.png, 3 cells: cap-tests-mug, mug-handle-insert, gemma-life-changing. Keep the handle large enough to read. B — CONTROLLED_EDIT: art-08-02-mug-set-down.png from handle insert, contact on wood and grip released. C — COMIC_PAGE: art-08-02-print-page.png, 2 cells: gemma-points-print, print-insert. D — HERO_PLATE: art-08-02-print-acquired.png, stable two-shot for the retrospective line. E — CONTROLLED_EDIT: art-08-02-cap-mug-reaction.png from cap-tests-mug, small satisfied look for “I thought so.” Preserve the mug and print identities. Do not squeeze all six narrative shots into a tiny single page.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-08-02-cap-tests-mug.png
Medium at the pottery stall. Cap examines a plain handmade glazed mug, testing the handle with genuinely focused, economical fingers. Keep his glasses and the object in a clear diagonal of attention.

art-08-02-mug-handle-insert.png
Owner-approved hand-and-handle detail. Use this production asset for the insert. Preserve the approved grip and hovering mug, keep the source aspect ratio, and check inset readability in the render.

art-08-02-gemma-life-changing.png
Gemma reverse watching Cap and the mug with a dry but affectionate little smile, mouth on “Incredible. Life-changing.” Eyeline on Cap, not the viewer. Leave lower outer edge clear for an insert.

art-08-02-gemma-points-print.png
Medium of Gemma turning from Cap toward the poster stall, pointing low enough to keep her face clear. Her eyes arrive first and Cap follows her gaze. Approved print is readable as a graphical object among quieter alternatives.

art-08-02-print-insert.png
Straight enough detail of the exact original selected artwork, clipped to the market rack without signage or logos. Leave the same colors and visual motif intact for the packaged copy.

art-08-02-print-acquired.png
Matched two-shot after purchase. Gemma holds the same print in a simple protective roll or sleeve consistent with MF-08B and the next scene. She looks genuinely pleased; Cap shares the satisfaction with a contained smile. Preserve a stable picture through her retrospective line.

ADDITIONAL DERIVED PLATES
art-08-02-mug-set-down.png
Same mug and table angle, base in contact with wood, fingers releasing the handle; no duplicated mug or intersection.

art-08-02-cap-mug-reaction.png
Same medium on Cap, quietly pleased with his practical assessment, mouth at rest and mug still in established position.
```

#### Prompt ART-09-01 · S09a–b · Cất điện thoại

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-09](../assets/images/MF-09_street-callback.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [MF-06](../assets/images/MF-06_cafe-overplanned.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-06-01-checklist-top.png` và `art-08-02-print-acquired.png` để khóa điện thoại và cuộn poster.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
Carry the same print from ART-08-02 and phone from ART-06-01. For new plates lock the roll in Gemma's left hand and the phone in her right throughout this beat, unless the first approved production plate already establishes the opposite. The phone goes into the same-side legitimate pocket. Preserve the same sleeve, same coat folds and same phone orientation between inserts. No phone or hand passes through fabric.

OUTPUT JOBS — PHONE POCKET ACTION
A — HERO_PLATE: art-09-01-walking-checklist.png, full-frame two-shot. B — ACTING_SHEET: art-09-01-pocket-action-sheet.png, 3 equal cells, identical camera and body geometry: phone-lit, phone-crosses-pocket, hand-releases. Do not generate three unrelated pocket locations. If alignment or crop quality fails, generate phone-lit as a single anchor then use two controlled edits. C — CONDITIONAL SELECTIVE ASSET: aligned lossless pocket-front matte only if continuous occlusion needs it. Use pose cuts when they communicate the contact clearly; do not simulate a phone passing through fabric.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-09-01-walking-checklist.png
Eye-level moving two-shot on the quieter edge of the market. Gemma holds her poster roll at the hip and still has the phone in her other hand, listening to Cap's small teasing question. Cap looks toward her, with an easy shared walking rhythm.

art-09-01-phone-lit.png
Tight three-quarter body insert between elbow and pocket. Gemma glances down out of frame, holds the same phone just above the opening, screen a clean dark-neutral plate with a soft lit edge. Same roll partly visible at opposite edge.

art-09-01-phone-crosses-pocket.png
Lock the insert camera from phone-lit. Display turns off, fingers change grip realistically and phone is partially occluded by the near pocket edge. Keep mouth of the pocket visible, graphics and hand legible.

art-09-01-hand-releases.png
Lock the insert camera again. Phone is now inside the pocket, hand releases and naturally drops, poster still in the other hand. Frame empty enough to hold the choice for a moment. Only if needed for an edit, provide an aligned lossless pocket-front matte.
```

#### Prompt ART-09-02 · S09c–d · Callback, kem và wide kết

- **Ảnh đính kèm.** [BP-14 · chuẩn mỹ thuật bắt buộc](../../../Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) · [MF-09](../assets/images/MF-09_street-callback.jpg) (master cảnh) · [MF-08B](../assets/images/MF-08B_market-print-smile.jpg) · [Gemma dossier](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) · [Gemma SAT-OUT](../../../Channel/characters/gemma/outfits/gemma_outfit_sat-out.jpg) · [Cap dossier](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg) · [Cap SAT-OUT](../../../Channel/characters/cap/outfits/cap_outfit_sat-out.jpg).
- **Reference nối cảnh.** Đính `art-09-01-walking-checklist.png`, `art-09-01-hand-releases.png` và `art-08-02-print-acquired.png`.

```text
PRIMARY ART DIRECTION — ZUP-01 CINEMATIC TACTILE INK & PRINT

Use the attached BP-14 image (ref-08_rooftop-want-some-company.jpg) as the mandatory visual authority for ZUP-01 ink, printed grain, material rendering and natural adult facial treatment. Create a premium contemporary urban graphic novel illustration that feels like a cinematic film still translated into traditional ink and professionally printed comic-book artwork. Match BP-14's artistic treatment across the whole image. Use the approved scene master for that scene's setting, composition, motivated lighting and continuity. Use the character references for identity and costume. Take no characters, dialogue, rooftop scenery or time of day from BP-14 unless the scene calls for them.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate directional light with actual sources in the environment. Structure shadows with warm and cool relationships and reserve highlights for important facial features, hair and fabric folds. Separate foreground, middle ground and background through atmospheric depth. Avoid flat ambient light and uniformly illuminated surfaces.

COLOR
Use a rich, controlled editorial palette of deep burgundy, dusty purple, warm amber, muted blue and charcoal shadows. Preserve canonical skin tones with natural warm and cool variation. Avoid candy-colored palettes and excessive orange saturation.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte and free of freckles, plastic shine and beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, oversaturated candy colors and sterile digital illustration.

GEMMA — 23-year-old adult, 164 cm, 7.25 heads tall, compact lightly athletic frame, softly heart-shaped face, rounded cheeks, tapered chin, dark brown almond eyes, short softly rounded nose and an expressive mouth. Matte warm #DDA079 skin without freckles. Long ink-black waves and raspberry-pink streaks in a half-up messy bun. Her signature pink cheek star belongs only on her anatomical RIGHT cheek. Never mirror it. She is a spontaneous, curious, expressive and warm freelance graphic designer and occasional DJ. Show quick changes of eye-line and shoulder energy, open gestures, real warmth and a mischievous streak. Keep adult proportions. No beauty posing.
Match Gemma's SAT-OUT reference and approved master for the purple star varsity jacket, pink butterfly crop tee, decorated blue flared denim, layered beads and other visible accessories. Maintain silhouette, cheek star, hair and outfit continuity through the café, gallery, market and street.

CAP — 26-year-old adult, 182 cm, 7.75 heads tall, tall lean straight frame, visibly taller and leaner than Gemma. Long narrow face, restrained jaw, straight dark brows, defined straight nose, small controlled mouth, clean-shaven, matte #D7AD90 skin and wavy dark-brown side-swept hair with a substantial forelock. Black rectangular glasses and leather watch. Saturday Dark Academia wardrobe: brown herringbone tweed coat, black ribbed turtleneck and pleated brown trousers. Analytical and quietly caring. He does practical things for people, meets their eyes steadily and makes dry jokes through a measured gaze and very small changes of brow and mouth. Keep it kind, calm and understated.

SCENE DIRECTION
After ART-09-01 the phone stays in the pocket. Gemma still carries the same poster roll. Follow the market-to-street orientation, depth and warm directional daylight. Hold one fixed walking two-shot composition for the facial performance states. Cap's humor comes from the smallest meaningful difference. Keep both people visually connected and never frame either as flirting.

OUTPUT JOBS — ENDING PERFORMANCE
A — HERO_PLATE: art-09-02-callback-anchor.png, shared two-shot after phone is pocketed, both friends relaxed. Hold the CK-05 callback without disruptive animation.
B — ACTING_SHEET: art-09-02-ending-acting-sheet.png, 2 x 2 equal cells in reading order: gemma-ice-cream, cap-raises-brow, gemma-an-idea, cap-fair-enough. Attach A as locked anchor. Keep a consistent phase of the walking pose and use selective changes in gaze, free hand and shoulders, not an unintended walk-cycle jump. If displayed full-screen and resolution/registration fails, use matched single controlled edits from A.
C — HERO_PLATE: art-09-02-rear-wide.png, full-frame 16:9, quiet space ahead; protect the final afterglow.

For each selected job, produce only its named source image. Do not render filenames, cell labels, dialogue, numbers, UI, watermarks or time-dependent effects. Comic pages use clean non-overlapping rectangular cells and even pale gutters; acting sheets use equal cells with identical camera, head scale, background and lighting, no printed borders or labels. Isolated plates are borderless. Preserve approximately 8% safety padding at the intended crop, reciprocal eye-lines and physically plausible hand-object contact. Work at the highest useful native resolution supported by the image tool; check actual crop pixel dimensions at final 1920 x 1080 display size. If an important crop is soft, cramped or misaligned, generate a dedicated high-resolution plate or controlled edit. Never claim upscaling restores lost detail. No skeletal animation, artificial mouth-flapping or forced repeated zooms. All timed layout, motion, dialogue, phone UI and Foley are added in editing.

DERIVED PLATES / ACTING STATES — retain these filenames after extraction or editing
art-09-02-gemma-ice-cream.png
Matched walking two-shot. Gemma is newly content with going without a plan, then looks across at Cap with sudden bright curiosity as ice cream occurs to her. Cap stays relaxed and attentive.

art-09-02-cap-raises-brow.png
Identical composition and same position in the walk cycle for this acting state. Cap turns eyes to Gemma and lifts one eyebrow a touch on “That's not a plan?” Keep it dry and kind.

art-09-02-gemma-an-idea.png
Same two-shot, Gemma counters with a quick mischievous smile and a small open gesture from the free hand, all while keeping the roll stable. Cap listens, mouth closed.

art-09-02-cap-fair-enough.png
Same two-shot. Cap lets a small knowing smile escape on the last line. Gemma is already satisfied with the distinction. Faces remain visible long enough for the joke to land.

art-09-02-rear-wide.png
Wider, rear three-quarter view from the shaded edge of the street, both friends walking away together at an unforced pace. Keep poster roll and matching clothes readable at distance, free air ahead of them and warm streetscape in depth. Leave it visually quiet for the story afterglow and transition to the notebook.

ADDITIONAL DERIVED PLATE
art-09-02-callback-anchor.png
Eye-level two-shot, phone already pocketed, Gemma holds the poster roll and looks at Cap with an easy relieved smile. Cap's attention is warm and steady. No ice-cream gesture yet.
```

#### Prompt Foley · ElevenLabs Sound Effects

Đặt vào `assets/audio/sfx/` theo tên file bên dưới. Chỉ tạo TV nếu cảnh sofa cần thêm nguồn âm sau khi nghe thử. Tiếng mở sổ thay cho tiếng vải tạm ở cue chuyển Notebook nếu take mới khớp. Cue điện thoại trong S06 là thao tác tay trên kính. Ping của opening dùng nguồn đã có.

##### S04b · Đặt bát mì

- **File.** `foley-s04b-bowl-settle.mp3`
- **Duration gợi ý.** 1.5 s.

```text
Close, quiet Foley of a small ceramic bowl of instant noodles gently set down on soft fabric with only one muffled ceramic body sound, brief cloth compression, and tiny broth movement. No slurp, spoon, hard table clack, voices, music, room bed or rain.
```

##### S04c · TV xa nếu cần âm cho khoảng sofa

- **File.** `foley-s04c-tv-murmur.mp3`
- **Duration gợi ý.** 8 s.

```text
Very low diffuse sound from a small television speaker across a cozy apartment room, off-axis and softened by distance. Indistinct gentle rises and falls with no recognizable speech, show, music, ads, laugh track or foreground movement. Low dynamic range, clean fade-friendly edges, no separate room bed.
```

##### S05a · Tách trượt tới Gemma

- **File.** `foley-s05a-coffee-slide.mp3`
- **Duration gợi ý.** 1.8 s.

```text
Quiet close-recorded ceramic cup already resting on a saucer. One short slide of the saucer across a smooth sealed wood table and a soft stop, with one barely audible cup vibration. No spoon, coins, hard clinks, cafe chatter, music or reverberant tail.
```

##### S06a · Cap đặt tách xuống

- **File.** `foley-s06a-cup-set-down.mp3`
- **Duration gợi ý.** 1.3 s.

```text
One controlled, close ceramic coffee cup set down onto an existing ceramic saucer on a wooden café table. Small warm round contact, one short natural decay, no rattle, no coffee slosh. Dry isolated Foley without music, café crowd, speech or comic accent.
```

##### S06b · Chạm và cuộn trên màn hình

- **File.** `foley-s06b-phone-touch.mp3`
- **Duration gợi ý.** 2.1 s.

```text
Very quiet close microphone Foley of a dry human thumb touching smartphone glass once, then one barely audible upward slide after a tiny pause. Physical surface sound only, with clean tails. No interface chime, keyboard click, digital swoosh, bass, voices, room bed or music.
```

##### S07a–b · Hai người tới rồi dừng trước gallery

- **File.** `foley-s07a-sidewalk-stop.mp3`
- **Duration gợi ý.** 3.5 s.

```text
Ground-level dry Foley of two adults approaching on smooth concrete pavement. One lighter shoe half a stride ahead of the second. Two or three staggered natural strides, one slight heel check immediately before both stop. No gravel, dirt, puddles, footsteps after the stop, city bed, music or speech.
```

##### S08b · Cap thử quai và đặt cốc gốm

- **File.** `foley-s08b-mug-inspect.mp3`
- **Duration gợi ý.** 2.8 s.

```text
Dry fingertips find the handle of one empty handmade glazed ceramic mug, lift it softly off a wooden market counter, then set it down once after a small natural pause. Close tactile contact, light scrape at lift, short round ceramic-on-wood contact on return. No bell ring, metallic impact, extra cups, market crowd, music or voices.
```

##### S09b · Điện thoại trượt vào túi

- **File.** `foley-s09b-phone-pocket.mp3`
- **Duration gợi ý.** 1.7 s.

```text
Quiet isolated Foley of a small phone in a matte case sliding once into a soft-lined denim pocket. Soft cloth drag, faint contact at the seam and a tiny muffled settling sound just as fingers release. No zipper, snap, metallic clack, electrical tone, cloth whip, music or voices.
```

##### S09d → Notebook · Tiếng mở sổ

- **File.** `foley-notebook-open.mp3`
- **Duration gợi ý.** 2.1 s.

```text
Close tactile opening of one small thick softcover scrapbook on a table. A matte cardstock cover folds open, several textured pages rise together, then settle with one light flutter. Warm and clear enough to cue a change of chapter. No office paper shuffle, book slam, pen, library ambience, music or voices.
```

### 6.2d. Screen-state & performance mapping — production revision v2.13

**Đây là cue thiết kế, chưa phải timeline đã chạy.** Dùng onset/offset từ take Final Pacing thật; không thay lời thoại, không retime toàn bộ audio. `HOLD` là giữ trạng thái hình; room tone/ambience vẫn có thể tiếp tục. Khoảng nghỉ tính từ âm cuối thực, không cộng trùng khoảng im trong take. `PAGE`/`SHEET` là cách tạo nguồn, không ép video hiện nguyên trang. Mọi plate mới ở đây chưa được gen/duyệt; kiểm source thực trước khi gán vào timeline.

| Cut | Screen states theo thứ tự (nguồn trong §6.2c) | Motion / audio / khoảng thở |
|---|---|---|
| S04a | door-phone-down → door-idea → inset window-rain | Giữ hụt hẫng sau cuộc gọi; chỉ mưa khi kính đêm hiện. Vai/mắt đổi trước match cut. |
| S04b–c | sofa-bun-match + bowl-settle inset → gemma-laugh → gemma-relaxes | Match búi tóc; Foley bát đúng contact; hơi mì và TV bounce cục bộ; cười rồi thả vai, khoảng nhìn 1–2 s thử trước/hoặc sau câu tự nhận xét theo take. |
| S05a | MF-05A → cup-two-shot → cup-slide-insert → cup-arrived → gemma-brightens | Chuông dẫn vào, tách tiếp đất trước lời; giữ người nghe ở punchline, không đổi góc mỗi câu. |
| S05b–d | cap-apology → gemma-story-amused + inset tóc tối qua → cap-amused → gemma-cozy-story → cap-relief-phone-bridge | Xin lỗi chân thành; giữ ổn cụm CK-01/02; nụ cười Cap và tay lấy máy nối S06. Bụi vùng sáng/hơi tách không cạnh tranh mặt. |
| S06a–b | phone-turn → cup-before-contact/contact (nếu cần) → phone inset: checklist-top → checklist-scroll → checklist-stop | Two-shot thu về trái ~58–60%; inset phải không che mặt; UI cuộn theo ngón, Foley kính nhỏ; nhạc rút khi ngón dừng. |
| S06c | cap-reads → cap-eyes-detail (nếu có giá trị) → cap-looks-up full → HOLD → Gemma search/fit-it-in split → cap-hold + gemma-delayed-smile → cap-reassures | Reset từ checklist. Miếng hài có anticipation và aftermath riêng; xem beat sheet ngay dưới. Không mouth-flapping. |
| S06d | exhibit-two-shot → deal-two-shot → HOLD → gallery-arrival | Gemma chạm mục đầu, Cap gật nhẹ; để “Deal” rơi trước cut, không overlay chen vào. |
| S07a–b | gallery-arrival → gallery-halt → sign inset → gemma-reads-sign → gemma-checks-phone | Bước chân dừng, cho đọc biển trước phản ứng; giữ nhịp sau “my whole list”. Không reveal chợ sớm. |
| S07c–S08a | cap-considers → cap-across-street → market-across-street → market-interior-wide | Âm chợ dẫn mắt, mở không gian và ánh sáng; giữ khung reveal đủ đọc, thử 2–3 s không thoại khi phù hợp, không đè lời thoại. |
| S08b | flags-and-crafts → gemma-eyes-light-up → cap-notices-pottery → cap-tests-mug + mug-handle-insert → mug-set-down → gemma-life-changing → cap-mug-reaction | Montage khám phá không thoại, chuyển động cờ nếu thấy rõ; Foley nhấc/đặt đúng thao tác; giữ quai cốc và phản ứng trước/sau “Life-changing”. |
| S08c | gemma-points-print → print-insert → print-acquired | Theo mắt Gemma, giữ poster nhất quán; âm chợ mỏng, không đổi panel tại CK-01. |
| S09a–b | walking-checklist → phone-lit → phone-crosses-pocket → hand-releases | Máy tắt rồi qua miệng túi đúng che khuất; Foley vải đúng contact; hành động hoàn thành trước “forget the schedule”. |
| S09c–d | callback-anchor → gemma-ice-cream → cap-raises-brow → gemma-an-idea → cap-fair-enough → rear-wide | Ổn định hình khi CK-05, pose đổi theo phản ứng, không theo từng âm tiết; kết wide có dư âm và cue mở sổ. |

#### S06c · Beat sheet ưu tiên để dựng thử

Thời lượng dưới đây là cửa sổ thử cho miếng hài, không phải timecode đã đo. Tách phần tiếp sau (“Gemma.” / “What?” / lời trấn an / Deal) khỏi miếng hài này. Nếu thoại thật đã có pause, đo rồi chỉ bù phần thiếu; ưu tiên diễn xuất tự nhiên hơn khớp con số.

| Beat | Hình / bố cục | Cue & nhịp thử |
|---|---|---|
| D01 | Checklist kết thúc, Cap nhìn xuống | Dừng scroll, nhạc rút; khoảng 0,4 s nếu cần. |
| D02 | Reset Cap; mắt nâng từ reads sang looks-up | Chuyển pose bằng cut hoặc insert; không crossfade làm méo mặt; thử 0,3–0,5 s. |
| D03 | Full-frame Cap ngước mắt, mặt bình thản | Hold khoảng 0,8–1,2 s trước câu hỏi; chỉ ambience. |
| D04 | Giữ Cap, có thể dùng cap-breathe nếu tự nhiên | “When do we breathe?” theo take thực, không giả lip-sync. |
| D05 | Gemma search reveal bên phải, Cap giữ bên trái | Thumb hover và mắt xuống; khoảng 0,5–0,9 s trước câu nếu take cho phép. |
| D06 | Gemma fit-it-in, Cap vẫn hiện | “Wait. I can fit that in.”; giữ panel ổn, không thêm chữ gag. |
| D07 | Cap hold + Gemma delayed smile | Hold khoảng 1–2 s để khán giả hiểu cô cố tình đùa; không bắt buộc cắt sang cả hai pose nếu biểu cảm đã đọc được. |
| D08 | Cap gọi “Gemma.” → Gemma “What?” → Cap reassures | Cho đối đáp có phản ứng; khi tới CK-05 giữ bố cục yên, thử 0,5–0,8 s giữa hai câu Cap và 0,8–1,2 s để Gemma tiếp nhận, căn theo audio thật. |
| D09 | Two-shot mở, Gemma chạm mục đầu, Cap gật | Câu chốt S06d, giữ một nhịp rồi mới hard cut gallery. |

#### Kiểm hình động trước khi gen tiếp

- **Registration:** so overlay các matched states ở cùng crop; mắt/kính, đường nền, vai và prop không nhảy ngoài chủ ý. Không dùng morph tự động giữa hai hình lệch giải phẫu. Nếu sheet lệch, chỉnh từ anchor hoặc gen plate riêng.
- **Panel choreography:** kiểm đầu/giữa/cuối reveal, viền không đi qua vùng mắt–miệng, không stretch; kiểm crop thực của cả source page 1182 × 1330 và output mới. Full-frame 1080p không được nghiệm thu chỉ từ preview 540p.
- **Environmental:** rain chỉ ở mặt kính; steam từ miệng bát/tách; TV bounce theo hướng màn hình; flags trong gió với che khuất đúng; bụi chỉ trong vùng ánh sáng. Chọn mask/overlay theo yêu cầu từng cảnh. Không coi effect mô tả trong prompt là đã render.
- **Sound & pacing:** Foleys theo contact thật, không dùng click/chime thay thế chuyển động tay. Kiểm audio-only trước, sau đó cả hình/tiếng. Đo cửa sổ xử lý học tập và ranh giới chương theo §8.2, không đổi 07:31.57 thành target cứng. Giữ opening D và learning targets. Không thu lại hoặc đổi ElevenLabs voice block nếu không có quyết định của Owner.
- **Execution:** xuất các nhóm source đã chỉ định, tách file, QC crop và đăng ký nguồn, cập nhật timeline theo cue thật, render S06 hoàn chỉnh rồi S04–S09 và toàn tập. Kiểm capability Vidkit hiện hành trước khi dùng; nếu gap thì triển khai/test theo quy trình repo, không chỉ ghi audit. Không giảm chất lượng vì asset count/reuse. QG-6 tiếp tục mở.

### 6.3. Khả năng dựng và cách kiểm

- **Có sẵn.** Hard cut, hold và cặp pose dựng trực tiếp cho match cut `S04b`, deadpan `S06c`, mắt Cap `S07c`. Inset/polygon và chuyển split được triển khai trong [comic_factories.py](../../../../../../tools/vidkit/vidkit/project/impl/comic_factories.py). Dùng cho panel hồi tưởng hoặc chi tiết khi test cho thấy điểm nhìn rõ. Cue thoại, ambience và SFX bám mã cut trong [audio design](06b_AUDIO_DESIGN.md).
- **Gap có điều kiện · S09b.** Nếu animatic cần thấy điện thoại đi mượt dưới tay và qua miệng túi trong một cut, [MaskedLayer](../../../../../../tools/vidkit/vidkit/scene/impl/masked_layer.py) dùng ảnh mask hoặc hộp tĩnh; [intent_wiring](../../../../../../tools/vidkit/vidkit/project/impl/intent_wiring.py) dựng mask từ cấu hình hộp/subject. Chưa thấy hook mask theo pose tay trong đường này. Thử hai hoặc ba pose vẽ rõ tay/điện thoại/miệng túi trước. Nếu cú cất vẫn khó đọc hoặc mất nhịp, dùng compositing clip alpha với lớp miệng túi ở trên hoặc đặc tả mask theo từng trạng thái: pose, matte, cue, trật tự lớp; kiểm đầu–giữa–cuối ở 16:9 và điện thoại. Tiêu chí là người xem thấy điện thoại thực sự vào túi trước callback “Let's play it by ear”.
- **Animatic.** Dùng take Final Pacing đã được báo cáo tại §8.3, ráp §5.2 và §6.2d bằng artwork và thoại tương ứng, ghi điểm người xem nhận ra chuyện gì vừa đổi. Xem nối `S06c–S08b` để kiểm nhịp deadpan, biển và trục đường; xem `S09a–d` để bảo đảm lựa chọn của Gemma đọc được bằng hình. Chốt timing theo kết quả xem, sau đó kiểm crop, eyeline, continuity và split-attention trên bản xuất có tiếng.

---

## 7. QG-6 — Review & Acceptance Checklist

| ID | Tiêu chí kiểm tra | Bằng chứng cần có |
|---|---|---|
| `VQ-01` | Khớp chuỗi beat và thoại trong 04/05. Nhịp bản thử lấy theo diễn xuất và âm thanh thực tế. | So khớp trực tiếp upstream và lời thoại thực tế. |
| `VQ-02` | Narrative readability: có kỳ vọng, cú vỡ kèo, trải nghiệm tối thứ Sáu, kế hoạch thứ hai thất bại, khám phá và callback. | Storyboard/cut thử xem được kể cả khi chưa có FX. |
| `VQ-03` | Character canon: khuôn mặt, tóc, màu da, tỷ lệ, tuổi biểu kiến, kính và fashion DNA. | Ref canonical + ảnh gen được duyệt; so trực quan cùng điều kiện phối cảnh. |
| `VQ-04` | Continuity: đúng outfit từng ngày, bố cục bàn café, laptop, cốc, điện thoại, túi và art print. | Bảng continuity và các ảnh theo chuỗi. |
| `VQ-05` | Intent clarity: rain check là dời hẹn, không phụ thuộc mưa; end up là kết quả ngoài dự tính; pretty chill có trải nghiệm thư giãn; play it by ear có lựa chọn linh hoạt. | Hình và audio theo CK thực tế, không giải thích bằng tiếng Việt. |
| `VQ-06` | Panel & crop readability: ảnh/page dùng được ở bố cục cuối, không mất chi tiết chủ chốt. | Preview timeline/crop ở độ phân giải đích. |
| `VQ-07` | Text ownership: không bake learning text, timer, lịch hoặc SFX cần timing; biển đúng chính tả. | Source image + overlay preview. |
| `VQ-08` | Split-attention: không chồng FX mạnh lên CK-01..05. | Timestamp audio thật + timeline FX/lint hoặc kiểm thủ công nếu lint chưa triển khai. |
| `VQ-09` | Performance & comedy: phân biệt Gemma và Cap chỉ qua cách nói, mỗi lượt phản hồi lời hoặc hành động trước, deadpan có khoảng thở. Cả hai có lựa chọn riêng khi khám phá chợ. | Table read toàn Story Experience rồi kiểm rough cut có thoại và SFX. Giữ đủ năm CK, kiểm khoảng nghỉ và cầu thoại. |
| `VQ-10` | Transfer: POV rõ, 7s phản hồi sau câu hỏi, đáp án xuất hiện sau; không thêm giọng thứ ba trái scope. | Audio/timeline thử, review 05. |
| `VQ-11` | Production feasibility: artwork và cách dựng thực hiện đủ diễn xuất theo CH-7, không skeletal. | Đối chiếu từng cut với artwork và animatic có tiếng; dự toán để bố trí nguồn lực. |
| `VQ-12` | Kỹ thuật & license: component/preset tồn tại hoặc có fallback đã duyệt; VA-04 CC0 được xác minh. | Repo/API check, source/license record theo quy trình hiện hành. |
| `VQ-13` | Voice Performance & Speech Pacing. Cụm ý, trọng âm, khoảng ngập ngừng và nhịp đối đáp nghe tự nhiên. | Audio-only trên toàn tập với opening D đối chiếu và thoại mới S04–S09. Ghi timecode và take. |
| `VQ-14` | Cognitive Processing & Breathing Room. Có thời gian đọc, nhớ hoặc tự đáp theo từng hoạt động. | Đo riêng cửa sổ hiển thị, thoại, ngắt trong take, khoảng sau lời và thời gian thực hiện. Xem thử trên điện thoại. |
| `VQ-15` | Chapter Transition & Reorientation. Hoạt động cũ hoàn tất, phần mới nhận diện và ổn định trước lời dẫn. | Kiểm đủ sáu mốc của từng điểm chuyển theo §8.2 trên MP4. |
| `VQ-16` | Full Episode Viewing Experience. Story, phần học và kết tập có nhịp riêng, dễ theo dõi khi xem liền. | Ba lượt QC theo §8.2 và xác nhận nghe xem của Owner. |

**Trạng thái QG-6.** Mở. Đối chiếu Final Pacing với tiêu chí nghe, xem và thực hành ở §8. Kiểm tiếp artwork theo cut và đọc chữ trên điện thoại.

## 8. Bản dựng Final Pacing và QC

Opening D là chuẩn cho phần mở. Thời lượng S04–S09 theo diễn xuất, khoảng phản ứng và hành động trong khung.

### 8.1. Bàn đọc và thu thoại

- **Opening D.** Đối chiếu đường diễn từ háo hức qua ping đến khi Gemma nhận hẹn mới. Giữ take đạt. Chỉ thu lại nếu nhịp trong câu hoặc diễn xuất lệch ý đồ.
- **S04–S05.** Gemma tự thấy buổi tối hóa ra dễ chịu, rồi kể lại cho Cap như một phát hiện. Cho Cap hạ giọng ở lời xin lỗi và đợi Gemma tiếp nhận trước câu hỏi. Giữ trọng âm tự nhiên ở *ended up* và *pretty chill*.
- **S06.** Cap đợi xem Gemma có thực sự định thêm mục nghỉ rồi mới nói. Giữ một nhịp giữa “We don't have to plan every minute.” và “Let's play it by ear.” để ánh mắt nối hai ý. Gemma để “Okay, okay” lắng xuống trước “But the art exhibit first?”. Thử 0,5–0,8 s giữa hai câu Cap và 0,8–1,2 s để Gemma tiếp nhận. Chốt theo take và phản ứng trong khung.
- **S07–S09.** Hụt hẫng ở cửa gallery có một nhịp im. Đưa mắt sang chợ trước khi lời mời vào. Để Gemma khóa và cất điện thoại trước khi nói quyết định. Giữ nhịp Cap đáp đùa, nụ cười Gemma và wide đi tiếp rồi mới mở sổ.
- **Lời dẫn học.** Notebook chia theo ngữ cảnh, cụm, nghĩa và ví dụ. Listen Again và Recall dùng đúng bản thoại truyện tương ứng. Giữ câu hỏi POV và mẫu đáp theo năm mục đã duyệt. Nghe từng take dẫn, thu lại câu dính cụm ý hoặc nuốt cuối. Kiểm nghe lại trước khi quyết định dùng clip làm mẫu học.

### 8.2. Đo theo âm thanh và video thật

- **Mỗi mục học.** Ghi lúc chữ ổn định và biến mất, onset và offset lời, các khoảng ngắt trong take và thời gian sau lời. Đếm riêng cửa sổ đọc, nhớ hoặc tự trả lời. Nếu một phần thời gian hiển thị trùng giọng hoặc chuyển động gây chú ý, ghi rõ đoạn trùng.
- **Mỗi điểm chuyển chương.** Ghi sáu mốc hoàn tất → dư âm → chuyển → nhận diện → ổn định → hoạt động mới. Ở Story → Notebook, thử nụ cười rồi wide đi tiếp, tiếng mở sổ và trang ổn định rồi mới vào giọng dẫn.
- **Ba lượt QC.** Nghe audio-only để kiểm nhóm ý, trọng âm, ngập ngừng và khoảng đáp. Xem cả hình và tiếng để kiểm điểm cắt, diễn xuất và lắng xuống. Xem trên điện thoại và thực sự đọc, nghe, nhớ, tự trả lời. Ghi timecode, vấn đề và kết quả kiểm lại trên cùng bản MP4.


### 8.3. Bản ráp và bằng chứng

**Baseline v2.12, giữ nguyên để đối chiếu.** Revision v2.13 chưa chạy render, chưa có source mới, chưa kiểm độc lập take/MP4/implementation. Các số dưới đây là số báo cáo của tài liệu gốc, không phải kết quả của revision mới.

- [MP4 · Final Pacing Animatic](../owner-review/pacing-pass/pilot01-final-pacing-animatic.mp4) · [Timeline](en/timeline.final-pacing.json) · [Take và nguồn](en/05b_VOICE_PRODUCTION.md#4-final-pacing--take-mới-s04s09-và-phần-học). MP4 dài 07:31.57, 960×540, 30 fps, SHA-256 bắt đầu bằng `0b5dab40788a`. Opening D kết ở 00:45.40. Phần truyện kết ở 03:23.43 trước khi mở sổ.
- **Đối chiếu thoại S04–S09.** Đã kiểm nội dung từng take bằng nhận dạng lời và waveform. 01:46.10 vào “When do we breathe?”. Khoảng ngắt giữa hai câu của Cap ở 01:52.28 là khoảng 0,58 s theo ngưỡng −42 dB. Gemma bắt đầu đáp khoảng 01:56.56. Ở gallery, take “Right on time” đã cắt lại để giữ đủ đuôi trước khi Gemma thấy biển. Lượt nghe đánh giá ngữ điệu và độ tự nhiên vẫn mở.
- **Chuyển chương.** 03:20.26–03:23.43 giữ wide kết rồi sang Notebook. Trang có 2,80 s để ổn định trước dòng đầu. S06 đã có clip thử riêng với panel Gemma cho lượt “Wait. I can fit that in.” Cần ghép vào bản tập sau khi chốt crop và các pose bổ sung. Các nguồn còn cần nằm ở §6.2a.
- **Notebook.** Thẻ đầu hiện cụm lúc 03:26.23 cùng cue đọc, hiện nghĩa lúc 03:28.74, ví dụ lúc 03:31.74 và trở lại cụm cùng nghĩa lúc 03:36.04. Cửa sổ dành cho nghĩa, ví dụ và đọc lại lần lượt 3,00 s, 4,30 s và 2,80 s. Thẻ *ended up* có 4,35 s cho state cụm và thoại trước khi chuyển nghĩa.
- **Listen Again và Recall.** Lượt nghe sạch bắt đầu 04:39.34, lượt có chữ lúc 05:00.97. Recall bắt đầu 05:21.84. Khoảng từ âm cuối câu hỏi đến reveal ước lượng từ mốc nhận dạng lời là 4,70 / 5,30 / 6,04 / 4,97 / 6,10 s theo thứ tự. Câu hỏi tối thứ Sáu đi vào khoảng 06:02.56.
- **Your Turn và phần kết.** POV hiện lúc 06:29.32. Có khoảng 7,15 s tính từ âm cuối câu hỏi đến đầu mẫu đáp. Reveal lúc 06:41.45, giữ thêm 3,45 s sau file mẫu. Summary hiện 22 s từ 06:49.02, trước lời chào 07:11.02 và End Screen 07:19.57.
- **Trạng thái QC.** Đã rà chữ và bố cục ở các khung phát hành mẫu, đối chiếu cue và kiểm giải mã hình/tiếng. Cần nghe trọn tập, xem liền và thử hoạt động học trên điện thoại với Owner. Artwork còn thiếu theo §6.2a. QG-6 giữ mở ở VQ-13…16.

### 8.4. Cửa sổ học theo từng mục

Mốc tính theo giây. Với Notebook, đọc tuần tự thời gian cả thẻ, file thoại, rồi ba cửa sổ nghĩa / ví dụ / đọc lại sau thoại. Với Listen Again, ghi thời gian ngoài file thoại riêng cho lượt nghe sạch và lượt có chữ. Đoạn ổn định đầu chương nằm trong số của mục đầu. Đây là cửa sổ khả dụng để thử trên điện thoại.

- **Something came up.** Notebook 15,41 s, thoại 1,51 s, đọc 3,00 / 4,30 / 2,80 s. Listen Again ngoài thoại 3,85 / 3,10 s.
- **Can we take a rain check?** Notebook 15,07 s, thoại 1,72 s, đọc 3,10 / 4,40 / 3,00 s. Listen Again ngoài thoại 2,12 / 2,12 s.
- **Ended up.** Notebook 16,80 s, thoại 3,35 s, đọc 3,20 / 4,30 / 3,10 s. Listen Again ngoài thoại 2,26 / 2,26 s.
- **It was pretty chill.** Notebook 13,64 s, thoại 1,19 s, đọc 2,80 / 4,00 / 2,80 s. Listen Again ngoài thoại 1,96 / 1,96 s.
- **Let’s play it by ear.** Notebook 14,99 s, thoại 1,44 s, đọc 3,00 / 4,60 / 3,10 s. Listen Again ngoài thoại 2,22 / 2,22 s.
