# `ZUP-01` — *Tactile Ink & Print* Material Profile & `6`-Layer ImageGen Prompt Kit (`AMN-15`)

- **Trạng thái:** `v1.0 Approved Material Profile` (`2026-12-05`) — Owner chấm **`9/10`** trên `2` sprite thử nghiệm `Gemma` & `Cap` đối chiếu với `BP-14` (*Rio & Libby rooftop*).
- **Primary Material & Rendering Reference:** [ref-08_rooftop-want-some-company.jpg](visual-references/samples/ref-08_rooftop-want-some-company.jpg) (`BP-14` — *Rio & Libby* trên sân thượng đêm mưa). Không dùng các sprite digital bóng bẩy đời đầu làm chuẩn chất liệu.
- **Nguồn nhân vật & số đo:** [Zodiac-Universe_Character-Bible.md](Zodiac-Universe_Character-Bible.md) (`CH-9`) và [AMN15_Character_Canon_v1.json](visual-references/AMN15_Character_Canon_v1.json).

---

## 1. Kiến trúc `6` Lớp Lắp ghép Prompt (`AMN-15`)

| Lớp | Nội dung | Phạm vi áp dụng |
| :-: | :--- | :--- |
| **01** | **Art Style:** `ZUP-01 — Zodiac Urban Pop` | Cố định toàn kênh |
| **02** | **Material Profile:** `Tactile Ink & Print` (+ `Negative Prompt` + `Sprite Material Consistency` nếu là sprite) | Cố định toàn kênh |
| **03–04** | **Character Visual DNA & Personality/Acting:** Visual · Personality · Acting Direction · `DO NOT` · Signature Behavior · Dialogue Voice | **Nguồn gốc duy nhất:** đọc trực tiếp từ `Channel/characters/<char_id>/profile.json` + đính kèm `prompt_references` (`chr-*`, `BP-14`) |
| **05** | **Scene Direction:** Pose · Action · Emotion · Lighting | Thay đổi theo từng asset |
| **06** | **Output Contract:** Aspect ratio · Background · Composition · Text/No-text constraints | Thay đổi theo từng asset |

---

## 2. Layer 1–2 — Master Material Prompt, Negative Prompt & Sprite Lock

### 2.1 Master Material & Rendering Style (`ZUP-01 — Tactile Ink & Print`)
```text
Zodiac Urban Pop (ZUP-01) — Tactile Ink & Print Material Profile.
Premium hand-inked contemporary urban graphic novel illustration with the tactile richness of professionally printed comic books (match the material rendering quality of the attached Rio & Libby rooftop reference).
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
Treat this character sprite as an extracted character from the supplied hand-inked graphic novel reference (Rio & Libby rooftop material benchmark), not as a newly redesigned digital character portrait.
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
| `CHR-01` | **Gemma** (*The Creative Chaos*) | [characters/gemma/profile.json](characters/gemma/profile.json) |
| `CHR-02` | **Cap** (*The Strategist*) | [characters/cap/profile.json](characters/cap/profile.json) |
| `CHR-03` | **Rio** (*The Silent Observer*) | [characters/rio/profile.json](characters/rio/profile.json) |
| `CHR-04` | **Leo** (*The Showman*) | [characters/leo/profile.json](characters/leo/profile.json) |
| `CHR-05` | **Archer** (*The Experienced Wanderer*) | [characters/archer/profile.json](characters/archer/profile.json) |
| `CHR-06` | **Libby** (*The Adaptive Soul*) | [characters/libby/profile.json](characters/libby/profile.json) |

---

## 4. Visual QA Checklist (`9` Tiêu chí Nghiệm thu Ảnh sau khi Gen)

Trước khi đưa bất kỳ ảnh mới nào vào sản xuất chính thức (`Mode A`, `Mode B` hoặc `Notebook`), đối chiếu trực tiếp với **`BP-14` (`ref-08_rooftop-want-some-company.jpg`)**:
1. Nhân vật có đúng khuôn mặt canonical (`ZUP-01` & `AMN15_Character_Canon_v1.json`) không?
2. Biểu cảm và tư thế có phản ánh đúng tính cách + acting direction của nhân vật không?
3. Da có tự nhiên, matte và **không** bóng nhựa / cam gắt không?
4. Tóc có chất mực vẽ (khối mực + sợi chọn lọc) thay vì bóng CGI không?
5. Có cảm nhận được sự khác biệt chất liệu giữa **len, denim, tweed, ren, nhung** không?
6. Nét mực có tự nhiên và có biến thiên độ dày (không đều tăm tắp kiểu vector) không?
7. Texture giấy & halftone có tích hợp tinh tế trong nét vẽ (không phải lớp noise phủ đều)?
8. Sprite khi ghép vào background có cùng ngôn ngữ mỹ thuật và ánh sáng không?
9. Tổng thể artwork có cảm giác như **graphic novel đương đại in trên giấy thật** không?
