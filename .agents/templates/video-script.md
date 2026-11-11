---
description: The format of a video script (Docs/Niches/<niche>/Videos/<topic>-<year>/S{n}_<slug>.md), written after the brief (pilot-brief.md) and checked against it. Holds everything the producer, the AI voice tool and the editor need, so nothing is left to memory. Copy it, fill every brace, delete this front matter and instructional comments. A section that does not apply says so with the reason; it is never deleted silently.
---

# S-{n} — {video title, short}: script ({niche ID})

| Field | Value |
| :--- | :--- |
| Version | {0.1} ({YYYY-MM-DD}) |
| Status | {Draft / reviewed / owner approved} |
| Tests | {A and R IDs this video tests} |
| Brief | {link to Pilot-Brief.md in the same folder} |
| Next step | {owner approval; voice and edit (S-n)} |

<!-- Subject identification: the image of the object, place or person the video is about, with its record ID and licence, so the producer cannot use the wrong one. -->

## At a glance
| | |
| :--- | :--- |
| Logline | {one sentence: who or what, the turn, why it matters to the viewer} |
| Story form | {one line, so the next video changes it} |
| Sources | {SRC IDs} |
| Length | {words, estimated seconds; measured value after the voice file} |
| Brief status | {counts of Met, Partly, Not yet, Waiting} |

## 1. Facts
<!-- One row per fact, F-n, in the script's language; quotes verbatim; a fact not used says why. -->
| ID | Fact | Source |
| :--- | :--- | :--- |
| F-1 | {…} | {SRC-n} |

## 1b. Editorial interpretation (D-063)
<!-- Between the facts and the script. EI-3: only a conflict that exists in the sources; never invent two sides; if none, write "none: pure observation". -->
| ID | Question | Answer (traced to F-n, or labelled interpretation) |
| :--- | :--- | :--- |
| EI-1 | Core discovery: what makes this object worth telling beyond date and material? | {…} |
| EI-2 | Central insight: what should the viewer understand differently afterwards? | {…} |
| EI-3 | Intellectual tension: two reasonable readings that could start a discussion (historical; else modern; else none) | {…} |
| EI-4 | Evidence boundary: can say / interpretation (label) / must never claim | {…} |
| EI-5 | Audience participation: the question that makes a viewer want to share their own thought (`CH-12`, `D-062`) | {…} |
| EI-6 | Brand connection: which principle of the Editorial Manifesto (`CH-13`) the video shows | {…} |

## 2. Script (audio and video)
<!-- One row per segment SC-n (document rules 5). Voice-over, picture and on-screen text side by side, so the editor reads one table. Name every image, clip and text asset by its VA-n from section 7, never by file name; every row cites at least one VA. Visual timeline check (CH-15, Visual-Effects-Checklist.md): designate active technical visual effects [FX-01]..[FX-10] in each scene; anti-freeze rule: no frame remains static >= 3s. -->
| ID | Seconds | Voice-over | Picture and on-screen text | F |
| :--- | :--- | :--- | :--- | :--- |
| SC-1 | {0–5} | {…} | {asset IDs VA-n; [FX-xx]; shot; motion; exact on-screen words} | {F-n} |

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

## 7. Asset register and rights
<!-- One row per asset with a permanent VA-n (document rules 5); files as `images/…` or `clips/…` relative to the video folder, each file name starting with its ID (`VA-01_short-name.jpg`), so the guard can check they exist and match. Music not used, the editor's cut: notes under the table, not VA rows. -->
| ID | Asset, file | Source | Licence | Checked |
| :--- | :--- | :--- | :--- | :--- |
| VA-01 | {image, clip, font, voice, quoted text}: `images/VA-01_{short-name}.jpg` | {link or "made by the channel"} | {CC0, OFL, plan terms…} | {date} |

## 8. Export and publishing
- Export: resolution, frame rate, codec, file name; one file for every platform, no watermark.
- Per platform: title, caption, hashtags, cover frame, AI disclosure answer, credit line.

## 9. Self-check against the brief and the platform rules
{Each PB, and the reused-content and inauthentic-content rules, with the evidence.}

## 10. Reviews and approval
| Round | Who | Result | Changed |
| :--- | :--- | :--- | :--- |
| 1 | {independent review / owner} | {…} | {…} |
