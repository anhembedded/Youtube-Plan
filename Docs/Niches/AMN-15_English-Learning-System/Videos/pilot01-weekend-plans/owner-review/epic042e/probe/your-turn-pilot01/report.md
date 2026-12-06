# Probe of your-turn-pilot01.mp4

- sha256 (first 12): `b59d30ee3d29`
- duration: 15.00 s, size: 1.4 MiB

| ID | Check | Measured | Verdict |
| :--- | :--- | :--- | :--- |
| TE-1 | Size 1080x1920 (9:16) | 1920x1080 | FLAG |
| TE-2 | Constant frame rate (r = avg) | r=24/1 avg=24.0000 | PASS |
| TE-3 | H.264 High, yuv420p | h264 High yuv420p | PASS |
| TE-4 | Colour tags BT.709 (primaries/transfer/matrix), limited range | bt709/bt709/bt709/tv | PASS |
| TE-5 | AAC-LC 48 kHz | aac LC 48000 Hz 1 ch | PASS |
| TE-6 | Duration in the brief range (s) | 15.0 (10 to 50) | PASS |
| TE-7 | Audio and video lengths agree (<= 0.1 s) | v=15.00 a=15.00 | PASS |
| TE-8 | Size <= 50 MiB (D-028) | 1.4 MiB, 0.77 Mbit/s | PASS |
| TE-9 | Fast start (moov before mdat) | True | PASS |
| TE-10 | No C2PA signature (CH-9) | 0 | PASS |
| AU-1 | Integrated loudness (LUFS) target -14 +/- 1.0 | -14.6 | PASS |
| AU-2 | True peak <= -1.0 dBTP (R 128) | -1.5 | PASS |
| AU-3 | Loudness range (LU), info | 7.9 | INFO |
| AU-5 | First speech starts <= 0.5 s (AX-1) | 0.00 s | PASS |
| AU-4 | No silence >= 0.8 s inside the speech (list: start-end s) | 2.9-10.2, 13.9-15.0 | REVIEW |
| VI-1 | No black frames >= 0.1 s | [] | PASS |
| VI-2 | No frozen picture >= 1.5 s (the end card may freeze on purpose) | [(0.0, 10.1), (10.4, None)] | REVIEW |
| VI-3 | Flash screening: no >3 opposing luma swings in 1 s (not a WCAG test) | frames=360 swings=0 windows=none | PASS |
| MO-8 | Cuts and shot length (s): count, shortest, median (cadence, AX-3) | 0 cuts, min 15.0, median 15.0 | INFO |
| MO-9 | Motion per second (mean luma change): median, p95, busiest seconds | 0.30, 3.72, [0, 1, 2, 3, 4] | INFO |
| MO-0 | Motion data read (frames with YDIF) | 360 | PASS |
| MO-10 | Longest near-static run (s): start s, length s (a hold is fine on a key detail, a dead picture is not) | 5 s, 3 s | PASS |

Contact sheets (look at every one): Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/probe/your-turn-pilot01\sheet_01.png, Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/probe/your-turn-pilot01\sheet_02.png
Sampling: 16 frames looked at (16 on contact sheets, 0 on the storyboard); longest gap 1.0 s; stretches over 3 s with no frame: none
Per-frame checks that need no sampling: black, freeze, silence, flash, motion (every frame). The text-on-face check of the video's segments.py (`check`) is not run here: record "run" or "not run" in the report.
FLAG = outside the threshold; REVIEW = needs a human look; INFO = reported only.
