---
description: The format of a video script (Docs/Niches/<niche>/Videos/<topic>-<year>/S{n}_<slug>.md), shared by every channel and niche, written after the brief (pilot-brief.md) and checked against it. Holds everything the producer, the AI voice tool and the editor need, so nothing is left to memory. Written as sections and sub-sections with labelled bullets, never as tables, so the owner can read and edit it line by line. Copy it, fill every brace, delete this front matter and instructional comments. A section that does not apply says so with the reason; it is never deleted silently.
---

<!-- Format rules (every channel):
1. No tables in the script. A list of items is a sub-heading per item (`### ID — name`) with one bullet per field (`- **Label:** value`). A long value stays on one bullet; a continuation line may follow it.
2. Keep the section numbers and the labels below: the video toolkit reads section 2 (scenes `### SC-n`, bullet `**Lời đọc:**` or `**Voice-over:**`, which carries the spoken words and the pause marks `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]`) and section 7 (assets `### VA-nn`, bullets `**Tệp:**` or `**File:**`, `**Nguồn:**` or `**Source:**`, `**Giấy phép:**` or `**Licence:**`), and the pre-publish check reads the `**Dữ kiện:**` bullet of each scene. A script of the older kind, with a table in section 2 and 7, is still read.
3. The header is a list of bullets (`- **Version:** …`), not a table. -->

# S-{n} — {video title, short}: script ({niche ID})

- **Version:** {0.1} ({YYYY-MM-DD})
- **Status:** {Draft / reviewed / owner approved}
- **Tests:** {A and R IDs this video tests}
- **Brief:** {link to Pilot-Brief.md in the same folder}
- **Next step:** {owner approval; voice and edit (S-n)}

<!-- Subject identification: the image of the object, place or person the video is about, with its record ID and licence, so the producer cannot use the wrong one. -->

## At a glance
### Logline
{one sentence: who or what, the turn, why it matters to the viewer}

### Story form
{one line, so the next video changes it}

### Sources
{SRC IDs}

### Length
{words, estimated seconds; measured value after the voice file}

### Brief status
{counts of Met, Partly, Not yet, Waiting}

## 1. Facts
<!-- One sub-heading per fact, F-n, in the script's language; quotes verbatim; a fact not used says why. -->
### F-1 — {short name}
- **Fact:** {…}
- **Source:** {SRC-n}

## 1b. Editorial interpretation (D-063)
<!-- Between the facts and the script. EI-3: only a conflict that exists in the sources; never invent two sides; if none, write "none: pure observation". -->
### EI-1 — Core discovery
What makes this object worth telling beyond date and material? {…}

### EI-2 — Central insight
What should the viewer understand differently afterwards? {…}

### EI-3 — Intellectual tension
Two reasonable readings that could start a discussion (historical; else modern; else none). {…}

### EI-4 — Evidence boundary
- **Can say:** {…}
- **Interpretation (label):** {…}
- **Must never claim:** {…}

### EI-5 — Audience participation
The question that makes a viewer want to share their own thought (`CH-12`, `D-062`). {…}

### EI-6 — Brand connection
Which principle of the Editorial Manifesto (`CH-13`) the video shows. {…}

## 2. Script (audio and video)
<!-- One sub-heading per segment SC-n (document rules 5), in order. The heading starts with the scene name and may carry the layer and the estimated seconds. Voice-over, picture and facts as bullets under it. Name every image, clip and text asset by its VA-n from section 7, never by file name; every scene cites at least one VA. Visual timeline check (CH-15, Visual-Effects-Checklist.md): designate active technical visual effects [`micro-push`]..[`two-layer-card`] in each scene; anti-freeze rule: no frame remains static >= 3s. The words in **Lời đọc** are the words the voice says: put in no stage direction, only the pause marks listed in the format rules. -->
### SC-1 · {0:00–0:05}
- **Lời đọc:** {the words the voice says}
- **Hình và chữ trên màn hình:** {asset IDs VA-n; [FX-xx]; shot; motion; exact on-screen words}
- **Dữ kiện:** {F-n}

## 3. Voice direction and pronunciation
- Tone, pace (the tool's speed setting), where to pause, words to stress.
- Pronunciation of every proper name and foreign word, in the form the chosen voice model accepts (its documentation is the source).

## 4. Input for the AI voice tool
<!-- The exact text to paste: voice-over with the tool's tags and pronunciation marks, plus model, voice and settings. Tags only from the allowed list; check with the repository's tag tool. Character count for the plan's credit limit. -->

## 5. On-screen text and captions
- Font (licence in §7), size, colours, position; captions burned in or not.
- Safe zone for each platform's interface; how it is checked (preview on the device).

## 6. Sound
- Music and effects: which, from where (licence in §7), or none and why. Target loudness.
<!-- For a script with a scene-by-scene sound plan: one sub-heading per scene (`### Cảnh 1`, not `### SC-1`) with bullets Nhạc, Tiếng, Chỗ lặng, Vai trò. -->

## 7. Asset register and rights
<!-- One sub-heading per asset with a permanent VA-n (document rules 5), `### VA-nn — what it is`; files as `images/…` or `clips/…` relative to the video folder, each file name starting with its ID (`VA-01_short-name.jpg`), so the guard can check they exist and match. Write `dropped` first in the heading text for an asset no longer used. A licence of `In-house` needs no file. Music not used, the editor's cut: notes under the list, not VA sub-headings. -->
### VA-01 — {image, clip, font, voice, quoted text}
- **Tệp:** `images/VA-01_{short-name}.jpg`
- **Nguồn:** {link or "made by the channel"}
- **Giấy phép:** {CC0, OFL, plan terms…}
- **Kiểm ngày:** {date}

## 8. Export and publishing
- Export: resolution, frame rate, codec, file name; one file for every platform, no watermark.
- Per platform: title, caption, hashtags, cover frame, AI disclosure answer, credit line.

## 9. Self-check against the brief and the platform rules
{Each PB, and the reused-content and inauthentic-content rules, with the evidence.}

## 10. Reviews and approval
### Round 1 — {independent review / owner}
- **Result:** {…}
- **Changed:** {…}
