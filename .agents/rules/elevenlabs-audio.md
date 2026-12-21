# ElevenLabs Audio Generation Rules (All Niches)

Shared rule for every niche using ElevenLabs for voice (`TTS`), music (`BGM`), or sound effects (`SFX`). Always obey `.agents/rules/constitution.md` (spending credits = Tier C).

1. **Load plugin skills first.** Before generating audio via ElevenLabs MCP/API, read the relevant plugin skill (`text-to-speech`, `creative-studio`, `music`, or `sound-effects`).
2. **Voice (`TTS`): `eleven_v4` only.**
   - Never use `eleven_v3` or `eleven_multilingual_v2` unless the owner explicitly approves an exception.
   - Pass only `stability` and `similarity_boost`. Never send `style`, `speed`, `speaker_boost`, or SSML (unsupported on `eleven_v4`).
   - Inline Audio Tags `[...]` are **vocal delivery/acting cues only** (e.g. `[curious]`, `[warm]`, `[dryly]`, `[calm, measured]`) — **never SFX descriptions** (`[rain]`, `[explosion]`, `[door slams]`).
   - One audio file per spoken line (`D-212`); pauses live as seconds in the storyboard/`timeline.json`, never baked into takes.
3. **Music (`BGM`): `eleven_music_v2_5`, instrumental.**
   - Set `instrumental: true` / `lyrics_type: "instrumental"` (`48 kHz` stereo MP3).
   - Store shared tracks in `Docs/Resources/Audio/BGM/` and register them in `Docs/Resources/Audio/BGM/README.md` with measured duration and mean/max dB.
   - Aim for **zero repeat `BGM-nn`** tracks within one episode when the stock allows.
4. **SFX & shared library.**
   - Store shared effects in `Docs/Resources/Audio/SFX/` and register them in `Docs/Resources/Audio/SFX/README.md`.
5. **Credits & safety (Tier C).**
   - Always run `estimate_only: true` before long music or multi-variation batches.
   - Never run batch TTS or spend credits without owner approval, and never blindly retry a generation call (a second call charges again).
