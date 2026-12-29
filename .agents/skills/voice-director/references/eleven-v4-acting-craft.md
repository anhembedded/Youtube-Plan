# `eleven_v4` Acting Craft Reference

Practical performance guide for directing ElevenLabs `eleven_v4` (`TTS`) in `05b_VOICE_PRODUCTION.md`. Always obey [elevenlabs-audio.md](../../../rules/elevenlabs-audio.md) (no SSML `<break>`, no baked `[pause]`/`[nghỉ]`, no SFX tags, no inline IPA in Vietnamese, Tier C approval before spending credits).

## 1. Prompting Hierarchy (Highest → Lowest Impact)
1. **Voice choice & casting** — the right voice carries 70% of the role.
2. **Word choice & punctuation** — phrasing and punctuation control breath, hesitation, and cadence far more reliably than tags.
3. **`stability` per scene/beat** — controls expressive variance vs. cold consistency.
4. **Inline Audio Tags `[...]`** — fine steering only; never a crutch for flat prose or wrong casting.

## 2. Legacy `BANNED_TAGS` Retired (`2026-12-29`)
The old 11-tag documentary ban (`softly`, `quietly`, `hushed`, `whisper`, `sighs`, etc.) is **retired** (`strip_voice_tags.py: BANNED_TAGS = []`). Close-mic acting cues are allowed when motivated by the scene and verified by `Scratch A/B` + STT + Owner `1×` ear.

**Still strictly banned (real engine/production guardrails):**
- SSML `<break>` or baked `[pause]` / `[nghỉ]` tags (pauses live in seconds outside WAVs, `D-212`).
- SFX / ambience tags (`[rain]`, `[door slams]`, `[thunder]`, `[explosion]`).
- Inline IPA `"/.../"` in Vietnamese TTS (use Vietnamese phonetic spelling, log subtitle form in `05b §2`).
- Editorial script labels copied verbatim into TTS payloads (e.g. `[CH-9 tả cảnh]`).

## 3. Punctuation as Acting (Vietnamese & English)
Use punctuation before adding extra tags:
- **Hesitation / trailing thought:** `…` (e.g. `Không… không ly dị.`, `Đêm qua… em không quay lại như trước được nữa.`).
- **Sharp beat cut / realization:** `—` (em-dash) before a reveal or reversal.
- **Interrupted speech / self-correction:** `-` cutoff (e.g. `Em chỉ muốn nói-`).
- **Rule of thumb:** when a long sentence packs 2–3 emotional turns, separate them with `…` or `—` so the voice breathes naturally instead of rushing through a comma chain.

## 4. Multi-Tag Mid-Line Shifts & Compound Tags
- **Carry-forward rule:** a tag applies from placement until the next tag.
- **Mid-line shifts:** place a second tag only at a **real clause/emotion pivot** (`≥ 12` words apart where possible). Avoid flipping tags inside a 6–10 word line (`[confused] Là em thật sao? [sober] Sao em lại ở đây?` sounds erratic — prefer punctuation `…` or one unified tag).
- **Compound tags:** combine 2 compatible acting traits (e.g. `[calm, guarded]`, `[cold, restrained]`, `[tender, softly]`, `[weary, dryly]`). **Anti-crutch rule:** never stamp the same 2–3 compound tags across > 15% of an episode; tie each tag to the specific character beat.
- **Declare every active tag** in the `05b` header list so `VA-C04` and `Scratch A/B` (`VA-C07`) cover every new tag family.
- **Empirical `eleven_v4` Vietnamese ear findings (`2026-12-29` Owner A/B on `T001`, `T109.02`, `T128`, `T343.11`, `T343.15`):**
  1. **Ban BOTH `[whisper]` AND bare `[hushed]` on Vietnamese `eleven_v4` (`2026-12-29` Owner ear lock):** neither works cleanly on Vietnamese tonal narration (forced breathy/muffled delivery). **Default replacement: `[low tone]`** (winner of 4-way A/B on `T009` vs `[calm, subdued]`, `[slightly lowered]`, `[understated]`); keep `[slightly hushed]` only when explicitly approved by ear on intimate beats.
  2. **Avoid `[softly]` at line-start** — sounds forced/artificial at the start of a segment (`T128`, `T343.15`). Mid-line `[softly]` is fine; at line-start use `[gentle, close]`, `[warmly]`, `[measured]`, or `[slightly hushed]`.
  3. **Tag scope can weaken/reset after a period `.`** — despite docs stating carry-forward, multi-sentence Vietnamese blocks (`T128`) can snap back to default delivery right after `.`. Prefer a steadier opener or re-anchor gently on key sentence turns.
  4. **Untagged strong/heroic prose auto-escalates** (`T343.11`: *"gan lì, lao theo đến cùng"* read declamatorily without a tag). Anchor emotionally loaded prose with `[measured]`, `[thoughtful]`, or `[calm, conversational]` so `eleven_v4` doesn't over-act.
  5. **Keep opening quotes lean** (`T001`: `[steady]` beat `[low, steady]` — don't stack `low` unless the beat specifically demands bass weight; avoid `…` inside tight hook punches).
  6. **Validated Vietnamese acting tags (`2026-12-29/30` Owner ear PASS):** `[flatly]`, `[wryly]`, `[icy]`, `[hollow]`, `[tired, flat]`, `[quietly, trembling]`, `[quietly, firmly]`, `[flustered]`, `[slightly hushed]`, `[gentle, close]`, `[gentle, reflective]`, `[calm, conversational]`, `[steady]`, `[low tone]`, and **`[reciting poetry]`** (combined with tone cues for Vietnamese verse, `SC-10 v4`).
  7. **Cloned-voice stability sweet spot (`2026-12-30` Owner ear lock on `Hoàng Anh 3`):** `0.42–0.48` sounds choppy/over-acted; `0.64` sounds stiff. Use **`stability = 0.54`** with **one warm/natural tag per line** (no mid-line flips). For Vietnamese pronunciation quirks like `Gan lì` on cloned voices, use phonetic TTS spelling (`Gan lỳ`) while preserving display spelling in `05_SCRIPT.md`.
- **Never tag surface emotion by default:** a painful line read plainly (`[measured]` or untagged) cuts harder than `[sad]`.

## 5. `stability` Map by Dramatic Context
Pass per-scene or per-line overrides via `gen_elevenlabs_tts.py --stability-map <json>` instead of locking one flat value across a whole film:

| Dramatic Context | Target `stability` | Use Case Example |
| :--- | :---: | :--- |
| Intimate / fragile / emotional peak | `0.35–0.42` | Quiet confession, moonlit scene, vulnerability |
| Dry humor / banter / ironic commentary | `0.40–0.46` | Deadpan framing, playful sparring |
| Balanced literary narration | `0.48–0.54` | Standard story bridges, exposition |
| Cold interrogation / dread / controlled anger | `0.55–0.65` | Domestic confrontation, suppressed menace |
| Formal reading / archival quote | `0.68–0.75` | Document/newspaper reading, neutral slate |

## 6. No-Stitching Compensation (`vibi.pro` / Independent Calls)
When **Request Stitching** (`previous_text`/`next_text` + `previous_request_ids`) is unavailable (e.g. `vibi.pro` async gateway):
- Dropping 3–5 consecutive dramatic lines into **bare untagged text** immediately after a tagged line resets tone to default flat TTS.
- **Rule:** on no-stitching providers, either (a) maintain a light anchor tag on dramatic runs (e.g. `[measured]` / `[calm]` / `[softly]`), or (b) intentionally reset to untagged **only at a scene/time break** — and verify consecutive lines back-to-back in `Scratch A/B`.
