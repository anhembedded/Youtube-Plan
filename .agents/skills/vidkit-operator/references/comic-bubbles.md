# Comic Speech Bubbles & Two-Pass Story Replay (`comic-bubble` `extracted_overlay`, `VK-158`)

Use this pattern when adding comic dialogue balloons over complete ZUP-01 `MasterFrame` artwork (such as AMN-15 two-pass *Story Replay*: **Comic (`bubble ON`)** vs **Cinematic (`bubble OFF`)**).

## 1. Timeline Architecture (Two-Pass Toggle)
- Put all speech balloons on a single dedicated `overlay` track (e.g. `"name": "comic-speech", "kind": "overlay"`), separate from the `video`, `voice`, and `sfx` tracks.
- Exporting with that track builds the **Comic** cut; removing or muting that track builds the **Cinematic** cut with bit-identical camera, artwork, and audio.

## 2. Shared Niche Font Mapping (`Docs/Niches/<niche>/pack.json`)
- Map typographic roles in `pack.json` `"fonts"` (pointing to TTF/OTF files under `Resources/Fonts/` relative to `niche_dir`, `Docs/Resources/Fonts/`, or the niche folder) instead of falling back to a default sans face.
- For **AMN-15** (`ZUP-01`, `Shared-Presentation-Design-System.md §2.2 & §2.4`):
  - `"display": "../../../Resources/Fonts/Kalam-Bold.ttf"` — unified comic dialogue & target-phrase lettering across speakers (`"font_role": "display"`), keeping typography consistent while distinguishing speakers by balloon silhouette, tail direction, and placement.

## 3. Clip Layer Keys (`comic-bubble` with `style: "extracted_overlay"`)
- `picture`: extracted RGBA ZUP-01 paper balloon (`VA-829_paper-oval-left.png`, `VA-830_paper-oval-right.png`, `VA-831_paper-organic.png`, etc.), placed in non-occluding space (`box_ratio`) with its tail pointing clearly toward the speaker and never overlapping faces, hands, or props.
- `text` & `text_box_ratio`: set `text` with deliberate line breaks for reading rhythm, and `text_box_ratio` for the safe interior rectangle inside the PNG. FX fits text once at `1.0x` and scales cleanly during pop-in (`pop_seconds`) without refitting per frame.
- `max_font_ratio`: set a shared ceiling relative to frame height (e.g. `0.038` ≈ `41px` at `1080p`) so short lines do not balloon (`54px`) while adjacent longer lines or organic cloud balloons stay balanced (`~39–41px`).
- `target_phrase`, `target_span`, `hold_highlight`: specify relative `[start, end]` seconds from the bubble's own `start` matching actual spoken onset, and set `"hold_highlight": true` so the burgundy accent stays lit until the bubble exits instead of snapping back to black mid-hold.
- **Multi-bubble continuation of one continuous sentence:** split at a natural breath dip in audio and set `"pop_seconds": 0.0` on the continuation clip so the words update cleanly inside an anchored balloon without re-shrinking/popping mid-sentence.

## 4. Verification
- Run `video-build <project> --lint-only --json` and inspect `video-frame <project> --at ... --sheet` at pop-in (`+1..+4f`), continuation boundaries, and late-hold frames (`hold_highlight`) on real builds before hand-off.
