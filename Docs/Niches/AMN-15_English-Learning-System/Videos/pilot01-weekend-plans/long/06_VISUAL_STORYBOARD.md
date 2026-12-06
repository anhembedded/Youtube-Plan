# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 30 fps` · `vidkit.timeline` + `vidkit.comic` + `Presentation CLI` (`TPL-01..08`, `PL-01`, `BK-01..06`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-06`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.5` · `UPSTREAM_VERSIONS: 04 v1.3, 05 v2.2, Channel CH-7/CH-8 (D-214), episode-learning.json`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Storyboard sửa theo Owner Correction. Pilot 01 v2 giữ làm bản đối chiếu kỹ thuật. Chờ duyệt bản thử đạo diễn có audio trước khi áp dụng cho phần truyện còn lại.
- **Phạm vi:** Director’s Beat Sheet `S01–S09`, Sound Design Pass và bản thử `S01–S03`. Dùng ảnh, thoại và SFX hiện có. Thời lượng bản thử do nhịp diễn quyết định.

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

**Ngân sách mục tiêu:** 11 ảnh nguồn chính (`MF-01`, `MF-02`, `MF-03A/B`, `MF-04..MF-10`), trong đó có thể có trang truyện nhiều panel. Khoảng 10–12 ảnh nguồn là mục tiêu chi phí thử nghiệm, không phải giới hạn cứng. Chỉ thêm ảnh khi thiếu một thông tin, hành động, phản ứng hoặc thay đổi trạng thái cần thiết; không thêm chỉ để màn hình luôn chuyển động.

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
- Tên component dưới đây kế thừa bản 06 v2.0; cần xác nhận API/preset thực tế của `vidkit.comic` trước khi triển khai. Nếu chưa hỗ trợ, dùng cut, hold, crop hoặc overlay tương đương hiện có; không tự mở thêm framework.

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

- **Trải nghiệm người xem** — Kể một chuyện nhỏ về hai người học cách xoay xở khi kế hoạch thay đổi. Tối thứ Sáu, Gemma đang háo hức thì hụt hẫng vì lỡ hẹn. Cap áy náy và chủ động đề nghị giờ khác. Sáng thứ Bảy, lúc gallery đóng cửa, cả hai đã sẵn sàng thử một điều ngoài dự tính.
- **Diễn xuất và điểm nhìn** — Chọn khung theo điều nhân vật vừa biết hoặc đang chờ người kia trả lời. Gemma biểu lộ cảm xúc nhanh, Cap điềm hơn và thường phản ứng bằng ánh mắt hoặc giọng. Giữ mắt và đạo cụ trong khung khi chúng giải thích phản ứng. Trong cuộc gọi, hướng nhìn của cả hai về điện thoại đủ để nối hai không gian.
- **Ngôn ngữ comic** — Dùng khung rộng khi cần thiết lập quan hệ hoặc không gian. Cắt gần vào tay, mắt hay vật thể khi chi tiết đó đổi cách người xem hiểu cảnh. Inset dùng khi sự chú ý bị kéo sang một chi tiết mới. Split dùng khi cần đọc hai phản ứng cùng lúc. Giữ khung sau khi bố cục đã làm rõ điều người xem cần thấy.
- **Nhịp và âm thanh** — Lấy thoại thật làm mốc, rồi chừa chỗ để nghe tiếng động, đọc phản ứng và hiểu chuyển cảnh. Bước chân, ping và tiếng gõ dừng giúp kể chuyện ngay cả trước khi nhân vật lên tiếng. Để thoại nổi ở lời xin lỗi, câu dời hẹn và câu đáp. Thử khoảng lặng trên bản ráp có tiếng. Độ dài opening theo nhịp diễn.
- **Mức độ trình bày theo phần** — Trong Story Experience, hình và tiếng phối hợp để dẫn điểm nhìn. Learning Notebook cho người xem đủ thời gian đọc cụm và nghĩa. Passive Listening giữ bố cục ổn định và dùng diễn xuất để phân biệt người nói với người nghe. Xem §5.3 khi ráp ba phần.
- **Ảnh nguồn và cổng duyệt** — Ưu tiên master frame có sẵn. Kiểm crop và panel trên màn hình điện thoại, nơi nét mắt và chi tiết như máy hoặc biển dễ mất nhất. Dựng video có tiếng cho `S01–S03` trước để Owner duyệt hướng. `S04–S09` là hướng dự kiến để áp dụng sau lần duyệt đó.

Bản mở rộng phần Gemma do Owner đề xuất có shot, ảnh tham chiếu và kế hoạch riêng trong [Opening Director’s Cut — Gemma’s Friday Evening](06a_OPENING_DIRECTORS_CUT_BRIEF.md).

[Chỉ đạo chuyển động và audit Vidkit theo shot](../owner-review/opening-directors-cut/motion-direction.md) áp dụng cho bản thử 45.385 s. Mục “Nâng cấp bản sản xuất sau B” ghi các lớp hạt, ánh sáng cục bộ, comic FX, camera và SFX đã đưa vào timeline. Các mốc kể dưới đây giữ làm tài liệu dựng gốc.

### 5.1. Opening Director’s Cut — `S01–S03`

Dựng từ lúc Gemma chuẩn bị đi cho đến khi cô xác nhận giờ hẹn mới và nét mặt đã kịp dịu lại. Nhịp thoại và phản ứng quyết định độ dài. Các khoảng dưới đây là mốc thử khi dựng. Dùng waveform và nghe take thật trước khi chốt từng điểm cắt. Âm thanh chi tiết nằm trong [06b_AUDIO_DESIGN.md](06b_AUDIO_DESIGN.md) §3.

#### `S01a` · `B01` · Gemma sẵn sàng

- **Ý đồ** — Thiết lập điều cô mong chờ
- **Diễn xuất** — Tay nâng cổ tay, vai và nụ cười mở. Giữ năng lượng nhanh nhẹn của Gemma.
- **Hình nguồn và mode** — `MF-01` · A
- **Bố cục và điểm nhìn** — Khung rộng đủ tay, mặt và túi. Cổ tay dẫn mắt lên mặt.
- **Dựng và hiệu ứng** — Vào thẳng khung đã bố cục, giữ tĩnh lúc đọc giờ.
- **Thoại và điểm đồng bộ** — `T01a` “Five fifty-five! Ready to go—”
- **Âm thanh** — Bước chân `SFX-01` ngắn ở đầu, nhạc ấm `BGM-01` ra trước ping.
- **Khoảng giữ hình hoặc khoảng lặng** — Để chữ “go” dứt hoặc ngắt tự nhiên theo take.
- **Lý do chuyển cảnh** — Âm điện thoại cắt ngang đà của Gemma.

#### `S01b` · ping → Gemma nhìn máy

- **Ý đồ** — Chuyển sự chú ý từ kế hoạch sang tin nhắn
- **Diễn xuất** — `MF-01B` còn cười, dùng cho tò mò lúc vừa nhận tin.
- **Hình nguồn và mode** — `MF-01` → `MF-01B` · B
- **Bố cục và điểm nhìn** — Reveal inset ở vùng phải, giữ tay cầm máy **và** mắt Gemma. Khung cũ đứng yên làm nền.
- **Dựng và hiệu ứng** — `comic-panel: inset`; vào trên transient ping. Chốt vị trí trước thoại. Nếu inset làm nhỏ mặt hoặc che cử chỉ, cắt thẳng sang medium `MF-01B`.
- **Thoại và điểm đồng bộ** — `T01b` “Huh? A text?” sau xung ping chính.
- **Âm thanh** — `SFX-02` chỉ một lần, hạ đuôi trước giọng. Nhạc đã rút.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử chừa khoảng nghe **0.2–0.4 s** nếu take cho phép.
- **Lý do chuyển cảnh** — Chuyển từ thứ Gemma nhìn thấy sang nguyên nhân khán giả sắp biết.

#### `S02` · Cap và lỗi laptop

- **Ý đồ** — Cho thấy lỗi công việc trước khi Cap giải thích
- **Diễn xuất** — Vai co, tay lên trán, mắt ở laptop. Cap đang mắc việc, không lạnh nhạt.
- **Hình nguồn và mode** — `MF-02` · B
- **Bố cục và điểm nhìn** — Crop vừa giữ laptop đỏ và tay đang dở việc. Mở sang khung rộng thấy cả tư thế Cap nếu insert đủ nét.
- **Dựng và hiệu ứng** — Hai panel/cỡ cảnh kế tiếp, không push-in xuyên thoại. Màu đỏ đã có trong hình là điểm nhấn.
- **Thoại và điểm đồng bộ** — Để thấy lỗi trước khi vào “Hey Gemma…” (`T02`, Cap). Giữ laptop trong câu “something came up at work”.
- **Âm thanh** — Gõ phím `SFX-03` dẫn vào shot; rút khi lộ lỗi, trước CK-03.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.3–0.6 s** nhìn lỗi sau nhịp gõ cuối.
- **Lý do chuyển cảnh** — Từ rắc rối công việc sang việc Cap chủ động xin dời hẹn.

#### `S03a` · Cap đề nghị đổi lịch

- **Ý đồ** — Hiểu rằng Cap vẫn muốn gặp Gemma
- **Diễn xuất** — Cap mệt và áy náy; nét dịu đến từ giọng khi đưa ra giờ mới.
- **Hình nguồn và mode** — `MF-03B` · A
- **Bố cục và điểm nhìn** — Medium vừa đủ mắt, kính và điện thoại.
- **Dựng và hiệu ứng** — Cắt từ laptop sang điện thoại ở khoảng ngắt sau “at work”. Sau đó giữ khung.
- **Thoại và điểm đồng bộ** — Nửa sau `T02` “Can we take a rain check on tonight? Tomorrow at ten?”
- **Âm thanh** — Thoại nổi trên nền phòng rất mỏng. Không thêm chime vào lời đề nghị.
- **Khoảng giữ hình hoặc khoảng lặng** — Để câu hỏi lên giọng rồi rơi trọn trước phản ứng.
- **Lý do chuyển cảnh** — Chuyển quyền chú ý từ người đề nghị sang người vừa nhận tin.

#### `S03b` · Gemma “Oh…” → “works.”

- **Ý đồ** — Cảm được hụt hẫng rồi chấp nhận
- **Diễn xuất** — Mắt Gemma hạ xuống máy; không gán nụ cười ở `MF-01B` cho câu trả lời này. Khung `MF-03A` không có động tác gật, chuyển sắc thái bằng take.
- **Hình nguồn và mode** — `MF-03A` / `MF-03B` · B/A
- **Bố cục và điểm nhìn** — Thử split chéo tĩnh ngắn ở khoảng nghỉ sau “ten?”. Gemma vào ô trái, Cap giữ nhỏ ở phải; giữ mặt và máy ở cả hai. Đưa Gemma lên khung riêng trước “Oh”. Nếu split mất biểu cảm, dùng một cú cắt sang Gemma sớm hơn thoại.
- **Dựng và hiệu ứng** — `comic-panel: diagonal_split` rồi cut; giữ hình qua khoảng ngập ngừng sẵn trong `T03`. Lịch chỉ hiện sau “works” nếu người xem thử vẫn bỏ lỡ mốc hẹn mới.
- **Thoại và điểm đồng bộ** — `T03` Gemma “Oh... okay. Tomorrow at ten works.” Cap nghe, không cắt lại như thể anh đang nói.
- **Âm thanh** — Room tone rất thấp, hoặc giữ trống. Không BGM ở khoảng phản ứng.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử **0.4–0.8 s** trước “Oh” và giữ thêm sau “works” đến khi câu trả lời lắng xuống. Nghe cả khoảng nghỉ trong take để tránh kéo dài hai lần.
- **Lý do chuyển cảnh** — Kết bản thử trong khung Gemma. Khi dựng phần sau, cùng mái tóc dẫn sang cú reveal bộ đồ ngủ.

### 5.2. Phần còn lại — hướng dựng để kiểm sau khi Owner duyệt opening

#### `S04` · `B03` · tối thứ Sáu

- **Ý đồ** — Đảo kỳ vọng thành một tối vui ngoài dự tính
- **Diễn xuất** — Gemma thoải mái, tự bật cười. Kiểu tóc đi chơi còn nguyên làm điểm hài.
- **Hình nguồn và mode** — `MF-04`, `MF-04B` · B
- **Bố cục và điểm nhìn** — Dùng đường chéo có sẵn của `MF-04`. Nhìn thấy mưa rồi đọc được đồ ngủ, mì và nét cười.
- **Dựng và hiệu ứng** — Reveal hai ô theo thứ tự cửa sổ → sofa. Nếu crop không đủ rõ thì nối hai khung bằng cut.
- **Thoại và điểm đồng bộ** — Cho trang truyện kể xong cú đổi đồ trước `T04`.
- **Âm thanh** — Mưa `SFX-04` sang trước hình một nhịp ngắn; giữ nền mỏng. Không thêm giọng TV.
- **Khoảng giữ hình hoặc khoảng lặng** — Giữ một nhịp cho khán giả nhận ra trang phục trước “Honestly?”.
- **Lý do chuyển cảnh** — Nối vẻ thư thái với lần gặp thật tại café.

#### `S05` · `B04` · sáng ở café

- **Ý đồ** — Xác nhận cuộc hẹn vẫn diễn ra, hai người hết ngượng
- **Diễn xuất** — Cap chủ động hỏi han, Gemma vui vì tự tìm được một tối thoải mái.
- **Hình nguồn và mode** — `MF-05A`, `MF-05`, `MF-04B` · A/B
- **Bố cục và điểm nhìn** — Mặt tiền ngắn, rồi two-shot giữ trục mắt qua bàn. Inset sofa nhỏ ở cạnh trống, tránh mặt hai người.
- **Dựng và hiệu ứng** — Đưa inset vào sau “pajamas”, giữ yên qua “pretty chill” nếu còn cần. Nếu cản tầm nhìn, giữ two-shot.
- **Thoại và điểm đồng bộ** — `T05` Cap hỏi, `T06` Gemma trả lời. Mốc CK-01/02 lấy từ file thoại.
- **Âm thanh** — `SFX-05` đặt nền quán, đưa phần rõ tiếng tách ra ngoài thoại.
- **Khoảng giữ hình hoặc khoảng lặng** — Giữ một nhịp nghe Gemma nói xong, để ý nét mặt Cap.
- **Lý do chuyển cảnh** — Thấy họ thoải mái trở lại rồi mới mở ra kế hoạch mới.

#### `S06` · `B05` · lịch trình kín

- **Ý đồ** — Hài từ khác biệt tính cách
- **Diễn xuất** — Gemma hào hứng giơ lịch; Cap liếc lịch, chờ, rồi góp ý điềm tĩnh. Gemma nhượng một phần nhưng vẫn muốn tới triển lãm.
- **Hình nguồn và mode** — `MF-06` · B
- **Bố cục và điểm nhìn** — Gemma + bảng lịch trước, crop Cap giữ cả kính và nét chán nhẹ. Hai khung cùng trục, không phóng bảng chữ nhỏ.
- **Dựng và hiệu ứng** — Cut sang Cap khi Gemma dứt lời, rồi trở về bố cục chia sẻ sau câu đề nghị.
- **Thoại và điểm đồng bộ** — `T07` Gemma → `T08` Cap → `T09` Gemma. Giữ tĩnh quanh “play it by ear”.
- **Âm thanh** — Nền café, nhạc rút trước deadpan; bỏ hiệu ứng trang trí lịch.
- **Khoảng giữ hình hoặc khoảng lặng** — Thử dùng khoảng nghỉ ~1 s giữa `T07` và `T08` đã có trong v2.
- **Lý do chuyển cảnh** — “Art exhibit first!” dẫn thẳng tới cánh cửa đóng.

#### `S07` · `B06` · gallery đóng

- **Ý đồ** — Để khán giả phát hiện kế hoạch lại vỡ cùng Gemma
- **Diễn xuất** — Gemma khựng, Cap đang quan sát. Giữ nguyên hướng mắt trong hình, chưa ám chỉ anh đã thấy chợ.
- **Hình nguồn và mode** — `MF-07` · B
- **Bố cục và điểm nhìn** — Crop biển **CLOSED** sẵn có bên phải, rồi mở khung thấy cả hai.
- **Dựng và hiệu ứng** — Reveal biển trước câu hỏi, không phủ chữ thứ hai lên biển.
- **Thoại và điểm đồng bộ** — `T10` Gemma sau reveal; `T11` Cap dẫn sang `S08`.
- **Âm thanh** — Đuôi bước chân `SFX-01` dừng ở biển nếu take nghe hợp mặt đường; nền phố `SFX-06` thấp.
- **Khoảng giữ hình hoặc khoảng lặng** — Im một nhịp đọc biển rồi mới “Wait…”.
- **Lý do chuyển cảnh** — “Look across the street” dẫn mắt sang chợ.

#### `S08` · `B06` · khám phá chợ

- **Ý đồ** — Thay cảm giác hụt hẫng bằng tò mò và vui
- **Diễn xuất** — Cap để ý cơ hội, Gemma chủ động chỉ poster, cả hai chia sẻ niềm vui.
- **Hình nguồn và mode** — `MF-08A/B` · B
- **Bố cục và điểm nhìn** — Khung rộng cho thấy sạp và ngón tay chỉ, khung sau giữ poster và mặt.
- **Dựng và hiệu ứng** — Cắt sang chợ sau lời hướng mắt, sang print sau khi Gemma gọi chú ý.
- **Thoại và điểm đồng bộ** — `T11` Cap, `T12` Gemma; hình dừng đổi khi nghe “ended up”.
- **Âm thanh** — Tăng chi tiết nền chợ trong khoảng giữa hai câu; nhạc chỉ thử sau thoại nếu nền phố chưa đủ chuyển sắc.
- **Khoảng giữ hình hoặc khoảng lặng** — Cho nụ cười và print một nhịp đọc trước khi rời chợ.
- **Lý do chuyển cảnh** — Từ phát hiện tình cờ tới câu hỏi họ sẽ làm gì tiếp.

#### `S09` · `B07` · callback

- **Ý đồ** — Chốt rằng Gemma đã tự chọn linh hoạt
- **Diễn xuất** — Cap hỏi tinh nghịch; Gemma buông chuyện lịch trình, Cap cười hưởng ứng.
- **Hình nguồn và mode** — `MF-09` · A
- **Bố cục và điểm nhìn** — Two-shot giữ mặt và túi trong cùng khung. Quần áo và print nối với `MF-08B` theo phần nhìn thấy.
- **Dựng và hiệu ứng** — Chuyển chú ý qua thoại, giữ frame qua “No schedule”. `MF-09` không chứng minh điện thoại được cất, nên không dựng insert giả cử chỉ.
- **Thoại và điểm đồng bộ** — `T13` Cap → `T14` Gemma → `T15` Cap.
- **Âm thanh** — Nền phố thấp, cho nghe nụ cười trong take.
- **Khoảng giữ hình hoặc khoảng lặng** — Giữ một nhịp sau “Now we’re talking.”
- **Lý do chuyển cảnh** — Kết truyện rồi mới sang bề mặt sổ tay.

### 5.3. Nhịp riêng của từng phần

- **Story Experience (`S01–S09`)** đổi bố cục khi đổi điểm nhìn, phát hiện hay tâm trạng. Mỗi lần nhìn sang ô mới có tác nhân trong hình, thoại hoặc tiếng động.
- **Learning Notebook (`TPL-02`)** giữ trang scrapbook ổn định. Cho người xem đọc cụm và nghĩa trước khi bổ sung ngữ cảnh hoặc ghi chú. Khi kiểm timeline, dành thời gian đọc theo độ dài thẻ và câu mẫu thực tế.
- **Passive Listening (`PL-01`)** giữ bố cục café ổn định. Sprite theo người nói, người nghe và eye-line. Chia câu theo audio, làm nổi cụm khi giúp hiểu nghĩa. Giữ mặt người nghe đủ sáng để đọc phản ứng.
- **Your Turn (`S10 / TPL-05`)** lấy mốc câu hỏi dứt → 7.0 s để tự đáp → hiện đáp mẫu hai dòng đồng thời với voice. Trong v2, plate hold là **6.8 s**, còn khoảng từ hết voice câu hỏi (`183.567`) đến voice đáp (`190.567`) là **7.0 s**. Kiểm lại bằng hai mốc riêng ở bản ráp tiếp theo.

---

## 6. Asset Decision & Generation Workflow

### 6.1. Chỉ tạo thêm ảnh nếu cần

| Candidate | Điều kiện kích hoạt | Không gen nếu... |
|---|---|---|
| `INS-03R` — Gemma hụt hẫng | MF-03A chỉ có nụ cười, không thể hiện phản ứng ban đầu cần thiết theo thoại. | Cắt từ MF-01 sang MF-03A và audio đã đủ rõ sự thay đổi. |
| `INS-06R` — Cap deadpan close-up | Crop MF-06 không giữ được nét mặt hoặc thiếu độ phân giải. | Crop frame đủ rõ và 1s hold đã hiệu quả. |
| `INS-07D` — cửa/biển/hướng nhìn | Không nhìn ra gallery đóng hoặc Cap thấy lựa chọn khác. | Frame chính + vector/crop đã kể đủ. |
| `MF-08A/B/C` — panel xuất riêng | Page không đạt crop, sai continuity hoặc thiếu một hành động cốt lõi. | Page đạt cả ba nhiệm vụ kể chuyện. |
| `INS-09P` — điện thoại vào túi | Hành động cất điện thoại không đọc được trong MF-09. | Hình + lời thoại/ngữ cảnh đã cho thấy lựa chọn của Gemma. |

Các mã trên là ID dự phòng đề xuất, chưa cấp thành asset sản xuất. Nếu vượt ngân sách mục tiêu, báo Owner lý do kể chuyện và chi phí thay vì bỏ một frame cần thiết hoặc tăng asset hàng loạt.

### 6.2. Dựng thử từ ảnh có sẵn

1. Ráp `MF-01 → MF-01B → MF-02 → MF-03B → MF-03A` với take `T01a/T01b/T02/T03` trước. Kiểm đọc tay, mắt và máy ở kích thước điện thoại rồi chọn crop, inset hoặc split.
2. Vidkit đã có `comic-panel` (`inset`, `diagonal_split`), `comic-motion`, `comic-sfx` và lớp âm thanh timeline. Thử cut/hold trước khi thêm motion. Cắt sạch là fallback nếu panel che ánh mắt hoặc mất nét.
3. Nguồn kiểm trực quan là các ảnh `MF-*` hiện có, kích thước 1024×576. Chỉ xem xét xin bổ sung một hình nếu bản thử bằng cut/crop và thoại thật vẫn thiếu một thông tin hoặc phản ứng cần để hiểu truyện. Ghi shot, thiếu hụt và lý do trước khi đề xuất Owner.

### 6.3. Crop & output QA

- Kiểm kích thước pixel thật của ảnh nguồn và từng panel sau crop. Nếu panel chỉ chiếm khoảng một nửa chiều rộng/chiều cao của ảnh, phóng toàn màn hình có thể làm giảm độ nét đáng kể.
- Không giả định ảnh 16:9 chứa nhiều panel thì từng panel cũng là 16:9. Cho phép panel giữ tỷ lệ gốc trong layout có nền/viền; chỉ crop toàn màn hình khi không mất tay, mặt, đạo cụ hoặc ý nghĩa.
- Xem thử ở 1920×1080 và kích thước màn hình nhỏ. Nếu ảnh phóng lớn bị nhòe hoặc crop mất thông tin quan trọng, gen riêng panel cần thiết thay vì upscale mù quáng.
- Với MF-03A/B, test split/crop thật trước khi duyệt. Với MF-04/08, test đọc đúng thứ tự và reveal từng panel mà không vô tình lộ punchline.
- Không bắt buộc tách nền hoặc nhân vật của frame đạt yêu cầu dưới dạng hình tĩnh. Chỉ bổ sung cutout khi thử dựng cho thấy giá trị cụ thể.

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
| `VQ-11` | Production feasibility: ưu tiên frame/page, asset rời có lý do, không skeletal. | Asset manifest và chi phí/thời gian gen thực tế so với C3 theo upstream. |
| `VQ-12` | Kỹ thuật & license: component/preset tồn tại hoặc có fallback đã duyệt; VA-04 CC0 được xác minh. | Repo/API check, source/license record theo quy trình hiện hành. |

**Trạng thái cập nhật (2026-12-06):** Đã đối chiếu shot, ảnh nguồn, thoại và cửa sổ clip v2. Bản dựng v2 `fca566125e24` và đợt Round 2 PASS là hồ sơ kiểm kỹ thuật lịch sử. Owner yêu cầu sửa hướng đạo diễn trước khi nghiệm thu trải nghiệm xem.

**Bằng chứng cần trình Owner:** video opening có tiếng, từ đà chuẩn bị của Gemma qua ping và lỗi laptop đến lúc cô chấp nhận hẹn lại. Khi xem thử, kiểm được nguyên nhân lỡ hẹn, Cap đang đề nghị dời hẹn và khoảng im của Gemma có dụng ý. Kiểm inset/split trên màn hình nhỏ và độ rõ của thoại so với cue. Các shot trong §5.2 là phương án đề xuất cho lượt sau. QG-6 và Human Gate của bản dựng mới còn mở.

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
