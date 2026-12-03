# Image Generation Policy — Owner Generates, Assistant Prepares Prompts & References

**Status:** Active (Owner instruction, `2026-12-03`: *"Bạn rule, đưa promt vs image refer cho Owner gen ảnh, gemini ko dc gen"*)

## 1. Hard Rule
- **AI assistants (including Gemini and `image-generator` subagents) MUST NOT generate images directly.** Never invoke `image-generator` or `generate_image` to create artwork, backgrounds, character poses, expressions, or props.
- **All AI image generation is executed by the Owner.**

## 2. Assistant Deliverable When an Image Is Needed
Instead of generating an image, prepare a ready-to-run **Image Generation Brief** for the Owner containing:
1. **Target file:** Exact filename and workspace path where the Owner should drop/save the image (or hand back in chat).
2. **Reference image(s):** Exact clickable `file:///` path(s) to the master character/style reference sheets (e.g., `BP-01..BP-28`, `Channel/visual-references/samples/...`) so the Owner can attach them as visual references.
3. **Copy-paste Prompt (English):** Full prompt specifying:
   - Character identity / style (`Zodiac Urban Pop ZUP-01`, `CED-01`, etc., following `Character-Consistency-Bible.md` when applicable)
   - Exact framing, pose, expression, and camera angle
   - Background requirement (`SOLID PURE WHITE #FFFFFF` for character/prop cutouts; `16:9` widescreen with no characters/text for backgrounds)
   - Negative constraints (no chibi, no text/watermarks/borders, no third-party logos `C1`).

## 3. Allowed Local Image Processing
Once the Owner provides the generated image (or when working from existing repository reference assets), the assistant **may** use Python (`Pillow`, `OpenCV`) locally for deterministic post-processing:
- Format conversion, resizing, cropping
- Background removal to `RGBA` (`alpha` channel cleanup)
- Programmatic geometric overlays (speech bubbles, speed lines, simple `manpu` shapes, composite previews).
