# Character Consistency Bible — AMN-15

- **Document ID:** `AMN15-CHARACTER-CONSISTENCY-V1`
- **Version:** `1.1`, 3 December 2026
- **Status:** `Proposed design standard` *(đã lưu từ tài liệu thiết kế của Owner ngày `2026-12-03`)*
- **JSON Companion:** [`AMN15_Character_Canon_v1.json`](AMN15_Character_Canon_v1.json) (`schema_version: 1.1`, `status: proposed_art_direction_targets`)
- **Related Indexes:** [Visual References (`BP-01..BP-28`)](README.md) · [Zodiac Universe Character Bible (`v0.2`)](../../Research/Zodiac-Universe_Character-Bible.md)

Use these targets to establish a neutral model for each of the six adults, then preserve that model in later scenes. Height, facial identity and underlying anatomy stay fixed while clothing, acting, camera and lighting vary.

The measurements below are new art-direction choices. They were not measured from the generated artwork and are not population anatomy statistics. The visual model sheets still need to be drawn and checked against these targets.

---

## 1. Master heights & measurement rules

| Character | Age | Barefoot H | Heads N | Head U |
| :--- | :---: | :---: | :---: | :---: |
| **Gemma** | `23` | `164 cm` | `7.25` | `22.6 cm` |
| **Cap** | `26` | `182 cm` | `7.75` | `23.5 cm` |
| **Rio** | `25` | `170 cm` | `7.50` | `22.7 cm` |
| **Leo** | `24` | `179 cm` | `7.50` | `23.9 cm` |
| **Archer** | `32` | `187 cm` | `7.75` | `24.1 cm` |
| **Libby** | `22` | `160 cm` | `7.25` | `22.1 cm` |

### Measurement rules
- **H** is skull crown to bare sole in an upright neutral stance. Hair, headwear and footwear are separate.
- **U** is skull crown to chin; **N = H / U**. A head unit is a vertical length, not head width.
- Body widths exclude clothing and are front-view widths, never circumferences.
- A landmark **y/H** is a position measured down from the skull crown, not a limb length.
- **LEFT** and **RIGHT** refer to the character’s anatomical side, not the viewer’s screen side.

### What the current artwork can establish
Reference sheet `07` (keyed in `source_reference_images` inside the JSON companion) supplies outfit and acting references. Its six cells use different poses and scales, so it cannot establish relative height. Reference sheet `06` supplies recognition and expression cues, but is not an aligned facial turnaround. Keep both as supporting references; a neutral model must control geometry.

---

## 2. Body measurements

All values below are rounded design targets in centimeters. Use a fitted, fully clothed neutral reference to inspect the body beneath loose fashion garments.

### Widths and extremities

| Character | Shoulder | Waist | Hip | Hand | Foot |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gemma** | `38` | `27` | `37` | `17.5` | `23.5` |
| **Cap** | `43` | `30` | `34` | `19` | `27` |
| **Rio** | `39` | `29` | `39` | `18` | `25` |
| **Leo** | `48` | `33` | `37` | `19` | `27` |
| **Archer** | `49` | `35` | `37` | `20` | `28.5` |
| **Libby** | `36` | `26` | `34` | `17` | `23` |

- **Shoulders:** outer deltoid to outer deltoid, arms relaxed.
- **Hips:** frontal width at the fullest hip/buttock plane.
- **Hand:** wrist crease to middle fingertip.
- **Foot:** bare heel to longest toe.
- Skirts, coats, padding, bags and dropped trouser seams do not redefine these measurements.

### Arms, neck and head width

| Character | Upper arm | Forearm | Neck width | Head width |
| :--- | :---: | :---: | :---: | :---: |
| **Gemma** | `31.2` | `24.6` | `8.6` | `15.4` |
| **Cap** | `34.6` | `27.3` | `9.4` | `14.8` |
| **Rio** | `32.3` | `25.5` | `8.8` | `15` |
| **Leo** | `34` | `26.9` | `10.3` | `16.2` |
| **Archer** | `35.5` | `28.1` | `11.3` | `16.6` |
| **Libby** | `30.4` | `24` | `7.9` | `14.6` |

- Upper arm = `0.19H` from shoulder rotation center to elbow center. Forearm = `0.15H` from elbow center to wrist crease.
- Head width crosses the cheekbones.
- These dimensions describe the neutral model; they are not projected pixel lengths in an action shot.

### Footwear is a separate variable
- **Default effective lift:** Gemma `4 cm`; Cap `2.5 cm`; Rio `4 cm`; Leo `3 cm`; Archer `3.5 cm`; Libby `2.5 cm`.
- Skull-crown height when shod = `H + this lift`, applied once. The lift is not the boot shaft height or shoe length. Headwear and hairstyle volume remain outside both height measurements.

---

## 3. Height and body landmarks

![Barefoot Height and Anatomical Head Scale](samples/chr-00_barefoot-height-head-scale.png)

*Exact height comparison (`BP-20`). Bar widths are equal for clarity and do not describe body width.*

### Vertical positions from skull crown

| Character | Shoulder | Waist | Crotch | Knee | Ankle |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gemma** | `19%` | `40%` | `54%` | `77%` | `96%` |
| **Cap** | `18%` | `38.5%` | `51.5%` | `75%` | `96%` |
| **Rio** | `18.5%` | `39%` | `52.5%` | `76%` | `96%` |
| **Leo** | `18.5%` | `39.5%` | `53%` | `76%` | `96%` |
| **Archer** | `18%` | `39%` | `52.5%` | `75.5%` | `96%` |
| **Libby** | `19%` | `40%` | `54%` | `77%` | `96%` |

- Example: Gemma’s crotch is `0.54 × 164 = 88.6 cm` below the skull crown. The remaining crotch-to-floor distance is `75.4 cm`. A `54%` landmark does not mean that her legs are `54%` of her height.
- Crotch-to-knee is a visible vertical interval, not anatomical femur length. Bent knees, leaning and camera foreshortening change the projected interval without changing the body.

---

## 4. Body circumferences

These are fictional body-construction targets in centimeters, measured around the body without clothing ease. They supplement the front-view widths. A circumference cannot be converted into a frontal width by assuming the body is circular.

### Chest or bust, natural waist and full hip

| Character | Chest / bust | Natural waist | Full hip |
| :--- | :---: | :---: | :---: |
| **Gemma** | `87` | `70` | `94` |
| **Cap** | `94` | `77` | `92` |
| **Rio** | `94` | `74` | `101` |
| **Leo** | `103` | `82` | `98` |
| **Archer** | `108` | `89` | `102` |
| **Libby** | `81` | `68` | `89` |

Chest/bust is measured around the fullest chest/bust plane with relaxed neutral breathing. Waist follows the natural waist. Full hip follows the fullest hip/buttock plane, matching the hip-width plane in the frontal reference. Corsets, padded jackets and garment seams are separate styling.

### Neck and limb circumferences

| Character | Baseneck | Upperarm | Forearm | Wrist | Upperthigh | Calf | Ankle |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gemma** | `31` | `25` | `22` | `15` | `52` | `33` | `20` |
| **Cap** | `36` | `28` | `25` | `16.5` | `53` | `35.5` | `22` |
| **Rio** | `33` | `27` | `23` | `15.5` | `57` | `35` | `21` |
| **Leo** | `39` | `32` | `28` | `17` | `58` | `38` | `22.5` |
| **Archer** | `42` | `35` | `30` | `18` | `62` | `40` | `24` |
| **Libby** | `30` | `23` | `20.5` | `14.5` | `48` | `31` | `19.5` |

- Base neck is at the collar base and differs from the mid-neck frontal width. Upper arm and upper thigh are relaxed; calf and forearm use their fullest level. Wrist and ankle use their narrow level. Do not add muscle flexion or garment thickness to these body targets.
- Review girths using paired front and side views. Keep frontal width and body volume consistent; garment ease belongs to the outfit. A single frontal image cannot establish every circumference.

---

## 5. Facial geometry and appearance

`U` is skull crown to chin. `W` is neutral cheekbone width. `E` is the horizontal opening width of one neutral eye. Face geometry is defined in a frontal neutral view; expressions may move eyebrows, eyelids, cheeks and lips naturally.

### Neutral frontal dimensions in centimeters

| Character | Head W | Jaw | One eye | Eye gap | Nose base | Mouth |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gemma** | `15.4` | `11.1` | `3.2` | `3.2` | `3` | `5.4` |
| **Cap** | `14.8` | `11.2` | `2.7` | `2.9` | `2.7` | `4.7` |
| **Rio** | `15` | `11.7` | `2.9` | `2.9` | `3.2` | `5.4` |
| **Leo** | `16.2` | `13.8` | `3.2` | `3.1` | `3.3` | `6.2` |
| **Archer** | `16.6` | `14.8` | `3.1` | `3.2` | `3.3` | `5.8` |
| **Libby** | `14.6` | `10.3` | `2.9` | `2.9` | `2.7` | `4.8` |

Jaw width crosses the jaw corners. Eye gap is the distance between inner eye corners. Nose width crosses the nostril base. Mouth width is measured at rest, not during a broad smile. Skin, makeup and lighting must not replace these structural distinctions.

### Vertical facial positions and side-view skull depth

| Character | Eye y/U | Nose y/U | Mouth y/U | Skull depth |
| :--- | :---: | :---: | :---: | :---: |
| **Gemma** | `0.51` | `0.69` | `0.79` | `18.1 cm` |
| **Cap** | `0.50` | `0.71` | `0.81` | `19.5 cm` |
| **Rio** | `0.50` | `0.71` | `0.81` | `18.6 cm` |
| **Leo** | `0.50` | `0.70` | `0.80` | `20.0 cm` |
| **Archer** | `0.48` | `0.69` | `0.79` | `20.8 cm` |
| **Libby** | `0.51` | `0.69` | `0.79` | `17.4 cm` |

All `y/U` values start at the skull crown and run downward. Skull depth is the greatest front-to-back skull envelope in side view, excluding the nose, ears and hair. [`AMN15_Character_Canon_v1.json`](AMN15_Character_Canon_v1.json) also records forehead/chin widths, neutral lip-height targets, lip fullness, hair and iris color guides.

Face structure, hairline and complexion remain stable while makeup, jewelry, headwear and clothing may vary. Keep all six visibly adult. Per-character appearance and styling controls follow.

---

## 6. Per-character specifications

### Gemma — Gemini
23-year-old adult woman; `164 cm` barefoot; `7.25` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `22.6 cm` | Head width | `15.4 cm` |
| Shoulder / waist / hip | `38 / 27 / 37 cm` | Neck width | `8.6 cm` |
| Eye / nose / mouth y/U | `0.51 / 0.69 / 0.79` | Skin base | `#DDA079` |
| Body girths C / W / H | `87 / 70 / 94 cm` | Jaw / chin width | `11.1 / 4.3 cm` |

- **Build and face:** Compact, lightly athletic and lively; balanced shoulders and hips, moderate legs, a clearly adult frame.
  - *Outline:* Rounded upper cheeks taper to a small rounded chin; a heart-shaped outline without a needle point.
  - *Eyes and brows:* Large almond eyes, gently lifted outer corners, a clear upper-lid crease and open resting eyes. Medium-thick brows, softly curved with an outer-third lift; mobile rather than permanently raised.
  - *Nose and mouth:* Short bridge and softly rounded tip with a slight upward turn. Medium-wide expressive mouth, soft Cupid’s bow and a moderately full lower lip.
  - *Hair:* Black, long loose waves with distinct hot-pink streaks; usual half-up messy bun. Hair volume sits outside the skull measurement. Soft rounded hairline, slightly off-center part, lifted front volume and the established half-up bun.
  - *Eyes / Hair / Facial hair:* Eyes Dark brown (`#593824`). Hair base: `#18121C`. Facial hair: None. Colors are neutral-light design guides.
- **Appearance and acting:** Y2K maximalist: butterfly baby tee, decorated blue flared jeans, metallic shoulder bag and pink platform sneakers. Pink cheek star on her anatomical **RIGHT** cheek when this makeup is worn; never mirror it to the opposite cheek. Quick weight shifts, open hands and expressive shoulders; preserve limb length while changing pose. Alert and curious; lips relaxed rather than permanently grinning. Pink manicure is styling, not anatomy.
- **Prevent these changes:** An oversized cute head or childlike body. Extra-long fashion legs, tiny hands or an excessively pinched waist. Substituting Libby's low bun or Rio's curl pattern.

---

### Cap — Capricorn
26-year-old adult man; `182 cm` barefoot; `7.75` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `23.5 cm` | Head width | `14.8 cm` |
| Shoulder / waist / hip | `43 / 30 / 34 cm` | Neck width | `9.4 cm` |
| Eye / nose / mouth y/U | `0.50 / 0.71 / 0.81` | Skin base | `#D7AD90` |
| Body girths C / W / H | `94 / 77 / 92 cm` | Jaw / chin width | `11.2 / 4.7 cm` |

- **Build and face:** Tall, lean and relatively straight; narrow torso and longer-looking legs. His coat adds volume outside a slim body.
  - *Outline:* Long narrow face with softly squared jaw corners and a narrow blunt chin.
  - *Eyes and brows:* Narrower almond eyes, a comparatively straight upper-lid line and a modest visible crease. Long, mostly straight dark brows with a restrained outer angle; no permanent angry inward slope.
  - *Nose and mouth:* Long defined straight bridge with a relatively narrow, firm tip. Small-to-medium mouth, thinner upper lip and moderate lower lip, usually held level.
  - *Hair:* Dark-brown hair swept back and to one side, with a substantial forelock; no pink streaks and no loose low bun. Angular temples without recession, pronounced side part and swept forelock.
  - *Eyes / Hair / Facial hair:* Eyes Dark brown (`#3B2A23`). Hair base: `#31251E`. Facial hair: Clean-shaven. Colors are neutral-light design guides.
- **Appearance and acting:** Dark academia: brown tweed coat, black turtleneck, pleated brown trousers and loafers. Rectangular black glasses are the default accessory; eye spacing stays the same when glasses are removed. Upright and economical, elbows often closer to the torso; restrained expressions and small deliberate gestures. Composed, attentive and analytical; glasses do not determine eye spacing. Short clean nails; no default nail color.
- **Prevent these changes:** Making him as broad or muscular as Archer. Giving him Leo's broad grin, fuller cheeks or facial hair. Shortening his thighs to fit a crouching asset into a cell.

---

### Rio — Scorpio
25-year-old adult woman; `170 cm` barefoot; `7.50` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `22.7 cm` | Head width | `15.0 cm` |
| Shoulder / waist / hip | `39 / 29 / 39 cm` | Neck width | `8.8 cm` |
| Eye / nose / mouth y/U | `0.50 / 0.71 / 0.81` | Skin base | `#A96B4F` |
| Body girths C / W / H | `94 / 74 / 101 cm` | Jaw / chin width | `11.7 / 5.1 cm` |

- **Build and face:** Balanced shoulder and hip spans, softly defined waist, long calm lines and relaxed shoulders.
  - *Outline:* Longer oval, softly defined cheekbones and a continuous rounded jaw ending in a broad rounded chin.
  - *Eyes and brows:* Long almond eyes, heavier upper lids and subtly lifted outer corners; observant, not permanently sleepy. Full brows with a smooth low arch.
  - *Nose and mouth:* Medium bridge with softly defined sides and a rounded, moderately broad tip. Full lips, defined upper-lip bow, fuller lower lip and moderate mouth width.
  - *Hair:* Abundant black curls with a broad rounded silhouette; preserve curl texture and hairline, not merely a burgundy color wash. Soft curved hairline and slightly off-center part, with abundant curls framing both sides.
  - *Eyes / Hair / Facial hair:* Eyes Deep warm brown (`#4B2A1D`). Hair base: `#19151E`. Facial hair: None. Colors are neutral-light design guides.
- **Appearance and acting:** Romantic goth: burgundy and black lace, silver jewelry, a long asymmetric skirt and substantial black boots. Warm brown skin remains visibly distinct in neutral light; golden scene highlights do not replace her base complexion. Unhurried open gestures, small head turns and a stable stance; warm engagement under a guarded exterior. Self-possessed and observant, with warmth held in reserve. Burgundy manicure and lipstick are styling; lip shape remains fixed without makeup.
- **Prevent these changes:** Lightening her skin to match Gemma or Libby. Using Gemma's heart-shaped face or Libby's small pointed features. Turning the waist into a corset caricature or changing leg length under the skirt.

---

### Leo — Leo
24-year-old adult man; `179 cm` barefoot; `7.50` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `23.9 cm` | Head width | `16.2 cm` |
| Shoulder / waist / hip | `48 / 33 / 37 cm` | Neck width | `10.3 cm` |
| Eye / nose / mouth y/U | `0.50 / 0.70 / 0.80` | Skin base | `#C98A59` |
| Body girths C / W / H | `103 / 82 / 98 cm` | Jaw / chin width | `13.8 / 6.0 cm` |

- **Build and face:** Athletic and springy, moderately broad chest, clear but moderate V-shaped torso and mobile shoulders.
  - *Outline:* Fuller cheeks, broad lower face and softly squared corners; shorter lower face and less projecting chin than Archer.
  - *Eyes and brows:* Open almond eyes with more visible lid area than Archer; bright resting gaze. Medium-thick brows with a clearer arch than Archer and expressive outer ends.
  - *Nose and mouth:* Medium-short mostly straight bridge and compact rounded tip. The widest neutral mouth among the men; moderate lips and a broad, expressive smile.
  - *Hair:* Short-to-medium brown curls, normally under a backward black baseball cap; keep this distinct from Archer's longer waves. Full rounded hairline with dense short-to-medium curls; no fixed hard part.
  - *Eyes / Hair / Facial hair:* Eyes Warm brown (`#80532D`). Hair base: `#6B442B`. Facial hair: Light moustache and chin stubble. Colors are neutral-light design guides.
- **Appearance and acting:** 90s hip-hop: yellow sun-and-24 jersey, open pinstriped shirt, loose blue denim and sneakers. Light moustache/chin stubble only; less facial hair and less mature eye detail than Archer. Loose knees, open chest and expansive gestures; energetic without changing hand size or shortening the legs. Approachable and engaged, with only a faint suggestion of a smile. Short clean nails; gold jewelry is removable styling.
- **Prevent these changes:** Duplicating Archer's mature jaw, longer waves or heavier stubble. Bodybuilder bulk or oversized forearms and hands. Treating the dropped crotch of baggy jeans as the body's actual crotch landmark.

---

### Archer — Sagittarius
32-year-old adult man; `187 cm` barefoot; `7.75` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `24.1 cm` | Head width | `16.6 cm` |
| Shoulder / waist / hip | `49 / 35 / 37 cm` | Neck width | `11.3 cm` |
| Eye / nose / mouth y/U | `0.48 / 0.69 / 0.79` | Skin base | `#B9825F` |
| Body girths C / W / H | `108 / 89 / 102 cm` | Jaw / chin width | `14.8 / 7.0 cm` |

- **Build and face:** Tallest and most substantial frame; broad shoulders, thicker neck and forearms, grounded torso without bodybuilder exaggeration.
  - *Outline:* Broad rectangular face, longer lower face, firm jaw corners and a substantial blunt chin.
  - *Eyes and brows:* More deeply set than Leo, heavier upper lids and restrained expression; subtle smile creases only when appropriate. Thick relatively straight brows with a mild outer rise.
  - *Nose and mouth:* Longer bridge than Leo with a slight convex contour and a substantial rounded tip. Medium-wide mouth, clear upper-lip line and moderately full lower lip; smaller resting smile than Leo.
  - *Hair:* Brown wavy hair with more length and less tight curl than Leo; the cowboy headwear is removable and does not define skull height. Full hairline, slightly broader temples and loose off-center waves; establish the hatless shape.
  - *Eyes / Hair / Facial hair:* Eyes Warm hazel-brown (`#6B5436`). Hair base: `#5C3B29`. Facial hair: Short moustache and visible jaw/chin stubble. Colors are neutral-light design guides.
- **Appearance and acting:** Western: brown suede fringe jacket, red bandana, denim, brown cowboy headwear and leather boots. Visible short moustache and jaw/chin stubble, more established than Leo's. Stable weight-bearing stance, open deliberate gestures and a relaxed protective presence; confidence without constant power poses. Calm, experienced and available to others; mature at 32 without deep age lines. Short clean nails; light weathering is allowed, but no new permanent scars.
- **Prevent these changes:** Leo's face with cowboy headwear added. A 50-year-old appearance, extreme wrinkles or a huge bodybuilder torso. Adding headwear crown height to the `187 cm` barefoot measurement.

---

### Libby — Libra
22-year-old adult woman; `160 cm` barefoot; `7.25` anatomical heads tall.

| Geometry | Target | Geometry | Target |
| :--- | :--- | :--- | :--- |
| Head length U | `22.1 cm` | Head width | `14.6 cm` |
| Shoulder / waist / hip | `36 / 26 / 34 cm` | Neck width | `7.9 cm` |
| Eye / nose / mouth y/U | `0.51 / 0.69 / 0.79` | Skin base | `#E3B393` |
| Body girths C / W / H | `81 / 68 / 89 cm` | Jaw / chin width | `10.3 / 3.9 cm` |

- **Build and face:** Smallest, lightly built and relatively straight; narrow relaxed shoulders and a soft, clearly adult outline.
  - *Outline:* Soft oval, narrower cheeks than Gemma, gently tapered jaw and a small rounded chin.
  - *Eyes and brows:* Soft almond eyes, nearly level outer corners and a delicate crease; less lifted than Gemma. Fine-to-medium brows, mostly straight with a small soft arch.
  - *Nose and mouth:* Small straight bridge with a restrained rounded tip; no Gemma-like upward turn. Smaller mouth with a soft upper-lip bow and slightly fuller lower lip.
  - *Hair:* Ash-dark hair in a loose low bun with long face-framing strands; no high bun, hot-pink streaks or abundant romantic-goth curls. Smooth curved hairline, near-center part, flatter front volume and the established loose low bun.
  - *Eyes / Hair / Facial hair:* Eyes Dark brown (`#493B35`). Hair base: `#4C454A`. Facial hair: None. Colors are neutral-light design guides.
- **Appearance and acting:** Acubi: gray camisole, loose lilac cardigan, wide blue jeans, silver/lilac headphones and low sneakers. Silver/lilac headphones and delicate earrings are removable styling markers. Small considered gestures, tentative waves and occasional inward shoulder movement; growing confidence may open the same body frame. Thoughtful and receptive; uncertainty is occasional, not a permanent worried expression. Short lavender manicure may be used with the default outfit.
- **Prevent these changes:** Childlike head enlargement, tiny doll hands or shortened limbs. Gemma's heart-shaped face, high bun or pink streaks. Changing her underlying shoulder width with cardigan volume.

---

## 7. English generation prompts

Use each compact identity block with its designated references, then add the shot’s action, outfit, camera and lighting. Detailed dimensional tables belong to model construction and review; [`AMN15_Character_Canon_v1.json`](AMN15_Character_Canon_v1.json) retains the longer identity prompts.

### Gemma
> Gemma, a 23-year-old adult woman, 164 cm barefoot and 7.25 anatomical heads tall. Preserve 38 cm body shoulder span and 37 cm full-hip frontal span. Body circumferences: chest/bust 87 cm, natural waist 70 cm, full hip 94 cm. Compact, lightly athletic and lively; balanced shoulders and hips, moderate legs, a clearly adult frame. Rounded upper cheeks taper to a small rounded chin; a heart-shaped outline without a needle point. Large almond eyes, gently lifted outer corners, a clear upper-lid crease and open resting eyes. Black, long loose waves with distinct hot-pink streaks; usual half-up messy bun. Hair volume sits outside the skull measurement. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

### Cap
> Cap, a 26-year-old adult man, 182 cm barefoot and 7.75 anatomical heads tall. Preserve 43 cm body shoulder span and 34 cm full-hip frontal span. Body circumferences: chest/bust 94 cm, natural waist 77 cm, full hip 92 cm. Tall, lean and relatively straight; narrow torso and longer-looking legs. His coat adds volume outside a slim body. Long narrow face with softly squared jaw corners and a narrow blunt chin. Narrower almond eyes, a comparatively straight upper-lid line and a modest visible crease. Dark-brown hair swept back and to one side, with a substantial forelock; no pink streaks and no loose low bun. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

### Rio
> Rio, a 25-year-old adult woman, 170 cm barefoot and 7.50 anatomical heads tall. Preserve 39 cm body shoulder span and 39 cm full-hip frontal span. Body circumferences: chest/bust 94 cm, natural waist 74 cm, full hip 101 cm. Balanced shoulder and hip spans, softly defined waist, long calm lines and relaxed shoulders. Longer oval, softly defined cheekbones and a continuous rounded jaw ending in a broad rounded chin. Long almond eyes, heavier upper lids and subtly lifted outer corners; observant, not permanently sleepy. Abundant black curls with a broad rounded silhouette; preserve curl texture and hairline, not merely a burgundy color wash. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

### Leo
> Leo, a 24-year-old adult man, 179 cm barefoot and 7.50 anatomical heads tall. Preserve 48 cm body shoulder span and 37 cm full-hip frontal span. Body circumferences: chest/bust 103 cm, natural waist 82 cm, full hip 98 cm. Athletic and springy, moderately broad chest, clear but moderate V-shaped torso and mobile shoulders. Fuller cheeks, broad lower face and softly squared corners; shorter lower face and less projecting chin than Archer. Open almond eyes with more visible lid area than Archer; bright resting gaze. Short-to-medium brown curls, normally under a backward black baseball cap; keep this distinct from Archer's longer waves. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

### Archer
> Archer, a 32-year-old adult man, 187 cm barefoot and 7.75 anatomical heads tall. Preserve 49 cm body shoulder span and 37 cm full-hip frontal span. Body circumferences: chest/bust 108 cm, natural waist 89 cm, full hip 102 cm. Tallest and most substantial frame; broad shoulders, thicker neck and forearms, grounded torso without bodybuilder exaggeration. Broad rectangular face, longer lower face, firm jaw corners and a substantial blunt chin. More deeply set than Leo, heavier upper lids and restrained expression; subtle smile creases only when appropriate. Brown wavy hair with more length and less tight curl than Leo; the cowboy headwear is removable and does not define skull height. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

### Libby
> Libby, a 22-year-old adult woman, 160 cm barefoot and 7.25 anatomical heads tall. Preserve 36 cm body shoulder span and 34 cm full-hip frontal span. Body circumferences: chest/bust 81 cm, natural waist 68 cm, full hip 89 cm. Smallest, lightly built and relatively straight; narrow relaxed shoulders and a soft, clearly adult outline. Soft oval, narrower cheeks than Gemma, gently tapered jaw and a small rounded chin. Soft almond eyes, nearly level outer corners and a delicate crease; less lifted than Gemma. Ash-dark hair in a loose low bun with long face-framing strands; no high bun, hot-pink streaks or abundant romantic-goth curls. Preserve the designated neutral model’s face, complexion and proportions. Clothing volume, shoes and hair do not redefine anatomy. Change only the requested acting, outfit, camera and scene.

---

## 8. Generate and review consistently

### Establish the neutral visual model
- Draw each character fully clothed in a plain fitted top and fitted straight trousers, barefoot and without headwear. Produce front, side and rear views at the same scale, plus a three-quarter identity view. Keep posture neutral and arms slightly clear of the torso. Mark the skull crown separately from the hair silhouette.
- Then make one lineup: Libby `160`, Gemma `164`, Rio `170`, Leo `179`, Cap `182` and Archer `187 cm`. Use a shared ground line, camera depth and world scale. Do not enlarge each character to fill an equal-height cell.

### Give references explicit roles
- **Approved neutral proportion model and height chart:** body geometry and scale.
- **Approved neutral face/turnaround:** face geometry, hairline and base complexion.
- **Approved outfit reference:** garment volume, footwear and accessories.
- **Scene/style reference:** environment, ink treatment, camera and lighting.

### Reusable scene prompt
Attach the designated proportion, face and outfit references. Insert the character’s identity prompt, then add:

```text
Outfit: [specified outfit]. Action: [one clear action]. Camera: [shot, view and depth]. Lighting: [specified lighting]. Preserve character identity and body geometry. Clothing volume, shoes and hair must not redefine anatomy. No new permanent marks or accessories unless requested.
```

### Review the output
- Suggested neutral-view review bands: barefoot height within `1%`; absolute head-count difference within `0.15` head; `width/U` ratios within `5%` relative error; absolute `y/H` differences within `0.015`. Preserve the relative height order (`Libby < Gemma < Rio < Leo < Cap < Archer`). These are proposed review thresholds, not model accuracy promises. Fix an obvious identity or anatomy error even if a numeric check passes.
- For action shots, review identity, anatomy and consistency with the neutral model; do not apply neutral pixel-length tolerances directly. Register separately cropped pose assets to a stable ground point and body origin. This supports pose replacement and layered animation without a skeletal rig.

### Keep the standard versioned
Preserve the approved neutral model when a new scene looks attractive. Change the model deliberately and record a new version when a body or face decision changes. [`AMN15_Character_Canon_v1.json`](AMN15_Character_Canon_v1.json) contains the full dimensions, per-character prompts and nullable slots for future approved model assets; it has not been integrated into the `vidkit` codebase.
