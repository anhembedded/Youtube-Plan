# High-CTR Video Packaging, Viral Hooks & Thumbnail Strategy

Reference guide for `.agents/skills/publish-video/SKILL.md` on crafting high-converting video titles, thumbnail pairings, and audience retention hooks for documentary and historical channels.

---

## 1. The Core Law: Mainstream Search Names First, Hook Tricks Only When Needed

> [!IMPORTANT]
> **Mainstream-Term Priority Rule (Owner rule, 2026-11-27):** First check whether the subject has **recognizable mainstream search names ("tên đại trà")** that viewers actively recognize or search (e.g., *Strategic Hamlet Program*, *Vietnam War*, *Pentagon Papers*).
> - **If mainstream names exist:** Lead cleanly with plain, directly searchable titles using those exact mainstream terms (`The Strategic Hamlet Program (1962–1963)` or `Why the Strategic Hamlet Program Collapsed (1963–1964)`) — **do not force artificial curiosity tricks ("chiêu trò")**.
> - **If mainstream names do NOT exist** (e.g., an obscure museum artifact, unnamed record, or unfamiliar local incident nobody searches by name): apply the **Story Gap / Cognitive Gap** formulas below to create intrigue from concrete visual/factual contrast.

### The Title & Thumbnail Synergy Rule
- **The Thumbnail raises a provocative question or impossible visual paradox:** Max 3 to 4 words. Large, bold, high contrast. (e.g. `IT NEVER HAPPENED.`)
- **The Title provides context, stakes, and concrete intrigue:** Prefer concise titles targeting **`<= 55` characters for Shorts** (`38–52` chars avoids mobile UI truncation after 45–50 chars) and **`< 60` characters for 16:9**, allowing justified exceptions when extra wording improves clarity, factual precision, or search intent.
- **The Golden Rule:** Never repeat the title text on the thumbnail image. Redundancy wastes 50% of your click-through real estate.

### Title & Copy Hygiene (Anti-AI Cliché, Evidence & Mobile Limits)
Every title and description draft MUST pass these checks before owner hand-off:
1. **No AI-Formula Titles:** Strictly ban synthetic essay/ChatGPT templates such as `"A, B, and C: Inside a..."`, `"What [X] Reveals Beyond [Y]"`, colon-heavy museum labels, and clickbait em-dash (`—`) splits on Shorts titles. Write crisp human curiosity questions or vivid contrasts instead.
2. **Audience-Natural Phrasing:** Do not put obscure untranslated loanwords (e.g. `Gwálaa`) or unfamiliar metric units alone in US/global English Shorts titles when plain natural English converts better.
3. **Causal, Spatial & Evidence Logic Check:** Never combine events with broken causality (e.g. carving an object *"when the owner's name was lost"* — the name was lost decades later), never upgrade nouns past verified source records (e.g. writing *"Grizzly"* when the museum record says *"bear"*), and **never fuse separate components into a false physical relationship** (e.g., do NOT write *"Khảm vỏ trai trên lưỡi thép"* when shell is inlaid on the ivory hilt, not the steel blade).
4. **Clean Public Copy (Grammar + Zero Internal Codes):** Proofread English/Vietnamese grammar (`a` vs `an`, clause consistency) and **strip all internal system IDs (`[SRC-nnn]`, `F-nn`, `H-nn`, `VD-nn`)** out of copy-paste Description, Caption, and Pinned Comment blocks (keep traceability only in internal markdown metadata above code fences).

### Vietnamese Surface Register & Anti-AI Copy Rules (Cover, Title, Caption, Pinned Comment)
1. **Strict Separation from TTS Spoken Rules (No Number-Spelling Leakage):**
   - NEVER carry Layer 5's TTS number-spelling rules (`mười chín xăng-ti-mét`, `năm một nghìn chín trăm mười sáu`) into visual/written metadata. In Titles, Covers, Captions, and Pinned Comments, write natural digits and units (`19 cm`, `19,1 cm`, `1916`).
2. **Cover / Thumbnail Copy (`<= 6` words total, 2 short lines):**
   - **Prefer Clipped Noun Phrases or 2-Beat Period Splits** over complete questions (e.g., `TÊN ĐÃ MẤT. / NÉT CHẠM CÒN.` or `CHUÔI KHẢM TRAI. / LƯỠI THÉP 19 CM.`).
   - **Banned AI Calques:** Strictly forbid `"KHÔNG CHỈ LÀ..."`, `"KHÔNG CHỈ ĐỂ..."` (literal calque of *"More than just..."*), and `"BÍ ẨN..."`.
   - **Spatial/Component Integrity:** Every physical relationship on the Cover MUST match the object's anatomy in `02_SOURCE_DOSSIER.md` (do not imply hilt inlay sits on the blade).
3. **Pinned Comment (Human Keyboard Voice — Rewatch or Hypothesis Trigger):**
   - Write like a real creator typing on a phone after finishing the edit — slightly conversational, concrete, and unpolished rather than symmetrical.
   - **Banned Formula:** Strictly forbid symmetrical 2-choice survey prompts (`"Trên X này, chi tiết nào [động từ] bạn lâu hơn: A, hay B?"`) and English calques (`"giữ mắt bạn lại lâu hơn"`).
   - **Approved Patterns (Pick 1):**
     - *Rewatch Detail Pointer:* Point out a specific visual detail on screen and ask when/how viewers noticed it (e.g., *"Cái hay của con dao này là phần tinh xảo nhất lại nằm lộ thiên ngay trên tay cầm. Bạn soi ra khuôn mặt người nằm ngửa dưới đầu gấu ở giây thứ mấy?"*).
     - *Concrete Hypothesis Prompt:* Tie the archival gap (`U-01`) directly to what remains visible on the object without survey framing.

---

## 2. The 4 Psychological Hook Formulas for Historical Documentaries

| Formula | Psychological Trigger | Formula Blueprint | High-Converting Title Examples | Thumbnail Text Punch |
| :--- | :--- | :--- | :--- | :--- |
| **1. The Manufactured War<br>(Nghịch lý Dối trá)** | Skepticism of authority; revelation of systemic deception | `The [Declassified/Secret] [Document/Cable] That [Fabricated/Started] a War` | • `The Declassified Cable That Fabricated a War`<br>• `The 9-Word Translation America Tried to Hide` | **IT NEVER HAPPENED.**<br>**THE FATAL LIE.** |
| **2. The Micro-Trigger<br>(Cái sảy nảy cái ung)** | Shock at the sheer disproportion between a tiny error and catastrophic war | `[Number] Words That [Triggered/Dragged] [Country] Into [War]` | • `Two Words That Dragged America Into Vietnam`<br>• `The Misread Telegram That Killed Millions` | **ONE WORD.<br>10 YEARS.** |
| **3. The Phantom Threat<br>(Đòn hoang tưởng)** | Claustrophobic tension; the horror of firing at radar ghosts in the dark | `They Went to War Over an Attack That Never Happened` | • `They Fired at Nothing for 2 Hours`<br>• `The Phantom Sea: What Really Happened on August 4?` | **EMPTY OCEAN.**<br>**FATAL MISTAKE.** |
| **4. The Hidden Archive<br>(Bí mật vùi lấp)** | Exclusivity; uncovering suppressed ground-truth records | `The [Lost/Declassified] [Record/Interview] That Changes Everything` | • `The Missing Cable Washington Refused to Release`<br>• `Where They Stood: The Eyewitnesses History Forgot` | **SECRET FILE.**<br>**40 YEARS.** |

---

## 3. Thumbnail Architecture: The 3-Layer Rule

Every documentary thumbnail must be composed in three distinct visual layers:

```
+-------------------------------------------------------------------------+
| [16:9 Landscape / 9:16 Vertical Safe Zone]                             |
|                                                                         |
|   LAYER 2: CURIOSITY TRIGGER       |   LAYER 1: CINEMATIC ATMOSPHERE    |
|   Aged primary declassified doc    |   Human face (staring resolutely,  |
|   with visible redacted black bars |   haunted, or tense) OR shadowy    |
|   and an archival ink stamp        |   warship silhouette in smoke      |
|   ------------------------------   |   -------------------------------- |
|   LAYER 3: TEXT PUNCH              |   BACKGROUND BRAND PALETTE         |
|   3 to 4 words maximum             |   Aged Ivory Paper (#EBE7DE) &     |
|   Serif / Heavy Sans Bold          |   Charcoal Black (#1C1917)         |
+-------------------------------------------------------------------------+
```

### Mobile Safe Zones (Critical for 9:16 Shorts / Reels / TikTok)
- **Top 15%:** Keep clear of crucial text (status bars and top notch).
- **Bottom 25%:** Strictly NO text overlays (covered by channel handle, sound disc, title snippet, Like/Share/Remix buttons).
- **Golden Zone:** Place all key visual cards and text punches between **20% and 65% of screen height**.

---

## 4. Channel Brand Consistency: The "Where They Stood" Palette

Never invent modern neon, glowing greens, or Hollywood-action-movie color grading. Always anchor to the niche's established brand identity (`Identity-and-Profile.md`, `Review.md`):

1. **Aged Ivory Microfilm Paper (`#EBE7DE` / `#E2E1CF`):** Authentic texture of primary documents and archival folders.
2. **Charcoal / Carbon Ink (`#1C1917` / `#0B0E13`):** Deep editorial blacks; no washed-out modern grey.
3. **Battlefield Bronze / Antique Brass (`#C29B62` / `#D4AF37`):** Fine divider rules, frame lines, and subdued highlights.
4. **Archival Seal Crimson (`#9E2A2B` / `#B92823`):** Faded official stamp inks (`DECLASSIFIED`, `TOP SECRET`).

---

## 5. Hook Quality Gate Checklist (HG-Pack)
Before submitting titles and packaging for owner review:
- [ ] **Mainstream Names Checked First & No AI Clichés:** Were mainstream recognizable search terms ("tên đại trà") checked first (leading plainly with them when present, reserving curiosity hooks for topics without mainstream names), with zero ChatGPT formulas (`A, B, and C: Inside...`, `What X Reveals Beyond Y`, em-dash splits)?
- [ ] **Logic & Evidence Accurate:** Zero temporal/causal mismatches and zero noun inflation past the source record?
- [ ] **No Thumbnail Duplication:** Is the thumbnail text different from the title?
- [ ] **Mobile Length Target (`<= 55` Shorts / `< 60` Long, justified exceptions allowed):** Can mobile viewers read the whole Shorts title without 45–50 char truncation (`...`), or is any longer wording justified for clarity/precision?
- [ ] **Public Copy Scrubbed:** Grammar verified and all `[SRC-nnn]` / internal IDs stripped from copy-paste blocks?
- [ ] **Safe Zone Verified:** Is the 9:16 thumbnail text entirely within the 20%–65% vertical window?
- [ ] **Brand Palette Checked:** Are colors strictly confined to Aged Paper, Charcoal, Battlefield Bronze, and Archival Red?
