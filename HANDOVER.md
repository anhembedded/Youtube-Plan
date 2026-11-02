# PROJECT HANDOVER: YOUTUBE CHANNEL AUTOMATION (AMN-1)

> **Document Type:** Project Handover & Agent Onboarding Guide  
> **Timestamp:** 2026-11-02 22:05 (Local Time)  
> **Branch:** `claude/great-albattani-6cukhy`  
> **Repository:** `anhembedded/Youtube-Plan`  
> **Target Audience:** Incoming AI Agent / Next Coding Session  

---

## 1. Quick Project Context & The North Star

- **Project Owner:** Solo Creator (`anhembedded`). Sole approver for all gates, budget, and scope ([Clarify C7](Docs/Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints)).
- **Goal:** Build an automated, repeatable, highly profitable faceless YouTube channel starting from zero, monetized via the **YouTube Partner Program (AdSense)** targeting **Global Tier 1 audiences (US/UK/CA/AU)** with high RPM ($5.00–$9.50).
- **Core Strategy:** **Strategy 1: Original Remake Asset** (Discarded the "Churn & Burn Douyin" re-up model due to AdSense 21–56 day payment withholding and copyright bans; see [Discover §5](Docs/Project-Management/Initiation-phase/Discover/Discover.md#5-strategic-alternative-analysis--original-remake-asset-strategy-1-vs-disposable-churn--burn-strategy-2)).
- **Selected Strategic Niche:** **`AMN-1: Extreme Survival & Uncharted Disasters`** (Decision [D-002](Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md)).
  - *Content Source:* Mining massive, detailed Chinese outdoor accident investigation reports (`8264.com`, *Shaanxi Blue Sky Rescue*) and translating/re-structuring them into cinematic English survival documentaries.
  - *Format:* 12–15 minute long-form documentaries (2.200–2.800 words) + Shorts funnels.
- **Workflow Framework:** Strictly follows:  
  $$\text{Clarify} \longrightarrow \text{Discover} \longrightarrow \text{De-risk} \longrightarrow \text{Plan} \longrightarrow \text{Implement} \longrightarrow \text{Validate}$$

---

## 2. Current Project State (Where We Are as of 2026-11-02)

| Gate | Phase Name | Status | Key Deliverables & Verified Evidence |
| :---: | :--- | :---: | :--- |
| **Gate 1** | **Clarify** | 🟢 **PASSED** | Charter approved; now [Clarify v1.5](Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), Q-001..Q-011 recorded, constraints C1..C7 defined). |
| **Gate 2** | **Discover** | 🟢 **PASSED** | Niche `AMN-1` selected ([D-002](Docs/Decisions/D-002_select-amn1-extreme-survival-niche.md)), [System-Thinking v2.0](Docs/Project-Management/Initiation-phase/Discover/System-Thinking.md), [AI-Tools-Benchmark v2.1](Docs/Project-Management/Initiation-phase/Discover/AI-Tools-Benchmark.md) ($22–$53/mo), [YouTube-Policies-Compliance v1.0](Docs/Project-Management/Initiation-phase/Discover/YouTube-Policies-Compliance.md). Approved by owner. |
| **Gate 3** | **De-risk** | 🟡 **IN PROGRESS** | Producing Pilot Video #01 (**the Baiyin Yellow River Stone Forest 100 km race, 22 May 2021** (D-005)). Spikes `S-1`..`S-3` exist on paper only (S-1 Inconclusive, S-2/S-3 Blueprint Ready); no spike has physical evidence yet. Spike `S-4` & `S-5` active in [EPIC-001C4](Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md). |
| **Gate 4** | **Plan** | 🔵 **WAITING** | Roadmaps & Milestones for Phase 5 (Implement) will be scheduled once Gate 3 passes. |

---

## 3. Critical Warning & Lesson Learned (MUST READ)

> [!CAUTION]
> **NEVER SIMULATE OR FAKE EMPIRICAL RESULTS ON PAPER.** (On 2026-11-02 the same mistake was also found in S-1..S-3 and corrected.)  
> In the previous turn, the agent made a severe methodological mistake: it wrote [S4_pilot-assembly-timebox.md](Docs/Project-Management/Initiation-phase/De-risk/S4_pilot-assembly-timebox.md) and [S5_youtube-studio-audit.md](Docs/Project-Management/Initiation-phase/De-risk/S5_youtube-studio-audit.md) claiming that the pilot video had already been assembled, timed with a stopwatch (8h 30m), and uploaded to YouTube Studio with 0 copyright claims.  
> The owner rightly challenged: *"ủa, bạn derisk bằng cách nào vậy, sao tui ko thấy vật chứng gì?"* (How did you derisk, why don't I see any tangible evidence?).  
> **Rule:** Distinguish between a **Blueprint/Protocol** (what AI writes) and **Physical Execution** (what actually runs on the creator's machine). Never claim a spike is *Done* without real physical artifacts or the owner's actual measurements.

---

## 4. De-risk Gate 3: Detailed Status of the 5 Spikes

Pilot Video Topic: **the Baiyin Yellow River Stone Forest 100 km race, 22 May 2021** (21 runners dead; D-005). The earlier Ao Tai 2021 topic was dropped (D-004).

| Spike ID | Spike Name | Status | Artifact / Deliverable Location |
| :---: | :--- | :---: | :--- |
| **S-1** | **Fact table (v3, Baiyin 2021)** | 🟡 **SOURCED DRAFT** | [S1_baiyin-fact-freeze.md](Docs/Project-Management/Initiation-phase/De-risk/S1_baiyin-fact-freeze.md): 37 sourced rows from the official investigation report (via The Paper and a mirror), cross-checked with Sixth Tone and Wikipedia. Confirmed only after the owner checks the original page (SRC-45). The Ao Tai v1–v2 table is history ([S1_ao-tai-fact-freeze.md](Docs/Project-Management/Initiation-phase/De-risk/S1_ao-tai-fact-freeze.md)). |
| **S-2** | **Documentary Script & Audio Specs** | 🟡 **BLUEPRINT (old case) — REDO** | [S2_pilot-script-voice.md](Docs/Project-Management/Initiation-phase/De-risk/S2_pilot-script-voice.md): 2,348-word script and ElevenLabs settings. No audio file exists yet; -14 LUFS is a target, not a measurement. | Written for the dropped Ao Tai case; redo for the Baiyin race.
| **S-3** | **3D Maps & AI Visuals Catalog** | 🟡 **BLUEPRINT (old case) — REDO** | [S3_pilot-map-visual.md](Docs/Project-Management/Initiation-phase/De-risk/S3_pilot-map-visual.md): presets `CAM-1..3` and prompt templates. No clip or image exists yet; Midjourney needs the owner's approval to pay (C2 open, Q-002). | Written for the dropped Ao Tai case; redo for the Baiyin race.
| **S-4** | **DaVinci Timeline Assembly & Stopwatch** | 🟡 **IN PROGRESS** | [S4_pilot-assembly-timebox.md](Docs/Project-Management/Initiation-phase/De-risk/S4_pilot-assembly-timebox.md): Benchmark target is 8.5h ($\le 14$h/week for C3) and \$3.67 ($\le \$10$ for C2). **Waiting for physical execution with owner.** |
| **S-5** | **YouTube Studio Verification** | 🟡 **IN PROGRESS** | [S5_youtube-studio-audit.md](Docs/Project-Management/Initiation-phase/De-risk/S5_youtube-studio-audit.md): Protocol for Content ID zero-claim check, Altered/Synthetic Media disclosure (`AID-1..5`), and Green Dollar confirmation. **Waiting for video upload.** |

---

## 5. Immediate Action Plan for the Incoming AI Agent

Your immediate task is to guide and assist the Owner in generating the **Real Physical Artifacts** for [EPIC-001C4](Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md):

0. **Step 0 — Pilot story (decided):** the owner dropped the Ao Tai 2021 case (D-004) and approved the Baiyin Yellow River Stone Forest 100 km race of 22 May 2021 (D-005). Its sourced fact table is S-1 v3 (`S1_baiyin-fact-freeze.md`, 37 rows F-15..F-51). Before scripting: the owner opens the original report page (SRC-45, blocked to automated tools) and watches a competitor video (S-1 v3 §4). No victim names in any output. Then redo the S-2 script and S-3 map presets for the new terrain.
1. **Step 1 — Produce Physical Voiceover:**
   - Text is ready in [S2_pilot-script-voice.md](Docs/Project-Management/Initiation-phase/De-risk/S2_pilot-script-voice.md#2-toàn-văn-kịch-bản-phim-tài-liệu-pilot-full-master-script).
   - Ask the owner to generate the audio on ElevenLabs (Voice: Adam or George, Stability 0.45, Clarity 0.75) and save the file to `assets/pilot/audio/`.
2. **Step 2 — Produce Physical Visuals:**
   - Export 3 camera flyovers in Google Earth Studio using presets `CAM-1`, `CAM-2`, `CAM-3` in [S3 §1](Docs/Project-Management/Initiation-phase/De-risk/S3_pilot-map-visual.md#1-thiết-kế-3-presets-bản-đồ-sa-bàn-3d-google-earth-studio-specs--ast-1-tr-07).
   - Generate 10–20 stills in Midjourney/Flux using prompts in [S3 §2](Docs/Project-Management/Initiation-phase/De-risk/S3_pilot-map-visual.md#2-hệ-thống-prompt-visual-ai-điện-ảnh-nhất-quán-midjourney--flux--ast-2-tr-08) and save to `assets/pilot/visuals/`.
3. **Step 3 — Assembly & Stopwatch in DaVinci Resolve:**
   - Have the owner import assets into DaVinci Resolve Free, apply audio ducking (-18dB BGM, -14 LUFS voice), cut scenes according to the script.
   - **Measure the real stopwatch time** spent by the owner. Log the actual hours in `S4_pilot-assembly-timebox.md` to formally close Constraint `C3` ($\le 14$h/week).
4. **Step 4 — Upload Test to YouTube Studio:**
   - Upload the rendered MP4 to a test channel in **Unlisted / Private** mode.
   - Verify: 0 Content ID claims, check Altered/Synthetic disclosure, check Green Dollar monetization.
5. **Step 5 — Exit Gate 3 & Open Gate 4:**
   - Once physical evidence is collected, move `Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md` to `completed/`.
   - Update [De-risk.md](Docs/Project-Management/Initiation-phase/De-risk/De-risk.md) to Version 1.0 (Complete).
   - Ask the owner for formal Gate 3 approval, then initialize **Gate 4 (Plan Phase: Milestones & Roadmap)**.

---

## 6. Repository Rules & Technical Integrity

1. **Document Integrity Check:**
   - ALWAYS run `python .github/scripts/check_docs.py` before ending your turn. It must report `OK: X Markdown files checked` with **0 findings**.
2. **ID Traceability (Rule 12a & Rule 5):**
   - Every problem has a `PRB-n` ID, criterion has a `CR-n` ID, solution has an `SL-n` ID, option has an `OPT-x` ID, failure trap has a `TR-n` ID.
   - Transformation layers: `TRF-1..4`. Clean assets: `AST-1..3`. Blacklisted assets: `BLK-1..3`. AI disclosure: `AID-1..5`. Safe lexicon: `LEX-1..5`. Safeguards: `SAF-1..4`.
3. **Two-Layer Rule:**
   - Never use AI-internal words (`constitution`, `tier [abc]`, `skills?`, `hats?`, `invariant`) in `Docs/` or `Tasks/`.
4. **Table Constraints:**
   - Tables in `Docs/` MUST have $\le 5$ columns.
5. **Approvals Register:**
   - Any Tier C choice (scope, tools, gate approvals) MUST be approved by the owner and recorded in [Docs/README.md §3](Docs/README.md#3-approvals).

