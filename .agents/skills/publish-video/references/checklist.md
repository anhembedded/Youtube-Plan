# Checklist of publish-video

`prepublish.py` runs the rows PP-1 to PP-13 (file, version lock, placeholders, lengths, links, state). The rows below are read by a person; each cites where the rule lives, none repeats it.

## 1. Read before the owner uploads (PM)
| ID | Check | Where the rule lives |
| :--- | :--- | :--- |
| PM-1 | The disclosure answer of each platform equals the niche's decision (description line, AI label, "altered content" box). Different niches differ: read the decision, never copy another niche's | `D-018`, `D-031`, `D-045`, Q-017; `Channel/Platform-Settings.md` (`CH-5`) |
| PM-2 | Every fact in the title, description and pinned comment (date, place, museum, accession number, names) equals the script's `F-n` and the asset register | the video's `S2_facts-and-script.md` §3 and §7 |
| PM-3 | The title carries its core idea in the first 50 to 60 characters; the caption's first line fits before "more"; nothing promises what the video does not show | `AX-1`, `AX-7`, `SRC-204`, `D-029` **Checked 2026-11-18 on 183 older videos of seven art and history channels** (views divided by each channel's median): a question mark, a digit or the title length (≤ 40, 41 to 60, > 60 characters) showed no clear difference in views (p from 0.19 to 0.75), so blog advice on those is unproven; every one of the 24 top videos looked at names a concrete subject (person, work or event) in the title, and several print the title words large on the thumbnail. A new channel with no subscribers may depend more on search, so title and subject words are read again from the channel's own numbers after 7 days (`Owner-Review/VP-010_genre-check_top-videos-2026-11-18.jpg`) |
| PM-4 | The description opens with the transparency block; credit lines and the direct object link are right (open the link, expect HTTP 200); sources listed | `D-033` (`CH-9`), `AX-8` |
| PM-5 | The pinned comment has one viewer question (`AX-9`) and a source and correction line (`AX-8`) | `Editorial-and-Trust.md` |
| PM-6 | Every setting equals the platform sheet: not made for kids, paid promotion unticked, altered content as decided, language, category, comments, subtitles uploaded | `Channel/Platform-Settings.md`, `SRC-162`, `SRC-207`, `SRC-192` |
| PM-7 | Visibility: upload Private, check on a phone (picture, sound, subtitles, text not under the app overlay), then Public; only the owner makes it Public | Constitution Tier C; Editor-Brief §8 |
| PM-8 | The time slot and weekday match the series; the time is noted in Vietnam time | `D-038`, Validation-Strategy §3 |
| PM-9 | Anything that differs from the previous video (title style, caption style, length, cover, hook type) is listed as a confounder, one change at a time | Validation-Strategy §3, invariant 7 |
| PM-10 | Only the platforms of the current strategy; no new platform or account without the owner | `D-046`, Validation-Strategy, Tier C |
| PM-11 | No personal data, no secrets in any file (no account e-mail, no token in a link) | document rules 16 |
| PM-12 | The facts comment (paragraph 2 of each pinned comment) says only what the voice-over says and what the sources say; one line states what is not known; no internal IDs; links stay in the description; the owner posts it; a later fact fix edits the comment and is logged | `D-053`, `AX-8`, `CH-9`; the Pack's section 0 |

| PM-13 | After the Private upload, the owner reads the Studio check result (copyright, restrictions) **before** the phone check and before Public. A Content ID claim on a public-domain artwork is possible (video 06 long EN, 2026-11-18: Youku visual claim on a Met 1698 scroll, video blocked globally): a claim means the video is not made Public and nothing is promoted until it is settled | `Results.md` §4 of the video; `SRC-430` (YouTube Help, "Dispute a copyright claim", read 2026-11-18) |
| PM-14 | Paid promotion of a video is an owner spending decision: never before the claim check, the accepted final cut and a budget decision; paid views are logged apart so the first read of the video is not mixed with them | Constitution Tier C; invariant 7; `Docs/README.md` Q-002 |
| PM-15 | **Live YouTube benchmark & prior episode reference:** Title candidates and Thumbnail concepts cite real published YouTube videos in the same topic/niche inspected live (`browser` / search) AND inspect prior channel episode thumbnails (`Videos/<prev>/photo-set/`) rather than relying on generic assumptions | Constitution invariant 5; `publish-video/SKILL.md` §2 step 1a |
| PM-16 | **Three-slot Thumbnail deliverables:** For YouTube 16:9 releases, 3 distinct `1920x1080` English/target-language thumbnails for YouTube *Test & Compare* (plus default `thumbnail_16x9.jpg`; or `cover_9x16.jpg` for Shorts) are actually rendered in `photo-set/` and `publish/`, visually inspected for mobile readability & bottom-right timestamp clearance, using only cleared archival assets and channel typography | `D-133`; `publish-video/SKILL.md` §2 step 2a; `Thumbnail-and-Hooks-Guide.md` |

## 1b. When Studio shows a copyright claim
1. Record it at once: screenshot to `Docs/Evidence/`, a `SRC` row, `Results.md` §4 (claimant, claimed video, minutes found in our video, impact). Map the minutes to scenes of the cut.
2. Look at what is in those minutes. Only the museum's public-domain picture plus our own text, map and voice: a dispute with the reason **Public domain** and the museum record (`isPublicDomain` in `evidence/`) is possible. Anything else claimed (music, another picture): edit it out and rebuild.
3. The owner chooses: **Dispute** (claimant has 30 days; a rejected dispute alone gives no strike, but the claimant may send a removal request at any time, and a valid one removes the video and gives a copyright strike), **Escalate to Appeal** (7 days; a rejected appeal may give a strike: do not choose it without the owner), **Trim out segment** (cuts picture and voice of the segment; breaks a sentence if it falls inside the narration: rebuild the cut instead). The owner signs the dispute with their own legal name; the assistant never ticks the statements.
4. Until the claim is released: the video stays Private, no promotion, the Pack says so. Record the result with its date in `Results.md` §4.

## 2. Record after the owner posts
Capture, per platform, from the owner's message or screenshot; never write a post as done from the assistant's own belief.
| Item | Goes to |
| :--- | :--- |
| Public link (no private data), post time in Vietnam time, cut version and its sha256 | `Results.md` "Đăng" row and §4; `Publish-Pack.md` "Trạng thái đăng" and its `final/` link |
| Minutes the owner spent posting (KPI-7); never an estimate | `Results.md` §1 |
| Screenshot of the filled fields and of the platform's first checks (copyright, restrictions, age) | `Docs/Evidence/`, a row in the niche or video `Sources.md` |
| Any warning or restriction the platform shows | `Results.md` §4 and, if it touches a risk, the risk register |
| The first read date: 7 days after the post, same hour | the task's `## Resume`; the read follows `.agents/skills/read-channel-results/SKILL.md` |

## 3. Changes after posting
A fix of a fact (a date, a name) is allowed and logged with its time in `Results.md` §4. A change of style (title, caption, cover) in the first 7 days is a confounder: avoid it, or log it and treat that video's numbers as changed.
