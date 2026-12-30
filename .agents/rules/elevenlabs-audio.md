# ElevenLabs Audio Generation Rules (All Niches)

Shared rule for every niche using ElevenLabs for voice (`TTS`), music (`BGM`), or sound effects (`SFX`). Always obey `.agents/rules/constitution.md` (spending credits = Tier C).

1. **Load plugin skills first.** Before generating audio via ElevenLabs MCP/API, read the relevant plugin skill (`text-to-speech`, `creative-studio`, `music`, or `sound-effects`).
2. **Voice (`TTS`): `eleven_v4` only.**
   - Never use `eleven_v3` or `eleven_multilingual_v2` unless the owner explicitly approves an exception.
   - Pass only `stability` and `similarity_boost`. Never send `style`, `speed`, `speaker_boost`, or SSML (unsupported on `eleven_v4`).
   - **Prompting hierarchy (`eleven_v4` docs, checked `2026-12-27`):** impact order is (1) voice choice, (2) words & punctuation (`…`, `—`, `!`, `-` cutoffs for natural hesitation without SSML), (3) `stability` (`0.30–0.45` expressive, `0.50–0.65` balanced, `0.70+` uniform) and inline Audio Tags.
   - Inline Audio Tags `[...]` are **vocal delivery/acting cues only** (e.g. `[curious]`, `[warmly]`, `[dryly]`, `[softly]`, `[quietly]`, `[whisper]`, `[sighs]`) — **never SFX descriptions** (`[rain]`, `[explosion]`, `[door slams]`). **Multi-tag mid-line shifts & compound tags (Owner rule `2026-12-27`; legacy documentary `BANNED_TAGS` retired `2026-12-29`):** tags carry forward from placement until the next tag; placing **multiple `[tag]` cues inside one line** at real clause/emotion pivots and using **restrained descriptive compound tags** (e.g. `[calm, guarded]`, `[cold, restrained]`, `[restrained, weary]`) are permitted. New compound tags and representative mid-line shifts must pass `Scratch A/B` + STT before full-batch generation.
   - One audio file per spoken line (`D-212`); pauses live as seconds in the storyboard/`timeline.json`, never baked into takes (and `eleven_v4` officially rejects legacy `<break>` SSML).
   - **Vietnamese pronunciation (`eleven_v4` Owner rule `2026-12-22`):** do not send inline IPA `"/.../"` in Vietnamese TTS (`"/pa.ʁi/"` failed ear check). For English/foreign words, loanwords, and acronyms in Vietnamese TTS, **always use Vietnamese phonetic spelling** (e.g. `CV` → `xi-vi`, `Paris` → `Pa-ri`, `vest` → `vét`) and log the display form for subtitles in `05b §2`.
   - **STT screening after expressive TTS:** for takes using inline Audio Tags or new proper nouns, run an STT check (ElevenLabs Scribe, `$0.20/hr` batch as checked `2026-12-22`, or free local Whisper) to catch tags read aloud, swallowed words, or **1-syllable repeat hallucinations** (e.g. `[confused] Dạ?` repeating twice — avoid isolated 1-syllable prompts with expressive tags; widen to 3–5 natural words or drop the tag). STT is only a technical screen and never replaces the Owner's `1×` listening check (`Voice Quality Gate`).
   - **Per-clip loudness normalization (mandatory before preview stitch or lock — measured `2026-12-30`):** ElevenLabs multi-voice (`K2`) raw takes vary up to `~20 dB` across voices (`LƯU` `-33.6 LUFS` vs `QUÝ` `-13.2 LUFS`). Normalize every generated `.wav` per-clip to **`-18 LUFS`, `TP ≤ -1.5 dBTP`** (`44.1 kHz` mono `pcm_s16le`) **before** stitching previews or locking into `locked-*/` (leaves clean headroom for final YouTube master mix at **`-14 LUFS`, `TP ≤ -1.0 dBTP`**):
     - Filter chain: `aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono,acompressor=threshold=-28dB:ratio=2.5:attack=10:release=120:makeup=2,loudnorm=I=-18:TP=-1.5:LRA=7`
     - Run **single-threaded** on Windows to avoid `WinError 1455` paging-file errors from parallel `ffmpeg` processes; write to a temp file and atomically replace.
     - Verify per-role `min / avg / max LUFS` via `ffmpeg -af ebur128=peak=true` (note: micro-clips `< 0.40 s` fall below `ebur128`'s gating window and report `-70.0 LUFS` — inspect separately).
   - **Generation channel & provider rule (all niches):**
     - **Two TTS provider branches (same `eleven_v4` model, same `voice_id` library, Tier C approval required before paid calls):**
       - **Branch A — ElevenLabs native** (`ELEVENLABS_API_KEY`, `api.elevenlabs.io` / official MCP): preferred when Request Stitching (`previous_text`/`next_text` + `previous_request_ids`) is needed.
         - **Quick audition / `Scratch A/B` (`≤ 10` takes):** MCP `creative_generate_speech` (instant player, no API key setup, 50% MCP discount while active; no Request Stitching).
         - **Full episode (`> 10` lines / `D-212`):** Python REST API via [`.github/scripts/gen_elevenlabs_tts.py`](../../.github/scripts/gen_elevenlabs_tts.py) (`--dry-run` first, Request Stitching, writes `manifest.json` + `durations.json`).
       - **Branch B — `vibi.pro` gateway** (`VIBI_API_KEY`, `https://api.vibi.pro` / MCP `https://api.vibi.pro/mcp`): lower-cost VND prepaid credit alternative (verified `2026-12-27`: `Eleven v4` available in app UI; `xi-api-key` header; docs at `https://vibi.pro/docs` & `https://vibi.pro/llms.txt`). Uses **async polling** (`POST /v1/text-to-speech/{voice_id}` → `202` task id → poll `GET /v1/history/{id}` → download `result.audio_url`) and **does not list Request Stitching fields** in `/llms.txt` — verify `model_id` via `GET /v1/models` and audition consecutive lines in `Scratch A/B` before batch. Never paste `VIBI_API_KEY` into chat or git.
     - **Stratified coverage (`VA-C07`, both branches):** the `Scratch A/B` audition set must include ≥1 line from every active tag family, every new compound tag, representative mid-line shifts, somber/foreign-word lines, and every main `K2` role; verify via `check_voice_acting.py --audition-ids ...` before approving a full batch.
3. **Music (`BGM`): `eleven_music_v2_5`, instrumental.**
   - Set `instrumental: true` / `lyrics_type: "instrumental"` (`48 kHz` stereo MP3).
   - Store shared tracks in `Docs/Resources/Audio/BGM/` and register them in `Docs/Resources/Audio/BGM/README.md` with measured duration and mean/max dB.
   - Aim for **zero repeat `BGM-nn`** tracks within one episode when the stock allows.
4. **SFX & shared library.**
   - Store shared effects in `Docs/Resources/Audio/SFX/` and register them in `Docs/Resources/Audio/SFX/README.md`.
5. **Credits & safety (Tier C).**
   - Always run `estimate_only: true` before long music or multi-variation batches.
   - Never run batch TTS or spend credits without owner approval, and never blindly retry a generation call (a second call charges again).
