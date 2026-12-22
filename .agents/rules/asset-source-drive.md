# Asset Source & Google Drive Rule (All Niches)

Binary assets (images, voice, music, SFX, rendered previews) do not travel through git
when they are generated outside the repo. They travel through Google Drive, and the
asset register is the contract that binds them to the project.

## 1. Register before use
- Every binary asset a timeline references must have a row in the project's
  `asset-register.md` before build: ID (`VA-nn`, `VO-nn`, `BGM-nn`, `SFX-nn`),
  exact timeline-relative file path, source, licence.
- An unregistered file fails `video-timeline` / lint. Never bypass by editing the
  timeline to hide the file; register it.

## 2. Source column states where the bytes live
- `In repo` — committed in git, path resolves after pull.
- `Google Drive: <folder name> (id <folder id>), file id <file id>` — generated
  outside the repo and uploaded to the owner's Drive. One Drive folder per video
  project, named `<VP-nnn>_<video>-assets`.
- `ElevenLabs in-house`, `AI-generated in-house <date>` — provenance, combined with
  one of the two locations above.

## 3. Handoff between machines
1. The generating side uploads binaries to the project Drive folder and records
   folder name, folder id and file ids in the project README and register.
2. The receiving side pulls main, reads the register, downloads each Drive-sourced
   file to its registered path, then runs `video-timeline` and lint.
3. A build is not reproducible until every registered source resolves locally.

## 4. Rules of thumb
- Never send binaries as chat zip files when Drive is connected.
- Never commit generated binaries through the GitHub MCP (text only); use Drive.
- Replacing an asset keeps its registered filename; update the Drive file and the
  register row date, not the timeline.
- Voice generation still stops at Tier C owner approval before spending credits.
