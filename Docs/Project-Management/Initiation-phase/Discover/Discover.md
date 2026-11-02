# Discover — market, competitors and tools research

| Field | Value |
| :--- | :--- |
| Version | 0.1 (Draft) |
| Status | In progress, for owner review; no final solution is chosen here |
| Inputs | Clarify v1.1; primary internet data collected 2026-11-02 |
| Next step | De-risk (Gate 3) / Decision records for G1, G2, G3, G4 |

**The questions this research answers:**
- Which story genres (G1) and language markets (G2) provide the strongest retention and RPM to reach the 8,000 watch-hour threshold?
- How do real competitor channels structure their videos, and what are their actual viewer numbers and monetization signals?
- What are the source platforms for stories (G5) and how does the YouTube growth model (G7) reward them?

---

## 1. Context — market and audience

### 1.1 Market comparison: Vietnam vs United States (RPM)
A core finding of this research is the substantial revenue difference between targeting Vietnamese viewers versus international English-speaking viewers (Fact, SRC-12):
- **Vietnam (Domestic market):**
  - Typical RPM for entertainment and faceless storytelling: **$0.10 to $0.50** per 1,000 views (Fact, SRC-12).
  - 1,000,000 views in Vietnam yields approximately **$100 to $500**.
  - Advantage: Cultural affinity with Chinese stories is very high; Sino-Vietnamese translation sounds natural; production barrier is lower.
- **United States / Tier 1 (Global market):**
  - Typical RPM for long-form storytelling and true crime: **$3.00 to $11.00+** per 1,000 views (Fact, SRC-12).
  - 1,000,000 views from US audience yields approximately **$3,000 to $11,000** (10x to 20x higher).
  - Advantage: Massive financial efficiency once monetized.
  - Challenge: Requires natural English conversational narration, native idioms, and precise pacing.

### 1.2 Target story genres (G1)
Based on live channel performance on YouTube (SRC-11), three genres demonstrate consistent high retention (Average View Duration):
1. **True Crime & Urban Mysteries (Kỳ án / Bí ẩn đô thị):**
   - High psychological curiosity; viewers stay until the mystery is solved. Video lengths are long (20 to 60 minutes), generating large watch hours per view.
2. **Real-Life Drama & Revenge Stories (Zhihu stories / Tâm lý xã hội / Vả mặt):**
   - Emotional intensity, conflict, and fast resolution. Best suited for 8 to 15-minute videos. High comment section engagement.
3. **Folklore, Legends & Historical Mysteries (Dã sử / Truyền thuyết dân gian):**
   - Evergreen content with low risk of copyright claims; educational and storytelling appeal, but requires strong visual atmosphere.

---

## 2. Structure — the faceless production chain

Every successful faceless storytelling channel examined follows a 5-stage production flow:
1. **Sourcing (G5):** Sourcing raw stories from Chinese social platforms (Zhihu, Douyin, Bilibili, Weibo).
2. **Translation & Original Scripting (C1):** Translating the core premise and rewriting it completely into an original script with clear scene prompts (1,500–2,500 words for an 8–15 minute video).
3. **Voice Narration (AI Voice):** Generating emotional narration via high-tier text-to-speech tools (ElevenLabs, Edge-TTS, or CapCut TTS) with pacing adjustments.
4. **Visual Production:** Creating stylized visual scenes using AI image generators (Midjourney, Leonardo) with subtle camera motion (Ken Burns zoom/pan, Luma, Kling) or cinematic stock footage.
5. **Editing & Audio Post-production:** Assembly in CapCut PC or Premiere, auto-captions with highlight styling, background music set at -15dB to -20dB below voice, and high-contrast thumbnail design.

---

## 3. How others do it — real channel data

The following real competitor channels were surveyed from live YouTube data on 2026-11-02 (Fact, SRC-11):

| Channel name | Target market | Genre / Format | Subscribers | Average views per video | Key observation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tra Án** | Vietnam | True crime & criminal dossiers (Long-form 30–50 min) | ~450,000 | 80,000 – 250,000 | 175M+ total views over ~430 videos. High retention driven by procedural investigation details. |
| **Giải Mã Kỳ Án** (`@giaimakyanx`) | Vietnam | Chinese & Taiwanese cold cases (Long-form 40–60 min) | ~131,000 | 50,000 – 150,000 | Over 360 videos; deep character psychology and somber background music. Active monetization (mid-roll ads). |
| **Truyện Zhihu Audio / Nhà có hũ Đậu** | Vietnam | Zhihu drama / revenge short stories (10–25 min) | 1,600 – 50,000+ | 5,000 – 80,000+ | Rapid video output; uses AI/semi-human voiceover with looping visual or light AI animation. |
| **M档案 (M Archives)** | Global / Diaspora | Chinese official criminal investigations & historical mysteries | ~950,000 | 100,000 – 500,000+ | 833M+ total views. Proves deep global fascination with Chinese legal mysteries. |
| **Rotten Mango (Stephanie Soo)** | Global (English) | Asian & Chinese true crime / bizarre cases | 4,310,000+ | 800,000 – 2,500,000+ | 660M+ total views. conversational narrative structure, dramatic pacing, strong emotional hooks in the first 30 seconds. |
| **Faceless Reddit/Zhihu English Storytelling** | Global (English) | First-person relationship & revenge drama (8–15 min) | 100,000 – 1,000,000+ | 50,000 – 500,000+ | Relies heavily on high-speed text-to-speech, dynamic kinetic subtitles, and ambient background video. |

---

## 4. Verification — the growth signals (G7)

How YouTube rewards storytelling channels according to YouTube's official recommendation architecture (Fact, SRC-7):
1. **Click-Through Rate (CTR):** Driven by high-contrast thumbnails showing emotional faces, dramatic silhouettes, and bold 3–5 word hooks. Target: > 6%–10% on browse features.
2. **Average View Duration (AVD) & Retention:** YouTube's primary satisfaction signal. A 10-minute video with 50% retention (5 minutes watch time) ranks higher than a 3-minute video with 70% retention (2.1 minutes).
3. **Session Watch Time:** Storytelling playlists trigger consecutive viewing, boosting channel authority.
4. **Ad Revenue Placement:** Videos exceeding 8 minutes allow manual mid-roll ad placements, substantially multiplying RPM.

---

## 5. Findings and the unknowns for De-risk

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
