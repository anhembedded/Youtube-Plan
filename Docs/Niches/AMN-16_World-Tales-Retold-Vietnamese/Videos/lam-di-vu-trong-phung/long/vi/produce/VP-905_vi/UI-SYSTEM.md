# UI System — Làm Đĩ full film (VP-905)

Owner-approved pilot gu (VP-904 SC01–07), scaled to SC01–64 on VP-903 base
(575 beats, voice `ffd644d`, BGM/SFX per 06b). Timeline: `VP-905_vi/timeline.json`,
built by `build_timeline.py`; plates by `generate_plates.py`.

## Grammar
- Cream paper background (`UI-901`), ink border, red-lantern accent, H seal.
- Panel layouts rotate: full / left (paper column right) / right (paper column
  left) / skew. Establishing beat of every scene = large full panel.
- Enter: slide (`enter_offset`) + scale 0.965→1 over 0.55s, cinematic zoom
  keys preserved from VP-903.
- Transitions: FX-13 wipe 0.55s on scene change, FX-11 crossfade 0.35s inside
  a scene — always overlapping the previous beat's art.
- Big-chapter cards + quote plates: SC08 Người chịu nghe, SC22 Đám cưới
  không chú rể, SC34 Đi tìm Tân, SC44 Ngôi nhà ở phố đèn đỏ,
  SC55 Đọc hết rồi hãy phán. Quote beat forces left panel (quote column right).
- Subtitles burn on the paper strip below the panel (ASS, `make_ass.py`),
  max 2 lines, never covering faces.

## Anti-blank contract (owner bug 2026-12-23)
Prototype preview exposed paper-only frames for seconds during fades.
Rules now enforced in timeline + preview renderer:
1. Frame 0 already carries title plate + first panel at full opacity.
2. Transitions overlap previous art; enter animation plays over that art,
   never over empty paper.
3. Beats are contiguous (0 gaps across 575 beats).
4. Overlay plates slide from inside the frame (no clipped text at edges).
5. QC: `qc_blank.py` samples 2fps, flags >97% paper-coloured frames;
   required result 0 blank frames (no intentional fade > 0.3s exists).

## Render path / limits
- Canonical: vidkit timeline VP-905 (1920×1080/30 project).
- Preview here rendered per chapter chunk at 854×480/6fps by
  `render_preview.py` because vidkit `video-make` OOMs loading 528 full-size
  images on this machine; chunk renderer implements the same layout/enter/
  wipe/crossfade/zoom grammar and the anti-blank contract.
- Still missing in vidkit: 3D page flip, ink-spread text reveal, per-word
  subtitle animation, film-grain/vignette at acceptable render cost.

## Plates / gen1080 trên Drive (2026-12-23)
- Chapter-big/quote plates (CHƯƠNG HAI–SÁU) không còn mã SC trên mặt plate; tái tạo bằng `tools/generate_plates.py`.
- Toàn bộ 22 UI plate UI-901–UI-922 ở Drive `AMN-16_lam-di-masters/ui-plates/` (folder id `16ZyhulaXJ-3320v2rOosNojjo4tLb5th`), verify md5+size 22/22.
- 8 inset gen1080 VA-2001–VA-2008 (`assets/img/GEN1080-*.webp`) ở Drive `AMN-16_lam-di-masters/insets/gen1080/` (folder id `1rYDdFK9XBqFfPic6uOnrUPbqHB6y9Nyd`), verify md5+size 8/8. Hash/file id từng file: `asset-register.md` + `../../insets-manifest.tsv`.
