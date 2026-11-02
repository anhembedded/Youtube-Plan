# Clarify — the project charter

## At a glance
| Item | Content |
| :--- | :--- |
| Problem | The owner wants an income from a YouTube channel. He has not yet decided what to publish, in which language or format, or with which tools, and does not yet know how a channel grows on YouTube. |
| Objective | A new channel, monetized, that publishes Chinese stories remade with an original script and an AI voice, produced by a repeatable workflow (§2.2). |
| Not done | Re-uploading or lightly editing other people's videos; storing videos in this repository; growing the income after monetization, which is ongoing operation (§4). |
| Limits | Remake, never copy (C1); the owner approves (C7); YouTube's rules, checked 2026-10-30: a new channel applying from 2027-02-01 needs 8,000 watch hours in 365 days or 20 million Shorts views in 90 days, and readings of material the channel did not create are not monetized (C5); budget, time and deadline are still to be set by the owner (C2–C4). |
| Done when | The channel is accepted into the YouTube Partner Program (ad-revenue tier) and the production workflow is written and repeatable: AC1, AC3 and AC4 (§6.1). |
| Waiting for | None — charter is approved; Q-005 and Q-009 stay open ([register](../../../README.md#5-open-question-register)). |
| Next | Discover (Gate 2) — research G1–G7, C5, A1, A2, A4, A5. |

| Field | Value |
| :--- | :--- |
| Version | 1.2 (Evaluated candidate strategies documented, Q-011 resolved) |
| Origin | The owner, 2026-10-29: *"I want to make money by creating a youtube channel, the content i want to post is AI story copy from some social media on China."* Refined the same day: the stories are remade with the owner's own script and an AI voice, not copied (answer "(c)"). Re-evaluated 2026-11-02: Churn & Burn re-up dubbing formally compared as candidate strategy. |

**Revision history**

| Version | Date | Author | Description |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-10-29 | Assistant, for the owner | First draft from the owner's confirmed answers; open items registered as Q-001 to Q-009 |
| 0.2 | 2026-10-29 | Assistant, for the owner | The owner's two rounds of answers: a partner who approves equally (C7), budget, time and deadline left to the owners (C2–C4), the end of the project set to monetization plus a repeatable workflow (AC2 withdrawn), translation needed (A4), a new channel (DL1, A5) |
| 0.3 | 2026-10-30 | Assistant, for the owner | The owners do not yet know how a channel grows on YouTube (P3, G7); facts cite the source register, and every assumption is in the assumption log of the index |
| 0.4 | 2026-10-30 | Assistant, for the owner | YouTube's rules checked against official pages (SRC-3 to SRC-9): C5 stated as facts; A1, A2 and A5 sharpened; the tier that counts as "monetized" asked (Q-011) |
| 0.5 | 2026-11-02 | Assistant, for the owner | Project updated to solo owner: removed the partner; updated C7 (owner approves alone); closed Q-010; updated A3, A4, A5, and §7 |
| 1.0 | 2026-11-02 | Assistant, for the owner | Approved by the owner (Gate 1 passed) |
| 1.1 | 2026-11-02 | Assistant, for the owner | Q-011 closed: ad-revenue tier confirmed for AC1 |
| 1.2 | 2026-11-02 | Assistant, for the owner | Explicit candidate strategy comparison added in §2.1 and §4 (Strategy 1: Original Remake Asset vs Strategy 2: Direct Re-up Churn & Burn) per owner review to evaluate with market data in Discover |

**How to read this document.** Every statement is a **Fact** (with its source), an **Assumption** (with how it will be checked) or an **Open question** (with who answers). A `TODO` with no phase is decided now, in Clarify, by the owner. A `TODO → Discover phase`, `→ De-risk phase` or `→ Plan phase` is answered later, in that phase. Targets marked *e.g.* are examples until the owner confirms them. **The owner** means GitHub `anhembedded` ([Stakeholders](../../Stakeholders.md)). A fact cites its source by ID (SRC-n) from the [source register](../../../README.md#7-source-register); every assumption is also listed in the [assumption log](../../../README.md#6-assumption-log).

---

## 1. Problem

### 1.1 Background
The owner wants to start a new YouTube channel to earn money (Fact, SRC-1: "Start from zero", amended 2026-11-02: solo project, partner removed). The content is stories found on Chinese social media, remade in the owner's own words and voiced by an AI voice (Fact, SRC-1). The owner does not read Chinese, so every story is read through translation (Fact, SRC-1: "No, translation needed"). This repository manages the project: plans, decisions, research and tracking. It holds no videos (Fact, SRC-1). How the work is organised is set out in [PRO-001](../../../../Tasks/proposal/PRO-001.md).

### 1.2 Pains
| ID | Pain | Evidence |
| :--- | :--- | :--- |
| P1 | The owner has no income from YouTube and wants one. | Fact, SRC-1 |
| P2 | The owner has not decided the story genre, the language and audience, or the video format, so there is nothing concrete to produce yet. | Fact, SRC-1: "Not decided" to each |
| P3 | The owner does not yet know how a channel grows on YouTube: which signals make YouTube recommend a video, and what makes a video succeed. | Fact, SRC-2 |

## 2. Objectives

### 2.1 Requirement versus solution
The overarching requirement is **a monetized YouTube channel leveraging stories from Chinese social media to generate ongoing income for the owner (Fact, SRC-1)**.

To fulfill this requirement, two candidate strategic models exist:
- **Strategy 1: Original Remake Asset (Original Script & AI Voiceover)**
  - *Mechanism:* Source stories serve as story ideas only. The script is 100% original, voiced by an AI narrator, and accompanied by newly generated visual assets without reusing source video footage (Constraint C1).
  - *Goal:* Build an enduring digital asset in full compliance with YouTube Partner Program rules (C5) and safe from account suspension.
- **Strategy 2: Disposable Churn & Burn (Douyin/Kuaishou Re-up & Fast Dubbing)**
  - *Mechanism:* Download viral Chinese clips, apply mirror/speed/re-color filters, overlay localized AI/manual dubbing, upload at high frequency to harvest AdSense payouts before automated strikes/bans hit, and recycle accounts.
  - *Goal:* Short-term cash extraction before channel termination.
  - *Scope & evaluation status:* Strategy 2 is excluded from active execution by Constraint C1 ("Remake, never copy") and YouTube's monetization rules (C5 b, c). However, to prevent dogmatic assumptions and verify real-world financial viability (e.g. claims of rapid 200 million VND earnings by Month 3), Strategy 2 is carried into Discover for rigorous data-backed evaluation against YouTube payout policies, survival rates, and capital requirements (Discover §5).

### 2.2 Objectives
| ID | Objective (outcome) | Measure and target | Addresses |
| :--- | :--- | :--- | :--- |
| O1 | The channel is monetized. | Monetization status. Target: accepted into the YouTube Partner Program with ad revenue (Fact, SRC-1: "Monetized + repeatable", confirmed Q-011). By when: `TODO` — the owner (Q-008). | P1, P3 |
| O2 | Videos are produced by a repeatable workflow that fits the owner's time and budget. | Hours and cost per video. Target: within C2 and C3; real values `TODO → De-risk phase` (pilot video). | P1 |
| O3 | Genre, language, format and tools are chosen on evidence, not guessed. | Number of the grey areas G1–G4 settled by an accepted decision record. Target: 4 of 4 before production starts. | P2 |

Income after monetization is tracked during ongoing operation; it is not a target of this project (Fact, SRC-1).

## 3. Deliverables
| ID | Deliverable | Objective |
| :--- | :--- | :--- |
| DL1 | A new YouTube channel, set up and publishing, accepted into the Partner Program. | O1 |
| DL2 | A written production workflow (story → translation → script → voice → visuals → edit → upload) with a checklist per video. | O2 |
| DL3 | Decision records for genre, language and audience, format, and tools. | O3 |

## 4. Scope and grey areas
**In scope:**
- Choosing the channel's genre, language, audience, format and tools, on evidence.
- Benchmarking candidate models (Strategy 1 Remake vs Strategy 2 Churn & Burn) against live market data in Discover.
- Creating the new channel and the production workflow.
- Producing and publishing videos until the channel is accepted into the Partner Program.
- Managing the project in this repository.

**Out of scope:**
- Re-uploading, translating or lightly editing someone else's video (C1; Strategy 2 execution).
- Storing videos, audio or project files of the videos in this repository (C6); they live in the owner's own storage.
- Growing the income after monetization. That is ongoing operation, which starts when this project ends.

| ID | Grey area (open choice) | Candidates | Settled by |
| :--- | :--- | :--- | :--- |
| G1 | Story genre | e.g. folk tales and history, family drama, horror and mystery, romance and fantasy | `TODO → Discover phase, then De-risk phase` |
| G2 | Video language and target audience | e.g. English, Vietnamese, Chinese, several | `TODO → Discover phase` |
| G3 | Video format | Long videos, Shorts, or both | `TODO → Discover phase, then De-risk phase` |
| G4 | Tools for translation, script, voice, visuals and editing | To be listed in Discover | `TODO → Discover phase, then De-risk phase` |
| G5 | Source platforms for stories | e.g. Douyin, Bilibili, Kuaishou, Xiaohongshu, Weibo | `TODO → Discover phase` |
| G6 | Income streams | Ads (Partner Program), sponsorship, affiliate links, other platforms | `TODO → Discover phase` |
| G7 | How the channel grows: the signals YouTube uses to recommend videos, and which of them limits this channel | A growth model (impressions → click-through rate → watch time and retention → recommendations → subscribers and watch hours), each link a hypothesis checked against YouTube's published guidance, then measured on the channel's own videos. YouTube names viewing behaviour, likes, dislikes, subscriptions and satisfaction-survey feedback, and weighs a channel's standing and quality; it publishes no weights and does not mention click-through rate (Fact, SRC-7) | `TODO → Discover phase, then De-risk phase` |

## 5. Constraints and assumptions

### 5.1 Constraints
| ID | Constraint | Source | Affects |
| :--- | :--- | :--- | :--- |
| C1 | **Remake, never copy.** A source story is used only as an idea. The script is original, the voice is an AI voice, and the source's footage, images, voice, music and text are not reused. The source of every story is recorded. | Fact, SRC-1 (answer "(c)") | O2, DL2, G5, A1, A2, R-1, R-2, Q-009 |
| C2 | Budget per month for tools: not set. The owner sets it; until then no money is spent (C7). | SRC-1: "Not decided yet" (Q-002). Owner to decide, at the latest at the Plan gate. | O2, G4, R-4 |
| C3 | The owner's time per week: not set. The pilot video measures the real hours per video. | SRC-1: "Not decision" (Q-003). Owner to decide, at the latest at the Plan gate. | O2, A3, R-3 |
| C4 | Deadline for the project: none yet. Every gate has its own time-box or stop rule instead ([Approach §5](../Approach.md#5-gates-and-exit-criteria)). | SRC-1: "Not decided yet" (Q-008). Owner to decide, at the latest at the Plan gate. | O1, AC1 |
| C5 | YouTube's rules for monetization: the thresholds a new channel must reach, reused content, inauthentic content, and disclosure of AI-made content. Details below the table. | Fact, SRC-3 to SRC-6, checked 2026-10-30 | O1, DL1, A1, A5, R-1, R-6, R-7, Q-005, Q-009, Q-011 |
| C6 | This repository holds project management only; no videos. | Fact, SRC-1 | DL2 |
| C7 | **The owner approves.** The owner approves every gate and every decision that spends money, creates an account, publishes, uses someone else's material, or changes scope, acceptance, budget or deadline. | Fact, SRC-1, amended 2026-11-02: solo project | §7, AC1, C2 |

**C5 in detail** (YouTube's official pages, all checked 2026-10-30; re-checked at every gate because the rules change):
- **a. Thresholds.** Ad revenue today needs 1,000 subscribers plus 4,000 qualified watch hours in 12 months or 10 million qualified Shorts views in 90 days (Fact, SRC-3). For channels applying for the first time from 2027-02-01, the bar is 8,000 qualified watch hours in 365 days or 20 million qualified Shorts views in 90 days; channels already in the program keep their status (Fact, SRC-4). A lower tier of 500 subscribers, 3 public uploads in 90 days and 3,000 watch hours (or 3 million Shorts views) unlocks fan funding and shopping but no ad revenue, in some countries (Fact, SRC-9). Meeting a threshold does not guarantee acceptance; review takes about a month (Fact, SRC-3).
- **b. Reused content.** Not monetized: content repurposed from YouTube or another source without significant original commentary or change, including *"content that exclusively features readings of other materials you did not originally create"* and *"short videos you compiled from other social media websites"*; this applies *"even if you have permission from the original creator"* (Fact, SRC-5). This bears directly on how far a remake must depart from its source story (A1, R-1).
- **c. Inauthentic content** (renamed from "repetitious content" on 2025-07-15). Not monetized: repetitive or mass-produced content, including *"AI-generated content made with generic or unoriginal templates giving the impression of mass production"* (Fact, SRC-5).
- **d. AI disclosure.** Realistic AI-made content must be disclosed at upload; non-realistic content (animation, fantasy) and AI help with scripts, titles or thumbnails need no disclosure; repeated failure to disclose can bring removal or suspension from the program (Fact, SRC-6). Whether an AI narration voice must be disclosed is not stated (Open question, Q-009).

### 5.2 Assumptions
| ID | Assumption | How it is verified | Status |
| :--- | :--- | :--- | :--- |
| A1 | Videos of remade stories with an original script and an AI voice are not judged as "readings of other materials" or as mass-produced template content (C5 b, c), and can be accepted for monetization. | The policy text is known (SRC-5). Discover: how channels of this kind are judged in practice. De-risk and production: the outcome of a real review. | Open |
| A2 | Using a story as an idea only, and remaking it under C1, does not lead to copyright claims. | Partly supported: ideas are not protected by copyright (SRC-8); credit or permission guarantee nothing (SRC-5, SRC-8). Discover: how close a retelling may follow a story. Later: claims received. | Open |
| A3 | One video can be produced within the owner's weekly time (C3). | De-risk: a pilot video, with hours and cost recorded. | Open |
| A4 | Machine translation keeps enough of a Chinese story's meaning to remake it well, since the owner does not read Chinese. | Discover: compare translation tools on sample stories. De-risk: the pilot video's story checked for meaning. | Open |
| A5 | A new channel can reach the ad-revenue threshold for new applicants (C5 a: 1,000 subscribers and 8,000 watch hours in 365 days, or 20 million Shorts views in 90 days) with the owner's time and the chosen format. | Thresholds known (SRC-3, SRC-4). De-risk: the pilot's numbers. Production: the channel's real growth. | Open |

## 6. Acceptance

### 6.1 Acceptance criteria
The project is done when AC1, AC3 and AC4 are met (Fact, SRC-1: "Monetized + repeatable").

| ID | Criterion | Metric | Target | How measured |
| :--- | :--- | :--- | :--- | :--- |
| AC1 | The channel is monetized. | Partner Program status | Accepted with ad revenue (1,000 sub + 8,000 watch hours or 20M Shorts views; confirmed Q-011). By when: `TODO` — the owner (Q-008) | YouTube Studio |
| AC2 | *Withdrawn in v0.2:* an income target. Income is tracked during ongoing operation instead (§2.2). | — | — | — |
| AC3 | Videos can be produced end to end with a written, repeatable workflow, within the limits. | Hours and cost per video; the workflow and checklist exist (DL2) | Within C2 and C3 | The production log of the pilot video and later videos |
| AC4 | The channel's main choices are made on evidence. | G1–G4 settled by accepted decision records | 4 of 4 | Decision log in the [index](../../../README.md#4-decision-log) |

**Trace.** P1, P3 → O1 → DL1 → AC1. P1 → O2 → DL2 → AC3. P2 → O3 → DL3 → AC4.

## 7. Approval
Approval of the scope and constraints, to proceed to Discover. It is not a choice of genre, language, format or tool. The owner approves (C7).

| Name | Role | Decision | Date |
| :--- | :--- | :--- | :--- |
| The owner (GitHub `anhembedded`) | Owner | Approved | 2026-11-02 |

**Next:** after the owner's approval, Discover (Gate 2) researches G1–G7, C5, A1, A2, A4 and A5. It is planned as the next task of [EPIC-001](../../../../Tasks/epics/EPIC-001_project-start/README.md).
