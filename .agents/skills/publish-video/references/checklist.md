# Checklist of publish-video — Audience Research & Packaging revision (2026-12-21)

`prepublish.py` runs PP-1 to PP-18 (file, version lock, placeholders, lengths, links, state). The PM checks below are human/editorial checks, not a claim that the automated validator measures market demand or creative merit. Preserve all IDs; PM-15a–15f are subchecks of existing PM-15, not a separate formal gate. Apply Constitution and existing decisions; if they conflict, surface the conflict to Owner.

## 1. Read before the owner uploads (PM)

| ID | Check | Where the rule lives |
| :--- | :--- | :--- |
| PM-1 | Disclosure answer per platform matches the niche's decision and applicable current requirements (description, AI label, altered content). Read the actual decision; do not copy another niche. | D-018, D-031, D-045, Q-017; Channel/Platform-Settings.md (CH-5) |
| PM-2 | **Factual & spatial integrity:** Every factual claim, noun, number and physical relationship in title, cover, description and pinned comment matches the script/source dossier and asset register. No noun inflation, impossible causality or misleading composite context. | 02_SOURCE_DOSSIER.md / S2_facts-and-script.md; [packaging-and-hooks.md](packaging-and-hooks.md) |
| PM-3 | **Audience-first copy:** Title uses evidence-informed audience vocabulary and communicates the reason to watch; no default internal working title unless independently justified. Natural target-language copy; no formulaic AI phrasing or unverified Every/All/NO AI/real footage claims. Mobile length preferences ≤55 Shorts / &lt;60 long are design targets; justify exceptions, check previews. Caption line 1 leads with the promise. | AX-1, AX-7, SRC-204, D-029, D-233; reference §1 |
| PM-4 | Description leads with specific viewer benefit before transparency/credits; language is natural, not keyword stuffing. Credit and direct object/research links are correct; open to verify the destination, not just HTTP status. Sources listed. | D-033 (CH-9), D-233, AX-8 |
| PM-5 | Pinned comment is a natural human observation/question/learning prompt; invites meaningful conversation, not engagement bait or a raw claim ledger. Include required readable sources/corrections; preserve approved CTA. | Editorial-and-Trust.md, D-233, AX-9, AX-8 |
| PM-6 | Settings match platform sheet: audience classification per active platform sheet (original not-made-for-kids decision preserved unless Owner changes it), paid promotion unticked per decision, altered-content answer, language, category, comments and subtitles. Do not blindly copy another channel; unresolved settings go to Owner. | Channel/Platform-Settings.md, SRC-162, SRC-207, SRC-192 |
| PM-7 | Private upload; Owner checks on phone (picture, audio, captions, text/overlay) before Public. Owner alone uploads and publishes. | Constitution Tier C; Editor-Brief §8 |
| PM-8 | Time slot and weekday match the series; note Vietnam time. | D-038, Validation-Strategy §3 |
| PM-9 | List material differences from preceding video as confounders; isolate variables if testing one variable. Combined title/thumbnail experiment allowed where chosen, but cannot attribute effects separately. Sequential metadata edits never randomized A/B. | Validation-Strategy §3, invariant 7, D-233 |
| PM-10 | Only active approved platforms; no new platform/account without Owner. | D-046, Validation-Strategy, Tier C |
| PM-11 | No personal data or secrets in any file or public link. | Document rules 16 |
| PM-12 | Public description and required pinned facts/source lines cite verified references naturally; zero internal IDs (SRC/F/H/VD etc.) in copy-paste blocks. Keep internal traceability above code fences. Include the required line stating what is not known; keep it accurate and natural. Links stay in description; Owner posts. | D-053, AX-8, CH-9; reference |
| PM-13 | Owner reviews Studio copyright/restriction results after Private upload and before phone check and Public. Any claim means hold publication and promotion until settled per existing policy. Public-domain material can receive Content ID claims (video 06 long EN, 2026-11-18: Youku visual claim on a Met 1698 scroll, globally blocked). | Results.md §4; SRC-430 |
| PM-14 | Paid promotion is Owner spending decision only after claim check, accepted cut and approved budget. Log separately from organic first-read data. | Constitution Tier C; invariant 7; Docs/README.md Q-002 |
| PM-15 | **Audience Research & Positioning:** All six subchecks below documented before packaging recommendation. Research may be LIMITED, with explicitly provisional owner-reviewed hypothesis, never fake evidence/PASS. | Constitution invariant 5; D-233; SKILL.md steps 1a–2a; reference §1a–1b |
| PM-16 | **Thumbnail deliverables & visual QA:** three distinct 16:9 variants ≥1280×720 (1920×1080 target), default thumbnail_16x9.jpg; or 1080×1920 cover_9x16.jpg for Shorts. Actual files in photo-set/ and publish/ per repo. Phone and full-size preview: accurate subjects/components and visual provenance, no invented signage/serials, overlay clearance, focal hierarchy and legibility, approved niche identity, honest provenance label where required, correct altered-content setting. No forced frames, stamps, text or palette. Verify actual platform cover support; native YouTube title/thumbnail A/B is for eligible long-form, not Shorts. | D-133, D-234; SKILL.md step 2b; image-generation.md; reference §3–4 |
| PM-17 | **Vietnamese keyboard-native:** write natural digits/units (19 cm, 1916), not TTS number spellings; follow governing anti-calque rules; conversational comment rather than symmetric AI survey template. Do not erase useful cultural wording or channel voice. | Reference Vietnamese Surface Register |

### PM-15 research + creative review subchecks

| Subcheck | PASS evidence / review question |
| --- | --- |
| PM-15a — Independent audience need | Research precedes public draft. Define core, adjacent and newcomer audiences; independent plain-language, named, question-led, local and adjacent query families; observational wording from actual signals. The working title is not the sole seed. |
| PM-15b — Evidence quality | Internal evidence register includes original observation, URL/source/date/market, evidence classification and limitations. First-party data if available; otherwise public proxies. No competitor title treated as search demand; no invented volume/CTR, or public views used as causal proof. Report inaccessible sources. |
| PM-15c — Competition and own learning | 6–8 relevant comparables when available (direct, adjacent, recent/comparable ordinary examples), actual URLs, date, visible views, age/format/visual promise and limitations; own prior packaging and results or stated unavailability. No cherry-picking only viral winners; low competition does not equal high demand. |
| PM-15d — Decision | Ranked audience opportunity matrix, source-to-choice links and discarded alternatives. Primary/secondary surface, real viewer question, appeal and locked cut payoff. RESEARCH LIMITED if inadequate data; Owner may authorize a provisional test, not a measured finding. |
| PM-15e — Creative packaging | Distinct, clear promise pairs (2–3 angles for long; appropriate Shorts cover/opening). Cold viewer phone-scale check: what is it, why care, what will I receive? Verify actual opening (0–30s long / 0–3s short as review windows) and payoff; no forced hook, scope inflation, needless duplicated text or visual template. Do not alter accepted cut/CTA without new approval/review. |
| PM-15f — Test design | Default and reason; eligibility checked; native title-only, thumbnail-only or combined experiment with appropriate fixed variable. If combined, no individual causal attribution. If unavailable, explicitly provisional/sequential. Record what metric and when to assess; small sample/inconclusive stays PENDING. |

Review conclusion: readiness PASS / REVISE / FAIL per existing gates; report separately research confidence, unmeasured hypotheses and creative recommendation. No fabricated market scores or guarantee of CTR/virality. Retain Owner HG-3 and cut hash lock. Existing PP automated checks remain indispensable but cannot replace PM-15.

## 1b. When Studio shows a copyright claim

1. Record at once: screenshot to Docs/Evidence/ (redact private data), SRC row, Results.md §4 (claimant, claimed video, minutes in our video, impact). Map minutes to scenes.
2. Inspect the claimed material and rights evidence. If only a documented public-domain museum picture plus our own text/map/voice, a public-domain dispute may be appropriate; confirm the asset-specific evidence and applicable rights before suggesting it. If other material is claimed (music, another image), identify the source, license and resolution options; rebuild if removal is necessary.
3. Owner chooses dispute, escalation or removal/rebuild after reading current Studio/YouTube guidance and understanding the effects/risks; verify current process and deadlines before any recommendation. Never tick legal statements or file a dispute/appeal on Owner's behalf. Trimming may break a sentence or approved cut: rebuild and obtain fresh review/hash rather than trim blindly.
4. Until resolved, keep Private, no promotion, note hold and result/date in Pack and Results.md §4.

## 2. Record after the owner posts

Capture per platform from Owner's message/screenshot; never write a post as done from assistant belief.

| Item | Goes to |
| --- | --- |
| Public link (no private data), post time in Vietnam time, cut version/hash | Results.md “Đăng” row and §4; Publish-Pack.md status and final/ link |
| Actual minutes the Owner spent posting (KPI-7), never estimate | Results.md §1 |
| Screenshots of filled fields and initial platform checks (copyright, restrictions, age) | Docs/Evidence/, Sources.md (redact private data) |
| Warnings/restrictions | Results.md §4 and risk register when relevant |
| Exact published title, thumbnail/default asset, description, pinned comment, platform settings, experiment mode/variants, start/end and any modifications | Publish-Pack.md and Results.md; preserve the research/hypothesis record |
| First formal read 7 days after posting, same hour; optional lightweight 24–48h observation if available | Task Resume, read-channel-results skill |

## 3. Changes after posting / learning loop

Fact fixes allowed and logged with time in Results.md §4. A change of style in first seven days is a confounder: avoid or log; changing the title/thumbnail during a native experiment may stop the test, so do not interfere unless necessary and approved. Record the mode and actual test results; use watch-time-based native result where available, not raw CTR alone. For organic diagnosis separate Search, Browse/Suggested and Shorts/Reels; compare impressions, CTR where available, search terms/suggesting videos, intro/retention, engaged views/stayed-to-watch/funnel where actually measured, age and sample size. Do not infer success or failure from a tiny sample. Feed confirmed observations and unresolved hypotheses into future editorial/packaging planning. Keep approved creative identity, CTA and pacing; route any required cut change to Owner and review-video.
