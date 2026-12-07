# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 30 fps` · `vidkit.timeline` + `vidkit.comic` + `Presentation CLI` (`TPL-01..08`, `PL-01`, `BK-01..06`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-07`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.10` · `UPSTREAM_VERSIONS: 04 v1.3, 05 v2.2, Channel CH-7/CH-8 (D-214), episode-learning.json`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Owner chốt hướng sáng tạo và diễn xuất của v2.10 để chuyển sang production. Chỉ S04, S06, S08 và S09 nhận tinh chỉnh từ lượt review này. Thoại mới còn chờ table read bằng giọng và source; opening D giữ làm baseline. QG-6 mở. [Owner review v2.10](#10-owner-review-v210)
- **Phạm vi:** Director’s Beat Sheet `S00–S09` và Dialogue & Character Performance Pass cho `S04–S09`. Thời lượng do table read và nhịp diễn quyết định.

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

| Dạng kể chuyện | Output | Khi sử dụng |
|---|---|---|
| `Khung truyện tĩnh` | `NEUTRAL` — nguyên cảnh kể chuyện, không bake thoại/UI/FX cần timing. | Đối thoại, phản ứng, thiết lập, kết thúc. |
| `Panel tuần tự` | `COMIC_PAGE` — nhiều panel cố định có thứ tự đọc rõ. | Đối lập kỳ vọng/thực tế, montage, khám phá. |
| `Motion comic biểu cảm` | Frame hoặc page + hiệu ứng dựng có chọn lọc. | Cú sốc, khoảng lặng hài, thay đổi tâm trạng. |
| `Chuyển động lớp chọn lọc` | Asset rời khi cần điều khiển độc lập. | Chỉ khi một vật thể, pose hoặc lớp che khuất cần chuyển động thực sự. |

Các tên trên mô tả cách kể trên màn hình. Approach A/B/C ở §6.2 mô tả cấu tạo artwork. Chọn cả hai theo nhiệm vụ của cut, không dùng skeletal animation. Không đánh đồng chất lượng với số lượng effect hoặc layer.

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
| `MF-05 → MF-06` | Vị trí hai người, bàn ghế, hướng cửa sổ, cốc, bánh, outfit thứ Bảy. | Gemma xoay điện thoại mở checklist thứ Bảy về phía Cap. Cùng giao diện, thứ tự mục và vỏ máy qua quán, gallery và chợ. |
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

Dùng nguyên khối *Primary Art Direction — ZUP-01 Cinematic Tactile Ink & Print* từ [Prompt Kit §2.0](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md), kèm approved cinematic master và canon nhân vật. Các prompt dưới đây là shot brief lịch sử. Khi dùng lại, giữ yêu cầu diễn xuất/bố cục và áp dụng material profile chính thức cho nét mực biến thiên, nguồn sáng có động cơ, da matte, chất liệu riêng biệt và grain giấy in. Chuẩn bị prompt theo cut để Owner gen.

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
- **Phong cách** — Cinematic Motion Comic, ZUP-01 Tactile Ink & Print. Dùng nét mực, nền giấy và panel như trang truyện. Giữ các khung hoàn chỉnh. Dùng hai pose và một cú cắt khi cần gợi chuyển động. Brief ban đầu loại particle nước hoa. Opening được duyệt sau đó dùng hai cụm hạt cục bộ `opening-spritz` đi cùng hai tiếng xịt. Giữ đúng bản đã duyệt, không dùng skeletal animation hoặc biến dạng một pose để giả xoay người.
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

#### Gemma chuẩn bị · Opening bản D

Các mốc tính từ đầu MP4. Bản D dài 45,42 s, 960×540, 30 fps, mã băm rút gọn `82c7e028a68a`. Các cue thoại và Foley vẫn theo mốc bản C. [Xem opening bản D](../owner-review/dynamic-motion-comic/preparation/opening-preparation-d.mp4) · [Timeline đã dựng](../owner-review/dynamic-motion-comic/preparation/timeline.json)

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

#### The Ping · Bản thử dàn trang theo nhịp

Đây là thử nghiệm B trước khi mở rộng ra bản D, lưu để đối chiếu đoạn đồng hồ, ping và laptop. Mốc dưới đây tính từ đầu clip thử. [Video và hồ sơ so sánh](../owner-review/dynamic-motion-comic/README.md)

- **Ready · 0,00–2,85 s.** Gemma và đồng hồ đọc được trong một khung rộng. Nhạc còn đà tới cuối câu “Ready to go—”.
- **Ping · 2,85 s.** Thu khung Ready về trái và giữ nó lại. Inset điện thoại xiên nhẹ chen từ phải lên trên góc trang đúng tiếng ping. Đáy phải chờ phản ứng trong một nhịp ngắn. Dừng nhạc, chữ “PING!” rút trước phần chính của câu thoại.
- **Reaction · 3,21 s.** Hiện panel cận phản ứng ở dưới phải, giữ được hai khung trước. Cho ánh mắt Gemma kéo từ điện thoại về khuôn mặt. “Huh? A text?” vào khoảng 3,35 s. Phương án thử dùng crop biểu cảm dịu; hình cho bản sản xuất cần pose vừa bất ngờ vừa tò mò.
- **Reset · 5,49 s.** Bàn phím vào sớm 0,20 s. Xóa toàn bộ bố cục cũ và đưa Cap cùng laptop lỗi vào khung lớn. Giữ một nhịp đọc sự cố trước lời Cap.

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

#### Ghi chú revision thoại cho opening

Bản opening đã duyệt là baseline. Lời tự nói ở `S00` là lựa chọn thử riêng khi Owner mở revision; giữ khoảng lặng của gag nước hoa. Nếu thử lại `S02–S03`, thiết lập một trình tự đọc rõ: Cap nhắn xin gọi → Gemma thấy tin và bấm gọi → nghe âm kết nối hoặc thấy UI cuộc gọi → hai người đáp trực tiếp. Thử để Gemma hỏi “Everything okay?” khi nét cười vừa tắt, Cap nói rõ sự cố (`CK-03`), xin dời hẹn (`CK-04`), rồi chủ động chốt The Corner Café lúc mười giờ. Giữ khoảng ngập ngừng trước câu đáp của Gemma. Đây là hướng cho revision, chờ Owner duyệt trước khi thay bản opening.

### 5.2. Storyboard đạo diễn — phần truyện `S04–S09`

**General.** Lỡ hẹn lần đầu khiến Gemma chủ động tìm niềm vui một mình. Lần hai, Cap nhận ra một lựa chọn khác và Gemma chọn thử cùng anh. Đến cuối, Gemma vẫn nảy ra ý tưởng liên tục, nhưng cô cất checklist và tự chọn đi theo hứng. Giữ nguyên mạch diễn xuất, ánh sáng có nguồn và cue chuyển phần đã chọn. Dàn lại trang theo state dưới từng cut. Các câu tiếng Anh là [bản đề xuất để bàn đọc](#ghi-chú-bàn-đọc-s04s09) trước khi chốt thoại và artwork. Cue thu mới chưa mang mã take. [Audio Design hiện hành](06b_AUDIO_DESIGN.md)

- **Gemma.** Tò mò, biểu cảm, hào hứng, biết ứng biến và quan tâm. Nói theo dòng suy nghĩ, tự trêu mình, phản ứng nhanh với Cap. Chừa nhịp khi sự háo hức rơi xuống hoặc nảy trở lại.
- **Cap.** Quan sát trước khi đáp, nói gọn, quan tâm qua hành động và giữ vẻ nghiêm túc khi đùa. Cho anh tự chọn dừng ở quầy gốm. Hai người là bạn trưởng thành, cùng có sáng kiến và biết hưởng ứng nhau. [Gemma và Cap trong Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md)
- **Continuity.** Gemma dùng cùng checklist trên điện thoại từ bàn café đến gallery và lúc rời chợ. Nhận diện qua vỏ máy, màu giao diện và ô triển lãm đứng đầu; không dùng bảng lịch giấy ở các cut mới. Vị trí cuộn poster và tay cầm máy phải ăn khớp trước và sau cú cất.
- **Quy ước bố cục.** Tỷ lệ vùng ghi theo canvas 16:9, từ trái hoặc trên. Giữ viền ngoài theo opening D. Cạnh ô và đường trượt chỉ đi qua nền, áo hoặc đạo cụ. Kiểm mắt, miệng và cằm ở đầu, giữa và cuối reveal. Mốc theo cue là điểm thử, khóa theo take sau khi bàn đọc. [Đường cong âm thanh và cue](#55-đường-cong-âm-thanh-v210)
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
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — You know what? This isn't so bad.

- **Nhịp hình–âm.** Giữ nhịp xem phim và tiếng cười trước câu tự nhận xét. Để Gemma thả vai hoặc ăn thêm một miếng rồi mới cắt sang sáng.
- **Artwork.** Pose bật cười và pose đã thả lỏng theo cùng trục, giữ ánh phản chiếu TV trên mặt.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh TV lạnh nhẹ trên mặt phía màn hình qua nhịp cười; hơi nóng chỉ trong vùng trên bát nếu còn lọt khung. Reaction hold tĩnh sau câu Gemma, không cần dấu truyện.

#### `S05a` · `B04` · Hẹn lại là hẹn thật
- **Trạng thái panel.** Mặt tiền toàn khung, chuông cửa kéo vào two-shot. Giữ hai mặt ở hai đầu bàn. Inset tách ngang ở giữa dưới cùng lúc tách trượt tới, nằm hoàn toàn trong vùng bàn. Thu inset trước “let me feel special”; giữ khung cho Cap đáp.
- **Diễn xuất và góc máy.** Mặt tiền cà phê buổi sáng. Gemma bước vào đúng hướng qua cửa. Vào trong thấy Cap đã chờ với hai tách; anh đẩy nhẹ tách của cô vào tầm tay.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Morning! Wait—you got me coffee?
  - **Cap** — Your usual.
  - **Gemma** — You remembered!
  - **Cap** — It's the same order every Saturday.
  - **Gemma** — Okay, let me feel special for a second.
  - **Cap** — Take your time.

- **Nhịp hình–âm.** Chuông cửa có thể vào trước cut trong nhà. Giữ một nhịp cho Gemma nhận ra Cap nhớ món cô uống và cho Cap đáp tỉnh.
- **Artwork.** Wide mặt tiền và two-shot ở bàn cho động tác đưa tách cùng ánh mắt Gemma sáng lên.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh sáng buổi sáng và bụi thưa ở rìa mảng sáng, kéo đến cut vào quán. Nối ambience trước cut; giữ mặt tiền đủ thời gian đọc.

#### `S05b` · `B04` · Cap nhận trách nhiệm
- **Trạng thái panel.** Giữ two-shot sau khi ô tách rút, giảm mật độ để nghe xin lỗi. Chuyển điểm nhìn qua tay Cap thả đĩa và mắt Gemma đón câu hỏi. Cắt sang khung kể của Gemma khi cô bắt đầu kể, không dùng wipe.
- **Diễn xuất và góc máy.** Two-shot qua bàn. Sau câu đùa, Cap hạ giọng xin lỗi, giữ tay ở đĩa trước khi thả. Gemma đón mắt anh rồi mỉm cười như sắp kể chuyện.
- **Thoại đề xuất cho bàn đọc.**

  - **Cap** — Sorry again about last night. So, what did you end up doing?

- **Nhịp hình–âm.** Cho tiếng tách dứt trước lời xin lỗi. Để câu hỏi và một lượt đáp ngắn nối nhau rồi mới vào câu chuyện tối qua.
- **Artwork.** Two-shot diễn xuất riêng cho lời xin lỗi, trục mắt và vị trí tách xác định để nối các cut sau.
- **Chỉ đạo chuyển động và ánh sáng.** Ánh cửa sổ cố định; hơi cà phê chỉ phía trên tách trong nhịp đầu nếu miệng tách rõ. Giữ trục và khung ổn qua câu hỏi.

#### `S05c` · `B04` · Câu trả lời làm Cap bất ngờ
- **Trạng thái panel.** Gemma chiếm hai phần ba trang. Sau “fancy hair”, mở ô hồi tưởng nhỏ ở góc phải trên trên vùng nền, giữ búi tóc và bát mì; thay ô đó bằng cận miệng Cap vừa nhích thành nụ cười nếu đọc rõ. Thu các ô phụ trước “pretty chill” để giữ cô ở trung tâm.
- **Diễn xuất và góc máy.** Cận vừa Gemma từ vai Cap. Nét cười nảy lên ở “pajamas”. Cho Cap cười nhẹ khi Gemma nhắc búi tóc tối hôm trước. Có thể dùng inset hồi tưởng đã có nếu hình đọc đúng thời điểm.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — I ended up eating noodles and watching movies in my pajamas.
  - **Cap** — Sounds nice.
  - **Gemma** — Oh, it was. Full makeup, fancy hair... and instant noodles.
  - **Gemma** — Honestly, it was pretty chill.

- **Nhịp hình–âm.** Giữ hình ổn định ở “ended up”. Inset tóc tối qua sau câu tự trêu nếu có đủ nhịp để đọc. Về mặt Gemma trước “pretty chill”, để ambience quán mỏng.
- **Artwork.** Reverse Gemma với pose vui và dịu; reverse Cap nhướng mày. Nếu dùng inset, bám tóc tối qua để chi tiết nối được với S04.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh sáng và khung ở cụm mục tiêu. Nếu cần hồi tưởng, mở/thu inset trong khoảng ngắt ở vùng rời mặt, không nhấn nhạc.

#### `S05d` · `B04` · Cap nhẹ nhõm
- **Trạng thái panel.** Reset thành reverse tĩnh Cap. Giữ một nhịp nhẹ nhõm từ lúc mắt anh gặp Gemma đến lúc cô nói “I've got a plan”. Tay/máy chỉ vào mép dưới cuối câu để dẫn S06.
- **Diễn xuất và góc máy.** Reverse Cap. Trán giãn, vai hạ và khóe miệng nhích. Sau khi anh đáp, giữ phản ứng của Gemma vừa nghe câu quan tâm vừa nảy ý tưởng. Cô với điện thoại.
- **Thoại đề xuất cho bàn đọc.**

  - **Cap** — Good. I'm glad you had a nice evening.
  - **Gemma** — And now... I've got a plan for today!

- **Nhịp hình–âm.** Chừa khoảng im ngắn sau lời Cap. Giọng Gemma bật sáng thành cầu sang S06a, với tiếng chạm máy hoặc room tone quán.
- **Artwork.** Cận Cap nhẹ nhõm và Gemma với điện thoại ngoài rìa khung; giữ vị trí hai tách đã thiết lập.
- **Chỉ đạo chuyển động và ánh sáng.** Khung tĩnh để đọc vai Cap hạ. Để tay Gemma với điện thoại ở cuối hold; âm quán nối qua cut.

#### `S06a` · `B05` · Gemma trình bày như đã sắp xếp xong
- **Trạng thái panel.** State 01. Two-shot toàn trang, Gemma ở trái, Cap ở phải, điện thoại ở vùng giữa thấp hơn hai mặt. Tiếng tách xuống là neo cho Cap dời mắt từ Gemma sang máy. Duy trì khung khi nghe giờ lẻ.
- **Diễn xuất và góc máy.** Two-shot lệch về Gemma. Cô mở checklist trên điện thoại, xoay màn hình về Cap. Cap đặt tách xuống, nhìn lịch rồi hỏi lại khi nghe mốc giờ lẻ.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — First, the art exhibit. Then lunch at twelve thirty, the bookshop at one fifteen, and—
  - **Cap** — Wait. One fifteen?
  - **Gemma** — Yep! I checked how long it takes to get there.
  - **Cap** — Of course you did.

- **Nhịp hình–âm.** Đặt tiếng tách xuống giữa các lượt thoại. Giữ đối đáp để người xem nhận ra cô đã thật sự tính đường đi trước khi cắt vào checklist.
- **Artwork.** Pose tay xoay điện thoại qua bàn, thấy tay Cap đặt tách; thiết kế checklist dùng tiếp trong S07 và S09.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ánh quán ổn định. Giữ ánh quán ổn định, để mắt đi từ tách đặt xuống đến điện thoại xoay về Cap.

#### `S06b` · `B05` · Lịch dày đến mức thành miếng hài
- **Trạng thái panel.** State 02. Giữ Gemma ở khoảng 58% bên trái; inset điện thoại xiên nhẹ từ phải vào vùng bàn/tay, chiếm khoảng 43%. Hiện thêm dòng khi ngón tay cuộn tới tiệm bánh. Đặt tap theo ngón, đẩy nhịp nhẹ. Dừng các dòng rồi reset ngay qua Cap.
- **Diễn xuất và góc máy.** Insert từ phía Cap. Gemma cuộn checklist từ triển lãm, ăn trưa, hiệu sách tới tiệm bánh. Cho thấy còn nhiều mục dưới mép màn hình.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Oh! And there's a little bakery nearby. We can go there at two!

- **Nhịp hình–âm.** Cuộn đúng lúc Gemma thêm tiệm bánh; dừng ngón tay và rút nhạc trước khi chuyển sang mắt Cap.
- **Artwork.** Điện thoại theo phối cảnh bàn, hai hoặc ba vị trí ngón tay khi cuộn; checklist đủ dấu nhận diện để gặp lại ở gallery.
- **Chỉ đạo chuyển động và ánh sáng.** Insert theo điểm nhìn Cap. Hai hoặc ba trạng thái cuộn theo mục; directional lines chỉ thử trên nhịp tay nhanh ngoài thoại mục tiêu, rút trước deadpan.

#### `S06c` · `B05` · Deadpan
- **Trạng thái panel.** State 03 rồi 04. Reset sang cận Cap toàn trang, không còn checklist. Rút nhạc/FX, thử giữ 0,8–1,2 s trước câu hỏi. Sau đó Gemma bên trái cố tình nhìn xuống máy như đang tính chỗ trống. Ô phản ứng Cap vào từ phải sau câu đáp, mắt và cằm đều đọc được; giữ một nhịp trước khi anh nói.
- **Diễn xuất và góc máy.** Cận ngang mắt Cap. Anh đọc checklist rồi ngước lên, mặt vẫn nghiêm túc. Cắt sang Gemma giả vờ tìm chỗ thêm mục, rồi trả về mặt Cap để anh bắt được trò đùa.
- **Thoại đề xuất cho bàn đọc.**

  - **Cap** — When do we breathe?
  - **Gemma** — Wait. I can fit that in.
  - **Cap** — Gemma.
  - **Gemma** — What?
  - **Cap** — We don't have to plan every minute. Let's play it by ear.

- **Nhịp hình–âm.** Cho một nhịp im trước “When do we breathe?”; thêm một nhịp giữ mặt Cap sau “I can fit that in.” Giữ room tone và khung ổn ở `CK-05`.
- **Artwork.** Hai trạng thái mắt Cap cùng góc, và reverse Gemma giả vờ tìm một ô trống, mắt cho thấy cô biết Cap đang đùa.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop từ insert sang cận. Giữ máy và ánh sáng đứng yên, room tone thấp; cú chuyển mắt là chuyển động duy nhất trước tiếng Cap.

#### `S06d` · `B05` · Gemma vẫn muốn đi xem triển lãm
- **Trạng thái panel.** Trả sang two-shot mở, giữ ngón Gemma chạm mục đầu và gật nhẹ của Cap ở cùng khung. Không để overlay rơi lên “Deal”. Hard cut theo điểm chạm và câu chốt sang cửa gallery.
- **Diễn xuất và góc máy.** Gemma cười nhượng bộ và chạm lại ô triển lãm ở đầu checklist. Cap gật nhẹ và đồng ý một điểm đến; Gemma hài lòng.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Okay, okay. But the art exhibit first?
  - **Cap** — Deal.

- **Nhịp hình–âm.** Giữ phản ứng theo lượt, để “Deal” rơi rồi hard cut sang cảnh cô dẫn đường tới gallery.
- **Artwork.** Reverse Gemma cười, ngón tay trên ô triển lãm, Cap đáp ở cùng trục bàn.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ ổn định đọc vẻ nhượng bộ. Match điểm chạm lịch sang biển/gallery ở cuối câu, không thêm âm báo để giành điểm rơi.

#### `S07a` · `B06` · Đà đi dừng trước cửa
- **Trạng thái panel.** Wide gọn hai người đi về cửa, chợ ngoài vùng nhìn. Bước chân dừng khi Gemma khựng; để khoảng trống phía cửa làm chỗ cho ô biển ở state sau, không pre-reveal.
- **Diễn xuất và góc máy.** Wide ba phần tư từ vỉa hè. Gemma đi nhanh trước Cap, vừa đắc ý vì đến đúng giờ thì dừng nửa bước. Giữ bên kia đường ngoài khung kể chuyện cho đến reveal.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Here we are! See? Right on time.

- **Nhịp hình–âm.** “Right on time” rơi ngay trước bước chân ngừng. Cắt sang biển theo ánh mắt Gemma.
- **Artwork.** Wide chung nhất quán, pose đến/dừng, sơ đồ vị trí cửa và chợ dùng xuyên `S07–S08`.
- **Chỉ đạo chuyển động và ánh sáng.** Hard stop theo bước Gemma. Lá thưa chỉ thử ở mép đường, nguồn sáng phố cố định. Cắt vào biển khi bước dừng.

#### `S07b` · `B06` · Người xem hiểu trước lời thoại
- **Trạng thái panel.** Giữ bố cục cửa làm nền. Inset biển ở trên trái ngay khi bước chân dừng; thêm ô Gemma dưới phải khi cô cúi vào máy. Hai ô không giao vùng mắt và chữ. Giữ cạnh nhau qua “my whole list”, để màu trang dịu xuống tự nhiên.
- **Diễn xuất và góc máy.** Insert theo điểm nhìn Gemma thấy biển “CLOSED FOR MAINTENANCE” trên cửa. Cắt nhanh về cận Gemma rơi ánh mắt từ biển xuống điện thoại mở lịch; trán nhíu, vai xệ.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Wait... it's closed? Seriously?
  - **Cap** — Looks like it.
  - **Gemma** — But I checked yesterday! Ugh... my whole list.

- **Nhịp hình–âm.** Cho đọc biển trước phản ứng của Gemma. Cap đáp ngắn. Cô nhìn điện thoại qua “I checked yesterday”, rồi giữ một nhịp ở cuối “my whole list.” Nhạc để ngoài nhịp hụt hẫng.
- **Artwork.** Insert biển rõ, cận Gemma hụt hẫng với điện thoại và trục mắt đi xuống. Chữ biển là lớp phối cảnh có kiểm soát.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ biển sáng rõ và để mặt Gemma lộ hụt hẫng. Nếu thử gloom lines, dùng ở lề trong khoảng im sau khi thấy biển, rút trước khi chuyển eyeline.

#### `S07c` · `B06` · Cap nhìn sang một khả năng khác
- **Trạng thái panel.** Thu ô biển, mở Cap ở phía phải bằng cú cắt theo mắt. Giữ phần Gemma vừa đủ trong rìa trái để thấy anh quan tâm. Ambience chợ vào nhẹ lúc Cap liếc qua đường. Reset khi điểm nhìn rời hai người.
- **Diễn xuất và góc máy.** Medium Cap từ cạnh Gemma. Anh nhìn cô trước, nghe cô dứt, rồi mắt dịch qua bên kia đường. Vẻ tò mò tăng lên trước khi giọng tươi lại.
- **Thoại đề xuất cho bàn đọc.**

  - **Cap** — Hey. Look across the street.
  - **Gemma** — What?

- **Nhịp hình–âm.** Giữ Cap nghe sau câu cuối của Gemma. Một chút ambience chợ kéo mắt anh sang phố. Giữ âm đó đủ mỏng để lời gọi kéo được Gemma và người xem cùng nhìn.
- **Artwork.** Hai pose nghe và phát hiện của Cap, cùng mốc đầu và hướng nhìn ăn với khung rộng phố.
- **Chỉ đạo chuyển động và ánh sáng.** Khung Cap giữ ổn để đọc mắt từ Gemma sang phố. Chi tiết tiếng chợ bắt đầu khi mắt đổi hướng và mở cùng cut sau.

#### `S08a` · `B06` · Reveal chợ theo eyeline
- **Trạng thái panel.** Reset từ bố cục gallery chật, trầm sang wide qua vai nhìn qua đường. Sau câu đồng ý ở bên kia, mở khung chợ toàn trang. Giữ một nhịp không thoại để đọc màu và khoảng rộng trước khi vào montage.
- **Diễn xuất và góc máy.** Reverse wide qua vai từ phía gallery. Mép vai/cửa ở tiền cảnh, vỉa hè và đường ở giữa, chợ sáng hơn ở phía đối diện, mảng poster đọc được từ xa.
- **Thoại đề xuất cho bàn đọc.**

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
- **Thoại đề xuất cho bàn đọc.**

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
- **Thoại đề xuất cho bàn đọc.**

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
- **Thoại đề xuất cho bàn đọc.**

  - **Cap** — So... what's next on the schedule?
  - **Gemma** — Let's see...

- **Nhịp hình–âm.** Giữ nhịp hai người bước. Cap liếc sang khi hỏi; Gemma mở máy như thể sẽ đọc mốc tiếp theo rồi khung chuyển xuống tay.
- **Artwork.** Khung đi phố có cuộn poster, điện thoại, mắt Cap hướng Gemma và khoảng bước tự nhiên.
- **Chỉ đạo chuyển động và ánh sáng.** Giữ hai người trong một hướng bước và dùng ambience loãng dần. Ánh chiều ấm, chỉ cần chuyển điểm nhìn vào tay sau câu hỏi.

#### `S09b` · `B07` · Gemma tự cất lịch
- **Trạng thái panel.** Nới inset tới bàn tay và miệng túi để đọc máy đi từ tay vào túi. Giữ cuộn poster ở tay kia làm mốc. Khép inset theo tiếng vải rồi mới nghe Gemma bỏ lịch, để hai mặt lấy lại trọng tâm.
- **Diễn xuất và góc máy.** Insert từ khuỷu tới túi. Gemma liếc lịch, khóa màn hình và cất điện thoại. Poster vẫn nằm ở tay kia. Hai trạng thái phải thấy rõ điện thoại đi từ tay vào túi.
- **Thoại đề xuất cho bàn đọc.**

  - **Gemma** — Actually... forget the schedule.

- **Nhịp hình–âm.** Giữ một nhịp nhận ra đây là checklist cũ, nghe tiếng vải khi máy vào túi. Để hành động dứt rồi mới nói câu bỏ lịch.
- **Artwork.** Pose điện thoại còn trong tay và pose qua miệng túi, lớp che tay/túi nếu chuyển tiếp cần thấy vật đi vào.
- **Chỉ đạo chuyển động và ánh sáng.** Khung giữ tĩnh để nhận ra máy vào túi; tiếng vải tại điểm chạm. Chỉ lớp prop/che túi chuyển nếu compositing đọc rõ.

#### `S09c` · `B07` · Gemma nói lại câu của Cap
- **Trạng thái panel.** Giữ một khung ngang mắt và cùng trục. Đổi pose theo bốn nhịp: Gemma đề nghị ăn kem → Cap nhướng mày → Gemma cười tinh nghịch → Cap cười nhẹ. Dùng cut theo pose, giữ ổn góc máy, hình bóng và nền.
- **Diễn xuất và góc máy.** Two-shot ngang mắt. Gemma nhìn Cap với tay đã rời túi. Cap hơi nhướng mày, rồi cười khi nghe cô nhắc lại câu của anh. Hai người đi tiếp vài bước trước khi Gemma nảy ý tưởng ăn kem.
- **Thoại đề xuất cho bàn đọc.**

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
- **Nhịp hình–âm.** Cắt sau “Fair enough” và sau khi tiếng cười dịu. Giữ một nhịp phố và motif trở lại rồi mới mở Notebook. Mốc 0,7–1,0 s là gợi ý để bàn đọc.
- **Artwork.** Wide kết có silhouette, continuity trang phục và cuộn poster, giữ chiều đi.
- **Chỉ đạo chuyển động và ánh sáng.** Wide kéo ra nhẹ về cuối hoặc cắt sang wide tĩnh; bụi ở mép nắng nếu đủ kín đáo. Giữ dư âm rồi mới mở trang sổ.

#### Ghi chú bàn đọc S04–S09

Đọc nguyên opening D trước khi vào các lượt thoại đề xuất dưới từng cut. Kịch bản sản xuất và take đang có theo [05_SCRIPT.md](en/05_SCRIPT.md).

- **S05.** “Your usual” đi với tách trượt tới. “Take your time” cần một nhịp trước khi Cap xin lỗi. Câu về mái tóc kể chuyện tối qua, nên không phụ thuộc tóc sáng hôm sau.
- **S06.** Thử Gemma cố tình hưởng ứng. Cho Cap một nhịp trước câu hỏi và giữ mặt sau “I can fit that in”. Hai câu cần khoảng thở riêng.
- **S08.** Cốc gốm tạo mục tiêu nhỏ của Cap. Hành động xem quai nên đọc xong trước “Life-changing”. Thử giữ nụ cười trước khi lấy poster làm điểm nhìn mới.
- **S09.** Để thao tác cất máy xong trước “forget the schedule”. Câu đùa về kem là lượt đối đáp cuối, sau đó để wide và motif giữ dư âm.
- **Năm cụm.** Giữ hai cụm dời hẹn trong opening; “ended up” và “pretty chill” ở café; “play it by ear” đi từ đề nghị của Cap tới callback của Gemma. Không thêm mục học mới.

Chưa có bàn đọc bằng giọng và chưa đo tổng thời lượng. Sau lượt nghe, đồng bộ revision vào 05 và kiểm tác động 04, Audio Design, episode-learning, replay, Recall, transcript, Passive Listening và Booklet. Các cue không khớp take đang có được ghi để thu sau.

### 5.3. Nhịp riêng của từng phần

- **Story Experience (`S01–S09`)** đổi bố cục khi đổi điểm nhìn, phát hiện hay tâm trạng. Mỗi lần nhìn sang ô mới có tác nhân trong hình, thoại hoặc tiếng động.
- **Learning Notebook (`TPL-02`)** giữ trang scrapbook ổn định. Cho người xem đọc cụm và nghĩa trước khi bổ sung ngữ cảnh hoặc ghi chú. Khi kiểm timeline, dành thời gian đọc theo độ dài thẻ và câu mẫu thực tế.
- **Passive Listening (`PL-01`)** giữ bố cục café ổn định. Sprite theo người nói, người nghe và eye-line. Chia câu theo audio, làm nổi cụm khi giúp hiểu nghĩa. Giữ mặt người nghe đủ sáng để đọc phản ứng.
- **Your Turn (`S10 / TPL-05`)** lấy mốc câu hỏi dứt → 7.0 s để tự đáp → hiện đáp mẫu hai dòng đồng thời với voice. Trong v2, plate hold là **6.8 s**, còn khoảng từ hết voice câu hỏi (`183.567`) đến voice đáp (`190.567`) là **7.0 s**. Kiểm lại bằng hai mốc riêng ở bản ráp tiếp theo.

---

### 5.4. Cue chuyển phần toàn tập

- **Story → Notebook.** Sau hold của `S09d`, ambience phố rút. Tiếng mở sổ nối tới plate giấy/Polaroid rồi motif vào dưới lời. Cho khoảng 0,85 s trước giọng đầu.
- **Notebook → Listen Again.** Thứ tự v2.10 là đủ năm thẻ Notebook → đủ lượt nghe sạch → đủ lượt có transcript → Recall. Cách xen kẽ thẻ/đoạn nghe thuộc timeline cũ. Kết đủ năm thẻ rồi sang bố cục nghe quen thuộc, chime nhẹ và ngắt motif tại ranh giới. Lượt sạch đi hết trước lượt transcript. Cue vào lượt hai bằng thay đổi bố cục, giữ nền mỏng.
- **Listen Again → Recall.** Khoảng trống sau transcript cuối, click báo thử thách, rồi câu hỏi rõ và khoảng im. Thử 3,6 / 4,4 / 4,5 / 3,3 / 4,7 s theo độ khó trước mỗi đáp án.
- **Recall → Your Turn.** Từ hồi tưởng sang eyeline trực tiếp, thay bố cục thành POV và để room tone đỡ khung. Giữ 7 s sau âm câu hỏi trước lời đáp mẫu.
- **Your Turn → Summary.** Trở về motif chính. Mốc 14 s để thử đọc năm phrase và nghĩa trên điện thoại.
- **Summary → Closure → End Screen.** Đi từ trang chữ về café và lời chào, sau đó sang booklet và vùng trống cho native end screen. Dùng đuôi motif/giọng chào, giữ 12 s cho end screen trong animatic. Kiểm vùng native trong Studio ở bản chuẩn bị phát hành.

### 5.5. Đường cong âm thanh v2.10

Năng lượng đề xuất đi từ háo hức → ping ngắt → hụt hẫng → sofa ấm → dồn nhịp checklist → khoảng im deadpan → hụt ở cửa đóng → mở không gian chợ → kết thư thái → trang sổ. Đây là các neo sự kiện để bàn đọc và ráp, chưa có timecode đo của thoại mới. Giữ ưu tiên thoại. Ambience/Foley làm rõ không gian và vật liệu. Comic accent chỉ nhấn sự kiện khi âm thực chưa đủ dẫn mắt.

- **Opening → S04a.** Giữ montage Foley và BGM gốc của opening D, nhạc gãy ở ping. Qua hết cuộc gọi và nhịp đứng cạnh cửa chỉ giữ room tone. Chuyển thời gian bằng cửa sổ tối, mưa `SFX-04` bắt đầu đúng inset kính đêm. Cue có sẵn, mô tả thời điểm mới.
- **S04b–c.** Mưa nối match cut. Tiếng đặt bát đồng bộ ô mì; TV xa không có lời phân biệt được. Chừa khoảng xem miếng hài trước câu tự nói duy nhất. Thử nền ấm rất nhẹ sau tiếng cười nếu cần. Note nguồn thiếu: Foley bát/mì và TV xa cần audition hoặc gen.
- **S05a–d.** Chime cửa dẫn vào ambience `SFX-05`. Tiếng tách trượt hoặc chạm đĩa vào inset dưới giữa, để dứt trước xin lỗi. Giữ nền quán mỏng và khoảng im cho nét cười nhẹ của Cap. Note nguồn thiếu: take tách riêng nếu ambience hiện có không đủ.
- **S06a–d.** Tách xuống mở setup, cue tap theo lúc phone inset vào. Khi checklist dài hơn, nhấn theo tay bằng tiếng tap ngắn hoặc nhạc tăng rất nhẹ. Reset Cap cắt nhạc/FX, thử im 0,8–1,2 s trước “When do we breathe?” tính từ âm cuối thực. Để thêm một nhịp sau “I can fit that in.” Note nguồn thiếu: scroll/tap điện thoại và motif nếu nhạc stock không khớp.
- **S07a–c.** Bước chân dừng chính lúc inset biển hiện. Không dùng âm báo hài vào chữ CLOSED. Hạ nhạc cho lời Gemma; ambience chợ lọt vào khi Cap đổi hướng mắt. Note nguồn thiếu: bước ngoài phố đúng bề mặt nếu stock chưa đạt.
- **S08a–c.** Mở `SFX-06` ngay wide qua đường. Để cờ, gốm, ánh mắt và âm người tạo montage không thoại trước đối đáp. Nhạc đường phố chỉ dùng nếu có nguồn đã kiểm, rồi hạ nền dưới lời. Foley quai/cốc chỉ nghe ở lúc tay nhấc hoặc đặt, để nhịp trống trước “Life-changing.” Giữ thoại rõ ở “ended up” và ổn định nền qua phản ứng Cap. Note nguồn thiếu: tiếng gốm chạm đúng thao tác.
- **S09a–d → Notebook.** Âm chợ lùi thành phố nhẹ. Foley vải/túi tại lúc máy đi qua miệng túi. Nhạc opening chỉ gợi lại ở wide kết sau lượt đùa về kem; chừa dư âm rồi dùng âm mở sổ và chuyển motif. Note nguồn thiếu: xác nhận tiếng túi và mở sổ; gen/thu sau nếu take có sẵn sai chất liệu.
- **Các phần học.** Mở đủ 5 thẻ Notebook → Listen Again lượt sạch → lượt transcript → Recall → Your Turn → Summary → Closure/End Screen. Rà độ dài từng câu nhớ và thời gian đọc Summary; các mốc 7 s POV, 14 s Summary và thời gian chờ Recall hiện là điểm thử từ animatic trước, cần kiểm lại khi ráp thoại mới.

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
- **S05 · A, C nếu có inset hồi tưởng.** `MF-05A` đáp ứng nhiệm vụ mặt tiền; kiểm hướng bước khi ráp. `MF-05` giữ trục bàn và vật dụng dùng làm ref. Đặt mới two-shot Cap xin lỗi, reverse Gemma chuyển từ vui sang thư thái và reverse Cap nhẹ nhõm. Cần tay Cap đẩy tách và tay Gemma với điện thoại cho cầu sang S06.
- **S06 · A.** `MF-06` là ref ánh sáng, bàn và trang phục. Cần pose Gemma xoay điện thoại, insert cuộn checklist, cặp mắt Cap, reverse Gemma giả vờ tìm chỗ thêm mục câu “breathe” và tay chạm ô triển lãm. Dùng overlay theo phối cảnh cho giao diện.
- **S07 · A/B.** `MF-07` cho vị trí và vật liệu mặt tiền. Với thiết kế mới, cần wide tới/dừng, insert biển, Gemma chuyển mắt xuống điện thoại và Cap chuyển từ nghe sang nhìn chợ. Chữ biển dựng B để đúng chính tả và đọc được.
- **S08 · A, C nếu parallax qua đường được chọn.** `MF-08A/B` có tư thế chỉ poster và kép chia sẻ niềm vui, giữ nếu khớp eyeline/print với shot liền kề. Đặt mới reverse qua đường, Cap thử cốc gốm, insert quai cốc và reverse Gemma hưởng ứng, insert poster nếu kích thước nguồn hiện tại không đọc được. Khi thay khung print, giữ cùng thiết kế và bao bì từ quầy sang phố.
- **S09 · A, C nếu dùng che khuất động.** `MF-09` dùng làm ref đường phố và trang phục. Đặt mới two-shot với điện thoại và cuộn poster, hai trạng thái tay/túi, two-shot sau khi cất máy và wide kết từ sau. Tách lớp tay, điện thoại và miệng túi khi cảnh thử cần chuyển động xuyên lớp che.

### 6.2a. Source còn thiếu · gen hoặc thu sau

- **S04a–c · Artwork.** Khung hạ máy với vai chùng, kính đêm cùng phối cảnh, cặp pose match búi tóc, bát mì đặt thấp, Gemma cười rồi thả lỏng. `MF-04/04B` dùng làm ref. Hơi bát và ánh TV cần mask đúng vùng nếu chuyển động độc lập.
- **S05a–d · Artwork.** Two-shot Cap đẩy tách; insert tách qua mặt bàn; reverse Gemma kể với biểu cảm thay đổi; Cap cười nhẹ và pose với tay lấy máy. Dùng khung tóc tối thứ Sáu đã có để thử inset, kiểm phần tóc còn đọc được.
- **S06a–d · Artwork.** Tay Gemma xoay điện thoại, màn hình sạch thay nội dung, pose cuộn checklist, cặp mắt Cap nhìn máy rồi ngước lên, Gemma giả vờ thêm mục, Cap phản ứng tĩnh. `MF-06` là mốc sáng và trục bàn; tờ lịch giấy trong tranh cũ không khớp checklist điện thoại.
- **S07a–c · Artwork.** Hai trạng thái bước/dừng, insert biển đóng cùng góc cửa, Gemma hụt hẫng nhìn điện thoại, Cap nghe rồi nhìn sang phố. Biển cần để lớp chữ riêng nếu bảng gốc không rõ.
- **S08a–c · Artwork.** Reveal qua đường, Cap ở quầy gốm, cận tay và quai, reverse Gemma trêu, insert poster và hai trạng thái trước/sau khi mua. `MF-08A/B` là ref bố cục và bản in.
- **S09a–d · Artwork.** Cặp pose tay + điện thoại trước/sau khi cất, miệng túi và lớp che nếu cần; two-shot có cuộn bản in, wide lưng hai người. `MF-09` là nguồn tham chiếu quần áo và phố.
- **Opening nếu Owner mở revision.** Mặt màn hình/khoảnh khắc chuyển từ tin nhắn sang cuộc gọi, pose Gemma hơi bất ngờ. Giữ opening D làm mốc; chờ duyệt revision trước khi thay.
- **Voice và Foley.** Thiếu take cho các lượt sửa trong [bản bàn đọc](#ghi-chú-bàn-đọc-s04s09). Cần audition stock cho tiếng đặt tách, tap/scroll, tiếp xúc quai gốm, bát mì, bước ngoài phố và mở sổ; cue nào không có take đúng thì gen/thu sau. [Danh mục theo cue](#55-đường-cong-âm-thanh-v210)

Khi đặt tranh, lấy nguyên art profile ZUP-01, approved master, canon/diễn xuất của đúng cut và continuity từ các khung liền kề. Wireframe Owner đính kèm là mẫu bố cục. [Prompt Kit và nguồn chuẩn](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md)

### 6.2b. Manifest artwork cho production

**Trạng thái các ID dưới đây: chờ asset.** Ref mặt và cá tính lấy từ [Gemma](../../../Channel/characters/gemma/dossier/gemma_dossier_main.jpg) và [Cap](../../../Channel/characters/cap/dossier/cap_dossier_main.jpg). Ref bối cảnh theo từng ID. Khi gen, dán nguyên [Primary Art Direction ZUP-01](../../../Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#20-primary-art-direction--cinematic-master-frame) trước prompt của shot. Giữ nhận diện, pose, hướng nhìn, ánh sáng có nguồn và vật liệu theo master. Giao 16:9 có dư mép an toàn cho crop. Khung nào tách lớp cần giữ cùng tỷ lệ và điểm đặt. Chữ checklist và biển dựng ghép.

#### ART-04-01 · S04a–b · Match cut

- **Ref và continuity.** `MF-01` cho đồ đi chơi, tóc; `MF-04B` cho phòng đêm và đồ ngủ. Cùng máy, búi tóc và vị trí đầu cho hai pose.
- **Prompt.** “Create a matched pair of medium-wide locked-camera frames. First, adult Gemma lowers the phone by her apartment doorway, still dressed to go out, shoulders softly falling. Second, at later dusk, match her head and elaborate black-and-raspberry bun in screen space as she now sits in pajamas holding instant noodles. Let her small smile sell the contrast. Keep usable space for a rain-window or bowl inset and preserve complete eyes, mouth and chin. Keep rain out of the first state.”

#### ART-04-02 · S04b–c · Kính đêm, mì và tiếng cười

- **Ref và continuity.** `MF-04` và `MF-04B`. Giữ cùng cửa sổ, đèn phòng, vị trí sofa và bát.
- **Prompt.** “Produce a separate night-window insert with street lights and rain restricted to glass, a close bowl insert as Gemma settles, and a medium close-up from the TV side. In that close-up show adult Gemma first suppressing a laugh and then dropping her shoulders in genuine comfort. Match bun, pajamas and bowl. Place motivated cool television highlights and warm lamp shadows, keep steam off the face, and leave room around eyes and chin.”

#### ART-05-01 · S05a–d · Tách của Gemma và phản ứng Cap

- **Ref và continuity.** `MF-05A` cho mặt tiền; `MF-05` cho bàn và eyeline. Tách Gemma, tách Cap, hướng cửa và ánh sáng cố định giữa các trạng thái.
- **Prompt.** “In the approved morning café, keep a matching two-shot of Gemma and Cap at the same table. Cap quietly slides her usual coffee into reach, with mild dry amusement rather than a broad smile. Provide a table-level cup insert and the two reverse reactions: Gemma's surprised eyes brighten and Cap releases his shoulders with a restrained smile after her Friday story. Keep both faces out of the cup-inset region and maintain all hands, cups and screen direction.”

#### ART-06-01 · S06a–b · Checklist trên điện thoại

- **Ref và continuity.** `MF-05` và `MF-06` cho outfit, quán và tách. Điện thoại Gemma phải cùng vỏ dùng tại S07 và S09. Màn hình để ghép chữ.
- **Prompt.** “Frame an adult café two-shot with Gemma engaged and confidently rotating her smartphone toward Cap as he sets down a cup. Use the same seating and daylight as the café master. Provide a clean over-the-table phone insert, blank screen ready for an editable checklist, and two thumb positions for a scroll. Leave overlap room over the tabletop and costume, clear of both faces. The plan is on a phone, never on paper.”

#### ART-06-02 · S06c–d · Deadpan và hưởng ứng

- **Ref và continuity.** Cặp reverse cùng trục `MF-06`; từ ART-06-01 giữ tay, tách và hướng máy.
- **Prompt.** “Draw a fixed-camera paired close-up of Cap, rectangular glasses and quiet Dark Academia styling, first looking down toward the phone, then up with an almost unchanged deadpan face. Draw Gemma's matching reverse, eyes amused as she pretends to find room for breathing, and an understated Cap reaction with the eyebrow barely shifting. Preserve mostly still silhouettes and breathing room around each face. Finish with Gemma touching the first checklist item and Cap giving one small nod.”

#### ART-07-01 · S07a–c · Gallery và chuyển điểm nhìn

- **Ref và continuity.** `MF-07` cho mặt tiền. Chốt hướng Cap nhìn từ gallery ra phố trước khi gen ART-08-01.
- **Prompt.** “Build a wide arrival and a matched halted pose on the same sidewalk. Gemma steps ahead then stops on seeing the closed door; Cap remains just behind. Produce a clean sign insert in the same perspective, a close Gemma looking from sign to her phone, and a Cap reverse first reading her disappointment then looking across the street with quiet curiosity. Keep the opposite market outside the initial frame and leave the sign face blank for compositing.”

#### ART-08-01 · S08a–b · Reveal và montage chợ

- **Ref và continuity.** `MF-08A` cho chợ, `MF-07` cho phía gallery. Reveal trước thoại quầy, cùng trời và quần áo.
- **Prompt.** “Open a bright but controlled afternoon art market in an over-the-shoulder wide from the shaded gallery side, with a clear street crossing, sunlit cloth flags, layered stalls and distinct handmade textures. Provide a wide from within the market and separate discovery frames for moving fabric, handcrafted objects, Gemma's eyes lighting up and Cap turning toward the pottery stall. Keep a spatial eyeline between cuts. For cloth motion provide a clean static plate and cloth layer only if independent timing is needed.”

#### ART-08-02 · S08b–c · Gốm và poster

- **Ref và continuity.** `MF-08A/B` cho quầy, bản in và vị trí hai người. Poster giữ mẫu và bao gói qua S09.
- **Prompt.** “At the approved market, show adult Cap seriously testing the handle of a small handmade ceramic mug. Deliver a clean insert of hand and handle plus Gemma's amused reverse as she teases him. Match the market's sunlight. Then provide the poster Gemma points to and a matched two-shot after she gets that exact print, including its wrap. Let composition lead from the object to their reactions and keep framing as complete story plates.”

#### ART-09-01 · S09a–b · Máy vào túi

- **Ref và continuity.** `MF-09` cho phố và trang phục; ART-06-01 cho vỏ máy, ART-08-02 cho cuộn poster.
- **Prompt.** “Compose a walking two-shot where Gemma holds the rolled poster in one hand and opens the same phone checklist with the other. Create an insert in three continuous poses: lit screen in hand, screen locked and phone crossing the pocket opening, then hand released. Preserve grip, phone orientation and sleeve folds. Keep the rolled print in the other hand. Deliver a pocket-front matte only if separate occlusion is needed.”

#### ART-09-02 · S09c–d · Miếng hài về kem và wide kết

- **Ref và continuity.** `MF-09` và ART-09-01. Giữ tay rảnh, quần áo, cuộn poster, tốc độ bước và ánh chiều.
- **Prompt.** “Use a matched eye-level walking two-shot across four restrained performance states: Gemma asks about ice cream, Cap raises an eyebrow, Gemma answers with a mischievous smile, and Cap lets a small smile escape. Keep the same camera, silhouettes and background across states, with subtle face and shoulder variation. Finish in a wider rear view of both friends walking on, leaving room in the street ahead and keeping the same print visible.”

**Clearance trước khi nhập production.** Mỗi file nhận về cần xác minh nguồn gốc, quyền sử dụng, ref đã dùng và tác giả công đoạn; rà giải phẫu tay, hướng sáng, phối cảnh, eyeline, trang phục và đúng crop. Tài sản layout thử chỉ dùng để xem nhịp.

### 6.3. Khả năng dựng và cách kiểm

- **Có sẵn.** Hard cut, hold và cặp pose dựng trực tiếp cho match cut `S04b`, deadpan `S06c`, mắt Cap `S07c`. Inset/polygon và chuyển split được triển khai trong [comic_factories.py](../../../../../../tools/vidkit/vidkit/project/impl/comic_factories.py). Dùng cho panel hồi tưởng hoặc chi tiết khi test cho thấy điểm nhìn rõ. Cue thoại, ambience và SFX bám mã cut trong [audio design](06b_AUDIO_DESIGN.md).
- **Gap có điều kiện · S09b.** Nếu animatic cần thấy điện thoại đi mượt dưới tay và qua miệng túi trong một cut, [MaskedLayer](../../../../../../tools/vidkit/vidkit/scene/impl/masked_layer.py) dùng ảnh mask hoặc hộp tĩnh; [intent_wiring](../../../../../../tools/vidkit/vidkit/project/impl/intent_wiring.py) dựng mask từ cấu hình hộp/subject. Chưa thấy hook mask theo pose tay trong đường này. Thử hai hoặc ba pose vẽ rõ tay/điện thoại/miệng túi trước. Nếu cú cất vẫn khó đọc hoặc mất nhịp, dùng compositing clip alpha với lớp miệng túi ở trên hoặc đặc tả mask theo từng trạng thái: pose, matte, cue, trật tự lớp; kiểm đầu–giữa–cuối ở 16:9 và điện thoại. Tiêu chí là người xem thấy điện thoại thực sự vào túi trước callback “Let's play it by ear”.
- **Animatic.** Sau khi revision kịch bản được table read và có take tương ứng, ráp §5.2 bằng hình phác và thoại mới, ghi điểm người xem nhận ra chuyện gì vừa đổi. Xem nối `S06c–S08b` để kiểm nhịp deadpan, biển và trục đường; xem `S09a–d` để bảo đảm lựa chọn của Gemma đọc được bằng hình. Chốt timing theo kết quả xem, sau đó kiểm crop, eyeline, continuity và split-attention trên bản xuất có tiếng.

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

**Trạng thái cập nhật (2026-12-06):** Đã đối chiếu shot, ảnh nguồn, thoại và cửa sổ clip v2. Bản dựng v2 `fca566125e24` và đợt Round 2 PASS là hồ sơ kiểm kỹ thuật lịch sử. Owner yêu cầu sửa hướng đạo diễn trước khi nghiệm thu trải nghiệm xem.

**Bằng chứng cần trình Owner:** Opening D là mốc bố cục. [Animatic v2.7 có thoại, nhạc và SFX](../owner-review/storyboard-v2.6/pilot01-animatic.mp4) chỉ dùng để đối chiếu bản cũ. Bản v2.10 cần kiểm thoại mới, panel và cue toàn tập trên điện thoại sau khi có nguồn. QG-6 và Human Gate của bản ráp lại còn mở.

---

## 8. Revision Notes — v2.0 → v2.1

| Nội dung | Thay đổi |
|---|---|
| Generation plan | 10 ảnh cứng → 11 output mục tiêu, tách MF-03A/B; cho phép bỏ/ thêm có lý do. |
| Master frame | Phân biệt `NEUTRAL`, `COMIC_PAGE` và `Screen State`. |
| S03 | Hai ảnh riêng, split và lịch do editor; không mưa trong lúc xin dời lịch. |
| S04 | Page chéo có dụng ý, không áp split lần hai; dùng contrast đồ đi chơi/đồ ngủ. |
| S05/06 | Khóa continuity café, dùng cùng điện thoại và checklist. |
| S07 | Biển trống trong ảnh, chữ vector và reveal theo nhịp. |
| S08 | Montage khám phá có tiến triển, không kéo pan một frame suốt 30s. |
| S09 | Giữ print/outfit, thấy hành động cất điện thoại và callback. |
| S10 | Viewer POV, 7s free response, đáp mẫu sau khoảng chờ, giọng theo 05. |
| QA | Thêm ref lock, crop test, assembly test và điều kiện tạo asset bổ sung. |
| Gate | Đề xuất REVIEW REQUIRED / READY FOR VISUAL SPIKE; trạng thái chính thức do quy trình repo xác nhận. |

**v2.5:** §3 giữ timeline v2 làm mốc kiểm, §5 thay bảng screen-state bằng beat sheet và §6 chuyển sang dựng thử từ artwork có sẵn.

**v2.6:** Thiết kế lại S04–S09 theo thứ tự CH-7. Yêu cầu diễn xuất đi trước quyết định artwork và cách dựng.

**v2.7:** Bổ sung chỉ đạo từng cut và cue chuyển phần theo review v2.6. Các pose bắt buộc trong §6.2 vẫn là ưu tiên artwork tiếp theo.


**v2.8:** Dialogue & Character Performance Pass từ review v2.7 của Owner. Giữ chỉ đạo hình và chuyển phần; thêm lượt phản ứng, câu dẫn và khoảng lặng theo canon. Mốc 7:14 của Owner là phân bổ tham khảo, thời lượng chốt theo table read và thoại. Trước khi khóa artwork hoặc cue dựng, đồng bộ revision 05 và rà beat 04, Audio Design, năm cụm, mốc replay/recall, transcript, episode-learning, Passive Listening và Booklet. Đối chiếu QG-6 bằng mạch tương tác, phân biệt cá tính qua giọng và khả năng hiểu cụm qua ngữ cảnh.

**v2.9:** Đồng bộ mục 5.1 với các mốc đã dựng của opening bản D và ghi cách kiểm mặt qua từng trạng thái panel.

**v2.10:** Thêm state panel cho 21 cut S04–S09, chỉnh các lượt thoại để bàn đọc, ghi cue đồng bộ và source còn thiếu. [Owner review](#9-owner-review-v29)

## 9. Owner review v2.9

### Bản thử S06

- [MP4 thử bố cục S06](../owner-review/storyboard-v2.9/s06-layout-test.mp4) dài 14,49 s. Tranh `MF-06` và thoại T07–T09 là nguồn thử hiện có. Ô điện thoại là sơ đồ kiểm dàn trang. Thử được hai cấp checklist, reset Cap, một giây trước đầu take T08 và ô phản ứng. Những câu “When do we breathe?” và “Wait. I can fit that in.” chờ take mới.
- [Timeline Vidkit](../owner-review/storyboard-v2.9/s06-layout-test.json) dùng polygon, inset và khoảng hoạt động theo cue. Kiểm trên frame đã render và giải mã trọn MP4. Năm test hiện có của comic timeline và hình học panel đã đạt. Chưa cần thêm engine để kiểm phương án S06.
- [Source thiếu theo cảnh](#62a-source-còn-thiếu--gen-hoặc-thu-sau) và [cue âm theo v2.10](#55-đường-cong-âm-thanh-v210). Chờ bàn đọc bằng giọng, take thoại mới và artwork diễn xuất trước khi ráp lại S04–S09 và toàn tập. QG-6 còn mở.

#### Asset register · Nguồn bản thử S06

| ID | File | Source | Licence |
|---|---|---|---|
| VA-01 | `../assets/audio/lines/T07_gemma_b05_plan.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-02 | `../assets/audio/lines/T08_cap_b05_ear.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-03 | `../assets/audio/lines/T09_gemma_b05_fair.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-04 | `../assets/audio/music/BGM-01_urban-acoustic-warm_30s.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-05 | `../assets/audio/sfx/SFX-05_cafe-ambience_take2.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-06 | `../assets/audio/sfx/opening-glasses-click.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-07 | `../assets/audio/sfx/opening-star-tap.mp3` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-08 | `../assets/images/MF-06_cafe-overplanned.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-09 | `../owner-review/storyboard-v2.9/layout-test/CapPayoff.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-10 | `../owner-review/storyboard-v2.9/layout-test/CapReset.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-11 | `../owner-review/storyboard-v2.9/layout-test/GemmaLeft.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-12 | `../owner-review/storyboard-v2.9/layout-test/GemmaPayoff.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-13 | `../owner-review/storyboard-v2.9/layout-test/PhoneSix.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-14 | `../owner-review/storyboard-v2.9/layout-test/PhoneThree.jpg` | Pilot 01 production asset or layout test graphic | In-house or existing stock |
| VA-15 | `../owner-review/storyboard-v2.9/layout-test/paper.png` | Pilot 01 production asset or layout test graphic | In-house or existing stock |

### Hình Owner gửi

![01-score](../owner-review/storyboard-v2.9/images/01-score.png)

![02-s06-setup](../owner-review/storyboard-v2.9/images/02-s06-setup.png)

![03-s06-escalation](../owner-review/storyboard-v2.9/images/03-s06-escalation.png)

![04-s06-deadpan](../owner-review/storyboard-v2.9/images/04-s06-deadpan.png)

![05-s06-payoff](../owner-review/storyboard-v2.9/images/05-s06-payoff.png)

![06-s04-s09-choreography](../owner-review/storyboard-v2.9/images/06-s04-s09-choreography.png)

![07-sound-curve](../owner-review/storyboard-v2.9/images/07-sound-curve.png)

### Nội dung review nguyên văn

<details>
<summary>Mở toàn văn Owner review</summary>

Tui đã đọc hết 06_VISUAL_STORYBOARD.md v2.9. Bản này tiến bộ khá rõ về tư duy đạo diễn, diễn xuất nhân vật và cách tổ chức production. Tuy nhiên, sau khi đối chiếu với những gì chúng ta vừa nghiên cứu từ Microfaun, tui vẫn thấy một vấn đề lớn:

AI đã nâng cấp kịch bản và storyboard theo hướng điện ảnh, nhưng chưa áp dụng đầy đủ ngôn ngữ Dynamic Motion Comic cho toàn bộ câu chuyện.

Opening bản D đã đi theo hướng này, trong khi S04–S09 vẫn chủ yếu được mô tả bằng wide shot, medium shot, close-up, hard cut và reaction hold. Nếu triển khai máy móc, nửa sau video vẫn có nguy cơ trở lại thành trình chiếu tranh minh họa có thoại.
1. Đánh giá tổng thể v2.9
Ý đồ đạo diễn

8.5/10




Cá tính Gemma & Cap

8.5/10




Hội thoại tự nhiên

8/10




Ngôn ngữ điện ảnh

8/10




Dynamic Comic & Panel Direction

6.5/10




Sound Design Direction

7.5/10




Thiết kế trải nghiệm học

7.5/10




Khả năng đưa vào production

7/10





Đánh giá thiết kế storyboard7.7/10


REVIEW REQUIRED


Đây là điểm đánh giá tài liệu thiết kế, chưa phải điểm chất lượng video thực tế. File xác nhận thoại mới S04–S09 vẫn là đề xuất để table read, chưa thay thế thoại đã thu và QG-6 vẫn mở.
Pasted text(20261207-164850).txt

2. Những điểm AI đã làm đúng
2.1. Bắt đầu hiểu diễn xuất thay vì chỉ minh họa lời thoại
Đây là thay đổi đáng giá nhất.

Ví dụ ở S06c:
Cap: When do we breathe?

Gemma: Oh. I can add that.

(Cap im lặng một nhịp.)

AI đã biết sử dụng khoảng lặng, ánh mắt và sự tương phản tính cách để tạo tiếng cười, thay vì chỉ cho nhân vật đọc lời thoại.
Pasted text(20261207-164850).txt

Tương tự, cảnh Cap đánh giá quai cốc ở chợ nghệ thuật cũng rất tốt. Cap bắt đầu có sở thích và hành động độc lập, không còn chỉ tồn tại để dạy Gemma một bài học.
2.2. Không còn quá phụ thuộc vào artwork có sẵn
Quy trình mới đã xác định đúng thứ tự:
Directorial Intent
Muốn khán giả cảm thấy điều gì?

Character Performance
Nhân vật hành động và phản ứng thế nào?

Visual & Audio Direction
Bố cục, panel, góc máy, âm thanh và nhịp dựng

Artwork Requirements
Xác định hình ảnh và asset thực sự cần thiết

Vidkit Implementation
Triển khai hoặc phát triển capability còn thiếu

Điều này phù hợp với nguyên tắc không thỏa hiệp chất lượng sáng tạo chỉ để tận dụng ảnh cũ hoặc giới hạn kỹ thuật hiện tại.
3. Vấn đề lớn nhất: Thiếu Comic Panel Choreography
Ở opening bản D, AI đã mô tả được:
- Panel chen vào khung đang tồn tại.
- Hai panel cũ thu về một phía.
- Panel quan trọng mở rộng.
- Reset trang theo nhịp cảm xúc.
- Inset xuất hiện đồng bộ với tiếng động.
Đây chính là hướng chúng ta cần.
Pasted text(20261207-164850).txt

Nhưng tại S04–S09, AI chưa thiết kế ngôn ngữ này với mức độ tương đương.
Ví dụ: S06 — Gemma lên kế hoạch quá mức
Theo storyboard hiện tại, cảnh này chủ yếu sử dụng two-shot, insert điện thoại và reverse shot.

Tui sẽ đạo diễn thành một trang truyện động như sau:
State 01 — Setup

Khung lớn Gemma hào hứng đưa điện thoại cho Cap. Nhạc nhẹ, tiếng cốc đặt xuống.

State 02 — Escalation

Panel điện thoại chen từ bên phải. Checklist tiếp tục kéo dài khi Gemma bổ sung địa điểm. Tiếng scroll, tap và nhịp nhạc tăng nhẹ.

State 03 — Deadpan

Reset toàn bộ trang. Chỉ còn cận mặt Cap. Nhạc dừng, không có hiệu ứng thừa. Giữ khoảng 0,8–1,2 giây để thử điểm rơi.
When do we breathe?

State 04 — Payoff

Gemma nhìn xuống máy như sắp thêm một mục mới. Panel phản ứng Cap xuất hiện sau đó, giữ vẻ mặt bất lực.

Gemma: "Wait. I can fit that in."

Giữ một nhịp trước khi Cap đáp.

Đây là wireframe minh họa bố cục, không phải artwork cần gen.

Điểm khác biệt là trang truyện thay đổi cùng diễn biến tâm lý, chứ không chỉ chuyển qua lại giữa các ảnh.
4. Những cảnh nên bổ sung chỉ đạo Dynamic Comic
Cảnh	Ngôn ngữ dựng đề xuất
S04 — Tối thứ Sáu	Match cut từ trang phục đi chơi sang đồ ngủ. Inset mưa, bát mì, ánh TV. Mở rộng thành khung sofa thư giãn.
S05 — Café	Establishing two-shot, inset tách cà phê, reaction panel, hồi tưởng nhỏ về mái tóc tối qua.
S06 — Overplanning	Checklist chen vào trang, tăng mật độ, reset sang deadpan của Cap.
S07 — Gallery đóng cửa	Khung rộng → inset biển CLOSED → khung phản ứng Gemma → mở góc nhìn Cap.
S08 — Art Market	Khung reveal lớn, montage khám phá bất đối xứng, insert quai cốc và poster.
S09 — Callback	Inset điện thoại, cận thao tác cất máy, trở về two-shot rồi giải phóng toàn bộ trang thành wide shot kết.

Kỳ vọng
Thất vọng
Khám phá

Ví dụ S07–S08: thay đổi kích thước, mật độ và màu sắc trang truyện theo cảm xúc.
Không cần biến mọi cảnh thành nhiều panel. Những khoảnh khắc chân thành, khoảng lặng và câu kết vẫn có thể dùng một tranh hoàn chỉnh. Chính sự tương phản giữa bố cục phức tạp và khung hình yên tĩnh mới tạo ra nhịp điệu.
5. Review thoại mới
Thoại lần này tốt hơn nhiều. Tuy nhiên, một số đoạn vẫn có thể tự nhiên và sắc nét hơn.
S05a — Cap nhớ món cà phê
Bản hiện tại khá đúng tính cách, nhưng tui muốn Cap thể hiện sự quan tâm bằng chi tiết cụ thể hơn.
Gemma: Morning! Wait—you got me coffee?

Cap: Your usual.

Gemma: You remembered!

Cap: It's the same order every Saturday.

Gemma: Okay, let me feel special for a second.

Cap: Take your time.

Cap không cần nói rằng anh quan tâm. Hành động và câu đùa tự thể hiện điều đó.
S05c — Kể lại buổi tối
Câu "After all that time getting ready?" trong tài liệu hơi thiếu cơ sở nếu Cap chưa biết Gemma đã chuẩn bị lâu thế nào. Câu "I even kept my hair like this" cũng phụ thuộc vào continuity mái tóc sáng thứ Bảy.
Pasted text(20261207-164850).txt

Có thể sửa thành:
Cap: So, what did you end up doing?

Gemma: I ended up eating noodles and watching movies in my pajamas.

Cap: Sounds nice.

Gemma: Oh, it was. Full makeup, fancy hair... and instant noodles.

(Cap smiles.)

Gemma: Honestly, it was pretty chill.

Miếng hài đến từ sự đối lập giữa ngoại hình chuẩn bị đi chơi và bát mì.
S06c — Lịch trình quá mức
Cap: When do we breathe?

Gemma: Wait. I can fit that in.

(Gemma giả vờ tìm một khoảng trống trong lịch.)

Cap: Gemma.

Gemma: What?

Cap: Let's play it by ear.

Gemma: Fine. But the art exhibit first?

Cap: Deal.

Ở đây Gemma hiểu Cap đang đùa và cố tình hưởng ứng. Như vậy cô vẫn thông minh, sáng tạo và tinh nghịch, thay vì bị biến thành một nhân vật ngốc nghếch để tạo hài.
S08b — Cap chọn cốc
Đây là một trong những cảnh mới tui thích nhất.
Gemma: Another coffee mug? How many do you have now?

Cap: Six.

Gemma: Exactly.

Cap: This one has a better handle.

(Gemma nhìn chiếc quai, rồi nhìn Cap.)

Gemma: Incredible. Life-changing.

Cap: I thought so.

Đoạn này giúp Cap có cá tính hài hước riêng và Gemma cũng có cơ hội trêu ngược lại anh.
S09 — Câu kết
Giữ gần như nguyên bản.
Gemma: Yeah! Let's play it by ear.

Cap: Now we're talking.

Gemma: But can we get ice cream?

Cap: That's not a plan?

Gemma: It's an idea!

Cap: Fair enough.

Đây là callback tốt vì Gemma có sự phát triển nhưng không đánh mất bản chất. Không cần thêm lời dẫn giải thích bài học cuộc sống.

Những đoạn thoại trên là đề xuất để bàn đọc, không phải yêu cầu thay toàn bộ thoại đã duyệt.
6. Sound Design cần thêm một tầng chỉ đạo
Tài liệu hiện tại đã biết dùng ambience, Foley, BGM, SFX và khoảng lặng. Nhưng cần xác định đường cong âm thanh của toàn bộ câu chuyện, thay vì chỉ xử lý âm thanh riêng lẻ từng cut.
Sound & Emotional Direction
Đường cong năng lượng đề xuất, không phải dữ liệu âm lượng hay timeline đã đo.
Khoảnh khắc	Sound direction
Chuẩn bị đi chơi	Indie-pop, Foley theo nhịp montage.
Ping	Cắt đà nhạc, giữ tiếng thông báo nổi bật.
Hụt hẫng	Room tone, mưa xuất hiện sau khi thời gian chuyển.
Sofa	Tiếng mì, TV xa, nhạc ấm và thư giãn.
Café	Chuông cửa, tiếng cốc, ambience trò chuyện nhẹ.
Checklist	Scroll, tap, nhịp âm thanh tăng dần.
Deadpan	Chủ động rút nhạc và FX.
Gallery	Tiếng bước chân dừng, nhạc mất đà.
Market reveal	Ambience chợ dẫn vào trước hình, mở rộng không gian âm thanh.
Callback	Motif opening trở lại với sắc thái thư thái hơn.
Notebook	Tiếng mở trang giấy, chuyển sang một thế giới âm thanh khác.

Tui cũng muốn AI phân biệt comic accent với environmental realism. Tiếng đặt cốc, gió, mưa, hơi nước, ánh sáng TV và bụi trong nắng khiến thế giới có sức sống; radial lines, impact frame, panel slam và comic SFX tạo chất truyện tranh. Hai nhóm bổ trợ nhau nhưng không cần xuất hiện đồng thời.
7. Các vấn đề cần sửa trước khi production
Mức độ	Vấn đề
Blocking	S04–S09 chưa có thiết kế panel choreography chi tiết tương đương opening D.
Blocking	Chưa table read và đồng bộ thoại mới với 04, 05, audio, replay, recall, Passive Listening và Booklet.
Blocking	Trình tự nhận tin nhắn → gọi điện → hội thoại chưa hoàn toàn rõ. Tài liệu đã đề xuất sửa nhưng còn chờ duyệt.
Needs fixing	S04a đưa mưa vào ngay sau cuộc gọi, cần dấu hiệu thời gian rõ để không gây hiểu nhầm về rain check.
Needs fixing	Chưa có runtime mới của toàn tập sau khi mở rộng hội thoại; cần đo bằng animatic có tiếng.
Needs fixing	Thứ tự Notebook và Listen Again chưa được mô tả thống nhất giữa timeline cũ và phương án chuyển phần mới.
Needs fixing	Summary, Recall và POV cần kiểm tra thời gian đọc, khoảng tự trả lời và mức độ lặp nội dung trên video thật.
Minor	Một số nội dung lịch sử và chỉ đạo hiện hành còn đan xen, dễ khiến AI lấy nhầm timing hoặc phiên bản.

Ngoài ra, bản D được ghi là 960×540, dài 45,42 giây và vẫn có pose phản ứng điện thoại tạm. Không nên coi đây là bằng chứng rằng artwork production Full HD và toàn bộ diễn xuất đã đạt.
Pasted text(20261207-164850).txt

8. Chỉ thị gửi AI phụ trách production
Tui nghĩ nên gửi trực tiếp yêu cầu dưới đây, thay vì để AI tiếp tục chỉ audit hoặc bổ sung quy tắc chung.
DIRECTOR'S REVISION ORDER — Storyboard v2.10
Objective
Nâng cấp toàn bộ Story Experience S04–S09 lên chất lượng đạo diễn tương đương hoặc vượt opening bản D.

Sản phẩm mục tiêu là Cinematic Dynamic Motion Comic, không phải slideshow minh họa có thoại, cũng không phải video bài giảng trang trí bằng tranh truyện.
1. Dynamic Comic Direction Pass
Thiết kế lại cách trình bày từng cut theo nhiệm vụ kể chuyện và cảm xúc.

Nghiên cứu các kỹ thuật sau và áp dụng có chủ đích:
- Progressive panel reveal.
- Overlapping panels.
- Dynamic panel resizing.
- Asymmetric comic composition.
- Detail inset.
- Reaction panel.
- Panel expansion to full bleed.
- Page reset.
- Match cut.
- Visual anticipation, reveal và payoff.
- Negative space và silent reaction.
Với mỗi chuỗi panel động, phải xác định cụ thể các screen state, vùng ảnh, thứ tự xuất hiện, vùng chồng lấn, điểm nhìn, chuyển động, cue âm thanh và thời điểm reset.

Không chỉ ghi chung chung rằng có thể dùng inset, split hoặc comic FX.

Không áp dụng một bố cục lặp lại máy móc cho mọi cảnh. Khung tranh hoàn chỉnh vẫn được ưu tiên ở những khoảnh khắc mà sự tĩnh lặng có giá trị kể chuyện.
2. Character Performance & Dialogue Pass
Thực hiện table read toàn bộ câu chuyện theo Character Bible của Gemma và Cap.
- Gemma: giàu năng lượng, sáng tạo, tinh nghịch, biết hưởng ứng và phản ứng tự nhiên.
- Cap: điềm tĩnh, thực tế, quan tâm qua hành động, dry humor.
- Hai nhân vật phải có sáng kiến và khả năng tạo hài riêng.
- Bổ sung lời thoại kết nối khi thực sự cần thiết.
- Không biến Gemma thành nhân vật ngốc nghếch hoặc Cap thành người giảng đạo.
- Giữ đủ năm learning targets và ngữ cảnh tự nhiên.
- Không thay đổi cấu hình giọng đã duyệt.
3. Environmental & Cinematic Effects Pass
Thiết kế môi trường có sức sống bằng ánh sáng có nguồn, bụi trong vùng sáng, mưa, hơi nước, ánh TV, gió, chuyển động hậu cảnh và camera có mục đích.

Comic FX, environmental FX và cinematic lighting phải có chức năng kể chuyện cụ thể.

Không sử dụng skeletal animation.
4. Sound Direction Pass
Xây dựng soundscape và đường cong năng lượng cho toàn bộ câu chuyện.

Định vị dialogue, BGM, ambience, Foley, event SFX, comic accent, audio transition và intentional silence theo từng cut.

Âm thanh phải tham gia kể chuyện, tạo kỳ vọng, ngắt nhịp, dẫn chuyển cảnh và thực hiện điểm rơi hài.
5. Production Execution
Không dừng ở audit, proposal hoặc mô tả capability.

Đối chiếu thiết kế với Vidkit, triển khai những kỹ thuật đã có, phát triển capability còn thiếu nếu cần thiết để đạt ý đồ đã duyệt, và kiểm tra bằng bản dựng thực tế.

Không giảm chất lượng đạo diễn vì muốn tận dụng artwork cũ, tiết kiệm số lượng ảnh hoặc tránh phát triển kỹ thuật mới.

Chỉ tách asset khi thành phần đó thực sự cần điều khiển độc lập. Ưu tiên artwork hoàn chỉnh cho những khung không cần tách lớp.
6. Required Deliverables
- Storyboard v2.10 với Dynamic Comic Direction chi tiết.
- Revised dialogue và kết quả table read.
- Screen-state sequence cho từng cảnh cần bố cục động.
- Audio cue sheet có mốc đồng bộ.
- Artwork manifest và prompt pack cho các hình còn thiếu.
- Vidkit implementation và test cần thiết.
- Directorial Animatic S04–S09 có thoại, BGM, SFX và chuyển cảnh thực tế.
- Bản animatic toàn tập để kiểm tra pacing, chuyển phần và trải nghiệm học.
Giữ opening D làm baseline so sánh. Không tự ý thay đổi phần đã được Owner duyệt.

QG-6 vẫn mở cho đến khi Owner nghiệm thu trải nghiệm nghe nhìn thực tế.




9. Kết luận
Tui không nghĩ cần phá bỏ storyboard v2.9. Phần phát triển nhân vật, mạch truyện, continuity và định hướng sản xuất đã có nền tảng khá tốt.

Cái còn thiếu là một lượt Directorial Choreography Pass thực sự.

Hiện tại AI đã biết khá rõ câu chuyện cần kể gì, nhưng chưa thiết kế đủ chi tiết câu chuyện sẽ sống như thế nào trên màn hình.

Và tiêu chuẩn cuối cùng tui muốn đặt cho AMN-15 là:

Ngay cả khi người xem không có nhu cầu học tiếng Anh, họ vẫn muốn xem Gemma và Cap sẽ làm gì tiếp theo.

Khi đạt được điều đó, phần giáo dục mới thực sự trở thành lợi thế của kênh, thay vì là lý do duy nhất để khán giả tiếp tục xem.

</details>

## 10. Owner review v2.10

Đã chốt hướng sáng tạo để sản xuất. Mục 5.2 ghi bốn thay đổi có ảnh hưởng đến animatic. Các ảnh dưới minh họa nguyên tắc bố cục. QG-6 còn mở.

- Giữ gag mái tóc và bát mì ở S04 trước lời Gemma.
- Giữ deadpan S06, thêm cầu nối ngắn trước CK-05.
- Đưa market reveal và montage lên trước đối đáp tại S08.
- Đổi pose theo lượt thoại về kem ở S09, kết bằng wide.

![S06 · Setup, Escalation, Deadpan và Payoff](../owner-review/storyboard-v2.10/images/01.png)

![S04 · Match cut đồ đi chơi sang bát mì](../owner-review/storyboard-v2.10/images/02.png)

![S08 · Từ gallery đóng cửa đến chợ nghệ thuật](../owner-review/storyboard-v2.10/images/03.png)

### Bản dựng thử v2.10

- [S04–S09 có tiếng](../owner-review/storyboard-v2.10/s04-s09-rehearsal.mp4), 1:00.63, 960×540, 30 fps, hash `208d0d987d3b`.
- [Animatic toàn tập bắt đầu bằng opening D](../owner-review/storyboard-v2.10/pilot01-directorial-rehearsal.mp4), 4:20.61, 960×540, 30 fps, hash `54f0c1f4bdaf`.
- [Timeline phần sau opening](en/timeline.directorial-proof.json). Mốc trong timeline tính từ đầu S04, cộng 45,40 s khi đối chiếu MP4 toàn tập. Vidkit giải 128 clip, 0 lỗi. Hai MP4 giải mã hết hình và tiếng, giữ phụ đề dạng track.

Nhịp đã thử trên hình thực gồm cửa sổ mưa chen qua sofa, ô tách, checklist tích lũy, reset mặt Cap và trở về hai ô, biển đóng, reveal chợ và khoảng khám phá dài hơn trước câu Gemma. Bản dựng dùng BGM, ambience, Foley và take gốc. Ô checklist là sơ đồ, crop còn lấy từ tranh tờ lịch giấy. Hình đang có chưa kể đủ match cut trước/sau S04, Cap thử quai gốm, Gemma cất máy và bốn pose đùa về kem. Các source này và các take thoại mới còn chờ theo §6.2b. Chưa có table read bằng giọng nên chưa chốt điểm rơi, runtime của thoại mới hoặc QG-6.

<details>
<summary>Mở toàn văn Owner review</summary>

Tui đã review `06_VISUAL_STORYBOARD.md v2.10` và đối chiếu trực tiếp với những yêu cầu ở lần review v2.9.

**Bản này đã đi đúng hướng. Tui không muốn AI tiếp tục sửa storyboard một cách dàn trải nữa. Nên chuyển trọng tâm sang thực thi và kiểm chứng bằng animatic.**

AI đã bổ sung panel choreography cho 21 cut từ S04–S09, sửa hội thoại theo tính cách nhân vật, xây dựng đường cong âm thanh và thực hiện một bản thử layout S06 dài 14,49 giây. Tuy nhiên, bản thử vẫn sử dụng thoại cũ và artwork tạm, chưa phải bản diễn xuất mới hoàn chỉnh.&#x20;

Pasted text(20261207-170614).txt



## **1. Đánh giá tiến triển**

Storyboard v2.9

# **7.7/10**

Storyboard v2.10

# **8.6/10**

Tiêu chí

v2.9 → v2.10

Ý đồ đạo diễn

8.5 →

9.0

Cá tính nhân vật

8.5 →

9.0

Hội thoại tự nhiên

8.0 →

8.5

Ngôn ngữ điện ảnh

8.0 →

8.5

Dynamic Comic & Panel Direction

6.5 →

9.0

Sound Design Direction

7.5 →

8.5

Trải nghiệm học

7.5 →

8.0

Khả năng đưa vào production

7.0 →

8.0

Điểm đánh giá thiết kế trên tài liệu, chưa phải chất lượng MP4 thực tế.

| Hạng mục                    | Quyết định đề xuất            |
| --------------------------- | ----------------------------- |
| Creative Direction          | APPROVE                       |
| Story & Character Direction | APPROVE                       |
| Dialogue                    | Table read required           |
| Dynamic Motion Comic        | Sẵn sàng dựng thử toàn truyện |
| Artwork                     | Cần sản xuất thêm             |
| QG-6                        | OPEN                          |

## **2. Những điểm AI đã thực sự cải thiện**

### **2.1. Bố cục truyện tranh bắt đầu có ngữ pháp riêng**

Đây là bước tiến lớn nhất. Các panel không còn đơn thuần xuất hiện lần lượt mà đã có nhiệm vụ dẫn dắt sự chú ý và cảm xúc.

S06 — Bố cục thay đổi theo cấu trúc của một miếng hài.

Đặc biệt, S06 đã có đủ bốn trạng thái như yêu cầu trước: thiết lập, tăng tiến, reset vào deadpan và payoff bằng reaction panel.

Đây mới là **animation của ngôn ngữ truyện tranh**, không nhất thiết phải animation cơ thể nhân vật.&#x20;

Pasted text(20261207-170614).txt



### **2.2. Đã khắc phục vấn đề Rain Check**

AI đã tách mưa khỏi thời điểm cuộc gọi. Chỉ khi cửa sổ tối hơn, đèn phố sáng lên và thời gian chuyển sang buổi tối thì mưa mới xuất hiện.

Chi tiết này tốt cả về storytelling lẫn phương pháp học tiếng Anh thông qua ngữ cảnh.

### **2.3. Hội thoại có chemistry giữa hai nhân vật**

Tui đặc biệt thích ba đoạn:

| Phân đoạn | Chất hài                                            |
| --------- | --------------------------------------------------- |
| Cà phê    | Cap nhớ sở thích của Gemma nhưng không làm quá lên. |
| Checklist | Cap châm biếm, Gemma hiểu và cố tình hưởng ứng.     |
| Quầy gốm  | Gemma có cơ hội trêu ngược lại Cap.                 |

Hai người đang dần trở thành một cặp nhân vật có thể phát triển qua nhiều tập, thay vì hai người đọc hội thoại mẫu để dạy tiếng Anh.

### **2.4. Sound Design đã có đường dây xuyên suốt**

AI đã bổ sung §5.5, trong đó âm nhạc, ambience, Foley và khoảng lặng được nối với từng sự kiện kể chuyện. Đây là điều v2.9 còn thiếu.&#x20;

Pasted text(20261207-170614).txt



## **3. Những điểm sáng tạo tui vẫn muốn nâng cấp**

Không cần sửa lớn. Chỉ có vài điểm đáng xử lý trước khi khóa artwork.

### **S04 — Gemma ở nhà: Thiếu một visual gag đủ mạnh**

Hiện tại Gemma nói ba lượt tự thoại:

> Well... there goes my Friday night.
>
> Wait... I still have noodles.
>
> Okay. Dinner, movie... perfect.
>
> Honestly? Not bad at all.

Thoại không sai, nhưng hơi giống nhân vật đang tự thuật cho khán giả nghe.

Tui sẽ để hình ảnh đảm nhận nhiều hơn.

Expectation — Lộng lẫy đi chơi

Reality — Lộng lẫy ăn mì

Giữ nguyên mái tóc cầu kỳ, nhưng match cut sang Gemma mặc đồ ngủ, ôm bát mì.

Cho người xem bật cười trước khi Gemma nói:

> **Gemma:** You know what? This isn't so bad.

Không cần nhân vật giải thích hết cảm xúc mà hình đã thể hiện được.

### **S06 — Cụm "Let's play it by ear" cần thêm một cầu nối**

Đoạn thoại hiện tại:

> **Cap:** Gemma.
>
> **Gemma:** What?
>
> **Cap:** Let's play it by ear.

Hay về nhịp hài, nhưng với đối tượng A2–B1, tui sẽ thử thêm một câu ngắn:

> **Cap:** We don't have to plan every minute. Let's play it by ear.
>
> **Gemma:** Okay, okay. But the art exhibit first?
>
> **Cap:** Deal.

Vừa tự nhiên, vừa giúp người học suy ra nghĩa của cụm từ mà không cần bước ra khỏi câu chuyện để giảng giải.

### **S08 — Chợ nghệ thuật nên là visual climax**

Tui thấy phần này vẫn hơi tập trung vào hội thoại ở quầy gốm và quầy poster.

Sau hai lần kế hoạch thất bại, chợ nghệ thuật cần mang lại cảm giác **mở ra một thế giới mới**.

Visual direction: từ bố cục chật, trầm và bế tắc sang không gian rộng, sáng, nhiều màu và đầy khả năng.

Đề xuất thêm một montage khám phá ngắn, trước khi hai người trò chuyện về cốc và poster:

- Cờ vải đung đưa trong nắng.
- Cận những sản phẩm thủ công.
- Gemma nhìn quanh, mắt sáng lên.
- Cap bị thu hút bởi quầy gốm.
- Tiếng nhạc đường phố, tiếng người và tiếng vật dụng tạo không khí.

Không cần thoại liên tục. Hãy cho khán giả tận hưởng địa điểm cùng nhân vật.

### **S09 — Kết thúc hay, nhưng cần bảo vệ diễn xuất**

Đoạn đùa về kem nên giữ nguyên. Tuy nhiên, storyboard dự kiến giữ seven dialogue turns trong một two-shot.&#x20;

Pasted text(20261207-170614).txt



Không nên sử dụng đúng một ảnh tĩnh cho toàn bộ đoạn đó. Có thể giữ nguyên bố cục nhưng thay đổi pose có kiểm soát.

Gemma đề nghị ăn kem → Cap nhướng mày → Gemma cười tinh nghịch → Cap cười nhẹ → wide shot từ sau lưng.

Đây là limited animation bằng thay đổi trạng thái diễn xuất, không cần skeletal animation.

## **4. Một số vấn đề production vẫn chưa được giải quyết**

| Vấn đề                          | Trạng thái           |
| ------------------------------- | -------------------- |
| Panel choreography S04–S09      | Đã thiết kế          |
| Thứ tự Notebook và Listen Again | Đã thống nhất        |
| Rain check và thời điểm mưa     | Đã sửa               |
| Soundscape toàn truyện          | Đã thiết kế          |
| Tin nhắn chuyển thành cuộc gọi  | Chờ Owner quyết định |
| Table read với thoại mới        | Chưa thực hiện       |
| Artwork manifest có ID cụ thể   | Chưa đầy đủ          |
| Prompt pack cho artwork mới     | Chưa hoàn thành      |
| Animatic S04–S09 với thoại mới  | Chưa hoàn thành      |
| Animatic toàn tập               | Chưa hoàn thành      |

Ngoài ra, có vài lỗi tài liệu nhỏ: §6.2 vẫn mô tả Gemma "thật sự cân nhắc" câu hỏi về việc thở, trong khi diễn xuất mới là cô **cố tình hưởng ứng trò đùa**. Asset register cũng dùng thông tin nguồn và giấy phép chung chung; chưa đủ làm hồ sơ clearance cuối cùng.

Quan trọng nhất, tài liệu đã ghi rõ chưa có table read bằng giọng và chưa đo tổng thời lượng mới.&#x20;

Pasted text(20261207-170614).txt



## **5. Bước tiếp theo: Dừng revision tài liệu, bắt đầu làm phim**

Tui không muốn rơi vào vòng lặp này nữa:

Review

Sửa tài liệu

Review tiếp

Vòng lặp không chứng minh được chất lượng video.

**Storyboard v2.10**

**Table Read & Performance**

**Artwork & Asset Preparation**

**Vidkit Implementation**

**Directorial Animatic**

**Owner Review**

Chất lượng còn lại phải được chứng minh bằng những gì chúng ta thực sự nhìn thấy và nghe thấy.

## **6. Chỉ thị gửi AI**

# PRODUCTION EXECUTION ORDER — Storyboard v2.10

Owner chấp thuận hướng sáng tạo tổng thể của storyboard v2.10 để chuyển sang giai đoạn thực thi.

Không tiếp tục thực hiện thêm một vòng revision tài liệu tổng quát hoặc chỉ audit capability.

## 1. Final Performance Pass

- Thực hiện table read toàn bộ hội thoại Gemma và Cap.
- Kiểm tra nhịp đối đáp, khoảng lặng, sự tự nhiên, dry humor và chemistry giữa hai nhân vật.
- Rà soát lời thoại tự nói tại S04, cầu nối ngữ nghĩa CK-05 tại S06 và nhịp kết S09.
- Giữ nguyên năm learning targets.
- Không thay đổi cấu hình ElevenLabs đã duyệt.
- Đồng bộ các tài liệu upstream và downstream bị ảnh hưởng.

## 2. Artwork Preparation

Chuyển các yêu cầu artwork tại §6.2 và §6.2a thành production manifest cụ thể.

Mỗi artwork cần có ID, cut sử dụng, nhiệm vụ kể chuyện, góc máy, trạng thái diễn xuất, reference, yêu cầu crop, continuity và prompt hoàn chỉnh.

Kiểm tra vật lý, giải phẫu, ánh sáng, phối cảnh, đạo cụ và nhận diện nhân vật trước khi đưa vào production.

Sử dụng Cinematic Tactile Ink & Print theo approved master, không chuyển sang phong cách cartoon đơn giản.

Không giới hạn chất lượng vì số lượng ảnh hoặc mong muốn tái sử dụng artwork cũ.

## 3. Motion Comic Implementation

Triển khai đầy đủ panel choreography S04–S09.

Đặc biệt:

- S04: Visual gag bằng match cut.
- S06: Setup → Escalation → Deadpan → Payoff.
- S07–S08: Tương phản bố cục và cảm xúc giữa gallery đóng cửa và chợ nghệ thuật.
- S08: Tăng trải nghiệm khám phá bằng montage hình ảnh và soundscape.
- S09: Thay đổi trạng thái diễn xuất trong bố cục ổn định, kết bằng wide shot.

Triển khai environmental FX, cinematic lighting, comic FX và sound design thực tế trong Vidkit.

Nếu capability hiện tại không đáp ứng ý đồ, thực hiện phát triển và test capability cần thiết. Không chỉ ghi nhận gap.

Không sử dụng skeletal animation.

## 4. Required Deliverables

Bàn giao:

1. Dialogue đã qua table read.
2. Artwork manifest và prompt pack sẵn sàng sản xuất.
3. Timeline Vidkit thực tế.
4. Bản dựng S04–S09 có thoại, BGM, Foley, SFX, ánh sáng, environmental FX và panel animation.
5. Animatic toàn tập với thời lượng thực tế.
6. QC report dựa trên output đã render.

Giữ opening D làm baseline. Mọi thay đổi đối với phần đã duyệt phải được Owner chấp thuận.

Không báo hoàn thành chỉ vì đã cập nhật tài liệu hoặc test kỹ thuật đã PASS.

QG-6 vẫn OPEN cho đến khi Owner nghiệm thu trải nghiệm nghe nhìn.

**Kết luận:** Tui đề xuất chốt v2.10 về hướng sáng tạo và chuyển sang production.

Không cần đẩy điểm storyboard lên 9.5 hay 10 bằng cách tiếp tục viết thêm quy tắc. Những vấn đề như độ duyên của hội thoại, sức sống của tranh, nhịp hài và cảm giác nhàm chán chỉ có thể đánh giá chính xác trên bản dựng có tiếng.

Lần review này tui mới kiểm tra tài liệu, chưa trực tiếp xem MP4 thử nghiệm S06 hoặc kiểm tra implementation trong repo, nên chưa thể xác nhận chất lượng render và các test mà AI báo cáo.

</details>
