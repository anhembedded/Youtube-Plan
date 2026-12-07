# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 30 fps` · `vidkit.timeline` + `vidkit.comic` + `Presentation CLI` (`TPL-01..08`, `PL-01`, `BK-01..06`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-07`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.6` · `UPSTREAM_VERSIONS: 04 v1.3, 05 v2.2, Channel CH-7/CH-8 (D-214), episode-learning.json`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Đã thiết kế lại S04–S09 theo Owner Correction. Opening đã có bản duyệt. Bản truyện sửa chờ animatic có tiếng và kiểm hình.
- **Phạm vi:** Review toàn tập, Director’s Beat Sheet `S00–S09`, kế hoạch artwork và âm thanh cho `S04–S09`. Thời lượng do nhịp diễn quyết định.

> **Creative principle:** Make the comic feel alive, even when nothing is moving. Master-frame-first là cách ưu tiên hình kể chuyện hoàn chỉnh, không phải yêu cầu mọi shot phải có master trung tính, cutout hay animation.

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

| Mode | Output | Khi sử dụng |
|---|---|---|
| `A — Static Comic Frame` | `NEUTRAL` — nguyên cảnh kể chuyện, không bake thoại/UI/FX cần timing. | Đối thoại, phản ứng, thiết lập, kết thúc. |
| `B — Sequential Comic Panels` | `COMIC_PAGE` — nhiều panel cố định có thứ tự đọc rõ. | Đối lập kỳ vọng/thực tế, montage, khám phá. |
| `C — Expressive Motion Comic` | Frame hoặc page + hiệu ứng dựng có chọn lọc. | Cú sốc, khoảng lặng hài, thay đổi tâm trạng. |
| `D — Selective Layered Animation` | Asset rời khi cần điều khiển độc lập. | Chỉ khi một vật thể, pose hoặc lớp che khuất cần chuyển động thực sự. |

Trong pilot này, mặc định chọn `A/B/C`; không yêu cầu `D`, không skeletal animation. Có thể đổi mode sau spike nếu phương án đang dùng không kể được câu chuyện. Không đánh đồng chất lượng với số lượng effect hoặc layer.

### 1.3. Phân biệt hình được gen và hiệu ứng được dựng

- `NEUTRAL`: không gen cứng speech bubble, subtitle, timer, clock, calendar, target phrase, chữ SFX, panel border hoặc effect cần xuất hiện đúng thời điểm.
- `COMIC_PAGE`: cho phép viền panel, bố cục chéo, halftone và màu cảm xúc cố định nếu là một phần của dụng ý nghệ thuật. Không áp lại cùng loại chia ô lên trang đã chia ô. Không bake thoại, UI thời gian, learning target hay timer.
- Chữ thuộc đạo cụ có ảnh hưởng trực tiếp đến việc hiểu chuyện (ví dụ biển gallery đóng cửa) ưu tiên dựng vector đúng phối cảnh. Không phụ thuộc vào chữ AI tự sinh để truyền tải thông tin quan trọng.
- `MasterFrameMotionLayer` chỉ dùng motion/crop của toàn ảnh khi phù hợp; không coi đó là chuyển động giải phẫu, lip-sync hoặc diễn xuất cơ thể thực sự.
- Tên component dưới đây kế thừa bản 06 v2.0; cần xác nhận API/preset thực tế của `vidkit.comic` trước khi triển khai. Nếu thiếu kỹ thuật cần thiết, ghi bằng chứng và phương án thực hiện. Chỉ dùng phương án có sẵn khi giữ được hành động, phản ứng và hiệu quả kể chuyện.

### 1.4. Chống Split-Attention

Giữ `LINT-COMIC-SPLIT-ATTENTION`: mọi `ImpactFrameLayer`, `SpeedLinesLayer`, `ComicSfxTextLayer` phải kết thúc trước hoặc nằm ngoài khoảng phát âm các cụm `CK-01..CK-05`.

- `CK-01`: I ended up...
- `CK-02`: It was pretty chill.
- `CK-03`: Something came up.
- `CK-04`: Can we take a rain check?
- `CK-05`: Let's play it by ear.

Hình và âm vẫn có thể bổ trợ nhau: một biểu cảm tĩnh, trạng thái đạo cụ hoặc lịch hẹn đơn giản được giữ trong lúc nghe nếu có tác dụng làm rõ nghĩa. Tránh đồng thời thay bố cục, phát SFX mạnh, hiện nhiều dòng chữ và phát âm cụm mục tiêu. Không cấm mọi chuyển động nhẹ hoặc hình ảnh có ý nghĩa trong lúc thoại.

**Timing authority:** câu thoại và vị trí target phrase lấy từ 05 v2.2 và timestamp audio thực tế sau TTS. Những mốc nội bộ shot trong file này là đề xuất đạo diễn, không phải alignment đã đo. Trước render, lập danh sách khoảng phát âm từng CK và kiểm tra các effect có timing xung đột.

---

## 2. Reference Pack & Continuity Lock (`BP-20`)

### 2.1. Reference đầu vào

| Ref / ID | Vai trò | Trạng thái sử dụng |
|---|---|---|
| `chr-01_gemma-dossier.jpg` | Khuôn mặt, tóc, tỷ lệ, fashion DNA của Gemma. | Ref được chỉ định trong v2.0; kiểm tra file thực tế khi gen. |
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
| `MF-05 → MF-06` | Vị trí hai người, bàn ghế, hướng cửa sổ, cốc, bánh, outfit thứ Bảy. | Gemma đưa lịch trình trên điện thoại; Cap đổi ánh nhìn và nét mặt. |
| `MF-05/06 → MF-07 → MF-08 → MF-09` | Outfit, tóc, kính, túi và đặc điểm khuôn mặt. | Đi từ café tới gallery rồi chợ; ánh sáng tiến triển hợp lý từ sáng sang trưa/chiều. Art print mua tại chợ xuất hiện dạng cuộn ở đoạn cuối; đạo cụ đã dùng có thể rời khỏi cảnh hợp lý. |
| `MF-10` | Gemma giữ nhận diện canonical. | Bối cảnh tình huống luyện tập mới, độc lập với timeline truyện; không bắt buộc giữ outfit thứ Bảy. |

Mỗi ảnh approved ghi lại ref IDs, tên output, revision, outfit ID, điểm continuity và phần crop có thể dùng. Dùng canonical ref làm nguồn nhận diện; không lấy liên tiếp ảnh mới gen làm chuẩn duy nhất gây drift.

---

## 3. Đánh giá bản dựng v2 và đối chiếu timeline

Đối chiếu qua `vidkit video-timeline` trên [VP-026_en](en/produce/VP-026_en/project.json), [thoại tiếng Anh](en/05_SCRIPT.md) và ảnh gốc trong `../assets/images/`. Cửa sổ dưới đây là timeline v2, dùng để tìm điểm cần dựng lại.

| Cảnh | Hình v2 | Cửa sổ v2 | Thoại v2 |
|---|---|---|---|
| S01 | `V01–V02` · `MF-01` → `MF-01B` | 3.600–9.086 s | `T01a` 3.800–6.348 s · `T01b` 6.948–8.586 s |
| S02 | `V03` · `MF-02` | 9.086–12.186 s | `T02` Cap bắt đầu 9.586 s |
| S03 | `V04–V05` · `MF-03B` → `MF-03A` | 12.186–21.565 s | `T02` kết thúc 16.362 s · `T03` 17.162–20.765 s |
| S04 | `V06` · `MF-04B` | 21.565–26.168 s | `T04` |
| S05 | `V07–V08` · `MF-05A` → `MF-05` | 26.168–38.036 s | `T05–T06` |
| S06 | `V09` · `MF-06` | 38.036–53.468 s | `T07–T09` |
| S07 | `V10` · `MF-07` | 53.468–59.078 s | `T10` |
| S08 | `V11–V12` · `MF-08A` → `MF-08B` | 59.078–69.592 s | `T11–T12` |
| S09 | `V13` · `MF-09` | 69.592–79.662 s | `T13–T15` |

- **Điểm nhìn ít thay đổi trong các lượt thoại.** V2 giữ một khung zoom qua cả ba lượt ở `S06` (15.432 s) và `S09` (10.070 s). Trong `S06`, nét mặt Cap đã có sẵn trong ảnh nhưng chưa được chọn làm điểm nhìn riêng ở khoảng nghỉ giữa hai lượt. Trong `S09`, một two-shot tĩnh vẫn phù hợp nếu bố cục đọc rõ hai phản ứng và giữ đến hết câu chốt.
- **Cú ngắt điện thoại chưa kéo theo chuyển trạng thái âm thanh.** Clip ping bắt đầu trước cut hình danh nghĩa 0.200 s và còn chạy 1.260 s sau khi clip `T01b` bắt đầu. Đây là chồng clip theo timeline, cần nghe để định vị transient và đuôi nghe được. Nhạc `M2` vào cùng lúc `T01b` và chạy xuyên lời Cap và phản ứng Gemma. Bản thử sẽ dọn khoảng nghe ping rồi giữ nền mỏng đến hết phản ứng.
- **Có chất liệu comic chưa được dùng cho nhịp kể.** `MF-04` có sẵn đường chia chéo cửa sổ mưa → sofa, còn v2 dùng `MF-04B` full-bleed. `MF-07` đã có biển **CLOSED**, cho phép tách thời điểm khán giả đọc biển khỏi thời điểm Gemma nói. Khoảng ngừng của `T03` và nét mắt hạ xuống máy trong `MF-03A` có thể cho thấy Gemma hụt hẫng mà vẫn đồng ý dời hẹn.

### Các phần v2 dùng để đối chiếu khi ráp lại

| Phần | Clip v2 | Cửa sổ v2 | Thành phần |
|---|---|---|---|
| Episode Opening | `V00` | 0.000–3.600 s | `TPL-01`, nhạc hiệu |
| Full Story | `V01–V13` | 3.600–79.662 s | `S01–S09`, xem bảng trên |
| Learning Notebook / Video Replay | `V_NB1..5` / `V_LA1..5_P1/P2` | 79.662–130.354 s | `TPL-02/03`; từng cụm có thẻ sổ, lượt nghe và lượt transcript |
| Comic Recall | `V_RC1..5_Q/H/A` | 130.354–179.697 s | `TPL-04`; visual hold mỗi cụm 3.3 s, từ dứt câu hỏi đến đáp 3.5 s |
| Your Turn | `V19_Q/H/R` | 179.697–195.898 s | `TPL-05`, `MF-10`, `T16–T17` |
| Episode Summary | `V_SUM` | 195.898–201.898 s | `TPL-06`, 5 cụm mục tiêu |
| Closure / End Screen | `V20` / `V21_END` | 201.898–218.804 s | `MF-11`, `TPL-08`, bìa `BK-01`; kiểm vùng phải trong YouTube Studio ở bước Owner QC |

`PL-01` (124.02 s) và Booklet (6 trang) là hai sản phẩm v2 riêng, dùng chung `episode-learning.json`. Giữ chúng làm bản đối chiếu; bản thử đạo diễn dùng phần truyện mở đầu.

---

## 4. Prompt Pack gốc — lưu để đối chiếu

Mục này lưu brief đã dùng để phát triển ảnh. Bản thử hiện tại dùng ảnh đã có, theo §5–6.

### 4.1. Shared Prompt Prefix

Khi gen, ghép prefix dưới đây với prompt riêng của từng output và đúng ảnh ref. Các instruction dành cho editor/timeline nằm ngoài prompt ảnh. Với `COMIC_PAGE`, prompt riêng được phép chỉ định panel border; những ràng buộc còn lại vẫn giữ.

```text
Create production artwork for AMN-15, an adult slice-of-life motion comic in Zodiac Urban Pop (ZUP-01).
Premium hand-inked urban graphic novel, controlled bold ink contours, graphic cel shading, selective halftone and screen-print texture, cinematic visual storytelling, authentic character-specific fashion, expressive but natural adult faces and anatomy.
Use the supplied canonical character references as the authority for facial geometry, hair, skin tone, body build, age and identifying accessories. Preserve the approved costume and environment references for this scene. Gemma is 23, 164 cm, 7.25-head proportions; Cap is 26, 182 cm, 7.75-head proportions. Respect relative physical scale where they share comparable perspective and posture. No chibi, no distorted anatomy, no generic interchangeable faces, no photorealism or glossy 3D.
Output one landscape 16:9 image, at the highest practical resolution. Prioritize readable faces, eye-lines, gestures and story-critical props. Keep focal subjects inside safe crop areas; do not crop important hands or objects unintentionally. Allow natural occlusion, but do not hide the action that explains the story. Use clear visual hierarchy and restrained scene-appropriate lighting.
No speech bubbles, subtitles, teaching labels, clocks with required numeric text, calendar dates, legible UI text, sound-effect lettering, watermarks, reference-sheet layouts or production annotations. Leave designated areas clean for editable overlays. No unnecessary extra characters. Follow the output-specific instruction for panel layout.
```

### 4.2. `MF-01` — Ready for Friday

- **Output:** `NEUTRAL` · single full-bleed frame.
- **Ref:** `chr-01_gemma-dossier.jpg`.
- **Lock:** `FRI-OUT`, hallway, holographic bag, party hairstyle.

```text
Friday late afternoon, inside Gemma's cozy apartment hallway near the front door. Medium-wide three-quarter view. Gemma is fully dressed for a fun evening out, in her purple Y2K jacket, star earrings and approved playful fashion details, carrying her holographic shoulder bag. Her elaborate black-and-hot-pink hairstyle is carefully prepared. She glances at her wristwatch with a delighted, impatient smile, about to leave. Make the watch and bag visible without rendering any required digits. Warm indoor lamp and dry dusk light, welcoming lived-in decor, a clear doorway. One character, one continuous scene. Keep the upper corner visually quiet for a small editable clock overlay. No panel border or effects.
```

### 4.3. `MF-02` — Something Unexpected

- **Output:** `NEUTRAL` · single frame.
- **Ref:** `chr-02_cap-dossier.jpg`.
- **Lock:** `FRI-WORK`, desk, laptop, source light.

```text
Same Friday late afternoon, at Cap's home work desk. Medium shot, natural three-quarter camera. Cap, a tall lean adult man with swept dark hair, rectangular black glasses, brown tweed blazer and dark turtleneck, has just noticed an unexpected work problem on his silver laptop. His body leans forward, brows tighten and one hand pauses above the keyboard. The screen shows a simple abstract red warning indicator without readable text. Organized desk with believable work materials, dry dusk sky through the window and soft desk lamp. The problem feels inconvenient and urgent, not catastrophic. Leave clear face space. One continuous image without panel borders or graphic impact effects.
```

### 4.4. `MF-03A` — Gemma Accepts the Reschedule

- **Output:** `NEUTRAL` · crop-friendly portrait within 16:9.
- **Ref:** Gemma dossier + approved `MF-01`.
- **Lock:** exact same Friday outfit, bag, hairstyle, hallway and light.

```text
A closer medium shot in the same apartment hallway, immediately after the Friday invitation has fallen through. Gemma holds a smartphone naturally near her ear, listening. Her initial excitement has softened into mild disappointment and a small understanding smile; do not make her look thrilled or devastated. Preserve the exact outfit, accessories, hairstyle and bag from the approved hallway frame. Her eyes and mouth must be readable. Dry evening outside, no rain. Compose her face and phone within a safe central area suitable for a left-hand split-screen crop. Background simple enough for an editor-added calendar graphic. No speech bubble, visible phone text, panel borders or split-screen.
```

### 4.5. `MF-03B` — Cap Reschedules, Not Rejects

- **Output:** `NEUTRAL` · crop-friendly portrait within 16:9.
- **Ref:** Cap dossier + approved `MF-02`.
- **Lock:** exact same Friday desk, laptop, outfit, time and light.

```text
A closer medium shot at the exact same home desk immediately after the work problem. Cap holds his smartphone near his ear, looking genuinely apologetic but composed. His free hand lightly touches his forehead or rests beside the laptop. Convey that he still wants to meet, but cannot make the original time. Keep the laptop and abstract warning indicator consistent with the approved desk frame. Dry evening, no rain. Place his face and phone within a safe central crop area suitable for a right-hand split-screen. Clear, sincere facial acting, no exaggerated guilt. One continuous image, no split-screen, no calendar or dialogue text.
```

**Cost decision:** Nếu approved MF-02 có crop phù hợp và diễn xuất đủ cho câu xin dời hẹn, thử dùng MF-02 thay MF-03B trước khi gen thêm. Không dùng crop để giả tạo điện thoại hoặc một biểu cảm mới nếu không có trong ảnh.

### 4.6. `MF-04` — Friday Night: Expectation vs. Reality

- **Output:** `COMIC_PAGE` · 2 panel chéo rõ ràng.
- **Ref:** Gemma dossier + `MF-01`.
- **Lock:** kiểu tóc đi tiệc giữ nguyên; chuyển đồ ngủ hợp lý.

```text
One widescreen two-panel comic page, read from the smaller upper-left panel to the dominant lower-right panel. A funny, gentle contrast between the cancelled Friday plan and the night Gemma actually has.
Panel A: the city seen through her apartment window later that night, heavy rain against the glass, cool blue-grey tones, no people. This is later than the dry rescheduling conversation.
Panel B: a large, independently readable cozy sofa scene. The same Gemma now wears purple pajamas and still has her elaborate black-and-pink party hairstyle, a subtle visual joke. She eats instant noodles and enjoys a movie, laughing warmly and looking genuinely comfortable. Soft TV glow, bowl and snacks, relaxed posture, warm apartment light. The TV itself need not be visible.
Use one clean diagonal comic gutter. Give the sofa panel most of the page and enough space around the face and bowl for a useful crop. Keep the sequence easy to read and avoid implying the rain caused the earlier cancellation. No text, no speech balloons, no extra panel or explanatory symbols.
```

### 4.7. `MF-05` — Saturday Morning Reunion

- **Output:** `NEUTRAL` · two-shot full bleed.
- **Ref:** hai dossier + `ref-09_corner-cafe-morning-open.jpg` (chỉ đúng phạm vi góc nhìn của ref).
- **Lock:** `SAT-OUT`, vị trí ghế, bàn, cốc, bánh, cửa sổ.

```text
Saturday morning, 10 AM atmosphere, inside The Corner Café. Cinematic medium-wide two-shot of Gemma and Cap sitting across a warm wooden table beside a large sunlit window. Gemma wears a coherent daytime Y2K outfit with her recognizable holographic bag and signature hair; Cap wears his coherent Dark Academia daytime outfit with rectangular glasses and a slim silhouette. Use approved Saturday outfit references if provided; otherwise keep the outfits simple and easy to reproduce in later shots. Ceramic coffee cups and a modest pastry plate on the table. Gemma is animated and cheerful as she describes her evening; Cap listens with a relaxed, friendly expression. Natural eye-lines between the two friends, not looking at the camera. Warm morning atmosphere, believable seating proportions, clean space around faces for alternate crops. No phone checklist yet, no dialogue, no panel borders.
```

### 4.8. `MF-06` — The Overplanned Weekend

- **Output:** `NEUTRAL` · two-shot/reaction frame.
- **Ref:** hai dossier + approved `MF-05`.
- **Lock:** đúng outfit thứ Bảy, bàn, vị trí ngồi, cốc, bánh, ánh sáng.

```text
Continue the same Saturday café conversation, with the same table, seating positions, window direction, ceramic cups, pastries and exact approved Saturday outfits from the supplied café master frame. Use a similar medium two-shot or a closer angle that preserves the established screen direction. Gemma enthusiastically presents her smartphone showing an absurdly long color-coded weekend plan; the screen has simple blank colored rows, no readable words. Cap looks at the phone with a subtle raised eyebrow and an exceptionally calm, dry expression. His eyes and mouth are clearly visible. The humor comes from her eager gesture versus his quiet response, not from exaggerated cartoon distortion. Keep the phone in a readable position for a later editable checklist graphic, and leave Cap's reaction crop unobstructed. No printed dialogue, no comic symbols, no impact lines, no panel borders.
```

**Editor note:** Có thể dùng checklist vector kéo dài một cách hài hước trước khoảng thoại CK-05. `1.0s` deadpan là thời lượng dựng, không phải thuộc tính ảnh hay yêu cầu ImageGen tạo thời gian.

### 4.9. `MF-07` — Closed Gallery

- **Output:** `NEUTRAL` · single exterior frame.
- **Ref:** hai dossier + approved `MF-05/06` (chỉ nhận diện/outfit).
- **Lock:** trang phục thứ Bảy; điện thoại Gemma; thời điểm cuối buổi sáng/trưa.

```text
Late Saturday morning outside a small urban art gallery. Gemma and Cap stand on the same pavement plane in their exact approved Saturday outfits, with Gemma's holographic bag and phone and Cap's rectangular glasses. The entrance is visibly closed: shut glass door, dark interior, a clean blank rectangular notice attached to the door, facing the camera at a readable angle. Leave enough empty space on the notice for the editor to add a maintenance message. Gemma is visibly deflated, looking toward the closed entrance. Cap notices a hint of colorful festival flags farther down or across the street, his gaze suggesting another possibility. Do not reveal the full market yet. Bright natural daylight, coherent street perspective, no exaggerated disappointment. Keep the sign, faces and Cap's eye-line accessible for crops. One continuous image, no readable text, no panel borders or visual effects.
```

**Editor note:** đặt đúng chữ `CLOSED FOR MAINTENANCE` bằng vector/perspective placement. Không hiện thông báo mới trước khi người xem thấy cửa đóng nếu làm mất nhịp tiết lộ. Có thể giữ hình tĩnh khi lời thoại giải thích hoặc phản ứng.

### 4.10. `MF-08` — The Unexpected Discovery

- **Output:** `COMIC_PAGE` · 3 panel montage đề xuất, có thể giảm còn 2 khi thử nghiệm.
- **Ref:** hai dossier + approved `MF-05/06`, `MF-07` cho outfit và diễn tiến ánh sáng.
- **Lock:** `SAT-OUT`; túi, print mua tại chợ và màu không gian để nối MF-09.

```text
Create one cinematic widescreen three-panel sequential comic page showing Gemma and Cap discovering a weekend street art market after the closed gallery. Preserve the exact approved Saturday outfits, facial identities, accessories and body builds in every panel. Read left to right, with clean simple gutters and independently understandable panels.
Panel A: a welcoming wide view of the lively market entrance, string flags, colorful poster stalls and sunny trees. Gemma and Cap arrive and look around with growing curiosity.
Panel B: a closer scene at an art-print booth. Gemma discovers a striking original geometric colorful print and shows it to Cap. Her expression is excited and authentic; his is quietly amused and interested. Keep the print design distinct and consistent for later reference.
Panel C: a warm shared moment after their discovery. Gemma holds the purchased print, Cap smiles with a small craft item or a paper coffee cup if consistent with the approved scene. They are enjoying the unplanned outing. Use afternoon sunlight evolving naturally from the previous exterior scene.
Give the important discovery and reaction panels sufficient area for crop or panel enlargement. Avoid excessive tiny inserts, crowded faces, generic background portraits or unreadable clutter. Incidental distant market silhouettes may appear only if approved and not treated as speaking characters. No dialogue, text, stall logos, sound-effect lettering or panel numbers.
```

**Production fallback:** Nếu crop panel C làm mất nét mặt, hoặc MF-08 không giữ nhân vật/print nhất quán, ưu tiên gen lại panel bị lỗi thành frame riêng. Không bắt buộc regenerate cả page nếu các panel khác đã đạt.

### 4.11. `MF-09` — Let the Day Happen

- **Output:** `NEUTRAL` · full bleed resolution.
- **Ref:** hai dossier + approved `MF-08` + outfit anchor `MF-05`.
- **Lock:** đúng outfit, túi Gemma, print từ chợ và ánh sáng.

```text
A calm cinematic medium-wide shot on the street just after leaving the same art market. Gemma and Cap walk side by side in their exact approved Saturday outfits. Gemma carries the purchased art print rolled up, with a visible color or edge matching the print from the market reference, and deliberately puts her smartphone into her holographic bag without checking the itinerary. Her expression is content and relaxed. Cap notices this small change with a warm, understated amused smile. Make the phone-to-bag gesture readable in a single still; do not require a continuous animated hand movement. Warm daylight naturally progressing from the market scene, flags or booths receding behind them, open space ahead. No moral message, no text, no dialogue, no panel borders. The image should feel like a satisfying ending to a real comic story.
```

### 4.12. `MF-10` — Your Turn (POV Transfer)

- **Output:** `NEUTRAL` · first-person viewer POV.
- **Ref:** `chr-01_gemma-dossier.jpg`.
- **Lock:** Gemma canonical face/hair; independent practice setting, outfit appropriate to context.

```text
A new fictional workplace situation shown from the viewer's first-person perspective, seated behind a busy office desk. In the foreground, a laptop with a simple abstract urgent notification icon, a few stacked folders and an unfinished work task clearly indicate that the viewer is occupied. No readable text is necessary. In the open doorway, Gemma, the recognizable adult Y2K character, leans in with a cheerful inviting gesture and looks directly toward the viewer, as if asking them to go to lunch. She is the only visible person; do not depict Cap or the viewer's face. Use natural perspective, approachable expression, warm everyday lighting and uncluttered negative space in the lower third and beside the speaker for editor-added prompts. Single full-bleed comic illustration. No speech bubbles, timers, countdown numbers, answer text, teaching UI or panel borders.
```

**Voice/interaction note:** Gemma là người mời, người xem là người trả lời. Giọng model answer do 05 quy định; dùng Mark/Cap làm giọng mẫu ngoài khung POV.

### 4.13. `MF-11` — Until Next Time (`Phase 04: Episode Closure`) *(🟢 ĐÃ LƯU: `assets/images/MF-11_cafe-until-next-time.jpg`, `1024×576`, `516,143 B`)*

- **Output:** `NEUTRAL` · friendly direct-to-viewer café two-shot (`16:9`).
- **Ref:** `chr-01_gemma-dossier.jpg`, `chr-02_cap-dossier.jpg`, và **`MF-05_cafe-reunion.jpg`** (khóa ngoại hình & không gian quán café sáng thứ Bảy).
- **Lock:** `SAT-OUT` của Gemma & Cap, *The Corner Café*, cốc sứ/bánh ngọt, **nhìn thẳng ấm áp về phía ống kính** như đang kết thúc cuộc hẹn cùng người xem, **khung nền sạch hoàn toàn không chữ**.

```text
Saturday late afternoon or warm golden hour back at The Corner Café, friendly episode closing shot. Cinematic medium two-shot of Gemma and Cap seated comfortably at the café wooden table beside the window, wearing the exact approved Saturday outfits from MF-05 (Gemma in purple Y2K jacket over pink butterfly crop top with her pink-streaked hair and star clips; Cap in brown herringbone tweed jacket over black turtleneck and rectangular glasses). Instead of looking only at each other, BOTH Gemma and Cap now turn slightly toward the camera with warm, natural smiles and relaxed eye contact toward the viewer, as if wrapping up a great hangout with a close friend. Gemma leans lightly with a playful smile; Cap holds or sits beside a ceramic coffee cup with a calm amused expression. Warm sunlight streaming across the wooden table, coffee cups and leftover market rolled art print visible nearby, soft inviting atmosphere. Leave clean subtle breathing room on the right/upper corner for an editor End Screen transition. Single full-bleed comic illustration. Zero readable text, zero signs with letters, zero speech bubbles, zero impact lines, zero panel borders.
```

### 4.14. Tài sản Lập trình cho `8` Phần (`TPL-01..08`, `PL-01`, `BK-01..06` — Code-Driven)

| Mã Template / Asset | Vai trò trong v2 | Cơ chế dựng thực tế (`vidkit.niche` + `Presentation CLI`) |
| :--- | :--- | :--- |
| `TPL-01` | `Episode Opening` (`V00`, `3.6s`) | Nền `MF-05` + masthead *The Corner Stories* + dải giấy xé góc dưới trái (`Episode 01 · Weekend Plans`), push-in `1.00 → 1.03`. |
| `TPL-02` (`01..05`) | `Learning Notebook` (`V_NB1..5`) | Sổ scrapbook + Polaroid nghiêng `4.2°` + `2` ô sổ lò xo đối chiếu + Margin Note của Gemma/Cap, push-in `1.00 → 1.02` kèm `NB_VO1..5`. |
| `TPL-03` (`01..05`) | `Video Replay` (`V_LA1..5_P1/P2`) | `Pass 1` (nghe sạch trên ảnh gốc) → `Pass 2` (dải giấy transcript tô sáng vàng `#f5d987` + `meaning_en`), kèm `LA1_VO1..5` & `LA2_VO1..5`. |
| `TPL-04` (`01..05`) | `Comic Recall` (`V_RC1..5_{Q,H,A}`) | Thay thế bubble cũ: dải giấy dưới `3` trạng thái (`Quick Recall` → `3.5s` `Think & Say It Out Loud...` → `Natural Phrase`) trên `MF-02/03B/04B/05/09`, `0` đè mặt. |
| `TPL-05` | `Your Turn POV` (`V19_{Q,H,R}`) | Nền `MF-10` + dải giấy co giãn (`62/48/36 px` auto-fit), giữ `7.0s` Free Response trước `Sample Reply (You) · One natural reply`. |
| `TPL-06` | `Episode Summary` (`V_SUM`, `6.0s`) | Polaroid Gemma & Cap + `5` cụm mục tiêu kèm icon minh họa + CTA tải Booklet, push-in `1.00 → 1.02`. |
| `TPL-07` & `TPL-08` | `Closure & End Screen` (`V20..21`) | `MF-11` push-in `1.00 → 1.04` → `TPL-08` đặt card Booklet bên trái, chừa trống nửa phải cho YouTube End Screen. |
| `AUD-END` | Nhạc kết & mở tập (`30.04s`) | Theo `long/06b_AUDIO_DESIGN.md` (`VA-04`, dùng cho `OPEN_JINGLE` ở `V00` và `END` ở `V20–V21_END`). |

---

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

**Nguồn và phạm vi** — Chỉ đạo opening từ phố chiều đến lúc Gemma nhận ping. Nguồn chỉ đạo là hai bản mô tả Owner gửi trong chat (*Production Execution Specification v1.0* và *Director’s Cut — Gemma’s Friday Evening*) cùng 10 ảnh đính kèm. Các ảnh dưới đây được lưu theo từng shot để duyệt bố cục và nhịp. Ảnh tham chiếu bên thứ ba và wireframe chỉ dùng trong tài liệu review. Artwork xuất hiện trong video phải theo Gemma và art direction của AMN-15.

##### General — Định hướng opening

- **Mục tiêu** — Cho người xem thấy Gemma tinh nghịch và thực sự háo hức với buổi hẹn trước khi điện thoại cắt ngang. Phần chuẩn bị cần tự kể được chuyện bằng hình và tiếng, kể cả với người xem chưa quan tâm đến bài học.
- **Trình tự** — Chiều thứ Sáu → thử đồ → phụ kiện → xịt nước hoa quá tay → khoe outfit → xem giờ → ping → dẫn sang Cap. Thành phố mở êm, thử đồ nhanh và vui, phụ kiện dứt khoát theo nhạc, nước hoa có khoảng ngắt, hero reveal có thời gian để nhìn, xem đồng hồ háo hức, ping làm đổi nhịp đột ngột.
- **Phong cách** — Cinematic Motion Comic, ZUP-01 Tactile Ink & Print. Dùng nét mực, nền giấy và panel như trang truyện. Giữ các khung hoàn chỉnh. Dùng hai pose và một cú cắt khi cần gợi chuyển động. Không dùng skeletal animation, biến dạng một pose để giả xoay người, particle nước hoa hay framework mới.
- **Thời lượng** — Mốc **0:00–0:24** trong tài liệu nguồn là nhịp tham chiếu riêng cho phần Gemma, tính từ khi vào cảnh thành phố. Title card và đoạn Cap sau điểm cắt nằm ngoài mốc này. Thời lượng chốt theo take thoại, nhạc, độ dễ đọc và phản ứng. Các khoảng lặng và điểm rơi hài được giữ theo cảm xúc khi đổi thời lượng.
- **Nối storyboard hiện có** — Thêm `S00` và `S00A-01..04` trước cảnh xem giờ. Trong brief này, `S00B` mở rộng và đảm nhận nội dung `S01a` cũ, còn `S01 — The Ping` mở rộng `S01b` cũ. Ghép mỗi câu `T01a` và `T01b` một lần. Sau ping, tiếp tục `S02` lỗi laptop → `S03` Cap xin dời hẹn và Gemma trả lời.
- **Âm thanh và hiệu ứng** — BGM vui theo tinh thần indie-pop. Tách chức năng thoại, BGM, ambience, Foley, âm sự kiện và comic accent để kiểm từng cue. Tiếng hành động bám hình, nhạc biết nhường chỗ cho gag và thoại, có khoảng lặng ở gag nước hoa và sau ping. Mỗi FX có thời điểm vào, giữ và ra. Dùng tiết chế để giữ điểm nhìn.
- **Continuity** — Cùng căn hộ, nét mặt, tóc, tỷ lệ và phụ kiện của Gemma. Sao hồng nằm trên má phải giải phẫu. Kiểm góc máy và ảnh phản chiếu để tránh đảo dấu nhận diện. Bộ Gemma chọn và khoe phải nối được với `MF-01` và `MF-01B`. Giữ cấu hình giọng hiện có.

##### `S00` — A Friday Full of Possibilities

**Mốc tham chiếu 0:00–0:02 · Establishing**

- **Hình** — Toàn cảnh phố chiều thứ Sáu, ánh vàng ấm và mây hồng dịu. Caption giấy cream nhỏ `Friday Afternoon`. Khung hình mở ra cảm giác một buổi tối đáng mong đợi.
- **Dựng và tiếng** — Push-in nhẹ 100% → 104%, caption fade-in khoảng 0.25 s. Ambience phố xa, chuông xe đạp tùy thử. Vào nhạc vui từ đầu. Không lời dẫn. Cắt vào căn hộ theo phách hoặc theo tiếng cửa nếu cue đó nối tốt hơn.

![S00 — Tham chiếu phố chiều, ánh vàng và chiều sâu](../owner-review/opening-directors-cut/references/01-s00-city.png)

##### `S00A-01` — Outfit Chaos

**Mốc tham chiếu 0:02–0:06.8 · Montage tích lũy ba panel**

- **02.0–02.9** — Gemma lao ra từ phòng tắm với khăn quấn tóc. Dùng panel vào nhanh và nét tốc độ cùng hướng cử chỉ. Tiếng cửa mở và bước chân nhanh bắt đầu nhịp.
- **02.9–04.1** — Ô 1. Gemma nhấc món đồ đầu tiên và nhăn mặt vì không hợp. Nghe móc áo và vải, giữ biểu cảm một nhịp.
- **04.1–05.3** — Ô 2. Cô nghiêng đầu, loại bộ thứ hai và quăng lên giường. Dấu X nhỏ, tiếng vải đáp và comic pop nhẹ nếu cần.
- **05.3–06.8** — Ô 3. Cô tìm được outfit ưng ý, dùng một nhấn nhạc sáng hoặc chút tia tỏa/lấp lánh. Giữ trọn trang đủ lâu để đọc chuyển biến từ phân vân đến dứt khoát.
- **Bố cục** — Viền mực rõ, gutter giấy ấm. Reveal trái → phải, mỗi ô mới thử khoảng 0.15–0.25 s gần nhịp trống hoặc bass. Những ô đã hiện vẫn đứng yên. Dùng pose trước/sau và SFX để gợi động tác.

![S00A-01 — Tham chiếu về chọn đồ và không gian phòng](../owner-review/opening-directors-cut/references/02-outfit-chaos-reference.png)

![Outfit Chaos — Sau khi hiện ô 1](../owner-review/opening-directors-cut/references/03-outfit-panel-1.png)

![Outfit Chaos — Giữ ô 1 và hiện ô 2](../owner-review/opening-directors-cut/references/04-outfit-panel-2.png)

![Outfit Chaos — Giữ hai ô đầu và hiện ô 3](../owner-review/opening-directors-cut/references/05-outfit-panel-3.png)

##### `S00A-02` — That’s So Gemma

**Mốc tham chiếu 0:06.8–0:11 · Montage phụ kiện**

- **06.8–07.7** — Kính hồng cài lên tóc. Ô cận bật vào cùng tiếng click nhẹ.
- **07.7–08.5** — Dán ngôi sao hồng lên má phải. Tiếng tap và một nét lấp lánh nhỏ nếu giúp dẫn mắt.
- **08.5–09.3** — Bỏ son vào túi. Dùng tiếng son chạm, khóa kéo, canh ô mới theo nhạc.
- **09.3–10.2** — Dây túi bị mắc. Cận tay và dây, nét kéo vừa đủ, tiếng tug đúng lúc dây căng.
- **10.2–11.0** — Gemma gỡ được dây và vui vẻ đi tiếp. Reveal phản ứng ngắn với tiếng vải hoặc một pop nhỏ.
- **Bố cục** — Các ô chi tiết có thể chồng nhẹ như scrapbook, giữ thứ tự đọc kính → sao → túi → dây. Chữ tượng thanh là nhấn chọn lọc, có thể dùng `CLICK`, `TAP!`, `ZIP!` hoặc `TUG!` theo tiếng nghe được. Cho phép gộp mắc/gỡ cùng một vùng nếu khi ráp vẫn đọc rõ cả hai trạng thái.

![S00A-02 — Tham chiếu phụ kiện và layout scrapbook](../owner-review/opening-directors-cut/references/06-signature-details.png)

##### `S00A-03` — Too Much Perfume

**Mốc tham chiếu 0:11–0:14.5 · Visual comedy**

- **11.0–11.6** — Xịt lần đầu với tiếng xịt ngắn. Có thể đặt `PSSHT!` nhỏ cạnh chai.
- **11.6–12.3** — Xịt lần hai dài hơn và quá tay. Nếu cần, dùng vài nét mực để chỉ làn hương.
- **12.3–13.2** — Gemma khựng lại. Cắt BGM, giữ mặt và room tone để người xem kịp hiểu. Không thoại.
- **13.2–14.5** — Cô bật cười vì chính mình, nhạc quay lại. Dùng một tiếng cười ngắn hợp giọng Gemma nếu tìm được take phù hợp.
- **Điểm rơi** — Có đủ xịt lần đầu → tăng quá tay → nhận ra → tự cười. Điều chỉnh khoảng nghỉ khi nghe bản ráp, giữ vai trò khoảng lặng kể cả khi xê dịch các mốc.

![S00A-03 — Tham chiếu gag nước hoa và ba trạng thái](../owner-review/opening-directors-cut/references/07-perfume-gag.png)

##### `S00A-04` — Hero Moment

**Mốc tham chiếu 0:14.5–0:17.5 · Fashion reveal**

- **14.5–15.3** — Gemma ngắm bộ đồ trong gương. Cắt nối hai pose và dùng tiếng vải để gợi cú xoay nếu cần.
- **15.3–16.0** — Ra khỏi chuỗi ô nhỏ sang pose toàn khung. Gemma bắn finger-guns với hình phản chiếu. Thử reveal khoảng 0.25 s; nhấn phách hoặc finger snap, vài nét tỏa và sparkle nhỏ rồi rút.
- **16.0–17.5** — Giữ mặt và outfit đủ lâu, thử push-in nhẹ nếu giữ rõ tay và mặt. Cho nhạc lên đỉnh trước khi chuyển ra cửa.

![S00A-04 — Tham chiếu fashion reveal và hero pose](../owner-review/opening-directors-cut/references/08-hero-moment.png)

##### `S00B` — Ready to Go

**Mốc tham chiếu 0:17.5–0:21 · Anticipation**

- **17.5–18.3** — Vào `MF-01` có sẵn. Giữ cử chỉ gần cửa và túi. Tiếng bước chân, tiếng túi nhẹ nếu khớp hình. Chỉ gợi bước tiến bằng nhịp cắt nếu pose gốc là tư thế đứng.
- **18.3–19.0** — Inset cổ tay ghi **5:55 PM**, nhạc hạ trước thoại. Kiểm crop thật; nếu đồng hồ gốc thiếu nét, giữ cổ tay và dùng overlay chữ/đồng hồ nhỏ.
- **19.0–21.0** — Trở về nụ cười và câu `T01a` **“Five fifty-five! Ready to go—”**. Gemma sáng giọng, tự tin. Canh ping để người xem cảm được câu bị ngắt giữa đà, với take gốc làm chuẩn.

![S00B — Wireframe master frame, inset đồng hồ và câu thoại](../owner-review/opening-directors-cut/references/09-ready-watch.png)

##### `S01` — The Ping

**Mốc tham chiếu 0:21–0:24 · Rhythm interruption**

- **21.0–21.2** — Giữ Gemma ở trái, cho panel điện thoại bật vào từ phải ở xung ping chính. Cắt hoặc rút BGM tại điểm ngắt. Chữ `PING!` nhỏ gần máy.
- **21.2–21.9** — Dẫn mắt bằng vài nét tỏa nhẹ quanh điện thoại rồi rút. Có thể giữ chút rung nếu nằm trong tiếng ping đã chọn. Giữ room tone. Gemma mới tò mò, hơi bất ngờ.
- **21.9–23.2** — Mở cỡ khung sang `MF-01B` Gemma nhìn điện thoại. `T01b` **“Huh? A text?”** sau xung ping. Nhìn được mắt và máy cùng lúc.
- **23.2–24.0** — Giữ thêm nét tò mò, không thoại. Tiếng gõ phím Cap có thể vào sớm khoảng 0.2 s trước cut nếu nghe rõ đổi không gian. Hard cut vào `S02` với `MF-02`.
- **Điểm diễn** — Gemma chỉ chuyển sang hụt hẫng sau khi lý do và lời dời hẹn đã rõ ở `S03`. Nhịp giữ sau “A text?” và nhịp “Oh… okay” là hai phản ứng khác nhau.

![S01 — Wireframe điện thoại chen vào bố cục và giật nhịp](../owner-review/opening-directors-cut/references/10-the-ping.png)

#### Cap dời hẹn và Gemma phản ứng

Hai đầu mục dưới đây lưu ghi chú nhịp gốc cho phần đồng hồ và ping. Khi ráp, `S00B` và `S01` ở trên đảm nhận hai nhịp này, mỗi take chỉ dùng một lần. Tiếp tục từ `S02` đến hết `S03`.

##### `S01a` · `B01` · Gemma sẵn sàng

- **Ý đồ** — Thiết lập điều cô mong chờ
- **Diễn xuất** — Tay nâng cổ tay, vai và nụ cười mở. Giữ năng lượng nhanh nhẹn của Gemma.
- **Hình nguồn và mode** — `MF-01` · A
- **Bố cục và điểm nhìn** — Khung rộng đủ tay, mặt và túi. Cổ tay dẫn mắt lên mặt.
- **Dựng và hiệu ứng** — Vào thẳng khung đã bố cục, giữ tĩnh lúc đọc giờ.
- **Thoại và điểm đồng bộ** — `T01a` “Five fifty-five! Ready to go—”
- **Âm thanh** — Bước chân `SFX-01` ngắn ở đầu, nhạc ấm `BGM-01` ra trước ping.
- **Khoảng giữ hình hoặc khoảng lặng** — Để chữ “go” dứt hoặc ngắt tự nhiên theo take.
- **Lý do chuyển cảnh** — Âm điện thoại cắt ngang đà của Gemma.

##### `S01b` · ping → Gemma nhìn máy

- **Ý đồ** — Chuyển sự chú ý từ kế hoạch sang tin nhắn
- **Diễn xuất** — `MF-01B` còn cười, dùng cho tò mò lúc vừa nhận tin.
- **Hình nguồn và mode** — `MF-01` → `MF-01B` · B
- **Bố cục và điểm nhìn** — Reveal inset ở vùng phải, giữ tay cầm máy **và** mắt Gemma. Khung cũ đứng yên làm nền.
- **Dựng và hiệu ứng** — `comic-panel: inset`; vào trên transient ping. Chốt vị trí trước thoại. Nếu inset làm nhỏ mặt hoặc che cử chỉ, cắt thẳng sang medium `MF-01B`.
- **Thoại và điểm đồng bộ** — `T01b` “Huh? A text?” sau xung ping chính.
- **Âm thanh** — `SFX-02` chỉ một lần, hạ đuôi trước giọng. Nhạc đã rút.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử chừa khoảng nghe **0.2–0.4 s** nếu take cho phép.
- **Lý do chuyển cảnh** — Chuyển từ thứ Gemma nhìn thấy sang nguyên nhân khán giả sắp biết.

##### `S02` · Cap và lỗi laptop

- **Ý đồ** — Cho thấy lỗi công việc trước khi Cap giải thích
- **Diễn xuất** — Vai co, tay lên trán, mắt ở laptop. Cap đang mắc việc, không lạnh nhạt.
- **Hình nguồn và mode** — `MF-02` · B
- **Bố cục và điểm nhìn** — Crop vừa giữ laptop đỏ và tay đang dở việc. Mở sang khung rộng thấy cả tư thế Cap nếu insert đủ nét.
- **Dựng và hiệu ứng** — Hai panel/cỡ cảnh kế tiếp, không push-in xuyên thoại. Màu đỏ đã có trong hình là điểm nhấn.
- **Thoại và điểm đồng bộ** — Để thấy lỗi trước khi vào “Hey Gemma…” (`T02`, Cap). Giữ laptop trong câu “something came up at work”.
- **Âm thanh** — Gõ phím `SFX-03` dẫn vào shot; rút khi lộ lỗi, trước CK-03.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.3–0.6 s** nhìn lỗi sau nhịp gõ cuối.
- **Lý do chuyển cảnh** — Từ rắc rối công việc sang việc Cap chủ động xin dời hẹn.

##### `S03a` · Cap đề nghị đổi lịch

- **Ý đồ** — Hiểu rằng Cap vẫn muốn gặp Gemma
- **Diễn xuất** — Cap mệt và áy náy; nét dịu đến từ giọng khi đưa ra giờ mới.
- **Hình nguồn và mode** — `MF-03B` · A
- **Bố cục và điểm nhìn** — Medium vừa đủ mắt, kính và điện thoại.
- **Dựng và hiệu ứng** — Cắt từ laptop sang điện thoại ở khoảng ngắt sau “at work”. Sau đó giữ khung.
- **Thoại và điểm đồng bộ** — Nửa sau `T02` “Can we take a rain check on tonight? Tomorrow at ten?”
- **Âm thanh** — Thoại nổi trên nền phòng rất mỏng. Không thêm chime vào lời đề nghị.
- **Khoảng giữ hình hoặc khoảng lặng** — Để câu hỏi lên giọng rồi rơi trọn trước phản ứng.
- **Lý do chuyển cảnh** — Chuyển quyền chú ý từ người đề nghị sang người vừa nhận tin.

##### `S03b` · Gemma “Oh…” → “works.”

- **Ý đồ** — Cảm được hụt hẫng rồi chấp nhận
- **Diễn xuất** — Mắt Gemma hạ xuống máy; không gán nụ cười ở `MF-01B` cho câu trả lời này. Khung `MF-03A` không có động tác gật, chuyển sắc thái bằng take.
- **Hình nguồn và mode** — `MF-03A` / `MF-03B` · B/A
- **Bố cục và điểm nhìn** — Thử split chéo tĩnh ngắn ở khoảng nghỉ sau “ten?”. Gemma vào ô trái, Cap giữ nhỏ ở phải; giữ mặt và máy ở cả hai. Đưa Gemma lên khung riêng trước “Oh”. Nếu split mất biểu cảm, dùng một cú cắt sang Gemma sớm hơn thoại.
- **Dựng và hiệu ứng** — `comic-panel: diagonal_split` rồi cut; giữ hình qua khoảng ngập ngừng sẵn trong `T03`. Lịch chỉ hiện sau “works” nếu người xem thử vẫn bỏ lỡ mốc hẹn mới.
- **Thoại và điểm đồng bộ** — `T03` Gemma “Oh... okay. Tomorrow at ten works.” Cap nghe, không cắt lại như thể anh đang nói.
- **Âm thanh** — Room tone rất thấp, hoặc giữ trống. Không BGM ở khoảng phản ứng.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.4–0.8 s** trước “Oh” và giữ thêm sau “works” đến khi câu trả lời lắng xuống. Nghe cả khoảng nghỉ trong take để tránh kéo dài hai lần.
- **Lý do chuyển cảnh** — Kết bản thử trong khung Gemma. Khi dựng phần sau, cùng mái tóc dẫn sang cú reveal bộ đồ ngủ.

#### Kế hoạch thực hiện opening

Các bước dưới đây lưu kế hoạch ban đầu và tiêu chí duyệt. Tình trạng bàn giao hiện tại xem ở [QC bản đã chốt](../owner-review/opening-directors-cut/QC.md).

##### 1. Khóa nối cảnh và dựng nhịp nháp

- Đặt bản mở rộng trong timeline thử riêng, ráp mạch từ `S00` qua `S03` với thoại gốc `T01a/T01b/T02/T03`. Đặt title card theo trình tự hiện hành khi thử nối vào tập. Ưu tiên làm rõ đường dây háo hức → bất ngờ → hụt hẫng → đồng ý hẹn lại.
- Canh mốc nhạc, ping, đoạn gõ dẫn sang Cap và nhịp thoại bằng waveform kết hợp nghe. Chia shot thoại và các khoảng nghỉ trước khi chốt tổng thời lượng. Dùng hình placeholder nội bộ để kiểm nhịp những shot còn thiếu artwork.

##### 2. Chốt hình tái sử dụng và chuẩn bị brief artwork thiếu

- **Có sẵn** — `MF-01` cho xem giờ, `MF-01B` cho Gemma nhìn máy, `MF-02` cho lỗi công việc, `MF-03A/B` cho phản ứng Gemma và lời dời hẹn Cap. Thử crop đồng hồ và điện thoại trước. Mã `VA-OPEN-07..10` trong nguồn là nhãn đề xuất, ánh xạ vào asset hiện hành. [Asset register v2](en/produce/VP-026_en/asset-register.md)
- **Ứng viên cần tìm hoặc bổ sung** — Cảnh phố, Gemma rời phòng tắm, trang ba ô thử đồ, trang phụ kiện 4–5 ô, trang gag nước hoa, pose trước gương và hero frame. Đây là nội dung tương ứng `VA-OPEN-01..06` trong brief nguồn. Kiểm kho ngày thứ Sáu và continuity trước khi quyết định khung nào cần bổ sung. Ánh xạ cách dùng theo khung hoàn chỉnh, trang truyện với vùng reveal, hoặc overlay tối thiểu khi cần timing.
- **Gói gen hình và hiệu ứng đồ họa** — Với asset còn thiếu sau khi thử ráp, chuẩn bị đường dẫn đích, ảnh canon, kích thước, nền hoặc alpha và prompt English để gen theo quy trình hình ảnh. Ví dụ, có thể gen nét mực, sparkle hoặc họa tiết panel dưới dạng overlay nếu kho hiện có chưa phù hợp. Ưu tiên gom các ô thành trang có gutter đủ rộng cho reveal. Khung chính giữ hoàn chỉnh; chỉ tách crop panel hoặc prop khi cần điều khiển độc lập. Đối chiếu [chỉ mục visual references](../../../Channel/visual-references/README.md) và [quy trình hình ảnh](../../../../../../.agents/rules/image-generation.md).

##### 3. Kiểm Vidkit và ráp panel test

- Đã thấy trong tài liệu Vidkit các key `comic-panel` với `inset`, `polygon`, `diagonal_split`; `comic-fx` với `directional_lines`, `radial_focus_lines`; `comic-sfx` cho chữ tượng thanh. Timeline có lớp overlay và mốc bám clip thoại. Cần chạy preview để xác minh thao tác reveal tích lũy, watch inset, ping mở khung và vị trí overlay qua cut với cấu hình episode thật.
- Khi thử xác nhận Vidkit thiếu tính năng cần cho một shot, ghi spec riêng để AI khác phát triển. Spec nêu shot, input tối thiểu, thao tác cần hỗ trợ, hành vi mong đợi theo thời gian, giới hạn tương thích và cách kiểm trên preview.
- Thử Outfit Chaos bằng ba layout tích lũy. Nếu reveal động xung đột với clip boundary, dùng ba trạng thái bố cục được cắt theo phách và giữ đúng vị trí các ô trước. Với ping, dùng inset và cut sang `MF-01B` nếu mở rộng panel không ra cỡ khung rõ. Với hero, dùng pose-to-pose bằng hard cut nếu chuyển động không đọc được.
- Kiểm từng khung ở đầu ra 16:9 và kích thước điện thoại. Xác nhận giấy/gutter, sau-trước đúng thứ tự, hướng mắt, đọc được 5:55 PM và `PING!`, mặt không bị viền hoặc chữ che. Giữ cue dễ gây xao nhãng ngoài khoảng phát âm cụm mục tiêu.

##### 4. Sound Design Pass

- **Nguồn đã thấy trong repo** — bước chân phòng, ping, bàn phím, âm phố/chợ, room tone, nhạc acoustic ấm của tập và các take thoại gốc. Thử nhạc acoustic làm nhịp nháp và âm phố làm nền ở mức thấp. Audition từng file trước khi chọn tiếng có tiết tấu và chất không gian phù hợp. [Danh mục âm thanh của tập](06b_AUDIO_DESIGN.md)
- **Cue cần đối chiếu trước khi ghi ID** — Chuông xe tùy chọn, cửa mở, bước chân nhanh, móc áo, vải lướt/đáp/sột soạt, tiếng túi, click kính, tap sao, tiếng son, khóa kéo, kéo dây, xịt nước hoa, tiếng cười Gemma, finger snap, comic pop, sparkle, nhấn nhạc và rung điện thoại. BGM indie-pop là chất nhạc mục tiêu. Chọn cue từ nguồn đủ quyền sử dụng hoặc lập yêu cầu cho cue quan trọng còn thiếu sau khi nghe bản nháp. Ưu tiên có hai nhịp xịt phân biệt được và xung ping rõ trước thoại. Không chồng pop, snap và nhạc nhấn nếu một âm đã đủ.
- **Mix** — Nhạc đặt đà khi chuẩn bị, dừng ở gag, trở lại cho hero, hạ dưới `T01a`, cắt ở ping. Room tone lấp chỗ nghỉ khi phù hợp. Tiếng bàn phím đổi điểm nghe sang Cap, rút trước cụm thoại. Giữ thoại dễ nghe bằng loa điện thoại. Ghi nguồn, timecode và mức âm sau khi ráp.

##### 5. Trình bản nghe nhìn để duyệt hướng

- Xuất bản thử opening có audio, từ phố chiều đến hết Gemma xác nhận hẹn lại, để kiểm được cả cú ngắt và hệ quả cảm xúc. Giữ v2 làm mốc so sánh. Gửi kèm thời lượng đo từ bản dựng, các khung chính và cue còn dùng tạm.
- **Đạt khi** — Gemma có cá tính qua lựa chọn và cử chỉ; người xem đọc kịp từng ô trên điện thoại; gag có nhịp và khoảng ngắt; hero có thời gian thưởng thức; ping nghe và thấy cùng một sự kiện; dẫn sang Cap tạo tò mò và giải thích rõ vì sao phải dời hẹn; biểu cảm Gemma khớp điều cô biết ở từng thời điểm. Giữ đúng nhận diện nhân vật, outfit và độ rõ thoại.
- Sau khi Owner duyệt video, mới đồng bộ các mốc đã xác nhận vào storyboard, audio design và timeline chính, áp dụng hướng cho `S04–S09` và ghi bản đã duyệt làm tham chiếu sản xuất cho AMN-15.

### 5.2. Storyboard đạo diễn — phần truyện `S04–S09`

**General.** Lỡ hẹn lần đầu khiến Gemma phải tìm niềm vui một mình. Lỡ kế hoạch lần hai tạo cơ hội để hai người chọn cùng nhau. Cảnh cuối cần thấy Gemma tự buông kế hoạch bằng hành động trước khi nghe cô dùng lại câu của Cap. Giữ trục không gian, viền giấy của Story Experience và thoại theo [05_SCRIPT.md](en/05_SCRIPT.md). Các nhịp giữ là mốc thử bằng animatic và take thực tế. [Cue âm thanh theo mã cut](06b_AUDIO_DESIGN.md#32-cue-theo-cut--s04s09)

#### `S04a` · `B03` · Căn hộ sau cuộc gọi
- **Diễn xuất và góc máy.** Wide tĩnh từ trong phòng, cửa sổ bên trái, Gemma vẫn diện đồ đi chơi đứng bên phải. Tay cô hạ điện thoại, vai xẹp nhẹ. Ánh cửa sổ phản lại trên áo còn nguyên.
- **Nhịp hình–âm.** Cho câu “works” lắng qua vài nhịp mưa. Cắt khi Gemma nhìn về phía sofa. Mưa chỉ xuất hiện sau khi cuộc dời hẹn đã rõ.
- **Artwork.** Một khung toàn cảnh Gemma đứng với điện thoại đã hạ và ánh đèn phòng tối dần. Cần đọc được tư thế hụt hẫng.

#### `S04b` · `B03` · Đổi tối thứ Sáu bằng một cut
- **Diễn xuất và góc máy.** Match cut từ Gemma đứng khép vai sang Gemma cuộn chân trên sofa trong đồ ngủ, vẫn giữ búi tóc. Giữ đầu và búi tóc gần cùng điểm trên màn hình để mắt nhận ra thay đổi trang phục và trạng thái.
- **Nhịp hình–âm.** Mưa nối xuyên cut. Giữ hình đủ để đọc đồ ngủ và bát mì, rồi chuyển điểm nhìn lên mặt khi ánh TV đổi.
- **Artwork.** Hai cỡ hình tương ứng với cặp pose trước/sau. Khung sofa cần có bát mì, túi đồ đi chơi đã đặt xuống và ánh TV có nguồn rõ.

#### `S04c` · `B03` · Gemma thật sự thấy vui
- **Diễn xuất và góc máy.** Cận vừa từ phía TV. Mắt Gemma còn dõi màn hình, cô bật cười nhẹ, rồi thả vai dựa sâu vào ghế.
- **Nhịp hình–âm.** Thử hai trạng thái ở nhịp cười. Mưa và room tone thấp dưới `T04` “Honestly? Not bad at all.” Giữ nét thư thái sau câu trước khi sang sáng.
- **Artwork.** Pose bật cười và pose đã thả lỏng theo cùng trục, giữ ánh phản chiếu TV trên mặt.

#### `S05a` · `B04` · Hẹn lại là hẹn thật
- **Diễn xuất và góc máy.** Mặt tiền café buổi sáng, đặt Gemma tiến về cửa. Vào trong bằng cùng hướng chuyển động. Establishing đọc được địa điểm và sự tương phản với đêm mưa.
- **Nhịp hình–âm.** Ambience quán dẫn vào trước cut trong nhà, nhường câu “Morning!”.
- **Artwork.** Wide mặt tiền và bố cục trong nhà nối được hướng vào bàn.

#### `S05b` · `B04` · Cap nhận trách nhiệm
- **Diễn xuất và góc máy.** Two-shot qua bàn. Cap hơi nghiêng tới, bàn tay còn chạm đĩa tách khi nói “Sorry again about last night.” Gemma đón mắt anh một nhịp, chưa cười thành tiếng.
- **Nhịp hình–âm.** Vào trên “Morning!” của `T05`. Tiếng tách nhẹ chỉ đặt trước lời xin lỗi. Chuyển sau câu hỏi khi Gemma sắp đáp.
- **Artwork.** Two-shot diễn xuất riêng cho lời xin lỗi, trục mắt và vị trí tách xác định để nối các cut sau.

#### `S05c` · `B04` · Câu trả lời làm Cap bất ngờ
- **Diễn xuất và góc máy.** Cận vừa Gemma từ phía vai Cap. Nét cười nảy lên trên “pajamas”, rồi dịu ấm khi nói “It was pretty chill.” Có thể thoáng thấy panel hồi tưởng sofa ở khoảng ngắt nếu hình không giành điểm nhìn với mặt cô.
- **Nhịp hình–âm.** Giữ hình ổn định ở “ended up” và “pretty chill” của `T06`. Ambience quán xuyên cảnh, hồi tưởng không đưa tiếng mưa lên cạnh thoại.
- **Artwork.** Reverse Gemma có hai trạng thái phù hợp cùng eyeline. Panel sofa nếu dùng phải đọc được ngay.

#### `S05d` · `B04` · Cap nhẹ nhõm
- **Diễn xuất và góc máy.** Reverse Cap nhìn cùng trục. Trán giãn, bờ vai hạ, khóe miệng nhích nhẹ. Rồi mép lịch của Gemma trượt vào mép khung để đổi nhịp.
- **Nhịp hình–âm.** Giữ sau `T06` trong một khoảng im ngắn, tiếng giấy dẫn sang `S06a`.
- **Artwork.** Cận Cap nhẹ nhõm và mép tờ lịch đủ lớp để xuất hiện đúng nhịp.

#### `S06a` · `B05` · Gemma trình bày như đã sắp xếp xong
- **Diễn xuất và góc máy.** Two-shot lệch về Gemma. Cô nghiêng tới, mở lịch ra giữa bàn và chỉ vào triển lãm. Cap tạm đặt tách xuống để theo dõi.
- **Nhịp hình–âm.** `T07` khởi động khi lịch chạm bàn. Tiếng giấy ở xung đặt xuống, rút nền để nghe giọng Gemma.
- **Artwork.** Pose mở lịch với tay và trang nhìn rõ, matching trục quán.

#### `S06b` · `B05` · Lịch dày đến mức thành miếng hài
- **Diễn xuất và góc máy.** Insert từ phía Cap. Ngón Gemma lần quá nhanh từ triển lãm qua ăn trưa đến hiệu sách. Lịch là đạo cụ, ưu tiên phân vùng và nét đánh dấu dễ đọc hơn chữ nhỏ.
- **Nhịp hình–âm.** Hai hoặc ba trạng thái tay khớp các mục trong `T07`. Cắt dứt ở “bookshop—” để sang phản ứng.
- **Artwork.** Trang lịch theo phối cảnh bàn, tay chỉ ở ba điểm, tay/cổ tay nối được khi cắt.

#### `S06c` · `B05` · Deadpan
- **Diễn xuất và góc máy.** Cận Cap ở ngang mắt. Anh nhìn từ cuối tờ lịch lên Gemma, nét mặt gần như không đổi. Giữ hai trạng thái mắt để miếng hài đến từ thời điểm ngước lên.
- **Nhịp hình–âm.** Thử khoảng 1,0 s giữa hai take sau khi trừ khoảng trống sẵn. Giữ room tone; cho `T08` “Gemma…” tự phá im. Giữ ổn định qua “Let's just play it by ear.”
- **Artwork.** Cặp cận cùng nền và vị trí đầu, một nhìn lịch, một nhìn Gemma. Hai pose dựng bằng cut.

#### `S06d` · `B05` · Gemma vẫn muốn đi xem triển lãm
- **Diễn xuất và góc máy.** Reverse Gemma cười chịu thua, thu tờ lịch về nhưng chạm lại vào ô triển lãm. Điểm chạm nối sang bảng gallery.
- **Nhịp hình–âm.** `T09` từ “Okay, fair” đến “the art exhibit first!”; chờ chữ “first” rơi rồi hard cut.
- **Artwork.** Biểu cảm cười nhượng bộ, tay kéo lịch và ngón chạm đúng ô đã thiết lập.

#### `S07a` · `B06` · Đà đi dừng trước cửa
- **Diễn xuất và góc máy.** Wide ba phần tư từ vỉa hè. Gemma đi trước rồi dừng gấp nửa bước, Cap chậm lại phía sau. Khung cho thấy cửa khóa và hướng phố đối diện để chuẩn bị cho reveal chợ.
- **Nhịp hình–âm.** Hai pose đến sát cửa và dừng. Bước chân ngừng ở điểm cô đọc biển; giữ âm phố.
- **Artwork.** Wide chung nhất quán, pose đến/dừng, sơ đồ vị trí cửa và chợ dùng xuyên `S07–S08`.

#### `S07b` · `B06` · Người xem hiểu trước lời thoại
- **Diễn xuất và góc máy.** Insert theo điểm nhìn Gemma thấy biển đóng trên cửa. Cắt nhanh về cận Gemma rơi ánh mắt từ biển xuống điện thoại mở lịch; trán nhíu, vai xệ.
- **Nhịp hình–âm.** Để người xem đọc biển rồi nghe `T10` “Wait... it's closed?”. Giữ ánh nhìn xuống qua “My whole list…”. Nhạc đứng ngoài nhịp hụt hẫng.
- **Artwork.** Insert biển rõ, cận Gemma hụt hẫng với điện thoại và trục mắt đi xuống. Chữ biển là lớp phối cảnh có kiểm soát.

#### `S07c` · `B06` · Cap nhìn sang một khả năng khác
- **Diễn xuất và góc máy.** Medium Cap từ cạnh Gemma. Anh nhìn cô trước, nghe cô dứt, rồi mắt dịch qua bên kia đường. Vẻ tò mò tăng lên trước khi giọng tươi lại.
- **Nhịp hình–âm.** Giữ khoảng trống sau `T10`. Cho chi tiết âm chợ rất nhẹ lọt vào khi Cap nhìn sang. `T11` bắt đầu trên Cap.
- **Artwork.** Hai pose nghe và phát hiện của Cap, cùng mốc đầu và hướng nhìn ăn với khung rộng phố.

#### `S08a` · `B06` · Reveal chợ theo eyeline
- **Diễn xuất và góc máy.** Reverse wide qua vai từ phía gallery. Mép vai/cửa ở tiền cảnh, vỉa hè và đường ở giữa, chợ sáng hơn ở phía đối diện, mảng poster đọc được từ xa.
- **Nhịp hình–âm.** Cắt theo “look across the street”. Mở ambience chợ trên reveal, nhường phần còn lại của `T11`. Cho khán giả nhìn đủ trục đường trước khi nhảy sang bên kia.
- **Artwork.** Góc nhìn qua đường riêng, các lớp tiền/trung/hậu cảnh chỉ tách nếu thử chuyển điểm nhìn cần parallax.

#### `S08b` · `B06` · Bước vào chợ và đổi vai
- **Diễn xuất và góc máy.** Vào medium ở giữa sạp. Cap chạm thử một món thủ công rồi phản ứng bằng nét vui kín đáo; Gemma bắt gặp poster, nghiêng người gọi anh nhìn. Họ đã cùng tò mò thay vì chỉ đi theo lịch của cô.
- **Nhịp hình–âm.** Giữ nhịp hành động nhỏ và để âm chạm vật nếu khớp hình. Dùng panel chi tiết tĩnh ngắn ở khoảng nghỉ, trả điểm nhìn về Gemma khi `T12` bắt đầu.
- **Artwork.** Frame Cap đang thử món thủ công, insert tay/chất liệu và frame Gemma chỉ poster, giữ nối vị trí trong sạp.

#### `S08c` · `B06` · Từ tình cờ thấy đến muốn mang về
- **Diễn xuất và góc máy.** Insert poster cô chỉ, rồi two-shot Gemma đã cầm bản in, quay mặt về Cap để chia niềm vui. Tranh/bao bọc phải nhận ra là cùng một món.
- **Nhịp hình–âm.** Insert đi sau “Look at those posters”. Về two-shot trước “ended up finding something even better”, giữ ổn định qua cụm và nán lại trên phản ứng Cap.
- **Artwork.** Insert poster và two-shot khớp print, vị trí tay và mắt. Chốt hình dạng cuộn mang ra khỏi chợ cho cảnh kế.

#### `S09a` · `B07` · Câu hỏi gọi lại tờ lịch
- **Diễn xuất và góc máy.** Two-shot dọc vỉa hè rời sạp. Gemma giữ cuộn poster ở một tay, tay kia còn điện thoại. Cap liếc sang với nét nửa đùa.
- **Nhịp hình–âm.** `T13` trên two-shot. Phố thoáng dần khi ra khỏi chợ. Cắt vào tay Gemma sau chữ “schedule”.
- **Artwork.** Khung đi phố có cuộn poster, điện thoại, mắt Cap hướng Gemma và khoảng bước tự nhiên.

#### `S09b` · `B07` · Gemma tự cất lịch
- **Diễn xuất và góc máy.** Insert từ khuỷu tới túi. Gemma liếc lịch, khóa màn hình và cất điện thoại. Poster vẫn nằm ở tay kia. Hai trạng thái phải thấy rõ điện thoại đi từ tay vào túi.
- **Nhịp hình–âm.** Đặt giữa `T13` và `T14`. Foley vải/túi chỉ một điểm gọn ở tiếp xúc. Giữ đủ lâu để người xem hiểu lựa chọn trước câu giải thích.
- **Artwork.** Pose điện thoại còn trong tay và pose qua miệng túi, lớp che tay/túi nếu chuyển tiếp cần thấy vật đi vào.

#### `S09c` · `B07` · Gemma nói lại câu của Cap
- **Diễn xuất và góc máy.** Medium two-shot ngang mắt. Gemma nhấc mắt khỏi túi, nhìn Cap rồi nói một cách tự nhiên. Giữ Cap nghe; cuối câu khóe miệng anh mới nhích.
- **Nhịp hình–âm.** `T14` “No schedule. Let's play it by ear.” trên hình ổn định; sau đó `T15` “Now we're talking.” để tiếng cười trong take dẫn cảm xúc.
- **Artwork.** Two-shot sau hành động với tay trống và cuộn poster còn nguyên. Trạng thái phản ứng của Cap tách thành khung nếu đó là điểm rơi của take.

#### `S09d` · `B07` · Kết câu chuyện rồi mới mở sổ
- **Diễn xuất và góc máy.** Wide từ sau lưng hai người đi tiếp, khoảng phố phía trước rộng. Họ cùng hướng đi, Gemma vẫn ôm cuộn poster.
- **Nhịp hình–âm.** Chờ `T15` và tiếng cười lắng mới cắt. Giữ khoảng 0,7–1,0 s để cảm giác nhẹ nhõm đọng lại. Âm phố lùi theo khi sang Notebook.
- **Artwork.** Wide kết có silhouette, continuity trang phục và cuộn poster, giữ chiều đi.

### 5.3. Nhịp riêng của từng phần

- **Story Experience (`S01–S09`)** đổi bố cục khi đổi điểm nhìn, phát hiện hay tâm trạng. Mỗi lần nhìn sang ô mới có tác nhân trong hình, thoại hoặc tiếng động.
- **Learning Notebook (`TPL-02`)** giữ trang scrapbook ổn định. Cho người xem đọc cụm và nghĩa trước khi bổ sung ngữ cảnh hoặc ghi chú. Khi kiểm timeline, dành thời gian đọc theo độ dài thẻ và câu mẫu thực tế.
- **Passive Listening (`PL-01`)** giữ bố cục café ổn định. Sprite theo người nói, người nghe và eye-line. Chia câu theo audio, làm nổi cụm khi giúp hiểu nghĩa. Giữ mặt người nghe đủ sáng để đọc phản ứng.
- **Your Turn (`S10 / TPL-05`)** lấy mốc câu hỏi dứt → 7.0 s để tự đáp → hiện đáp mẫu hai dòng đồng thời với voice. Trong v2, plate hold là **6.8 s**, còn khoảng từ hết voice câu hỏi (`183.567`) đến voice đáp (`190.567`) là **7.0 s**. Kiểm lại bằng hai mốc riêng ở bản ráp tiếp theo.

---

## 6. Đối chiếu artwork và năng lực dựng

### 6.1. Review toàn tập theo trải nghiệm người xem

- **Cold Open và Episode Opening.** Opening đã duyệt có đường dây chuẩn bị → gián đoạn → phản ứng. Bảo vệ khoảng im sau nước hoa, nụ cười ở gương và cú đổi nhịp ở ping. Khi tích hợp tập, kiểm title không chen giữa ping và phản ứng hoặc lặp lại hook. Giữ nhịp cảm xúc ở cuối cuộc gọi để nối `S04a`. [Bản opening đã chốt](../owner-review/opening-directors-cut/QC.md)
- **Story Experience và Contextual Discovery.** Chỗ yếu của bản trước là thoại phải gánh thay cho hành động, rõ nhất ở gallery và lúc cất lịch. §5.2 dựng lại một chuỗi có nguyên nhân, phản ứng và thay đổi lựa chọn bằng hình. Cụm mục tiêu nằm ở lúc mắt đã ổn định trên diễn xuất.
- **Learning Notes.** Chờ dư âm hai người đi tiếp rồi mới mở sổ. Dùng đúng pose hoặc đạo cụ làm người xem nhớ khoảnh khắc, rồi mới hiện phrase và nghĩa; nếu khung cũ thiếu đúng thông tin, chuẩn bị minh họa riêng cho thẻ.
- **Listen Again.** Lượt đầu giữ vùng nhìn ổn định để nghe. Lượt có transcript đổi theo câu và người nói; đối chiếu đoạn mới theo take thực tế, giữ khác biệt rõ với nhịp Story Experience.
- **Comic Recall.** Chọn crop/frame gợi lại nguyên nhân hay lựa chọn, kiểm ảnh câu hỏi chưa vô tình tiết lộ đáp. Khi đã có artwork mới, kiểm lại các mốc sofa, phản ứng tại café và động tác cất máy.
- **Your Turn.** Giữ POV và eyeline hướng người học, tách rõ câu hỏi, khoảng tự đáp và reveal. Dùng nhịp đã định ở §5.3 làm mốc kiểm. Lời đáp của người học nằm trên giấy, với nhãn và hai dòng giữ thành một cụm.
- **Episode Summary.** Kiểm năm learning target trên điện thoại và liên hệ hình minh họa với trải nghiệm tương ứng. Tránh chuyển panel kiểu montage khi người học đang đọc cụm và nghĩa.
- **Closure và End Screen.** Cho cảnh truyện khép lại trước khi sang CTA. Giữ lời chào ấm, bìa booklet đọc được, kiểm vùng dành cho end screen trên đúng bản xuất.

### 6.2. Quyết định artwork sau khi đạo diễn

`A` dùng artwork hoàn chỉnh; `B` dùng artwork hoàn chỉnh với overlay theo cue; `C` tách các thành phần phải điều khiển độc lập. Các mã cut ở §5.2 định nghĩa bộ hình và pose phải có. Kết luận dưới đây đối chiếu hình hiện có theo từng nhiệm vụ kể chuyện. Đây là yêu cầu artwork, chưa phải file được sản xuất hoặc xác nhận.

- **S04 · A/B.** `MF-04/04B` cho thấy mưa, sofa và Gemma đã cười, dùng làm tham chiếu không gian và đồ ngủ. Đặt mới khung sau cuộc gọi, cặp bố cục match cut và cặp trạng thái cận cười/thả lỏng. Nếu tách ánh TV, nó là overlay B trên tranh hoàn chỉnh.
- **S05 · A, C ở mép giấy hoặc inset.** `MF-05A` đáp ứng nhiệm vụ mặt tiền; kiểm hướng bước khi ráp. `MF-05` giữ trục bàn và vật dụng dùng làm ref. Đặt mới two-shot Cap xin lỗi, reverse Gemma chuyển từ vui sang thư thái và reverse Cap nhẹ nhõm. Cần mép lịch rời nếu dùng cue giấy qua nền.
- **S06 · A.** `MF-06` là ref look và continuity, biểu cảm có sẵn chỉ gợi một trạng thái. Đặt mới pose mở lịch, chuỗi insert ngón tay, cặp mắt Cap, pose Gemma thu lịch và chạm ô triển lãm. Trang lịch có thể là B nếu cần thay chữ theo phối cảnh.
- **S07 · A/B.** `MF-07` cho vị trí và vật liệu mặt tiền. Với thiết kế mới, cần wide tới/dừng, insert biển, Gemma chuyển mắt xuống điện thoại và Cap chuyển từ nghe sang nhìn chợ. Chữ biển dựng B để đúng chính tả và đọc được.
- **S08 · A, C nếu parallax qua đường được chọn.** `MF-08A/B` có tư thế chỉ poster và kép chia sẻ niềm vui, giữ nếu khớp eyeline/print với shot liền kề. Đặt mới reverse qua đường, Cap thử món thủ công và insert tương ứng, insert poster nếu kích thước nguồn hiện tại không đọc được. Khi thay khung print, giữ cùng thiết kế và bao bì từ quầy sang phố.
- **S09 · A, C nếu dùng che khuất động.** `MF-09` dùng làm ref đường phố và trang phục. Đặt mới two-shot với điện thoại và cuộn poster, hai trạng thái tay/túi, two-shot sau khi cất máy và wide kết từ sau. Tách lớp tay, điện thoại và miệng túi khi cảnh thử cần chuyển động xuyên lớp che.

### 6.3. Khả năng dựng và cách kiểm

- **Có sẵn.** Hard cut, hold và cặp pose dựng trực tiếp cho match cut `S04b`, deadpan `S06c`, mắt Cap `S07c`. Inset/polygon và chuyển split được triển khai trong [comic_factories.py](../../../../../../tools/vidkit/vidkit/project/impl/comic_factories.py). Dùng cho panel hồi tưởng hoặc chi tiết khi test cho thấy điểm nhìn rõ. Cue thoại, ambience và SFX bám mã cut trong [audio design](06b_AUDIO_DESIGN.md).
- **Gap có điều kiện · S09b.** Nếu animatic cần thấy điện thoại đi mượt dưới tay và qua miệng túi trong một cut, [MaskedLayer](../../../../../../tools/vidkit/vidkit/scene/impl/masked_layer.py) dùng ảnh mask hoặc hộp tĩnh; [intent_wiring](../../../../../../tools/vidkit/vidkit/project/impl/intent_wiring.py) dựng mask từ cấu hình hộp/subject. Chưa thấy hook mask theo pose tay trong đường này. Thử hai hoặc ba pose vẽ rõ tay/điện thoại/miệng túi trước. Nếu cú cất vẫn khó đọc hoặc mất nhịp, dùng compositing clip alpha với lớp miệng túi ở trên hoặc đặc tả mask theo từng trạng thái: pose, matte, cue, trật tự lớp; kiểm đầu–giữa–cuối ở 16:9 và điện thoại. Tiêu chí là người xem thấy điện thoại thực sự vào túi trước `T14`.
- **Animatic.** Ráp §5.2 bằng hình phác và thoại thật, ghi điểm người xem nhận ra chuyện gì vừa đổi. Xem nối `S06c–S08b` để kiểm nhịp deadpan, biển và trục đường; xem `S09a–d` để bảo đảm lựa chọn của Gemma đọc được bằng hình. Chốt timing theo kết quả xem, sau đó kiểm crop, eyeline, continuity và split-attention trên bản xuất có tiếng.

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
| `VQ-09` | Performance & comedy: vai trò khác nhau của Gemma/Cap, deadpan có khoảng thở, discovery có tiến triển. | Rough cut có voice/SFX, không chỉ ảnh đẹp. |
| `VQ-10` | Transfer: POV rõ, 7s phản hồi sau câu hỏi, đáp án xuất hiện sau; không thêm giọng thứ ba trái scope. | Audio/timeline thử, review 05. |
| `VQ-11` | Production feasibility: artwork và cách dựng thực hiện đủ diễn xuất theo CH-7, không skeletal. | Đối chiếu từng cut với artwork và animatic có tiếng; dự toán để bố trí nguồn lực. |
| `VQ-12` | Kỹ thuật & license: component/preset tồn tại hoặc có fallback đã duyệt; VA-04 CC0 được xác minh. | Repo/API check, source/license record theo quy trình hiện hành. |

**Trạng thái cập nhật (2026-12-06):** Đã đối chiếu shot, ảnh nguồn, thoại và cửa sổ clip v2. Bản dựng v2 `fca566125e24` và đợt Round 2 PASS là hồ sơ kiểm kỹ thuật lịch sử. Owner yêu cầu sửa hướng đạo diễn trước khi nghiệm thu trải nghiệm xem.

**Bằng chứng cần trình Owner:** Opening có hồ sơ duyệt riêng. Với bản sửa S04–S09, cần animatic có thoại/SFX thật và bảng đối chiếu artwork theo cut, sau đó kiểm MP4 trên điện thoại. QG-6 và Human Gate của bản ráp lại còn mở.

---

## 8. Revision Notes — v2.0 → v2.1

| Nội dung | Thay đổi |
|---|---|
| Generation plan | 10 ảnh cứng → 11 output mục tiêu, tách MF-03A/B; cho phép bỏ/ thêm có lý do. |
| Master frame | Phân biệt `NEUTRAL`, `COMIC_PAGE` và `Screen State`. |
| S03 | Hai ảnh riêng, split và lịch do editor; không mưa trong lúc xin dời lịch. |
| S04 | Page chéo có dụng ý, không áp split lần hai; dùng contrast đồ đi chơi/đồ ngủ. |
| S05/06 | Khóa continuity café, chỉ tái sử dụng khi không cần pose khác. |
| S07 | Biển trống trong ảnh, chữ vector và reveal theo nhịp. |
| S08 | Montage khám phá có tiến triển, không kéo pan một frame suốt 30s. |
| S09 | Giữ print/outfit, thấy hành động cất điện thoại và callback. |
| S10 | Viewer POV, 7s free response, đáp mẫu sau khoảng chờ, giọng theo 05. |
| QA | Thêm ref lock, crop test, assembly test và điều kiện tạo asset bổ sung. |
| Gate | Đề xuất REVIEW REQUIRED / READY FOR VISUAL SPIKE; trạng thái chính thức do quy trình repo xác nhận. |

**v2.5:** §3 giữ timeline v2 làm mốc kiểm, §5 thay bảng screen-state bằng beat sheet và §6 chuyển sang dựng thử từ artwork có sẵn.

**v2.6:** Thiết kế lại S04–S09 theo thứ tự CH-7. Yêu cầu diễn xuất đi trước quyết định artwork và cách dựng.
