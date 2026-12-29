# Image Generation Policy — Owner Generates, Assistant Prepares Prompts & References

**Status:** Active (Owner instruction 2026-12-03; delegation updated by Owner 2026-12-22)

## 1. Hard Rule
- **The Owner generates images by default, or delegates a batch to an assistant.** When the Owner delegates generation (for example "gen đi"), the assistant generates that batch directly under the same character packet, visual-reference and acceptance rules, shows the actual images, and reports defects honestly. Delegation covers the named batch and its direct fixes; a new topic needs a new delegation.

## 2. Assistant Deliverable When an Image Is Needed
Instead of generating an image, prepare a ready-to-run **Image Generation Brief** for the Owner containing:
1. **Target file:** Exact filename and workspace path where the Owner should drop/save the image (or hand back in chat).
2. **Reference image(s):** Exact clickable `file:///` path(s) to the master character/style reference sheets (e.g., `BP-01..BP-28`, `Channel/visual-references/samples/...`) so the Owner can attach them as visual references.
3. **Copy-paste Prompt (English) — or Directing Spec when the Owner's tool reads the doc directly:** Full prompt (when required by the tool) specifying:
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


### Mandatory anatomy, scale, costume and emotion locks (owner direction 2026-12-22)

- **Anatomy:** realistic proportions, about 7–7.5 head-heights for adults and about 7 for teenagers. Natural head, torso, arms, hands, legs and feet. No doll or anime faces, no oversized eyes, no elongated model legs, no tiny heads.
- **Scale:** every person in one frame shares one human scale; heads are nearly the same size unless true perspective distance explains the difference. A teenager is never drawn as a small child beside adults, and no adult is a giant beside a teenager.
- **Costume, era, context & body-state logic (updated 2026-12-29):** Outfit MUST pass **5 real-world checks per frame**, never carry over lazily from the previous shot or anchor sheet:
  1. **Era & class:** match the exact period and social status (e.g., 1930s Hanoi schoolgirl vs. wealthy wife vs. scullery/kitchen work vs. long-distance travel vs. Saigon cheap hotel).
  2. **Place & activity:** school ≠ street outing ≠ hosting guests ≠ ceremony ≠ eating dinner at home ≠ kitchen chores ≠ sleeping ≠ waking up ≠ bathing ≠ travel. Never put a character to bed, in the kitchen, or just woken up wearing street/ceremony dress (`áo dài` / formal suit) unless the scene explicitly justifies why they could not change.
  3. **Time of day & physiological state:** state real body/hair/makeup cues matching the clock and prior action — e.g., **just woke up** (rumpled sleepwear, uncombed/slightly messy hair, bare face, heavy eyes); **post-bath** (damp hair, clean bare skin, dry loose home clothes); **returned from sun/rain** (light sweat/damp hem, faded lipstick, dusty shoes); **ill/exhausted** (pale, crumpled fabric, undone hair).
  4. **No vague or slash-choice outfits & identity-only anchor guard:** **FORBID** ambiguous `"A / B"` costume specs (e.g., never write `"áo cánh/áo dài"`) AND **FORBID** vague garment/color labels (e.g., never write `"light-colored dress"`, `"dark áo dài"`, `"áo màu nhạt"`, `"áo thường"`, `"tông sẫm"` without naming the **exact garment type + exact color + fabric/sleeve**). Whenever one scene spans multiple days, times of day, or indoor ↔ outdoor activities, **split the outfits explicitly by beat/context** (never copy one outdoor dress across the whole scene). If keeping an outdoor/formal outfit indoors across a hard beat (e.g., fainting before changing), **state the reason explicitly**. Whenever attaching a character anchor whose drawn outfit differs from the scene (e.g., an anchor showing only `áo dài` for a sleep/home/kitchen shot), write explicitly: **`face/hair identity ONLY — DO NOT copy the anchor's outfit`**.
  5. **Role, ritual & occasion full styling kit (anti-Anchor-Gravity):** Whenever a scene puts a character in a distinct social role, ceremony, or special occasion (e.g., wedding, funeral, gala, court, graduation, pilgrimage, military duty, sickbed), **do NOT merely recolor the anchor's everyday outfit**. Verify authentic cultural/period ritual styling for that setting and lock **all `6` styling layers head-to-toe**: `hairstyle · headwear/hairpins · jewelry/insignia · makeup level · footwear · hand props`. Character anchors lock **face, age, and proportions ONLY — NEVER force the anchor's default everyday hairstyle** (e.g., loose hair) onto formal/ritual scenes; tag **`face identity ONLY — DO NOT copy the anchor's default hair/outfit`** whenever the occasion changes hair or headwear. Where dramatic contrast helps (e.g., wedding → stripping down before a mirror), design an intentional **transformation arc** (`full kit → removing pieces → bare/home state`).
- **Beauty standard:** where the channel art direction calls for an idealized heroine, she is strikingly beautiful (luminous skin, expressive naturalistic eyes matching human proportions — never oversized doll/anime eyes — delicate oval face, soft rose lips, glossy hair) and the material matches the approved style reference. Beauty never becomes doll-like or sexualized, especially for teenage characters.
- **Emotion restraint:** composed dignity is the default. Dry eyes, quiet gaze, silence and props carry sadness; tears are reserved for rare emotional peaks. No sappy crying as a default expression.
- **Prop logic:** a prop exists once. If a hat has fallen, nobody still wears it; if a notebook was placed down, hands and eyelines agree with that action.

### Acceptance gate before delivery

Inspect every generated image at full size before showing or committing it. Check: anatomy and inter-character scale; face identity against anchors; costume age/stage; grid count and reading order (comic-page mode only); subtitle band clear of faces/hands/key props (**legacy comic/reserved-band layouts only** — `VP-906` cinematic full-bleed uses full `16:9` with no reserved subtitle band); no text, letters, numbers, UI, badges or watermarks; prop logic; emotion restraint. Report defects found in the same message as the images. A praised image is not a locked style until the Owner confirms it.

### Binary asset delivery to the repository

The GitHub MCP connector pushes text files only; PNG/WebP binaries are rejected. **Format policy:** keep **masters for character anchors, multi-frame grids awaiting slicing, and editable intermediates** as **`PNG` (lossless)** (avoid repeatedly re-saving lossy files and avoid `JPG` compression artifacts on smooth skin/dark hair); encode **final film frame batches** as optimized **`WebP` (`1920×1080` or `2048×1152`, quality `~90`)** for fast Drive/`vidkit` delivery under `D-028` (`< 50 MiB/file`). Plan delivery before generating a batch: commit and push global text straight to `main` (or in the niche's dedicated git worktree, merging directly with no PR per `D-173`); deliver large binary sets via Drive / zip upload or an Owner-approved direct git push when within repo-size limits. Never promise a binary push through MCP.

## 3. Allowed Local Image Processing
Once the Owner provides the generated image (or when working from existing repository reference assets), the assistant **may** use Python (`Pillow`, `OpenCV`) locally for deterministic post-processing:
- Format conversion, resizing, cropping
- Background removal to `RGBA` (`alpha` channel cleanup)
- Programmatic geometric overlays (speech bubbles, speed lines, simple `manpu` shapes, composite previews).
