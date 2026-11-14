# Handover (written 2026-11-14)

For an assistant starting a new session on the owner's own PC. Overwrite this file at each handover. Where it disagrees with `CLAUDE.md`, the constitution or a decision record, those win.

## 0. Start here
1. `git pull origin main`. Read `CLAUDE.md`, then `Docs/README.md` §1, then the `## Resume` section of each task marked 🟡: `Tasks/epics/EPIC-009_vidkit-video-toolkit/incomplete/EPIC-009W_port-video-06-docs.md`, `Tasks/epics/EPIC-012_derisk-vietnam-war-vietnamese-eyes/incomplete/EPIC-012A_*.md` and `EPIC-012B_*.md`.
2. Reply in Vietnamese, conclusion first, say plainly what is verified and what is not. The owner is Nathan Tran, solo, lives in Vietnam, 14 hours a week.
3. Windows: run `vidkit <command>` (`vidkit.cmd`); Linux/macOS `./vidkit <command>`. Needs Python 3.12+, Pillow, ffmpeg on PATH. `vidkit video-next <video folder>` prints the stage and next step of a video. Windows is only partly verified (the owner ran the module tests once); CI has never run.

## 1. Rules that always apply
- Commit and push straight to `main`, then `git push origin main:claude/great-albattani-6cukhy`. No pull requests. End commit messages with `Co-Authored-By` and `Claude-Session` lines of the running session. GitHub can answer 503: retry with a pause.
- Before each commit: `python3 .github/scripts/status_page.py`, then `python3 .github/scripts/check_docs.py`; it must exit 0. It runs the vidkit tests (integration takes 100 to 220 s: wait, do not kill unless it hangs over five minutes).
- Project documents under `Docs/` and `Tasks/` hold no AI-process words (skill, invariant, tier, constitution...). Every statement is a Fact with an SRC id, an Assumption (A-n) or an Open question (Q-nnn). Moving to the next gate or using third-party material, spending money, creating a channel or account, publishing: only the owner decides, with his quote recorded (decision record D-nnn and `Docs/README.md` §3 for gates).
- No new third-party packages (D-067). Code in `tools/vidkit/` follows `.agents/rules/vidkit-code-rules.md` and `.agents/skills/develop-vidkit/SKILL.md`. Before handing a cut to the owner, look at frames (`vidkit video-frame`): passing rows prove numbers, not looks.
- Web tools: many sites refuse the page reader (403, 503, redirect loops: NSA, media.defense.gov, DocsTeach, Navy library, UNHCR, qdnd.vn). Record a page you could not read as "chưa đọc" in the sources; never answer from memory. The owner can download files with a browser: ask for the exact links and a folder (`Docs/Evidence/`, each file under 50 MiB).

## 2. State of the two workstreams
### A. vidkit and video 06 (AMN-8, "Objects of Asia")
- vidkit (ten modules, four test levels: unit 100, module 333, integration 36, regression 14, all green on Linux) can build a video from `scenes.json`; commands in `tools/vidkit/docs/USAGE.md`. Recent: `video-join-voice` (VK-54), music bed (VK-57, `inputs.music`), card roles (VK-56: title, strong, body, accent, `"---"`), word-highlight subtitles switched on, map policy per language (D-084: national borders only in the Vietnamese cut), `video-next` (VK-55).
- Video 06 Vietnamese cut (VP-004): built, review rows AU-4, TX-1, TX-2 wait for the owner's listen. English cut (VP-003): blocked by the owner's English voice for script 0.5.0 and a coast-only map image. The old tools (`render_lib.py`, `maps.py`, `examples/amn8-01..05`, `amn8-07`) stay until vidkit can draw maps (D-083 part C).
- Owner's list not yet done in `EPIC-009W` Resume: less intrusive cards (use `"y"` and `"size"`), the closing card in the CH-9 style, detail zoom at 0:26 and 1:21, ending sound SFX-07 level (measured quiet), more Shakyamuni images.

### B. AMN-13 "Vietnam War, Vietnamese Eyes" (own channel, D-089)
- Decisions: D-085 (AMN-11 paused), D-086 (AMN-12 Shorts only), D-087 (AMN-12 held, AMN-13 opened), D-088 (start with Shorts, long form is the main content), D-089 (own channel), D-090 (no UCI permission and no UCI material), D-091 (all topics open, neutral, sourced), D-092 (Gate 2 passed with conditions), D-093 (first topic: Gulf of Tonkin 1964), D-094 (story first, never a data lecture), D-096 (long video is landscape 1920x1080), D-095 (the story begins where the Vietnamese stood: PB-20; S-1 0.5 rewrites SC-1 and SC-2 around Colonel Bot's own account, awaiting the owner's listening test).
- Work files: `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/` (`Research/Discover.md`, `Research/S1_image-source-spike.md`, `Sources.md` with SRC-345 to SRC-378, `Videos/gulf-of-tonkin-1964/` with `Pilot-Brief.md` (owner approved, 0.2), `Facts.md` (F-01 to F-24) and `S1_gulf-of-tonkin-script.md` (draft 0.1: six scenes, about 6:48, three Shorts)).
- Open points, each with its next action:
  1. The owner listens to the script and answers PB-19: does it sound like a story or a history lecture? If a lecture, he says which scene; rewrite it. Decide the length: keep the tight 6 to 8 minutes, or add the owner's own interview with a Vietnamese Navy veteran (original material, with written consent).
  2. Facts still "Chờ" (`Facts.md`): F-14 rebuttal (Louis Giles, NSA), F-18, F-19, F-07 and F-08 details (US Navy records), F-22 (House and Senate vote counts). The script has a CHỜ block in SC-4 for the Giles sentence; do not release without it. The owner will save PDFs into `Docs/Evidence/`: Giles https://media.defense.gov/2021/Jun/29/2002751593/-1/-1/0/A_RESPONSE.PDF; NSA release page https://www.nsa.gov/Helpful-Links/NSA-FOIA/Declassification-Transparency-Initiatives/Historical-Releases/Gulf-of-Tonkin/; Navy Department Library pages under https://www.history.navy.mil/research/library/online-reading-room/title-list-alphabetically/t/tonkin-gulf-crisis/; https://vietnamwar50th.com/1945-1964_the_road_to_war/Operation-PIERCE-ARROW. For each file: add an SRC row in `Sources.md`, an evidence note, read it, update `Facts.md` and the script, run the guard.
  3. Rights: the owner opens catalog.archives.gov and reads "Use Restriction(s)" of the chosen NARA records (NAIDs in the S-1 file); no image or document is used before the owner approves it item by item (VA-02, VA-03 are placeholders). No UCI material, no copied text, images or audio from Vietnamese news sites: information from them is rewritten in own words with the source named (PB-5).
  4. After the facts are closed: the second pass on the script, the Vietnamese cut (`adapt-video-vietnamese` skill), the voice (AI voice needs the owner's approval of the tool and settings), `video-new` for the project, EPIC-012C (KPI thresholds for the owner), EPIC-012D (the pilot, measure hours: A28).
- Not done and not authorised: creating the channel or any account, publishing, spending, AI voice or image tools, any third-party material.

## 3. Other open threads
- Q-024 (owner): from 2027-02-01 a new channel needs 1,000 subscribers and 8,000 watch hours in 365 days (long form only counts) or 20 million Shorts views in 90 days (SRC-340). It touches AC1 of the whole project; AMN-13 already chose the long-form route.
- AMN-12 (Vietnamese viral news in English, Shorts only): held at Discover; the Discover recommends not entering De-risk as defined. AMN-11: paused with EPIC-008. AMN-9: not started.
- Independent review of Discover outputs is paused (D-041); say so in reports.

## 4. Habits that avoided mistakes in this project
- Read the primary page first; quote little; cite the page and the date.
- Show the owner conflicts between sources as they are; do not choose one silently (casualty counts, names, aircraft claims differ).
- Tell it from where the Vietnamese stood (D-095, PB-20): American-side scenes at most about a third of the narration and linked back to Vietnam; attribute once per scene; no invented thoughts or dialogue.
- Keep numbers out of the narration (D-094); keep sources behind it (fact table, description, pinned comment, end card).
- Ask the owner only for decisions that are his (Tier C); take the rest and say what you decided.
