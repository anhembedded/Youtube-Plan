# CED-01 — Cinematic Editorial 2D

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | `1.0` *(proposed — Art direction baseline)* |
| Trạng thái | **Chính thức làm chuẩn đề xuất cho mọi định dạng minh họa toàn dự án** (`AMN-13 VI` và các ngách minh họa về sau; riêng kênh tiếng Anh `AMN-13 EN` giữ nguyên thuần tư liệu gốc theo [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)); chờ kiểm định qua Pilot §14 trước khi khóa bản chính thức |
| Quyết định cơ sở | [D-181](../../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), [D-182](../../../../Decisions/D-182_ced01-production-method-epic-scope.md), [D-183](../../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md), [D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md), [D-175](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-147](../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md), [D-108](../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md) |
| Nguồn gốc & Mục đích | Triết lý đồ họa & hoạt hình biên tập do Owner chốt ngày `2026-11-29` ([SRC-521](../../../../README.md#7-source-register)) · Dùng cho lịch sử tài liệu, lịch sử quân sự, địa chính trị, lịch sử công nghệ, video luận giải triết học và chiến lược |
| Tập kiểm định (Pilot §14) | *Who Controlled the Village?* ([`who-controlled-the-village/long/vi/05_SCRIPT.md`](../../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/05_SCRIPT.md) $\rightarrow$ `1920×1080 @ 24 fps`), tuyến `Channel-vi` nối tiếp từ Tầng 5 (`05_SCRIPT`) qua `EPIC-032` & [TASK-019](../../../../../Tasks/backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) |

---

## 0. Animation Philosophy

- **Production Format:** Cinematic Motion Illustration
- **Animation Paradigm:** Limited Animation, Animated Graphic Novel, and Editorial Motion Design
- **Core Principle:** Animate meaning, attention, atmosphere, and narrative progression rather than continuous physical action
- **Primary Motion Drivers:** Camera movement, multilayer parallax, environmental effects, editorial graphics, object movement, selective character animation, and cinematic sound design
- **Production Strategy:** High-quality illustrated keyframes, reusable modular assets, procedural motion systems, and selective hero-shot animation
- **Creative Objective:** Achieve cinematic storytelling without requiring full frame-by-frame animation

### CED-01 — Skeletal-Free Production Policy

**Policy ID:** CED-MOTION-001  
**Requirement level:** MUST

CED-01 is a skeletal-free cinematic motion illustration production format.

- **MUST NOT** use skeletal animation, bone rigging, inverse kinematics, skin weighting, or character mesh deformation.
- **MUST NOT** require articulated character rigs as production assets.
- **MUST** represent characters through complete illustrated poses, portraits, and interchangeable visual states.
- **MUST** prioritize camera movement, compositing, parallax, environmental effects, object transforms, editorial motion graphics, and cinematic sound design.
- **SHOULD** imply complex physical actions through cinematic framing, sequential compositions, editing, and sound.
- **SHOULD** preserve the original illustration quality throughout animation.
- **MAY** use non-skeletal sprite sequences for selected visual effects.

**Core principle:** *Animate the scene, not the anatomy.*

**Production objective:** Deliver cinematic historical storytelling without the infrastructure or production overhead of traditional character animation.

---

## 1. Creative Intent

A premium mid-century historical magazine translated into cinematic limited 2D animation. Historical realism in subject matter, graphic abstraction in composition, cinematic intention in storytelling. Serious, investigative, intellectually engaging; neither a children's cartoon nor a photorealistic simulation.

Directional influences (not literal mixing weights): `40%` Ligne Claire (subject design), `30%` Mid-Century Editorial (composition and symbolism), `20%` Cinematic Illustration (lighting and staging), `10%` Archival Print Texture (surface). Motion graphics and limited animation are production disciplines, not additional rendering styles.

---

## 2. Visual Language

- Recognizable anatomy, historically grounded silhouettes, clear outlines, selective interior details, flattened color masses and restrained hard-edged shadows. No heavy crosshatching except as selective emphasis.
- Use flat or nearly flat colors; `2–3` value steps per subject are usually sufficient. Preserve readable silhouettes at thumbnail size.
- Outer contour: dark ink (`#252C2B`), approximately `2–4 px` at `1920×1080` for a medium hero subject; interior detail `1–2 px`. Scale relative to subject size; distant silhouettes may omit outlines. These are targets, not fixed rules.
- Mid-century angular planes, asymmetric balance, diagonal dividers, circles, purposeful negative space. Editorial geometry is a compositional device; do not put decorative shapes into every shot.
- Paper grain, restrained halftone, subtle printing irregularities. **No heavy sepia wash, fake damage, dense grunge, excessive noise, lacquer or gold-leaf effects.**
- Keep faces readable, expressions restrained, clothing and props functional and period-appropriate. Avoid chibi, exaggerated anime proportions, plastic 3D and hyperrealistic skin.

---

## 3. Palette

Proposed swatches visually inspired by the approved concept direction (not yet final measured production samples until Pilot §14 calibration). Use scene-dependent subsets; do not force all colors into every scene.

| Token | HEX | Role |
| :--- | :--- | :--- |
| `INK` | `#252C2B` | Outlines, deepest shadows |
| `DEEP_TEAL` | `#163D42` | Ocean, night, primary dark mass |
| `EDITORIAL_TEAL` | `#355F65` | Environment, maps, medium values |
| `SLATE_BLUE` | `#647F85` | Steel, haze, distant planes |
| `PAPER_CREAM` | `#E5D0A9` | Paper, light fields, highlights |
| `WARM_OCHRE` | `#C69A55` | Warm light, skin undertones, secondary emphasis |
| `RUST_RED` | `#B74C32` | Warning, escalation, editorial accent |
| `OLIVE` | `#69705A` | Uniforms and terrain |
| `RADAR_GREEN` | `#91B67B` | Instrument graphics only when contextually appropriate |

- **Default balance:** dominant environment family `60%`, secondary paper/neutral family `30%`, accent `10%`; adapt per shot. `RUST_RED` denotes narrative emphasis, not inherently a nation, villain or factual certainty. Distinguish sides and evidence states by labels, line styles and symbols as well as color.
- **Scene palettes:** `DAY` = slate/cream/olive; `DUSK` = teal/ochre/rust; `NIGHT` = deep teal/ink/slate; `COMMAND` = ink/cream/olive/radar green; `ARCHIVE` = cream/ink/ochre; `ESCALATION` = selective rust contrast.

---

## 4. Composition and Cinematography

Default delivery **`16:9`**. Use a shot-specific hierarchy: one primary focal point, supporting context, clean negative space where narration graphics are planned. Do not repeat the same diagonal collage, sunset, portraits or map in every composition.

| Screen grammar | Purpose |
| :--- | :--- |
| `S01` Establishing | Geographic and atmospheric context; wide depth layers |
| `S02` Narrative reconstruction | Single coherent scene, medium/wide shot, credible staging |
| `S03` Human close-up | Expression, uncertainty, observation, decision; minimal distractions |
| `S04` Object insert | Equipment or document detail; clean silhouette and visual emphasis |
| `S05` Geographic explanation | Map or diagram with verified data and separately editable labels ([D-108](../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md), [D-147](../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)) |
| `S06` Evidence comparison | Distinct panels for reports, sources and confirmed evidence |
| `S07` Editorial montage | Connect people, institutions and events through controlled visual metaphor |
| `S08` Timeline / causal chain | Time and relationships using clear sequential motion graphics |
| `S09` Conceptual metaphor | Abstract argument; visually marked as interpretation |
| `S10` Resolution | Quiet negative space, restrained motion, visual closure |

Prefer variety in focal length impression, camera height, shot scale, visual density and direction. Separate diegetic reconstruction from symbolic editorial montage. Do not embed decorative editorial geometry inside physical environments unless the scene calls for it.

---

## 5. Lighting and Depth

- Directional stylized light and large shadow planes. Cinematic contrast without photorealistic rendering or complex ray-traced materials.
- Foreground is generally darker/higher contrast; distant layers are lower contrast, less detailed and atmosphere-shifted when appropriate.
- Keep lighting direction and time of day consistent across assets in a shot. Day and night variants must be distinct but recognizable as the same subject.
- Preserve clean plate behind each movable or occluding element. Extend backgrounds for intended camera motion and verify at actual extreme poses.

---

## 6. Character and Object System

- **Characters:** identity reference, front/three-quarter/profile/back as needed, controlled expressions, complete key poses, interchangeable visual states. **Under CED-MOTION-001, skeletal animation, bone rigging, joint puppets, and mesh deformation are strictly prohibited.** Characters are represented through complete illustrated poses, portraits, and state swaps. Do not mirror insignia, asymmetric uniforms or handed props blindly.
- **Objects:** clean isolated silhouette with no baked-in water, smoke, motion blur, text, cast shadows or unrelated decorations unless specifically required by the asset's function. Separate moving parts from a clean base with concealed areas restored. Supply angle and state variants only when needed by the storyboard. Vehicles, uniforms and period equipment require external historical references before production approval.

---

## 7. Asset Families

| Code | Family | Deliverables |
| :--- | :--- | :--- |
| `KF` | Keyframe | Full composite concept and shot reference |
| `BG` | Environment | Clean full-frame plate; interior and exterior variants |
| `DEP` | Depth | Sky, clouds, distant landscape, middle ground, water, foreground occlusion |
| `CH` | Character | Turnarounds, complete key poses, expressions, interchangeable visual states (no articulated or skeletal puppet rigs per CED-MOTION-001) |
| `OBJ` | Object | Isolated vehicles, architecture, objects, period equipment |
| `PROP` | Props | Documents, binoculars, phones, headsets, lamps, furniture |
| `FX` | Effects | Rain, waves, spray, haze, smoke, light, signal noise; overlays and loops |
| `GFX` | Editorial graphics | Map base, markers, labels, evidence cards, arrows, timelines, dividers |
| `MAT` | Materials | Neutral paper grain, ink grain, halftone, optional edge-wear masks |
| `REF` | Reference | Historical photos, approved style masters, consistency references |

Asset sheets are review/contact sheets, not automatically production-ready. Extract or generate individual files at adequate resolution, **with real alpha where necessary**. Do not accept a baked checkerboard as transparency. Keep labels, borders and decorative backgrounds off extracted sprites. Maps, dates, quotations and source citations must be authored/verified separately (`vidkit` / Remotion) rather than trusting generated graphics.

---

## 8. Motion Language

Limited animation with meaningful movement; no continuous movement merely to fill silence. *Animate the scene, not the anatomy.* Choose animation level by narrative need:

- **`L0`:** Static illustration
- **`L1`:** Parallax (camera + depth layers)
- **`L2`:** Cutout object transforms (vehicles, props, instruments, floating cards)
- **`L3`:** Interchangeable character states & poses (swapping complete poses, eye/expression states, silhouette shifts — *skeletal bone rigging & mesh deformation strictly prohibited per CED-MOTION-001*)
- **`L4`:** Non-skeletal frame sequence (reserved strictly for selective hero VFX or environmental loops: waves, smoke, radar sweep, muzzle flash)

Prefer **`L1`/`L2`** for routine narrative shots; reserve `L3`/`L4` for shots where visual state transitions or physical effects communicate something essential.

- **Starting presets at `24 fps` (adjust by shot):** subtle camera push `1.00 → 1.05–1.12` over `4–8 s`; foreground parallax faster than background; gentle ease-in/ease-out; character eye/pose state shifts at deliberate beats; environmental loops with no visible jump; timeline/label reveal `0.25–0.6 s`; use holds to protect legibility. The camera can move smoothly at delivery frame rate while character poses update on twos or at a lower effective rate when stylistically appropriate. Do not prescribe a single cadence for all footage.
- Separate instrument face, sweep, signal marks, glow and noise. In historical reconstructions, uncertain signals must remain visually uncertain; do not turn them into confirmed objects. Keep surface texture anchored to the relevant object/layer and avoid frame-to-frame redraw flicker. Final compositing grain may be subtle and screen-space if deliberately applied.

---

## 9. Editorial and Typography System

- Use modernist editorial layout: strong typographic hierarchy, simple shapes, left-aligned information when appropriate, consistent grid and margins.
- Proposed typography: readable condensed grotesk for headings (e.g. `Barlow Condensed`), neutral sans for labels/body (e.g. `IBM Plex Sans`), optional monospaced type for timestamps or records (e.g. `IBM Plex Mono`). **Verify font availability and full Vietnamese glyph coverage before locking**; render editable text strictly in the compositor (`vidkit` / Remotion), never via image generation.
- Default title-safe margin `5–8%` of frame width/height; leave subtitle space according to actual subtitle layout (`AX` mobile legibility check at `1080p` and mobile viewport).
- **Semantic visual system:** `solid` = confirmed, `dashed` = reported/proposed, `dotted` or `hatched` = uncertain/estimated; always pair with labels/legend where needed and keep consistent within an episode.

---

## 10. Production Technical Contract

- **`1920×1080`** minimum delivery target; `3840×2160` source plates preferred for significant camera pushes. Actual resolution depends on asset screen footprint and zoom. Check native resolution; upscaling does not add source detail.
- **Overscan:** starting target `15–30%`, measured against camera path and layer displacements; expand more if the shot requires it.
- **Formats:** `PNG RGBA` for raster cutouts, `PNG`/`TIFF` for plates, layered PSD or separate registered PNGs for compositing, `SVG`/vector or editable native graphics for data overlays where applicable. Declare sRGB color-managed workflow unless pipeline specifies otherwise.
- Store pivot coordinates normalized to the original asset canvas, alignment anchor, logical bounds, layer order and alpha status. Keep frame sequences aligned to one canvas/pivot. Zero accidental clipping, halos or baked checkerboard.
- **Suggested filename convention:** `CED01_<episode>_<family>_<subject>_<view>_<state>_v001.png`
- **Example registry entry** *(illustrative)*:

```json
{
  "asset_id": "GT64-OBJ-001",
  "style_id": "CED-01",
  "style_version": "1.0",
  "family": "OBJ",
  "subject": "naval_vessel",
  "view": "side_profile",
  "state": "neutral",
  "file": "CED01_GT64_OBJ_vessel_side_neutral_v001.png",
  "animation_level": 2,
  "layer_role": "midground",
  "alpha_required": true,
  "pivot_normalized": [0.5, 0.7],
  "allowed_motion": ["translate", "rotate", "scale"],
  "reference_ids": [],
  "historical_review": "pending",
  "visual_qa": "pending",
  "reusable_scope": "episode"
}
```

---

## 11. Generation Prompt Contract

Keep `STYLE_CORE` fixed across asset families; vary `SUBJECT`, `SCENE`, `CAMERA`, `LIGHTING`, `PALETTE_SUBSET`, `LAYER_ROLE` and `OUTPUT_REQUIREMENTS`. Use approved image references for style and identity continuity when supported. Lock surface/rendering language, not composition. Avoid using a whole montage as reference for isolated objects.

### STYLE_CORE (English)
```text
Cinematic Editorial 2D, premium historical animated documentary illustration, a refined fusion of European ligne claire graphic-novel draftsmanship and 1950s–1970s mid-century editorial print illustration. Historically grounded subject silhouettes, natural human proportions, clean controlled dark ink contours, selective internal linework, simplified geometric color masses, restrained two-to-three-step cel-like shading, cinematic directional lighting and atmospheric depth, muted deep teal, slate blue, warm paper cream, ochre and selective rust-red accents, subtle archival paper grain and fine print texture, sophisticated editorial composition, serious investigative tone, designed for modular limited 2D animation and parallax compositing. Clear focal hierarchy and readable silhouettes. No photorealism or 3D rendering.
```

### Scene Keyframe Extension
```text
[SUBJECT + HISTORICAL CONTEXT]. [SHOT SCALE + CAMERA ANGLE].
[STAGING + LIGHTING + PALETTE SUBSET].
One coherent cinematic composition with clearly readable foreground, midground and background. Reserve negative space for editorial text only where specified. 16:9 widescreen, no generated captions or watermarks. Do not repeat compositions from reference images.
```

### Isolated Object / Character Extension
```text
[SUBJECT], [VIEW], [POSE/STATE], [PERIOD REFERENCE].
One fully visible isolated subject, neutral lighting matching the project, consistent scale and proportions, clean silhouette, generous padding, true transparent alpha if supported. No scenery, embedded text, framing, water, smoke, cast shadow or motion effects. Render complete illustrated poses and interchangeable states without articulated skeleton joints (per CED-MOTION-001). Keep independent moving components on separate assets.
```

### Clean Background Extension
```text
[LOCATION + TIME + CAMERA + LIGHTING]. Clean environment plate without characters or movable objects, no holes behind planned occluders, sufficient overscan for camera movement, coherent perspective, editable depth layers when produced separately. No baked captions or editorial collage elements.
```

### FX Extension
```text
[FX TYPE + MOTION STATE]. Isolated stylized 2D effect matching the project's simplified shapes and fine print texture. Consistent anchor, canvas, scale and color across frames, true transparency when supported, no scene background. If a sequence is requested, provide clear progression and sufficient padding; test loop or one-shot playback after extraction.
```

### Negative Constraints
```text
No glossy CGI, photorealistic skin, plastic 3D, exaggerated anime or chibi proportions, generic children's cartoon, hyper-detailed digital painting, neon cyberpunk palette, heavy grunge, fake archival damage, lacquer or gold leaf, random typography, watermark, inconsistent line weight, accidental crop, duplicated limbs, incorrect period details, baked checkerboard, baked moving FX on clean assets, unverified map labels, overcomplicated decorative collage, skeletal animation rigs or joint cutouts.
```

---

## 12. QA Gates

- **Hard fail (regenerate or repair):** violation of CED-MOTION-001 (any bone rig, skeletal mesh, or joint deformation); factual anachronism in an asserted reconstruction; wrong subject identity; fabricated evidence presented as real; invalid alpha (halos/checkerboard); clipped required geometry; missing clean plates behind occluders; unreadable editorial labels; unauthorized text/logo; obvious texture flicker; visual states misrepresenting evidentiary certainty.
- **Proposed scoring (`0–5` each, equal weight; target `>= 4/5` per dimension + `0` hard fails, calibrate after Pilot §14):** style fit, silhouette/shape readability, palette/lighting coherence, composition, animation readiness, historical/source fidelity, continuity with approved assets. Never trade factual or technical integrity for aesthetics.
- **Real-world evidence vs illustration:** primary archival documents/photographs stay clearly distinct as real evidence (`pan-and-tilt-reveal`/`document-highlight`/Polaroid framing per `AMN-13`); stylized `CED-01` art is marked as illustration/editorial reconstruction and never framed as raw historical camera footage.

---

## 13. Ownership and Variation

- **Global production layer (`tools/vidkit/` + `VK-91`):** asset schema, naming, export, renderer, motion engine, QA infrastructure ([D-175](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)).
- **Niche/style layer (`CED-01`):** style core, palette, typography, visual grammar, material and animation conventions.
- **Episode layer (`Videos/<tập>/`):** historically sourced subjects, location variants, scene-specific palette and camera, evidence state, narrative editorial layouts.
- **Immutable during a production pass:** style ID/version, core rendering, line/shape language, semantics of graphic markers, approved character/vehicle identities. **Flexible:** palette subset, framing, visual density, time of day, composition, amount of motion, shot type and metaphor. Bump style version if visual identity changes.

---

## 14. Pilot Acceptance

Before locking `CED-01 v1.0` as an approved production standard:
1. Build **5 baseline shot deliverables** on the chosen Pilot (**`who-controlled-the-village`**, `Channel-vi`, `16:9`, `1920×1080 @ 24 fps`, extending from [`05_SCRIPT.md`](../../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/05_SCRIPT.md)):
   - 1 × `S01` Establishing shot
   - 1 × `S03` Human close-up
   - 1 × Clean plate + `OBJ` cutout composite (`L1`/`L2`)
   - 1 × Instrument graphic (`COMMAND` / data overlay)
   - 1 × `S05`/`S06` Evidence / verified geographic map screen (`D-108`, `D-147`)
2. Render **`5–10 s` motion tests** from at least **2 asset-driven shots**.
3. Verify mobile legibility (`Barlow Condensed` / `IBM Plex` Vietnamese diacritics), historical accuracy against `02_SOURCE_DOSSIER.md`, real RGBA alpha quality, layer registration, texture stability, source fidelity, and cross-shot continuity.

---

## 15. Official Production Binding (`D-183`, `D-184`)

- **Visual class `T8-ILLUSTRATIVE-RECONSTRUCTION` ([D-183](../../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md)):** Non-evidentiary narrative illustration (`L0–L4` painted/cutout shots). Permitted **only** on `AMN-13 Channel-vi` and illustration-approved niches; **strictly prohibited on `AMN-13 EN`** (which stays archival `T1–T6`). `T7-AI-SYNTH-PROHIBITED` remains banned everywhere.
- **Fixed compact disclosure ([D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)):** Every `T8` shot uses `source-tag` with `badge: ""`, `edge: 0.0`, `panel: false`, persistent `0.0s -> end`, text `"Minh họa tái hiện"` (no grey panel box, no fade-in/out).
- **Scoped `24 fps` delivery ([D-183](../../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md)):** Applies **only** when `CED-01` realization profile is explicitly bound in Layer 3/6/8 and `project.json` (`fps: 24`); non-CED legacy tracks keep `30 fps`.
- **Canonical Asset Playbook & Scene Contract ([D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)):** Layer extraction, archival reference priority (`VA-nn`), `>= 1920×1080` native + overscan rule, `pan-and-tilt-reveal` dual-camera + `include` contract live in [CED-01_Asset-Production-and-Playbook.md](../Research/CED-01_Asset-Production-and-Playbook.md) (`v0.2`) and [CED-01_Asset-and-Scene-Contract.md](../Research/CED-01_Asset-and-Scene-Contract.md) (`v0.2`).
