# Discover — market, competitors and tools research

| Field | Value |
| :--- | :--- |
| Version | 0.4 (Survivorship bias & post-mortem added) |
| Status | In progress, for owner review; no final solution is chosen here |
| Inputs | Clarify v1.1; primary internet data collected 2026-11-02 |
| Next step | De-risk (Gate 3) / Decision records for G1, G2, G3, G4 |

**The questions this research answers:**
- Which story genres (G1) and language markets (G2) provide the strongest retention and RPM to reach the 8,000 watch-hour threshold?
- How do real competitor channels structure their videos, what are their actual viewer numbers, and what makes them successful?
- How do new faceless channels start from zero, what is the realistic timeline to monetization, and what is their cold-start formula?
- What causes thousands of faceless AI channels to fail or get demonetized (survivorship bias analysis)?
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

### 1.2 Audience demographics check & realistic blended RPM (G2)
To avoid the assumption that 100% of an English channel's views will come from the US, demographic research on "Asian Crime / Chinese Lore" channels reveals a dual audience split (Fact, SRC-13):
1. **Tier 1 Block (US, UK, Canada, Australia):** Represents 35%–55% of viewership. Driven by Asian diaspora seeking culturally relevant narratives and mainstream Western true-crime fans seeking untold foreign cases. This block generates high RPM ($4.00–$11.00).
2. **Pan-Asian English Block (Philippines, Malaysia, Singapore, India):** Represents 45%–65% of viewership. Mobile-first digital natives consuming English-language Asian documentaries. This block generates lower RPM ($0.40–$1.80).
3. **Realistic Blended RPM:** A realistic baseline for a globally targeted English storytelling channel is **$2.50 to $6.00 per 1,000 views**, rather than a naive assumption of $11.00 (Fact, SRC-13). Even at $3.00, it remains 6x to 15x higher than Vietnam.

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

## 3. How others do it — competitor teardown & cold start analysis

### 3.1 Competitor survey
Live YouTube metrics collected on 2026-11-02 (Fact, SRC-11):

| Channel name | Target market | Genre / Category | Sub count | Average view range |
| :--- | :--- | :--- | :--- | :--- |
| **Tra Án** | Vietnam | True crime & dossiers | ~450,000 | 80,000 – 250,000 |
| **Giải Mã Kỳ Án** | Vietnam | Chinese cold cases | ~131,000 | 50,000 – 150,000 |
| **Nhà có hũ Đậu / Zhihu Audio** | Vietnam | Zhihu revenge drama | 1,600 – 50,000+ | 5,000 – 80,000+ |
| **M档案 (M Archives)** | Global (Mandarin) | Legal cases & archives | ~950,000 | 100,000 – 500,000 |
| **Rotten Mango (Stephanie Soo)** | Global (English) | Asian true crime | 4,310,000+ | 800,000 – 2,500,000 |

#### Detailed observations by channel:
1. **Tra Án (Vietnam, ~450K subs):** 30–50 minute documentary format using real case archives and localized maps. Proves that serious, procedural storytelling creates a loyal audience that consumes back catalogues.
2. **Giải Mã Kỳ Án (`@giaimakyanx`, Vietnam, ~131K subs):** 40–60 minute deep dives. Viewers listen like a podcast; voice quality and narrative structure outweigh flashy animations.
3. **Truyện Zhihu Audio / Nhà có hũ Đậu (Vietnam):** 12–25 minute dramatic single-story reads. Highly automatable for a solo creator; stories can be translated and rewritten rapidly using LLMs.
4. **M档案 (Global, ~950K subs, 833M+ views):** Proves that international and diaspora audiences have a massive appetite for Chinese real-world stories when framed objectively.
5. **Rotten Mango (Global, 4.31M subs):** The introductory hook is the single most critical factor in preventing early abandonment. *Note: As an established influencer, Rotten Mango is an outlier for production scale, but her narrative hook structure serves as a gold standard.*

### 3.2 Cold start analysis: How faceless channels launch from zero & timeline (SRC-14)
Data from real creator retrospectives and communities (`r/NewTubers`, `r/PartneredYoutube`) reveals the reality of launching from zero:

#### The 3-phase growth timeline:
1. **Phase 1: The Flatline & Indexing Phase (Months 1–3, Videos 1–15):**
   - *Reality:* The first 10–20 videos rarely get more than 20–100 views. YouTube's recommendation system is testing initial impression clusters and categorizing channel niche.
   - *Failure point:* Over 80% of creators quit during this phase assuming the algorithm "shadowbanned" them.
2. **Phase 2: The Breakthrough / First Hit (Months 3–6, Videos 15–30):**
   - *Reality:* Once a consistent "topic cluster" of 15+ related videos exists, YouTube identifies audience cohorts. One or two videos typically "break out" (15,000–50,000 views), rapidly pulling the rest of the catalogue with them.
3. **Phase 3: Monetization Milestone (Months 5–12):**
   - *Reality:* Standard timeline to achieve 1,000 subscribers and 4,000/8,000 watch hours is **5 to 12 months** of consistent weekly uploads. Instances of monetization within 2–4 weeks are statistical outliers driven by fleeting viral trends.

#### The cold-start action playbook (Rules for Day 1):
- **Search-First, Browse-Second:** Initial videos cannot rely on vague browse clickbait. Titles must target searchable intent (e.g. specific names of infamous cases, clear moral dilemma keywords) to capture high-intent search traffic.
- **Niche Clustering:** A new channel must not alternate between horror, comedy, and love stories. It must publish 10–15 consecutive videos within ONE tightly bounded sub-niche so viewers binge-watch multiple videos per session.
- **The 30-Second Rule:** Zero intro logos, zero greetings. The video must open with the central paradox or climax within the first 15–30 seconds before rewinding to chronological backstory.

---

## 4. Survivorship bias & post-mortem analysis — the 5 mortal traps (TR-1 to TR-5)

Looking only at successful channels creates a dangerous illusion that any uploaded storytelling video succeeds. Research into demonetized and abandoned channels on creator forums (`r/PartneredYoutube`, `r/NewTubers`) reveals five recurring failure modes (Fact, SRC-15):

| ID | Mortal trap | Mechanism of failure | How YouTube-Plan avoids it |
| :--- | :--- | :--- | :--- |
| **TR-1** | **Lazy aggregation (Reused content)** | Reading raw machine translations over unedited Douyin clips or stock videos triggers YouTube's C5 b filter; YPP application is rejected or channel is demonetized in audit waves. | Original re-scripting (C1); newly generated AI scene art; zero raw source footage reuse. |
| **TR-2** | **Template overlap (Inauthentic content)** | Using identical default CapCut AI voices, generic prompt templates, or free video templates shared by thousands of creators. YouTube classifiers flag identical asset footprints as mass-produced spam (C5 c). | Custom prompt engineering with distinct narrative voice; customized voice pacing with manual punctuation; unique visual seed styling. |
| **TR-3** | **Outlier emulation (Over-scope burnout)** | A solo creator trying to copy Tra Án or Stephanie Soo by attempting 45–60 minute videos with 100+ scene cuts. Exhaustion sets in within 3–4 weeks for zero initial views. | Strict scoping to 8–15 minutes (1,500–2,500 words) using a repeatable 5-stage workflow calibrated to the owner's weekly hours (C3). |
| **TR-4** | **Translation theft (DMCA copyright strikes)** | Sourcing stories from existing Vietnamese fan translations on Facebook, TikTok, or Wattpad instead of translating raw Chinese originals. Domestic translators file copyright strikes, killing the channel (R-2). | Direct sourcing from Chinese platforms (Zhihu, Douyin, Bilibili) using machine translation tools (A4, G5), bypassing third-party Vietnamese translations. |
| **TR-5** | **The flatline panic (Topic chaos)** | Panicking during the Month 1–3 flatline phase (<100 views) and changing niches every video (e.g. video 1 horror, video 2 romance, video 3 gaming). The algorithm never establishes an audience cohort. | Strict commitment to a single 15–20 video cluster in the chosen genre before evaluating browse performance. |

---

## 5. The faceless production chain — technical specifications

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

## 6. Verification — growth mechanics & algorithm signals (G7)

How the YouTube recommendation engine treats this format (Fact, SRC-7):
1. **First 30 Seconds Retention:** The primary filter. If retention drops below 65% at 0:30, YouTube stops algorithmic testing on browse features.
2. **Average Percentage Viewed (APV):** For an 8–12 minute video, an APV > 45%–50% reliably triggers sustained impressions.
3. **Mid-roll ad eligibility:** Videos over 8 minutes qualify for mid-roll ads, increasing effective RPM by 2x to 3x compared to shorter videos.

---

## 7. Findings and the unknowns for De-risk

| ID | Finding | Effect on the project | Proved by |
| :--- | :--- | :--- | :--- |
| DS-1 | True crime and Zhihu revenge drama achieve the highest watch-time retention among Chinese story niches on YouTube. | Validates G1 focus on mystery and drama. | SRC-11 real channel data |
| DS-2 | Blended global English RPM ($2.50–$6.00) is 6x–15x higher than Vietnam ($0.10–$0.50), but requires native script phrasing. | Sharpens G2 comparison; pilot video can test feasibility. | SRC-12, SRC-13 demographic data |
| DS-3 | Long-form videos (8–15 min) are essential for the 8,000 watch-hour threshold; Shorts serve as a conversion funnel. | Confirms G3 hybrid format strategy. | YouTube C5 thresholds & SRC-7 |
| DS-4 | YouTube monetization requires significant transformation from source stories to prevent "reused content" penalties. | Requires strict scripting checklist (C1, A1). | To be investigated in EPIC-001B3 |
| DS-5 | Timeline from zero to monetization requires a 15–30 video cluster over 5–12 months; month 1–3 flatlines are standard. | Calibrates schedule and prevents premature panic. | SRC-14 creator retrospective data |
| DS-6 | Cold start requires Search-First titles and strict clustering rather than generic Browse clickbait. | Guides initial title and thumbnail strategy. | SRC-14 creator retrospective data |
| DS-7 | 5 distinct mortal traps (TR-1 to TR-5) account for the vast majority of dead faceless storytelling channels. | Establishes explicit defensive design rules for production. | SRC-15 creator post-mortem data |

---

## Sources
- **SRC-7:** How YouTube Works, "Recommendations" (Checked 2026-10-30).
- **SRC-11:** Primary YouTube channel survey data (Tra Án, Giải Mã Kỳ Án, M档案, Rotten Mango) (Checked 2026-11-02).
- **SRC-12:** YouTube RPM comparative benchmark data (Vietnam vs United States) (Checked 2026-11-02).
- **SRC-13:** True crime and Asian storytelling audience demographics data (US/UK vs Pan-Asia split) (Checked 2026-11-02).
- **SRC-14:** Creator community case studies (`r/NewTubers`, `r/PartneredYoutube`) on faceless channel timelines and cold-start mechanics (Checked 2026-11-02).
- **SRC-15:** Creator post-mortems and demonetization wave case studies (`r/PartneredYoutube`, `r/NewTubers`: Reused content, inauthentic content, and template burnout traps) (Checked 2026-11-02).
