# AI Image Defect Taxonomy (`DEF-1` to `DEF-8`)

> Reference guide for [`image-qa`](../SKILL.md). Synthesizes **real production failure patterns** from narrative oil-painting & illustrated pipelines (including documented multi-scene audits where `69` masters yielded only `11` clean passes before tightening rules) and **2025–2026 generative-image industry findings** on anatomy, lighting, mirrors, physics, and multi-frame consistency. Strictly niche-agnostic: apply niche-specific thresholds from `Docs/Niches/<niche>/rules/image-qa.md`.

---

## Quick Severity & Fix-Route Guide

| Route code | When to use | Never do |
| :--- | :--- | :--- |
| **`REGEN_3REF`** | Good composition/identity, **surface/skin texture defect only** — attach (1) defective frame, (2) character anchor, (3) approved clean style ref | Blur, denoise, sharpen, or "fix skin" inside video renderer |
| **`REGEN_PACKET`** | Wrong character, wrong age, leaked outfit, flat stage blocking, systemic anatomy breakdown | Repeatedly tweak a fundamentally broken image |
| **`REGIONAL_INPAINT`** | Strong frame overall with **one localized flaw** (hand grip, extra finger, mirror error, small prop typo) | Regenerate the whole frame and lose great acting/light |
| **`BRIEF_FIX`** | `≥ 2` frames repeat the same defect — missing anchor, ambiguous `"A/B"` outfit, vague staging | Burn credits retrying an under-specified brief |
| **`REFRAME_LIMIT`** | Mild softness or minor edge artifact outside focal zone | Zoom past niche crop cap (amplifies coarse texture) |
| **`ACCEPT_MINOR`** | Tiny non-focal flaw invisible at target viewing size/duration | Hide it — still log it honestly for the Owner |

---

## The 8 Real-World AI Image Pain Points

### `DEF-1` · Identity, Age & Inter-Character Scale Drift
- **Why AI fails:** Reference conditioning keeps basic likeness in front portraits, yet profile/3⁄4 turns, strong emotion, or crowding cause face morphing, age jumps (`±15–20` years), and inconsistent head-height ratios (teens shrunk like children beside adults, or adults scaled as giants).
- **What to inspect:**
  - Compare face structure, nose/brow/jaw, hairstyle, and signature marks directly against the locked identity anchor.
  - Measure rough head-heights across characters standing on the same depth plane (`~7–7.5` heads adult; `~7` teen; heads near-equal unless perspective explains size).
  - Verify **beauty/prominence hierarchy**: background or secondary roles must not visually outshine the lead.
- **Typical severity:** Wrong person / major age jump (`> 10` yr) = **`Critical` / `Major`**; subtle side-angle drift = **`Minor`**.

### `DEF-2` · Costume, Era & Body-State Leakage
- **Why AI fails:** Generators cling to the **anchor image's iconic outfit** and the **previous shot's visual tokens**, dressing characters in street/ceremony outfits while sleeping, waking, cooking, or resting; buttons, collars, jewelry, and hairstyles also swap sides mid-scene.
- **What to inspect:**
  - Era & class match (period-accurate cut, fabric, footwear — zero modern zippers, watches, glasses, or synthetics leaking into period scenes).
  - Place/activity match (`home ≠ street ≠ ceremony ≠ kitchen ≠ sleep ≠ bath ≠ travel`).
  - Physiological state matches the clock: *just woke* (rumpled clothes, uncombed hair, bare face), *post-bath* (damp hair, dry loose home clothes), *after rain/sun* (damp hem, faded makeup, light sweat), *ill/exhausted* (pale, creased fabric).
  - Micro-drift across cut neighbors: buttons/parting/earrings/collar side/sleeve length.
- **Typical severity:** Formal anchor outfit in bed/kitchen/bath = **`Major`**; anachronistic modern object = **`Critical` / `Major`**; tiny button flip = **`Minor`**.

### `DEF-3` · Hands, Grip & Anatomical Occlusion
- **Why AI fails:** Simple solo portraits rarely fail modern models anymore, **but** diffusion models still lack a 3D physics/occlusion solver. **Complex interactions break constantly**: interlocking hands, shaking hands, tight grips around pens/cups/letters/handles, hands touching faces/collars, and small hands in wide/crowd shots.
- **What to inspect:**
  - Count fingers & joints only after checking **grip physics**: do fingers actually wrap *around* the object or float/pass *through* it?
  - Check interlocking hands, hugs, shoulders/wrists (merged fingers, reversed thumbs, extra wrist bends).
  - Zoom into **small hands in medium/wide shots** (melted claws, mitten shapes) and feet/shoes touching the floor (floating heels, twisted ankles).
- **Typical severity:** Broken focal hand/grip/extra limb = **`Major`**; tiny warped crowd hand far from focus = **`Minor`**.

### `DEF-4` · Lighting Direction, Shadow & Multi-Source Physics
- **Why AI fails:** Models paint cinematic *mood* convincingly while violating optics — key light on the left with shadows falling left or straight down, unmotivated rim glow, or **multi-source confusion** (candle + window + neon producing flat, contradictory highlights with zero ambient occlusion).
- **What to inspect:**
  - Trace primary light source(s) (window, lamp, candle, sun, door slit) and verify **cast shadows point away consistently**.
  - Check contact shadows/ambient occlusion under feet, cups, chairs, and resting hands (missing contact shadows make objects look pasted/floating).
  - Verify dramatic light split where the scene requires power/mood contrast (flat equal illumination across all actors destroys tension).
- **Typical severity:** Contradictory focal shadow or flat stage lighting violating scene brief = **`Major`**; subtle bounce inconsistency = **`Minor`**.

### `DEF-5` · Mirrors, Glass & Reflections (*The Optical Blind Spot*)
- **Why AI fails:** Generative models predict 2D pixels instead of ray-tracing light. Mirrors and glass remain one of the hardest defects across all flagship models in 2025–2026:
  - **The "Vampire Effect":** subject or tabletop prop disappears entirely from the mirror/window reflection.
  - **Wrong Room / Wrong Angle:** reflection shows an impossible angle, reversed pose that doesn't match the foreground, or an unrelated room layout.
  - **Independent Ghost Subject:** reflected figure turns its head, cries, or wears a different outfit/hairstyle than the foreground figure.
- **What to inspect:** match foreground head angle, hand position, outfit, prop placement, and background geometry directly against the reflected surface.
- **Typical severity:** Missing/contradictory focal mirror reflection = **`Critical` / `Major`**; minor background window reflection blur = **`Minor`**.

### `DEF-6` · Spatial Logic, Prop Permanence, Physics & Garbled Text
- **Why AI fails:** Models lack object permanence and commonsense physics across a frame or sequence.
- **What to inspect:**
  - **Prop permanence across cuts:** if a hat fell off, nobody is still wearing it; if a diary was handed over, it is not still on the old table.
  - **Paired-object symmetry:** left vs. right shoes matching color/style, matching earrings, matching eyeglasses frames, consistent door hinge/knob side.
  - **Commonsense physics:** pouring liquids flowing upward/behind cups, smoke/rain/cloth blowing opposite directions, floating chairs, impossible staircases/doorways.
  - **Text/UI/watermark contamination:** gibberish signage, unintended words painted onto walls, baked-in subtitles, speech bubbles, logos, or watermarks (when the niche locks clean artwork).
- **Typical severity:** Readable garbled text/logo/watermark, breached safety/withhold rule, or impossible focal physics = **`Critical`**; mismatched paired prop (e.g. shoe color) = **`Major`**.

### `DEF-7` · Storytelling Failure — Theater Blocking, Dead Eyelines & Literalism
- **Why AI fails:** Without strict cinematic framing, generators produce pretty "stock" tableaus instead of film frames:
  - **Flat Stage Blocking:** `≥ 3` actors lined horizontally along the X-axis, eye-level camera perpendicular to a back wall, or **dollhouse cutaway** showing two rooms simultaneously.
  - **Dead Eyelines / Posing *Near* Each Other:** characters look off-frame or at the camera instead of *at* each other, turning emotional dialogue into a posed group/wedding-album photo.
  - **Emotional Over-Acting:** default melodramatic crying, wide-open screaming mouths, or stiff soap-opera poses where restraint/dry eyes were directed.
  - **Prompt Leakage / Literalism:** abstract concepts painted literally (e.g. a wall displaying the word *"STRESSED"*, floating metaphor icons, or drawing every noun mentioned in dialogue).
- **What to inspect:** run the **mute test** — with zero captions/audio, can you tell *who holds power, what changed, and what is being hidden*? Check `FG / MG / BG + occlusion` depth, eye path (`A → B → C`), and eyeline lock.
- **Typical severity:** Flat lineup/cutaway/catalog pose replacing directed cinematic blocking, or literalized prompt leakage = **`Major`** (or **`Critical`** if it spoils a withheld reveal/safety rule).

### `DEF-8` · Surface Material, AI Sheen & Resolution Artifacts
- **Why AI fails:** Painterly prompts over-apply impasto/brush noise onto human faces and hands (creating **crusty, stucco, aged-looking skin**), while beauty/lighting words push toward **glossy plastic/doll sheen** or **airbrushed AI symmetry**. Low-resolution crops stretched in post amplify coarse texture into obvious mud.
- **What to inspect:**
  - Zoom to `100%` on **faces, neck, and hands**: verify surface texture matches the approved niche style reference (no crusty stucco, no waxy plastic sheen, no oversharpened halos).
  - Verify actual pixel dimensions satisfy target display size after camera zoom (no heavy upscaling of tiny cropped sub-panels).
  - Check **zero unrequested color cast** (orange-tinted skin, crushed pure-black shadows losing form).
- **Typical severity:** Crusty skin on lead / glossy doll face / low-res muddy focal frame = **`Major`** → **always `REGEN_3REF` (never patch via blur/filter in the video renderer)**.

---

## Systemic Batch Checks (Catching Patterns Early)
Always flag a **systemic defect** (`BRIEF_FIX` / anchor update) instead of wasting credits on one-off retries when:
- **`≥ 2` images** share the same wrong face/age/outfit → anchor or brief conflict.
- **`≥ 3` images** repeat flat stage blocking → missing camera Angle/POV, Z-depth occlusion, and framing device in the packet.
- **Consistent skin defect** across a batch → missing smooth style ref attachment or over-aggressive contrast/texture words in the prompt.
- **Batch drift from frame `1` to frame `20`** → compare **pilot frame vs. frame `N`** side-by-side, not just neighbor-to-neighbor.
