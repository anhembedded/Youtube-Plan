# Handover (written 2026-11-16)

For an assistant starting a new session on the owner's own PC. Overwrite this file at each handover. Where it disagrees with `CLAUDE.md`, the constitution or a decision record, those win.

## 0. Start here
1. `git pull origin main`. Read `CLAUDE.md`, then `Docs/README.md` §1, then the `## Resume` section of each task marked 🟡 (`Tasks/epics/EPIC-013_vidkit-niche-visual-identity/incomplete/EPIC-013G_pack-values-and-trial.md`, `EPIC-013H_*.md`, and any EPIC-012 or EPIC-014 task still open).
2. Reply in Vietnamese, conclusion first, say plainly what is verified and what is not. The owner is Nathan Tran, solo, lives in Vietnam, 14 hours a week. He talks in short chat lines; read them for intent ("fix luôn" means do it, "cho tui xem" means show first).
3. Windows: `vidkit <command>` (`vidkit.cmd`); Linux/macOS `./vidkit <command>`. Needs Python 3.12+, Pillow, ffmpeg on PATH. `vidkit video-next <video folder>` prints the stage and next step. A cloud session cannot see files that exist only on the owner's PC: ask him to commit and push, then pull.

## 1. Rules that always apply
- Commit and push straight to `main`, then `git push -f origin HEAD:claude/great-albattani-6cukhy` if a mirror branch is named for the session. No pull requests. End commit messages with the `Co-Authored-By` and `Claude-Session` lines of the running session. Run `git pull --rebase origin main` before pushing: other sessions push to the same branch (decision numbers D-nnn and VP-nnn can collide).
- Before each commit: `python3 .github/scripts/status_page.py`, then `python3 .github/scripts/check_docs.py` (locally it auto-skips `run_tests.py` when `tools/vidkit/` has no git diff; pass `--diff` to check only changed Markdown files in ~0.5s, `--skip-tests` to skip tests across all docs, or `--full` / `CI=true` to force all four vidkit test levels; integration takes 90 to 230 s, `VIDKIT_SKIP_MEDIA=1` skips it and must be stated). Project documents under `Docs/` and `Tasks/` hold no AI-process words (skill, invariant, tier, constitution...).
- Every statement is a Fact with an SRC id, an Assumption (A-n) or an Open question (Q-nnn). Only the owner decides: the next gate, third-party material, money, accounts, publishing; record his words in a decision record `D-nnn` and the index.
- No new third-party packages (D-067). Code in `tools/vidkit/` follows `.agents/rules/vidkit-code-rules.md` and `.agents/skills/develop-vidkit/SKILL.md` (test first, four levels, independent review by a fresh reader, SPEC and design docs in the same commit). Look at real frames before handing a cut to the owner: passing rows prove numbers, not looks.
- Never make a voice or use unverified third-party assets yourself; the owner makes the voice. Map generation using internal tools (maps.py, vidkit MapPlate) is permitted under D-022 and owner storyboard review (D-119, D-126). Do not read the voice by ear: check subtitle edges against `ffmpeg silencedetect`.
- Web tools: many sites refuse the page reader or rate-limit (Wikimedia API answered "too many requests"). Record unread pages as "chưa đọc".

## 2. State of the work

### A. AMN-8 long video "Cuộn Nam tuần" (`Videos/southern-tour-scrolls-2026/`)
- Long 16:9 video, one video only (D-104). Vietnamese script first (`vi/S2_script_vi.md` 0.3, owner's edited text, 38 scenes, estimated 8:01, facts fixes in §11.1, unsourced lines in §11.2), Facts F-01..F-55, Pilot-Brief PB-1..PB-49, Sound-Design 0.4, Storyboard 0.3 (38 scenes, kit-made cards and timelines).
- Waiting for the owner: read the Vietnamese script aloud and strike stiff or unsourced lines; listen to the music and pick takes of `SFX-34..47`; the English script and the voice come after; independent source for the story (Hearn 2008 PDF) is still missing (PB-30). The Short below goes first.

### B. AMN-8 Short of the same scroll (`S3_short_script_vi.md`, project `produce/VP-006_vi/`)
- Script 0.3 is the owner's trimmed text (22 paragraphs, 12 scenes, about 2:38 estimated; D-114 asks about 2 minutes). Two fact fixes in §5b, unsourced lines in §6. `Storyboard-Short.jpg` (24 frames) was made on a scratch copy with estimated subtitles.
- The old voice and the old build no longer match the script; the build manifest was removed. **Next:** the owner records the voice from §4 of the script, puts it in `vi/clips/short/`, pushes. Then run: `video-retime` (writes a WAV; point `project.json` `voice` at it), `video-subtitles --force --accept`, `video-build --lint-only`, `video-make`, look at frames and sheets, send the mp4.
- The Short uses `BGM-12` (ending, unresolved; `BGM-13` is the alternative), `BGM-01..03`, `SFX-34..46`, `VA-24` (seven-strip overview of the scroll, made by hand), and the end card FX-21. On-screen text is plain and small (D-121).
- Not done: independent two-lens review of the Short script, English Short, a vertical version of the three-step process graphic (VA-06), the title size and music levels judged by the owner's ears.

### C. vidkit and the AMN-8 look (EPIC-013)
- A to F are done (theme properties, font roles, label cards, source tag and dateline, ruler timeline, museum label map plate). G (AMN-8 pack values) is approved by the owner (frames in `Videos/southern-tour-scrolls-2026/theme-trial/`); H (AMN-13 pack values) belongs to the AMN-13 session. New: FX-21 `EndCard` (VK-73), `title.size` in `scenes.json`, `draw_spaced` baseline fix, map factory gets its map source, `tests/unit/fx/__init__.py` (18 unit tests had never run).
- Golden frames are byte-exact and machine-specific (Pillow 12.3.0 with libraqm on the cloud machine); they may be red on the owner's PC: compare by eye before rewriting and log the machine in `GOLDEN.md`.
- Decisions of this stretch: D-102 (narrator guide), D-104, D-106, D-107 (owner's voice text), D-109 (companion Short), D-111, D-112, D-114 (Shorts about 2 min, long 8 to 15), D-117 (music and an ending in every AMN-8 video), D-118 and `CH-17` (literary voice, central idea), D-119 (storyboard gate before the voice), D-121 (plain small on-screen text, no boxes).

### C2. vidkit refactor (EPIC-016, D-134, planned 2026-11-17, in progress 2026-11-18)
- The owner made the assistant the maintainer of vidkit (D-134). Review with evidence and measurements: `tools/vidkit/docs/reviews/2026-11_design-and-performance.md` (PRB-1 to PRB-17, CR-1 to CR-6). Plan: `Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/`.
- **Completed child tasks (2026-11-18):**
  - **EPIC-016A:** Benchmark command (`video-bench`), baseline documented in `tools/vidkit/docs/benchmarks/2026-11_baseline.md`.
  - **EPIC-016B:** Fixed 3 defects (PRB-1 `_repo_root`, PRB-2 `--accel`, PRB-3 music levels D-132), added multi-project compose validation test.
  - **EPIC-016C:** DI-based command architecture (`Command` interface), single wiring place in `cli.py`, eliminating global service state.
  - **EPIC-016D:** Typed `SceneModel`, single-pass validation (`SC-n[layer]: ...`), separated `SceneBuilder` from `AudioCuesBuilder`, eliminated raw dict access across all 17 layer factories.
  - **EPIC-016E:** Value object `ImagePatch`, removed all 4 monkey-patched private attributes (`_patch`, `_opaque`, `_ink_bounds`, `_shm_array`) across the codebase (AST test enforcing count == 0), reduced cached text layer memory by 99.57%, expanded Canvas contract tests.
- **Current state:** Tasks A–E are completed and fully verified with independent D-070 reviews (all 727 tests passing). Paused by owner request before starting EPIC-016F. Next child task when resumed: EPIC-016F (`parallel-render-inside-contracts`).

### D. AMN-8 video 09 "Song kiếm chung một vỏ" (another session)
- Brief, bilingual Short scripts and a long architecture exist. Found while looking at the images: the register's descriptions of `VA-01` (the two blades and the scabbard laid out) and `VA-03` (the silver mount of the scabbard) are swapped relative to what the files show; the script rows still send `VA-03` to the blades. Not fixed by this session.

### E. AMN-13 "Vietnam War, Vietnamese Eyes" (own channel, D-089)
- Video Gulf of Tonkin 1964 (`Videos/gulf-of-tonkin-1964/`): Baseline dài `long/en` đã hoàn thành Tầng 6 (`06_VISUAL_STORYBOARD.md` 77 shot, `06b_AUDIO_DESIGN.md`).
- Toàn bộ bản đồ đã được Owner duyệt theo theme Sa bàn kính chiến thuật phòng tác chiến (War Room Tactical Glass Display); công cụ tái sử dụng tại `.agents/skills/write-storyboard/scripts/war_room_glass.py`. Chi tiết đầy đủ tại `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/long/en/HANDOVER_layer6.md`.
- Bước tiếp theo: Owner duyệt shot S48 và 10 điểm ghi chú kịch bản §4, sau đó chạy thẩm định độc lập QG-7 (`review-preproduction`).
- Not authorised: creating a channel or account, publishing, spending, AI voice or unverified third-party material.

## 3. Other open threads
- Q-024 (owner): the Partner Program route for a new channel from 2027-02-01 (SRC-340). Independent review of Discover outputs is paused (D-041); say so in reports. AMN-11 paused, AMN-12 held, AMN-9 not started.
- Owner's pending list for AMN-8: the voice (Short first), listen to music and SFX takes, strike unsourced lines, upload nothing yet (publishing is his).

## 4. Habits that avoided mistakes
- Read the primary page first; quote little; cite the page and the date. Show conflicts between sources; do not choose silently.
- Open every image before writing scene boxes or registers; look at real frames from the niche pack before asking the owner.
- Do the tool's own step before asking the owner a question (for example `video-retime` before reading the subtitle notes). When a layout defect shows, fix its mechanism and leave a regression test.
- Propose first when the owner reviews a look (mock-ups, two options, a recommendation), build after he chooses.
- Ask the owner only for decisions that are his; take the rest, say what you decided, and write it down.
