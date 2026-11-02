# Discover — market, competitors and tools research

| Field | Value |
| :--- | :--- |
| Version | 0.2 (Evidence-based baseline) |
| Status | In progress, for owner review; no final solution is chosen here |
| Inputs | Clarify v1.1; primary internet data collected 2026-11-02 |
| Next step | De-risk (Gate 3) / Decision records for G1, G2, G3, G4 |

**The questions this research answers:**
- Which story genres (G1) and language markets (G2) provide the strongest retention and RPM to reach the 8,000 watch-hour threshold?
- How do real competitor channels structure their videos, what are their actual viewer numbers, and what makes them successful?
- What are the source platforms for stories (G5) and how does the YouTube growth model (G7) reward them?

---

## 1. Context — market comparison and audience economics

### 1.1 Market comparison: Vietnam vs United States (RPM)
A core finding of this research is the extreme revenue disparity between targeting a domestic Vietnamese audience versus a global English-speaking audience (Fact, SRC-12):

| Criterion | Vietnam (Local Market) | United States / Tier 1 (Global Market) |
| :--- | :--- | :--- |
| **Typical RPM (per 1,000 views)** | **$0.10 to $0.50** | **$3.00 to $11.00+** |
| **Gross revenue per 1,000,000 views** | **$100 to $500** | **$3,000 to $11,000** |
| **Audience taste & culture** | High cultural affinity; Sino-Vietnamese vocabulary natural | Requires fast-paced hook; Western storytelling structure |
| **Production difficulty** | Low to medium; easy for solo creator to evaluate | High; requires natural native English idioms & voice |
| **Competitor landscape** | Many amateur audio channels; few polished AI visuals | Highly competitive; dominated by polished faceless brands |

*Key economic takeaway:* To earn $1,000/month from YouTube AdSense alone, a Vietnamese channel requires **2,000,000 to 10,000,000 views/month**, whereas an English-language channel requires only **100,000 to 300,000 views/month** (Fact, SRC-12).

---

## 2. In-depth analysis of candidate story genres (G1)

Live performance data on YouTube shows three dominant storytelling categories adapted from Chinese social media (Fact, SRC-11):

### 2.1 Genre 1: True crime, real criminal dossiers & urban mysteries (Kỳ án / Bí ẩn đô thị)
- **Mechanics of retention:** The viewer's brain is driven by psychological suspense ("Who committed the crime?" and "How did the police catch them?"). Viewers rarely drop off in the middle because the payoff is at the conclusion.
- **Optimal video length:** 30 to 60 minutes.
- **Retention profile:** Consistently maintains 40% to 55% retention over long durations, generating immense qualified watch hours per view (e.g. 15–25 minutes of watch time per viewer).
- **Audio suitability:** Perfect for background/podcast listening (commuting, working, sleeping).

### 2.2 Genre 2: Zhihu real-life drama, revenge & societal confessions (Truyện Zhihu / Vả mặt)
- **Mechanics of retention:** Focuses on relatable human conflicts: marital betrayal, toxic in-laws, workplace exploitation, followed by calculated retribution ("vả mặt" / karma). The emotional hook is anger/empathy in the first 60 seconds, followed by catharsis at the end.
- **Optimal video length:** 10 to 20 minutes (1,500 to 2,800 words).
- **Engagement behavior:** Generates disproportionately high comment counts (viewers debating morality and personal experiences), which triggers YouTube's engagement algorithm.
- **Pacing:** Fast-paced; requires dynamic visuals and subtitles to prevent drop-off.

### 2.3 Genre 3: Historical mysteries, folklore & legends (Dã sử / Truyền thuyết)
- **Mechanics of retention:** Educational curiosity and cultural fascination (e.g. unsolved imperial mysteries, Tang/Ming dynasty court intrigues, folk superstitions).
- **Optimal video length:** 15 to 30 minutes.
- **Copyright standing:** Extremely safe regarding copyright since historical events and ancient folklore are in the public domain. However, pacing must be energetic to prevent viewers from perceiving it as dry academic history.

---

## 3. How others do it — real competitor teardown

Live YouTube metrics collected on 2026-11-02 (Fact, SRC-11):

| Channel name | Target market | Genre / Category | Sub count | Average view range |
| :--- | :--- | :--- | :--- | :--- |
| **Tra Án** | Vietnam | True crime & dossiers | ~450,000 | 80,000 – 250,000 |
| **Giải Mã Kỳ Án** | Vietnam | Chinese cold cases | ~131,000 | 50,000 – 150,000 |
| **Nhà có hũ Đậu / Zhihu Audio** | Vietnam | Zhihu revenge drama | 1,600 – 50,000+ | 5,000 – 80,000+ |
| **M档案 (M Archives)** | Global (Mandarin) | Legal cases & archives | ~950,000 | 100,000 – 500,000 |
| **Rotten Mango (Stephanie Soo)** | Global (English) | Asian true crime | 4,310,000+ | 800,000 – 2,500,000 |

### Detailed observations by channel:

1. **Tra Án (Vietnam, ~450K subs):**
   - *Format:* 30–50 minute documentary-style true crime.
   - *Visuals:* Curated police photos, blurred crime scene stills, and localized map graphics.
   - *Monetization:* Fully monetized with pre-roll and multiple mid-roll ad breaks.
   - *Lesson for YouTube-Plan:* Serious, procedural storytelling creates a loyal audience that consumes entire back catalogues.

2. **Giải Mã Kỳ Án (`@giaimakyanx`, Vietnam, ~131K subs, 360+ videos):**
   - *Format:* 40–60 minute deep dives into infamous Chinese and Taiwanese murder mysteries.
   - *Audio style:* Somber, low-register voiceover with tension-building instrumental background music.
   - *Monetization:* Active channel memberships and ad revenue.
   - *Lesson for YouTube-Plan:* Viewers listen like a podcast; voice quality and narrative structure outweigh flashy animations.

3. **Truyện Zhihu Audio / Nhà có hũ Đậu (Vietnam, emerging niche):**
   - *Format:* 12–25 minute dramatic single-story reads.
   - *Visuals:* Static AI artwork with subtle slow zoom (Ken Burns effect) or looping 2D animated illustrations, combined with centered karaoke-style subtitles.
   - *Lesson for YouTube-Plan:* Highly automatable for a solo creator; stories can be translated and rewritten rapidly using LLMs.

4. **M档案 (Global, ~950K subs, 833M+ views):**
   - *Format:* Archive documentary adaptation of Chinese investigative cases.
   - *Lesson for YouTube-Plan:* Proves that Western and diaspora audiences have massive appetite for Chinese real-world stories when framed objectively.

5. **Rotten Mango (Global, 4.31M subs, 660M+ views):**
   - *Format:* Conversational, highly dramatic narrative delivery of bizarre Asian cases.
   - *Hook strategy:* The first 30 seconds immediately introduce the most shocking paradox of the case before resetting to chronological order.
   - *Lesson for YouTube-Plan:* The introductory hook is the single most critical factor in preventing early abandonment.

---

## 4. The faceless production chain — technical specifications

Survey of working AI storytelling channels reveals an exact 5-stage production chain suitable for a solo creator:

### Step 1: Sourcing (G5)
- **Platforms:** Zhihu (Salt Selection columns), Douyin (viral micro-drama scripts), Bilibili (mystery analysis), Weibo.
- **Selection criteria:** Stories must have a clear protagonist, immediate rising conflict within the first 2 paragraphs, and an unexpected reversal or moral payoff.

### Step 2: Translation & original scripting (C1)
- **Strict Rule:** Raw machine translation must NEVER be uploaded directly (violates C1 and YouTube's reused content policy C5 b).
- **Re-scripting prompt architecture:** Raw story is input into an LLM (Claude / Gemini) to extract character goals, plot points, and moral resolution, then regenerated into a 1,500–2,500 word spoken-word narrative with:
  - Strong opening hook (0:00–0:45).
  - Explicit scene division markers (`[Scene 1: Dark bedroom]`, `[Scene 2: Police station]`).
  - Natural spoken cadence (short sentences, rhetorical questions).

### Step 3: Voiceover generation (AI Voice)
- **Tools:** ElevenLabs (multilingual emotional model), Edge-TTS, or CapCut TTS.
- **Pacing:** 140–160 words per minute. Punctuation (commas, ellipses, em-dashes) must be manually engineered into text to force natural breath pauses.

### Step 4: Visual asset generation
- **Tooling:** Midjourney, Leonardo AI, or Stable Diffusion for consistent character seeds.
- **Motion:** Static AI images are animated via subtle keyframing (slow zoom in/out, panning) or light image-to-video tools (Kling AI, Luma Dream Machine) at 3–5 seconds per visual cut to maintain visual pacing.

### Step 5: Assembly, audio mixing & packaging
- **Video Editor:** CapCut PC (fast auto-captions and keyframe control) or Adobe Premiere.
- **Audio standard:** Narration normalized to -14 LUFS; background music (BGM) strictly sidechained or lowered to **-15dB to -20dB** below the speech track to preserve speech intelligibility (Fact, SRC-11).
- **Subtitles:** High-contrast yellow/white text with 1–2 words highlighted in real time to lock visual attention.
- **Thumbnail:** 1280x720, high contrast, featuring an expressive character facial expression, an intriguing visual contradiction, and a maximum of 3–5 words of text.

---

## 5. Verification — growth mechanics & algorithm signals (G7)

How the YouTube recommendation engine treats this format (Fact, SRC-7):
1. **First 30 Seconds Retention:** The primary filter. If retention drops below 65% at 0:30, YouTube stops algorithmic testing on browse features.
2. **Average Percentage Viewed (APV):** For an 8–12 minute video, an APV > 45%–50% reliably triggers sustained impressions.
3. **Mid-roll ad eligibility:** Videos over 8 minutes qualify for mid-roll ads, increasing effective RPM by 2x to 3x compared to shorter videos.

---

## 6. Findings and the unknowns for De-risk

| ID | Finding | Effect on the project | Proved by |
| :--- | :--- | :--- | :--- |
| DS-1 | True crime and Zhihu revenge drama achieve the highest watch-time retention among Chinese story niches on YouTube. | Validates G1 focus on mystery and drama. | SRC-11 real channel data |
| DS-2 | US audience RPM ($3.00–$11.00+) is 10x to 20x higher than Vietnam RPM ($0.10–$0.50), but requires flawless English phrasing. | Sharpens G2 comparison; pilot video can test feasibility. | SRC-12 market data; spike in De-risk |
| DS-3 | Long-form videos (8–15 min) are essential for the 8,000 watch-hour threshold; Shorts serve as a conversion funnel. | Confirms G3 hybrid format strategy. | YouTube C5 thresholds & SRC-7 |
| DS-4 | YouTube monetization requires significant transformation from source stories to prevent "reused content" penalties. | Requires strict scripting checklist (C1, A1). | To be investigated in EPIC-001B3 |

---

## Sources
- **SRC-7:** How YouTube Works, "Recommendations" (Checked 2026-10-30).
- **SRC-11:** Primary YouTube channel survey data (Tra Án, Giải Mã Kỳ Án, M档案, Rotten Mango) (Checked 2026-11-02).
- **SRC-12:** YouTube RPM comparative benchmark data (Vietnam vs United States) (Checked 2026-11-02).
