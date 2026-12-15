# `ZUP-01` — *Vibrant Urban Pop · Tactile Ink & Print* Material Profile & `6`-Layer ImageGen Prompt Kit (`AMN-15`)

- **Trạng thái:** `v2.0 Approved Material Profile` (`2026-12-15`) — Owner duyệt định hướng Vibrant Urban Pop và cơ chế reference sau khi xem bộ thử A–E. Áp dụng cho sản xuất mới và các lượt sửa có chọn lọc theo [D-220](../../../Decisions/D-220_amn15-zup01-v2-art-direction-trial.md).
- **Lịch sử:** `v1.0 Approved Material Profile` (`2026-12-05`) được Owner chấm **`9/10`** trên `2` sprite `Gemma` & `Cap` đối chiếu với `BP-14` (*Rio & Libby rooftop*). Kết quả này chỉ xác nhận chất liệu v1.0, không phải nghiệm thu v2.0.
- **Đối chiếu v1.0:** Bản prompt kit trước migration nằm ở commit `e490cc2e`. Các plate đã khóa được rà theo ý đồ cảnh trước khi thay.
- **Mã phong cách:** giữ `ZUP-01` và kiến trúc 6 lớp; không tạo mã style mới. Tên mỹ thuật mở rộng: **Vibrant Urban Pop — Tactile Ink & Print**.
- **Tầm nhìn:** The Corner Stories là entertainment-first, character-driven educational IP: duyên dáng, hài hước, thời trang, đương đại và không ngại meme culture. Chất liệu graphic novel trưởng thành kết hợp năng lượng pop hiện đại; không mặc định trầm lắng, hoài cổ hoặc chữa lành.
- **Chuẩn theo cảnh.** Master frame điện ảnh đã duyệt của cảnh hoặc sequence cung cấp bối cảnh, bố cục, nguồn sáng và continuity. Xem §2.0.
- **Reference chất liệu gốc:** [ref-08_rooftop-want-some-company.jpg](visual-references/samples/ref-08_rooftop-want-some-company.jpg) (`BP-14` — *Rio & Libby* trên sân thượng đêm mưa). Chỉ dùng để đối chiếu nét mực, vật liệu, giải phẫu và chất in; không phải chuẩn màu, bố cục, ánh sáng hoặc biểu cảm toàn kênh. Chọn reference phù hợp theo §2.0; không bắt buộc đính kèm toàn ảnh BP-14 ở mọi lượt gen. Không dùng sprite digital bóng bẩy đời đầu làm chuẩn chất liệu.
- **Color and Mood References:** Ba banner ban ngày Owner chọn đã đối chiếu với file gốc và đăng ký tại [Visual References](visual-references/README.md#color-and-mood-references). Chỉ lấy ánh sáng, độ trong, tách màu và năng lượng. Đánh giá master frame sản xuất theo §4.1.
- **Nguồn nhân vật & số đo:** [Zodiac-Universe_Character-Bible.md](Zodiac-Universe_Character-Bible.md) (`CH-9`) và [AMN15_Character_Canon_v1.json](visual-references/AMN15_Character_Canon_v1.json).

---

## 0. Triết lý Mỹ thuật & Creative Freedom

**Vibrant, not childish · Cinematic, not gloomy · Tactile, not vintage · Expressive, not generic · Stylish, not sterile · Funny, not forced.**

- Giữ tay nghề mỹ thuật v1.0: nét mực hữu cơ, chất in tích hợp, da matte, chất vải phân biệt, giải phẫu trưởng thành, chiều sâu không gian. Không đổi thành vector, mascot, anime đại trà hay minh họa trẻ con.
- Lấy năng lượng tươi sáng, màu trong, tương phản màu sạch và tinh thần thời trang của banner mới làm mặc định cho đời sống ban ngày, comedy và branding. Không sao chép poster, typography hoặc pose nhóm vào shot phim.
- Tách **Art Style**, **Material Rendering**, **Character Local Colors** và **Scene Color & Lighting**. Ba thành phần đầu giữ nhất quán; thành phần cuối được đạo diễn theo câu chuyện. Màu local không đồng nghĩa pixel phải giống nhau dưới mọi nguồn sáng.
- Không mặc định ánh nâu/amber phủ toàn khung, lớp sepia, bóng charcoal dày hoặc cảnh tối chỉ để tạo cảm giác cinematic. Cho phép cảnh đêm, màu trầm và khoảnh khắc suy ngẫm khi câu chuyện thật sự cần. Không ép mọi cảnh phải sáng rực.
- Hài hước đến từ tình huống, tương phản tính cách, biểu cảm, framing, reaction shot, panel rhythm, setup/payoff và timing. Meme/reaction graphics được phép khi có tác dụng; không biến mọi cảnh thành thumbnail hoặc dán sticker máy móc. Có thể phóng đại biểu cảm có chủ đích nhưng không làm mất khuôn mặt canonical hoặc đồng nhất diễn xuất của cả cast.
- Chất lượng là điều kiện nghiệm thu, không phải chi phí hoặc mức tái sử dụng asset. Không thêm yêu cầu skeletal animation; static cut, panel sequencing, controlled edit và chuyển động lớp có chủ đích vẫn được phép theo workflow hiện hành.

---

## 1. Kiến trúc `6` Lớp Lắp ghép Prompt (`AMN-15`)

| Lớp | Nội dung | Phạm vi áp dụng |
| :-: | :--- | :--- |
| **01** | **Art Style:** `ZUP-01 — Zodiac Urban Pop` (Vibrant Urban Pop) | Cố định ngôn ngữ nét vẽ, không khóa palette cảnh |
| **02** | **Material Profile:** `Tactile Ink & Print` (+ `Negative Prompt` + `Sprite Material Consistency` nếu là sprite) | Cố định toàn kênh |
| **03–04** | **Character Visual DNA & Personality/Acting:** Visual · Personality · Acting Direction · `DO NOT` · Signature Behavior · Dialogue Voice | **Nguồn gốc duy nhất:** đọc trực tiếp từ `Channel/characters/<char_id>/profile.json` + đính kèm `prompt_references` liên quan theo vai trò; BP-14 chỉ là material benchmark |
| **05** | **Scene Direction:** Pose · Action · Emotion · Color Direction · Lighting · Comic/Comedy Timing | Thay đổi theo từng asset |
| **06** | **Output Contract:** Comic page / individual shot / controlled edit · Aspect ratio · Crop/overlay zones | Chọn theo ý đồ ở CH-7 |

### 1.1. Output Contract theo cách tạo artwork

- **Comic Page Generation.** Ghi kích thước trang và số panel, sơ đồ ô, danh sách hành động và ref chung. Cho phép viền và gutter sạch trên trang nguồn. Giữ mặt và đạo cụ đủ xa mép trong để crop. Giữ các bề mặt cần đặt nội dung động sạch chữ, số và UI. Kiểm độ phân giải mỗi ô theo kích thước hiển thị lớn nhất.
- **Individual Shot Generation.** Ghi tỷ lệ theo khung đích, nội dung cần thấy và khoảng an toàn. Chốt có giữ viền trong ảnh hay để Vidkit thêm viền cho đồng nhất ở từng shot.
- **Master Frame + Controlled Edit.** Ghi rõ ảnh neo, kích thước pixel và các chi tiết được phép thay đổi. Giao trạng thái tách file và khớp tọa độ với ảnh neo khi dựng nối.
- **Matched Acting Sheet.** Có thể giao nhiều biểu cảm hoặc pose trong một sheet nếu dùng cùng góc máy. Khóa camera, tỷ lệ đầu, hình học nền, trang phục, ánh sáng và đạo cụ. Ghi vùng cần đổi của từng pose và vùng crop đích. Khi ô cần lên toàn màn hình, kiểm độ phân giải sau tách rồi đặt riêng ô nếu cần.

- **Channel Branding (Banner / Avatar / Thumbnail).** Khai báo output riêng theo nền tảng, tỷ lệ/crop và typography theo Identity-and-Profile; ưu tiên vibrant daylight hoặc pop graphic theo concept. Không nhúng masthead, slogan, sticker hoặc text của poster vào scene art trừ khi kịch bản cần. Avatar đọc rõ khi thu nhỏ; banner giữ tên và nhận diện chính trong safe zone, không ép đủ sáu nhân vật nếu làm hỏng bố cục.

Mỗi phương thức dùng cùng Primary Art Direction §2.0 và reference nhân vật, outfit, bối cảnh. [Quy tắc đạo diễn CH-7](README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện)

---

## 2. Layer 1–2 — Master Material Prompt, Negative Prompt & Sprite Lock

### 2.0 Primary Art Direction — Vibrant Cinematic Urban Pop

Dán block này vào prompt ZUP-01. Khai báo vai trò của từng reference trong prompt thay vì yêu cầu khớp toàn ảnh một cách mơ hồ.

| Reference role | Nguồn / cách chọn | Chỉ được kế thừa |
| :--- | :--- | :--- |
| Material / ink | [BP-14](visual-references/samples/ref-08_rooftop-want-some-company.jpg), crop chi tiết chất liệu hoặc benchmark tương đương đã duyệt | Nét mực, hatching, hạt in, da matte, vật liệu, mức độ chi tiết |
| Character identity | `profile.json` + ảnh canonical phù hợp nhân vật, outfit và góc nhìn | Khuôn mặt, tỷ lệ, màu local, trang phục, dấu hiệu nhận diện và cá tính |
| Color / mood | Banner tươi sáng Owner duyệt (sau khi đăng ký), hoặc approved master/benchmark phù hợp điều kiện ánh sáng | Nhiệt độ màu, độ sáng, tương phản, palette và năng lượng đúng cảnh; không lấy bố cục quảng cáo |
| Scene continuity | Approved master của chính scene/sequence hoặc reference môi trường phù hợp | Camera, không gian, nguồn sáng, vị trí, đạo cụ và continuity theo phạm vi edit |

**Anti-anchoring:** BP-14 vẫn là chuẩn chất liệu kế thừa và chuẩn QA, không là ảnh neo bắt buộc cho mọi generation. Khi một approved master hoặc material benchmark phù hợp đã đủ thông tin, không cần đính kèm thêm BP-14. Nếu cần BP-14, chỉ rõ phạm vi tham chiếu hoặc dùng crop chất liệu trung tính; không kéo màu đêm mưa sang cảnh ban ngày. Không dùng master gần nhất nếu khác ánh sáng/bối cảnh. Nếu chưa có reference phù hợp, tạo master thử theo Scene Direction và chờ duyệt. Với controlled edit, master đã khóa là nguồn ưu tiên cho các thuộc tính không được phép thay đổi.

Nếu ảnh tham chiếu xung đột với nhau, Character Canon quyết định identity, Material Profile quyết định cách vẽ, Scene Direction quyết định màu/ánh sáng, và Output Contract quyết định bố cục/đích hiển thị. Không sao chép pose, biểu cảm, thời điểm hoặc màu toàn cục từ reference ngoài vai trò được chỉ định.

```text
PRIMARY ART DIRECTION — ZUP-01 VIBRANT URBAN POP · TACTILE INK & PRINT

Create a premium contemporary urban graphic novel with the craftsmanship of traditional ink and professionally printed comic artwork, combined with the fresh, witty, fashionable energy of modern pop culture. Use the designated material reference (BP-14 or an approved equivalent) only for ink, tactile print, material detail and natural adult facial treatment. Use the character references for identity and costume. Use the designated color reference and scene direction for palette, exposure and lighting; use the approved scene master for continuity. Never inherit an unrelated reference's composition, poses, time of day, brown cast, typography or mood. The default for cheerful everyday life and brand artwork is luminous, fresh and colorful, not nostalgic or gloomy.

INK AND LINEWORK
Organic, expressive contours with natural line-weight variation. Use deep charcoal ink masses, delicate secondary lines, selective cross-hatching and fine stippling. Avoid uniformly heavy cartoon outlines and digitally perfect contours.

CINEMATIC LIGHTING
Motivate light with actual sources in the environment. For daytime and everyday comedy, use bright natural daylight, open readable midtones, clean highlights, soft color bounce and clear local-color separation. Balance warm and cool light without a global amber filter. Preserve dimensional form and atmospheric depth through foreground, middle ground and background. Use darker or more dramatic lighting only when motivated by the specific scene; bright lighting does not mean flat lighting or blown-out highlights.

COLOR
Use scene-driven, contemporary color with a fresh, lively baseline. Favor luminous cream or clean whites, clear sky blues, fresh greens, vibrant pinks, lavender and selective sunshine-yellow accents for cheerful scenes and channel branding, without forcing all colors into every image. Preserve canonical character local colors and natural skin-tone relationships under the actual lighting. Keep shadows colored and readable, with clean neutral or cool counterpoints to warm light. Use deep burgundy, amber, muted blues and charcoal where the setting or emotion genuinely calls for them, not as a fixed channel-wide palette. Avoid persistent brown casts, artificial sepia, excessive orange skin, muddy midtones, indiscriminate saturation and neon glow over every surface. Saturated pop accents are welcome when intentional and balanced; do not simplify material rendering to achieve brighter colors.

MATERIALS
Give skin, hair, cotton, fleece, denim, leather, wood and metal distinct ink treatments. Show fine woven fabric, natural seams, believable folds and material weight. Keep skin matte, preserve canonical facial details, and avoid adding non-canonical freckles, plastic shine or beauty-filter smoothing. Render hair as substantial dark ink masses with selective pink strands where canonical and restrained highlights. Integrate printed-paper grain with the illustration rather than laying uniform digital noise over it.

CHARACTERS
Use natural adult facial anatomy and emotionally nuanced acting. Preserve each person's individualized facial structure across expressions. Convey youthful energy through posture, gaze and gesture with adult proportions. Capture characters living through the specific moment. Allow genuine laughter, sly smiles, side-eye, awkward pauses, understated sarcasm and expressive reactions according to each character's personality. A quiet character need not share an outgoing character's reaction; humor often comes from contrast. Use intentional comic exaggeration in acting, framing or graphic timing without redesigning adult anatomy or canonical facial identity.

VISUAL HIERARCHY
Give focal subjects the most detail and let peripheral areas breathe. Use the environment to tell the story. Carry the same rendering richness into every comic panel, including close details and reaction panels. Use purposeful comic framing, visual setups and payoffs, expressive reaction inserts, speed lines or halftone bursts when the scene calls for them. Do not import banner lettering, decorative icons or speech bubbles unless explicitly requested by the output contract. Let quiet panels breathe; do not force comedy or graphic density into every shot.

STRICTLY AVOID
Modern flat digital cartoon rendering, generic anime aesthetics, vector-like outlines, simplified cartoon faces, uniform cel shading, glossy CGI, plastic skin, excessive bloom, indiscriminate oversaturation, global brown/amber grading, unnecessary dark grading and sterile digital illustration.
```

### 2.1 Master Material & Rendering Style (`ZUP-01 — Tactile Ink & Print`)
```text
Zodiac Urban Pop (ZUP-01) — Tactile Ink & Print Material Profile.
Premium hand-inked contemporary urban graphic novel illustration with the tactile richness of professionally printed comic books. Use BP-14 or an approved equivalent for material treatment, and the appropriate scene master for continuity. Preserve youthful, contemporary pop energy without importing any reference's unrelated palette or lighting.
Authentic organic ink contours with controlled line-weight variation, delicate secondary linework, selective cross-hatching, fine stippling and subtle printed halftone shading.
Natural adult facial anatomy, individualized facial structures, emotionally nuanced expressions and believable human imperfections. Faces should feel hand-drawn, alive and character-specific rather than digitally perfected.
Matte skin rendering with natural complexion variations, restrained highlights, subtle warm and cool undertones, and softly structured shadows. Preserve the character's canonical skin tone without excessive orange or pink saturation.
Hair rendered as naturally flowing inked masses with selective individual strands, irregular silhouettes and restrained highlights. Avoid glossy, reflective or artificially sculpted hair.
Strong material differentiation through illustration techniques:
- Knitted fabric: visible soft interwoven fibers, delicate ribbing and natural folds.
- Denim: subtle woven texture, seams, creases and weighted fabric drape.
- Tweed: fine herringbone patterns integrated naturally into the garment.
- Velvet: deep matte color, soft directional tonal variation.
- Lace: delicate organic ink patterns with believable transparency.
- Leather: restrained highlights, subtle grain and natural wear.
- Metal accessories: small controlled highlights without excessive shine.
Combine restrained cel shading with organic ink hatching, fine halftone texture and subtle dry pigment grain.
Fresh, clean, scene-driven color, luminous midtones for bright scenes, natural shadow colors and purposeful saturated accents that preserve each character's individual fashion identity. Dark or muted scenes are valid when motivated. Print grain is a material characteristic, not a brown or vintage color filter.
Cinematic lighting translated into traditional two-dimensional comic illustration, with natural atmospheric depth and carefully balanced contrast.
Subtle matte printed-paper finish, fine ink grain and tactile surface character. Texture must be integrated into the illustration itself, not applied as a heavy uniform noise filter.
The final artwork should feel like a beautifully illustrated physical graphic novel, not a polished digital avatar, plastic character render or AI-generated glamour portrait.
Prioritize artistic authenticity, character personality, material richness and expressive range over digital perfection. Preserve subtle acting when appropriate and allow strong comic reactions when earned by the situation.
```

### 2.2 Negative Prompt (Chống cảm giác nhựa & bóng bẩy)
```text
Avoid glossy digital illustration, plastic skin, waxy skin, airbrushed beauty rendering, excessive skin smoothing, artificial glamour lighting, overly saturated orange skin, reflective synthetic hair, polished CGI surfaces, 3D rendering, doll-like faces, generic attractive anime faces, oversized eyes, chibi anatomy, vector-perfect outlines, sterile digital gradients, exaggerated rim lighting, excessive bloom, artificial specular highlights, oversharpening, excessive contrast, uniform heavy grain overlays, distressed vintage filters, excessive sepia coloration, default global brown/amber casts, muddy daylight, flattened bright vector-like rendering, indiscriminate neon glow and loss of canonical local colors. Do not confuse vivid, deliberate pop accents with excessive saturation. Do not remove motivated shadows or night lighting simply to make the art brighter.
Avoid beautifying or redesigning the character's canonical facial structure.
Do not sacrifice character identity or material authenticity for visual polish.
```

### 2.3 Sprite Material Consistency Block (Bắt buộc khi gen Character Sprite)
```text
SPRITE MATERIAL CONSISTENCY:
Treat this sprite as a character extracted from the approved master frame for its scene. Use BP-14 (Rio & Libby rooftop) or an approved equivalent for material support only; never import its night lighting into a daylight sprite. If the sprite is a reusable neutral asset, specify neutral lighting separately and preserve canonical local colors.
Preserve exactly the same visual rendering language, facial anatomy, ink density, textile details, matte skin treatment, hair rendering and printed-comic material quality found in the reference scene.
The isolated character must visually belong inside the original graphic novel environment when composited onto the background. Removing the environment must not change the character's artistic material, lighting philosophy or rendering style.
Use a pure solid white background (#FFFFFF) or genuine transparent alpha background. Keep all paper grain, halftone and ink textures confined to the character artwork; the empty background must remain completely clean.
No ground shadow, no text, no labels, no decorative border.
Maintain consistent anatomical scale, facial identity, costume details and registration anchors across all expression and pose variations.
```

---

### 2.4 Layer 5 — Color & Lighting Direction (scene-driven)

Các hướng sau là vốn ngôn ngữ mỹ thuật, không phải preset bắt buộc hay danh sách đóng. Đạo diễn có thể phối hợp hoặc tạo hướng mới nếu hợp nội dung và continuity. Không cần chia tỷ lệ màu cố định theo video.

| Hướng màu | Dùng khi | Đặc điểm |
| :--- | :--- | :--- |
| Vibrant Daylight — mặc định cho đời thường ban ngày và branding | Phố, café ban ngày, gặp gỡ, comedy | Ánh sáng trong, midtone sáng, xanh trời, xanh lá, kem sáng, accent hồng/vàng/tím có chủ đích; không ám nâu |
| Warm Lifestyle | Cảnh trong nhà, trò chuyện, gần gũi | Ánh sáng ấm cục bộ, gỗ và vải đúng màu, cân bằng với neutral/cool fill; không phủ vàng toàn ảnh |
| Comic Punchline / Meme Burst | Reaction, visual gag, deadpan payoff, nhịp bất ngờ | Màu pop tương phản mạnh, halftone, framing hoặc graphic background có chủ đích; không mặc định thay đổi thiết kế khuôn mặt |
| Dynamic Urban Energy | Đi chơi, hành động đời thường, tình huống hỗn loạn | Nhịp bố cục năng động, color separation rõ, ánh sáng phù hợp địa điểm; không mặc định thêm neon |
| Cinematic Night / Intimacy | Đêm mưa, suy ngẫm, khoảnh khắc riêng tư | Bảo toàn chất điện ảnh v1.0: bóng sâu có chi tiết, tương phản xanh–ấm, ánh sáng cục bộ hợp lý; không ép daylight |

Palette tham chiếu sáng (không phải màu canonical của nhân vật): Hot Pink `#FF299D`, Sunshine Yellow `#FFD634`, Sky Blue `#65C9EB`, Lavender `#A872E0`, Fresh Green `#91B86D`, Cream `#FFF1D8`. Đây là gợi ý art direction, không phải mẫu màu đo từ banner hoặc yêu cầu tất cả xuất hiện cùng lúc.

Block bổ sung vào Layer 5, điền theo cảnh:

```text
SCENE COLOR & LIGHTING DIRECTION
Scene purpose / emotional beat: [specific purpose]
Color direction: [fresh daylight / warm lifestyle / comic punchline / motivated night / custom]
Lighting sources and time of day: [actual sources]
Brightness, midtone readability and contrast: [desired values qualitatively]
Environmental palette and selective accents: [scene-specific colors]
Character local colors: preserve canonical identity under the specified lighting.
Acting and comic timing: [individual reactions, setup/payoff or quiet hold as relevant]
Reference roles: [material / identity / color / scene continuity, assigned explicitly]
Do not import unrelated reference color casts, lighting, poses or promotional typography.
```

Khi làm controlled edit chỉ đổi màu, dùng thêm: `Change color grading and lighting balance only as specified. Preserve camera, composition, geometry, character identity, expressions, wardrobe design, props, ink linework and material detail. Do not redraw or beautify unrelated elements.` Kiểm bằng mắt độ trung thành với master; nếu đổi nguồn sáng đòi hỏi thay bóng đổ, ghi phạm vi được phép trước khi gen.

---

## 3. Layer 3–4 — Nguồn Chuẩn tại `Channel/characters/<char_id>/profile.json`

Toàn bộ dữ liệu `Layer 3–4` (**`visual`**, **`personality`**, **`acting_direction`**, **`do_not`**, **`signature_behavior`**, **`dialogue_voice`**) và danh sách ảnh đính kèm **`prompt_references`** được lưu tập trung trong từng tệp `profile.json` (tương thích `FileCharacterBundleSource` của `vidkit`). **Khi viết thoại hoặc tạo prompt hình ảnh có nhân vật nào, bắt buộc đọc trực tiếp từ `profile.json` của nhân vật đó. Khi tạo ảnh, chọn `prompt_references` phù hợp và gán vai trò theo §2.0; dùng BP-14 hoặc benchmark đã duyệt cho chất liệu khi cần. Không dùng ảnh mẫu để ghi đè personality, màu canonical hoặc scene lighting.**

| ID | Nhân vật | Tệp hồ sơ gốc (`One Source of Truth`) |
| :-: | :--- | :--- |
| `CHR-01` | **Gemma** (*The Creative Chaos*, cô gái châu Á) | [Profile](characters/gemma/profile.json) · [Sheet khuôn mặt](characters/gemma/ref_plates/gemma_owner_face_anchor.png) · [Sheet biểu cảm và cử chỉ](characters/gemma/ref_plates/gemma_owner_gesture_anchor.png) |
| `CHR-02` | **Cap** (*The Strategist*) | [characters/cap/profile.json](characters/cap/profile.json) |
| `CHR-03` | **Rio** (*The Silent Observer*) | [characters/rio/profile.json](characters/rio/profile.json) |
| `CHR-04` | **Leo** (*The Showman*) | [characters/leo/profile.json](characters/leo/profile.json) |
| `CHR-05` | **Archer** (*The Experienced Wanderer*) | [characters/archer/profile.json](characters/archer/profile.json) |
| `CHR-06` | **Libby** (*The Adaptive Soul*) | [characters/libby/profile.json](characters/libby/profile.json) |

---

## 4. Visual QA Checklist (`13` Tiêu chí Nghiệm thu Ảnh sau khi Gen)

Trước khi đưa bất kỳ ảnh mới nào vào sản xuất chính thức (`Mode A`, `Mode B`, `Notebook` hoặc branding), đối chiếu nét mực, chất liệu, hạt in và cách vẽ gương mặt với **BP-14 hoặc material benchmark đã duyệt**, kiểm màu theo **Color Direction của cảnh**, và bố cục/ánh sáng/continuity theo **master frame phù hợp**. Không lấy độ tương đồng về palette với BP-14 làm tiêu chí PASS. Áp dụng tiêu chí sprite/nhân vật khi asset có thành phần tương ứng:
1. Nhân vật có đúng khuôn mặt canonical (`ZUP-01` & `AMN15_Character_Canon_v1.json`) không?
2. Biểu cảm và tư thế có phản ánh đúng tính cách + acting direction của nhân vật không?
3. Da có tự nhiên, matte và **không** bóng nhựa / cam gắt không?
4. Tóc có chất mực vẽ (khối mực + sợi chọn lọc) thay vì bóng CGI không?
5. Có cảm nhận được sự khác biệt chất liệu giữa **len, denim, tweed, ren, nhung** không?
6. Nét mực có tự nhiên và có biến thiên độ dày (không đều tăm tắp kiểu vector) không?
7. Texture giấy & halftone có tích hợp tinh tế trong nét vẽ (không phải lớp noise phủ đều)?
8. Sprite khi ghép vào background có cùng ngôn ngữ mỹ thuật và ánh sáng không?
9. Tổng thể artwork có cảm giác như **graphic novel đương đại in trên giấy thật** không?
10. Màu và ánh sáng có đúng Scene Direction không? Cảnh ban ngày/comedy có trong trẻo, đủ sáng và tách màu rõ, không ám nâu/amber ngoài ý đồ? Cảnh đêm có giữ chiều sâu và nguồn sáng hợp lý?
11. Màu local nhân vật có được bảo toàn dưới ánh sáng cảnh? Màu tươi không làm mất nét mực, texture, chất vải hoặc biến da thành nhựa/nhuộm cam?
12. Hình ảnh có đúng năng lượng thương hiệu và acting riêng của từng người? Reaction/meme/comedy có phục vụ tình huống và timing, không bắt mọi người cười giống nhau hay áp graphic burst vào mọi panel?
13. Reference roles và output contract có được tôn trọng? Không sao chép bố cục/ánh sáng/pose của ảnh neo ngoài phạm vi; branding đọc rõ ở crop đích, scene art không lẫn typography quảng cáo; controlled edit không đổi chi tiết ngoài phạm vi.

### 4.1. Nghiệm thu thay đổi v2.0 (Owner Gate)

[Hồ sơ thử A–E và đoạn dựng đối chiếu](../Videos/pilot01-weekend-plans/owner-review/zup01-v2-trial/README.md).

- Tạo nhóm benchmark đại diện, không chỉ banner: (A) cảnh café ban ngày có hai nhân vật với phản ứng đối lập; (B) cảnh đời thường ngoài trời; (C) reaction/punchline; (D) cảnh đêm mưa hoặc nội tâm; (E) sprite trên nền trắng ghép thử với master tương ứng. Nếu cần, thêm prop/empty environment để kiểm material continuity. Chọn tình huống thật từ production khi khả dụng.
- So sánh A/B v1.0 và v2.0 trên cùng nội dung, giữ camera, identity, trang phục và vật liệu trong bài test đổi màu; tách riêng bài test creative composition để tránh nhầm cải thiện palette với thay đổi bố cục.
- Nghiệm thu contact sheet và đoạn dựng ngắn với các reaction/cut có ý đồ, không chỉ ảnh branding. Kiểm độ đọc trên điện thoại, continuity giữa frame và chất liệu khi ghép sprite.
- Owner chọn benchmark mới, ghi đúng tệp thật, ID và vai trò vào reference registry / tài liệu hiện hành sau khi duyệt. Không khai báo PASS hoặc thay chuẩn production khi chưa có ảnh thử và xác nhận.
- Rà soát asset cũ theo ý đồ cảnh: giữ những ảnh đã đạt, sửa hoặc tạo lại những ảnh không đạt v2.0 sau khi chuẩn được duyệt. Không recolor hàng loạt cảnh đêm, không hy sinh chất lượng vì muốn tận dụng asset; không gen lại vô cớ chỉ vì tăng version.

## 5. Đồng bộ tài liệu liên quan (handoff)

- Tài liệu này là nguồn chuẩn cho Layer 1–2 và hướng dẫn Color Direction ở Layer 5. Giữ `ZUP-01`, schema profile, dữ liệu canonical, các ID nhân vật và workflow 6 lớp. Không thay triết lý English-only hoặc phương pháp học.
- Sau khi Owner duyệt, rà soát đúng tài liệu đang tồn tại: `Identity-and-Profile.md`, `Banner-Art-Direction.md`, `Poster-Art-Direction.md`, `Visual-Style-and-Workflow.md`, `README.md` (CH-7/CH-9), Niche/Style Guide, reference registry, profile `prompt_references`, template prompt và checklist/QG có tham chiếu ZUP-01/BP-14. Chỉ cập nhật những nơi thực sự mâu thuẫn; không tạo rule trùng nguồn chuẩn.
- Gỡ yêu cầu sao chép palette đêm mưa hoặc đính kèm BP-14 vô điều kiện trong các prompt cũ; không xóa benchmark BP-14 hoặc reference identity còn hữu ích. Thay bằng reference role và lựa chọn phù hợp. Các đường dẫn benchmark màu mới phải được xác minh trước khi ghi vào repo.
- Trước khi áp dụng: rà soát mâu thuẫn rule, chạy validator hiện có và báo cáo trạng thái riêng giữa kiểm kỹ thuật, nghiệm thu hình ảnh và Owner approval. Không tự đánh dấu PASS.
