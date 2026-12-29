# Long-Form Casting, 5-Layer Context Gate & Vocal Fatigue

Reference for `voice-director` when directing multi-scene, multi-voice (`K2`), or feature-length (`30–120+ min`) videos.

## 1. Mandatory 5-Layer Scene Context Gate (Before Tagging Any Scene)
Never tag line-by-line in isolation. Establish these 5 layers at the top of each scene block in `05b`:

| Layer | Question to Answer | Acting Consequence |
| :--- | :--- | :--- |
| **1. Space & Mic Acoustics** | Small locked room next to sleeping elders, noisy parlor, moving car, open street? | Close/guarded delivery (`[quietly]`, `[softly]`, low energy) vs. open projection. |
| **2. Genre & Safe Zone** | Dry satire (`Mode A`), restrained tragedy (`Mode B`), interrogation, intimacy, or `[NO-HUMOR ZONE]`? | Controls tag warmth, `stability` band, and hard humor bans. |
| **3. Psychology & Arc Stage** | Who speaks to whom, want/conceal, and **which life stage** is the character in? | Early-film innocence ≠ turning-point hesitation ≠ hardened late-film composure. |
| **4. Narrator POV & Distance** | Describing, ironizing from a step back, or **quoting another character's line**? | Direct quotes inside narrator voice need a breath/punctuation break or subtle attitude shift so listeners never confuse speaker identity. |
| **5. Visual & Sound Handoff (`06`/`06b`)** | Under silence, over rain/music/foley, off-screen (`O.S.`), or reading a diary/letter? | Sparse/measured phrasing over busy beds; let silence carry `withhold` beats instead of adding verbal drama. |

## 2. Long-Form Narrator Fatigue (`> 30 min` / `300+` Lines)
- Vary **energy & cadence** across scenes instead of holding one monolithic "sad literary voice" for 1–2 hours.
- Alternate dense narrative blocks with short crisp pivots and generous external pauses (`D-212`).
- Watch **global `atempo` time-stretching**: slowing narration down to `0.90` uniformly smears sibilants, blunts comedic timing, and drains tension on short dramatic hits. Test `0.90` vs. `0.95` vs. `1.00` in `Scratch A/B` on *both* comedy and intimacy beats before locking post-processing.

## 3. Differentiating Multi-Voice (`K2`) Casts
- Distinguish roles by **rhythm, posture, and restraint**, not just pitch/`voice_id`:
  - e.g., an older patriarch reads slower, unhurried, declarative; a calculating spouse stays flat and low until the crack; a young protagonist shifts from hesitant pauses to clipped resolve as the arc hardens.
- Track **one speaker = one role row** in the Voice ID table (never merge two speaking characters into one row).
- During `Scratch A/B`, audition `≥ 1` line from **every main `K2` role** alongside `NGƯỜI DẪN`.

## 4. Direct-Quote Framing Inside Narrator Voice
When `NGƯỜI DẪN` speaks a character's words verbatim (e.g. an opening hook quote):
- Frame the perspective clearly in the brief and via punctuation (`…`, pause right after the quote) so the listener immediately registers whose words they are — especially when voice age/gender contrasts with the quoted character.
