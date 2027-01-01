# Rubric of video-qa

Check items by dimension. `probe.py` measures the rows marked **auto**; every other row is read from the contact sheets, a full-size frame, the source asset or the brief. Thresholds come from the owner's own standards (Editor-Brief §4, `CH-8`, `CH-9`, `AX-n`, D-nnn) or a dated source; a number with no source is written `e.g.` and is a screening level, never a rejection ground on its own. IDs are local to this skill (`TE`, `AU`, `VI`, `CO`, `IM`, `MO`, `TX`, `ST`, `RE`, `PO`).

Severity (in a project document write "chặn", "cao", "thấp"; the guard reads P0 as a pain ID): **P0** blocks the owner's phone check (policy, wrong or missing required on-screen fact, text on a face, loudness or peak out of range, flashing, unreadable subtitle); **P1** hurts retention or trust (hook, legibility, colour, motion comfort, wrong picture for the sentence); **P2** polish. A single finding takes one severity and one fix layer: script, `segments.py`, `render_lib.py`, asset, or voice.

## 1. Technical and picture (TE, VI) — auto
| ID | Check | Pass |
| :--- | :--- | :--- |
| TE-1 | Frame size | 1080×1920, 9:16 (Editor-Brief §4) |
| TE-2 | Frame rate | constant (`r_frame_rate` = `avg_frame_rate`); e.g. 30 fps |
| TE-3 | Codec | H.264 High, yuv420p (SRC-190) |
| TE-4 | Colour tags | primaries, transfer and matrix all `bt709`, range `tv` (SRC-190 recommends BT.709 for SDR). A missing primaries or transfer tag lets a player guess |
| TE-5 | Audio codec | AAC-LC 48 kHz (SRC-190) |
| TE-6 | Length | inside the brief's range (PB-4) |
| TE-7 | A/V length | audio and video within 0.1 s (e.g.); Matroska: from the `DURATION` tag of each stream, `INFO` without it |
| TE-8 | Size | ≤ 50 MiB (D-028) |
| TE-9 | Fast start | `moov` before `mdat` (SRC-190); a Matroska file is `INFO` N/A |
| TE-10 | C2PA | `grep -c -a c2pa` = 0 (`CH-9`) |
| TE-11 | No logo, watermark or editor outro | read from the sheets (Editor-Brief §4) |
| VI-1 | Black frames | none ≥ 0.1 s unless planned (`blackdetect`, SRC-282) |
| VI-2 | Frozen picture | none ≥ 1.5 s except the end card and planned holds (`freezedetect`, SRC-282); every hit is explained |
| VI-3 | Flash screening | no more than three opposing luma swings in one second (SRC-280). The probe uses the whole-frame mean, so it screens only: local or red flashes need a real analyser |

## 2. Audio (AU)
Read `video-sound` (`.agents/skills/vidkit-operator/references/inspection.md`) beside this table: it measures each scene's loudness, voice against music and silences from the project, before the cut exists or beside it; `AU-1` here stays the row of the delivered file.

| ID | Check | Pass |
| :--- | :--- | :--- |
| AU-1 | Integrated loudness | −14 LUFS ± 1 (`CH-8`). YouTube publishes no target (SRC-196); the EBU broadcast target is −23 LUFS ± 0.5 LU (SRC-279), which a phone video does not follow |
| AU-2 | True peak | ≤ −1 dBTP (SRC-279; Editor-Brief §4). Loudness on target does not guarantee the peak. For AAC-encoded `.mkv`, set WAV limiter `true_peak_db = -1.8` (`cinematic-presentation.md §5`) to avoid AAC overshoot |
| AU-3 | Loudness range | report only; a sudden jump between scenes is a P1 (re-listen where `ebur128` momentary loudness jumps) |
| AU-4 | Silence | none ≥ 0.8 s inside speech (`silencedetect`, SRC-282); the tail after the last word is the end card |
| AU-5 | First speech | starts ≤ 0.5 s (e.g.; the hook, `AX-1`) |
| AU-6 | Effects against speech | effects under the voice, none masking a word (`CH-11`, D-039); *"no music"* applies only to music-free niches — scored niches check `AU-9` & `pack.json` |
| AU-7 | Names and terms | read the IPA table of the script against the voice; the assistant cannot hear, so this row is the owner's or a listener's |
| AU-8 | Phone speaker | speech clear on a phone speaker: the owner's phone check (Editor-Brief §8) |
| AU-9 | BGM audibility & DM&E stem balance (`video-sound` / `VIDKIT_EXPORT_STEMS`) | scored documentary music bed measures in `8–15 dB` under voice (`<= 16.5 dB` `AMN-13` `BP-08`; no unintended `SOUND-QUIET`); for illustrated narrative (`cinematic-presentation.md §5`, `stem-v2`), measure exported `D/M/E` stems **per section** (confirm Pocket EQ active, diegetic music audible in source space & worldized LPF drop behind closed barriers, required `06b` Foley present, `0` `-40 dB` silences) |

## 3. Colour (CO)
| ID | Check | Pass |
| :--- | :--- | :--- |
| CO-1 | Fidelity | artwork colours match the source asset: place a source crop beside the frame; no trailer-style draining (`AX-12`) |
| CO-2 | Exposure | no crushed blacks or blown highlights on the subject: `ffmpeg -vf signalstats` `YMIN`/`YMAX` per frame, then look |
| CO-3 | Text contrast | text fill against the median of a ring around the glyphs: ≥ 4.5:1, ≥ 3:1 for large text (18 pt or 14 pt bold, SRC-281); treat bold text ≥ 48 px as large (e.g.). Relative luminance formula is in SRC-281 |
| CO-4 | Scene consistency | adjacent scenes do not jump in brightness or warmth without a reason |
| CO-5 | Colour alone | no meaning carried by red against green alone (arrows, highlights): add shape, label or position (general accessibility practice, no dated source) |
| CO-6 | Banding | smooth dark gradients and dark cards show no visible steps at full size |
| CO-7 | Tag and pixels | pixels were converted with the matrix the tag names (TE-4); a wrong pair shifts all colours |

## 4. Image content (IM)
| ID | Check | Pass |
| :--- | :--- | :--- |
| IM-1 | Right picture | each frame shows the asset the SC row and `VA-nn` register name, and the picture matches the sentence (`AX-6`) |
| IM-2 | No distortion | aspect kept; a circle stays a circle; no stretch to fill |
| IM-3 | Sharpness | output pixels per source pixel: crop height in the source against 1920; above about 2.5× (e.g.) look at a 100% frame for softness or blocks |
| IM-4 | Subject framing | the key detail sits at the focus line (y 860, D-029); no face or key detail cut; no cut into a close-up (`AX-12`) |
| IM-5 | Text on faces & objects | none, on any frame (`CH-8`, `CS-007`); badges and labels must maintain clear margins from the subject; redundant notes must not cover pedestals or bodies |
| IM-6 | Credit line | present when its picture shows (`CH-9`, D-020) |
| IM-7 | Provenance | every picture is a `VA-nn` of the register with a licence; no stock, no AI-made picture, no logo of a third party |
| IM-8 | Maps and graphics | approved sources (D-022); national borders and country labels present on cross-border maps; all spoken locations shown with markers; map duration matches narration; on `AMN-13` uses `BP-06` **Natural Earth Dark Tactical Map** (`#0E151E`/`#161E29`/`#D2A354`, `D-147` islands/seas) + progressive overlay stages (`0` standalone legacy `FX-08` parchment/static maps) |
| IM-9 | Respect | culture and religion shown without mockery; a sensitive image has its context on screen (`CH-7`) |
| IM-10 | Comparative dual framing | when comparing two objects/styles (`split-compare`), display side-by-side split screen (50/50); camera moves must be continuous and monotonic without jerks, jumps, or bobbing/oscillation (dao động lên xuống); both panels simultaneously zoom into compared details; offset panels must register protected regions with `ox` to guarantee head/halo protection |
| IM-11 | Caliper alignment & clearance | measurement calipers (`scale-bracket`) must physically touch the topmost pinnacle and bottommost base of the measured object calibrated against pixel ground truth (never stop mid-body); vertical ruler line and measurement badges must maintain ≥ 30 px clearance from the object's body and regalia with zero overlap |
| IM-12 | Full-object 16:9 outpainting & Type-2 full-bleed splits (zero box frames) | for single-object wide/opening shots in 16:9 (`BP-01`) where no detail zoom is intended, portrait/square museum photos MUST extend studio backgrounds seamlessly edge-to-edge (preferring AI background extension preserving exact artifact pixels) rather than cropping off crowns, bases, or rims; for `split-compare` split panels, NEVER frame halves inside rectangular bordered boxes or floating sticker boxes (`BP-04`) and never leave black pillars (`#000`) — always use **Type-2 full-bleed `50/50` edge-to-edge columns** (`BP-02` / `BP-03`) |
| IM-13 | Caliper bracket scope | horizontal caliper brackets (`\|---\|`) MUST ONLY appear when physically comparing real dimensions (`real_widths` present); never render measurement caliper brackets as decorative headers above qualitative labels (`BP-04`) |
| IM-14 | Whole-object recognition & anti-overcrop | any shot introducing, naming, or contrasting a vehicle, aircraft, or artifact must keep its defining overall geometry clearly visible (nose/cockpit, rotor head, tail/skids, or key architectural span); never crop `>50%` of a craft away just to dodge a background car or apply `fit_cover` / vertical slicing on portrait (`AR < 1.0`) or wide panoramic (`AR > 2.2`) photos (use aspect-preserving dark cinema beds + soft foreground edge feathering instead), and never chop `<= 7s` multi-subject intros into `<2s` jump cuts when a progressive multi-column split screen holds all subjects legibly (`BP-07`) |
| IM-15 | Subject clarity & foreground obstruction | primary historical subject (`RE-4`, `AX-6`) must remain in focus and unobstructed; never anchor multiple consecutive shots on an out-of-focus or foreground-occluded photo (e.g. a tree trunk bisecting center screen) when unobstructed PD/CC archival alternatives exist |

## 5. Motion and pace (MO)
| ID | Check | Pass |
| :--- | :--- | :--- |
| MO-1 | Zoom path | straight, one fixed point (`move()`); no repeated zoom-out, no drift (`AX-12`) |
| MO-2 | Speed | per-frame zoom step and pan inside the limits of the niche pack; `video-review` reports it |
| MO-3 | Hold | ≥ 2.5 s on a key detail (`AX-12`) |
| MO-4 | Orientation | a close-up is reached from the whole, never by a jump (owner feedback, SRC-242, SRC-243) |
| MO-5 | Comfort | no continuous large swings; total camera travel per scene is explainable by what the voice says |
| MO-6 | Transitions & move diversity | deliberate transition mix matching beat structure (`cut` = **true 1-frame hard cut verified via MAD pixel spike**, `0.35 s` `crossfade`, `0.7–1.0 s` dissolve, `0.8 s` `fade-black`, `wipe`, `soft-open`; zero `>85%` uniform `0.35 s` dissolve runs, zero hidden `pack.join` dissolves); camera moves mix `>= 4` move types (`PAN`, `TILT`, `ZOOM_OUT`, `SLOW_IN/OUT`, `ZOOM_IN`, `STILLNESS`) with no `zoom-in` dominance (`> 45%` without beat justification) |
| MO-7 | Cadence | something new to see or learn about every 15–20 s (`AX-3`): count them on the sheets |
| MO-8 to MO-10 | Measured shots and motion | **auto**: cut count and shot length; motion per second with the busiest seconds, to look at them first; longest near-static run. Numbers point the eye, they do not judge; whether a move is sensible is RE-1 and RE-6 |
| MO-11 | Strict layer separation & `0` `"none"` | camera motion (`zoompan`, `kenburns`, `camera`) moves photography/footage ONLY; `0 px` drift on titles, category pills, HUD cards, and map labels across `t_start / t_mid / t_end` at `1080p`; `0` literal `"none"` text rendered anywhere on frame (`video-frame --info`) |
| MO-12 | Canonical-asset dwell & Short stillness cap | trace every `PL-*` plate in `timeline.json` back to its canonical `VA-nn` / `VF-nn` asset: on Short `9:16`, zero single canonical `VA-nn` photo holds across consecutive shots `> 7.0 s` (`> 15%` runtime) and zero static (`dz=0.0`) still shot exceeds `4.5 s` (`CR-15`, `CR-16`; Long `16:9` still `<= 7.5 s` / consecutive `VA-nn` `<= 16 s` unless progressive overlay) |
| MO-13 | Source-frame retention & anti-double-crop ceiling | for overview/establishing/whole-vehicle photos (`VA-*`), NEVER combine `fit_cover` aspect cropping (`4:3 -> 16:9`) with heavy `zoompan` (`>= 1.12x`) when that chops tracks, gun muzzles, roofs, or battlefield context; keep raw aspect + feathered Obsidian edges (`contain` height on `16:9`, full `1080 px` width on `9:16`) and limit animated zoom delta to `<= 1.05x` (`>= 85%` source subject retained unless marked tight `CU` insert) |
| MO-14 | Cinematic full-bleed camera, depth & particle restraint | for illustrated narrative (`cinematic-presentation.md §3, §5 & §8`, owner-locked `2026-12-31`): zoom caps (`1.14` / `1.04` / `1.06` / `1.20`), `0` micro-moves (`|pan_x|<0.015` & `|Δzoom|<0.02` outside hold), `0` reversed `pull-back`, `0` `freezedetect (d=1.5s)`, `|pan_x| ≤ 0.028` away from closer edge (`0` `LINT-CAM-CONT`), same-file group continuity (`linear`, matching `focal`), grade shifts per space/time, source-lit `flicker`, and softened particles (`blur_px ≥ 6`, `strength ≤ 0.55`, restrained `count`) |

## 6. Text and subtitles (TX)
| ID | Check | Pass |
| :--- | :--- | :--- |
| TX-1 | Reading speed | ≤ 20 characters per second for adults (SRC-195, English only: for Vietnamese no verified limit exists, so report the figure, read it on a phone and mark it e.g.); the probe reads the source SRT, the burned text is split further, so read the frames |
| TX-2 | Line length | ≤ 42 characters, ≤ 2 lines (SRC-195) |
| TX-3 | Cue time | ≥ 0.8 s (e.g.), no overlap |
| TX-4 | Sync | subtitles start with the voice; the last cue ends before the video |
| TX-5 | Wording | on-screen words equal the spoken words and the script; diacritics and names right (`COPY` when the voice says "copy") |
| TX-6 | Size and zones | titles ≥ 40 px, inside 240 px top and 120 px sides; subtitles 48 px, baseline y 1460 (D-029, D-033) |
| TX-7 | Platform UI | text not hidden by the app overlay: the owner's phone preview (PB-19) |
| TX-8 | Dwell | a title stays long enough to read, about 0.3 s per word plus 1 s (e.g.) |
| TX-9 | Font | Be Vietnam Pro (`CH-8`) |
| TX-10 | Number & measurement integrity | spoken numbers and units must never be split across subtitle cues in a way that creates misleading fragments (e.g. splitting "hai" from "mươi sáu"); on-screen measurement text must match spoken numbers 100%; text inside badges, HUD cards and boxes must strictly fit within containers with ≥ 12 px internal padding (no text overflow or clipping, chữ không bị tràn) |
| TX-11 | Contextual & religious clarity | when deities or opposing religious traditions are cited (e.g. Vishnu vs Buddha), on-screen annotations must clarify traditions (e.g. Vishnu = Hinduism) |
| TX-12 | Historical timeline graphic | when reigns and dating paradoxes are discussed across centuries, a clear timeline graphic (`info-card`) must visualize the periods |
| TX-13 | `16:9` text scaling ceiling | on `1920×1080` builds (where `vidkit` scales by `1920 / 1080 = 1.778×`), rendered burned subtitles MUST measure `≤ 44 px` (target `~35–38 px`, i.e., `"subtitle": {"size": 20, "bottom": 0.89}`), source lines `≤ 28 px` (`"source_size": 14`), and all headers fit completely inside their column width (`BP-01`..`BP-04`) |

## 7. Story as seen and heard (ST)
Script depth belongs to `plan-qa`. This skill checks what a viewer actually sees and hears in the cut. Definitions: `Channel/README.md` §2 (`AX-1`..`AX-12`).
| ID | Look at | Observation to record |
| :--- | :--- | :--- |
| ST-1 | frames at 0, 1, 2 s | a visible subject and a question or oddity (`AX-1`) |
| ST-2 | scene before 80% | no moment that sounds or looks like an ending (`AX-2`) |
| ST-3 | sheets | the 15–20 s cadence of MO-7 (`AX-3`) |
| ST-4 | the awe scene | age, size or craft shown in the picture, not only said (`AX-4`) |
| ST-5 | voice track | conversational, one idea per scene (`AX-5`, `AX-11`) |
| ST-6 | each SC | what the voice promises is on screen (`AX-6`) |
| ST-7 | the last scene | the viewer can apply one thing (`AX-7`) and has a reason to comment (`AX-9`) |
| ST-8 | whole cut | the trust signals are visible (`AX-8`, PO-1) |

## 8. Reasonableness (RE)
Matching asks whether the picture is the one the sentence names. Reasonableness asks whether the choice is sensible for a first-time viewer on a phone. Read it on the storyboard sheets, one tile per sentence; it is a judgement (data-quality level L3: say who judged and what was not checked), so each finding names the tile and the reason.
| ID | Question | Fails when |
| :--- | :--- | :--- |
| RE-1 | Purpose: why this picture, framing and motion *here*? | the shot repeats the last one, or the motion has no cause in the sentence (decoration) |
| RE-2 | Sequence: does the order of pictures tell the same story as the order of ideas? | the eye is sent to a place the next sentence does not use, or back to a place already shown with nothing new |
| RE-3 | Truth: could the picture mislead? | it shows the copy while the voice says the original, an unrelated part of the object stands for the one named, a map or scale graphic implies a wrong size or place |
| RE-4 | Legibility of the idea: can a viewer who knows nothing see the point in the time given? | the detail named is too small, off the focus line, covered by text, or on screen under about 2 s |
| RE-5 | Density: one idea per scene (`AX-11`) | a scene carries a title, a credit line, a graphic and a caption that compete |
| RE-6 | Proportion: does the motion cost more attention than it returns? | many moves per scene, or large empty areas (dark bands, a small picture in a big frame) on screen for long without a reason |
| RE-7 | Metaphor and graphics: does the graphic show the mechanism it claims? | an arrow, highlight, dim or card points at something other than what the voice says, or needs reading time the scene does not give |
| RE-8 | Tone: does the picture treat the subject as the script does (`CH-7`)? | a jolly effect on a solemn line, or a sound effect that jokes about a culture or religion |
| RE-9 | Consistency: the same device means the same thing all video | a highlight, colour or title style changes meaning between scenes |
| RE-10 | Return: what does the viewer know or notice after each scene that they did not before (`AX-3`, `AX-7`)? | a scene that only restates the one before |

## 9. Policy and trust (PO)
| ID | Check | Pass |
| :--- | :--- | :--- |
| PO-1 | Five trust signals (`CH-9`, D-033) | top-right "real photograph" line in the first 2–3 s; end card ≥ 3 s with object, medium/material, place, date, dimensions (`H × W`), museum, `"Research & editorial: Objects of Asia"` (VI: `"Nghiên cứu & biên tập: Objects of Asia"`) and `"Narration: AI voice"` (VI: `"Giọng đọc: AI"`) at ≥ 40 px above y 1300; the other three live in the description and channel page |
| PO-2 | Claims | no "no AI", no "Verified" badge, no museum logo (D-033) |
| PO-3 | Audio rights | voice and effects only from the approved sources (`CH-11`) |
| PO-4 | Reused-content risk | this cut differs from the last in hook type, structure and wording (PB-21; SRC-189, SRC-228) |
| PO-5 | Disclosure | the cut matches the disclosure answer of the niche (D-018, D-031, Q-017) |
