# Rubric of review-video

Check items by dimension. `probe.py` measures the rows marked **auto**; every other row is read from the contact sheets, a full-size frame, the source asset or the brief. Thresholds come from the owner's own standards (Editor-Brief §4, `CH-8`, `CH-9`, `AX-n`, D-nnn) or a dated source; a number with no source is written `e.g.` and is a screening level, never a rejection ground on its own. IDs are local to this skill (`TE`, `AU`, `VI`, `CO`, `IM`, `MO`, `TX`, `ST`, `PO`).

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
| TE-7 | A/V length | audio and video within 0.1 s (e.g.) |
| TE-8 | Size | ≤ 50 MiB (D-028) |
| TE-9 | Fast start | `moov` before `mdat` (SRC-190) |
| TE-10 | C2PA | `grep -c -a c2pa` = 0 (`CH-9`) |
| TE-11 | No logo, watermark or editor outro | read from the sheets (Editor-Brief §4) |
| VI-1 | Black frames | none ≥ 0.1 s unless planned (`blackdetect`, SRC-282) |
| VI-2 | Frozen picture | none ≥ 1.5 s except the end card and planned holds (`freezedetect`, SRC-282); every hit is explained |
| VI-3 | Flash screening | no more than three opposing luma swings in one second (SRC-280). The probe uses the whole-frame mean, so it screens only: local or red flashes need a real analyser |

## 2. Audio (AU)
| ID | Check | Pass |
| :--- | :--- | :--- |
| AU-1 | Integrated loudness | −14 LUFS ± 1 (`CH-8`). YouTube publishes no target (SRC-196); the EBU broadcast target is −23 LUFS ± 0.5 LU (SRC-279), which a phone video does not follow |
| AU-2 | True peak | ≤ −1 dBTP (SRC-279; Editor-Brief §4). Loudness on target does not guarantee the peak |
| AU-3 | Loudness range | report only; a sudden jump between scenes is a P1 (re-listen where `ebur128` momentary loudness jumps) |
| AU-4 | Silence | none ≥ 0.8 s inside speech (`silencedetect`, SRC-282); the tail after the last word is the end card |
| AU-5 | First speech | starts ≤ 0.5 s (e.g.; the hook, `AX-1`) |
| AU-6 | Effects against speech | effects under the voice, none masking a word (`CH-11`, D-039); no music |
| AU-7 | Names and terms | read the IPA table of the script against the voice; the assistant cannot hear, so this row is the owner's or a listener's |
| AU-8 | Phone speaker | speech clear on a phone speaker: the owner's phone check (Editor-Brief §8) |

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
| IM-5 | Text on faces | none, on any frame (`render_lib` `check`, `CH-8`) |
| IM-6 | Credit line | present when its picture shows (`CH-9`, D-020) |
| IM-7 | Provenance | every picture is a `VA-nn` of the register with a licence; no stock, no AI-made picture, no logo of a third party |
| IM-8 | Maps and graphics | only the approved sources (D-022); both W and H on scale graphics; text legible (see TX-6) |
| IM-9 | Respect | culture and religion shown without mockery; a sensitive image has its context on screen (`CH-7`) |

## 5. Motion and pace (MO)
| ID | Check | Pass |
| :--- | :--- | :--- |
| MO-1 | Zoom path | straight, one fixed point (`move()`); no repeated zoom-out, no drift (`AX-12`) |
| MO-2 | Speed | per-frame zoom step and pan inside `STEP_MAX` and `STEP_MAX_PAN` of `render_lib.py`; `check` enforces it |
| MO-3 | Hold | ≥ 2.5 s on a key detail (`AX-12`) |
| MO-4 | Orientation | a close-up is reached from the whole, never by a jump (owner feedback, SRC-242, SRC-243) |
| MO-5 | Comfort | no continuous large swings; total camera travel per scene is explainable by what the voice says |
| MO-6 | Transitions | cut or crossfade only (Editor-Brief §8) |
| MO-7 | Cadence | something new to see or learn about every 15–20 s (`AX-3`): count them on the sheets |

## 6. Text and subtitles (TX)
| ID | Check | Pass |
| :--- | :--- | :--- |
| TX-1 | Reading speed | ≤ 20 characters per second for adults (SRC-195); the probe reads the source SRT, the burned text is split further, so read the frames |
| TX-2 | Line length | ≤ 42 characters, ≤ 2 lines (SRC-195) |
| TX-3 | Cue time | ≥ 0.8 s (e.g.), no overlap |
| TX-4 | Sync | subtitles start with the voice; the last cue ends before the video |
| TX-5 | Wording | on-screen words equal the spoken words and the script; diacritics and names right (`COPY` when the voice says "copy") |
| TX-6 | Size and zones | titles ≥ 40 px, inside 240 px top and 120 px sides; subtitles 48 px, baseline y 1460 (D-029, D-033) |
| TX-7 | Platform UI | text not hidden by the app overlay: the owner's phone preview (PB-19) |
| TX-8 | Dwell | a title stays long enough to read, about 0.3 s per word plus 1 s (e.g.) |
| TX-9 | Font | Be Vietnam Pro (`CH-8`) |

## 7. Story as seen and heard (ST)
Script depth belongs to `documentary-script-review`. This skill checks what a viewer actually sees and hears in the cut. Definitions: `Channel/README.md` §2 (`AX-1`..`AX-12`).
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

## 8. Policy and trust (PO)
| ID | Check | Pass |
| :--- | :--- | :--- |
| PO-1 | Five trust signals (`CH-9`, D-033) | top-right "real photograph" line in the first 2–3 s; end card ≥ 3 s with object, place, date, museum and "Narration: AI voice" at ≥ 40 px above y 1300; the other three live in the description and channel page |
| PO-2 | Claims | no "no AI", no "Verified" badge, no museum logo (D-033) |
| PO-3 | Audio rights | voice and effects only from the approved sources (`CH-11`) |
| PO-4 | Reused-content risk | this cut differs from the last in hook type, structure and wording (PB-21; SRC-189, SRC-228) |
| PO-5 | Disclosure | the cut matches the disclosure answer of the niche (D-018, D-031, Q-017) |
