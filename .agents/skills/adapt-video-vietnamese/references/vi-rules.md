# Rules of adapt-video-vietnamese

Sources: SRC-298 (Netflix Vietnamese Timed Text Style Guide, read 2026-11-10: a professional subtitle standard, not a law), SRC-299 (hvdic.thivien.net, the Hán Nôm dictionary used to check readings). **No binding state rule for writing foreign proper names in Vietnamese was found** (searches on 2026-11-10 returned ministerial texts for school books that disagree with each other: Quyết định 240/QĐ 1984 against Quyết định 1989/QĐ-BGDĐT 2018; neither read in full). So every choice below is convention plus a recorded decision (data-quality level L3: say who judged and what was not checked).

## 1. Files of a Vietnamese cut (D-048, `Video-Workflow.md` §5)
`vi/S2_script_vi.md` copies the English script's structure: header table, §1 facts (by reference to the English `F-n`; a fact only the Vietnamese cut needs gets its own `F-n` and source), **§2 scene table with the same SC and VA IDs**, **§3a "Bảng tên riêng và thuật ngữ"**, §3b voice direction, §4 voice text, §5 on-screen texts, §7 assets by reference, §10 reviews. Columns of §3a: `Gốc | Dạng trong lời đọc | Dạng trên hình | Cơ sở | Ghi chú`. The same table is what `scripts/check_vi.py` reads.

## 2. Names and terms: the ladder
For every proper name and every specialist term of the English script, in order:
1. **An established Vietnamese form** that at least two reputable Vietnamese sources use (a museum, an encyclopaedia, a book, a news outlet): use it, cite the two in `Cơ sở`.
2. **Chinese names and words** take the Vietnamese (Hán-Việt) form (SRC-298 treats Chinese names as the exception to "keep the original spelling"). Check each syllable in hvdic: one character can have several readings (北: bắc, bối, bội, SRC-299), pick by the word. For a modern person better known in Latin letters, keep Latin and say why.
3. **Japanese and Korean names**: standard romanisation with diacritics kept, name order of the original, a localised form only when established (SRC-298). Do **not** invent a Hán-Việt reading for them: for Hokusai, search results showed Vietnamese articles using "Katsushika Hokusai" and a Hán-Việt form ("Cát Sức Bắc Trai") only on a Hán Nôm research site; this was a search reading, not a full check.
4. **Other non-Vietnamese names**: original spelling; historical or mythical figures and places with a Vietnamese form use it (SRC-298).
5. **Institutions and titles of works**: keep the original name; give a Vietnamese gloss at first use, in the voice or on screen; a title of a work is rendered by meaning with the original on screen once.
6. **Art and technique terms**: prefer an established Vietnamese term (tranh khắc gỗ, bình phong, gốm hoa lam); a loan term gets a one-clause gloss at first use. A term seen in one source only is marked `chưa chắc` in the table.
7. **Nothing found**: keep the original Latin spelling, gloss it, and record "no Vietnamese form found (date, queries)". Never coin a form. A disputed choice goes to the owner as options.
Record each decision in §3a with its basis; reuse the same form in every later video of the niche (`Channel/Vietnamese-Glossary.md` once there are two Vietnamese cuts).

## 3. Hán-Việt or plain Vietnamese words
Museum topics invite Hán-Việt words (bảo tàng, cổ vật, niên đại, tác phẩm). Use them when a viewer who has not studied Hán Nôm still follows; prefer the plain word when meaning is equal (bức tranh, not họa phẩm). At most one unfamiliar Hán-Việt term per scene, glossed in the same sentence. Watch homophones in a voice-over: a word that sounds like two words with different meaning is rewritten.

## 4. Remake, not translation
Keep the approved creative identity, beats and evidence while phrasing for a Vietnamese listener. Follow any binding niche direction about register or sentence length. Preserve uncertainty, scope and attribution (see the EN and VI examples in WORKFLOW_05). No calque of English word order; no English words left except names in §3a. No new fact without an `F-n`. Write from the idea of the scene, not from the English sentences: draft in natural spoken Vietnamese (D-055). Screen breath groups in context and record a read/listening check when actually performed. Break at a meaningful clause boundary when a sentence is hard to follow; vary sentence length and keep the doer of every action. Spoken-language anti-patterns and examples: [edit-narration vi.md](../../edit-narration/references/vi.md).

## 5. Numbers, units, marks
- **Voice text:** every number spelled out as it is spoken; metric units; decimals as "phẩy" ("hai mươi lăm phẩy sáu").
- **Subtitles and on-screen text (SRC-298):** one to ten in words, above ten in numerals; decimals with a comma (25,6); metric; straight double quotes; ellipsis as one character (…); acronyms without dots.
- **Spelling:** Unicode NFC; one tone-mark style in the whole channel (default: kiểu cũ, hòa, thúy; both styles are in use and the owner may choose the other; `check_vi.py` flags a mix); diacritics kept in all names.

## 6. Subtitles and layout
At most 42 characters a line and two lines; reading speed up to 17 characters a second for adults (SRC-298; the English cut uses 20, SRC-195, so Vietnamese cues need more time or fewer words); a bottom-heavy pair of lines, never one or two words alone on the top line; no word broken across lines. On-screen text at least 40 px in Be Vietnam Pro (all diacritics present). Estimate with Vietnamese speech units and a matching rate under WORKFLOW_05 `AA-23`. Reconcile timing with the actual configured voice once available.

## 7. Voice
The owner decides AI or own voice (D-048, D-045). The assistant cannot hear: names and tone are checked by the owner or a listener on a recorded sample. With an AI voice, test the names of §3a on a 20-second sample before the whole text; add a respelling in the voice text only for a name the model reads wrongly, and keep both versions to compare (change one thing at a time).

## 8. Review (two lenses, self-check while D-041 stands)
- **Facts and names:** every sentence against its English SC and `F-n`; every name against §3a and its basis; no added claim; the disclosure line of the niche (D-018) in Vietnamese only if the voice is AI.
- **Listener:** `check_narration.py` output answered; the three listener layers of `review-preproduction` (written, spoken, narrative voice); distinguish text screening from a completed listening review; natural spoken Vietnamese, neutral across northern and southern vocabulary, no calque, no homophone trap, pace, Hán-Việt density, the same tone as the English cut.
Log each lens in §10 with the version; the owner approves the version last reviewed.
