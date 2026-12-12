# `ZUP-01` — *Tactile Ink & Print* Material Profile & `6`-Layer ImageGen Prompt Kit (`AMN-15`)

- **Trạng thái:** `v1.0 Approved Material Profile` (`2026-12-05`) — Owner chấm **`9/10`** trên `2` sprite thử nghiệm `Gemma` & `Cap` đối chiếu với `BP-14` (*Rio & Libby rooftop*).
- **Chuẩn theo cảnh.** Master frame điện ảnh đã duyệt của cảnh hoặc sequence cung cấp bối cảnh, bố cục, nguồn sáng và continuity. Xem §2.0.
- **Reference mỹ thuật bắt buộc cho mọi lượt tạo hoặc sửa ảnh AMN-15:** [ref-08_rooftop-want-some-company.jpg](visual-references/samples/ref-08_rooftop-want-some-company.jpg) (`BP-14` — *Rio & Libby* trên sân thượng đêm mưa). Không dùng các sprite digital bóng bẩy đời đầu làm chuẩn chất liệu.
- **Nguồn nhân vật & số đo:** [Zodiac-Universe_Character-Bible.md](Zodiac-Universe_Character-Bible.md) (`CH-9`) và [AMN15_Character_Canon_v1.json](visual-references/AMN15_Character_Canon_v1.json).

---

## 1. Kiến trúc `6` Lớp Lắp ghép Prompt (`AMN-15`)

| Lớp | Nội dung | Phạm vi áp dụng |
| :-: | :--- | :--- |
| **01** | **Art Style:** `ZUP-01 — Zodiac Urban Pop` | Cố định toàn kênh |
| **02** | **Material Profile:** `Tactile Ink & Print` (+ `Negative Prompt` + `Sprite Material Consistency` nếu là sprite) | Cố định toàn kênh |
| **03–04** | **Character Visual DNA & Personality/Acting:** Visual · Personality · Acting Direction · `DO NOT` · Signature Behavior · Dialogue Voice | **Nguồn gốc duy nhất:** đọc trực tiếp từ `Channel/characters/<char_id>/profile.json` + đính kèm `prompt_references` (`chr-*`, `BP-14`) |
| **05** | **Scene Direction:** Pose · Action · Emotion · Lighting | Thay đổi theo từng asset |
| **06** | **Output Contract:** Comic page / individual shot / controlled edit · Aspect ratio · Crop/overlay zones | Chọn theo ý đồ ở CH-7 |

### 1.1. Output Contract theo cách tạo artwork

- **Comic Page Generation.** Ghi kích thước trang và số panel, sơ đồ ô, danh sách hành động và ref chung. Cho phép viền và gutter sạch trên trang nguồn. Giữ mặt và đạo cụ đủ xa mép trong để crop. Giữ các bề mặt cần đặt nội dung động sạch chữ, số và UI. Kiểm độ phân giải mỗi ô theo kích thước hiển thị lớn nhất.
- **Individual Shot Generation.** Ghi tỷ lệ theo khung đích, nội dung cần thấy và khoảng an toàn. Chốt có giữ viền trong ảnh hay để Vidkit thêm viền cho đồng nhất ở từng shot.
- **Master Frame + Controlled Edit.** Ghi rõ ảnh neo, kích thước pixel và các chi tiết được phép thay đổi. Giao trạng thái tách file và khớp tọa độ với ảnh neo khi dựng nối.
- **Matched Acting Sheet.** Có thể giao nhiều biểu cảm hoặc pose trong một sheet nếu dùng cùng góc máy. Khóa camera, tỷ lệ đầu, hình học nền, trang phục, ánh sáng và đạo cụ. Ghi vùng cần đổi của từng pose và vùng crop đích. Khi ô cần lên toàn màn hình, kiểm độ phân giải sau tách rồi đặt riêng ô nếu cần.

Mỗi phương thức dùng cùng Primary Art Direction §2.0 và reference nhân vật, outfit, bối cảnh. [Quy tắc đạo diễn CH-7](README.md#ch-7--quy-tắc-đạo-diễn-hình-ảnh-cho-cảnh-truyện)

---

## 2. Layer 1–2 — Master Material Prompt, Negative Prompt & Sprite Lock

### 2.0 Primary Art Direction — Cinematic master frame

Dán block này vào từng prompt ZUP-01. Đính kèm [BP-14](visual-references/samples/ref-08_rooftop-want-some-company.jpg) trong mọi lượt tạo hoặc sửa ảnh, kể cả controlled edit, prop hoặc cảnh không có nhân vật. Dùng BP-14 cho nét mực, hạt giấy in, chất liệu và cách vẽ gương mặt. Dùng master theo cảnh cho bối cảnh, bố cục, nguồn sáng và continuity. Khi chưa có master riêng, dùng master đã duyệt gần nhất về bối cảnh và ánh sáng.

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
```

### 2.1 Master Material & Rendering Style (`ZUP-01 — Tactile Ink & Print`)
```text
Zodiac Urban Pop (ZUP-01) — Tactile Ink & Print Material Profile.
Premium hand-inked contemporary urban graphic novel illustration with the tactile richness of professionally printed comic books (use the attached BP-14 as the required rendering reference and the approved scene master for scene continuity).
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
Rich but controlled color palette, nuanced midtones, natural shadow colors and selective saturated accents that preserve each character's individual fashion identity.
Cinematic lighting translated into traditional two-dimensional comic illustration, with natural atmospheric depth and carefully balanced contrast.
Subtle matte printed-paper finish, fine ink grain and tactile surface character. Texture must be integrated into the illustration itself, not applied as a heavy uniform noise filter.
The final artwork should feel like a beautifully illustrated physical graphic novel, not a polished digital avatar, plastic character render or AI-generated glamour portrait.
Prioritize artistic authenticity, character personality, material richness and emotional subtlety over digital perfection.
```

### 2.2 Negative Prompt (Chống cảm giác nhựa & bóng bẩy)
```text
Avoid glossy digital illustration, plastic skin, waxy skin, airbrushed beauty rendering, excessive skin smoothing, artificial glamour lighting, overly saturated orange skin, reflective synthetic hair, polished CGI surfaces, 3D rendering, doll-like faces, generic attractive anime faces, oversized eyes, chibi anatomy, vector-perfect outlines, sterile digital gradients, exaggerated rim lighting, excessive bloom, artificial specular highlights, oversharpening, excessive contrast, uniform heavy grain overlays, distressed vintage filters and excessive sepia coloration.
Avoid beautifying or redesigning the character's canonical facial structure.
Do not sacrifice character identity or material authenticity for visual polish.
```

### 2.3 Sprite Material Consistency Block (Bắt buộc khi gen Character Sprite)
```text
SPRITE MATERIAL CONSISTENCY:
Treat this sprite as a character extracted from the approved cinematic master frame. Use the Rio & Libby rooftop material benchmark as support.
Preserve exactly the same visual rendering language, facial anatomy, ink density, textile details, matte skin treatment, hair rendering and printed-comic material quality found in the reference scene.
The isolated character must visually belong inside the original graphic novel environment when composited onto the background. Removing the environment must not change the character's artistic material, lighting philosophy or rendering style.
Use a pure solid white background (#FFFFFF) or genuine transparent alpha background. Keep all paper grain, halftone and ink textures confined to the character artwork; the empty background must remain completely clean.
No ground shadow, no text, no labels, no decorative border.
Maintain consistent anatomical scale, facial identity, costume details and registration anchors across all expression and pose variations.
```

---

## 3. Layer 3–4 — Nguồn Chuẩn tại `Channel/characters/<char_id>/profile.json`

Toàn bộ dữ liệu `Layer 3–4` (**`visual`**, **`personality`**, **`acting_direction`**, **`do_not`**, **`signature_behavior`**, **`dialogue_voice`**) và danh sách ảnh đính kèm **`prompt_references`** được lưu tập trung trong từng tệp `profile.json` (tương thích `FileCharacterBundleSource` của `vidkit`). **Khi viết thoại hoặc tạo prompt hình ảnh có nhân vật nào, bắt buộc đọc trực tiếp từ `profile.json` của nhân vật đó và đính kèm `prompt_references` + [BP-14](visual-references/samples/ref-08_rooftop-want-some-company.jpg):**

| ID | Nhân vật | Tệp hồ sơ gốc (`One Source of Truth`) |
| :-: | :--- | :--- |
| `CHR-01` | **Gemma** (*The Creative Chaos*, cô gái châu Á) | [Profile](characters/gemma/profile.json) · [Sheet khuôn mặt](characters/gemma/ref_plates/gemma_owner_face_anchor.png) · [Sheet biểu cảm và cử chỉ](characters/gemma/ref_plates/gemma_owner_gesture_anchor.png) |
| `CHR-02` | **Cap** (*The Strategist*) | [characters/cap/profile.json](characters/cap/profile.json) |
| `CHR-03` | **Rio** (*The Silent Observer*) | [characters/rio/profile.json](characters/rio/profile.json) |
| `CHR-04` | **Leo** (*The Showman*) | [characters/leo/profile.json](characters/leo/profile.json) |
| `CHR-05` | **Archer** (*The Experienced Wanderer*) | [characters/archer/profile.json](characters/archer/profile.json) |
| `CHR-06` | **Libby** (*The Adaptive Soul*) | [characters/libby/profile.json](characters/libby/profile.json) |

---

## 4. Visual QA Checklist (`9` Tiêu chí Nghiệm thu Ảnh sau khi Gen)

Trước khi đưa bất kỳ ảnh mới nào vào sản xuất chính thức (`Mode A`, `Mode B` hoặc `Notebook`), đối chiếu nét mực, chất liệu, hạt giấy và cách vẽ gương mặt với **BP-14**, rồi kiểm bố cục, ánh sáng và continuity với **master frame của cảnh**:
1. Nhân vật có đúng khuôn mặt canonical (`ZUP-01` & `AMN15_Character_Canon_v1.json`) không?
2. Biểu cảm và tư thế có phản ánh đúng tính cách + acting direction của nhân vật không?
3. Da có tự nhiên, matte và **không** bóng nhựa / cam gắt không?
4. Tóc có chất mực vẽ (khối mực + sợi chọn lọc) thay vì bóng CGI không?
5. Có cảm nhận được sự khác biệt chất liệu giữa **len, denim, tweed, ren, nhung** không?
6. Nét mực có tự nhiên và có biến thiên độ dày (không đều tăm tắp kiểu vector) không?
7. Texture giấy & halftone có tích hợp tinh tế trong nét vẽ (không phải lớp noise phủ đều)?
8. Sprite khi ghép vào background có cùng ngôn ngữ mỹ thuật và ánh sáng không?
9. Tổng thể artwork có cảm giác như **graphic novel đương đại in trên giấy thật** không?
