# 06 — Storyboard Thị giác & Kế hoạch Tạo ảnh (`Visual Storyboard` — Long 16:9)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài 16:9 · Timeline `1920×1080 @ 24 fps` · `vidkit.comic` · Comic-first / Master-Frame-First (`D-207`)
- **Ngách:** `AMN-15_English-Learning-System`
- **Ngày sửa đổi:** `2026-12-03`
- **Quản lý phiên bản:** `ARTIFACT_VERSION: 2.2` · `UPSTREAM_VERSIONS: 04 v1.2, 05 v2.1, Channel CH-7 (Trial v0.1)`
- **Cổng chất lượng:** `QG-6`
- **Trạng thái đề xuất:** 🟡 `READY FOR MF-11 & AUD-END` *(đã kiểm thử `MF-01..MF-10` + Motion Comic FX Test `20s`; bổ sung `Phase 02 Comic Recall` (`RV-01..03` tái sử dụng MF) và `Phase 04 Episode Closure` (`MF-11` mới + `END-01` + `AUD-END`))*
- **Phạm vi:** `4` Phases theo audio thu thật (`~150s = 2m30s` tổng thời lượng). Giữ nguyên `100%` `MF-01..MF-10` & `VO-L01..L03` đã dựng ở `Phase 01` & `Phase 03`; chỉ gen thêm **`1` ảnh `MF-11`**, `1` block thoại ngắn `VO-L04`, và nhạc kết `AUD-END`.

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

**Timing authority:** câu thoại và vị trí target phrase lấy từ 05 v2.0 và timestamp audio thực tế sau TTS. Những mốc nội bộ shot trong file này là đề xuất đạo diễn, không phải alignment đã đo. Trước render, lập danh sách khoảng phát âm từng CK và kiểm tra các effect có timing xung đột.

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

## 3. Shot List & Visual Generation Plan (`S01..S10`)

| Shot | Beat / Window | Output / Mode (`VA-02`, `T5`) | Nhiệm vụ kể chuyện | Screen states & cơ chế dựng đề xuất | Tiêu chí chọn ảnh / phương án đơn giản hóa |
|---|---|---|---|---|---|
| `S01` | `B01` · `0:00–0:06` (6s) | `MF-01` · `NEUTRAL/A` | Gemma đã chuẩn bị sẵn, rất mong chờ buổi đi chơi. | Full bleed → crop túi/đồng hồ khi có giá trị; overlay `17:55`; `MasterFrameMotionLayer(breath)` rất nhẹ hoặc hold. | Dáng đứng, outfit và túi nhận diện rõ; không gen thêm insert đồng hồ nếu overlay đủ. |
| `S02` | `B01` · `0:06–0:12` (6s) | `MF-02` · `NEUTRAL/A+C` | Cap gặp sự cố công việc bất ngờ. | Cut sang Cap; có thể reveal split với MF-01; error cue dựng ngoài ảnh, impact ngắn nếu cần và trước thoại CK. | Sự cố phải nhìn ra được từ tư thế/ánh mắt, không chỉ dựa vào chữ lỗi; không biến sự cố đời thường thành cảnh thảm họa. |
| `S03` | `B02` · `0:12–0:35` (23s) | `MF-03A/B` · `NEUTRAL/A+C` | Cap thực sự muốn dời hẹn, không phải từ chối gặp Gemma. | Lần lượt Cap → Gemma → split nếu hữu ích; giữ nét mặt trong lúc CK-03/04; overlay lịch `Fri 6PM → Sat 10AM` theo nhịp hiểu nghĩa; ngắt nhạc theo 04/05. | Hai ảnh riêng cho phép kiểm soát người nói và crop. Nếu MF-02 dùng được cho Cap lúc xin lỗi, có thể bỏ MF-03B sau khi test; nếu Gemma cần phản ứng đầu khác rõ, bổ sung một frame. Không mưa trong cảnh dời lịch. |
| `S04` | `B03` · `0:35–0:55` (20s) | `MF-04` · `COMIC_PAGE/B` | Expectation vs. reality: ăn mặc đẹp để đi chơi nhưng cuối cùng ở nhà, bất ngờ thấy dễ chịu. | Reveal panel mưa/sofa; ưu tiên visual gag kiểu tóc dự tiệc + đồ ngủ; giữ panel cuối đủ lâu. Có thể hard cut từ MF-01 sang page, không gọi là match cut nếu bố cục không khớp. | Hai panel có chức năng riêng; sofa đủ lớn để crop. Không thêm `DiagonalSplitLayer` vào đường chia đã bake. |
| `S05` | `B04` · `0:55–1:20` (25s) | `MF-05` · `NEUTRAL/A` | Gặp lại sáng thứ Bảy, kể trải nghiệm tối qua; bầu không khí hòa thuận. | Full bleed → crop người nói/người nghe; inset tái dùng MF-04 khi thoại phù hợp CK-01/02; nhịp cuối giữ yên. | Nếu thoại mô tả nhiều chi tiết hơn MF-04, không dựng hình mâu thuẫn; chỉ thêm insert nếu thực sự thiếu nghĩa. |
| `S06` | `B05` · `1:20–1:55` (35s) | `MF-06` · `NEUTRAL/A+C` | Gemma quá hào hứng với lịch trình; Cap bất ngờ đề xuất để mở kế hoạch. | Reveal checklist (vector) sau đó cắt/crop Cap; `DeadpanHoldLayer(1.0s)` theo câu thoại; giữ hình ổn định lúc CK-05; trở về two-shot. | Gen frame riêng nếu động tác đưa điện thoại và biểu cảm Cap khác MF-05. Không giả định crop có thể tạo pose mới. Nếu nhịp 35s thiếu diễn xuất, thêm reaction frame hoặc rút hold theo 05 được duyệt. |
| `S07` | `B06` · `1:55–2:15` (20s) | `MF-07` · `NEUTRAL/A` | Kế hoạch thứ hai lại vỡ: gallery đóng cửa, nhưng một khả năng mới xuất hiện. | Cắt sang cửa đóng → reveal biển vector `CLOSED FOR MAINTENANCE` → phản ứng Gemma → crop hướng nhìn Cap/flags nếu đủ hình. | Đừng cho khán giả thấy rõ chợ quá sớm nếu phá reveal. Cửa đóng và biển phải rõ; nếu hướng nhìn không đủ, bổ sung insert tùy kết quả. |
| `S08` | `B06` · `2:15–2:45` (30s) | `MF-08` · `COMIC_PAGE/B` (ưu tiên) | Hai người khám phá một trải nghiệm đáng giá ngoài kế hoạch. | Panel 1 reveal chợ; panel 2 khám phá quầy/print; panel cuối khoảnh khắc thích thú; dùng montage/cut theo thoại và SFX nền. | Phải cho thấy quá trình khám phá, không chỉ một ảnh hai người cười. Nếu page không đủ chi tiết sau crop, gen riêng panel cần thiết; nếu 05 không đòi nhiều hành động, giảm số panel. |
| `S09` | `B07` · `2:45–3:05` (20s) | `MF-09` · `NEUTRAL/A` | Callback bằng lựa chọn của Gemma: cất điện thoại, chấp nhận để mọi thứ diễn ra tự nhiên. | Crop tay/điện thoại nếu có hình đủ rõ → full bleed hai người; giữ tĩnh cho callback CK-05 (nếu 05 có). | Art print dạng cuộn phải liên tục với MF-08. Không thêm moral caption; nếu thoại cần thấy hai trạng thái điện thoại, dùng insert tùy chọn thay vì animate tay. |
| `S10` | `B08` · `3:05–3:40` (35s) | `MF-10` · `NEUTRAL/A+C` | Người xem vận dụng cách dời lời mời lịch sự trong ngữ cảnh mới. | POV Gemma mời ăn trưa → cue `What would you say?` → 7s free response → `One natural reply:` và một đáp mẫu từ 05. Timer/bubble dựng ngoài ảnh, không hiện đáp án trước khoảng chờ. | Camera là mắt người xem, không phải Cap xuất hiện trong cảnh. Mặt bàn đầy việc nhưng không dựa vào chữ nhỏ. Không bắt buộc người xem lặp chính xác một câu. |

**Tổng thời lượng:** `6 + 6 + 23 + 20 + 25 + 35 + 20 + 30 + 20 + 35 = 220s = 3:40`.

Các khoảng shot là **window kể chuyện**, không phải thời lượng giữ nguyên một ảnh. S03, S05, S06, S07, S08 và S10 cần được xem như chuỗi screen states có nhịp tiết lộ thông tin, cắt người nói/người nghe, hold có chủ đích. Không bù thiếu hình bằng pan/zoom vô nghĩa.

---

## 4. Prompt Pack — Image Generation (English)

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

### 4.14. Tài sản Lập trình Bổ sung cho `Phase 02` & `Phase 04` (`vidkit` Code-Driven — `0` Gen Ảnh)

| Mã Asset | Vai trò | Thành phần & Kỹ thuật dựng bằng `vidkit` |
| :--- | :--- | :--- |
| `RV-01` | `Comic Recall — 5 khoảnh khắc` (`B07b`) | Tái sử dụng & crop cận 5 Master Frame sẵn có: `MF-02` (`CK-03`), `MF-03B` (`CK-04`), `MF-04B` (`CK-01`), `MF-05` (`CK-02`), `MF-09` (`CK-05`). |
| `RV-02` | Card câu hỏi + Bubble đáp án bật lò xo | `SpringComicBubbleLayer` / thẻ câu hỏi sạch góc trên + trích phát lại clip thoại gốc từ `VO-L01/02` (`T02`, `T06`, `T14`). |
| `RV-03` | Thanh đếm gợi nhớ `3.5s` | Thanh tiến độ nhẹ `3.5s` (không chèn âm thanh ồn) giữa câu dẫn của Gemma và câu đáp án gốc. |
| `END-01` | Template End Screen `AMN-15` | Card kết tái sử dụng giữa mọi tập dài (`MF-11` thu nhỏ/làm mờ nhẹ + khung Subscribe / Next Episode `YouTube 16:9 safe zones`). |
| `AUD-END` | Nhạc kết tập (`~15s`) | Theo `long/06b_AUDIO_DESIGN.md` (`VA-04`). |

---

## 5. Screen-State, Motion Comic Upgrades (`vidkit.comic + vidkit.fx`) & Audio Map

Đây là kế hoạch dựng theo shot, không yêu cầu mỗi state phải tạo một ảnh riêng. Thứ tự state có thể điều chỉnh trong window để khớp audio đã duyệt.

| Shot | Screen states đề xuất | Âm thanh / timing | Cần asset rời? |
|---|---|---|---|
| S01 | `SS-01A` full bleed; `SS-01B` đồng hồ/chi tiết nếu cần. | Ambience nhà, nhạc nhẹ, tín hiệu tin nhắn đúng 05. | Clock vector nếu cần. |
| S02 | `SS-02A` Cap; `SS-02B` split/cue lỗi tùy nhịp. | Tiếng báo lỗi/keyboard vừa đủ; FX mạnh kết thúc trước CK. | Error cue vector tùy chọn. |
| S03 | `SS-03A` Cap; `SS-03B` Gemma; `SS-03C` lịch dời hẹn/split. | Ngắt nhạc theo 04/05; CK-03/04 nghe rõ; lịch xuất hiện theo nghĩa, giữ tĩnh khi nghe nếu hữu ích. | Lịch vector; bubble nếu 05 yêu cầu. |
| S04 | `SS-04A` mưa; `SS-04B` sofa; `SS-04C` page/crop khoảnh khắc vui. | Mưa và TV ambience không che thoại; dùng hard cut/panel reveal để tạo visual gag. | Không mặc định. |
| S05 | `SS-05A` two-shot; `SS-05B` người nói; `SS-05C` inset hồi tưởng MF-04; `SS-05D` phản ứng. | Ambience café thấp; giữ rõ CK-01/02 nếu xuất hiện theo 05. | Inset tạo từ ảnh có sẵn. |
| S06 | `SS-06A` Gemma đưa lịch; `SS-06B` checklist; `SS-06C` Cap deadpan; `SS-06D` đối thoại. | 1s khoảng lặng hài theo 04/05; không chồng checklist động lên CK-05. | Checklist vector. |
| S07 | `SS-07A` cửa; `SS-07B` biển; `SS-07C` reaction/hướng nhìn Cap. | Ambience phố; ưu tiên khoảng ngừng ngắn để khán giả tự nhận ra kế hoạch vỡ. | Biển vector; insert có điều kiện. |
| S08 | `SS-08A` market reveal; `SS-08B` khám phá print; `SS-08C` shared moment. | Montage theo Foley, nhạc và thoại đã duyệt; không lặp đủ năm CK bằng mọi giá. | Không mặc định. |
| S09 | `SS-09A` chi tiết điện thoại; `SS-09B` full bleed; `SS-09C` hold kết. | Cho callback có khoảng thở; kết thúc truyện trước POV. | Insert tùy chọn nếu gesture không rõ. |
| S10 | `SS-10A` tình huống và câu mời; `SS-10B` cue; `SS-10C` free response; `SS-10D` model answer; `SS-10E` kết. | 7s chờ tính từ khi cue/câu hỏi đã kết thúc; không voice, không đáp án gợi lộ trong khoảng chờ; ambience rất nhẹ hoặc tĩnh. Đáp mẫu chỉ phát sau đó. | Prompt/timer/bubble vector. |

`VA-04` — SFX/Foley: giữ điều kiện CC0 từ upstream như v2.0. Chưa có bằng chứng nguồn cụ thể trong bản viết lại; cần ghi nguồn, license và kiểm tra file thật trước cổng yêu cầu. Không tự xác nhận audio asset đã đạt.

### Transfer timing đề xuất trong `S10`

| Thời lượng tương đối | Chức năng |
|---|---|
| 0–8s | Thiết lập bàn đầy việc, Gemma mời ăn trưa (theo thoại 05). |
| 8–12s | Cue phản hồi rõ, kết thúc câu hỏi. |
| 12–19s | 7.0s free response, không hiện đáp án. |
| 19–30s | Một đáp mẫu tự nhiên + đủ thời gian nghe/đọc theo 05. |
| 30–35s | Kết nhịp ngắn, không biến thành bài giảng. |

Đây là ngân sách 35s, phải canh lại theo độ dài lời thoại thực tế. Phần này chỉ kiểm tra một hành vi dời hẹn lịch sự; không tuyên bố đã kiểm tra transfer của cả 5 CK.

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

### 6.2. Thứ tự generation

1. **Visual spike:** gen `MF-01`, `MF-03A` (dùng MF-01 làm ref), `MF-04`. Kiểm tra cùng nhân vật/outfit/không gian, đổi trạng thái và khả năng crop panel. Nếu cần kiểm riêng café, thêm thử `MF-05 → MF-06` sau khi spike đầu đạt.
2. **Friday continuity:** gen `MF-02`, rồi quyết định có cần `MF-03B` hay không. Khóa source ảnh được duyệt, không tự thay dossier bằng kết quả gen mới.
3. **Saturday continuity:** gen `MF-05`, duyệt outfit và bàn; gen `MF-06`, `MF-07`, `MF-08`, `MF-09` với ref phù hợp.
4. **POV:** gen `MF-10`, kiểm tra eye-line trực tiếp và vùng dành cho prompt.
5. **Assembly test:** dựng thô bằng cut/hold/crop/panel reveal + audio thực tế; chỉ sau đó quyết định insert, effect hoặc selective layer bổ sung.

Có thể gen song song những ảnh không phụ thuộc continuity đã khóa. Không gen song song các trạng thái phụ thuộc vào một frame chưa duyệt rồi kỳ vọng chúng tự đồng nhất. Reference-based editing là lựa chọn, không phải bảo đảm pixel-level consistency.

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
| `VQ-01` | Khớp 04/05: 8 beat, 10 window, 220s; giữ scope đã duyệt. | So khớp trực tiếp upstream và lời thoại thực tế. |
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

**Trạng thái tại thời điểm viết:** kế hoạch và prompt pack đã được revise; chưa có ảnh mới được tạo/duyệt cho bộ MF này, chưa kiểm tra file ref thực tế, chưa render rough cut, chưa xác minh API/lint hoặc nguồn SFX. Checklist trên là tiêu chí đề xuất bổ sung, không thay thế tiêu chí QG-6 chính thức của repo.

**Handoff:**

- Owner: duyệt hướng visual spike, gen bộ thử theo thứ tự mục 6; chỉ khóa ảnh sau khi kiểm continuity/crop.
- Layer 6 (`write-storyboard`): đối chiếu 04/05, cập nhật ref/asset IDs và timing thực tế; không sửa thoại nếu chưa được phép.
- Layer 7 / QG-7: chỉ bàn giao theo quy định gate hiện hành sau khi các điều kiện cần thiết được xác nhận; không tự động PASS vì tài liệu đã đủ bảng.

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

**North Star:** Gen những hình cần thiết để kể chuyện hay; chỉ animate những thứ làm câu chuyện hay hơn.
