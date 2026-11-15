# Golden frames of the walking skeleton

Reason log (VK-29): a golden frame changes only with a reason written here in the same commit. A tolerance may only tighten.

| Date | Files | Reason |
| :--- | :--- | :--- |
| 2026-11-11 | `frame_45.png`, `frame_59.png` | First golden frames of the skeleton scene (synthetic 400 x 300 picture on a 270 x 480 composition, Pillow's built-in font): frame 45 has the caption fully visible and the push at 1.045; frame 59 is the last frame. Frame 0 is not used: the caption is still transparent and the zoom is 1.00. |
| 2026-11-12 | `fx/FX-01.png` to `fx/FX-13.png` | First golden frame of each installed effect (VK-13): a synthetic 400 x 300 picture on a 270 x 480 frame, Pillow's built-in font, scenes defined in `tests/regression/fx_scenes.py` (frame at 2.0 s; the three transitions at the middle of the blend, FX-12 at 0.4 so it is on its way down to the floor). Exact bytes on this machine, as for the skeleton frames. Rewrite with `python3 -m tests.regression.fx_scenes`. |
| 2026-11-12 | `fx/FX-06.png` | The divider line of the split compare now scales with the frame (3 px on the 1080-wide reference, 1 px on this 270-wide frame) instead of a fixed 3 px each side; found by the independent review of EPIC-009P (D-076). The other twelve goldens are unchanged. |
| 2026-11-12 | `fx/FX-14.png` | First golden frame of the subtitle layer (FX-14): one cue on the 270 x 480 frame at 2.0 s, Pillow's built-in font, defined in `tests/regression/fx_scenes.py`; the other golden frames are unchanged. |
| 2026-11-13 | `fx/FX-16.png` | First golden frame of the detail grid (FX-16): a picture above and four cells on the 270 x 480 frame at 2.0 s (three cells shown, the fourth still empty), Pillow's built-in font, defined in `tests/regression/fx_scenes.py` (owner, video 06 SC-2); the other golden frames are unchanged. |
| 2026-11-12 | `fx/FX-15.png` | First golden frame of the timeline (FX-15): two entries and a figure on the 270 x 480 frame at 2.0 s, Pillow's built-in font, defined in `tests/regression/fx_scenes.py`; the other golden frames are unchanged. |
| 2026-11-15 | `fx/FX-17.png` | First golden frame of the footage clip (FX-17, VK-63): twenty drawn frames (a dark block moving right on a grey 144 x 96 picture) covering the 270 x 480 frame at 2.0 s with grain 0.08 (seed 3) and vignette 0.45, defined in `tests/regression/fx_scenes.py` (owner, D-101); the other golden frames are unchanged. |
| 2026-11-15 | `fx/FX-18.png` | First golden frame of the moving tracks (FX-18, VK-66): a blue trail and a gold shot over the 400 x 300 picture on the 270 x 480 frame at 2.0 s, defined in `tests/regression/fx_scenes.py` (owner, chat 2026-11-15: the animated chart goes into the kit); the other golden frames are unchanged. |
