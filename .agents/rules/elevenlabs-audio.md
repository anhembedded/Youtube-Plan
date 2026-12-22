# ElevenLabs Audio Generation Rules (All Niches)

Shared rule for every niche using ElevenLabs for voice (`TTS`), music (`BGM`), or sound effects (`SFX`). Always obey `.agents/rules/constitution.md` (spending credits = Tier C).

1. **Load plugin skills first.** Before generating audio via ElevenLabs MCP/API, read the relevant plugin skill (`text-to-speech`, `creative-studio`, `music`, or `sound-effects`).
2. **Voice (`TTS`): `eleven_v4` only.**
   - Never use `eleven_v3` or `eleven_multilingual_v2` unless the owner explicitly approves an exception.
   - Pass only `stability` and `similarity_boost`. Never send `style`, `speed`, `speaker_boost`, or SSML (unsupported on `eleven_v4`).
   - Inline Audio Tags `[...]` are **vocal delivery/acting cues only** (e.g. `[curious]`, `[warm]`, `[dryly]`, `[calm, measured]`) — **never SFX descriptions** (`[rain]`, `[explosion]`, `[door slams]`).
   - One audio file per spoken line (`D-212`); pauses live as seconds in the storyboard/`timeline.json`, never baked into takes.
   - **Vietnamese pronunciation (`eleven_v4` Owner rule `2026-12-22`):** do not send inline IPA `"/.../"` in Vietnamese TTS (`"/pa.ʁi/"` failed ear check). For English/foreign words, loanwords, and acronyms in Vietnamese TTS, **always use Vietnamese phonetic spelling** (e.g. `CV` → `xi-vi`, `Paris` → `Pa-ri`, `vest` → `vét`) and log the display form for subtitles in `05b §2`.
   - **STT screening after expressive TTS:** for takes using inline Audio Tags or new proper nouns, run an STT check (ElevenLabs Scribe, `$0.20/hr` batch as checked `2026-12-22`, or free local Whisper) to catch tags read aloud or swallowed words. STT is only a technical screen and never replaces the Owner's `1×` listening check (`Voice Quality Gate`).
   - **Generation channel rule (`MCP` vs. `Python REST API` — all niches):**
     - **Quick audition / `Scratch A/B` (`≤ 10` takes):** use **MCP `creative_generate_speech`** (instant player on flow canvas, no API key setup, 50% MCP discount while active). MCP does **not** support Request Stitching (`previous_text`/`next_text`). **Stratified coverage (`VA-C07`):** the audition set must include ≥1 line from every active tag family used in `05b` (especially `laugh/reaction` & `humor/wit` when present, plus somber/foreign-word lines); verify via `check_voice_acting.py --audition-ids ...` before approving a full batch.
     - **Full-episode production (`> 10` lines / `D-212`):** use **Python REST API with Request Stitching** via [`.github/scripts/gen_elevenlabs_tts.py`](../../.github/scripts/gen_elevenlabs_tts.py) (reads both `SINGLE_STREAM §4` and `DUAL §4b TSV`, defaults to `--dry-run`, passes `previous_text`/`next_text` + `previous_request_ids`, saves files directly, and writes `manifest.json` + `durations.json`). Requires `ELEVENLABS_API_KEY` in env and Owner Tier C approval before `--execute`.
3. **Music (`BGM`): `eleven_music_v2_5`, instrumental.**
   - Set `instrumental: true` / `lyrics_type: "instrumental"` (`48 kHz` stereo MP3).
   - Store shared tracks in `Docs/Resources/Audio/BGM/` and register them in `Docs/Resources/Audio/BGM/README.md` with measured duration and mean/max dB.
   - Aim for **zero repeat `BGM-nn`** tracks within one episode when the stock allows.
4. **SFX & shared library.**
   - Store shared effects in `Docs/Resources/Audio/SFX/` and register them in `Docs/Resources/Audio/SFX/README.md`.
5. **Credits & safety (Tier C).**
   - Always run `estimate_only: true` before long music or multi-variation batches.
   - Never run batch TTS or spend credits without owner approval, and never blindly retry a generation call (a second call charges again).
