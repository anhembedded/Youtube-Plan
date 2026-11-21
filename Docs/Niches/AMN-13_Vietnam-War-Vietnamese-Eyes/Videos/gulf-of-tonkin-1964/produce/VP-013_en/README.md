# VP-013 — video project `gulf-of-tonkin-1964`, language en (AI-illustrated A/B comparison cut)

Experimental comparison cut (`VP-013_en`) built alongside the baseline archival/text-card cut (`VP-012_en`). Shares the same 27-beat voice track, subtitles, and BGM/SFX mix, while replacing 14 plain slate backdrop scenes (`VA-09`) with 14 AI-generated documentary illustrations (`VA-81` through `VA-94`) in the *Battlefield Bronze & Charcoal Chiaroscuro* style.

SC-1 holds the shared schematic route from offshore Quảng Ninh toward Hòn Mê through the boat-number cue. The three symbols in [opening-flotilla.ass](opening-flotilla.ass) represent the group, with no individual positions assigned.

Run `python export-cut.py --quality final` to build the 1920 × 1080 cut with the flotilla and closing CTA. Review `build/gulf-of-tonkin-1964_CTA-hoan-chinh.mp4`. Vidkit writes the intermediate cut to `build/gulf-of-tonkin-1964.mp4`. Recheck the flotilla and CTA timing if the voice or cut length changes. [Export script](export-cut.py)
