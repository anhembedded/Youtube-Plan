# Checklist of publish-video

`prepublish.py` runs the rows PP-1 to PP-13 (file, version lock, placeholders, lengths, links, state). The rows below are read by a person; each cites where the rule lives, none repeats it.

## 1. Read before the owner uploads (PM)
| ID | Check | Where the rule lives |
| :--- | :--- | :--- |
| PM-1 | The disclosure answer of each platform equals the niche's decision (description line, AI label, "altered content" box). Different niches differ: read the decision, never copy another niche's | `D-018`, `D-031`, `D-045`, Q-017; `Channel/Platform-Settings.md` (`CH-5`) |
| PM-2 | Every fact in the title, description and pinned comment (date, place, museum, accession number, names) equals the script's `F-n` and the asset register | the video's `S2_facts-and-script.md` §3 and §7 |
| PM-3 | The title carries its core idea in the first 50 to 60 characters; the caption's first line fits before "more"; nothing promises what the video does not show | `AX-1`, `AX-7`, `SRC-204`, `D-029` |
| PM-4 | The description opens with the transparency block; credit lines and the direct object link are right (open the link, expect HTTP 200); sources listed | `D-033` (`CH-9`), `AX-8` |
| PM-5 | The pinned comment has one viewer question (`AX-9`) and a source and correction line (`AX-8`) | `Editorial-and-Trust.md` |
| PM-6 | Every setting equals the platform sheet: not made for kids, paid promotion unticked, altered content as decided, language, category, comments, subtitles uploaded | `Channel/Platform-Settings.md`, `SRC-162`, `SRC-207`, `SRC-192` |
| PM-7 | Visibility: upload Private, check on a phone (picture, sound, subtitles, text not under the app overlay), then Public; only the owner makes it Public | Constitution Tier C; Editor-Brief §8 |
| PM-8 | The time slot and weekday match the series; the time is noted in Vietnam time | `D-038`, Validation-Strategy §3 |
| PM-9 | Anything that differs from the previous video (title style, caption style, length, cover, hook type) is listed as a confounder, one change at a time | Validation-Strategy §3, invariant 7 |
| PM-10 | Only the platforms of the current strategy; no new platform or account without the owner | `D-046`, Validation-Strategy, Tier C |
| PM-11 | No personal data, no secrets in any file (no account e-mail, no token in a link) | document rules 16 |
| PM-12 | The facts comment (paragraph 2 of each pinned comment) says only what the voice-over says and what the sources say; one line states what is not known; no internal IDs; links stay in the description; the owner posts it; a later fact fix edits the comment and is logged | `D-053`, `AX-8`, `CH-9`; the Pack's section 0 |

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
