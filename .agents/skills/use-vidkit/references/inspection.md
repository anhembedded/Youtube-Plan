# Fast inspection tools (EPIC-034, D-191)

Read this when a step of `SKILL.md` points here. Every command runs from `tools/vidkit`; its flags and codes are in `docs/USAGE.md`.

## Session start: `video-doctor` (VK-111)
`python3 -m vidkit video-doctor` (add `--project <project folder>` to check the fonts of its niche pack too). Each `ENV-n` row is `PASS`, `FLAG` (something required is missing; the fix is in the row: `raqm` for Pillow, ffmpeg, the Remotion files) or `INFO` (optional: OpenCV, and Node.js with `node_modules`, which only a project with `motions` needs; the fix is `npm install` in `tools/vidkit/remotion`, D-193). Fix every `FLAG` before a build: a missing dependency otherwise shows up in the middle of the build. `video-check` reports `CHECK-MOTION-DEPS` (an error) when a project with `motions` has no Remotion, so fix the `INFO` rows of Node.js before building such a project.

## Look at frames: ranges, sheets, data (VK-106, VK-107)
- A stretch, a scene or a join in one image: `video-frame <project> --from A --to B --every S --sheet --scale 0.5`, `--scene SC-n --sheet`, `--join SC-n --sheet`. Tiles carry the second and the scene; at most `--max-frames` (60) frames per command, except `--at`.
- What is on a frame without opening it: `video-frame <project> --at 12.5 --info --no-image --json`. The `frames` key lists each layer with its box in pixels of the frame, its text and a `pointer` (`scenes/SC-3/scene.json#/layers/2`) to the entry in the scene file to edit, plus the subtitle (`burned` or not).

## Layout lint (VK-108)
Four rules run in `video-build --lint-only`:
- `LINT-SUBJECT`: declare the main subject of a picture in `subjects` of the scene file (pixels of the source picture after the crop, not of the frame: do not paste a `--info` box here); text may not cover it.
- `LINT-SAFE-AREA` and `LINT-CONTRAST`: only when the niche pack has `lint.safe_area` or `lint.contrast`.
- `LINT-GLYPH`: always on; a character no font has. It cannot see a character missing only from the face a layer really uses, so still look at the frame with `--info`.
Each finding has a `fix` and, when the layer was written in a scene file, the `pointer` of the entry to edit (a `LINT-GLYPH` finding for text inside `motions` has none).

## Before and after an edit: `--compare` (VK-109)
`video-frame <project> --scene SC-n --compare <scenes copy> --json` draws the copy (left, `old`) and the project's own file (right, `new`) for the same seconds in one sheet of two columns, with `diff` `{mean, changed}` per second (0 and 0 where nothing changed). It shows at once that a change hit the intended seconds and nothing else. An old version from Git: `git show <commit>:<path>/scenes.json > old.json`, or `git worktree add` for a project split with `include`.

## Sound without listening: `video-sound` (VK-110)
`python3 -m vidkit video-sound <project>` draws no video. The table gives each scene's loudness and peak, the voice and music levels and their difference, the silences and the cues, and warns with `SOUND-UNDER` (music too close to the voice) and `SOUND-SILENCE` (a gap in speech). It is how a person who cannot listen checks the sound; it does not replace `VO-1`, the human listen for the voice.
