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

Với **AMN-15 / ZUP-01**, dùng [Prompt Kit](../../Docs/Niches/AMN-15_English-Learning-System/Channel/ZUP-01_Tactile-Ink-and-Print_Prompt-Kit.md) để chọn reference theo vai trò. Với v2.0, đưa Primary Art Direction và Scene Color & Lighting từ kit vào prompt. BP-14 bổ sung nét mực và vật liệu khi cần. Nếu master hoặc benchmark đã duyệt cung cấp đủ thông tin chất liệu, bỏ đính kèm BP-14. Scene Direction giữ quyền quyết định màu và ánh sáng. Giữ Output Contract của CH-7. ZUP-01 v2.0 đã được Owner duyệt.

### Mandatory character packet for every image with a named character

Apply this rule to new images, controlled edits, sprites, expression sheets and learning examples. It applies to Owner-run prompts and to generation the Owner explicitly delegates to an assistant.

- For every named character visible in the image, include their complete current character specification and personality in the actual prompt. Use the published character profile and any newer Owner-approved corrections. Carry over adult age and proportions, likeness and features, skin and palette, outfit and accessories, core traits, social energy, humor, emotional style, signature behavior, acting direction and prohibitions.
- Translate personality into the shot. Specify gaze, posture, expression, gesture size and the character's reaction to the other people or the situation. Specify which costume and props match continuity.
- Attach the character's dossier, clean face reference, body and outfit reference, and a relevant pose or expression reference. Verify the files open, and name each attachment's role in the prompt. For AMN-15, assign separate identity, material, color/mood and continuity roles per the ZUP-01 Prompt Kit. If the tool caps attachments, assemble clearly ordered character reference sheets from the verified source files so character evidence stays present and readable.
- For groups, check each named character independently against their reference packet before using the output. Review face, visible accessories, age, proportions and acting at the intended screen size. Correct mismatches before integrating the image or starting the full build.

### Mandatory rules for Thumbnail & Cover AI prompts (`D-234`)
When preparing a YouTube `16:9` Thumbnail or `9:16` Shorts/Reels Cover prompt for Owner generation:
1. **Attach raw visual reference (`VA-*` / Character Dossier):** Never generate real historical equipment, uniforms, or named characters from text alone; always attach the verified reference file and lock distinctive hardware details explicitly (e.g., exact barrel count `6 × 106mm` on `M50 Ontos`, insignia matching actual branch).
2. **Resolution, Framing & Safe-Zone Contract:** Target `16:9` (`>= 1280×720`, prefer `1920×1080`) or `9:16` (`1080×1920`); leave bottom-right corner clear for video duration timestamps on `16:9`, and keep **top `15%`** and **bottom `26%`** clear of headlines, focal subjects, and badges (`ILLUSTRATION` / `MUSEUM PHOTO`) on `9:16`.
3. **Preserve Source Signage & Serials:** When enhancing/relighting real museum or archival photos, instruct *"preserve original museum signage, slogans, and vehicle serial markings verbatim"* (no hallucinated or dropped words).
4. **Provenance & Disclosure Check:** Require compact honest `ILLUSTRATION` or `MUSEUM PHOTO` badge inside safe zones when stylized/non-archival, and verify niche `Altered content` settings before upload (`Platform-Settings.md`).
5. **Pre-Publish Acceptance Gate:** Visually inspect returned AI images for exact barrel/feature counts, signage spelling, resolution, and safe-zone clearance; if AI distorts hardware counts or historical signage after retries, composite deterministically in Pillow from raw `VA-*` (§3).

## 3. Allowed Local Image Processing
Once the Owner provides the generated image (or when working from existing repository reference assets), the assistant **may** use Python (`Pillow`, `OpenCV`) locally for deterministic post-processing:
- Format conversion, resizing, cropping
- Background removal to `RGBA` (`alpha` channel cleanup)
- Programmatic geometric overlays (speech bubbles, speed lines, simple `manpu` shapes, composite previews).
