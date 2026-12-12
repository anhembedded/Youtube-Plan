# Image Generation Policy — Owner Generates, Assistant Prepares Prompts & References

**Status:** Active (Owner instruction, `2026-12-03`: *"Bạn rule, đưa promt vs image refer cho Owner gen ảnh, gemini ko dc gen"*)

## 1. Hard Rule
- **The Owner generates images by default.** Assistants prepare the brief and reference files.
- **Explicit delegation applies to the named batch only.** When the Owner asks an assistant to generate that batch, the assistant follows the same character packet, visual-reference and acceptance rules. Future batches use the default unless the Owner delegates them.

## 2. Assistant Deliverable When an Image Is Needed
Instead of generating an image, prepare a ready-to-run **Image Generation Brief** for the Owner containing:
1. **Target file:** Exact filename and workspace path where the Owner should drop/save the image (or hand back in chat).
2. **Reference image(s):** Exact clickable `file:///` path(s) to the master character/style reference sheets (e.g., `BP-01..BP-28`, `Channel/visual-references/samples/...`) so the Owner can attach them as visual references.
3. **Copy-paste Prompt (English):** Full prompt specifying:
   - Character identity / style (`Zodiac Urban Pop ZUP-01`, `CED-01`, etc., following `Character-Consistency-Bible.md` when applicable)
   - Exact framing, pose, expression, and camera angle
   - Background requirement (`SOLID PURE WHITE #FFFFFF` for character/prop cutouts; `16:9` widescreen with no characters/text for backgrounds)
   - Negative constraints (no chibi, no text/watermarks/borders, no third-party logos `C1`).

Với **AMN-15 / ZUP-01**, đưa nguyên khối **Primary Art Direction — Cinematic Tactile Ink & Print** vào mỗi prompt và luôn đính kèm [BP-14 rooftop](../../Docs/Niches/AMN-15_English-Learning-System/Channel/visual-references/samples/ref-08_rooftop-want-some-company.jpg) làm chuẩn mỹ thuật, kể cả khi sửa ảnh. Đính master cảnh để giữ bố cục, ánh sáng có nguồn và continuity. Theo CH-7, chọn **Comic Page Generation**, **Individual Shot Generation** hoặc **Master Frame + Controlled Edit** theo cut. Output Comic Page được phép có nhiều ô, viền và gutter để tách; output shot lẻ hoặc edit khóa tỷ lệ, crop và viền theo bố cục dùng thật. [ZUP-01 Prompt Kit](../../Docs/Niches/AMN-15_English-Learning-System/Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md#11-output-contract-theo-cách-tạo-artwork)

### Mandatory character packet for every image with a named character

Apply this rule to new images, controlled edits, sprites, expression sheets and learning examples. It applies to Owner-run prompts and to generation the Owner explicitly delegates to an assistant.

- For every named character visible in the image, include their complete current character specification and personality in the actual prompt. Use the published character profile and any newer Owner-approved corrections. Carry over adult age and proportions, likeness and features, skin and palette, outfit and accessories, core traits, social energy, humor, emotional style, signature behavior, acting direction and prohibitions.
- Translate personality into the shot. Specify gaze, posture, expression, gesture size and the character's reaction to the other people or the situation. Specify which costume and props match continuity.
- Attach the character's dossier, clean face reference, body and outfit reference, and a relevant pose or expression reference. Verify the files open, and name each attachment's role in the prompt. Keep BP-14 and the scene master in their own roles for AMN-15. If the tool caps attachments, assemble clearly ordered character reference sheets from the verified source files so character evidence stays present and readable.
- For groups, check each named character independently against their reference packet before using the output. Review face, visible accessories, age, proportions and acting at the intended screen size. Correct mismatches before integrating the image or starting the full build.

## 3. Allowed Local Image Processing
Once the Owner provides the generated image (or when working from existing repository reference assets), the assistant **may** use Python (`Pillow`, `OpenCV`) locally for deterministic post-processing:
- Format conversion, resizing, cropping
- Background removal to `RGBA` (`alpha` channel cleanup)
- Programmatic geometric overlays (speech bubbles, speed lines, simple `manpu` shapes, composite previews).
